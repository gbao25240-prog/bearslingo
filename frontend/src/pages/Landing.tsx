import { useState } from 'react'
import { Link, Navigate } from 'react-router-dom'
import { Card, Loading, buttonClass } from '../components/ui'
import { useAuth } from '../hooks/useAuth'
import { TRACKS } from '../utils/placeholder'

export default function Landing() {
  const { user, loading } = useAuth()
  const [i, setI] = useState(0)
  if (loading) return <div className="py-12"><Loading/></div>
  if (user) return <Navigate to="/dashboard" replace/>
  const t = TRACKS[i]
  return <div className="grid items-center gap-8 py-8 md:grid-cols-2">
    <section><h1 className="text-4xl leading-tight md:text-5xl">Mỗi ngôn ngữ một con đường riêng</h1>
      <p className="my-5 text-muted">Học theo đúng thang trình độ của 7 ngôn ngữ (CEFR, HSK 2.0, JLPT, TOPIK) với giáo trình bài bản và theo dõi tiến độ lâu dài.</p>
      <div className="flex flex-wrap gap-3">
        <Link to="/register" className={buttonClass()}>Tạo tài khoản</Link>
        <Link to="/login" className={buttonClass('ghost')}>Đăng nhập</Link>
      </div></section>
    <Card><div className="flex flex-wrap gap-2">{TRACKS.map((x, n) => <button key={x.name} aria-pressed={n === i} onClick={() => setI(n)} className="min-h-11 rounded-full border border-line px-3 aria-pressed:bg-honey aria-pressed:text-[#16261f]">{x.name}</button>)}</div>
      <p className="mt-5 mb-3 font-semibold">{t.framework}</p>
      <ol className="flex items-end gap-1">{t.levels.map((l, n) => <li key={l} style={{ height: 48 + n * 22 }} className="flex-1 rounded-t-lg bg-brand pt-2 text-center text-xs text-on-brand">{l}</li>)}</ol>
    </Card></div>
}
