import { useEffect, useState } from 'react'
export function useTheme() {
  const [dark, setDark] = useState(() => { try { const s = localStorage.getItem('theme'); if (s) return s === 'dark' } catch { /* bị chặn */ } return matchMedia('(prefers-color-scheme: dark)').matches })
  useEffect(() => { document.documentElement.classList.toggle('dark', dark); try { localStorage.setItem('theme', dark ? 'dark' : 'light') } catch { /* bỏ qua */ } }, [dark])
  return { dark, toggle: () => setDark(d => !d) }
}
