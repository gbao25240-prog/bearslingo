import { useCallback, useEffect, useState, type FormEvent } from 'react'
import { Link } from 'react-router-dom'
import { Button, Card, EmptyState, Input, Loading, buttonClass } from '../components/ui'
import Bear from '../components/Bear'
import { Icon } from '../components/Icon'
import { useAuth } from '../hooks/useAuth'
import SkillProgress from '../components/SkillProgress'
import { api } from '../services/api'
import type { UserCurriculumProgressSummary } from '../types/curriculum'
import type { Choice, Language, Path } from '../types/learning'

const SELECT = 'min-h-11 rounded-xl border border-line bg-surface px-3 text-base'

export default function Dashboard() {
  const { user } = useAuth()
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
    api<Path>(`/learning/${code}/path`).then(p => { if (!stale) setPath(p) }).catch(e => { if (!stale) fail(e) })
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
  const review = currProgress?.review_queue[0]
  return <div className="home">
    <h1>Chào {user?.display_name || 'bạn'}!</h1>
    <section className="next-lesson">
      <div>
        <p>{review ? 'Bài nên ôn lại' : 'Giáo trình của bạn'}</p>
        <h2>{review?.title ?? (currProgress?.enrolled_curricula_count ? 'Tiếp tục học hôm nay' : 'Chọn bài học đầu tiên')}</h2>
        <Link to={review ? '/curricula/lesson/'+review.lesson_id : '/curricula'} className={buttonClass()}>{review ? 'Ôn lại bài' : 'Mở giáo trình'} →</Link>
      </div>
      <Bear/>
    </section>
    <div className="shortcuts">
      {([['study','Ôn từ vựng'],['skills','Luyện kỹ năng'],['ai-tutor','Hỏi AI Tutor']] as const).map(([id,label])=>
        <Link key={id} to={'/'+id}><Icon name={id}/>{label}<span aria-hidden="true">↗</span></Link>)}
    </div>
    <div className="home-grid">
    <section className="grid content-start gap-4 min-w-0">
    <h2 className="text-xl">Lộ trình của bạn</h2>
    <div className="language-options">{langs.map(l => <button key={l.code} aria-pressed={l.code === code} onClick={() => { if (code === l.code) return; setPath(undefined); setCode(l.code); setFramework(''); setError('') }}
      disabled={busy}>{l.name}{mine.some(m => m.language === l.code) && ' ✓'}</button>)}</div>
    {error && <p role="alert" className="text-red-600">{error}</p>}
    {!lang && <EmptyState title="Bạn muốn học ngôn ngữ nào?" hint="Chọn một ngôn ngữ để tạo lộ trình."/>}
    {lang && <Card><details key={code} open={choice ? undefined : true}><summary className="cursor-pointer font-semibold">{lang.name} · {choice ? choice.level + " · " + choice.daily_minutes + " phút/ngày" : "Tạo lộ trình"}</summary><form key={`${code}-${fw}-${choice?.level}`} onSubmit={save} className="mt-4 grid gap-3 sm:grid-cols-2">
      <label className="grid gap-1 text-sm">Hệ thống trình độ<select className={SELECT} value={fw} onChange={e => setFramework(e.target.value)}>{Object.keys(lang.frameworks).map(x => <option key={x}>{x}</option>)}</select></label>
      <label className="grid gap-1 text-sm">Trình độ hiện tại<select name="level" className={SELECT} defaultValue={choice?.level}>{lang.frameworks[fw].map(x => <option key={x}>{x}</option>)}</select></label>
      <Input name="daily_minutes" label="Số phút học mỗi ngày" type="number" min={5} max={180} required defaultValue={choice?.daily_minutes ?? 20}/>
      <Input name="goal" label="Mục tiêu của bạn" maxLength={200} defaultValue={choice?.goal}/>
      <Button type="submit" disabled={busy}>{choice ? 'Cập nhật lộ trình' : 'Tạo lộ trình'}</Button></form></details></Card>}
    {choice && !path && !error && <Loading/>}
    {path && <Card><p className="mb-2 font-semibold">{path.level}: {path.completed}/{path.total} bài</p>
      <progress aria-label="Tiến độ lộ trình" className="w-full accent-[var(--brand)]" value={path.completed} max={path.total}/>
      <ol className="mt-3 grid gap-2">{path.lessons.map((x, i) => <li key={x.key}>
        {(i === 0 || path.lessons[i - 1].topic !== x.topic || path.lessons[i - 1].unit !== x.unit) && <h2 className="mt-3 mb-2 text-lg">{x.topic}: {x.unit}</h2>}
        <div className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-line p-3"><span className={x.status === 'locked' ? 'text-muted' : ''}>{x.title}</span>
          {x.status === 'open' ? <Button disabled={busy} onClick={() => act(async () => { await api(`/learning/${code}/complete`, 'POST', { lesson_key: x.key }); setPath(await api<Path>(`/learning/${code}/path`)) })}>Đánh dấu xong</Button>
            : <span className="text-sm text-muted">{x.status === 'done' ? '✓ Đã xong' : 'Chưa mở'}</span>}</div></li>)}</ol></Card>}
    </section>
    <aside className="grid content-start gap-4 min-w-0">
      <h2 className="text-xl">Tiến độ tổng thể</h2>
      {currProgress ? <Card>
        <dl className="metrics">
          <div><dt>Giáo trình đã đăng ký</dt><dd>{currProgress.enrolled_curricula_count}</dd></div>
          <div><dt>Bài đã hoàn thành</dt><dd>{currProgress.completed_lessons_count}</dd></div>
          <div><dt>Điểm trung bình</dt><dd>{currProgress.completed_lessons_count ? currProgress.average_score_percent+'%' : '—'}</dd></div>
        </dl>
        <Link className="text-sm font-semibold text-brand" to="/analytics">Xem phân tích →</Link>
      </Card> : <Link to="/analytics" className="text-brand">Xem tiến độ →</Link>}
      {currProgress && currProgress.review_queue.length > 0 && <Card>
        <h2 className="text-lg">Bài nên ôn lại</h2>
        {currProgress.review_queue.slice(0,4).map(r=><Link className="flex min-h-11 items-center justify-between gap-2 border-b border-line py-2 text-sm hover:text-brand" key={r.lesson_id} to={'/curricula/lesson/'+r.lesson_id}>{r.title}<strong>{r.best_score}%</strong></Link>)}
      </Card>}
      <SkillProgress/>
    </aside>
    </div>
  </div>
}
