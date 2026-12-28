import { NavLink, Outlet } from 'react-router-dom'
import { Button, Logo, buttonClass } from '../components/ui'
import { useAuth } from '../hooks/useAuth'
import { api } from '../services/api'
import { useTheme } from '../hooks/useTheme'

export function PublicLayout() {
  const { dark, toggle } = useTheme()
  return <><header className="mx-auto flex max-w-5xl flex-wrap items-center justify-between gap-3 p-4"><Logo/>
    <nav className="flex gap-2"><Button variant="ghost" onClick={toggle}>{dark ? 'Giao diện sáng' : 'Giao diện tối'}</Button><NavLink to="/login" className={buttonClass()}>Đăng nhập</NavLink></nav>
  </header><main className="mx-auto max-w-5xl p-4"><Outlet/></main></>
}
export function AppLayout() {
  const { setUser } = useAuth()
  const logout = () => api('/auth/logout', 'POST').then(() => setUser(null)).catch(e => alert(e.message))
  const { toggle } = useTheme()
  return <div className="min-h-screen md:grid md:grid-cols-[15rem_1fr]">
    <aside className="flex flex-wrap items-center gap-3 border-b border-line bg-surface p-4 md:flex-col md:items-stretch md:border-r md:border-b-0">
      <Logo/><NavLink to="/dashboard" className="rounded-xl p-2 aria-[current=page]:bg-bg">Tổng quan</NavLink><NavLink to="/" className="p-2">Trang chủ</NavLink>
      <NavLink to="/study" className="rounded-xl p-2 aria-[current=page]:bg-bg">Học tập</NavLink><NavLink to="/skills" className="rounded-xl p-2 aria-[current=page]:bg-bg">Kỹ năng</NavLink><NavLink to="/placement" className="rounded-xl p-2 aria-[current=page]:bg-bg">Xếp lớp</NavLink><NavLink to="/profile" className="rounded-xl p-2 aria-[current=page]:bg-bg">Hồ sơ</NavLink><Button variant="ghost" onClick={toggle}>Đổi giao diện</Button><Button variant="ghost" onClick={logout}>Đăng xuất</Button>
    </aside><main className="p-5"><Outlet/></main></div>
}
