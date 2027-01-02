import { useState } from 'react'
import { Link, Navigate } from 'react-router-dom'
import { Loading, buttonClass } from '../components/ui'
import Bear from '../components/Bear'
import { useAuth } from '../hooks/useAuth'
import { TRACKS } from '../utils/placeholder'

const greetings = ['Hello!', '你好！', 'こんにちは！', '안녕하세요!', 'Bonjour !', 'Hallo!', '¡Hola!']
export default function Landing() {
  const { user, loading } = useAuth()
  const [i, setI] = useState(0)
  if (loading) return <Loading/>
  if (user) return <Navigate to="/dashboard" replace/>
  const track = TRACKS[i]
  return <div className="welcome">
    <section className="intro">
      <div>
        <h1>Mỗi ngôn ngữ,<br/><span>một hành trình.</span></h1>
        <p>Chọn trình độ của bạn, học từ mới trong từng bài và ôn lại khi đến hạn.</p>
        <Link to="/register" className={buttonClass()}>Tạo tài khoản <span className="ml-5">→</span></Link>
      </div>
      <div className="illustration"><Bear/><span className="bubble" aria-live="polite">{greetings[i]}</span></div>
    </section>
    <section className="explore">
      <h2>Khám phá lộ trình</h2>
      <div className="language-options">{TRACKS.map((x,n)=><button key={x.name} aria-pressed={n===i} onClick={()=>setI(n)}>{x.name}</button>)}</div>
      <div className="levels" aria-live="polite"><strong>{track.framework}</strong>
        <ol>{track.levels.map(l=><li key={l}>{l}</li>)}</ol>
      </div>
    </section>
  </div>
}
