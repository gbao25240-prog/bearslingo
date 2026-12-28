import { Navigate, Outlet, useLocation } from 'react-router-dom'
import { Loading } from '../components/ui'
import { useAuth } from '../hooks/useAuth'

export default function RequireAuth() {
  const { user, loading, error } = useAuth()
  const location = useLocation()
  if (loading) return <div className="p-6"><Loading/></div>
  if (!user && error) return <p role="alert" className="p-6 text-red-600">{error}</p>
  if (!user) return <Navigate to="/login" replace state={{ from: `${location.pathname}${location.search}` }}/>
  return <Outlet/>
}
