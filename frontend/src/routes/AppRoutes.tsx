import { Route, Routes } from 'react-router-dom'
import { AppLayout, PublicLayout } from '../layouts/Layouts'
import Auth from '../pages/Auth'
import Dashboard from '../pages/Dashboard'
import Profile from '../pages/Profile'
import RequireAuth from './RequireAuth'
import Study from '../pages/Study'
import Skills from '../pages/Skills'
import Placement from '../pages/Placement'
import Analytics from '../pages/Analytics'
import Landing from '../pages/Landing'
export default () => <Routes>
  <Route element={<PublicLayout/>}><Route index element={<Landing/>}/><Route path="login" element={<Auth key="l" mode="login"/>}/><Route path="register" element={<Auth key="r" mode="register"/>}/>{(['forgot-password','reset-password','verify-email'] as const).map(m => <Route key={m} path={m} element={<Auth key={m} mode={m}/>}/>)}<Route path="*" element={<p>Không tìm thấy trang.</p>}/></Route>
  <Route element={<RequireAuth/>}><Route element={<AppLayout/>}><Route path="dashboard" element={<Dashboard/>}/><Route path="study" element={<Study/>}/><Route path="skills" element={<Skills/>}/><Route path="placement" element={<Placement/>}/><Route path="analytics" element={<Analytics/>}/><Route path="profile" element={<Profile/>}/></Route></Route>
</Routes>
