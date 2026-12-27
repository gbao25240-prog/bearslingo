import { Route, Routes } from 'react-router-dom'
import { AppLayout, PublicLayout } from '../layouts/Layouts'
import Auth from '../pages/Auth'
import Dashboard from '../pages/Dashboard'
import Landing from '../pages/Landing'
export default () => <Routes>
  <Route element={<PublicLayout/>}><Route index element={<Landing/>}/><Route path="login" element={<Auth key="l" mode="login"/>}/><Route path="register" element={<Auth key="r" mode="register"/>}/><Route path="*" element={<p>Không tìm thấy trang.</p>}/></Route>
  <Route element={<AppLayout/>}><Route path="dashboard" element={<Dashboard/>}/></Route>
</Routes>
