import { useState, type FormEvent } from 'react'
import { Link, Navigate, useLocation } from 'react-router-dom'
import { Button, Card, Input, Loading } from '../components/ui'
import { useAuth } from '../hooks/useAuth'
import { api } from '../services/api'
import type { User } from '../types/user'

export type Mode = 'login'|'register'|'forgot-password'|'reset-password'|'verify-email'
const TITLES: Record<Mode, [string, string]> = {
  login: ['Đăng nhập', 'Đăng nhập'], register: ['Tạo tài khoản', 'Tạo tài khoản'], 'forgot-password': ['Quên mật khẩu', 'Gửi liên kết'],
  'reset-password': ['Đặt lại mật khẩu', 'Lưu mật khẩu'], 'verify-email': ['Xác thực email', 'Xác thực'] }

function safeReturnTo(state: unknown): string {
  const raw = (state as { from?: string } | null)?.from
  if (typeof raw === 'string' && raw.startsWith('/') && !raw.startsWith('//') && raw !== '/login' && raw !== '/register') {
    return raw
  }
  return '/dashboard'
}

export default function Auth({ mode }: { mode: Mode }) {
  const { user, loading, setUser } = useAuth()
  const location = useLocation()
  const [msg, setMsg] = useState<{ ok: boolean; text: string }>()
  const [busy, setBusy] = useState(false)
  const [email, setEmail] = useState('')
  const [token] = useState(() => new URLSearchParams(window.location.hash.slice(1)).get('token') ?? '')
  if (loading && (mode === 'login' || mode === 'register')) return <div className="mx-auto max-w-sm py-8"><Loading/></div>
  if (user && (mode === 'login' || mode === 'register')) return <Navigate to={safeReturnTo(location.state)} replace/>
  const run = async (job: () => Promise<void>) => {
    setBusy(true); setMsg(undefined)
    try { await job() } catch (e) { setMsg({ ok: false, text: (e as Error).message }) } finally { setBusy(false) }
  }
  const submit = (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    const f = Object.fromEntries(new FormData(e.currentTarget))
    run(async () => {
      if (mode === 'login') return setUser(await api<User>('/auth/login', 'POST', f))
      const body = mode === 'verify-email' || mode === 'reset-password' ? { token, ...f } : f
      const r = await api(`/auth/${mode}`, 'POST', body)
      if (mode === 'reset-password') setUser(null)
      setMsg({ ok: true, text: r.message })
    })
  }
  const [title, action] = TITLES[mode]
  return <div className="mx-auto max-w-sm py-8"><Card><form onSubmit={submit} className="grid gap-4">
    <h1 className="text-2xl">{title}</h1>
    {mode === 'register' && <Input name="display_name" label="Tên hiển thị" required maxLength={50} autoComplete="name"/>}
    {['login','register','forgot-password'].includes(mode) && <Input name="email" label="Email" type="email" required autoComplete="email" value={email} onChange={e => setEmail(e.target.value)}/>}
    {mode !== 'forgot-password' && <Input name="password" label="Mật khẩu" type="password" required minLength={mode === 'register' || mode === 'reset-password' ? 8 : undefined} maxLength={128} autoComplete={mode === 'login' || mode === 'verify-email' ? 'current-password' : 'new-password'}/>}
    <Button type="submit" disabled={busy}>{busy ? 'Đang xử lý…' : action}</Button>
    {msg && <p role={msg.ok ? 'status' : 'alert'} className={msg.ok ? 'text-brand' : 'text-red-600'}>{msg.text}</p>}
    {mode === 'login' && <><Link className="text-center underline" to="/forgot-password">Quên mật khẩu</Link>
      <button type="button" className="underline" disabled={busy || !email} onClick={() => run(async () => setMsg({ ok: true, text: (await api('/auth/resend-verification', 'POST', { email })).message }))}>Gửi lại email xác thực</button></>}
    <Link className="text-center underline" to={mode === 'login' ? '/register' : '/login'}>{mode === 'login' ? 'Chưa có tài khoản' : 'Về trang đăng nhập'}</Link>
  </form></Card></div>
}
