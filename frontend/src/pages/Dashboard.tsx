import { useCallback, useEffect, useState, type FormEvent } from 'react'
import { Link } from 'react-router-dom'
import Bear from '../components/Bear'
import { Icon } from '../components/Icon'
import { Button, Card, EmptyState, Input, Loading, buttonClass } from '../components/ui'
import { useAuth } from '../hooks/useAuth'
import { api } from '../services/api'
import type {
  JourneyOverviewResponse,
  JourneyRecommendationItem,
  UnifiedPathLesson,
} from '../types/journey'

const SELECT = 'min-h-11 w-full min-w-0 rounded-xl border border-line bg-surface px-3 text-base'

const ACTIVITY_LABELS: Record<string, string> = {
  lesson: 'Bài học giáo trình',
  vocabulary: 'Từ vựng mới',
  review: 'Ôn tập SRS',
  listening: 'Nghe hiểu',
  pronunciation: 'Phát âm',
  grammar: 'Ngữ pháp',
  reading: 'Đọc hiểu',
  writing: 'Luyện viết',
  ai_tutor: 'AI Tutor',
}

const LESSON_STATUS_BADGE: Record<UnifiedPathLesson['status'], { label: string; cls: string }> = {
  completed: { label: '✓ Đã xong', cls: 'text-emerald-700 dark:text-emerald-300' },
  in_progress: { label: '● Đang học', cls: 'text-brand font-semibold' },
  review_recommended: { label: '↻ Nên ôn lại', cls: 'text-amber-700 dark:text-amber-300 font-semibold' },
  not_started: { label: 'Chưa học', cls: 'text-muted' },
  unavailable: { label: 'Đang cập nhật', cls: 'text-muted italic' },
}

export default function Dashboard() {
  const { user } = useAuth()
  const [overview, setOverview] = useState<JourneyOverviewResponse | null>(null)
  const [selectedLang, setSelectedLang] = useState('')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)
  const [goalNotice, setGoalNotice] = useState('')
  const [setupLang, setSetupLang] = useState('en')
  const [openWhy, setOpenWhy] = useState<Record<string, boolean>>({})
  const [prefSelection, setPrefSelection] = useState<string[]>([])

  const loadOverview = useCallback(async (langOverride?: string) => {
    setLoading(true)
    setError('')
    try {
      const tz = -new Date().getTimezoneOffset()
      const qs = new URLSearchParams({ tz: String(tz) })
      if (langOverride) qs.set('language', langOverride)
      const data = await api<JourneyOverviewResponse>(`/journey/overview?${qs.toString()}`)
      setOverview(data)
      const active = data.active_language || langOverride || ''
      setSelectedLang(active)
      if (active) setSetupLang(active)
      setPrefSelection(data.active_goal?.preferred_activities ?? [])
    } catch (e) {
      setError((e as Error).message || 'Không tải được hành trình học tập.')
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    void loadOverview()
  }, [loadOverview])

  const handleSwitchLanguage = async (langCode: string) => {
    if (!overview || busy) return
    setGoalNotice('')
    const isEnrolled = overview.profile.enrolled_languages.some(e => e.language === langCode)
    if (!isEnrolled) {
      setSetupLang(langCode)
      return
    }
    if (langCode === selectedLang) return
    setBusy(true)
    setError('')
    try {
      await api('/journey/active-language', 'POST', { language: langCode })
      await loadOverview(langCode)
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setBusy(false)
    }
  }

  const handleSaveGoal = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault()
    if (!overview) return
    const f = new FormData(e.currentTarget)
    const targetLang = String(f.get('language') || setupLang || 'en')
    const langMeta = overview.profile.available_languages.find(a => a.code === targetLang)
    const chosenLevel = String(f.get('level') || langMeta?.levels[0]?.code || 'A1')
    const matchedLv = langMeta?.levels.find(lv => lv.code === chosenLevel)

    setBusy(true)
    setError('')
    setGoalNotice('')
    try {
      await api(`/journey/goals/${encodeURIComponent(targetLang)}`, 'PUT', {
        framework: matchedLv?.framework || '',
        level: chosenLevel,
        daily_minutes: Number(f.get('daily_minutes') || 20),
        daily_lessons_target: Number(f.get('daily_lessons_target') || 1),
        daily_reviews_target: Number(f.get('daily_reviews_target') || 10),
        preferred_activities: prefSelection,
        goal: String(f.get('goal') || ''),
        set_active: true,
      })
      setGoalNotice('Đã lưu mục tiêu học tập và cập nhật kế hoạch hôm nay.')
      await loadOverview(targetLang)
    } catch (err) {
      setError((err as Error).message)
    } finally {
      setBusy(false)
    }
  }

  const togglePreferredActivity = (act: string) => {
    setPrefSelection(prev => (prev.includes(act) ? prev.filter(x => x !== act) : [...prev, act]))
  }

  if (loading && !overview) return <Loading />
  if (error && !overview) {
    return (
      <div className="grid justify-start gap-3">
        <h1>Chào {user?.display_name || 'bạn'}!</h1>
        <p role="alert" className="text-red-700 dark:text-red-300">{error}</p>
        <Button onClick={() => void loadOverview(selectedLang || undefined)}>Thử lại</Button>
      </div>
    )
  }
  if (!overview) return null

  const available = overview.profile.available_languages
  const enrolledMap = new Map(overview.profile.enrolled_languages.map(e => [e.language, e]))
  const currentSetupLang = available.find(l => l.code === setupLang) ?? available[0]
  const currentSetupEnrolled = currentSetupLang ? enrolledMap.get(currentSetupLang.code) : undefined
  const continueItem = overview.continue_learning
  const plan = overview.daily_study_plan
  const pathData = overview.path_summary
  const analytics = overview.analytics_snapshot
  const reviewSum = overview.review_summary

  return (
    <div className="home">
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <h1>Chào {user?.display_name || 'bạn'}!</h1>
          {overview.active_goal && (
            <p className="text-sm text-muted">
              Đang học: <strong className="text-ink">{overview.active_goal.language.toUpperCase()} · {overview.active_goal.level}</strong>
              {overview.active_goal.goal ? ` — ${overview.active_goal.goal}` : ''}
            </p>
          )}
        </div>
      </div>

      {/* 1. Language Switcher (Preserves per-language isolation) */}
      <section aria-label="Chuyển đổi ngôn ngữ học tập" className="grid gap-2">
        <div className="language-options">
          {available.map(l => {
            const enr = enrolledMap.get(l.code)
            const isActive = overview.active_language === l.code
            const isInspectingNew = !enr && setupLang === l.code && !overview.has_enrolled_language
            return (
              <button
                key={l.code}
                type="button"
                aria-pressed={isActive || isInspectingNew}
                disabled={busy}
                onClick={() => void handleSwitchLanguage(l.code)}
              >
                {l.flag_emoji} {l.name}
                {enr ? ` · ${enr.level} ✓` : ''}
              </button>
            )
          })}
        </div>
        {error && <p role="alert" className="text-sm text-red-700 dark:text-red-300">{error}</p>}
      </section>

      {/* 2. Continue Learning Hero (Preserves Part 30 .next-lesson + Bear) */}
      <section className="next-lesson" aria-label="Tiếp tục học tập">
        <div>
          {!overview.has_enrolled_language ? (
            <>
              <p>Bắt đầu hành trình</p>
              <h2>Chọn ngôn ngữ & mục tiêu học đầu tiên</h2>
              <a href="#goal-settings" className={buttonClass()}>Thiết lập lộ trình ↓</a>
            </>
          ) : continueItem ? (
            <>
              <p>
                {continueItem.kind === 'resume_lesson' ? 'Tiếp tục bài đang dở' : 'Bài học tiếp theo của bạn'} ·{' '}
                {continueItem.language_code.toUpperCase()} {continueItem.level_code}
              </p>
              <h2>{continueItem.title}</h2>
              <div className="mb-4 text-sm text-muted">{continueItem.reason}</div>
              <Link to={continueItem.link} className={buttonClass()}>
                {continueItem.kind === 'resume_lesson' ? 'Tiếp tục ngay →' : 'Bắt đầu bài học →'}
              </Link>
            </>
          ) : (
            <>
              <p>Hành trình {overview.active_language?.toUpperCase()}</p>
              <h2>{pathData?.empty_reason || 'Bạn đã hoàn thành các bài hiện có ở cấp độ này'}</h2>
              <Link to="/curricula" className={buttonClass()}>Khám phá giáo trình →</Link>
            </>
          )}
        </div>
        <Bear />
      </section>

      {/* Quick Shortcuts (Part 30 pattern, now linked to unified Review Center) */}
      <div className="shortcuts">
        <Link to={`/review${overview.active_language ? `?lang=${overview.active_language}` : ''}`}>
          <Icon name="review" />
          Ôn tập{reviewSum && reviewSum.due_vocabulary_count > 0 ? ` (${reviewSum.due_vocabulary_count})` : ''}
          <span aria-hidden="true">↗</span>
        </Link>
        <Link to={`/skills${overview.active_language ? `?lang=${overview.active_language}` : ''}`}>
          <Icon name="skills" />
          Nghe & Phát âm
          <span aria-hidden="true">↗</span>
        </Link>
        <Link to="/ai-tutor">
          <Icon name="ai-tutor" />
          Hỏi AI Tutor
          <span aria-hidden="true">↗</span>
        </Link>
      </div>

      {/* Main 2-column Responsive Home Grid (Part 30 container query) */}
      <div className="home-grid">
        {/* LEFT COLUMN: Study Plan, Recommendations, Unified Learning Path, Goal Settings */}
        <section className="grid content-start gap-5 min-w-0">
          {/* 3. Today's Study Plan */}
          <Card>
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h2 className="text-xl">Kế hoạch học hôm nay</h2>
              <span className="text-xs text-muted tabular-nums">
                {plan.minutes_today}/{plan.daily_minutes_target} phút · {plan.lessons_completed_today}/{plan.daily_lessons_target} bài · {plan.reviews_completed_today}/{plan.daily_reviews_target} lượt ôn
              </span>
            </div>
            <p className="mt-1 text-xs text-muted">{plan.note}</p>
            <ul className="mt-3 grid gap-2">
              {plan.tasks.map(task => (
                <li
                  key={task.id}
                  className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-line bg-bg/40 p-3"
                >
                  <div className="grid gap-0.5 min-w-0">
                    <span className={`text-sm font-semibold ${task.completed ? 'line-through text-muted' : 'text-ink'}`}>
                      {task.completed ? '✓ ' : '○ '}
                      {task.title}
                    </span>
                    <span className="text-xs text-muted">{task.reason}</span>
                  </div>
                  {!task.completed && (
                    <Link to={task.link} className={buttonClass('ghost')}>
                      Mở{task.estimated_minutes > 0 ? ` · ${task.estimated_minutes}p` : ''} →
                    </Link>
                  )}
                </li>
              ))}
            </ul>
          </Card>

          {/* 4. Explainable Next Recommendations */}
          {overview.recommendations.length > 0 && (
            <Card>
              <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
                <h2 className="text-xl">Đề xuất tiếp theo cho {overview.active_language?.toUpperCase()}</h2>
                <Link to="/recommendations" className="text-sm font-semibold text-brand">
                  Xem tất cả →
                </Link>
              </div>
              <div className="grid gap-3">
                {overview.recommendations.slice(0, 3).map((rec: JourneyRecommendationItem) => {
                  const isExpanded = Boolean(openWhy[rec.id])
                  return (
                    <article key={rec.id} className="grid gap-2 rounded-xl border border-line bg-bg/30 p-3.5">
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <span className="text-xs font-semibold text-brand">
                          {rec.priority === 'high' ? 'Ưu tiên cao' : rec.priority === 'medium' ? 'Nên làm' : 'Gợi ý thêm'} · ~{rec.estimated_minutes} phút
                        </span>
                        <span className="font-mono text-xs text-muted tabular-nums">{rec.score}/100</span>
                      </div>
                      <h3 className="font-semibold text-ink">{rec.title}</h3>
                      <p className="text-xs text-muted">{rec.reason}</p>
                      <div className="flex flex-wrap items-center justify-between gap-2 pt-1">
                        <Link to={rec.link} className={buttonClass('ghost')}>Thực hiện →</Link>
                        <button
                          type="button"
                          aria-expanded={isExpanded}
                          onClick={() => setOpenWhy(prev => ({ ...prev, [rec.id]: !prev[rec.id] }))}
                          className="min-h-11 px-2 text-xs text-muted underline decoration-dotted hover:text-ink"
                        >
                          {isExpanded ? 'Ẩn lý do chấm điểm' : 'Vì sao gợi ý?'}
                        </button>
                      </div>
                      {isExpanded && (
                        <ul className="grid gap-1 rounded-lg border border-line bg-surface p-2.5 text-xs">
                          {rec.factors.map(f => (
                            <li key={f.key} className="flex justify-between gap-2">
                              <span className="text-muted">{f.label}</span>
                              <span className="font-mono tabular-nums font-semibold">+{f.points}/{f.weight}</span>
                            </li>
                          ))}
                        </ul>
                      )}
                    </article>
                  )
                })}
              </div>
            </Card>
          )}

          {/* 5. Unified Learning Path (Real Curriculum Modules/Units/Lessons) */}
          {pathData && (
            <Card>
              <div className="flex flex-wrap items-center justify-between gap-2">
                <div>
                  <h2 className="text-xl">
                    Lộ trình {pathData.language_name} · {pathData.level_code}
                  </h2>
                  <p className="text-xs text-muted tabular-nums">
                    Hoàn thành {pathData.completed_lessons}/{pathData.total_lessons} bài ({pathData.completion_percent}%)
                    {pathData.review_recommended_lessons > 0 ? ` · ${pathData.review_recommended_lessons} bài nên ôn lại` : ''}
                  </p>
                </div>
                {pathData.curriculum && (
                  <Link to={`/curricula/${pathData.curriculum.slug}`} className="text-sm font-semibold text-brand">
                    Mở toàn bộ giáo trình →
                  </Link>
                )}
              </div>

              {pathData.has_content ? (
                <>
                  <progress
                    aria-label="Tiến độ hoàn thành bài học cấp độ hiện tại"
                    className="mt-3 w-full accent-[var(--brand)]"
                    value={pathData.completed_lessons}
                    max={Math.max(1, pathData.total_lessons)}
                  />
                  <div className="mt-4 grid gap-3">
                    {pathData.modules.slice(0, 3).map(mod => (
                      <details key={mod.id} open={mod.completed_lessons < mod.total_lessons} className="rounded-xl border border-line p-3">
                        <summary className="flex cursor-pointer flex-wrap items-center justify-between gap-2 font-semibold text-sm">
                          <span>{mod.title}</span>
                          <span className="text-xs text-muted tabular-nums">
                            {mod.completed_lessons}/{mod.total_lessons} bài ({mod.completion_percent}%)
                          </span>
                        </summary>
                        <div className="mt-3 grid gap-3">
                          {mod.units.map(unit => (
                            <div key={unit.id} className="grid gap-1.5">
                              <div className="flex items-center justify-between gap-2 text-xs text-muted">
                                <span className="font-semibold text-ink">{unit.title}</span>
                                <span className="tabular-nums">{unit.completed_lessons}/{unit.total_lessons}</span>
                              </div>
                              <ul className="grid gap-1.5">
                                {unit.lessons.slice(0, 6).map(les => {
                                  const st = LESSON_STATUS_BADGE[les.status]
                                  return (
                                    <li key={les.id}>
                                      {les.status === 'unavailable' ? (
                                        <div className="flex min-h-11 items-center justify-between gap-2 rounded-lg border border-dashed border-line px-3 py-2 text-sm text-muted">
                                          <span>{les.title}</span>
                                          <span className="text-xs">{st.label}</span>
                                        </div>
                                      ) : (
                                        <Link
                                          to={les.link}
                                          className="flex min-h-11 items-center justify-between gap-2 rounded-lg border border-line bg-bg/30 px-3 py-2 text-sm hover:border-brand"
                                        >
                                          <span className="min-w-0 truncate">{les.title}</span>
                                          <span className={`shrink-0 text-xs ${st.cls}`}>
                                            {st.label}
                                            {les.best_score > 0 ? ` (${les.best_score}%)` : ''}
                                          </span>
                                        </Link>
                                      )}
                                    </li>
                                  )
                                })}
                              </ul>
                            </div>
                          ))}
                        </div>
                      </details>
                    ))}
                  </div>
                  <p className="mt-3 text-xs text-muted">{pathData.proficiency_disclaimer}</p>
                </>
              ) : (
                <div className="mt-3 grid gap-2">
                  <EmptyState
                    title="Cấp độ này chưa có bài học xuất bản"
                    hint={pathData.empty_reason || 'Bạn có thể chọn cấp độ khác hoặc luyện từ vựng/nghe ở mục Kỹ năng.'}
                  />
                  <div className="flex flex-wrap gap-2">
                    <Link to="/curricula" className={buttonClass('primary')}>Xem giáo trình có sẵn →</Link>
                    <Link to={`/skills?lang=${pathData.language_code}`} className={buttonClass('ghost')}>Luyện Nghe & Phát âm</Link>
                  </div>
                </div>
              )}
            </Card>
          )}

          {/* 6. Learning Goals & Language Setup (Phase 31.1 & 31.7) */}
          {currentSetupLang && (
            <Card>
              <div id="goal-settings">
                <details key={currentSetupLang.code} open={!currentSetupEnrolled}>
                  <summary className="cursor-pointer font-semibold">
                    Mục tiêu học tập: {currentSetupLang.flag_emoji} {currentSetupLang.name}
                    {currentSetupEnrolled
                      ? ` · ${currentSetupEnrolled.level} · ${currentSetupEnrolled.daily_minutes} phút/ngày`
                      : ' — Chưa thiết lập'}
                  </summary>
                  <form
                    key={`${currentSetupLang.code}-${currentSetupEnrolled?.level ?? 'new'}`}
                    onSubmit={handleSaveGoal}
                    className="mt-4 grid gap-3 sm:grid-cols-2"
                  >
                    <input type="hidden" name="language" value={currentSetupLang.code} />
                    <label className="grid gap-1 text-sm">
                      Trình độ ({currentSetupLang.proficiency_system})
                      <select
                        name="level"
                        aria-label="Trình độ mục tiêu"
                        className={SELECT}
                        defaultValue={currentSetupEnrolled?.level ?? currentSetupLang.levels[0]?.code}
                      >
                        {currentSetupLang.levels.map(lv => (
                          <option key={lv.id} value={lv.code}>{lv.code} — {lv.name}</option>
                        ))}
                      </select>
                    </label>
                    <Input
                      name="daily_minutes"
                      label="Thời lượng mỗi ngày (phút)"
                      type="number"
                      min={5}
                      max={180}
                      required
                      defaultValue={currentSetupEnrolled?.daily_minutes ?? 20}
                    />
                    <Input
                      name="daily_lessons_target"
                      label="Mục tiêu bài học / ngày"
                      type="number"
                      min={1}
                      max={20}
                      required
                      defaultValue={currentSetupEnrolled?.daily_lessons_target ?? 1}
                    />
                    <Input
                      name="daily_reviews_target"
                      label="Mục tiêu ôn từ SRS / ngày"
                      type="number"
                      min={0}
                      max={200}
                      required
                      defaultValue={currentSetupEnrolled?.daily_reviews_target ?? 10}
                    />
                    <div className="sm:col-span-2">
                      <Input
                        name="goal"
                        label="Mục tiêu cá nhân (ví dụ: Giao tiếp du lịch, ôn thi)"
                        maxLength={200}
                        defaultValue={currentSetupEnrolled?.goal ?? ''}
                      />
                    </div>
                    <fieldset className="grid gap-1.5 sm:col-span-2">
                      <legend className="text-sm font-medium">Hoạt động học ưa thích (tùy chọn)</legend>
                      <div className="flex flex-wrap gap-2">
                        {overview.profile.allowed_activities.map(act => {
                          const checked = prefSelection.includes(act)
                          return (
                            <label
                              key={act}
                              className={`flex min-h-11 cursor-pointer items-center gap-1.5 rounded-xl border px-3 text-xs font-medium ${
                                checked ? 'border-brand bg-brand/10 text-brand' : 'border-line bg-bg/40 text-ink'
                              }`}
                            >
                              <input
                                type="checkbox"
                                checked={checked}
                                onChange={() => togglePreferredActivity(act)}
                                className="accent-brand"
                              />
                              {ACTIVITY_LABELS[act] ?? act}
                            </label>
                          )
                        })}
                      </div>
                    </fieldset>
                    <div className="flex flex-wrap items-center gap-3 sm:col-span-2">
                      <Button type="submit" disabled={busy}>
                        {currentSetupEnrolled ? 'Cập nhật mục tiêu' : `Bắt đầu học ${currentSetupLang.name}`}
                      </Button>
                      {goalNotice && <span role="status" className="text-xs text-emerald-700 dark:text-emerald-300">{goalNotice}</span>}
                    </div>
                  </form>
                </details>
              </div>
            </Card>
          )}
        </section>

        {/* RIGHT COLUMN: Honest Progress, Due Reviews, Skills Overview, Recent Activity */}
        <section className="grid content-start gap-4 min-w-0" aria-labelledby="progress-heading">
          <h2 id="progress-heading" className="text-xl">
            Tiến độ {overview.active_language ? overview.active_language.toUpperCase() : 'tổng thể'}
          </h2>

          {analytics ? (
            <>
              <Card>
                <dl className="metrics">
                  <div>
                    <dt>Hoàn thành cấp độ</dt>
                    <dd>{analytics.completion.completion_percent}%</dd>
                  </div>
                  <div>
                    <dt>Độ chính xác bài tập</dt>
                    <dd>
                      {analytics.accuracy.accuracy_percent !== null
                        ? `${analytics.accuracy.accuracy_percent}%`
                        : 'Chưa có'}
                    </dd>
                  </div>
                  <div>
                    <dt>Ước tính nắm vững</dt>
                    <dd>
                      {analytics.estimated_mastery.insufficient_data
                        ? 'Chưa đủ dữ liệu'
                        : `${analytics.estimated_mastery.estimated_mastery_percent}%`}
                    </dd>
                  </div>
                  <div>
                    <dt>Từ vựng đã học / đến hạn</dt>
                    <dd>{analytics.vocabulary.learned} / {analytics.vocabulary.due}</dd>
                  </div>
                </dl>
                <p className="mb-2 text-xs text-muted">{analytics.estimated_mastery.note}</p>
                <Link className="text-sm font-semibold text-brand" to={`/analytics?lang=${analytics.language_code}`}>
                  Xem phân tích chi tiết →
                </Link>
              </Card>

              {/* Due Reviews Card */}
              {reviewSum && (
                <Card>
                  <h3 className="text-lg font-bold">Cần ôn tập</h3>
                  <ul className="mt-2 grid gap-1.5 text-sm">
                    <li className="flex justify-between gap-2">
                      <span className="text-muted">Từ vựng SRS đến hạn</span>
                      <strong className="tabular-nums">{reviewSum.due_vocabulary_count}</strong>
                    </li>
                    <li className="flex justify-between gap-2">
                      <span className="text-muted">Bài học nên ôn lại</span>
                      <strong className="tabular-nums">{reviewSum.recommended_lesson_reviews_count}</strong>
                    </li>
                    <li className="flex justify-between gap-2">
                      <span className="text-muted">Lỗi sai gần đây</span>
                      <strong className="tabular-nums">{reviewSum.recent_mistakes_count + reviewSum.incorrect_exercises_count}</strong>
                    </li>
                  </ul>
                  <Link
                    to={`/review?lang=${analytics.language_code}`}
                    className={`${buttonClass('ghost')} mt-3 w-full`}
                  >
                    Mở Trung tâm ôn tập →
                  </Link>
                </Card>
              )}

              {/* Honest Skills Overview */}
              <Card>
                <h3 className="mb-2 text-lg font-bold">Kỹ năng ({analytics.language_code.toUpperCase()})</h3>
                <ul className="grid gap-2.5 text-xs">
                  {analytics.skills.map(sk => (
                    <li key={sk.skill} className="grid gap-1">
                      <div className="flex items-center justify-between gap-2">
                        <span className="font-medium text-ink">{sk.label}</span>
                        <span className="text-muted tabular-nums">
                          {sk.accuracy_percent !== null
                            ? `${sk.accuracy_percent}% (${sk.questions_attempted} câu)`
                            : sk.status === 'not_assessed'
                              ? 'Chưa chấm tự động'
                              : 'Chưa đủ dữ liệu'}
                        </span>
                      </div>
                      {sk.accuracy_percent !== null && (
                        <div className="h-1.5 rounded-full bg-line">
                          <div
                            className={`h-1.5 rounded-full ${sk.status === 'weak' ? 'bg-honey' : 'bg-brand'}`}
                            style={{ width: `${sk.accuracy_percent}%` }}
                          />
                        </div>
                      )}
                    </li>
                  ))}
                </ul>
              </Card>

              {/* Recent Learning Activity */}
              <Card>
                <h3 className="mb-2 text-lg font-bold">Hoạt động gần đây</h3>
                {overview.recent_activity.length === 0 ? (
                  <p className="text-xs text-muted">Chưa có hoạt động gần đây cho ngôn ngữ này.</p>
                ) : (
                  <ul className="grid gap-2 text-xs">
                    {overview.recent_activity.slice(0, 5).map((item, idx) => (
                      <li key={idx} className="flex items-center justify-between gap-2 border-b border-line pb-1.5">
                        <span className="min-w-0 truncate text-ink">{item.title}</span>
                        <span className="shrink-0 text-muted tabular-nums">
                          {item.score_percent !== null ? `${item.score_percent}%` : ''}
                        </span>
                      </li>
                    ))}
                  </ul>
                )}
              </Card>
            </>
          ) : (
            <EmptyState
              title="Chưa có dữ liệu tiến độ"
              hint="Chọn một ngôn ngữ và hoàn thành bài học đầu tiên để bắt đầu theo dõi tiến độ thực tế."
            />
          )}
        </section>
      </div>
    </div>
  )
}
