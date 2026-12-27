import { useEffect, useState } from 'react'
import { Button, EmptyState, Loading, Modal } from '../components/ui'
import { getHealth } from '../services/api'

export default function Dashboard() {
  const [api, setApi] = useState<string>()
  const [open, setOpen] = useState(false)
  useEffect(() => { getHealth().then(h => setApi(`Máy chủ: ${h.status}`)).catch(() => setApi('Không kết nối được máy chủ. Hãy chạy backend ở cổng 8000.')) }, [])
  return <div className="grid max-w-2xl gap-4"><h1 className="text-3xl">Tổng quan</h1>
    {api ? <p role="status">{api}</p> : <Loading/>}
    <EmptyState title="Chưa có bài học" hint="Hệ thống bài học thuộc giai đoạn sau."/>
    <Button variant="ghost" onClick={() => setOpen(true)}>Xem lộ trình</Button>
    <Modal open={open} title="Lộ trình" onClose={() => setOpen(false)}>Tiếp theo: tài khoản và cơ sở dữ liệu.</Modal></div>
}
