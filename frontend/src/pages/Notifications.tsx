import { useCallback, useEffect, useState, type FormEvent } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import { Button, Card, EmptyState, Loading, Toast, buttonClass } from '../components/ui'
import { api } from '../services/api'
import type {
  LearningReminder,
  NotificationItem,
  NotificationList,
  NotificationPreference,
  NotificationType,
  WeeklySummary,
} from '../types/notifications'

type TabId = 'center' | 'reminders' | 'summary'

const TYPE_LABELS: Record<NotificationType, string> = {
  learning_reminder: 'Nhắc học',
  lesson_completed: 'Hoàn thành bài',
  learning_progress: 'Tiến độ',
  review_suggestion: 'Gợi ý ôn tập',
  weekly_summary: 'Tổng kết tuần',
  system: 'Hệ thống',
}

const WEEKDAYS = [
  { id: 0, label: 'T2' },
  { id: 1, label: 'T3' },
  { id: 2, label: 'T4' },
  { id: 3, label: 'T5' },
  { id: 4, label: 'T6' },
  { id: 5, label: 'T7' },
  { id: 6, label: 'CN' },
]

const COMMON_TIMEZONES = [
  'Asia/Ho_Chi_Minh',
  'Asia/Bangkok',
  'Asia/Tokyo',
  'Asia/Seoul',
  'Asia/Singapore',
  'UTC',
  'Europe/London',
  'Europe/Paris',
  'America/New_York',
  'America/Los_Angeles',
  'Australia/Sydney',
]

const formatDateTime = (iso: string) =>
  new Date(iso).toLocaleString('vi-VN', {
    day: '2-digit',
    month: '2-digit',
    hour: '2-digit',
    minute: '2-digit',
  })

const notifyBadgeUpdate = () => window.dispatchEvent(new Event('notifications-updated'))

export default function Notifications() {
  const [params, setParams] = useSearchParams()
  const initialTab = (params.get('tab') as TabId) || 'center'
  const [tab, setTab] = useState<TabId>(['center', 'reminders', 'summary'].includes(initialTab) ? initialTab : 'center')

  // Notification Center state
  const [list, setList] = useState<NotificationList>()
  const [category, setCategory] = useState<string>('')
  const [unreadOnly, setUnreadOnly] = useState(false)
  const [loadingList, setLoadingList] = useState(true)
  const [loadingMore, setLoadingMore] = useState(false)
  const [listError, setListError] = useState('')

  // Preferences & Reminder state
  const [pref, setPref] = useState<NotificationPreference>()
  const [reminder, setReminder] = useState<LearningReminder>()
  const [loadingSettings, setLoadingSettings] = useState(true)
  const [savingSettings, setSavingSettings] = useState(false)
  const [settingsError, setSettingsError] = useState('')

  // Weekly Summary state
  const [weekOffset, setWeekOffset] = useState(0)
  const [summary, setSummary] = useState<WeeklySummary>()
  const [loadingSummary, setLoadingSummary] = useState(true)
  const [summaryError, setSummaryError] = useState('')

  const [toast, setToast] = useState('')

  const showToast = (msg: string) => {
    setToast(msg)
    window.setTimeout(() => setToast(prev => (prev === msg ? '' : prev)), 3000)
  }

  const switchTab = (next: TabId) => {
    setTab(next)
    setParams(next === 'center' ? {} : { tab: next }, { replace: true })
  }

  const loadNotifications = useCallback(
    async (offset = 0, append = false) => {
      if (append) setLoadingMore(true)
      else setLoadingList(true)
      setListError('')
      try {
        const qs = new URLSearchParams({ limit: '15', offset: String(offset) })
        if (unreadOnly) qs.set('unread_only', 'true')
        if (category) qs.set('category', category)
        const data = await api<NotificationList>(`/notifications?${qs.toString()}`)
        setList(prev =>
          append && prev
            ? { ...data, items: [...prev.items, ...data.items] }
            : data,
        )
      } catch (e) {
        setListError((e as Error).message)
      } finally {
        setLoadingList(false)
        setLoadingMore(false)
      }
    },
    [category, unreadOnly],
  )

  const loadSettings = useCallback(async () => {
    setLoadingSettings(true)
    setSettingsError('')
    try {
      const [p, r] = await Promise.all([
        api<NotificationPreference>('/notifications/preferences'),
        api<LearningReminder>('/notifications/reminder'),
      ])
      setPref(p)
      setReminder(r)
    } catch (e) {
      setSettingsError((e as Error).message)
    } finally {
      setLoadingSettings(false)
    }
  }, [])

  const loadSummary = useCallback(async () => {
    setLoadingSummary(true)
    setSummaryError('')
    try {
      const data = await api<WeeklySummary>(`/notifications/weekly-summary?week_offset=${weekOffset}`)
      setSummary(data)
    } catch (e) {
      setSummaryError((e as Error).message)
    } finally {
      setLoadingSummary(false)
    }
  }, [weekOffset])

  useEffect(() => {
    loadNotifications(0, false)
  }, [loadNotifications])

  useEffect(() => {
    loadSettings()
  }, [loadSettings])

  useEffect(() => {
    loadSummary()
  }, [loadSummary])

  const markRead = async (item: NotificationItem) => {
    if (item.is_read) return
    try {
      const updated = await api<NotificationItem>(`/notifications/${item.id}/read`, 'PATCH')
      setList(prev =>
        prev
          ? {
              ...prev,
              unread_count: Math.max(0, prev.unread_count - 1),
              items: prev.items.map(x => (x.id === item.id ? updated : x)),
            }
          : prev,
      )
      notifyBadgeUpdate()
    } catch (e) {
      setListError((e as Error).message)
    }
  }

  const markAllRead = async () => {
    try {
      await api('/notifications/read-all', 'POST')
      setList(prev =>
        prev
          ? {
              ...prev,
              unread_count: 0,
              items: prev.items.map(x => ({ ...x, is_read: true })),
            }
          : prev,
      )
      notifyBadgeUpdate()
      showToast('Đã đánh dấu tất cả thông báo là đã đọc.')
    } catch (e) {
      setListError((e as Error).message)
    }
  }

  const deleteNotification = async (item: NotificationItem) => {
    try {
      await api(`/notifications/${item.id}`, 'DELETE')
      setList(prev =>
        prev
          ? {
              ...prev,
              total: Math.max(0, prev.total - 1),
              unread_count: item.is_read ? prev.unread_count : Math.max(0, prev.unread_count - 1),
              items: prev.items.filter(x => x.id !== item.id),
            }
          : prev,
      )
      notifyBadgeUpdate()
      showToast('Đã xóa thông báo.')
    } catch (e) {
      setListError((e as Error).message)
    }
  }

  const toggleDay = (dayId: number) => {
    setReminder(prev => {
      if (!prev) return prev
      const exists = prev.reminder_days.includes(dayId)
      const nextDays = exists
        ? prev.reminder_days.filter(d => d !== dayId)
        : [...prev.reminder_days, dayId].sort((a, b) => a - b)
      return { ...prev, reminder_days: nextDays }
    })
  }

  const detectBrowserTimezone = () => {
    const tz = Intl.DateTimeFormat().resolvedOptions().timeZone
    if (!tz) return
    setReminder(prev => (prev ? { ...prev, timezone: tz } : prev))
    setPref(prev => (prev ? { ...prev, preferred_timezone: tz } : prev))
    showToast(`Đã chọn múi giờ trình duyệt: ${tz}`)
  }

  const saveAllSettings = async (e: FormEvent) => {
    e.preventDefault()
    if (!pref || !reminder) return
    setSavingSettings(true)
    setSettingsError('')
    try {
      const [savedPref, savedRem] = await Promise.all([
        api<NotificationPreference>('/notifications/preferences', 'PUT', {
          in_app_enabled: pref.in_app_enabled,
          learning_reminder_enabled: pref.learning_reminder_enabled,
          weekly_summary_enabled: pref.weekly_summary_enabled,
          preferred_timezone: pref.preferred_timezone,
        }),
        api<LearningReminder>('/notifications/reminder', 'PUT', {
          enabled: reminder.enabled,
          reminder_time: reminder.reminder_time,
          reminder_days: reminder.reminder_days,
          timezone: reminder.timezone,
        }),
      ])
      setPref(savedPref)
      setReminder(savedRem)
      loadSummary()
      showToast('Đã lưu cài đặt nhắc học và thông báo.')
    } catch (err) {
      setSettingsError((err as Error).message)
    } finally {
      setSavingSettings(false)
    }
  }

  const tzOptions = Array.from(
    new Set([
      ...COMMON_TIMEZONES,
      ...(reminder?.timezone ? [reminder.timezone] : []),
      ...(pref?.preferred_timezone ? [pref.preferred_timezone] : []),
    ]),
  )

  return (
    <div className="grid max-w-4xl gap-5">
      <header className="flex flex-wrap items-end justify-between gap-3">
        <div className="grid gap-1">
          <div className="flex flex-wrap items-center gap-2">
            <h1 className="text-3xl">Thông báo & Nhắc học</h1>
            {list && list.unread_count > 0 && (
              <span className="rounded-full bg-brand px-3 py-0.5 font-mono text-xs font-semibold tabular-nums text-on-brand">
                {list.unread_count} chưa đọc
              </span>
            )}
          </div>
          <p className="text-sm text-muted">
            Theo dõi tiến độ học thật, tùy chỉnh lịch nhắc theo múi giờ và xem tổng kết hằng tuần.
          </p>
        </div>
      </header>

      {/* Tabs */}
      <nav aria-label="Mục thông báo" className="flex flex-wrap gap-2">
        <Button variant={tab === 'center' ? 'primary' : 'ghost'} onClick={() => switchTab('center')}>
          Trung tâm thông báo{list && list.unread_count > 0 ? ` (${list.unread_count})` : ''}
        </Button>
        <Button variant={tab === 'reminders' ? 'primary' : 'ghost'} onClick={() => switchTab('reminders')}>
          Nhắc lịch học & Tùy chọn
        </Button>
        <Button variant={tab === 'summary' ? 'primary' : 'ghost'} onClick={() => switchTab('summary')}>
          Tổng kết tuần
        </Button>
      </nav>

      {/* TAB 1: NOTIFICATION CENTER */}
      {tab === 'center' && (
        <section className="grid gap-4">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div className="flex flex-wrap items-center gap-2">
              <select
                aria-label="Lọc theo loại thông báo"
                className="min-h-11 rounded-xl border border-line bg-surface px-3 text-sm"
                value={category}
                onChange={e => setCategory(e.target.value)}
              >
                <option value="">Tất cả loại</option>
                {Object.entries(TYPE_LABELS).map(([k, label]) => (
                  <option key={k} value={k}>
                    {label}
                  </option>
                ))}
              </select>
              <label className="flex min-h-11 items-center gap-2 rounded-xl border border-line bg-surface px-3 text-sm">
                <input
                  type="checkbox"
                  checked={unreadOnly}
                  onChange={e => setUnreadOnly(e.target.checked)}
                />
                Chỉ chưa đọc
              </label>
            </div>
            {list && list.unread_count > 0 && (
              <Button variant="ghost" onClick={markAllRead}>
                Đánh dấu tất cả đã đọc
              </Button>
            )}
          </div>

          {listError && (
            <div role="alert" className="flex flex-wrap items-center justify-between gap-2 rounded-xl border border-red-300 bg-surface p-3 text-sm text-red-700">
              <span>{listError}</span>
              <Button variant="ghost" onClick={() => loadNotifications(0, false)}>Thử lại</Button>
            </div>
          )}

          {loadingList ? (
            <Loading />
          ) : !list || list.items.length === 0 ? (
            <EmptyState
              title="Chưa có thông báo nào"
              hint="Hoàn thành bài học, bài luyện tập hoặc bật nhắc lịch học để nhận thông báo tại đây."
            />
          ) : (
            <ul className="grid gap-3">
              {list.items.map(item => (
                <li key={item.id}>
                  <article
                    className={`grid gap-2 rounded-2xl border bg-surface p-4 ${
                      item.is_read ? 'border-line' : 'border-brand ring-1 ring-brand/15'
                    }`}
                  >
                    <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
                      <div className="flex items-center gap-2">
                        <span className="rounded-full bg-bg px-2.5 py-0.5 font-semibold text-brand">
                          {TYPE_LABELS[item.type]}
                        </span>
                        {!item.is_read && (
                          <span className="rounded-full bg-honey px-2 py-0.5 font-semibold text-[#0f1d33]">
                            Mới
                          </span>
                        )}
                      </div>
                      <time className="font-mono tabular-nums text-muted" dateTime={item.created_at}>
                        {formatDateTime(item.created_at)}
                      </time>
                    </div>

                    <h2 className="text-lg">{item.title}</h2>
                    <p className="text-sm text-muted">{item.message}</p>

                    <div className="flex flex-wrap items-center gap-2 pt-1">
                      {item.link && (
                        <Link
                          to={item.link}
                          onClick={() => markRead(item)}
                          className={buttonClass('ghost')}
                        >
                          Mở ngay
                        </Link>
                      )}
                      {!item.is_read && (
                        <Button variant="ghost" onClick={() => markRead(item)}>
                          Đánh dấu đã đọc
                        </Button>
                      )}
                      <button
                        type="button"
                        onClick={() => deleteNotification(item)}
                        className="min-h-11 rounded-xl px-3 text-sm text-muted hover:text-red-600"
                      >
                        Xóa
                      </button>
                    </div>
                  </article>
                </li>
              ))}
            </ul>
          )}

          {list?.has_more && (
            <Button
              variant="ghost"
              disabled={loadingMore}
              onClick={() => loadNotifications(list.items.length, true)}
            >
              {loadingMore ? 'Đang tải thêm…' : 'Tải thêm thông báo'}
            </Button>
          )}
        </section>
      )}

      {/* TAB 2: REMINDERS & PREFERENCES */}
      {tab === 'reminders' && (
        <section className="grid gap-4">
          {settingsError && (
            <p role="alert" className="rounded-xl border border-red-300 bg-surface p-3 text-sm text-red-700">
              {settingsError}
            </p>
          )}
          {loadingSettings || !pref || !reminder ? (
            <Loading />
          ) : (
            <form onSubmit={saveAllSettings} className="grid gap-4">
              <Card>
                <div className="grid gap-4">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <div>
                      <h2 className="text-xl">Lịch nhắc học hằng ngày</h2>
                      <p className="text-sm text-muted">
                        Tự động tạo nhắc nhở học tiếng Anh theo đúng múi giờ địa phương của bạn.
                      </p>
                    </div>
                    <label className="flex min-h-11 items-center gap-2 font-semibold">
                      <input
                        type="checkbox"
                        checked={reminder.enabled}
                        onChange={e => setReminder({ ...reminder, enabled: e.target.checked })}
                      />
                      {reminder.enabled ? 'Đang bật' : 'Đang tắt'}
                    </label>
                  </div>

                  <div className="grid gap-4 sm:grid-cols-2">
                    <label className="grid gap-1 text-sm font-medium">
                      Giờ nhắc học (24 giờ)
                      <input
                        type="time"
                        required
                        value={reminder.reminder_time}
                        onChange={e => setReminder({ ...reminder, reminder_time: e.target.value })}
                        className="min-h-11 rounded-xl border border-line bg-surface px-3 text-base"
                      />
                    </label>

                    <label className="grid gap-1 text-sm font-medium">
                      Múi giờ nhắc học (IANA)
                      <select
                        value={reminder.timezone}
                        onChange={e => {
                          const tz = e.target.value
                          setReminder({ ...reminder, timezone: tz })
                          setPref({ ...pref, preferred_timezone: tz })
                        }}
                        className="min-h-11 rounded-xl border border-line bg-surface px-3 text-base"
                      >
                        {tzOptions.map(tz => (
                          <option key={tz} value={tz}>
                            {tz}
                          </option>
                        ))}
                      </select>
                    </label>
                  </div>

                  <div className="grid gap-2">
                    <span className="text-sm font-medium">Các ngày trong tuần</span>
                    <div className="flex flex-wrap gap-2">
                      {WEEKDAYS.map(d => {
                        const selected = reminder.reminder_days.includes(d.id)
                        return (
                          <button
                            key={d.id}
                            type="button"
                            aria-pressed={selected}
                            onClick={() => toggleDay(d.id)}
                            className="min-h-11 min-w-11 rounded-xl border border-line px-3 text-sm font-semibold aria-pressed:border-brand aria-pressed:bg-brand aria-pressed:text-on-brand"
                          >
                            {d.label}
                          </button>
                        )
                      })}
                    </div>
                  </div>

                  <div>
                    <Button variant="ghost" onClick={detectBrowserTimezone}>
                      Dùng múi giờ hiện tại của trình duyệt
                    </Button>
                  </div>
                </div>
              </Card>

              <Card>
                <div className="grid gap-3">
                  <h2 className="text-xl">Tùy chọn thông báo trong ứng dụng</h2>
                  <label className="flex min-h-11 items-center gap-3 text-sm">
                    <input
                      type="checkbox"
                      checked={pref.in_app_enabled}
                      onChange={e => setPref({ ...pref, in_app_enabled: e.target.checked })}
                    />
                    <span>Bật thông báo trong ứng dụng (hoàn thành bài học, mục tiêu, tiến độ)</span>
                  </label>
                  <label className="flex min-h-11 items-center gap-3 text-sm">
                    <input
                      type="checkbox"
                      checked={pref.learning_reminder_enabled}
                      onChange={e => setPref({ ...pref, learning_reminder_enabled: e.target.checked })}
                    />
                    <span>Nhận thông báo nhắc lịch học</span>
                  </label>
                  <label className="flex min-h-11 items-center gap-3 text-sm">
                    <input
                      type="checkbox"
                      checked={pref.weekly_summary_enabled}
                      onChange={e => setPref({ ...pref, weekly_summary_enabled: e.target.checked })}
                    />
                    <span>Nhận tổng kết học tập hằng tuần (Chủ nhật)</span>
                  </label>
                </div>
              </Card>

              <div>
                <Button type="submit" disabled={savingSettings}>
                  {savingSettings ? 'Đang lưu…' : 'Lưu cài đặt'}
                </Button>
              </div>
            </form>
          )}
        </section>
      )}

      {/* TAB 3: WEEKLY LEARNING SUMMARY */}
      {tab === 'summary' && (
        <section className="grid gap-4">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div className="flex gap-2">
              <Button variant="ghost" disabled={weekOffset <= -12} onClick={() => setWeekOffset(w => w - 1)}>
                ← Tuần trước
              </Button>
              <Button variant="ghost" disabled={weekOffset === 0} onClick={() => setWeekOffset(0)}>
                Tuần này
              </Button>
            </div>
            {summary && (
              <span className="font-mono text-xs text-muted">
                {summary.week_start} → {summary.week_end} ({summary.timezone})
              </span>
            )}
          </div>

          {summaryError && (
            <div role="alert" className="flex flex-wrap items-center justify-between gap-2 rounded-xl border border-red-300 bg-surface p-3 text-sm text-red-700">
              <span>{summaryError}</span>
              <Button variant="ghost" onClick={loadSummary}>Thử lại</Button>
            </div>
          )}

          {loadingSummary || !summary ? (
            <Loading />
          ) : !summary.has_activity ? (
            <EmptyState
              title={`Chưa có hoạt động trong tuần ${summary.week_start} – ${summary.week_end}`}
              hint="Hoàn thành một bài học, ôn từ vựng hoặc làm bài luyện kỹ năng để xem báo cáo tổng kết thực tế."
            />
          ) : (
            <>
              <div className="grid grid-cols-2 gap-3 sm:grid-cols-3">
                <Card>
                  <p className="text-sm text-muted">Bài học hoàn thành</p>
                  <p className="font-display text-3xl tabular-nums">{summary.lessons_completed}</p>
                </Card>
                <Card>
                  <p className="text-sm text-muted">Tổng hoạt động</p>
                  <p className="font-display text-3xl tabular-nums">{summary.total_activities}</p>
                </Card>
                <Card>
                  <p className="text-sm text-muted">Thời gian học ghi nhận</p>
                  <p className="font-display text-3xl tabular-nums">
                    {summary.tracked_minutes !== null ? `${summary.tracked_minutes} phút` : 'Chưa có'}
                  </p>
                </Card>
              </div>

              <Card>
                <h2 className="mb-3 text-xl">Chi tiết theo hoạt động</h2>
                <dl className="grid grid-cols-2 gap-3 text-sm sm:grid-cols-3">
                  <div>
                    <dt className="text-muted">Ôn từ vựng</dt>
                    <dd className="font-mono text-lg font-semibold tabular-nums">{summary.breakdown.vocabulary_reviews}</dd>
                  </div>
                  <div>
                    <dt className="text-muted">Quiz ngữ pháp</dt>
                    <dd className="font-mono text-lg font-semibold tabular-nums">{summary.breakdown.grammar_quizzes}</dd>
                  </div>
                  <div>
                    <dt className="text-muted">Luyện nghe</dt>
                    <dd className="font-mono text-lg font-semibold tabular-nums">{summary.breakdown.listening}</dd>
                  </div>
                  <div>
                    <dt className="text-muted">Luyện đọc</dt>
                    <dd className="font-mono text-lg font-semibold tabular-nums">{summary.breakdown.reading}</dd>
                  </div>
                  <div>
                    <dt className="text-muted">Luyện viết</dt>
                    <dd className="font-mono text-lg font-semibold tabular-nums">{summary.breakdown.writing}</dd>
                  </div>
                  <div>
                    <dt className="text-muted">Luyện nói</dt>
                    <dd className="font-mono text-lg font-semibold tabular-nums">{summary.breakdown.speaking}</dd>
                  </div>
                </dl>
              </Card>

              <Card>
                <h2 className="mb-2 text-xl">Gợi ý ôn tập cho tuần tới</h2>
                {summary.review_suggestions.length > 0 ? (
                  <ul className="grid list-disc gap-1.5 pl-5 text-sm">
                    {summary.review_suggestions.map(s => (
                      <li key={s}>{s}</li>
                    ))}
                  </ul>
                ) : (
                  <p className="text-sm text-muted">Tiến độ tuần này rất ổn định — tiếp tục lộ trình ở mục Gợi ý nhé!</p>
                )}
                <div className="mt-4">
                  <Link to="/recommendations" className={buttonClass('primary')}>
                    Xem gợi ý học tập
                  </Link>
                </div>
              </Card>
            </>
          )}
        </section>
      )}

      <Toast message={toast} />
    </div>
  )
}
