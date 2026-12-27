import { createRoot } from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'
import AppRoutes from './routes/AppRoutes'
import { AuthProvider } from './hooks/useAuth'
import './styles/index.css'
createRoot(document.getElementById('root')!).render(<BrowserRouter><AuthProvider><AppRoutes/></AuthProvider></BrowserRouter>)
