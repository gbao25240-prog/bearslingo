import { useState, type FormEvent } from 'react'
import { Link } from 'react-router-dom'
import { Button, Card, Input, Toast } from '../components/ui'

export default function Auth({ mode }: { mode: 'login'|'register' }) {
  const [msg, setMsg] = useState('')
  const reg = mode === 'register'
  const submit = (e: FormEvent) => { e.preventDefault(); setMsg('Bản giao diện thử: chức năng tài khoản chưa hoạt động.') }
  return <div className="mx-auto max-w-sm py-8"><Card><form onSubmit={submit} className="grid gap-4">
    <h1 className="text-2xl">{reg ? 'Tạo tài khoản' : 'Đăng nhập'}</h1>
    {reg && <Input label="Tên hiển thị" required autoComplete="name"/>}
    <Input label="Email" type="email" required autoComplete="email"/>
    <Input label="Mật khẩu" type="password" required minLength={8} autoComplete={reg ? 'new-password' : 'current-password'}/>
    <Button type="submit">{reg ? 'Tạo tài khoản' : 'Đăng nhập'}</Button>
    <Link className="text-center underline" to={reg ? '/login' : '/register'}>{reg ? 'Đã có tài khoản' : 'Chưa có tài khoản'}</Link>
  </form></Card><Toast message={msg}/></div>
}
