import { Navigate, Outlet } from 'react-router-dom'
import { Loading } from '../components/ui'
import { useAuth } from '../hooks/useAuth'

export default function RequireAuth() {
  const { user, loading, error } = useAuth()
  if (loading) return <Loading/>
  if (!user && error) return <p role="alert">{error}</p>
  return user ? <Outlet/> : <Navigate to="/login" replace/>
}
