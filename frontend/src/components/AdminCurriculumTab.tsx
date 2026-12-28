import { useCallback, useEffect, useState, type FormEvent } from 'react'
import { Button, Card, Input, Loading } from './ui'
import { api } from '../services/api'

interface AdminLang {
  code: string
  name: string
  native_name: string
  flag_emoji: string
  proficiency_system: string
  is_active: boolean
  sort_order: number
}

interface AdminLevel {
  id: number
  language_code: string
  code: string
  name: string
  framework: string
  sort_order: number
  is_active: boolean
}

interface AdminCurriculum {
  id: number
  slug: string
  language_code: string
  level_id: number
  level_code: string
  title: string
  estimated_hours: number
  status: 'draft' | 'review' | 'published' | 'archived'
}

interface AdminCurriculumAnalytics {
  summary: {
    active_languages: number
    total_levels: number
    published_curricula: number
    published_lessons: number
    enrolled_learners: number
    total_enrollments: number
    total_submissions: number
    pass_rate_percent: number
  }
  top_curricula: Array<{ id: number; title: string; language_code: string; enrollments: number }>
  popular_lessons: Array<{ id: number; title: string; learners: number; completed: number; completion_rate_percent: number }>
  high_error_lessons: Array<{ id: number; title: string; attempts: number; failed_attempts: number; average_score_percent: number }>
}

export default function AdminCurriculumTab() {
  const [langs, setLangs] = useState<AdminLang[]>([])
  const [levels, setLevels] = useState<AdminLevel[]>([])
  const [curricula, setCurricula] = useState<AdminCurriculum[]>([])
  const [analytics, setAnalytics] = useState<AdminCurriculumAnalytics | null>(null)
  const [loading, setLoading] = useState(true)
  const [busy, setBusy] = useState(false)
  const [msg, setMsg] = useState<{ ok: boolean; text: string } | null>(null)
  const [formLang, setFormLang] = useState('en')

  const load = useCallback(async () => {
    setLoading(true)
    try {
      const [lg, lv, cu, an] = await Promise.all([
        api<AdminLang[]>('/admin/curriculum/languages'),
        api<AdminLevel[]>('/admin/curriculum/levels'),
        api<AdminCurriculum[]>('/admin/curriculum/curricula'),
        api<AdminCurriculumAnalytics>('/admin/curriculum/analytics'),
      ])
      setLangs(lg)
      setLevels(lv)
      setCurricula(cu)
      setAnalytics(an)
    } catch (e) {
      setMsg({ ok: false, text: (e as Error).message })
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => { load() }, [load])

  const act = async (job: () => Promise<void>, okText: string) => {
    setBusy(true)
    setMsg(null)
    try {
      await job()
      setMsg({ ok: true, text: okText })
      await load()
    } catch (e) {
      setMsg({ ok: false, text: (e as Error).message })
    } finally {
      setBusy(false)
    }
  }

  const createCurriculum = (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    const fd = new FormData(e.currentTarget)
    const form = e.currentTarget
    act(async () => {
      await api('/admin/curriculum/curricula', 'POST', {
        language_code: String(fd.get('language_code')),
        level_id: Number(fd.get('level_id')),
        title: String(fd.get('title')),
        description: String(fd.get('description') || ''),
        estimated_hours: Number(fd.get('estimated_hours') || 10),
        status: String(fd.get('status') || 'draft'),
      })
      form.reset()
    }, 'Đã tạo giáo trình mới.')
  }

  const matchingLevels = levels.filter(l => l.language_code === formLang)

  if (loading) return <Loading />

  return (
    <div className="grid gap-5">
      {msg && (
        <p role={msg.ok ? 'status' : 'alert'} className={`rounded-xl p-3 text-sm ${msg.ok ? 'bg-emerald-500/10 text-emerald-700 dark:text-emerald-300' : 'bg-red-500/10 text-red-600'}`}>
          {msg.text}
        </p>
      )}

      {/* Analytics Summary */}
      {analytics && (
        <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
          <Card><p className="text-xs text-muted">Ngôn ngữ hoạt động</p><p className="text-2xl font-bold">{analytics.summary.active_languages}</p></Card>
          <Card><p className="text-xs text-muted">Trình độ / Giáo trình</p><p className="text-2xl font-bold">{analytics.summary.total_levels} / {analytics.summary.published_curricula}</p></Card>
          <Card><p className="text-xs text-muted">Học viên đăng ký</p><p className="text-2xl font-bold">{analytics.summary.enrolled_learners}</p></Card>
          <Card><p className="text-xs text-muted">Tỷ lệ đạt bài tập</p><p className="text-2xl font-bold">{analytics.summary.pass_rate_percent}% ({analytics.summary.total_submissions} lượt)</p></Card>
        </div>
      )}

      {/* Languages Management */}
      <Card>
        <h2 className="mb-3 text-lg font-bold">Quản lý Ngôn ngữ ({langs.length})</h2>
        <div className="grid gap-2 sm:grid-cols-2">
          {langs.map(l => (
            <div key={l.code} className="flex items-center justify-between gap-2 rounded-xl border border-line p-3">
              <div>
                <p className="font-semibold">{l.flag_emoji} {l.name} ({l.code})</p>
                <p className="text-xs text-muted">{l.proficiency_system}</p>
              </div>
              <Button
                variant="ghost"
                disabled={busy}
                onClick={() => act(() => api(`/admin/curriculum/languages/${l.code}`, 'PATCH', { is_active: !l.is_active }).then(() => {}), `Đã ${l.is_active ? 'tắt' : 'bật'} ${l.name}.`)}
              >
                {l.is_active ? 'Đang bật' : 'Đang tắt'}
              </Button>
            </div>
          ))}
        </div>
      </Card>

      {/* Create Curriculum */}
      <Card>
        <h2 className="mb-3 text-lg font-bold">Tạo Giáo trình mới</h2>
        <form onSubmit={createCurriculum} className="grid gap-3 sm:grid-cols-2">
          <label className="grid gap-1 text-sm font-medium">
            Ngôn ngữ
            <select
              name="language_code"
              value={formLang}
              onChange={e => setFormLang(e.target.value)}
              className="min-h-11 rounded-xl border border-line bg-surface px-3"
            >
              {langs.map(l => <option key={l.code} value={l.code}>{l.flag_emoji} {l.name}</option>)}
            </select>
          </label>
          <label className="grid gap-1 text-sm font-medium">
            Trình độ
            <select name="level_id" required className="min-h-11 rounded-xl border border-line bg-surface px-3">
              {matchingLevels.map(lv => <option key={lv.id} value={lv.id}>{lv.name} ({lv.framework})</option>)}
            </select>
          </label>
          <Input name="title" label="Tên giáo trình" required minLength={3} maxLength={180} />
          <Input name="estimated_hours" label="Thời lượng (giờ)" type="number" min={1} max={500} defaultValue={12} />
          <Input name="description" label="Mô tả ngắn" maxLength={500} />
          <label className="grid gap-1 text-sm font-medium">
            Trạng thái
            <select name="status" defaultValue="draft" className="min-h-11 rounded-xl border border-line bg-surface px-3">
              <option value="draft">Bản nháp (Draft)</option>
              <option value="review">Chờ kiểm định (Review)</option>
              <option value="published">Xuất bản (Published)</option>
              <option value="archived">Lưu trữ (Archived)</option>
            </select>
          </label>
          <div className="sm:col-span-2">
            <Button type="submit" disabled={busy}>Tạo giáo trình</Button>
          </div>
        </form>
      </Card>

      {/* Curricula List & Publish Controls */}
      <Card>
        <h2 className="mb-3 text-lg font-bold">Danh sách Giáo trình ({curricula.length})</h2>
        <div className="grid gap-2">
          {curricula.map(c => (
            <div key={c.id} className="flex flex-wrap items-center justify-between gap-2 rounded-xl border border-line p-3 text-sm">
              <div>
                <p className="font-semibold">[{c.language_code.toUpperCase()} · {c.level_code}] {c.title}</p>
                <p className="text-xs text-muted">Slug: {c.slug} · ~{c.estimated_hours}h · Trạng thái: <strong>{c.status}</strong></p>
              </div>
              <div className="flex flex-wrap gap-2">
                <button
                  type="button"
                  disabled={busy}
                  onClick={() => act(async () => {
                    const rep = await api<{ passed: boolean; issue_count: number }>(`/admin/curriculum/curricula/${c.id}/validate`, 'POST')
                    if (!rep.passed) throw new Error(`Chưa đạt kiểm định (${rep.issue_count} lỗi).`)
                  }, `Giáo trình "${c.title}" đạt 100% kiểm định chất lượng!`)}
                  className="rounded-lg border border-brand px-2.5 py-1 text-xs font-medium text-brand"
                >
                  Kiểm định
                </button>
                {(['draft', 'review', 'published', 'archived'] as const).map(st => (
                  <button
                    key={st}
                    type="button"
                    disabled={busy || c.status === st}
                    onClick={() => act(() => api(`/admin/curriculum/curricula/${c.id}`, 'PATCH', { status: st }).then(() => {}), `Đã chuyển trạng thái sang ${st}.`)}
                    className={`rounded-lg border px-2.5 py-1 text-xs font-medium ${c.status === st ? 'border-brand bg-brand text-on-brand' : 'border-line'}`}
                  >
                    {st}
                  </button>
                ))}
              </div>
            </div>
          ))}
        </div>
      </Card>

      {/* High-error lessons */}
      {analytics && analytics.high_error_lessons.length > 0 && (
        <Card>
          <h2 className="mb-2 text-lg font-bold">Bài học có điểm trung bình thấp cần rà soát</h2>
          <div className="grid gap-1 text-sm">
            {analytics.high_error_lessons.map(item => (
              <div key={item.id} className="flex justify-between border-b border-line py-1 last:border-0">
                <span>{item.title}</span>
                <span className="text-muted">TB: {item.average_score_percent}% ({item.failed_attempts}/{item.attempts} chưa đạt)</span>
              </div>
            ))}
          </div>
        </Card>
      )}
    </div>
  )
}
