import { useEffect, useState } from 'react'
import { api } from '../services/api'
import type { SkillStat } from '../types/skills'
import { Card, EmptyState, Loading } from './ui'

const NAMES: Record<string, string> = { listening: 'Nghe', speaking: 'Nói (tự đánh giá)', reading: 'Đọc', writing: 'Viết' }

export default function SkillProgress() {
  const [stats, setStats] = useState<SkillStat[]>()
  const [error, setError] = useState('')
  useEffect(() => { api<SkillStat[]>('/skills/progress').then(setStats).catch(e => setError(e.message)) }, [])
  if (error) return <p role="alert">{error}</p>
  if (!stats) return <Loading/>
  if (!stats.length) return <EmptyState title="Chưa luyện kỹ năng nào" hint="Vào mục Kỹ năng để bắt đầu."/>
  return <Card><h2 className="mb-2 text-xl">Tiến độ kỹ năng</h2>{stats.map(s => <details key={s.language + s.level + s.skill}>
    <summary className="min-h-11 cursor-pointer">{s.language.toUpperCase()} {s.level} · {NAMES[s.skill]}: {s.average}% ({s.attempts} lượt)</summary>
    <ul className="text-sm text-muted">{s.history.map(h => <li key={h.id}>{new Date(h.created_at).toLocaleString('vi-VN')}: {h.score}/{h.total} {h.text}</li>)}</ul></details>)}</Card>
}
