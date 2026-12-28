import { useCallback, useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { Button, Card, EmptyState, Loading } from '../components/ui'
import { api } from '../services/api'
import type { Analytics as Data, SkillMap } from '../types/analytics'

const SKILLS: Record<string, string> = { vocabulary: 'Từ vựng', grammar: 'Ngữ pháp', listening: 'Nghe', reading: 'Đọc', writing: 'Viết (hình thức)' }
const KINDS: Record<string, string> = { review: 'Ôn từ', quiz: 'Quiz ngữ pháp', lesson: 'Xong bài học', listening: 'Nghe', speaking: 'Nói', reading: 'Đọc', writing: 'Viết' }
const STATUS = { weak: 'cần luyện thêm', fair: 'ổn', strong: 'tốt', insufficient: 'chưa đủ dữ liệu' }
const TIMES = { morning: 'buổi sáng', afternoon: 'buổi chiều', evening: 'buổi tối' }
const date = (s: string) => new Date(s).toLocaleDateString('vi-VN', { day: 'numeric', month: 'numeric' })

const Skills = ({ map }: { map: SkillMap }) => <ul className="grid gap-3">{Object.entries(map).map(([k, s]) => <li key={k}>
  <div className="flex justify-between gap-2 text-sm"><span>{SKILLS[k]}</span><span>{s.accuracy === null ? STATUS.insufficient : `${s.accuracy}% · ${STATUS[s.status]}`}</span></div>
  <div className="h-2 rounded-full bg-line"><div className={`h-2 rounded-full ${s.status === 'weak' ? 'bg-honey' : s.status === 'insufficient' ? 'bg-muted' : 'bg-brand'}`} style={{ width: `${s.accuracy ?? 0}%` }}/></div></li>)}</ul>

function Chart({ title, bars }: { title: string; bars: { label: string; value: number }[] }) {
  const max = Math.max(1, ...bars.map(b => b.value))
  return <Card><h2 className="mb-3 text-xl">{title}</h2><ol className="flex h-36 items-end gap-1">{bars.map((b, i) => <li key={i} title={`${b.label}: ${b.value}`} aria-label={`${b.label}: ${b.value}`} className="flex h-full min-w-0 flex-1 flex-col justify-end text-center text-[10px]">
    <span>{b.value || ''}</span><div className="rounded-t bg-brand" style={{ height: `${b.value / max * 80}%`, minHeight: 2 }}/></li>)}</ol>
    <div className="flex justify-between text-xs text-muted"><span>{bars[0].label}</span><span>{bars[bars.length - 1].label}</span></div></Card>
}

export default function Analytics() {
  const [data, setData] = useState<Data>()
  const [error, setError] = useState('')
  const load = useCallback(() => { setError(''); api<Data>(`/analytics?tz=${-new Date().getTimezoneOffset()}`).then(setData).catch(e => setError(e.message)) }, [])
  useEffect(load, [load])
  if (error) return <div className="grid justify-start gap-3"><p role="alert">{error}</p><Button onClick={load}>Thử lại</Button></div>
  if (!data) return <Loading/>
  const weeks = [0, 1, 2, 3].map(i => { const w = data.daily.slice(i * 7, i * 7 + 7); return { label: date(w[0].day), value: w.reduce((n, d) => n + d.activities, 0) } })
  const stats = [['Chuỗi ngày học', `${data.streak} ngày`, `Dài nhất: ${data.longest_streak}`], ['Hôm nay', `${data.minutes_today} phút`, data.goal ? `Mục tiêu: ${data.goal.daily_minutes}` : 'Chưa đặt mục tiêu'],
    ['Tổng thời gian', `${data.total_minutes} phút`, 'Đo từ bản cập nhật này'], ['Độ chính xác', data.accuracy === null ? '—' : `${data.accuracy}%`, 'Trên các câu đã làm'], ['Bài đã xong', data.lessons, 'Theo lộ trình'], ['Từ đã học', data.words, 'Đã ôn ít nhất một lần']]
  return <div className="grid max-w-4xl grid-cols-1 gap-4"><h1 className="text-3xl">Phân tích học tập</h1>
    <Card><h2 className="mb-3 text-xl">Nên làm tiếp</h2>{data.recommendations.length ? <ul className="grid gap-2">{data.recommendations.map(r => <li key={r.title}><Link to={r.link} className="block rounded-xl border border-line p-3"><b>{r.title}</b><span className="block text-sm text-muted">{r.reason}</span></Link></li>)}</ul> : <p>Bạn đã đạt mục tiêu hôm nay.</p>}</Card>
    <div className="grid grid-cols-2 gap-3 md:grid-cols-3">{stats.map(([name, value, note]) => <Card key={name}><p className="text-sm text-muted">{name}</p><p className="font-display text-2xl">{value}</p><p className="text-xs text-muted">{note}</p></Card>)}</div>
    {!data.history.length && !data.placements.length ? <EmptyState title="Chưa có dữ liệu học" hint="Ôn một thẻ hoặc làm một bài để thấy biểu đồ."/> : <>
      <div className="grid gap-4 md:grid-cols-2"><Chart title="14 ngày qua (lượt học)" bars={data.daily.slice(-14).map(d => ({ label: date(d.day), value: d.activities }))}/><Chart title="4 tuần qua (lượt học)" bars={weeks}/></div>
      <Chart title="Phút học mỗi ngày" bars={data.daily.slice(-14).map(d => ({ label: date(d.day), value: d.minutes }))}/>
      <Card><h2 className="mb-3 text-xl">Theo kỹ năng</h2><Skills map={data.skills}/>{data.usual_time && <p className="mt-3 text-sm">Bạn thường học vào {TIMES[data.usual_time]}.</p>}</Card>
      {data.languages.map(l => <Card key={l.language}><details><summary className="min-h-11 cursor-pointer font-semibold">{l.language.toUpperCase()}: {l.activities} lượt học</summary><Skills map={l.skills}/></details></Card>)}
      <Card><h2 className="mb-2 text-xl">Lịch sử gần đây</h2><ul className="text-sm">{data.placements.map(p => <li key={p.at}>{date(p.at)} · Xếp lớp {p.language.toUpperCase()}: {p.level}, đúng {p.correct}/{p.total}</li>)}
        {data.history.map((h, i) => <li key={i}>{date(h.at)} · {h.language.toUpperCase()} · {KINDS[h.kind]}{h.total ? ` ${h.score}/${h.total}` : ''}</li>)}</ul></Card></>}
  </div>
}
