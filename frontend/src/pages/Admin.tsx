import { useCallback, useEffect, useState, type FormEvent } from 'react'
import { Button, Card, EmptyState, Input, Loading, Toast } from '../components/ui'
import AdminCurriculumTab from '../components/AdminCurriculumTab'
import { useAuth } from '../hooks/useAuth'
import { api } from '../services/api'
import type {
  AdminDashboardData,
  AdminUserItem,
  AuditLogItem,
  CMSCourse,
  CMSQuestion,
  CMSSkill,
  CMSVocab,
  PublishStatus,
} from '../types/admin'

type SectionId =
  | 'dashboard'
  | 'curricula_v2'
  | 'users'
  | 'courses'
  | 'vocabulary'
  | 'grammar'
  | 'listening'
  | 'reading'
  | 'questions'
  | 'placement'
  | 'ai_tutor'
  | 'gamification'
  | 'notifications'
  | 'audit_logs'
  | 'settings'

const SECTIONS: { id: SectionId; label: string; adminOnly?: boolean }[] = [
  { id: 'dashboard', label: 'Dashboard' },
  { id: 'curricula_v2', label: 'Giáo trình (7 ngôn ngữ)' },
  { id: 'users', label: 'Người dùng', adminOnly: true },
  { id: 'courses', label: 'Khóa học & Bài học' },
  { id: 'vocabulary', label: 'Từ vựng' },
  { id: 'grammar', label: 'Ngữ pháp' },
  { id: 'listening', label: 'Nghe' },
  { id: 'reading', label: 'Đọc' },
  { id: 'questions', label: 'Ngân hàng câu hỏi' },
  { id: 'placement', label: 'Placement Test' },
  { id: 'ai_tutor', label: 'AI Tutor', adminOnly: true },
  { id: 'gamification', label: 'Gamification', adminOnly: true },
  { id: 'notifications', label: 'Thông báo', adminOnly: true },
  { id: 'audit_logs', label: 'Activity Logs', adminOnly: true },
  { id: 'settings', label: 'Cài đặt hệ thống', adminOnly: true },
]

const STATUS_BADGE: Record<PublishStatus, string> = {
  draft: 'border border-line text-muted',
  published: 'bg-brand text-on-brand',
  archived: 'bg-honey text-[#0f1d33]',
}

const formatDT = (iso: string | null) =>
  iso ? new Date(iso).toLocaleString('vi-VN', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' }) : '—'

export default function Admin() {
  const { user } = useAuth()
  const [section, setSection] = useState<SectionId>('dashboard')
  const [days, setDays] = useState(30)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [toast, setToast] = useState('')

  // Data slices
  const [dash, setDash] = useState<AdminDashboardData>()
  const [users, setUsers] = useState<{ items: AdminUserItem[]; total: number }>()
  const [userSearch, setUserSearch] = useState('')
  const [courses, setCourses] = useState<{ items: CMSCourse[]; total: number }>()
  const [vocabs, setVocabs] = useState<{ items: CMSVocab[]; total: number }>()
  const [skills, setSkills] = useState<{ items: CMSSkill[]; total: number }>()
  const [questions, setQuestions] = useState<{ items: CMSQuestion[]; total: number }>()
  const [placement, setPlacement] = useState<Record<string, unknown>>()
  const [aiOverview, setAiOverview] = useState<Record<string, unknown>>()
  const [gamOverview, setGamOverview] = useState<Record<string, unknown>>()
  const [notifOverview, setNotifOverview] = useState<Record<string, unknown>>()
  const [logs, setLogs] = useState<{ items: AuditLogItem[]; total: number }>()
  const [sysSettings, setSysSettings] = useState<Record<string, unknown>>()

  const showToast = (msg: string) => {
    setToast(msg)
    window.setTimeout(() => setToast(prev => (prev === msg ? '' : prev)), 3000)
  }

  const loadSection = useCallback(async () => {
    setLoading(true)
    setError('')
    try {
      if (section === 'dashboard') setDash(await api<AdminDashboardData>(`/admin/dashboard?days=${days}`))
      else if (section === 'users')
        setUsers(await api(`/admin/users?search=${encodeURIComponent(userSearch)}&limit=30`))
      else if (section === 'courses') setCourses(await api('/admin/courses?limit=30'))
      else if (section === 'vocabulary') setVocabs(await api('/admin/vocabularies?limit=30'))
      else if (section === 'grammar' || section === 'listening' || section === 'reading')
        setSkills(await api(`/admin/skills/${section}?limit=30`))
      else if (section === 'questions') setQuestions(await api('/admin/questions?bank_type=practice&limit=30'))
      else if (section === 'placement') {
        const [ov, qs] = await Promise.all([
          api<Record<string, unknown>>('/admin/placement/overview'),
          api<{ items: CMSQuestion[]; total: number }>('/admin/questions?bank_type=placement&limit=30'),
        ])
        setPlacement(ov)
        setQuestions(qs)
      } else if (section === 'ai_tutor') setAiOverview(await api('/admin/ai-tutor/overview'))
      else if (section === 'gamification') setGamOverview(await api('/admin/gamification/overview'))
      else if (section === 'notifications') setNotifOverview(await api('/admin/notifications/overview'))
      else if (section === 'audit_logs') setLogs(await api('/admin/audit-logs?limit=40'))
      else if (section === 'settings') setSysSettings(await api('/admin/settings'))
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setLoading(false)
    }
  }, [section, days, userSearch])

  useEffect(() => {
    loadSection()
  }, [loadSection])

  if (!user || !['admin', 'content_manager', 'moderator'].includes(user.role)) {
    return (
      <div className="max-w-xl">
        <EmptyState
          title="Không có quyền truy cập khu vực Quản trị"
          hint="Trang này chỉ dành cho tài khoản Admin, Content Manager hoặc Moderator."
        />
      </div>
    )
  }

  const isAdmin = user.role === 'admin'
  const visibleSections = SECTIONS.filter(s => !s.adminOnly || isAdmin)

  const handleCreateCourse = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    const f = new FormData(e.currentTarget)
    try {
      await api('/admin/courses', 'POST', {
        code: f.get('code'),
        language: 'en',
        framework: 'CEFR',
        cefr_level: 'A1',
        title: f.get('title'),
        description: f.get('description'),
      })
      e.currentTarget.reset()
      showToast('Đã tạo khóa học nháp.')
      loadSection()
    } catch (err) {
      setError((err as Error).message)
    }
  }

  const handleCreateVocab = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    const f = new FormData(e.currentTarget)
    try {
      await api('/admin/vocabularies', 'POST', {
        language: 'en',
        cefr_level: 'A1',
        word: f.get('word'),
        reading: f.get('reading'),
        pos: f.get('pos'),
        meaning: f.get('meaning'),
        example: f.get('example'),
        topic: f.get('topic'),
      })
      e.currentTarget.reset()
      showToast('Đã thêm từ vựng mới.')
      loadSection()
    } catch (err) {
      setError((err as Error).message)
    }
  }

  const handleCreateSkill = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    const f = new FormData(e.currentTarget)
    const lines = String(f.get('transcript') || '')
      .split('\n')
      .map(s => s.trim())
      .filter(Boolean)
    try {
      await api(`/admin/skills/${section}`, 'POST', {
        language: 'en',
        cefr_level: 'A1',
        title: f.get('title'),
        topic: f.get('topic'),
        explanation: f.get('explanation') || '',
        audio_url: f.get('audio_url') || '',
        transcript: lines,
        examples: lines,
        questions: [],
      })
      e.currentTarget.reset()
      showToast('Đã tạo nội dung kỹ năng (nháp).')
      loadSection()
    } catch (err) {
      setError((err as Error).message)
    }
  }

  const handleCreateQuestion = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    const f = new FormData(e.currentTarget)
    const options = String(f.get('options') || '')
      .split('|')
      .map(s => s.trim())
      .filter(Boolean)
    try {
      await api('/admin/questions', 'POST', {
        bank_type: section === 'placement' ? 'placement' : 'practice',
        language: 'en',
        cefr_level: 'A1',
        skill: f.get('skill'),
        difficulty: Number(f.get('difficulty') || 1),
        prompt: f.get('prompt'),
        options,
        correct_answer: f.get('correct_answer'),
        explanation: f.get('explanation') || '',
      })
      e.currentTarget.reset()
      showToast('Đã thêm câu hỏi vào ngân hàng.')
      loadSection()
    } catch (err) {
      setError((err as Error).message)
    }
  }

  const handleBroadcast = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    if (!window.confirm('Gửi thông báo hệ thống tới tất cả tài khoản đang hoạt động?')) return
    const f = new FormData(e.currentTarget)
    try {
      const r = await api<{ sent: number }>('/admin/notifications/system-broadcast', 'POST', {
        title: f.get('title'),
        message: f.get('message'),
        link: f.get('link') || '/dashboard',
      })
      e.currentTarget.reset()
      showToast(`Đã gửi thông báo hệ thống tới ${r.sent} người dùng.`)
      loadSection()
    } catch (err) {
      setError((err as Error).message)
    }
  }

  const handleXpAdjust = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    if (!window.confirm('Xác nhận điều chỉnh XP cho tài khoản này? Thao tác sẽ được ghi vào Audit Log.')) return
    const f = new FormData(e.currentTarget)
    try {
      await api('/admin/gamification/xp-adjust', 'POST', {
        user_id: Number(f.get('user_id')),
        amount: Number(f.get('amount')),
        reason: f.get('reason'),
      })
      e.currentTarget.reset()
      showToast('Đã điều chỉnh XP và ghi nhận Audit Log.')
      loadSection()
    } catch (err) {
      setError((err as Error).message)
    }
  }

  return (
    <div className="grid max-w-6xl gap-5">
      <header className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <div className="flex items-center gap-2">
            <h1 className="text-3xl">BEARLINGO Admin Panel</h1>
            <span className="rounded-full bg-brand px-3 py-0.5 text-xs font-semibold uppercase text-on-brand">
              {user.role}
            </span>
          </div>
          <p className="text-sm text-muted">
            Quản trị người dùng, nội dung học tập, ngân hàng câu hỏi, AI Tutor, Gamification và nhật ký kiểm toán.
          </p>
        </div>
        <Button variant="ghost" onClick={loadSection}>
          Làm mới dữ liệu
        </Button>
      </header>

      <div className="grid gap-5 lg:grid-cols-[15rem_1fr]">
        {/* Admin Sidebar */}
        <nav
          aria-label="Menu quản trị"
          className="flex gap-1.5 overflow-x-auto pb-1 lg:flex-col lg:overflow-visible"
        >
          {visibleSections.map(s => (
            <button
              key={s.id}
              type="button"
              aria-current={section === s.id ? 'page' : undefined}
              onClick={() => setSection(s.id)}
              className={`min-h-11 whitespace-nowrap rounded-xl border px-3 text-left text-sm font-medium ${
                section === s.id
                  ? 'border-brand bg-brand text-on-brand'
                  : 'border-line bg-surface text-ink hover:bg-bg'
              }`}
            >
              {s.label}
            </button>
          ))}
        </nav>

        {/* Active Admin Module */}
        <section className="grid content-start gap-4">
          {error && (
            <div role="alert" className="rounded-xl border border-red-300 bg-surface p-3 text-sm text-red-700">
              {error}
            </div>
          )}
          {loading && <Loading />}

          {/* 13.2 DASHBOARD */}
          {section === 'dashboard' && dash && (
            <div className="grid gap-4">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <h2 className="text-xl">Thống kê hệ thống thực tế</h2>
                <select
                  aria-label="Khoảng thời gian"
                  value={days}
                  onChange={e => setDays(Number(e.target.value))}
                  className="min-h-11 rounded-xl border border-line bg-surface px-3 text-sm"
                >
                  <option value={7}>7 ngày qua</option>
                  <option value={30}>30 ngày qua</option>
                  <option value={90}>90 ngày qua</option>
                </select>
              </div>
              <div className="grid grid-cols-2 gap-3 md:grid-cols-3">
                <Card><p className="text-xs text-muted">Tổng người dùng</p><p className="font-display text-3xl tabular-nums">{dash.users.total}</p><p className="text-xs text-muted">Mới: {dash.users.new} · Hoạt động: {dash.users.active}</p></Card>
                <Card><p className="text-xs text-muted">Nội dung quản lý (CMS)</p><p className="font-display text-3xl tabular-nums">{dash.content.total_managed_items}</p><p className="text-xs text-muted">Bài A1 chính thức: {dash.content.official_a1_lessons}</p></Card>
                <Card><p className="text-xs text-muted">Tổng lượt học</p><p className="font-display text-3xl tabular-nums">{dash.learning.total_activities}</p><p className="text-xs text-muted">Xong bài: {dash.learning.lessons_completed} · Xếp lớp: {dash.learning.placements_completed}</p></Card>
                <Card><p className="text-xs text-muted">AI Tutor</p><p className="font-display text-3xl tabular-nums">{dash.ai_tutor.total_requests}</p><p className="text-xs text-muted">Gần đây: {dash.ai_tutor.recent_requests} · Lỗi: {dash.ai_tutor.recent_errors}</p></Card>
                <Card><p className="text-xs text-muted">Gamification XP</p><p className="font-display text-3xl tabular-nums">{dash.gamification.total_xp_awarded}</p><p className="text-xs text-muted">Huy hiệu mở: {dash.gamification.achievements_unlocked} · Streak: {dash.gamification.active_streaks}</p></Card>
                <Card><p className="text-xs text-muted">Thông báo & Nhắc học</p><p className="font-display text-3xl tabular-nums">{dash.notifications.total}</p><p className="text-xs text-muted">Chưa đọc: {dash.notifications.unread} · Nhắc bật: {dash.notifications.reminders_enabled}</p></Card>
              </div>
            </div>
          )}

          {/* 13.3 USER MANAGEMENT */}
          {section === 'users' && users && (
            <div className="grid gap-4">
              <div className="flex flex-wrap items-end gap-2">
                <div className="min-w-60 flex-1">
                  <Input
                    label="Tìm người dùng (email hoặc tên)"
                    value={userSearch}
                    onChange={e => setUserSearch(e.target.value)}
                  />
                </div>
                <Button variant="ghost" onClick={loadSection}>Tìm</Button>
              </div>
              <Card>
                <div className="overflow-x-auto">
                  <table className="w-full text-left text-sm">
                    <thead>
                      <tr className="border-b border-line text-xs text-muted">
                        <th className="py-2 pr-2">ID</th>
                        <th className="py-2 pr-2">Người dùng</th>
                        <th className="py-2 pr-2">Vai trò</th>
                        <th className="py-2 pr-2">Trạng thái</th>
                        <th className="py-2 pr-2">Hoạt động gần nhất</th>
                        <th className="py-2">Thao tác</th>
                      </tr>
                    </thead>
                    <tbody>
                      {users.items.map(u => (
                        <tr key={u.id} className="border-b border-line/60">
                          <td className="py-2 pr-2 font-mono">{u.id}</td>
                          <td className="py-2 pr-2">
                            <strong>{u.display_name}</strong>
                            <span className="block text-xs text-muted">{u.email}</span>
                          </td>
                          <td className="py-2 pr-2">
                            <select
                              aria-label={`Vai trò của ${u.email}`}
                              value={u.role}
                              onChange={async e => {
                                const nextRole = e.target.value
                                if (!window.confirm(`Đổi vai trò ${u.email} thành ${nextRole}?`)) return
                                try {
                                  await api(`/admin/users/${u.id}/role`, 'PATCH', { role: nextRole })
                                  showToast('Đã cập nhật vai trò.')
                                  loadSection()
                                } catch (err) {
                                  setError((err as Error).message)
                                }
                              }}
                              className="min-h-9 rounded-lg border border-line bg-surface px-2 text-xs"
                            >
                              <option value="user">user</option>
                              <option value="content_manager">content_manager</option>
                              <option value="moderator">moderator</option>
                              <option value="admin">admin</option>
                            </select>
                          </td>
                          <td className="py-2 pr-2 text-xs">
                            {u.is_active ? 'Hoạt động' : 'Đã khóa'}
                          </td>
                          <td className="py-2 pr-2 font-mono text-xs text-muted">{formatDT(u.last_active_at)}</td>
                          <td className="py-2">
                            <Button
                              variant="ghost"
                              className="px-3 text-xs"
                              onClick={async () => {
                                const next = !u.is_active
                                if (!window.confirm(`${next ? 'Mở khóa' : 'Khóa'} tài khoản ${u.email}?`)) return
                                try {
                                  await api(`/admin/users/${u.id}/status`, 'PATCH', {
                                    is_active: next,
                                    reason: 'Thao tác từ Admin Panel',
                                  })
                                  showToast(next ? 'Đã mở khóa tài khoản.' : 'Đã khóa tài khoản.')
                                  loadSection()
                                } catch (err) {
                                  setError((err as Error).message)
                                }
                              }}
                            >
                              {u.is_active ? 'Khóa' : 'Mở khóa'}
                            </Button>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </Card>
            </div>
          )}

          {/* 13.4 COURSE MANAGEMENT */}
          {section === 'courses' && courses && (
            <div className="grid gap-4">
              <Card>
                <h2 className="mb-3 text-lg">Tạo khóa học mới (English A1)</h2>
                <form onSubmit={handleCreateCourse} className="grid gap-3 sm:grid-cols-2">
                  <Input name="code" label="Mã khóa học" required placeholder="en-a1-extra" />
                  <Input name="title" label="Tên khóa học" required placeholder="Tiếng Anh A1 – Giao tiếp" />
                  <div className="sm:col-span-2">
                    <Input name="description" label="Mô tả (bắt buộc trước khi xuất bản)" />
                  </div>
                  <Button type="submit">Tạo bản nháp</Button>
                </form>
              </Card>
              {courses.items.length === 0 ? (
                <EmptyState title="Chưa có khóa học CMS" hint="Tạo khóa học đầu tiên ở biểu mẫu phía trên." />
              ) : (
                <div className="grid gap-3">
                  {courses.items.map(c => (
                    <Card key={c.id}>
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <div>
                          <span className={`rounded-full px-2.5 py-0.5 text-xs font-semibold ${STATUS_BADGE[c.status]}`}>
                            {c.status}
                          </span>
                          <h3 className="mt-1 font-display text-lg">{c.title} ({c.code})</h3>
                          <p className="text-sm text-muted">{c.description || 'Chưa có mô tả'}</p>
                        </div>
                        <div className="flex flex-wrap gap-2">
                          <Button
                            variant="ghost"
                            onClick={async () => {
                              const next = c.status === 'published' ? 'draft' : 'published'
                              try {
                                await api(`/admin/courses/${c.id}/status`, 'PATCH', { status: next })
                                showToast(`Đã chuyển trạng thái sang ${next}.`)
                                loadSection()
                              } catch (err) {
                                setError((err as Error).message)
                              }
                            }}
                          >
                            {c.status === 'published' ? 'Thu hồi' : 'Xuất bản'}
                          </Button>
                          <Button
                            variant="ghost"
                            onClick={async () => {
                              if (!window.confirm(`Xóa hoặc lưu trữ khóa học "${c.title}"?`)) return
                              await api(`/admin/courses/${c.id}`, 'DELETE')
                              showToast('Đã cập nhật khóa học.')
                              loadSection()
                            }}
                          >
                            Xóa / Lưu trữ
                          </Button>
                        </div>
                      </div>
                    </Card>
                  ))}
                </div>
              )}
            </div>
          )}

          {/* 13.5 VOCABULARY MANAGEMENT */}
          {section === 'vocabulary' && vocabs && (
            <div className="grid gap-4">
              <Card>
                <h2 className="mb-3 text-lg">Thêm từ vựng A1</h2>
                <form onSubmit={handleCreateVocab} className="grid gap-3 sm:grid-cols-3">
                  <Input name="word" label="Từ tiếng Anh" required />
                  <Input name="reading" label="Phiên âm IPA" />
                  <Input name="pos" label="Loại từ" />
                  <Input name="meaning" label="Nghĩa tiếng Việt" required />
                  <Input name="topic" label="Chủ đề" />
                  <Input name="example" label="Câu ví dụ A1" />
                  <Button type="submit">Thêm từ (nháp)</Button>
                </form>
              </Card>
              {vocabs.items.length === 0 ? (
                <EmptyState title="Chưa có từ vựng CMS" hint="Thêm từ mới bằng biểu mẫu trên." />
              ) : (
                <div className="grid gap-2">
                  {vocabs.items.map(v => (
                    <Card key={v.id}>
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <div>
                          <span className={`rounded-full px-2 py-0.5 text-xs font-semibold ${STATUS_BADGE[v.status]}`}>{v.status}</span>
                          <p className="mt-1 font-semibold">{v.word} <span className="font-normal text-muted">{v.reading} · {v.meaning}</span></p>
                        </div>
                        <div className="flex gap-2">
                          <Button variant="ghost" onClick={async () => { await api(`/admin/vocabularies/${v.id}/status`, 'PATCH', { status: v.status === 'published' ? 'draft' : 'published' }); loadSection() }}>
                            {v.status === 'published' ? 'Thu hồi' : 'Xuất bản'}
                          </Button>
                          <Button variant="ghost" onClick={async () => { if (!window.confirm(`Xóa/lưu trữ từ "${v.word}"?`)) return; await api(`/admin/vocabularies/${v.id}`, 'DELETE'); loadSection() }}>
                            Xóa
                          </Button>
                        </div>
                      </div>
                    </Card>
                  ))}
                </div>
              )}
            </div>
          )}

          {/* 13.6 GRAMMAR / LISTENING / READING */}
          {(section === 'grammar' || section === 'listening' || section === 'reading') && skills && (
            <div className="grid gap-4">
              <Card>
                <h2 className="mb-3 text-lg">Tạo nội dung {section.toUpperCase()} (A1)</h2>
                <form onSubmit={handleCreateSkill} className="grid gap-3">
                  <div className="grid gap-3 sm:grid-cols-2">
                    <Input name="title" label="Tiêu đề" required />
                    <Input name="topic" label="Chủ đề" />
                  </div>
                  {section === 'grammar' && <Input name="explanation" label="Giải thích ngữ pháp" />}
                  {section === 'listening' && <Input name="audio_url" label="Audio URL (https://)" placeholder="https://..." />}
                  <label className="grid gap-1 text-sm font-medium">
                    {section === 'grammar' ? 'Các ví dụ (mỗi dòng 1 câu)' : 'Transcript / Nội dung bài đọc (mỗi dòng 1 câu)'}
                    <textarea name="transcript" rows={3} className="rounded-xl border border-line bg-surface p-3 font-normal" />
                  </label>
                  <div><Button type="submit">Lưu bản nháp</Button></div>
                </form>
              </Card>
              {skills.items.length === 0 ? (
                <EmptyState title={`Chưa có nội dung ${section}`} hint="Tạo bản nháp phía trên rồi xuất bản khi hoàn thiện." />
              ) : (
                skills.items.map(item => (
                  <Card key={item.id}>
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <div>
                        <span className={`rounded-full px-2 py-0.5 text-xs font-semibold ${STATUS_BADGE[item.status]}`}>{item.status}</span>
                        <h3 className="mt-1 font-display text-lg">{item.title}</h3>
                        <p className="text-xs text-muted">{item.topic || 'Chưa gắn chủ đề'}</p>
                      </div>
                      <div className="flex gap-2">
                        <Button variant="ghost" onClick={async () => { try { await api(`/admin/skills/${section}/${item.id}/status`, 'PATCH', { status: item.status === 'published' ? 'draft' : 'published' }); loadSection() } catch (e) { setError((e as Error).message) } }}>
                          {item.status === 'published' ? 'Thu hồi' : 'Xuất bản'}
                        </Button>
                        <Button variant="ghost" onClick={async () => { if (!window.confirm(`Xóa/lưu trữ "${item.title}"?`)) return; await api(`/admin/skills/${section}/${item.id}`, 'DELETE'); loadSection() }}>
                          Xóa
                        </Button>
                      </div>
                    </div>
                  </Card>
                ))
              )}
            </div>
          )}

          {/* 13.7 QUESTION BANK & PLACEMENT */}
          {(section === 'questions' || section === 'placement') && (
            <div className="grid gap-4">
              {section === 'placement' && placement && (
                <Card>
                  <h2 className="mb-2 text-lg">Cấu trúc Placement Test hiện hành</h2>
                  <pre className="overflow-x-auto rounded-xl bg-bg p-3 text-xs">{JSON.stringify(placement, null, 2)}</pre>
                </Card>
              )}
              <Card>
                <h2 className="mb-3 text-lg">
                  Thêm câu hỏi ({section === 'placement' ? 'Placement Test' : 'Ngân hàng luyện tập'})
                </h2>
                <form onSubmit={handleCreateQuestion} className="grid gap-3 sm:grid-cols-2">
                  <label className="grid gap-1 text-sm font-medium">
                    Kỹ năng
                    <select name="skill" className="min-h-11 rounded-xl border border-line bg-surface px-3">
                      <option value="vocabulary">vocabulary</option>
                      <option value="grammar">grammar</option>
                      <option value="listening">listening</option>
                      <option value="reading">reading</option>
                    </select>
                  </label>
                  <Input name="difficulty" label="Độ khó (1–3)" type="number" min={1} max={3} defaultValue={1} />
                  <div className="sm:col-span-2"><Input name="prompt" label="Đề câu hỏi" required /></div>
                  <Input name="options" label="Các lựa chọn (phân tách bằng |)" placeholder="am | is | are" />
                  <Input name="correct_answer" label="Đáp án đúng" required />
                  <div className="sm:col-span-2"><Input name="explanation" label="Giải thích" /></div>
                  <Button type="submit">Lưu câu hỏi nháp</Button>
                </form>
              </Card>
              {questions && questions.items.map(q => (
                <Card key={q.id}>
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <div>
                      <span className={`rounded-full px-2 py-0.5 text-xs font-semibold ${STATUS_BADGE[q.status]}`}>{q.status}</span>
                      <span className="ml-2 text-xs text-muted">{q.skill} · Độ khó {q.difficulty}</span>
                      <p className="mt-1 font-medium">{q.prompt}</p>
                      <p className="text-xs text-muted">Đáp án: {q.correct_answer}</p>
                    </div>
                    <div className="flex gap-2">
                      <Button variant="ghost" onClick={async () => { try { await api(`/admin/questions/${q.id}/status`, 'PATCH', { status: q.status === 'published' ? 'draft' : 'published' }); loadSection() } catch (e) { setError((e as Error).message) } }}>
                        {q.status === 'published' ? 'Thu hồi' : 'Xuất bản'}
                      </Button>
                      <Button variant="ghost" onClick={async () => { if (!window.confirm('Xóa/lưu trữ câu hỏi này?')) return; await api(`/admin/questions/${q.id}`, 'DELETE'); loadSection() }}>
                        Xóa
                      </Button>
                    </div>
                  </div>
                </Card>
              ))}
            </div>
          )}

          {/* 13.8 AI TUTOR MANAGEMENT */}
          {section === 'ai_tutor' && aiOverview && (
            <Card>
              <h2 className="mb-2 text-xl">Quản trị AI Tutor (An toàn, không lộ API Key / hội thoại riêng)</h2>
              <pre className="overflow-x-auto rounded-xl bg-bg p-3 text-xs">{JSON.stringify(aiOverview, null, 2)}</pre>
            </Card>
          )}

          {/* 13.8 GAMIFICATION MANAGEMENT */}
          {section === 'gamification' && gamOverview && (
            <div className="grid gap-4">
              <Card>
                <h2 className="mb-3 text-lg">Điều chỉnh XP có kiểm toán (Audit Log)</h2>
                <form onSubmit={handleXpAdjust} className="grid gap-3 sm:grid-cols-3">
                  <Input name="user_id" label="User ID" type="number" required />
                  <Input name="amount" label="Số XP (-1000..1000)" type="number" required />
                  <Input name="reason" label="Lý do điều chỉnh" required />
                  <Button type="submit">Áp dụng điều chỉnh</Button>
                </form>
              </Card>
              <Card>
                <h2 className="mb-2 text-lg">Tổng quan Gamification & Giao dịch XP đáng chú ý</h2>
                <pre className="overflow-x-auto rounded-xl bg-bg p-3 text-xs">{JSON.stringify(gamOverview, null, 2)}</pre>
              </Card>
            </div>
          )}

          {/* 13.9 NOTIFICATIONS MANAGEMENT */}
          {section === 'notifications' && notifOverview && (
            <div className="grid gap-4">
              <Card>
                <h2 className="mb-3 text-lg">Gửi thông báo hệ thống (Broadcast)</h2>
                <form onSubmit={handleBroadcast} className="grid gap-3">
                  <Input name="title" label="Tiêu đề" required />
                  <Input name="message" label="Nội dung thông báo" required />
                  <Input name="link" label="Đường dẫn nội bộ" defaultValue="/dashboard" />
                  <div><Button type="submit">Gửi thông báo hệ thống</Button></div>
                </form>
              </Card>
              <Card>
                <h2 className="mb-2 text-lg">Thống kê thông báo & Scheduler</h2>
                <pre className="overflow-x-auto rounded-xl bg-bg p-3 text-xs">{JSON.stringify(notifOverview, null, 2)}</pre>
              </Card>
            </div>
          )}

          {/* 13.9 ACTIVITY / AUDIT LOGS */}
          {section === 'audit_logs' && logs && (
            <Card>
              <h2 className="mb-3 text-xl">Nhật ký kiểm toán Admin (Chỉ đọc, bất biến)</h2>
              {logs.items.length === 0 ? (
                <p className="text-sm text-muted">Chưa có thao tác quản trị nào được ghi nhận.</p>
              ) : (
                <ul className="grid divide-y divide-line text-sm">
                  {logs.items.map(l => (
                    <li key={l.id} className="grid gap-0.5 py-2.5">
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <span><strong>{l.action}</strong> · {l.target_type} #{l.target_id || '—'}</span>
                        <time className="font-mono text-xs text-muted">{formatDT(l.created_at)}</time>
                      </div>
                      <span className="text-xs text-muted">Người thực hiện: {l.actor_email} · Kết quả: {l.result}</span>
                    </li>
                  ))}
                </ul>
              )}
            </Card>
          )}

          {/* SETTINGS */}
          {section === 'settings' && sysSettings && (
            <Card>
              <h2 className="mb-2 text-xl">Cấu hình vận hành (Ẩn hoàn toàn khóa bí mật)</h2>
              <pre className="overflow-x-auto rounded-xl bg-bg p-3 text-xs">{JSON.stringify(sysSettings, null, 2)}</pre>
            </Card>
          )}

          {/* PART 15 MULTILINGUAL CURRICULUM MANAGEMENT */}
          {section === 'curricula_v2' && <AdminCurriculumTab />}
        </section>
      </div>

      <Toast message={toast} />
    </div>
  )
}
