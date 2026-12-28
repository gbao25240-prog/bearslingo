import { useCallback, useEffect, useState, type FormEvent } from 'react'
import { Link } from 'react-router-dom'
import { Button, Card, EmptyState, Input, Loading, buttonClass } from '../components/ui'
import SkillProgress from '../components/SkillProgress'
import { api } from '../services/api'
import type { UserCurriculumProgressSummary } from '../types/curriculum'
import type { Choice, Language, Path } from '../types/learning'

const SELECT = 'min-h-11 rounded-xl border border-line bg-surface px-3 text-base'

export default function Dashboard() {
  const [langs, setLangs] = useState<Language[]>()
  const [mine, setMine] = useState<Choice[]>([])
  const [currProgress, setCurrProgress] = useState<UserCurriculumProgressSummary | null>(null)
  const [code, setCode] = useState('')
  const [framework, setFramework] = useState('')
  const [path, setPath] = useState<Path>()
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)
  const fail = (e: Error) => setError(e.message)
  const load = useCallback(() => Promise.all([api<Language[]>('/languages'), api<Choice[]>('/learning')])
    .then(([l, m]) => { setLangs(l); setMine(m); setCode(c => c || m[0]?.language || ''); setError('') }).catch(fail), [])
  useEffect(() => {
    load()
    api<UserCurriculumProgressSummary>('/curriculum/progress').then(setCurrProgress).catch(() => {})
  }, [load])
  const choice = mine.find(x => x.language === code)
  const lang = langs?.find(x => x.code === code)
  const fw = lang?.frameworks[framework] ? framework : choice?.framework ?? Object.keys(lang?.frameworks ?? {})[0] ?? ''
  const enrolled = !!choice
  useEffect(() => {
    setPath(undefined)
    if (!code || !enrolled) return
    let stale = false
    api<Path>(`/learning/${code}/path`).then(p => { if (!stale) setPath(p) }).catch(fail)
    return () => { stale = true }
  }, [code, enrolled, choice?.framework, choice?.level])
  const act = async (job: () => Promise<unknown>) => {
    setBusy(true); setError('')
    try { await job() } catch (e) { fail(e as Error) } finally { setBusy(false) }
  }
  const save = (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    const f = new FormData(e.currentTarget)
    act(async () => { await api(`/learning/${code}`, 'PUT', { framework: fw, level: f.get('level'), daily_minutes: Number(f.get('daily_minutes')), goal: f.get('goal') }); await load() })
  }
  if (!langs) return error ? <div className="grid justify-start gap-3"><p role="alert">{error}</p><Button onClick={load}>Thử lại</Button></div> : <Loading/>
  return <div className="grid max-w-3xl gap-4"><div className="flex flex-wrap items-center justify-between gap-3"><h1 className="text-3xl">Trang chủ & Lộ trình học</h1><Link to="/curricula" className={buttonClass()}>Mở thư viện 7 ngôn ngữ →</Link></div>
    {currProgress && (
      <Card>
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div>
            <h2 className="text-lg font-bold">Tiến độ Giáo trình (7 ngôn ngữ)</h2>
            <p className="text-sm text-muted">
              Đã đăng ký: <strong>{currProgress.enrolled_curricula_count}</strong> giáo trình · Hoàn thành: <strong>{currProgress.completed_lessons_count}</strong> bài · Điểm TB: <strong>{currProgress.average_score_percent}%</strong>
            </p>
          </div>
          <Link to="/curricula" className={buttonClass('ghost')}>Chọn giáo trình</Link>
        </div>
        {currProgress.review_queue.length > 0 && (
          <div className="mt-3 border-t border-line pt-2 text-sm">
            <p className="font-semibold">Gợi ý ôn tập (điểm &lt; 85%):</p>
            <div className="mt-1 flex flex-wrap gap-2">
              {currProgress.review_queue.slice(0, 4).map(r => (
                <Link key={r.lesson_id} to={`/curricula/lesson/${r.lesson_id}`} className="rounded-lg border border-line px-2.5 py-1 text-xs hover:border-brand">
                  {r.title} ({r.best_score}%)
                </Link>
              ))}
            </div>
          </div>
        )}
      </Card>
    )}
    <SkillProgress/>
    <div className="flex flex-wrap gap-2">{langs.map(l => <button key={l.code} aria-pressed={l.code === code} onClick={() => { setCode(l.code); setFramework(''); setError('') }}
      className="min-h-11 rounded-full border border-line px-3 aria-pressed:bg-honey aria-pressed:text-[#16261f]">{l.name}{mine.some(m => m.language === l.code) && ' ✓'}</button>)}</div>
    {error && <p role="alert" className="text-red-600">{error}</p>}
    {!lang && <EmptyState title="Bạn muốn học ngôn ngữ nào?" hint="Chọn một ngôn ngữ để tạo lộ trình."/>}
    {lang && <Card><form key={`${code}-${fw}-${choice?.level}`} onSubmit={save} className="grid gap-3 sm:grid-cols-2">
      <label className="grid gap-1 text-sm">Hệ thống trình độ<select className={SELECT} value={fw} onChange={e => setFramework(e.target.value)}>{Object.keys(lang.frameworks).map(x => <option key={x}>{x}</option>)}</select></label>
      <label className="grid gap-1 text-sm">Trình độ hiện tại<select name="level" className={SELECT} defaultValue={choice?.level}>{lang.frameworks[fw].map(x => <option key={x}>{x}</option>)}</select></label>
      <Input name="daily_minutes" label="Số phút học mỗi ngày" type="number" min={5} max={180} required defaultValue={choice?.daily_minutes ?? 20}/>
      <Input name="goal" label="Mục tiêu của bạn" maxLength={200} defaultValue={choice?.goal}/>
      <Button type="submit" disabled={busy}>{choice ? 'Cập nhật lộ trình' : 'Tạo lộ trình'}</Button></form></Card>}
    {choice && !path && !error && <Loading/>}
    {path && <Card><p className="mb-2 font-semibold">{path.level}: {path.completed}/{path.total} bài</p>
      <progress className="w-full accent-[var(--brand)]" value={path.completed} max={path.total}/>
      <ol className="mt-3 grid gap-2">{path.lessons.map((x, i) => <li key={x.key}>
        {(i === 0 || path.lessons[i - 1].topic !== x.topic || path.lessons[i - 1].unit !== x.unit) && <h2 className="mt-3 mb-2 text-lg">{x.topic}: {x.unit}</h2>}
        <div className="flex items-center justify-between gap-3 rounded-xl border border-line p-3"><span className={x.status === 'locked' ? 'text-muted' : ''}>{x.title}</span>
          {x.status === 'open' ? <Button disabled={busy} onClick={() => act(async () => { await api(`/learning/${code}/complete`, 'POST', { lesson_key: x.key }); setPath(await api<Path>(`/learning/${code}/path`)) })}>Đánh dấu xong</Button>
            : <span className="text-sm text-muted">{x.status === 'done' ? '✓ Đã xong' : 'Chưa mở'}</span>}</div></li>)}</ol></Card>}
  </div>
}
