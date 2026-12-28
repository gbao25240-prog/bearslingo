import { useCallback, useEffect, useState, type FormEvent } from 'react'
import { Link } from 'react-router-dom'
import { Button, Card, EmptyState, Input, Loading } from '../components/ui'
import { api } from '../services/api'
import type { Choice } from '../types/learning'
import type { Grammar, Progress, Result, StudyData, Word } from '../types/study'

const TABS = ['Thẻ học', 'Từ vựng', 'Ngữ pháp', 'Tiến độ']
const RATINGS = [['again', 'Quên'], ['hard', 'Khó'], ['good', 'Nhớ'], ['easy', 'Dễ']]
const FIELD = 'min-h-11 rounded-xl border border-line bg-surface px-3 text-base'
const speak = (text: string, lang: string) => {
  speechSynthesis.cancel()
  const u = new SpeechSynthesisUtterance(text)
  u.lang = { en: 'en-US', ja: 'ja-JP', zh: 'zh-CN' }[lang] ?? lang
  speechSynthesis.speak(u)
}
const Back = ({ w }: { w: Word }) => <div className="grid gap-1"><p className="text-muted">{w.reading} · {w.pos}</p><p className="font-semibold">{w.meaning}</p><p>{w.example}</p><p className="text-muted">{w.example_vi}</p><p className="text-sm">{w.note}</p></div>

function Quiz({ g, lang, done }: { g: Grammar; lang: string; done: () => void }) {
  const [given, setGiven] = useState<string[]>(() => g.questions.map(() => ''))
  const [result, setResult] = useState<Result>()
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)
  const set = (i: number, v: string) => setGiven(a => a.map((x, n) => n === i ? v : x))
  const submit = async (e: FormEvent) => {
    e.preventDefault(); setBusy(true); setError('')
    try { setResult(await api<Result>(`/study/${lang}/quiz`, 'POST', { answers: given })); done() } catch (x) { setError((x as Error).message) } finally { setBusy(false) }
  }
  return <form onSubmit={submit} className="grid gap-5">{g.questions.map((q, i) => <fieldset key={i} className="grid gap-2" disabled={!!result}>
    <legend className="mb-2 font-semibold">{i + 1}. {q.prompt}</legend>
    {q.type === 'choice' && q.options.map(o => <label key={o} className="flex min-h-11 items-center gap-2"><input type="radio" name={`q${i}`} required checked={given[i] === o} onChange={() => set(i, o)}/>{o}</label>)}
    {(q.type === 'fill' || q.type === 'translate') && <Input label="Câu trả lời" required value={given[i]} onChange={e => set(i, e.target.value)}/>}
    {q.type === 'order' && <><div className="flex flex-wrap gap-2">{q.options.map(o => <Button key={o} variant="ghost" disabled={given[i].split(' ').includes(o)} onClick={() => set(i, `${given[i]} ${o}`.trim())}>{o}</Button>)}</div>
      <p>{given[i] || 'Bấm các từ theo đúng thứ tự.'}</p>{given[i] && <button type="button" className="justify-self-start underline" onClick={() => set(i, '')}>Xếp lại</button>}</>}
    {q.type === 'match' && q.options.map((left, n) => <label key={left} className="flex items-center justify-between gap-3">{left}
      <select className={FIELD} required value={given[i].split('|')[n] ?? ''} onChange={e => { const parts = q.options.map((_, k) => given[i].split('|')[k] ?? ''); parts[n] = e.target.value; set(i, parts.join('|')) }}>
        <option value="">Chọn nghĩa</option>{q.targets?.map(t => <option key={t}>{t}</option>)}</select></label>)}
    {result && <p className={result.results[i].correct ? 'text-brand' : 'text-red-600'}>{result.results[i].correct ? 'Đúng.' : `Sai. Đáp án: ${result.results[i].answer.split('|').join(', ')}.`} {result.results[i].why}</p>}
  </fieldset>)}
    {error && <p role="alert" className="text-red-600">{error}</p>}
    {result ? <><p role="status" className="text-lg font-semibold">Điểm: {result.score}/{result.total}</p><Button onClick={() => { setResult(undefined); setGiven(g.questions.map(() => '')) }}>Làm lại</Button></>
      : <Button type="submit" disabled={busy || g.questions.some((_, i) => !given[i])}>{busy ? 'Đang chấm…' : 'Nộp bài'}</Button>}
  </form>
}

export default function Study() {
  const [mine, setMine] = useState<Choice[]>()
  const [lang, setLang] = useState('')
  const [data, setData] = useState<StudyData>()
  const [progress, setProgress] = useState<Progress>()
  const [tab, setTab] = useState(TABS[0])
  const [flipped, setFlipped] = useState(false)
  const [search, setSearch] = useState('')
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)
  const fail = (e: Error) => setError(e.message)
  useEffect(() => { api<Choice[]>('/learning').then(m => { setMine(m); setLang(m[0]?.language ?? '') }).catch(fail) }, [])
  const load = useCallback(() => {
    if (!lang) return
    Promise.all([api<StudyData>(`/study/${lang}`), api<Progress>('/study/progress')])
      .then(([d, p]) => { setData(old => old && d.grammar && old.grammar ? { ...d, grammar: { ...old.grammar, completed: d.grammar.completed } } : d); setProgress(p); setError('') }).catch(fail)
  }, [lang])
  useEffect(() => { setData(undefined); setFlipped(false); load() }, [load])
  const act = async (path: string, method: string, body: unknown) => {
    setBusy(true); setError('')
    try { await api(path, method, body); setFlipped(false); load() } catch (e) { fail(e as Error) } finally { setBusy(false) }
  }
  const retry = error && <p role="alert" className="text-red-600">{error} <button className="underline" onClick={() => lang ? load() : location.reload()}>Thử lại</button></p>
  if (!mine) return retry || <Loading/>
  if (!mine.length) return <div className="grid max-w-md gap-3"><EmptyState title="Chưa có lộ trình" hint="Chọn ngôn ngữ và trình độ trước."/><Link className="underline" to="/dashboard">Tạo lộ trình</Link></div>
  const card = data?.words.find(w => w.due)
  const heart = (w: Word) => <button className="min-h-11 underline" aria-pressed={w.favorite} disabled={busy} onClick={() => act(`/study/words/${encodeURIComponent(w.id)}/favorite`, 'PUT', { favorite: !w.favorite })}>{w.favorite ? '★ Đã thích' : '☆ Yêu thích'}</button>
  return <div className="grid max-w-2xl gap-4"><h1 className="text-3xl">Học tập</h1>
    <select aria-label="Ngôn ngữ" className={FIELD} value={lang} onChange={e => setLang(e.target.value)}>{mine.map(m => <option key={m.language} value={m.language}>{m.language.toUpperCase()} · {m.level}</option>)}</select>
    <div className="flex flex-wrap gap-2">{TABS.map(t => <Button key={t} variant={t === tab ? 'primary' : 'ghost'} onClick={() => setTab(t)}>{t}</Button>)}</div>
    {retry}
    {!data ? !error && <Loading/> : tab !== 'Tiến độ' && !data.grammar ? <EmptyState title="Chưa có nội dung" hint="Hiện có bài cho Anh A1–B1, Nhật N5–N4 và Trung HSK 1–2 (HSK 2.0)."/> : <>
      {tab === 'Thẻ học' && (card ? <Card><button className="min-h-32 w-full text-4xl" onClick={() => setFlipped(f => !f)}>{card.word}</button>
        {flipped ? <><Back w={card}/><div className="mt-4 grid grid-cols-4 gap-2">{RATINGS.map(([r, label]) => <Button key={r} variant="ghost" disabled={busy} onClick={() => act(`/study/words/${encodeURIComponent(card.id)}/review`, 'POST', { rating: r })}>{label}</Button>)}</div></>
          : <p className="text-center text-muted">Bấm vào từ để lật thẻ</p>}</Card> : <EmptyState title="Đã ôn xong" hint="Chưa có từ nào đến hạn."/>)}
      {tab === 'Từ vựng' && <><p className="text-muted">Chủ đề: {data.topic}</p><Input label="Tìm từ hoặc nghĩa" value={search} onChange={e => setSearch(e.target.value)}/>
        {data.words.filter(w => `${w.word} ${w.meaning} ${w.reading}`.toLowerCase().includes(search.toLowerCase())).map(w => <Card key={w.id}>
          <details><summary className="min-h-11 cursor-pointer text-xl">{w.word} <span className="text-base text-muted">{w.meaning}</span></summary><Back w={w}/></details>
          <div className="flex gap-4">{heart(w)}{'speechSynthesis' in window && <button className="underline" onClick={() => speak(w.word, lang)}>Nghe</button>}</div></Card>)}</>}
      {tab === 'Ngữ pháp' && data.grammar && <Card><h2 className="text-xl">{data.grammar.title}{data.grammar.completed && ' ✓'}</h2><p className="my-2">{data.grammar.explain}</p>
        <ul className="mb-5 list-disc pl-5">{data.grammar.examples.map(x => <li key={x}>{x}</li>)}</ul><Quiz key={lang} g={data.grammar} lang={lang} done={load}/></Card>}
      {tab === 'Tiến độ' && (progress?.history.length ? <Card>{progress.languages.map(l => <p key={l.language} className="font-semibold">{l.language.toUpperCase()}: {l.words} từ đã học, {l.grammar} bài ngữ pháp đạt</p>)}
        <ul className="mt-3 grid gap-1 text-sm">{progress.history.map(h => <li key={h.id}>{new Date(h.created_at).toLocaleString('vi-VN')}: {h.kind === 'quiz' ? `Quiz ${h.ref}, ${h.score}/${h.total}` : `Ôn từ ${h.ref.split(':')[1]}`}</li>)}</ul></Card> : <EmptyState title="Chưa có lịch sử" hint="Ôn một thẻ hoặc làm quiz để bắt đầu."/>)}
    </>}
  </div>
}
