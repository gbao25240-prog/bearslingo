import { useCallback, useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { Button, Card, Loading } from '../components/ui'
import { api } from '../services/api'
import type { Choice } from '../types/learning'
import type { Attempt } from '../types/placement'

const SKILLS: Record<string, string> = { vocabulary: 'Từ vựng', grammar: 'Ngữ pháp', reading: 'Đọc hiểu', listening: 'Nghe hiểu' }
const NAMES: Record<string, string> = { en: 'Tiếng Anh' }
const label = (a: Attempt, i: number) => i < 0 ? `Dưới ${a.levels[0]}` : a.levels[i]
const speak = (text: string) => {
  if (!window.speechSynthesis) return
  speechSynthesis.cancel()
  const u = new SpeechSynthesisUtterance(text)
  u.lang = 'en-US'; u.rate = 0.9
  speechSynthesis.speak(u)
}

export default function Placement() {
  const [home, setHome] = useState<{ languages: string[]; history: Attempt[] }>()
  const [attempt, setAttempt] = useState<Attempt>()
  const [picked, setPicked] = useState('')
  const [heard, setHeard] = useState(false)
  const [msg, setMsg] = useState('')
  const [busy, setBusy] = useState(false)
  const load = useCallback(() => api<{ languages: string[]; history: Attempt[] }>('/placement').then(h => { setHome(h); setMsg('') }).catch(e => setMsg(e.message)), [])
  useEffect(() => { load(); return () => window.speechSynthesis?.cancel() }, [load])
  const run = async (job: () => Promise<void>) => { setBusy(true); setMsg(''); try { await job() } catch (e) { setMsg((e as Error).message) } finally { setBusy(false) } }
  const open = (a: Attempt) => { setAttempt(a); setPicked(''); setHeard(false) }
  const answer = () => run(async () => {
    try { open(await api<Attempt>(`/placement/attempts/${attempt!.id}/answer`, 'POST', { question: attempt!.question!.id, choice: picked })) }
    catch (e) { if ((e as { status?: number }).status !== 409) throw e; open(await api<Attempt>(`/placement/attempts/${attempt!.id}`)) }
    window.speechSynthesis?.cancel()
  })
  const apply = (a: Attempt) => run(async () => {
    const old = (await api<Choice[]>('/learning')).find(x => x.language === a.language)
    const level = a.levels[Math.max(0, a.result!.overall)]
    await api(`/learning/${a.language}`, 'PUT', { framework: a.framework, level, daily_minutes: old?.daily_minutes ?? 20, goal: old?.goal ?? '' })
    setMsg(`Đã đặt lộ trình ở ${level}.`)
  })
  const alert = msg && <p role="status">{msg}</p>
  if (!home) return msg ? <div className="grid justify-start gap-3">{alert}<Button onClick={load}>Thử lại</Button></div> : <Loading/>
  const q = attempt?.question, result = attempt?.result
  return <div className="grid max-w-2xl gap-4"><h1 className="text-3xl">Kiểm tra trình độ</h1>
    {!attempt && <><Card><p>12 câu, gồm từ vựng, ngữ pháp, đọc và nghe. Câu sau khó hơn khi bạn trả lời đúng, dễ hơn khi sai. Không giới hạn thời gian, thoát ra vẫn làm tiếp được.</p>
      <p className="my-3 text-muted">Hãy tự làm, không tra cứu. Kết quả chỉ là ước tính từ A1 đến B1, không phải chứng chỉ. Phần nghe cần bật loa.</p>
      {home.languages.map(l => <Button key={l} disabled={busy} onClick={() => run(async () => open(await api<Attempt>(`/placement/${l}/start`, 'POST')))}>Làm bài {NAMES[l] ?? l}</Button>)}
      <p className="mt-3 text-sm text-muted">Tiếng Nhật, Trung và các ngôn ngữ khác chưa có ngân hàng câu hỏi.</p></Card>
      {home.history.filter(h => h.result).map(h => <button key={h.id} className="min-h-11 rounded-xl border border-line bg-surface p-3 text-left" onClick={() => open(h)}>{NAMES[h.language]} · {new Date(h.created_at).toLocaleDateString('vi-VN')} · ước tính {label(h, h.result!.overall)}</button>)}</>}
    {attempt && q && <Card><p className="text-sm text-muted">Câu {attempt.answered + 1}/{attempt.total} · {SKILLS[q.skill]}</p>
      <progress className="w-full accent-[var(--brand)]" value={attempt.answered} max={attempt.total}/>
      {q.audio && <div className="my-3 flex flex-wrap items-center gap-3"><Button variant="ghost" onClick={() => { speak(q.audio); setHeard(true) }}>{heard ? 'Nghe lại' : '▶ Nghe'}</Button>
        {!window.speechSynthesis && <span className="text-sm">Máy không có giọng đọc: {q.audio}</span>}</div>}
      <fieldset className="grid gap-2"><legend className="my-3 text-lg font-semibold">{q.prompt}</legend>
        {q.options.map(o => <label key={o} className="flex min-h-11 items-center gap-3 rounded-xl border border-line px-3 has-checked:border-brand has-checked:bg-bg"><input type="radio" name={q.id} checked={picked === o} onChange={() => setPicked(o)}/>{o}</label>)}</fieldset>
      <Button className="mt-4 w-full" disabled={!picked || busy} onClick={answer}>{busy ? 'Đang gửi…' : 'Trả lời'}</Button></Card>}
    {attempt && result && <><Card><p className="text-muted">Trình độ ước tính</p><p className="font-display text-5xl">{label(attempt, result.overall)}</p>
      <div className="mt-4 grid grid-cols-4 items-end gap-2">{Object.entries(result.skills).map(([k, v]) => <div key={k} className="grid gap-1 text-center text-xs">
        <b>{label(attempt, v.level)}</b><div className="rounded-t-lg bg-brand" style={{ height: 16 + (v.level + 1) * 28 }}/><span>{SKILLS[k]}<br/>{v.correct}/{v.total}</span></div>)}</div>
      <Button className="mt-4" disabled={busy} onClick={() => apply(attempt)}>Học từ {attempt.levels[Math.max(0, result.overall)]}</Button> <Link className="underline" to="/dashboard">Xem lộ trình</Link></Card>
      {result.review.map((r, i) => <Card key={i}><p className="font-semibold">{r.prompt}</p>{r.audio && <p>Lời nghe: {r.audio}</p>}<p className={r.correct ? 'text-brand' : 'text-red-600'}>{r.correct ? '✓' : '✗'} Bạn chọn: {r.choice}</p>{!r.correct && <p>Đáp án: {r.answer}</p>}<p className="text-sm text-muted">{r.why}</p></Card>)}</>}
    {alert}
    {attempt && <button className="min-h-11 justify-self-start underline" onClick={() => { setAttempt(undefined); load() }}>Về danh sách bài kiểm tra</button>}
  </div>
}
