import { useCallback, useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { Button, Card, EmptyState, Loading, Toast, buttonClass } from '../components/ui'
import { api } from '../services/api'
import type {
  AchievementView,
  DailyChallengeView,
  GamificationSummary,
  LeaderboardView,
  XPHistoryView,
} from '../types/gamification'

type TabId = 'overview' | 'achievements' | 'leaderboard' | 'history'

const CHALLENGE_STATUS = {
  not_started: { label: 'Chưa bắt đầu', cls: 'border border-line text-muted' },
  in_progress: { label: 'Đang thực hiện', cls: 'bg-honey text-[#0f1d33]' },
  completed: { label: 'Hoàn thành', cls: 'bg-brand text-on-brand' },
}

const SOURCE_LABELS: Record<string, string> = {
  lesson: 'Bài học',
  vocabulary: 'Từ vựng',
  grammar: 'Ngữ pháp',
  listening: 'Nghe',
  reading: 'Đọc',
  writing: 'Viết',
  speaking: 'Nói',
  placement: 'Xếp lớp',
  challenge: 'Thử thách ngày',
  achievement: 'Huy hiệu',
  adjustment: 'Điều chỉnh',
}

const formatDateTime = (iso: string) =>
  new Date(iso).toLocaleString('vi-VN', {
    day: '2-digit',
    month: '2-digit',
    hour: '2-digit',
    minute: '2-digit',
  })

export default function Gamification() {
  const [tab, setTab] = useState<TabId>('overview')
  const [summary, setSummary] = useState<GamificationSummary>()
  const [achievements, setAchievements] = useState<AchievementView>()
  const [challenges, setChallenges] = useState<DailyChallengeView>()
  const [leaderboard, setLeaderboard] = useState<LeaderboardView>()
  const [history, setHistory] = useState<XPHistoryView>()
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [savingPrivacy, setSavingPrivacy] = useState(false)
  const [loadingMoreHistory, setLoadingMoreHistory] = useState(false)
  const [loadingMoreBoard, setLoadingMoreBoard] = useState(false)
  const [toast, setToast] = useState('')

  const showToast = (msg: string) => {
    setToast(msg)
    window.setTimeout(() => setToast(prev => (prev === msg ? '' : prev)), 3000)
  }

  const loadAll = useCallback(async () => {
    setLoading(true)
    setError('')
    try {
      const [s, a, c, l, h] = await Promise.all([
        api<GamificationSummary>('/gamification/summary'),
        api<AchievementView>('/gamification/achievements'),
        api<DailyChallengeView>('/gamification/challenges'),
        api<LeaderboardView>('/gamification/leaderboard?limit=15&offset=0'),
        api<XPHistoryView>('/gamification/xp-history?limit=15&offset=0'),
      ])
      setSummary(s)
      setAchievements(a)
      setChallenges(c)
      setLeaderboard(l)
      setHistory(h)
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    loadAll()
  }, [loadAll])

  const togglePrivacy = async () => {
    if (!summary) return
    setSavingPrivacy(true)
    try {
      const next = !summary.leaderboard_visible
      await api('/gamification/privacy', 'PUT', { leaderboard_visible: next })
      setSummary({ ...summary, leaderboard_visible: next })
      const updatedBoard = await api<LeaderboardView>('/gamification/leaderboard?limit=15&offset=0')
      setLeaderboard(updatedBoard)
      showToast(next ? 'Đã hiển thị bạn trên bảng xếp hạng.' : 'Đã ẩn bạn khỏi bảng xếp hạng.')
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setSavingPrivacy(false)
    }
  }

  const loadMoreHistory = async () => {
    if (!history || loadingMoreHistory) return
    setLoadingMoreHistory(true)
    try {
      const next = await api<XPHistoryView>(`/gamification/xp-history?limit=15&offset=${history.items.length}`)
      setHistory({ ...next, items: [...history.items, ...next.items] })
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setLoadingMoreHistory(false)
    }
  }

  const loadMoreBoard = async () => {
    if (!leaderboard || loadingMoreBoard) return
    setLoadingMoreBoard(true)
    try {
      const next = await api<LeaderboardView>(`/gamification/leaderboard?limit=15&offset=${leaderboard.items.length}`)
      setLeaderboard({ ...next, items: [...leaderboard.items, ...next.items] })
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setLoadingMoreBoard(false)
    }
  }

  if (loading && !summary) return <Loading />
  if (error && !summary) {
    return (
      <div className="grid max-w-xl justify-start gap-3">
        <h1 className="text-3xl">Thành tích & XP</h1>
        <p role="alert" className="text-red-600">{error}</p>
        <Button onClick={loadAll}>Thử lại</Button>
      </div>
    )
  }
  if (!summary || !achievements || !challenges || !leaderboard || !history) return <Loading />

  const initials = (summary.display_name || 'B').trim().slice(0, 2).toUpperCase()
  const unlockedBadges = achievements.items.filter(x => x.unlocked)
  const lockedBadges = achievements.items.filter(x => !x.unlocked)

  return (
    <div className="grid max-w-5xl gap-6">
      {/* Header */}
      <header className="flex flex-wrap items-end justify-between gap-3">
        <div className="grid gap-1">
          <h1 className="text-3xl">Thành tích & XP</h1>
          <p className="text-sm text-muted">
            Cấp độ Gamification độc lập với trình độ tiếng Anh CEFR — mọi XP và huy hiệu được xác thực trực tiếp từ hoạt động học thật.
          </p>
        </div>
        <Button variant="ghost" onClick={loadAll}>
          Làm mới
        </Button>
      </header>

      {error && (
        <p role="alert" className="rounded-xl border border-red-300 bg-surface p-3 text-sm text-red-700">
          {error}
        </p>
      )}

      {/* Hero Band: Avatar + Level Progress + Streaks */}
      <section className="grid gap-4 lg:grid-cols-3">
        <div className="lg:col-span-2">
          <Card>
            <div className="grid gap-4">
              <div className="flex flex-wrap items-center gap-4">
                {summary.avatar_url ? (
                  <img
                    src={summary.avatar_url}
                    alt={summary.display_name}
                    className="h-14 w-14 rounded-2xl border border-line object-cover"
                  />
                ) : (
                  <div className="flex h-14 w-14 items-center justify-center rounded-2xl bg-brand font-display text-xl font-bold text-on-brand">
                    {initials}
                  </div>
                )}
                <div className="grid gap-0.5">
                  <div className="flex flex-wrap items-center gap-2">
                    <h2 className="text-2xl">{summary.display_name}</h2>
                    <span className="rounded-full bg-brand px-3 py-0.5 text-xs font-semibold text-on-brand">
                      Cấp {summary.level}
                    </span>
                  </div>
                  <p className="font-mono text-sm tabular-nums text-muted">
                    Tổng XP: <strong className="text-ink">{summary.total_xp} XP</strong> · Huy hiệu:{' '}
                    <strong className="text-ink">
                      {summary.achievements_unlocked}/{summary.achievements_total}
                    </strong>
                  </p>
                </div>
              </div>

              <div className="grid gap-1.5">
                <div className="flex flex-wrap justify-between gap-2 text-sm">
                  <span className="font-medium">Tiến trình lên Cấp {summary.level + 1}</span>
                  <span className="font-mono tabular-nums text-muted">
                    {summary.xp_in_current_level}/{summary.xp_for_next_level} XP (còn {summary.xp_to_next_level} XP)
                  </span>
                </div>
                <div className="h-3 rounded-full bg-line" aria-label={`Tiến trình lên cấp ${summary.progress_percent}%`}>
                  <div
                    className="h-3 rounded-full bg-brand"
                    style={{ width: `${summary.progress_percent}%` }}
                  />
                </div>
              </div>
            </div>
          </Card>
        </div>

        <Card>
          <div className="grid gap-3">
            <h2 className="text-xl">Chuỗi ngày học</h2>
            <div className="grid grid-cols-2 gap-3">
              <div className="rounded-xl bg-bg p-3">
                <p className="text-xs text-muted">Hiện tại</p>
                <p className="font-display text-3xl tabular-nums">{summary.current_streak}</p>
                <p className="text-xs text-muted">ngày liên tiếp</p>
              </div>
              <div className="rounded-xl bg-bg p-3">
                <p className="text-xs text-muted">Dài nhất</p>
                <p className="font-display text-3xl tabular-nums">{summary.longest_streak}</p>
                <p className="text-xs text-muted">kỷ lục cá nhân</p>
              </div>
            </div>
            <p className="text-xs text-muted">
              Thử thách hôm nay: <strong className="font-mono text-ink">{summary.challenges_completed}/{summary.challenges_total}</strong>
            </p>
          </div>
        </Card>
      </section>

      {/* Tabs */}
      <nav aria-label="Mục Gamification" className="flex flex-wrap gap-2">
        <Button variant={tab === 'overview' ? 'primary' : 'ghost'} onClick={() => setTab('overview')}>
          Thử thách hôm nay ({challenges.completed_count}/{challenges.total_count})
        </Button>
        <Button variant={tab === 'achievements' ? 'primary' : 'ghost'} onClick={() => setTab('achievements')}>
          Huy hiệu ({achievements.unlocked_count}/{achievements.total_count})
        </Button>
        <Button variant={tab === 'leaderboard' ? 'primary' : 'ghost'} onClick={() => setTab('leaderboard')}>
          Bảng xếp hạng
        </Button>
        <Button variant={tab === 'history' ? 'primary' : 'ghost'} onClick={() => setTab('history')}>
          Lịch sử XP
        </Button>
      </nav>

      {/* TAB 1: DAILY CHALLENGES */}
      {tab === 'overview' && (
        <section className="grid gap-4">
          <div className="flex flex-wrap items-baseline justify-between gap-2">
            <h2 className="text-xl">Thử thách hằng ngày</h2>
            <span className="font-mono text-xs text-muted">
              Ngày {challenges.local_date} ({challenges.timezone})
            </span>
          </div>
          <div className="grid gap-4 md:grid-cols-2">
            {challenges.items.map(ch => {
              const badge = CHALLENGE_STATUS[ch.status]
              const pct = Math.min(100, Math.round((ch.current_value / Math.max(1, ch.target_value)) * 100))
              return (
                <Card key={ch.code}>
                  <div className="grid gap-3">
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <span className={`rounded-full px-2.5 py-0.5 text-xs font-semibold ${badge.cls}`}>
                        {badge.label}
                      </span>
                      <span className="font-mono text-xs font-semibold tabular-nums text-brand">
                        +{ch.xp_reward} XP
                      </span>
                    </div>
                    <div>
                      <h3 className="font-display text-lg">{ch.title}</h3>
                      <p className="text-sm text-muted">{ch.description}</p>
                    </div>
                    <div className="grid gap-1">
                      <div className="flex justify-between text-xs text-muted">
                        <span>Tiến độ</span>
                        <span className="font-mono tabular-nums">
                          {ch.current_value}/{ch.target_value}
                        </span>
                      </div>
                      <div className="h-2 rounded-full bg-line">
                        <div className="h-2 rounded-full bg-brand" style={{ width: `${pct}%` }} />
                      </div>
                    </div>
                    {ch.status !== 'completed' && (
                      <div>
                        <Link to={ch.link} className={buttonClass('ghost')}>
                          Thực hiện ngay
                        </Link>
                      </div>
                    )}
                  </div>
                </Card>
              )
            })}
          </div>
        </section>
      )}

      {/* TAB 2: ACHIEVEMENTS */}
      {tab === 'achievements' && (
        <section className="grid gap-5">
          <div className="grid gap-3">
            <h2 className="text-xl">Huy hiệu đã mở khóa ({unlockedBadges.length})</h2>
            {unlockedBadges.length === 0 ? (
              <EmptyState
                title="Chưa mở khóa huy hiệu nào"
                hint="Hoàn thành bài học đầu tiên hoặc ôn 1 từ vựng để nhận huy hiệu và XP thưởng!"
              />
            ) : (
              <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
                {unlockedBadges.map(b => (
                  <article key={b.code} className="grid gap-2 rounded-2xl border border-brand bg-surface p-4">
                    <div className="flex items-center justify-between gap-2">
                      <span className="rounded-full bg-brand px-2.5 py-0.5 text-xs font-semibold text-on-brand">
                        Đã đạt
                      </span>
                      <span className="font-mono text-xs font-semibold text-brand">+{b.xp_reward} XP</span>
                    </div>
                    <h3 className="font-display text-lg">{b.title}</h3>
                    <p className="text-sm text-muted">{b.description}</p>
                    {b.unlocked_at && (
                      <p className="font-mono text-xs text-muted">Mở khóa: {formatDateTime(b.unlocked_at)}</p>
                    )}
                  </article>
                ))}
              </div>
            )}
          </div>

          <div className="grid gap-3">
            <h2 className="text-xl">Huy hiệu chưa mở khóa ({lockedBadges.length})</h2>
            {lockedBadges.length === 0 ? (
              <Card>
                <p className="text-sm font-semibold">Tuyệt vời! Bạn đã mở khóa toàn bộ huy hiệu hiện có.</p>
              </Card>
            ) : (
              <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
                {lockedBadges.map(b => {
                  const pct = Math.min(100, Math.round((b.current_value / Math.max(1, b.target_value)) * 100))
                  return (
                    <article key={b.code} className="grid gap-2 rounded-2xl border border-line bg-surface p-4">
                      <div className="flex items-center justify-between gap-2">
                        <span className="rounded-full border border-line px-2.5 py-0.5 text-xs text-muted">
                          Chưa mở
                        </span>
                        <span className="font-mono text-xs text-muted">+{b.xp_reward} XP</span>
                      </div>
                      <h3 className="font-display text-lg">{b.title}</h3>
                      <p className="text-sm text-muted">{b.description}</p>
                      <div className="grid gap-1 pt-1">
                        <div className="flex justify-between text-xs text-muted">
                          <span>Tiến trình</span>
                          <span className="font-mono tabular-nums">
                            {b.current_value}/{b.target_value}
                          </span>
                        </div>
                        <div className="h-2 rounded-full bg-line">
                          <div className="h-2 rounded-full bg-honey" style={{ width: `${pct}%` }} />
                        </div>
                      </div>
                    </article>
                  )
                })}
              </div>
            )}
          </div>
        </section>
      )}

      {/* TAB 3: LEADERBOARD */}
      {tab === 'leaderboard' && (
        <section className="grid gap-4">
          <Card>
            <div className="flex flex-wrap items-center justify-between gap-3">
              <div>
                <h2 className="text-xl">Bảng xếp hạng XP</h2>
                <p className="text-sm text-muted">
                  {leaderboard.current_user_visible
                    ? leaderboard.current_user_rank
                      ? `Thứ hạng hiện tại của bạn: #${leaderboard.current_user_rank} trên ${leaderboard.total} người học công khai.`
                      : 'Bạn đang hiển thị trên bảng xếp hạng.'
                    : 'Bạn đang ẩn khỏi bảng xếp hạng (chế độ riêng tư).'}
                </p>
              </div>
              <Button variant="ghost" disabled={savingPrivacy} onClick={togglePrivacy}>
                {summary.leaderboard_visible ? 'Ẩn tôi khỏi bảng xếp hạng' : 'Hiển thị tôi trên bảng xếp hạng'}
              </Button>
            </div>
          </Card>

          {leaderboard.items.length === 0 ? (
            <EmptyState
              title="Chưa có người học nào trên bảng xếp hạng"
              hint="Bật hiển thị bảng xếp hạng và hoàn thành bài học để xuất hiện tại đây."
            />
          ) : (
            <Card>
              <div className="overflow-x-auto">
                <table className="w-full text-left text-sm">
                  <thead>
                    <tr className="border-b border-line text-xs text-muted">
                      <th className="py-2 pr-3">Hạng</th>
                      <th className="py-2 pr-3">Người học</th>
                      <th className="py-2 pr-3">Cấp</th>
                      <th className="py-2 pr-3">Chuỗi ngày</th>
                      <th className="py-2 text-right">Tổng XP</th>
                    </tr>
                  </thead>
                  <tbody>
                    {leaderboard.items.map(row => (
                      <tr
                        key={`${row.rank}-${row.display_name}`}
                        className={`border-b border-line/60 ${row.is_current_user ? 'bg-bg font-semibold' : ''}`}
                      >
                        <td className="py-3 pr-3 font-mono tabular-nums">#{row.rank}</td>
                        <td className="py-3 pr-3">
                          {row.display_name}
                          {row.is_current_user && (
                            <span className="ml-2 rounded-full bg-brand px-2 py-0.5 text-xs text-on-brand">
                              Bạn
                            </span>
                          )}
                        </td>
                        <td className="py-3 pr-3 font-mono tabular-nums">Cấp {row.level}</td>
                        <td className="py-3 pr-3 font-mono tabular-nums">{row.current_streak} ngày</td>
                        <td className="py-3 text-right font-mono tabular-nums">{row.total_xp} XP</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              {leaderboard.has_more && (
                <div className="mt-4">
                  <Button variant="ghost" disabled={loadingMoreBoard} onClick={loadMoreBoard}>
                    {loadingMoreBoard ? 'Đang tải…' : 'Xem thêm'}
                  </Button>
                </div>
              )}
            </Card>
          )}
        </section>
      )}

      {/* TAB 4: XP HISTORY */}
      {tab === 'history' && (
        <section className="grid gap-4">
          <h2 className="text-xl">Lịch sử giao dịch XP ({history.total})</h2>
          {history.items.length === 0 ? (
            <EmptyState
              title="Chưa có lịch sử XP"
              hint="Hoàn thành bài học, ôn từ vựng hoặc vượt qua bài luyện tập để bắt đầu tích lũy XP."
            />
          ) : (
            <Card>
              <ul className="grid divide-y divide-line">
                {history.items.map(tx => (
                  <li key={tx.id} className="flex flex-wrap items-center justify-between gap-2 py-3 text-sm">
                    <div className="grid gap-0.5">
                      <div className="flex items-center gap-2">
                        <span className="rounded-full bg-bg px-2.5 py-0.5 text-xs font-semibold text-brand">
                          {SOURCE_LABELS[tx.source] ?? tx.source}
                        </span>
                        <span className="font-medium">{tx.description}</span>
                      </div>
                      <time className="font-mono text-xs text-muted" dateTime={tx.created_at}>
                        {formatDateTime(tx.created_at)}
                      </time>
                    </div>
                    <span className="font-mono text-base font-semibold tabular-nums text-brand">
                      {tx.amount > 0 ? `+${tx.amount}` : tx.amount} XP
                    </span>
                  </li>
                ))}
              </ul>
              {history.has_more && (
                <div className="mt-4">
                  <Button variant="ghost" disabled={loadingMoreHistory} onClick={loadMoreHistory}>
                    {loadingMoreHistory ? 'Đang tải thêm…' : 'Tải thêm lịch sử XP'}
                  </Button>
                </div>
              )}
            </Card>
          )}
        </section>
      )}

      <Toast message={toast} />
    </div>
  )
}
