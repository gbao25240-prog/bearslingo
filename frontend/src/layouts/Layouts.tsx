import { useEffect, useRef, useState } from 'react'
import { Icon } from '../components/Icon'
import { NavLink, Outlet, useLocation } from 'react-router-dom'
import { Button, Logo, buttonClass } from '../components/ui'
import { useAuth } from '../hooks/useAuth'
import { api } from '../services/api'
import { useStudyTimer } from '../hooks/useStudyTimer'
import { useTheme } from '../hooks/useTheme'

export function PublicLayout() {
  const { user } = useAuth()
  const { dark, toggle } = useTheme()
  return <><header className="public-head mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-3 p-4"><Logo to={user ? '/dashboard' : '/'}/>
    <nav className="flex gap-2"><Button variant="ghost" aria-label={dark ? "Giao diện sáng" : "Giao diện tối"} onClick={toggle}><Icon name={dark ? "sun":"moon"}/></Button>
      {user ? <NavLink to="/dashboard" className={buttonClass()}>Vào học ngay</NavLink>
        : <NavLink to="/login" className={buttonClass()}>Đăng nhập</NavLink>}
    </nav>
  </header><main className="mx-auto max-w-6xl p-4"><Outlet/></main></>
}
export function AppLayout() {
  const { user, setUser } = useAuth()
  const isStaff = !!user && ['admin', 'content_manager', 'moderator'].includes(user.role)
  const location = useLocation()
  const [unread, setUnread] = useState(0)
  useStudyTimer(['/study', '/skills', '/placement'].includes(location.pathname) || location.pathname.startsWith('/curricula'))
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
  const { dark, toggle } = useTheme()
  const drawer = useRef<HTMLDialogElement>(null)
  const close = () => drawer.current?.close()
  useEffect(() => {
    close()
    window.scrollTo(0, 0)
  }, [location.pathname])
  useEffect(() => {
    const wide = matchMedia('(min-width: 960px)')
    wide.addEventListener('change', close)
    return () => wide.removeEventListener('change', close)
  }, [])
  const groups = [
    ['Học tập', [['dashboard','Trang chủ'],['curricula','Giáo trình'],['study','Học tập'],['skills','Kỹ năng'],['ai-tutor','AI Tutor']]],
    ['Lộ trình', [['recommendations','Gợi ý'],['placement','Xếp lớp'],['analytics','Phân tích'],['gamification','Thành tích']]],
    ['Tài khoản', [['notifications','Thông báo'],['profile','Hồ sơ'],['admin','Quản trị']]],
  ] as const
  const badge = unread > 0 && <span className="unread" aria-label={unread+' thông báo chưa đọc'}>{unread > 99 ? '99+' : unread}</span>
  const menu = (mobile:boolean) => <div className="menu-body" onClick={e => { if ((e.target as Element).closest('a')) close() }}>
    <div className="flex items-center justify-between"><Logo to="/dashboard"/>
      {mobile && <button className="square" aria-label="Đóng menu" onClick={close}><Icon name="close"/></button>}
    </div>
    <nav aria-label="Điều hướng chính">
      {groups.map(([title,items]) => <section key={title}>
        <h2>{title === "Học tập" ? "Học mỗi ngày" : title}</h2>
        {items.map(([id,label]) => id==='admin' && !isStaff ? null :
          <NavLink to={'/'+id} key={id}><Icon name={id}/>{label}{id==='notifications' && badge}</NavLink>)}
      </section>)}
    </nav>
    <footer>
      <button onClick={toggle}><Icon name={dark?'sun':'moon'}/>{dark?'Giao diện sáng':'Giao diện tối'}</button>
      <button onClick={logout}><Icon name="logout"/>Đăng xuất</button>
    </footer>
  </div>
  return <div className="app-shell">
    <aside className="side-panel">{menu(false)}</aside>
    <header className="compact-bar">
      <button className="square" aria-label="Mở menu" aria-haspopup="dialog" onClick={()=>drawer.current?.showModal()}><Icon name="menu"/></button>
      <Logo to="/dashboard"/>
      <NavLink className="square relative" to="/notifications" aria-label={'Thông báo, '+unread+' chưa đọc'}><Icon name="notifications"/>{badge}</NavLink>
    </header>
    <dialog className="nav-drawer" aria-label="Menu" ref={drawer} onClick={e=>{if(e.target===e.currentTarget)close()}}>
      {menu(true)}
    </dialog>
    <main className="workspace"><Outlet/></main>
  </div>
}
