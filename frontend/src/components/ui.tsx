import { useEffect, useRef, type ButtonHTMLAttributes, type InputHTMLAttributes, type ReactNode } from 'react'
import { Link } from 'react-router-dom'

export const Logo = ({ to = '/' }: { to?: string }) => (
  <Link to={to} className="flex items-center gap-2 font-display text-xl font-extrabold tracking-tight">
    <svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true">
      <g fill="var(--brand)"><circle cx="7" cy="8" r="6"/><circle cx="25" cy="8" r="6"/><circle cx="16" cy="18" r="13"/></g>
      <ellipse cx="16" cy="22" rx="7" ry="5" fill="var(--honey)"/>
      <g fill="var(--on-brand)"><circle cx="11" cy="15" r="1.8"/><circle cx="21" cy="15" r="1.8"/></g>
      <circle cx="16" cy="20.5" r="2" fill="#16261f"/>
    </svg>BEARLINGO
  </Link>)

export const buttonClass = (v: 'primary'|'ghost' = 'primary') =>
  `action inline-flex min-h-11 items-center justify-center rounded-xl px-5 font-semibold disabled:opacity-50 ${v === 'primary' ? 'bg-brand text-on-brand' : 'border border-line'}`
export const Button = ({ variant, className = '', type = 'button', ...p }: ButtonHTMLAttributes<HTMLButtonElement> & { variant?: 'primary'|'ghost' }) =>
  <button type={type} className={`${buttonClass(variant)} ${className}`} {...p}/>
export const Input = ({ label, ...p }: InputHTMLAttributes<HTMLInputElement> & { label: string }) =>
  <label className="grid gap-1 text-sm font-medium">{label}<input className="min-h-11 rounded-xl border border-line bg-surface px-3 text-base" {...p}/></label>
export const Card = ({ children }: { children: ReactNode }) => <div className="panel rounded-2xl border border-line bg-surface p-5">{children}</div>
export const Loading = () => <p role="status" className="animate-pulse text-muted">Đang tải…</p>
export const EmptyState = ({ title, hint }: { title: string; hint: string }) => <Card><h2 className="text-lg">{title}</h2><p className="text-muted">{hint}</p></Card>
export const Toast = ({ message }: { message: string }) => message ? <div role="status" className="fixed inset-x-4 bottom-4 mx-auto max-w-sm rounded-xl bg-ink p-4 text-bg">{message}</div> : null
export function Modal({ open, title, onClose, children }: { open: boolean; title: string; onClose: () => void; children: ReactNode }) {
  const ref = useRef<HTMLDialogElement>(null)
  useEffect(() => { const d = ref.current; if (!d) return; if (open && !d.open) d.showModal(); if (!open && d.open) d.close() }, [open])
  return <dialog ref={ref} onClose={onClose} className="m-auto w-[min(92vw,28rem)] rounded-2xl bg-surface p-6 text-ink backdrop:bg-black/50">
    <h2 className="mb-2 text-xl">{title}</h2>{children}<Button variant="ghost" className="mt-4" onClick={onClose}>Đóng</Button></dialog>
}
