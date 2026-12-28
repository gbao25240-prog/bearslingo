import { useEffect, useRef, useState, type FormEvent } from 'react'
import { Button, Card, EmptyState, Input, Loading } from '../components/ui'
import { api } from '../services/api'
import type { Choice } from '../types/learning'
import type { Result, StudyData } from '../types/study'
import type { Exercise, Skills as Data, Task, Written } from '../types/skills'

const TABS = ['Nghe', 'Nói', 'Đọc', 'Viết']
const VOICES: Record<string, string> = { en: 'en-US', ja: 'ja-JP', zh: 'zh-CN' }

function Player({ lines, lang }: { lines: string[]; lang: string }) {
  const [at, setAt] = useState(0)
  const [state, setState] = useState<'idle'|'playing'|'paused'>('idle')
  const [rate, setRate] = useState(1)
  const [error, setError] = useState('')
  const run = useRef(0)
  const stop = () => { run.current++; window.speechSynthesis?.cancel(); setState('idle') }
  useEffect(() => () => { run.current++; window.speechSynthesis?.cancel() }, [])
  const play = (from: number, speed = rate) => {
    if (!window.speechSynthesis) return setError('Trình duyệt không hỗ trợ đọc văn bản.')
    speechSynthesis.cancel(); speechSynthesis.resume()
    const id = ++run.current
    const u = new SpeechSynthesisUtterance(lines[from])
    u.lang = VOICES[lang] ?? lang; u.rate = speed
    u.onend = () => { if (id !== run.current) return; if (from + 1 < lines.length) play(from + 1, speed); else setState('idle') }
    u.onerror = () => { if (id === run.current) { setState('idle'); setError('Không phát được. Máy có thể thiếu giọng đọc cho ngôn ngữ này.') } }
    setAt(from); setState('playing'); setError(''); speechSynthesis.speak(u)
  }
  return <div className="grid gap-2"><div className="flex flex-wrap items-center gap-2">
    <Button onClick={() => { if (state === 'playing') { speechSynthesis.pause(); setState('paused') } else if (state === 'paused') { speechSynthesis.resume(); setState('playing') } else play(at) }}>{state === 'playing' ? 'Tạm dừng' : 'Phát'}</Button>
    <label className="text-sm">Tốc độ <select className="min-h-11 rounded-xl border border-line bg-surface px-2" value={rate} onChange={e => { setRate(+e.target.value); stop() }}>{[0.6, 0.8, 1, 1.2].map(r => <option key={r} value={r}>{r}x</option>)}</select></label></div>
    <label className="grid text-sm">Tua đến câu {at + 1}/{lines.length}<input type="range" min={0} max={lines.length - 1} value={at} onChange={e => { stop(); setAt(+e.target.value) }}/></label>
    {error && <p role="alert" className="text-red-600">{error}</p>}</div>
}

function Questions({ x, path, done }: { x: Exercise; path: string; done: () => void }) {
  const [given, setGiven] = useState(() => x.questions.map(() => ''))
  const [result, setResult] = useState<Result>()
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)
  const set = (i: number, v: string) => setGiven(a => a.map((old, n) => n === i ? v : old))
  const submit = async (e: FormEvent) => {
    e.preventDefault(); setBusy(true); setError('')
    try { setResult(await api<Result>(path, 'POST', { answers: given })); done() } catch (er) { setError((er as Error).message) } finally { setBusy(false) }
  }
  return <form onSubmit={submit} className="mt-4 grid gap-4">{x.questions.map((q, i) => <fieldset key={i} disabled={!!result} className="grid gap-1">
    <legend className="font-semibold">{q.prompt}</legend>
    {q.type === 'choice' ? q.options.map(o => <label key={o} className="flex min-h-11 items-center gap-2"><input type="radio" name={`${x.id}${i}`} required onChange={() => set(i, o)}/>{o}</label>)
      : <Input label="Điền từ" required value={given[i]} onChange={e => set(i, e.target.value)}/>}
    {result && <p className={result.results[i].correct ? 'text-brand' : 'text-red-600'}>{result.results[i].correct ? 'Đúng.' : `Đáp án: ${result.results[i].answer}.`} {result.results[i].why}</p>}
  </fieldset>)}
    {error && <p role="alert" className="text-red-600">{error}</p>}
    {result ? <><p role="status">Điểm: {result.score}/{result.total}</p><h3 className="font-semibold">Lời thoại</h3>{x.lines.map(l => <p key={l}>{l}</p>)}</> : <Button type="submit" disabled={busy}>Nộp bài</Button>}
  </form>
}

function Recorder({ x, lang, done }: { x: Exercise; lang: string; done: () => void }) {
  const [status, setStatus] = useState<'idle'|'asking'|'recording'>('idle')
  const [url, setUrl] = useState('')
  const [msg, setMsg] = useState('')
  const rec = useRef<MediaRecorder | null>(null)
  const alive = useRef(true)
  useEffect(() => { alive.current = true; return () => { alive.current = false; rec.current?.stream.getTracks().forEach(t => t.stop()) } }, [])
  useEffect(() => () => { if (url) URL.revokeObjectURL(url) }, [url])
  const start = async () => {
    setMsg('')
    if (!navigator.mediaDevices?.getUserMedia || !window.MediaRecorder) return setMsg('Trình duyệt không hỗ trợ ghi âm (cần localhost hoặc HTTPS).')
    setStatus('asking')
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
      if (!alive.current) return stream.getTracks().forEach(t => t.stop())
      const r = new MediaRecorder(stream), chunks: Blob[] = []
      r.ondataavailable = e => chunks.push(e.data)
      r.onstop = () => { stream.getTracks().forEach(t => t.stop()); if (alive.current) { setUrl(URL.createObjectURL(new Blob(chunks, { type: r.mimeType }))); setStatus('idle') } }
      r.onerror = () => { stream.getTracks().forEach(t => t.stop()); setStatus('idle'); setMsg('Ghi âm bị lỗi. Hãy thử lại.') }
      rec.current = r; r.start(); setStatus('recording')
    } catch (e) {
      const name = (e as Error).name
      setStatus('idle'); setMsg(name === 'NotAllowedError' ? 'Bạn chưa cho phép dùng microphone. Hãy bật quyền ở thanh địa chỉ.' : name === 'NotFoundError' ? 'Không tìm thấy microphone.' : 'Không mở được microphone. Có thể ứng dụng khác đang dùng.')
    }
  }
  return <div className="grid gap-3">{x.lines.map(l => <p key={l} className="text-xl">{l}</p>)}<Player lines={x.lines} lang={lang}/>
    <Button disabled={status === 'asking'} onClick={status === 'recording' ? () => rec.current?.stop() : start}>{status === 'asking' ? 'Đang xin quyền…' : status === 'recording' ? '■ Dừng ghi' : '● Ghi âm'}</Button>
    {url && <><audio controls src={url} className="w-full"/><p>Nghe lại rồi tự đánh giá (chưa có chấm phát âm):</p>
      <div className="flex flex-wrap gap-2">{['Cần luyện', 'Tạm ổn', 'Tốt'].map((t, i) => <Button key={t} variant="ghost" onClick={() => api(`/skills/${lang}/speaking`, 'POST', { item: x.id, rating: i + 1 }).then(r => { setMsg(r.message); setUrl(''); done() }).catch(e => setMsg(e.message))}>{t}</Button>)}</div></>}
    {msg && <p role="status">{msg}</p>}</div>
}

function Writing({ task, lang, done }: { task: Task; lang: string; done: () => void }) {
  const [text, setText] = useState(task.draft)
  const [result, setResult] = useState<Written>()
  const [msg, setMsg] = useState('')
  const [busy, setBusy] = useState(false)
  const path = `/skills/${lang}/writing/${task.id}`
  const run = async (job: () => Promise<void>) => { setBusy(true); setMsg(''); try { await job(); done() } catch (e) { setMsg((e as Error).message) } finally { setBusy(false) } }
  return <Card><label className="grid gap-2 font-semibold">{task.kind}: {task.prompt}
    <textarea rows={4} maxLength={3000} value={text} onChange={e => { setText(e.target.value); setResult(undefined) }} className="rounded-xl border border-line bg-surface p-3 font-normal"/></label>
    <div className="mt-3 flex gap-2"><Button variant="ghost" disabled={busy || !text} onClick={() => run(async () => setMsg((await api(`${path}/draft`, 'PUT', { text })).message))}>Lưu nháp</Button>
      <Button disabled={busy || !text.trim()} onClick={() => run(async () => setResult(await api<Written>(path, 'POST', { text })))}>Nộp bài</Button></div>
    {msg && <p role="status">{msg}</p>}
    {result && <ul className="mt-3">{result.checks.map(c => <li key={c.name}>{c.ok ? '✓' : '✗'} {c.name}</li>)}<li className="text-sm text-muted">Chỉ kiểm tra tiêu chí hình thức, chưa chấm ngữ pháp hay ý nghĩa.</li></ul>}</Card>
}

export default function Skills() {
  const [mine, setMine] = useState<Choice[]>()
  const [lang, setLang] = useState('')
  const [data, setData] = useState<{ skills: Data | null; words: StudyData['words'] }>()
  const [tab, setTab] = useState(TABS[0])
  const [word, setWord] = useState('')
  const [error, setError] = useState('')
  const [retry, setRetry] = useState(0)
  useEffect(() => { api<Choice[]>('/learning').then(m => { setMine(m); setLang(l => l || (m[0]?.language ?? '')) }).catch(e => setError(e.message)) }, [retry])
  useEffect(() => {
    if (!lang) return
    let stale = false
    setData(undefined); setWord(''); setError('')
    Promise.all([api<Data | null>(`/skills/${lang}`), api<StudyData>(`/study/${lang}`)])
      .then(([skills, s]) => { if (!stale) setData({ skills, words: s.words }) }).catch(e => { if (!stale) setError(e.message) })
    return () => { stale = true }
  }, [lang, retry])
  const failed = error && <div role="alert">{error} <button className="underline" onClick={() => { setError(''); setRetry(n => n + 1) }}>Thử lại</button></div>
  if (!mine) return failed || <Loading/>
  if (!mine.length) return <EmptyState title="Chưa có lộ trình" hint="Vào Tổng quan để chọn ngôn ngữ và trình độ."/>
  const s = data?.skills
  const nothing = () => {}
  const found = data?.words.find(w => w.word === word)
  return <div className="grid max-w-2xl gap-4"><h1 className="text-3xl">Bốn kỹ năng</h1>
    <select aria-label="Ngôn ngữ" className="min-h-11 rounded-xl border border-line bg-surface px-3" value={lang} onChange={e => setLang(e.target.value)}>{mine.map(m => <option key={m.language} value={m.language}>{m.language.toUpperCase()} · {m.level}</option>)}</select>
    <div className="flex flex-wrap gap-2">{TABS.map(t => <Button key={t} variant={t === tab ? 'primary' : 'ghost'} onClick={() => setTab(t)}>{t}</Button>)}</div>
    {failed}
    {!data ? !error && <Loading/> : !s ? <EmptyState title="Chưa có bài" hint="Hiện có Anh A1–B1, Nhật N5–N4, Trung HSK 1–2 (HSK 2.0)."/> : <div key={lang} className="grid gap-4">
      {tab === 'Nghe' && s.listening.map(x => <Card key={x.id}><h2 className="mb-3 text-xl">{x.title}</h2><Player lines={x.lines} lang={lang}/><Questions x={x} path={`/skills/${lang}/listening/${x.id}`} done={nothing}/></Card>)}
      {tab === 'Nói' && s.listening.map(x => <Card key={x.id}><Recorder x={x} lang={lang} done={nothing}/></Card>)}
      {tab === 'Đọc' && s.reading.map(x => <Card key={x.id}><h2 className="mb-3 text-xl">{x.title}</h2>
        {x.lines.map(line => <p key={line} className="text-lg">{line.split(new RegExp(`(${data.words.map(w => w.word).join('|')})`)).map((part, i) => data.words.some(w => w.word === part) ? <button key={i} className="underline decoration-dotted" onClick={() => setWord(part)}>{part}</button> : part)}</p>)}
        {found && <div role="status" className="mt-3 rounded-xl border border-line p-3"><p>{found.word} ({found.reading}): {found.meaning}</p>
          <button className="min-h-11 underline" onClick={() => api(`/study/words/${encodeURIComponent(found.id)}/favorite`, 'PUT', { favorite: !found.favorite }).then(() => setData({ ...data, words: data.words.map(w => w.id === found.id ? { ...w, favorite: !w.favorite } : w) })).catch(e => setError(e.message))}>{found.favorite ? '★ Đã lưu' : '☆ Lưu từ'}</button></div>}
        <Questions x={x} path={`/skills/${lang}/reading/${x.id}`} done={nothing}/></Card>)}
      {tab === 'Viết' && s.writing.map(t => <Writing key={t.id} task={t} lang={lang} done={() => api<Data>(`/skills/${lang}`).then(skills => setData(d => d && { ...d, skills })).catch(e => setError(e.message))}/>)}
    </div>}
  </div>
}
