import { Suspense, lazy } from 'react'
import { Route, Routes } from 'react-router-dom'
import { Loading } from '../components/ui'
import { AppLayout, PublicLayout } from '../layouts/Layouts'
import Auth from '../pages/Auth'
import Landing from '../pages/Landing'
import RequireAuth from './RequireAuth'

const Dashboard = lazy(() => import('../pages/Dashboard'))
const Study = lazy(() => import('../pages/Study'))
const Skills = lazy(() => import('../pages/Skills'))
const Placement = lazy(() => import('../pages/Placement'))
const Analytics = lazy(() => import('../pages/Analytics'))
const Recommendations = lazy(() => import('../pages/Recommendations'))
const AiTutor = lazy(() => import('../pages/AiTutor'))
const Gamification = lazy(() => import('../pages/Gamification'))
const Notifications = lazy(() => import('../pages/Notifications'))
const Profile = lazy(() => import('../pages/Profile'))
const Admin = lazy(() => import('../pages/Admin'))

export default () => (
  <Suspense fallback={<div className="p-6"><Loading /></div>}>
    <Routes>
      <Route element={<PublicLayout />}>
        <Route index element={<Landing />} />
        <Route path="login" element={<Auth key="l" mode="login" />} />
        <Route path="register" element={<Auth key="r" mode="register" />} />
        {(['forgot-password', 'reset-password', 'verify-email'] as const).map(m => (
          <Route key={m} path={m} element={<Auth key={m} mode={m} />} />
        ))}
        <Route path="*" element={<p>Không tìm thấy trang.</p>} />
      </Route>
      <Route element={<RequireAuth />}>
        <Route element={<AppLayout />}>
          <Route path="dashboard" element={<Dashboard />} />
          <Route path="recommendations" element={<Recommendations />} />
          <Route path="ai-tutor" element={<AiTutor />} />
          <Route path="gamification" element={<Gamification />} />
          <Route path="notifications" element={<Notifications />} />
          <Route path="study" element={<Study />} />
          <Route path="skills" element={<Skills />} />
          <Route path="placement" element={<Placement />} />
          <Route path="analytics" element={<Analytics />} />
          <Route path="profile" element={<Profile />} />
          <Route path="admin" element={<Admin />} />
        </Route>
      </Route>
    </Routes>
  </Suspense>
)
