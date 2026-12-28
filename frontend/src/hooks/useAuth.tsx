import { createContext, useContext, useEffect, useState, type ReactNode } from 'react'
import { api, ApiError } from '../services/api'
import type { User } from '../types/user'

type Auth = { user: User | null; loading: boolean; error: string; setUser: (u: User | null) => void }
const Ctx = createContext<Auth>(null!)
export const useAuth = () => useContext(Ctx)
export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  useEffect(() => {
    const sync = () => api<User>('/users/me').then(u => { setUser(u); setError('') })
      .catch((e: ApiError) => { if (e.status === 401) setUser(null); else setError(e.message) }).finally(() => setLoading(false))
    const expired = () => setUser(null)
    sync(); addEventListener('focus', sync); addEventListener('session-expired', expired)
    return () => { removeEventListener('focus', sync); removeEventListener('session-expired', expired) }
  }, [])
  return <Ctx.Provider value={{ user, loading, error, setUser }}>{children}</Ctx.Provider>
}
