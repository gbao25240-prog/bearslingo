import { useEffect, useState } from 'react'
import { NavLink, Outlet, useLocation } from 'react-router-dom'
import { Button, Logo, buttonClass } from '../components/ui'
import { useAuth } from '../hooks/useAuth'
import { api } from '../services/api'
import { useStudyTimer } from '../hooks/useStudyTimer'
import { useTheme } from '../hooks/useTheme'

export function PublicLayout() {
  const { dark, toggle } = useTheme()
  return <><header className="mx-auto flex max-w-5xl flex-wrap items-center justify-between gap-3 p-4"><Logo/>
    <nav className="flex gap-2"><Button variant="ghost" onClick={toggle}>{dark ? 'Giao diện sáng' : 'Giao diện tối'}</Button><NavLink to="/login" className={buttonClass()}>Đăng nhập</NavLink></nav>
  </header><main className="mx-auto max-w-5xl p-4"><Outlet/></main></>
}
export function AppLayout() {
  const { user, setUser } = useAuth()
  const isStaff = !!user && ['admin', 'content_manager', 'moderator'].includes(user.role)
  const location = useLocation()
  const [unread, setUnread] = useState(0)
  useStudyTimer(['/study', '/skills', '/placement'].includes(location.pathname))
  useEffect(() => {
    let active = true
    const load = () => {
      api<{ unread_count: number }>('/notifications/unread-count')
        .then(r => { if (active) setUnread(r.unread_count) })
        .catch(() => {})
    }
    load()
    const timer = window.setInterval(load, 60000)
    window.addEventListener('notifications-updated', load)
    return () => { active = false; window.clearInterval(timer); window.removeEventListener('notifications-updated', load) }
  }, [location.pathname])
  const logout = () => api('/auth/logout', 'POST').then(() => setUser(null)).catch(e => alert(e.message))
  const { toggle } = useTheme()
  return <div className="min-h-screen md:grid md:grid-cols-[15rem_1fr]">
    <aside className="flex items-center gap-3 overflow-x-auto whitespace-nowrap md:overflow-visible border-b border-line bg-surface p-4 md:flex-col md:items-stretch md:border-r md:border-b-0">
      <Logo/><NavLink to="/dashboard" className="rounded-xl p-2 aria-[current=page]:bg-bg">Tổng quan</NavLink><NavLink to="/recommendations" className="rounded-xl p-2 aria-[current=page]:bg-bg">Gợi ý</NavLink><NavLink to="/ai-tutor" className="rounded-xl p-2 aria-[current=page]:bg-bg">AI Tutor</NavLink><NavLink to="/gamification" className="rounded-xl p-2 aria-[current=page]:bg-bg">Thành tích</NavLink><NavLink to="/notifications" className="flex items-center justify-between gap-2 rounded-xl p-2 aria-[current=page]:bg-bg"><span>Thông báo</span>{unread > 0 && <span aria-label={`${unread} thông báo chưa đọc`} className="rounded-full bg-brand px-2 py-0.5 font-mono text-xs font-semibold tabular-nums text-on-brand">{unread > 99 ? '99+' : unread}</span>}</NavLink><NavLink to="/" className="p-2">Trang chủ</NavLink>
      <NavLink to="/study" className="rounded-xl p-2 aria-[current=page]:bg-bg">Học tập</NavLink><NavLink to="/skills" className="rounded-xl p-2 aria-[current=page]:bg-bg">Kỹ năng</NavLink><NavLink to="/placement" className="rounded-xl p-2 aria-[current=page]:bg-bg">Xếp lớp</NavLink><NavLink to="/analytics" className="rounded-xl p-2 aria-[current=page]:bg-bg">Phân tích</NavLink><NavLink to="/profile" className="rounded-xl p-2 aria-[current=page]:bg-bg">Hồ sơ</NavLink>{isStaff && <NavLink to="/admin" className="rounded-xl p-2 font-semibold text-brand aria-[current=page]:bg-bg">Quản trị</NavLink>}<Button variant="ghost" onClick={toggle}>Đổi giao diện</Button><Button variant="ghost" onClick={logout}>Đăng xuất</Button>
    </aside><main className="p-5"><Outlet/></main></div>
}
