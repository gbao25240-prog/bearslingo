import { useCallback, useEffect, useRef, useState } from 'react'
import type { KeyboardEvent, PointerEvent } from 'react'
import { NavLink, Outlet, useLocation } from 'react-router-dom'
import { Button, Logo, buttonClass } from '../components/ui'
import { useAuth } from '../hooks/useAuth'
import { api } from '../services/api'
import { useStudyTimer } from '../hooks/useStudyTimer'
import { useTheme } from '../hooks/useTheme'

export function PublicLayout() {
  const { user } = useAuth()
  const { dark, toggle } = useTheme()
  return <><header className="mx-auto flex max-w-5xl flex-wrap items-center justify-between gap-3 p-4"><Logo to={user ? '/dashboard' : '/'}/>
    <nav className="flex gap-2"><Button variant="ghost" onClick={toggle}>{dark ? 'Giao diện sáng' : 'Giao diện tối'}</Button>
      {user ? <NavLink to="/dashboard" className={buttonClass()}>Vào học ngay</NavLink>
        : <NavLink to="/login" className={buttonClass()}>Đăng nhập</NavLink>}
    </nav>
  </header><main className="mx-auto max-w-5xl p-4"><Outlet/></main></>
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
  const { toggle } = useTheme()
  const navRef = useRef<HTMLElement | null>(null)
  const trackRef = useRef<HTMLDivElement | null>(null)
  const draggingRef = useRef(false)
  const [scrollState, setScrollState] = useState({ hasOverflow: false, thumbPct: 100, thumbTopPct: 0, progress: 0 })

  const syncScrollMetrics = useCallback(() => {
    const el = navRef.current
    if (!el) return
    const maxScroll = el.scrollWidth - el.clientWidth
    if (maxScroll <= 1) {
      setScrollState(prev => (prev.hasOverflow ? { hasOverflow: false, thumbPct: 100, thumbTopPct: 0, progress: 0 } : prev))
      return
    }
    const thumbPct = Math.min(100, Math.max(20, (el.clientWidth / el.scrollWidth) * 100))
    const progress = Math.min(1, Math.max(0, el.scrollLeft / maxScroll))
    const thumbTopPct = progress * (100 - thumbPct)
    setScrollState({ hasOverflow: true, thumbPct, thumbTopPct, progress })
  }, [])

  useEffect(() => {
    const el = navRef.current
    if (!el) return
    syncScrollMetrics()
    el.addEventListener('scroll', syncScrollMetrics, { passive: true })
    window.addEventListener('resize', syncScrollMetrics)
    const ro = typeof ResizeObserver !== 'undefined' ? new ResizeObserver(syncScrollMetrics) : null
    ro?.observe(el)
    return () => {
      el.removeEventListener('scroll', syncScrollMetrics)
      window.removeEventListener('resize', syncScrollMetrics)
      ro?.disconnect()
    }
  }, [syncScrollMetrics, unread, isStaff])

  const scrollFromPointerY = useCallback((clientY: number) => {
    const el = navRef.current
    const track = trackRef.current
    if (!el || !track) return
    const maxScroll = el.scrollWidth - el.clientWidth
    if (maxScroll <= 0) return
    const rect = track.getBoundingClientRect()
    if (rect.height <= 0) return
    const ratio = Math.min(1, Math.max(0, (clientY - rect.top) / rect.height))
    el.scrollLeft = ratio * maxScroll
  }, [])

  const onTrackPointerDown = (e: PointerEvent<HTMLDivElement>) => {
    draggingRef.current = true
    e.currentTarget.setPointerCapture(e.pointerId)
    scrollFromPointerY(e.clientY)
  }

  const onTrackPointerMove = (e: PointerEvent<HTMLDivElement>) => {
    if (!draggingRef.current) return
    scrollFromPointerY(e.clientY)
  }

  const onTrackPointerUp = (e: PointerEvent<HTMLDivElement>) => {
    if (!draggingRef.current) return
    draggingRef.current = false
    if (e.currentTarget.hasPointerCapture(e.pointerId)) {
      e.currentTarget.releasePointerCapture(e.pointerId)
    }
  }

  const onTrackKeyDown = (e: KeyboardEvent<HTMLDivElement>) => {
    const el = navRef.current
    if (!el) return
    const step = 120
    if (e.key === 'ArrowRight' || e.key === 'ArrowDown') {
      e.preventDefault()
      el.scrollLeft += step
    } else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') {
      e.preventDefault()
      el.scrollLeft -= step
    } else if (e.key === 'Home') {
      e.preventDefault()
      el.scrollLeft = 0
    } else if (e.key === 'End') {
      e.preventDefault()
      el.scrollLeft = el.scrollWidth - el.clientWidth
    }
  }

  return <div className="min-h-screen md:grid md:grid-cols-[15rem_1fr]">
    <div className="relative border-b border-line bg-surface md:border-r md:border-b-0">
      {scrollState.hasOverflow && (
        <div
          ref={trackRef}
          role="scrollbar"
          aria-label="Thanh cuộn điều hướng"
          aria-controls="mobile-primary-nav"
          aria-orientation="vertical"
          aria-valuemin={0}
          aria-valuemax={100}
          aria-valuenow={Math.round(scrollState.progress * 100)}
          tabIndex={0}
          onPointerDown={onTrackPointerDown}
          onPointerMove={onTrackPointerMove}
          onPointerUp={onTrackPointerUp}
          onPointerCancel={onTrackPointerUp}
          onKeyDown={onTrackKeyDown}
          className="absolute left-1.5 top-2 bottom-2 z-10 w-1.5 cursor-pointer touch-none select-none rounded-full bg-line/70 md:hidden"
        >
          <span
            aria-hidden="true"
            style={{ height: `${scrollState.thumbPct}%`, top: `${scrollState.thumbTopPct}%` }}
            className="pointer-events-none absolute right-0 left-0 rounded-full bg-brand/75"
          />
        </div>
      )}
      <aside
        id="mobile-primary-nav"
        ref={navRef}
        className="mobile-nav-scroll flex items-center gap-2 overflow-x-auto whitespace-nowrap p-4 md:overflow-visible md:flex-col md:items-stretch"
      >
      <Logo to="/dashboard"/>
      <NavLink to="/dashboard" end className="rounded-xl p-2 aria-[current=page]:bg-bg aria-[current=page]:font-semibold">Trang chủ</NavLink>
      <NavLink to="/curricula" className="rounded-xl p-2 aria-[current=page]:bg-bg aria-[current=page]:font-semibold">Giáo trình</NavLink>
      <NavLink to="/recommendations" className="rounded-xl p-2 aria-[current=page]:bg-bg aria-[current=page]:font-semibold">Gợi ý</NavLink>
      <NavLink to="/ai-tutor" className="rounded-xl p-2 aria-[current=page]:bg-bg aria-[current=page]:font-semibold">AI Tutor</NavLink>
      <NavLink to="/gamification" className="rounded-xl p-2 aria-[current=page]:bg-bg aria-[current=page]:font-semibold">Thành tích</NavLink>
      <NavLink to="/notifications" className="flex items-center justify-between gap-2 rounded-xl p-2 aria-[current=page]:bg-bg aria-[current=page]:font-semibold"><span>Thông báo</span>{unread > 0 && <span aria-label={`${unread} thông báo chưa đọc`} className="rounded-full bg-brand px-2 py-0.5 font-mono text-xs font-semibold tabular-nums text-on-brand">{unread > 99 ? '99+' : unread}</span>}</NavLink>
      <NavLink to="/study" className="rounded-xl p-2 aria-[current=page]:bg-bg aria-[current=page]:font-semibold">Học tập</NavLink>
      <NavLink to="/skills" className="rounded-xl p-2 aria-[current=page]:bg-bg aria-[current=page]:font-semibold">Kỹ năng</NavLink>
      <NavLink to="/placement" className="rounded-xl p-2 aria-[current=page]:bg-bg aria-[current=page]:font-semibold">Xếp lớp</NavLink>
      <NavLink to="/analytics" className="rounded-xl p-2 aria-[current=page]:bg-bg aria-[current=page]:font-semibold">Phân tích</NavLink>
      <NavLink to="/profile" className="rounded-xl p-2 aria-[current=page]:bg-bg aria-[current=page]:font-semibold">Hồ sơ</NavLink>
      {isStaff && <NavLink to="/admin" className="rounded-xl p-2 font-semibold text-brand aria-[current=page]:bg-bg">Quản trị</NavLink>}
      <Button variant="ghost" onClick={toggle}>Đổi giao diện</Button>
      <Button variant="ghost" onClick={logout}>Đăng xuất</Button>
      </aside>
    </div><main className="min-w-0 p-4 md:p-6"><Outlet/></main></div>
}
