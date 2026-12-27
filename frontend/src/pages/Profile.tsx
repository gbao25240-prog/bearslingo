import { useState, type FormEvent } from 'react'
import { Button, Card, Input, Toast } from '../components/ui'
import { useAuth } from '../hooks/useAuth'
import { api } from '../services/api'
import type { User } from '../types/user'

export default function Profile() {
  const { user, setUser } = useAuth()
  const [msg, setMsg] = useState('')
  const [busy, setBusy] = useState(false)
  const send = (job: (f: Record<string, FormDataEntryValue>) => Promise<string>) => async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    const form = e.currentTarget
    setBusy(true); setMsg('')
    try { setMsg(await job(Object.fromEntries(new FormData(form)))) } catch (x) { setMsg((x as Error).message) } finally { setBusy(false) }
  }
  if (!user) return null
  return <div className="grid max-w-md gap-4"><h1 className="text-3xl">Hồ sơ</h1>
    <Card><form className="grid gap-3" onSubmit={send(async f => { setUser(await api<User>('/users/me', 'PATCH', { display_name: f.display_name, avatar_url: f.avatar_url || null })); return 'Đã lưu hồ sơ.' })}>
      {user.avatar_url && <img src={user.avatar_url} alt="Avatar" referrerPolicy="no-referrer" className="size-20 rounded-full object-cover"/>}
      <p className="text-muted break-all">{user.email}, tham gia ngày {new Date(user.created_at).toLocaleDateString('vi-VN')}</p>
      <Input name="display_name" label="Tên hiển thị" defaultValue={user.display_name} required maxLength={50}/>
      <Input name="avatar_url" label="Liên kết ảnh đại diện (https)" type="url" defaultValue={user.avatar_url ?? ''}/>
      <Button type="submit" disabled={busy}>Lưu hồ sơ</Button></form></Card>
    <Card><form className="grid gap-3" onSubmit={async e => { const form = e.currentTarget; await send(async f => { const r = await api('/users/me/password', 'POST', f); form.reset(); return r.message })(e) }}>
      <Input name="current_password" label="Mật khẩu hiện tại" type="password" required autoComplete="current-password"/>
      <Input name="new_password" label="Mật khẩu mới" type="password" required minLength={8} maxLength={128} autoComplete="new-password"/>
      <Button type="submit" disabled={busy}>Đổi mật khẩu</Button></form></Card>
    <Toast message={msg}/></div>
}
