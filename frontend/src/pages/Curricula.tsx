import { useCallback, useEffect, useRef, useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router-dom'
import { Button, Card, EmptyState, Loading, buttonClass } from '../components/ui'
import { ListeningPracticeCard } from '../components/ListeningPracticeCard'
import { PronunciationPracticeCard } from '../components/PronunciationPracticeCard'
import { VocabularyFlashcards } from '../components/VocabularyFlashcards'
import { useAuth } from '../hooks/useAuth'
import { api } from '../services/api'
import type { LessonSessionState } from '../types/journey'
import type { LessonListeningPronunciationResponse } from '../types/listening'
import type { LessonVocabularyResponse, VocabularyEntryItem, VocabularyUserState } from '../types/vocabulary'
import type {
  CurriculumDetail,
  CurriculumLanguage,
  CurriculumSummary,
  ExerciseItem,
  ExerciseSubmissionResult,
  LessonDetail,
  ProficiencyLevelItem,
} from '../types/curriculum'

const SKILL_LABELS: Record<string, string> = {
  vocabulary: 'Từ vựng',
  grammar: 'Ngữ pháp',
  reading: 'Đọc hiểu',
  listening: 'Nghe hiểu',
  speaking: 'Luyện nói',
  writing: 'Luyện viết',
  mixed: 'Tổng hợp',
}

const LANG_SPEECH: Record<string, string> = {
  en: 'en-US',
  zh: 'zh-CN',
  ja: 'ja-JP',
  ko: 'ko-KR',
  fr: 'fr-FR',
  de: 'de-DE',
  es: 'es-ES',
}

const LANG_DISPLAY_VI: Record<string, string> = {
  en: 'Tiếng Anh',
  zh: 'Tiếng Trung',
  ja: 'Tiếng Nhật',
  ko: 'Tiếng Hàn',
  fr: 'Tiếng Pháp',
  de: 'Tiếng Đức',
  es: 'Tiếng Tây Ban Nha',
}

function speakText(text: string, langCode: string, rate = 0.9) {
  if (typeof window === 'undefined' || !('speechSynthesis' in window)) return false
  window.speechSynthesis.cancel()
  const u = new SpeechSynthesisUtterance(text)
  u.lang = LANG_SPEECH[langCode] ?? 'en-US'
  u.rate = rate
  window.speechSynthesis.speak(u)
  return true
}

function formatExpectedAnswer(expected: unknown): string {
  if (Array.isArray(expected)) return expected.map(String).join(' ')
  if (expected && typeof expected === 'object') {
    return Object.entries(expected as Record<string, unknown>)
      .map(([k, v]) => `${k} → ${String(v)}`)
      .join(' · ')
  }
  return String(expected ?? '')
}

function ExerciseRunner({
  exercises,
  onSubmit,
  busy,
  result,
  onRetry,
  initialAnswers,
  onAnswersChange,
}: {
  exercises: ExerciseItem[]
  onSubmit: (answers: Record<string, unknown>, idempotencyKey: string) => void
  busy: boolean
  result: ExerciseSubmissionResult | null
  onRetry: () => void
  initialAnswers?: Record<string, unknown>
  onAnswersChange?: (answers: Record<string, unknown>) => void
}) {
  const [answers, setAnswers] = useState<Record<string, unknown>>(() => initialAnswers ?? {})
  const [pickedOrderIndices, setPickedOrderIndices] = useState<Record<number, number[]>>({})
  const [attemptKey, setAttemptKey] = useState(() => `att-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`)
  const hydratedRef = useRef(false)

  useEffect(() => {
    if (!initialAnswers || hydratedRef.current) return
    if (Object.keys(initialAnswers).length > 0) {
      hydratedRef.current = true
      setAnswers(initialAnswers)
    }
  }, [initialAnswers])

  const setAns = (id: number, val: unknown) => {
    hydratedRef.current = true
    setAnswers(prev => {
      const next = { ...prev, [String(id)]: val }
      onAnswersChange?.(next)
      return next
    })
  }

  const updateOrderIndices = (id: number, words: string[], nextIndices: number[]) => {
    setPickedOrderIndices(prev => ({ ...prev, [id]: nextIndices }))
    setAns(id, nextIndices.map(i => words[i]))
  }

  const handleReset = () => {
    hydratedRef.current = true
    setAnswers({})
    setPickedOrderIndices({})
    setAttemptKey(`att-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`)
    onAnswersChange?.({})
    onRetry()
  }

  if (exercises.length === 0) {
    return <EmptyState title="Chưa có bài tập cho mục này" hint="Bạn có thể xem lại kiến thức ở trên hoặc quay lại giáo trình." />
  }

  return (
    <div className="grid gap-4">
      {exercises.map((ex, idx) => {
        const current = answers[String(ex.id)]
        const feedback = result?.answers_detail.find(d => d.exercise_id === ex.id)
        const options = Array.isArray(ex.payload.options) ? (ex.payload.options as string[]) : []
        const words = Array.isArray(ex.payload.words) ? (ex.payload.words as string[]) : []
        const left = Array.isArray(ex.payload.left) ? (ex.payload.left as string[]) : []
        const right = Array.isArray(ex.payload.right) ? (ex.payload.right as string[]) : []

        return (
          <Card key={ex.id}>
            <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
              <span className="text-xs font-semibold uppercase tracking-wide text-brand">
                Câu {idx + 1} · {ex.exercise_type.replace(/_/g, ' ')}
              </span>
              <span className="text-xs text-muted">{ex.points} điểm</span>
            </div>
            <p className="mb-3 font-medium">{ex.prompt}</p>

            {/* Multiple choice & comprehension */}
            {options.length > 0 && (
              <div className="grid gap-2 sm:grid-cols-2">
                {options.map(opt => {
                  const selected = current === opt
                  return (
                    <button
                      key={opt}
                      type="button"
                      disabled={!!result}
                      onClick={() => setAns(ex.id, opt)}
                      className={`min-h-11 rounded-xl border px-3 py-2 text-left transition ${
                        selected ? 'border-brand bg-brand/10 font-semibold text-brand' : 'border-line bg-bg/40'
                      }`}
                    >
                      {opt}
                    </button>
                  )
                })}
              </div>
            )}

            {/* True / False */}
            {ex.exercise_type === 'true_false' && (
              <div className="flex gap-3">
                {[
                  { val: 'true', label: 'Đúng (True)' },
                  { val: 'false', label: 'Sai (False)' },
                ].map(item => (
                  <button
                    key={item.val}
                    type="button"
                    disabled={!!result}
                    onClick={() => setAns(ex.id, item.val)}
                    className={`min-h-11 flex-1 rounded-xl border px-4 font-medium ${
                      current === item.val ? 'border-brand bg-brand text-on-brand' : 'border-line'
                    }`}
                  >
                    {item.label}
                  </button>
                ))}
              </div>
            )}

            {/* Fill blank */}
            {ex.exercise_type === 'fill_blank' && (
              <div className="grid gap-1">
                <input
                  type="text"
                  disabled={!!result}
                  value={typeof current === 'string' ? current : ''}
                  onChange={e => setAns(ex.id, e.target.value)}
                  placeholder={typeof ex.payload.hint === 'string' ? `Gợi ý: ${ex.payload.hint}` : 'Nhập câu trả lời...'}
                  className="min-h-11 rounded-xl border border-line bg-surface px-3 text-base"
                />
              </div>
            )}

            {/* Sentence ordering */}
            {ex.exercise_type === 'sentence_ordering' && words.length > 0 && (() => {
              const selectedIdx = pickedOrderIndices[ex.id] ?? []
              return (
                <div className="grid gap-3">
                  <div className="flex min-h-12 flex-wrap items-center gap-1.5 rounded-xl border border-dashed border-line bg-bg/40 p-3 font-medium">
                    {selectedIdx.length > 0 ? (
                      selectedIdx.map((wordIdx, pos) => (
                        <button
                          key={`picked-${wordIdx}-${pos}`}
                          type="button"
                          disabled={!!result}
                          onClick={() =>
                            updateOrderIndices(
                              ex.id,
                              words,
                              selectedIdx.filter((_, idxPos) => idxPos !== pos)
                            )
                          }
                          title={result ? undefined : 'Bấm để bỏ từ này'}
                          className="inline-flex min-h-8 items-center gap-1 rounded-lg border border-brand/40 bg-brand/10 px-2.5 py-1 text-sm font-medium text-brand disabled:opacity-80"
                        >
                          <span>{words[wordIdx]}</span>
                          {!result && <span aria-hidden="true" className="text-xs opacity-70">×</span>}
                        </button>
                      ))
                    ) : (
                      <span className="text-muted">Bấm các từ bên dưới theo đúng thứ tự...</span>
                    )}
                  </div>
                  <div className="flex flex-wrap gap-2">
                    {words.map((w, wIdx) => {
                      const used = selectedIdx.includes(wIdx)
                      return (
                        <button
                          key={`${w}-${wIdx}`}
                          type="button"
                          disabled={!!result || used}
                          onClick={() => updateOrderIndices(ex.id, words, [...selectedIdx, wIdx])}
                          className="min-h-10 rounded-lg border border-line px-3 text-sm font-medium transition hover:border-brand disabled:opacity-40"
                        >
                          {w}
                        </button>
                      )
                    })}
                    {!result && selectedIdx.length > 0 && (
                      <button
                        type="button"
                        onClick={() => updateOrderIndices(ex.id, words, [])}
                        className="min-h-10 rounded-lg border border-line px-3 text-sm text-muted hover:border-brand"
                      >
                        Xóa chọn lại
                      </button>
                    )}
                  </div>
                </div>
              )
            })()}

            {/* Matching */}
            {ex.exercise_type === 'matching' && left.length > 0 && (
              <div className="grid gap-2">
                {left.map(lItem => {
                  const pairs = (current && typeof current === 'object' ? (current as Record<string, string>) : {})
                  return (
                    <div key={lItem} className="flex flex-wrap items-center justify-between gap-2 rounded-xl border border-line p-2">
                      <span className="font-semibold">{lItem}</span>
                      <select
                        disabled={!!result}
                        value={pairs[lItem] ?? ''}
                        onChange={e => setAns(ex.id, { ...pairs, [lItem]: e.target.value })}
                        className="min-h-10 rounded-lg border border-line bg-surface px-3 text-sm"
                      >
                        <option value="">-- Chọn đáp án --</option>
                        {right.map(rItem => (
                          <option key={rItem} value={rItem}>{rItem}</option>
                        ))}
                      </select>
                    </div>
                  )
                })}
              </div>
            )}

            {feedback && (
              <div className={`mt-3 rounded-xl p-3 text-sm ${feedback.correct ? 'bg-emerald-500/10 text-emerald-700 dark:text-emerald-300' : 'bg-red-500/10 text-red-700 dark:text-red-300'}`}>
                <p className="font-semibold">
                  {feedback.correct ? '✓ Chính xác!' : `✕ Chưa đúng. Đáp án: ${formatExpectedAnswer(feedback.expected)}`}
                </p>
                {feedback.explanation && <p className="mt-1 opacity-90">{feedback.explanation}</p>}
              </div>
            )}
          </Card>
        )
      })}

      {result ? (
        <Card>
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div>
              <h3 className="text-xl font-bold">
                Kết quả: {result.correct_count}/{result.total_questions} ({result.score_percent}%)
              </h3>
              <p className="text-sm text-muted">
                {result.passed
                  ? 'Chúc mừng! Bạn đã đạt yêu cầu (>= 70%) và tiến độ đã được lưu.'
                  : 'Cần đạt tối thiểu 70% để hoàn thành bài. Hãy xem giải thích và làm lại nhé!'}
              </p>
            </div>
            <Button variant="ghost" onClick={handleReset}>Làm lại bài tập</Button>
          </div>
        </Card>
      ) : (
        <div className="flex justify-end">
          <Button disabled={busy} onClick={() => onSubmit(answers, attemptKey)}>
            {busy ? 'Đang chấm điểm…' : 'Nộp bài & Chấm điểm'}
          </Button>
        </div>
      )}
    </div>
  )
}

export function CurriculaCatalogPage() {
  const [languages, setLanguages] = useState<CurriculumLanguage[]>([])
  const [selectedLang, setSelectedLang] = useState('en')
  const [levels, setLevels] = useState<ProficiencyLevelItem[]>([])
  const [selectedLevelId, setSelectedLevelId] = useState<number | null>(null)
  const [curricula, setCurricula] = useState<CurriculumSummary[]>([])
  const [search, setSearch] = useState('')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  const loadLanguages = useCallback(async () => {
    setLoading(true)
    setError('')
    try {
      const langs = await api<CurriculumLanguage[]>('/curriculum/languages')
      setLanguages(langs)
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => { loadLanguages() }, [loadLanguages])

  useEffect(() => {
    let active = true
    api<{ levels: ProficiencyLevelItem[] }>(`/curriculum/languages/${selectedLang}/levels`)
      .then(r => { if (active) { setLevels(r.levels); setSelectedLevelId(null) } })
      .catch(e => { if (active) setError((e as Error).message) })
    return () => { active = false }
  }, [selectedLang])

  useEffect(() => {
    let active = true
    const qs = new URLSearchParams({ language: selectedLang })
    if (selectedLevelId) qs.set('level_id', String(selectedLevelId))
    if (search.trim()) qs.set('q', search.trim())
    api<{ items: CurriculumSummary[] }>(`/curriculum/curricula?${qs}`)
      .then(r => { if (active) setCurricula(r.items) })
      .catch(e => { if (active) setError((e as Error).message) })
    return () => { active = false }
  }, [selectedLang, selectedLevelId, search])

  const activeLang = languages.find(l => l.code === selectedLang)

  if (loading) return <Loading />
  return (
    <div className="grid max-w-5xl gap-6">
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <h1 className="text-3xl font-bold">Thư viện Giáo trình Đa ngôn ngữ</h1>
          <p className="text-muted">Chọn ngôn ngữ → chọn khung trình độ chuẩn → học theo giáo trình và làm bài tập chấm điểm tức thì.</p>
        </div>
        <input
          type="search"
          value={search}
          onChange={e => setSearch(e.target.value)}
          placeholder="Tìm giáo trình..."
          className="min-h-11 w-full rounded-xl border border-line bg-surface px-3 text-base sm:w-64"
        />
      </div>

      {error && <p role="alert" className="rounded-xl bg-red-500/10 p-3 text-red-600">{error}</p>}

      {/* 7 Language Selector */}
      <div className="flex flex-wrap gap-2">
        {languages.map(lang => (
          <button
            key={lang.code}
            type="button"
            aria-pressed={lang.code === selectedLang}
            onClick={() => setSelectedLang(lang.code)}
            className={`min-h-11 rounded-full border px-4 py-2 text-sm font-medium transition ${
              lang.code === selectedLang
                ? 'border-brand bg-brand text-on-brand'
                : 'border-line bg-surface hover:border-brand'
            }`}
          >
            <span className="mr-1.5">{lang.flag_emoji}</span>
            {lang.name}
            <span className="ml-1.5 text-xs opacity-80">({lang.curricula_count})</span>
          </button>
        ))}
      </div>

      {/* Selected Language Overview & Proficiency Levels */}
      {activeLang && (
        <Card>
          <div className="flex flex-wrap items-start justify-between gap-3">
            <div>
              <h2 className="text-xl font-bold">
                {activeLang.flag_emoji} {activeLang.name} ({activeLang.native_name})
              </h2>
              <p className="mt-1 text-sm text-muted">{activeLang.description}</p>
            </div>
            <span className="rounded-full bg-brand/10 px-3 py-1 text-xs font-semibold text-brand">
              Khung: {activeLang.proficiency_system}
            </span>
          </div>
          <div className="mt-4 grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
            {levels.map(lv => {
              const active = selectedLevelId === lv.id
              return (
                <button
                  key={lv.id}
                  type="button"
                  onClick={() => setSelectedLevelId(active ? null : lv.id)}
                  className={`rounded-xl border p-3 text-left transition ${
                    active ? 'border-brand bg-brand/10' : 'border-line bg-bg/40 hover:border-brand/60'
                  }`}
                >
                  <div className="flex items-center justify-between gap-2">
                    <span className="font-semibold">{lv.name}</span>
                    <span className="rounded-full bg-surface px-2 py-0.5 text-xs text-muted">
                      {lv.curricula_count} giáo trình
                    </span>
                  </div>
                  <p className="mt-1 line-clamp-2 text-xs text-muted">{lv.description}</p>
                </button>
              )
            })}
          </div>
          {selectedLevelId && (() => {
            const lv = levels.find(x => x.id === selectedLevelId)
            if (!lv) return null
            return (
              <div className="mt-4 rounded-xl border border-line bg-bg/40 p-4 text-sm">
                <p className="font-semibold text-brand">{lv.name} — {lv.framework}</p>
                <p className="mt-1 text-xs text-muted">{lv.certificate_note}</p>
                <div className="mt-3 grid gap-3 sm:grid-cols-2">
                  <div>
                    <p className="font-semibold">Mục tiêu đầu ra</p>
                    <ul className="mt-1 list-disc pl-5 text-muted">
                      {lv.learning_outcomes.map(o => <li key={o}>{o}</li>)}
                    </ul>
                  </div>
                  <div>
                    <p className="font-semibold">Kiến thức cần đạt</p>
                    <ul className="mt-1 list-disc pl-5 text-muted">
                      {lv.required_knowledge.map(k => <li key={k}>{k}</li>)}
                    </ul>
                  </div>
                </div>
                <p className="mt-2 text-xs"><strong>Điều kiện hoàn thành:</strong> {lv.completion_criteria}</p>
              </div>
            )
          })()}
        </Card>
      )}

      {/* Curricula Grid */}
      {curricula.length === 0 ? (
        <EmptyState
          title="Chưa có giáo trình xuất bản cho trình độ này"
          hint="Cấu trúc trình độ đã sẵn sàng. Bạn có thể chọn trình độ khác hoặc tạo giáo trình trong trang Quản trị."
        />
      ) : (
        <div className="grid gap-4 md:grid-cols-2">
          {curricula.map(c => (
            <Card key={c.id}>
              <div className="flex items-start justify-between gap-2">
                <span className="rounded-full bg-brand/10 px-2.5 py-1 text-xs font-semibold text-brand">
                  {c.flag_emoji} {c.level_code} · {c.framework}
                </span>
                {c.enrolled && (
                  <span className="rounded-full bg-emerald-500/15 px-2.5 py-1 text-xs font-semibold text-emerald-700 dark:text-emerald-300">
                    Đang học ({c.progress_percent}%)
                  </span>
                )}
              </div>
              <h3 className="mt-2 text-lg font-bold">{c.title}</h3>
              <p className="mt-1 text-sm text-muted">{c.description}</p>
              <div className="mt-3 flex flex-wrap gap-3 text-xs text-muted">
                <span>{c.modules_count} chương</span>
                <span>•</span>
                <span>{c.lessons_count} bài học</span>
                <span>•</span>
                <span>~{c.estimated_hours} giờ</span>
              </div>
              {c.enrolled && (
                <progress className="mt-3 w-full accent-[var(--brand)]" value={c.completed_lessons} max={Math.max(c.lessons_count, 1)} />
              )}
              <div className="mt-4">
                <Link to={`/curricula/${c.slug}`} className={buttonClass()}>
                  {c.enrolled ? 'Tiếp tục học' : 'Xem giáo trình'}
                </Link>
              </div>
            </Card>
          ))}
        </div>
      )}
    </div>
  )
}

export function CurriculumDetailPage() {
  const { slug } = useParams()
  const [data, setData] = useState<CurriculumDetail | null>(null)
  const [loading, setLoading] = useState(true)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')
  const [expandedModules, setExpandedModules] = useState<Record<number, boolean>>({})
  const [skillFilter, setSkillFilter] = useState<string>('all')

  const load = useCallback(async () => {
    if (!slug) return
    setLoading(true)
    setError('')
    try {
      const res = await api<CurriculumDetail>(`/curriculum/curricula/${slug}`)
      setData(res)
      // Expand first incomplete module (or all modules when curriculum has <= 2 modules)
      const initExpanded: Record<number, boolean> = {}
      if (res.modules.length <= 2) {
        res.modules.forEach(m => { initExpanded[m.id] = true })
      } else {
        const firstActive = res.modules.find(m => m.completed_lessons < m.total_lessons) ?? res.modules[0]
        if (firstActive) initExpanded[firstActive.id] = true
      }
      setExpandedModules(initExpanded)
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setLoading(false)
    }
  }, [slug])

  useEffect(() => { load() }, [load])

  const enroll = async () => {
    if (!data) return
    setBusy(true)
    try {
      await api(`/curriculum/curricula/${data.id}/enroll`, 'POST')
      await load()
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setBusy(false)
    }
  }

  const toggleModule = (modId: number) =>
    setExpandedModules(prev => ({ ...prev, [modId]: !prev[modId] }))

  const setAllModules = (open: boolean) => {
    if (!data) return
    const next: Record<number, boolean> = {}
    data.modules.forEach(m => { next[m.id] = open })
    setExpandedModules(next)
  }

  if (loading) return <Loading />
  if (error || !data) return <div className="grid gap-3"><p role="alert" className="text-red-600">{error || 'Không tìm thấy giáo trình.'}</p><Link to="/curricula" className={buttonClass('ghost')}>← Về thư viện giáo trình</Link></div>

  const allSkills = Array.from(
    new Set(data.modules.flatMap(m => m.units.flatMap(u => u.lessons.map(l => l.skill_focus))))
  )

  return (
    <div className="grid max-w-4xl gap-5">
      <Link to="/curricula" className="text-sm text-brand underline">← Thư viện giáo trình</Link>
      <Card>
        <div className="flex flex-wrap items-start justify-between gap-4">
          <div className="max-w-2xl">
            <span className="rounded-full bg-brand/10 px-3 py-1 text-xs font-semibold text-brand">
              {data.language?.flag_emoji} {data.language?.name} · {data.level?.name}
            </span>
            <h1 className="mt-2 text-2xl font-bold md:text-3xl">{data.title}</h1>
            <p className="mt-2 text-muted">{data.description}</p>
            {data.prerequisites && <p className="mt-2 text-xs text-muted"><strong>Điều kiện tham gia:</strong> {data.prerequisites}</p>}
          </div>
          <div className="flex flex-col gap-2">
            {!data.enrolled ? (
              <Button disabled={busy} onClick={enroll}>{busy ? 'Đang đăng ký…' : 'Đăng ký giáo trình'}</Button>
            ) : data.next_lesson_id ? (
              <Link to={`/curricula/lesson/${data.next_lesson_id}`} className={buttonClass()}>Tiếp tục học →</Link>
            ) : (
              <span className="rounded-xl bg-emerald-500/15 px-4 py-2 text-sm font-semibold text-emerald-700 dark:text-emerald-300">✓ Đã hoàn thành giáo trình</span>
            )}
          </div>
        </div>

        <div className="mt-4">
          <div className="mb-1 flex justify-between text-sm">
            <span>Tiến độ tổng thể: {data.completed_lessons}/{data.total_lessons} bài · {data.modules.length} chương</span>
            <span className="font-semibold">{data.progress_percent}%</span>
          </div>
          <progress className="w-full accent-[var(--brand)]" value={data.completed_lessons} max={Math.max(data.total_lessons, 1)} />
        </div>

        {data.learning_goals.length > 0 && (
          <div className="mt-4 border-t border-line pt-3">
            <p className="text-sm font-semibold">Mục tiêu học tập</p>
            <ul className="mt-1 grid gap-1 text-sm text-muted sm:grid-cols-2">
              {data.learning_goals.map(g => <li key={g}>✓ {g}</li>)}
            </ul>
          </div>
        )}
      </Card>

      {/* Filter & Expand/Collapse toolbar for multi-module curricula */}
      {data.modules.length > 1 && (
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div className="flex flex-wrap gap-1.5">
            <button
              type="button"
              onClick={() => setSkillFilter('all')}
              className={`min-h-9 rounded-full border px-3 text-xs font-medium transition ${
                skillFilter === 'all' ? 'border-brand bg-brand text-on-brand' : 'border-line bg-surface hover:border-brand'
              }`}
            >
              Tất cả ({data.total_lessons})
            </button>
            {allSkills.map(sk => (
              <button
                key={sk}
                type="button"
                onClick={() => setSkillFilter(sk)}
                className={`min-h-9 rounded-full border px-3 text-xs font-medium transition ${
                  skillFilter === sk ? 'border-brand bg-brand text-on-brand' : 'border-line bg-surface hover:border-brand'
                }`}
              >
                {SKILL_LABELS[sk] ?? sk}
              </button>
            ))}
          </div>
          <div className="flex gap-2">
            <button type="button" onClick={() => setAllModules(true)} className="text-xs font-medium text-brand underline">
              Mở tất cả chương
            </button>
            <span className="text-xs text-muted">·</span>
            <button type="button" onClick={() => setAllModules(false)} className="text-xs font-medium text-muted underline">
              Thu gọn
            </button>
          </div>
        </div>
      )}

      {data.modules.map(mod => {
        const isOpen = skillFilter !== 'all' || !!expandedModules[mod.id]
        const filteredUnits = mod.units
          .map(u => ({
            ...u,
            lessons: skillFilter === 'all' ? u.lessons : u.lessons.filter(l => l.skill_focus === skillFilter),
          }))
          .filter(u => u.lessons.length > 0 || skillFilter === 'all')

        if (skillFilter !== 'all' && filteredUnits.length === 0) return null

        return (
          <Card key={mod.id}>
            <button
              type="button"
              aria-expanded={isOpen}
              onClick={() => toggleModule(mod.id)}
              className="flex w-full flex-wrap items-center justify-between gap-2 text-left"
            >
              <div className="min-w-0 flex-1">
                <h2 className="text-lg font-bold md:text-xl">{mod.title}</h2>
                {mod.description && <p className="mt-0.5 text-sm text-muted">{mod.description}</p>}
              </div>
              <div className="flex items-center gap-3">
                <span className="text-sm font-semibold text-brand">
                  {mod.completed_lessons}/{mod.total_lessons} bài ({mod.progress_percent}%)
                </span>
                <span className="rounded-lg border border-line px-2 py-0.5 text-xs text-muted">
                  {isOpen ? '▲ Thu gọn' : '▼ Mở chương'}
                </span>
              </div>
            </button>
            <progress className="my-3 w-full accent-[var(--brand)]" value={mod.completed_lessons} max={Math.max(mod.total_lessons, 1)} />

            {isOpen && (
              <>
                {mod.objectives && mod.objectives.length > 0 && (
                  <ul className="mb-4 grid gap-1 rounded-xl bg-bg/40 p-3 text-xs text-muted">
                    {mod.objectives.map(obj => <li key={obj}>• {obj}</li>)}
                  </ul>
                )}
                <div className="grid gap-4">
                  {filteredUnits.map(u => (
                    <div key={u.id} className="grid gap-2">
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <div>
                          <h3 className="text-sm font-semibold uppercase tracking-wide text-brand">{u.title}</h3>
                          {u.description && <p className="text-xs text-muted">{u.description}</p>}
                        </div>
                        {(u.unit_assessment_count ?? 0) > 0 && (
                          <Link to={`/curricula/unit/${u.id}/assessment`} className="text-xs font-semibold text-brand underline">
                            Kiểm tra Unit ({u.unit_assessment_count} câu) →
                          </Link>
                        )}
                      </div>
                      {u.lessons.map(lesson => (
                        <div key={lesson.id} className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-line bg-bg/40 p-3">
                          <div className="min-w-0 flex-1">
                            <div className="flex flex-wrap items-center gap-2">
                              <span className="font-semibold">{lesson.title}</span>
                              <span className="rounded-full bg-surface px-2 py-0.5 text-xs text-muted">
                                {SKILL_LABELS[lesson.skill_focus] ?? lesson.skill_focus}
                              </span>
                              {lesson.status === 'completed' && (
                                <span className="rounded-full bg-emerald-500/15 px-2 py-0.5 text-xs font-semibold text-emerald-700 dark:text-emerald-300">
                                  ✓ Đã xong ({lesson.best_score}%)
                                </span>
                              )}
                            </div>
                            <p className="mt-0.5 text-xs text-muted">{lesson.objective} · ~{lesson.estimated_minutes} phút · {lesson.exercises_count} bài tập</p>
                          </div>
                          <Link to={`/curricula/lesson/${lesson.id}`} className={buttonClass(lesson.status === 'completed' ? 'ghost' : 'primary')}>
                            {lesson.status === 'completed' ? 'Ôn tập' : 'Học bài'}
                          </Link>
                        </div>
                      ))}
                    </div>
                  ))}
                </div>

                {mod.assessment_questions_count > 0 && (
                  <div className="mt-4 flex flex-wrap items-center justify-between gap-2 border-t border-line pt-3">
                    <span className="text-sm font-medium">Bài kiểm tra chương ({mod.assessment_questions_count} câu hỏi)</span>
                    <Link to={`/curricula/module/${mod.id}/assessment`} className={buttonClass('ghost')}>Làm kiểm tra chương</Link>
                  </div>
                )}
              </>
            )}
          </Card>
        )
      })}

      {(data.final_assessment_count ?? 0) > 0 && (
        <Card>
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div>
              <h2 className="text-lg font-bold">Bài kiểm tra tổng kết giáo trình (Final Assessment)</h2>
              <p className="text-sm text-muted">Đánh giá năng lực tổng hợp ({data.final_assessment_count} câu hỏi, đạt &gt;= 70% để nhận XP thưởng).</p>
            </div>
            <Link to={`/curricula/${data.id}/final-assessment`} className={buttonClass()}>Làm Final Assessment →</Link>
          </div>
        </Card>
      )}
    </div>
  )
}

export function LessonDetailPage() {
  const { lessonId } = useParams()
  const { user } = useAuth()
  const navigate = useNavigate()
  const [lesson, setLesson] = useState<LessonDetail | null>(null)
  const [loading, setLoading] = useState(true)
  const [busy, setBusy] = useState(false)
  const [retrying, setRetrying] = useState(false)
  const [error, setError] = useState('')
  const [result, setResult] = useState<ExerciseSubmissionResult | null>(null)
  const [lessonVocab, setLessonVocab] = useState<VocabularyEntryItem[]>([])
  const [vocabLoading, setVocabLoading] = useState(false)
  const [vocabError, setVocabError] = useState('')
  const [lessonAudio, setLessonAudio] = useState<LessonListeningPronunciationResponse | null>(null)
  const [lessonAudioLoading, setLessonAudioLoading] = useState(false)
  const lessonAudioRequest = useRef(0)
  const [showHint, setShowHint] = useState(false)
  const [showScript, setShowScript] = useState(false)
  const [audioRate, setAudioRate] = useState(0.9)
  const [audioError, setAudioError] = useState('')
  const [writingDraft, setWritingDraft] = useState('')
  const [draftSavedNotice, setDraftSavedNotice] = useState(false)
  const [startedAt, setStartedAt] = useState(() => Date.now())
  const [restoredAnswers, setRestoredAnswers] = useState<Record<string, unknown>>({})
  const [sessionNotice, setSessionNotice] = useState('')
  const sessionRevRef = useRef<number | null>(null)
  const saveTimerRef = useRef<number | null>(null)

  const writingDraftKey = user?.id && lessonId ? `bearlingo_writing_draft_u${user.id}_l${lessonId}` : null
  const sessionBackupKey = user?.id && lessonId ? `bearlingo_session_u${user.id}_l${lessonId}` : null

  const load = useCallback(async (silent = false) => {
    if (!lessonId) return
    if (!silent) setLoading(true)
    setError('')
    try {
      setLesson(await api<LessonDetail>(`/curriculum/lessons/${lessonId}`))
    } catch (e) {
      setError((e as Error).message)
    } finally {
      if (!silent) setLoading(false)
    }
  }, [lessonId])

  const loadLessonVocab = useCallback(async () => {
    if (!lessonId) return
    setVocabLoading(true)
    setVocabError('')
    try {
      const res = await api<LessonVocabularyResponse>(`/vocabulary/lessons/${lessonId}`)
      setLessonVocab(res.items || [])
    } catch (e) {
      setVocabError((e as Error).message)
    } finally {
      setVocabLoading(false)
    }
  }, [lessonId])

  const loadLessonAudio = useCallback(async (silent = false) => {
    if (!lessonId) return
    const request = ++lessonAudioRequest.current
    if (!silent) setLessonAudioLoading(true)
    try {
      const res = await api<LessonListeningPronunciationResponse>(`/listening/lessons/${lessonId}`)
      if (request === lessonAudioRequest.current) setLessonAudio(res)
    } catch {
      if (request === lessonAudioRequest.current && !silent) setLessonAudio(null)
    } finally {
      if (request === lessonAudioRequest.current) setLessonAudioLoading(false)
    }
  }, [lessonId])

  const loadLessonSession = useCallback(async () => {
    if (!lessonId) return
    setSessionNotice('')
    try {
      const sess = await api<LessonSessionState>(`/journey/sessions/${lessonId}`)
      sessionRevRef.current = sess.revision
      let merged = sess.draft_answers || {}
      let notice = ''
      if (sess.content_changed) {
        notice = 'Nội dung bài tập vừa được cập nhật — các câu trả lời cũ không còn khớp đã được lọc an toàn.'
      } else if (Object.keys(merged).length > 0) {
        notice = `Đã khôi phục ${Object.keys(merged).length} câu trả lời nháp từ phiên học trước.`
      }
      if (Object.keys(merged).length === 0 && sessionBackupKey && typeof window !== 'undefined') {
        try {
          const raw = window.localStorage.getItem(sessionBackupKey)
          if (raw) {
            const parsed = JSON.parse(raw) as { answers?: Record<string, unknown> }
            if (parsed.answers && Object.keys(parsed.answers).length > 0) {
              merged = parsed.answers
              notice = 'Đã khôi phục bản nháp cục bộ từ lần học bị gián đoạn.'
            }
          }
        } catch {
          // Ignore malformed local storage
        }
      }
      setRestoredAnswers(merged)
      setSessionNotice(notice)
    } catch {
      if (sessionBackupKey && typeof window !== 'undefined') {
        try {
          const raw = window.localStorage.getItem(sessionBackupKey)
          if (raw) {
            const parsed = JSON.parse(raw) as { answers?: Record<string, unknown> }
            if (parsed.answers && Object.keys(parsed.answers).length > 0) {
              setRestoredAnswers(parsed.answers)
              setSessionNotice('Đang ngoại tuyến — đã khôi phục câu trả lời nháp cục bộ.')
            }
          }
        } catch {
          // Ignore storage error
        }
      }
    }
  }, [lessonId, sessionBackupKey])

  const persistDraftAnswers = useCallback(
    (nextAnswers: Record<string, unknown>) => {
      if (!lessonId) return
      if (sessionBackupKey && typeof window !== 'undefined') {
        try {
          if (Object.keys(nextAnswers).length > 0) {
            window.localStorage.setItem(sessionBackupKey, JSON.stringify({ answers: nextAnswers, savedAt: Date.now() }))
          } else {
            window.localStorage.removeItem(sessionBackupKey)
          }
        } catch {
          // Ignore storage quota errors
        }
      }
      if (saveTimerRef.current) window.clearTimeout(saveTimerRef.current)
      saveTimerRef.current = window.setTimeout(async () => {
        try {
          const saved = await api<LessonSessionState>(`/journey/sessions/${lessonId}`, 'PUT', {
            current_section: 'exercises',
            current_exercise_index: Math.max(0, Object.keys(nextAnswers).length - 1),
            draft_answers: nextAnswers,
            expected_revision: sessionRevRef.current ?? undefined,
          })
          sessionRevRef.current = saved.revision
          if (Object.keys(nextAnswers).length > 0) {
            setSessionNotice('Đã tự động lưu tiến độ phiên học trên máy chủ.')
          }
        } catch (err) {
          const msg = (err as Error).message || ''
          if (msg.includes('tab') || msg.includes('409')) {
            setSessionNotice('Phát hiện bản lưu mới hơn từ tab/thiết bị khác — đang đồng bộ lại…')
            void loadLessonSession()
          } else {
            setSessionNotice('Tạm mất kết nối máy chủ — câu trả lời nháp đang được giữ an toàn cục bộ.')
          }
        }
      }, 600)
    },
    [lessonId, sessionBackupKey, loadLessonSession]
  )

  useEffect(() => {
    setResult(null)
    setLessonVocab([])
    setLessonAudio(null)
    setRestoredAnswers({})
    setSessionNotice('')
    sessionRevRef.current = null
    setShowHint(false)
    setShowScript(false)
    setStartedAt(Date.now())
    if (typeof window !== 'undefined') window.scrollTo({ top: 0 })
    load(false)
    loadLessonVocab()
    loadLessonAudio()
    void loadLessonSession()
    return () => {
      if (saveTimerRef.current) window.clearTimeout(saveTimerRef.current)
    }
  }, [load, loadLessonVocab, loadLessonAudio, loadLessonSession])

  useEffect(() => {
    if (!writingDraftKey || typeof window === 'undefined') {
      setWritingDraft('')
      setDraftSavedNotice(false)
      return
    }
    try {
      const saved = window.localStorage.getItem(writingDraftKey) || ''
      setWritingDraft(saved)
      setDraftSavedNotice(Boolean(saved))
    } catch {
      setWritingDraft('')
      setDraftSavedNotice(false)
    }
  }, [writingDraftKey])

  const handleWritingDraftChange = (val: string) => {
    setWritingDraft(val)
    if (!writingDraftKey || typeof window === 'undefined') return
    try {
      if (val.trim()) {
        window.localStorage.setItem(writingDraftKey, val)
        setDraftSavedNotice(true)
      } else {
        window.localStorage.removeItem(writingDraftKey)
        setDraftSavedNotice(false)
      }
    } catch {
      // Ignore storage quota / privacy mode errors gracefully
    }
  }

  const handleClearWritingDraft = () => {
    setWritingDraft('')
    setDraftSavedNotice(false)
    if (!writingDraftKey || typeof window === 'undefined') return
    try {
      window.localStorage.removeItem(writingDraftKey)
    } catch {
      // Ignore storage errors
    }
  }

  const submit = async (answers: Record<string, unknown>, idempotencyKey: string) => {
    if (!lesson) return
    setBusy(true)
    setError('')
    try {
      const elapsed = Math.max(5, Math.floor((Date.now() - startedAt) / 1000))
      const res = await api<ExerciseSubmissionResult>(`/curriculum/lessons/${lesson.id}/submit`, 'POST', {
        answers,
        time_spent_seconds: elapsed,
        idempotency_key: idempotencyKey,
      })
      setResult(res)
      if (sessionBackupKey && typeof window !== 'undefined') {
        try { window.localStorage.removeItem(sessionBackupKey) } catch { /* ignore */ }
      }
      setSessionNotice('')
      window.dispatchEvent(new Event('notifications-updated'))
      // Update progress & submission history locally without replacing active exercises while feedback is displayed
      setLesson(prev => {
        if (!prev) return prev
        const nextBest = Math.max(prev.progress.best_score, res.score_percent)
        const nextStatus = res.passed || prev.progress.status === 'completed' ? 'completed' : 'in_progress'
        const newSub = {
          id: res.submission_id,
          score_percent: res.score_percent,
          correct_count: res.correct_count,
          total_questions: res.total_questions,
          passed: res.passed,
          submitted_at: res.submitted_at,
        }
        const mergedHistory = prev.recent_submissions.some(s => s.id === newSub.id)
          ? prev.recent_submissions
          : [newSub, ...prev.recent_submissions].slice(0, 10)
        return {
          ...prev,
          progress: {
            ...prev.progress,
            status: nextStatus,
            best_score: nextBest,
            attempts_count: res.idempotent_replay ? prev.progress.attempts_count : prev.progress.attempts_count + 1,
          },
          recent_submissions: mergedHistory,
        }
      })
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setBusy(false)
    }
  }

  const handleRetry = async () => {
    setResult(null)
    setStartedAt(Date.now())
    setRetrying(true)
    try {
      await load(true)
    } finally {
      setRetrying(false)
    }
  }

  if (loading) return <Loading />
  if (error || !lesson) return <div className="grid gap-3"><p role="alert" className="text-red-600">{error || 'Không tìm thấy bài học.'}</p><Link to="/curricula" className={buttonClass('ghost')}>← Về thư viện giáo trình</Link></div>

  const { content } = lesson
  const langCode = lesson.curriculum.language_code
  const readingBody = content.reading?.text ?? content.reading?.passage ?? ''
  const readingTranslation = content.reading?.translation ?? content.reading?.translation_hint ?? ''
  const listeningText =
    content.listening?.transcript ??
    content.listening?.audio_text ??
    (content.listening?.script ? content.listening.script.join(' ') : '')
  const listeningLines = content.listening?.transcript
    ? content.listening.transcript.split('\n').filter(Boolean)
    : content.listening?.script ?? []
  const listeningViLines = content.listening?.transcript_vi
    ? content.listening.transcript_vi.split('\n').filter(Boolean)
    : []
  const writingPrompt = content.writing?.task ?? content.writing?.prompt ?? ''
  const writingStructure = content.writing?.structure_guide ?? content.writing?.structure ?? []
  const writingChecklist = content.writing?.checklist ?? content.writing?.rubric ?? []
  const listeningExpressions = content.listening?.key_expressions ?? content.listening?.key_phrases ?? []
  const speakingScenario = content.speaking?.scenario ?? content.speaking?.situation ?? ''
  const speakingPhrases = content.speaking?.useful_phrases ?? content.speaking?.useful_expressions ?? []
  const draftWordCount = writingDraft.trim() ? writingDraft.trim().split(/\s+/).length : 0

  const renderLines = (val?: string | string[]) => {
    if (!val) return null
    if (Array.isArray(val)) {
      return (
        <ul className="mt-0.5 list-disc space-y-0.5 pl-4">
          {val.map(item => <li key={item}>{item}</li>)}
        </ul>
      )
    }
    return <p className="mt-0.5">{val}</p>
  }

  const handleLessonVocabStateChange = (vocabId: number, nextState: VocabularyUserState) => {
    setLessonVocab(prev => prev.map(item => (item.id === vocabId ? { ...item, user_state: nextState } : item)))
  }

  return (
    <div className="grid max-w-4xl gap-5">
      <div className="flex flex-wrap items-center justify-between gap-2 text-sm">
        <Link to={`/curricula/${lesson.curriculum.slug}`} className="text-brand underline">← {lesson.curriculum.title}</Link>
        <span className="text-muted">
          {lesson.navigation && (
            <span className="mr-2 font-medium">
              Bài {lesson.navigation.lesson_index}/{lesson.navigation.total_lessons_in_curriculum} ·
            </span>
          )}
          {lesson.progress.status === 'completed' ? `✓ Đã hoàn thành (Cao nhất: ${lesson.progress.best_score}%)` : 'Chưa hoàn thành'}
        </span>
      </div>

      {/* Lesson Header, Objectives & Introduction */}
      <Card>
        <div className="flex flex-wrap items-center gap-2">
          <span className="rounded-full bg-brand/10 px-3 py-1 text-xs font-semibold text-brand">
            {SKILL_LABELS[lesson.skill_focus] ?? lesson.skill_focus} · ~{lesson.estimated_minutes} phút
          </span>
          {lesson.unit && (
            <span className="rounded-full bg-bg px-3 py-1 text-xs text-muted">{lesson.unit.title}</span>
          )}
        </div>
        <h1 className="mt-2 text-2xl font-bold md:text-3xl">{lesson.title}</h1>
        <p className="mt-1 text-muted">{lesson.objective}</p>

        {content.introduction && (
          <div className="mt-4 rounded-xl border border-brand/20 bg-brand/5 p-3.5 text-sm leading-relaxed">
            <p className="mb-1 text-xs font-semibold uppercase tracking-wide text-brand">Dẫn nhập bài học</p>
            <p>{content.introduction}</p>
          </div>
        )}

        {content.learning_objectives && content.learning_objectives.length > 0 && (
          <div className="mt-4 border-t border-line pt-3">
            <p className="text-xs font-semibold uppercase tracking-wide text-muted">Mục tiêu đầu ra bài học</p>
            <ul className="mt-1.5 grid gap-1 text-sm">
              {content.learning_objectives.map(obj => (
                <li key={obj}>✓ {obj}</li>
              ))}
            </ul>
          </div>
        )}
      </Card>

      {/* Interactive Kana Chart (Japanese Foundations) */}
      {content.kana_table && content.kana_table.length > 0 && (
        <Card>
          <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
            <div>
              <h2 className="text-xl font-bold">Bảng chữ Kana trong bài</h2>
              <p className="text-xs text-muted">
                Chạm từng ô để nghe phát âm chậm 0.75x (Web Speech TTS · ja-JP).
              </p>
            </div>
          </div>
          <div className="grid gap-3">
            {content.kana_table.map(row => (
              <div key={row.row} className="rounded-xl border border-line bg-bg/40 p-3">
                <p className="mb-2 text-xs font-semibold uppercase tracking-wide text-brand">{row.row}</p>
                <div className="flex flex-wrap gap-2">
                  {row.chars.map(cell => {
                    const spoken = cell.split(/\s+/)[0] || cell
                    return (
                      <button
                        key={cell}
                        type="button"
                        lang="ja"
                        onClick={() => speakText(spoken, 'ja', 0.75)}
                        title={`Nghe phát âm ${spoken}`}
                        className="ja-text min-h-11 rounded-xl border border-line bg-surface px-3 py-1.5 text-sm font-medium transition hover:border-brand hover:text-brand"
                      >
                        {cell}
                      </button>
                    )
                  })}
                </div>
              </div>
            ))}
          </div>
        </Card>
      )}

      {/* Kanji Study Cards (Japanese N5–N4) */}
      {content.kanji_list && content.kanji_list.length > 0 && (
        <Card>
          <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
            <div>
              <h2 className="text-xl font-bold">Chữ Hán (Kanji) trọng tâm</h2>
              <p className="text-xs text-muted">
                Học mặt chữ theo âm On/Kun và từ ghép thực tế (chạm ví dụ để nghe phát âm).
              </p>
            </div>
          </div>
          <div className="grid gap-3 sm:grid-cols-2">
            {content.kanji_list.map(item => (
              <div key={item.char} className="grid gap-2 rounded-xl border border-line bg-bg/40 p-3.5 text-sm">
                <div className="flex items-start justify-between gap-2">
                  <span lang="ja" className="ja-text text-xl font-bold tracking-wide text-brand">{item.char}</span>
                  <span className="rounded-full bg-surface px-2.5 py-0.5 text-xs font-medium text-ink">{item.meaning}</span>
                </div>
                <div className="flex flex-wrap gap-x-4 gap-y-1 text-xs text-muted">
                  {item.on && <span><strong>On:</strong> <span lang="ja" className="ja-text">{item.on}</span></span>}
                  {item.kun && <span><strong>Kun:</strong> <span lang="ja" className="ja-text">{item.kun}</span></span>}
                </div>
                {item.examples && item.examples.length > 0 && (
                  <div className="flex flex-wrap gap-1.5 pt-0.5">
                    {item.examples.map(ex => {
                      const spoken = ex.split('(')[0]?.trim() || ex
                      return (
                        <button
                          key={ex}
                          type="button"
                          lang="ja"
                          onClick={() => speakText(spoken, 'ja', 0.85)}
                          className="ja-text rounded-lg border border-line bg-surface px-2 py-1 text-xs transition hover:border-brand"
                        >
                          🔊 {ex}
                        </button>
                      )
                    })}
                  </div>
                )}
                {item.note && <p className="text-xs text-muted">{item.note}</p>}
              </div>
            ))}
          </div>
        </Card>
      )}

      {/* Unified Canonical Vocabulary Flashcards & SRS (Part 25B) */}
      {vocabLoading ? (
        <Card>
          <p className="mb-2 text-sm font-semibold text-muted">Đang tải từ vựng chuẩn hóa của bài học…</p>
          <Loading />
        </Card>
      ) : vocabError ? (
        <Card>
          <div role="alert" className="flex flex-wrap items-center justify-between gap-2 text-sm text-red-600">
            <span>Không tải được từ vựng bài học: {vocabError}</span>
            <Button variant="ghost" onClick={loadLessonVocab}>Thử lại</Button>
          </div>
        </Card>
      ) : lessonVocab.length > 0 ? (
        <VocabularyFlashcards
          items={lessonVocab}
          title="Từ vựng trọng tâm & Flashcards SRS"
          defaultMode="grid"
          onStateChange={handleLessonVocabStateChange}
          headerExtra={
            <Link to="/study" className={buttonClass('ghost')}>
              Mở Kho từ vựng & SRS →
            </Link>
          }
        />
      ) : (
        <Card>
          <div className="flex flex-wrap items-center justify-between gap-2 text-sm">
            <div>
              <p className="font-semibold">Từ vựng bài học</p>
              <p className="text-xs text-muted">
                Bài học này tập trung luyện kỹ năng ({SKILL_LABELS[lesson.skill_focus] ?? lesson.skill_focus}) và không có danh sách thẻ từ vựng riêng.
              </p>
            </div>
            <Link to="/study" className={buttonClass('ghost')}>
              Mở Kho từ vựng & SRS →
            </Link>
          </div>
        </Card>
      )}

      {/* Grammar */}
      {content.grammar && content.grammar.length > 0 && (
        <Card>
          <h2 className="mb-3 text-xl font-bold">Ngữ pháp trọng tâm</h2>
          <div className="grid gap-4">
            {content.grammar.map(g => (
              <div key={g.title} className="grid gap-2.5 rounded-xl border border-line bg-bg/40 p-4 text-sm">
                <h3 className="text-base font-bold text-brand">{g.title}</h3>
                {g.formula && <p className="rounded-lg bg-surface p-2.5 font-mono text-xs">{g.formula}</p>}
                {g.explanation && <p className="leading-relaxed">{g.explanation}</p>}
                {g.usage && <p className="text-muted"><strong>Cách dùng:</strong> {g.usage}</p>}
                {g.conditions && <p className="text-xs text-muted"><strong>Điều kiện lưu ý:</strong> {g.conditions}</p>}

                {(g.affirmative || g.negative || g.question) && (
                  <div className="grid gap-2 rounded-lg border border-line bg-surface p-3 text-xs sm:grid-cols-3">
                    {g.affirmative && (
                      <div>
                        <p className="font-semibold text-emerald-700 dark:text-emerald-300">(+) Khẳng định</p>
                        {renderLines(g.affirmative)}
                      </div>
                    )}
                    {g.negative && (
                      <div>
                        <p className="font-semibold text-red-700 dark:text-red-300">(-) Phủ định</p>
                        {renderLines(g.negative)}
                      </div>
                    )}
                    {g.question && (
                      <div>
                        <p className="font-semibold text-brand">(?) Nghi vấn</p>
                        {renderLines(g.question)}
                      </div>
                    )}
                  </div>
                )}

                {g.comparison && (
                  <div className="rounded-lg border border-brand/20 bg-brand/5 p-2.5 text-xs">
                    <strong>So sánh & Phân biệt:</strong> {g.comparison}
                  </div>
                )}

                {g.examples && g.examples.length > 0 && (
                  <div>
                    <p className="font-semibold">Ví dụ thực tế:</p>
                    <ul className="mt-1 list-disc space-y-0.5 pl-5 text-muted">
                      {g.examples.map(ex => <li key={ex}>{ex}</li>)}
                    </ul>
                  </div>
                )}

                {g.common_mistakes && g.common_mistakes.length > 0 && (
                  <div className="rounded-lg bg-amber-500/10 p-2.5 text-amber-800 dark:text-amber-200">
                    <p className="font-semibold">Lỗi thường gặp cần tránh:</p>
                    <ul className="mt-1 list-disc space-y-0.5 pl-5">
                      {g.common_mistakes.map(m => <li key={m}>{m}</li>)}
                    </ul>
                  </div>
                )}
              </div>
            ))}
          </div>
        </Card>
      )}

      {/* Reading */}
      {content.reading && readingBody && (
        <Card>
          <h2 className="mb-1 text-xl font-bold">Bài đọc hiểu{content.reading.title ? `: ${content.reading.title}` : ''}</h2>
          {content.reading.context && <p className="mb-2 text-xs text-muted">{content.reading.context}</p>}
          <div className="mt-2 space-y-3 whitespace-pre-line rounded-xl border border-line bg-bg/40 p-4 leading-relaxed">
            {readingBody}
          </div>

          {content.reading.key_vocabulary && content.reading.key_vocabulary.length > 0 && (
            <div className="mt-3">
              <p className="mb-1.5 text-xs font-semibold uppercase tracking-wide text-muted">Từ vựng trong bài đọc</p>
              <div className="flex flex-wrap gap-2">
                {content.reading.key_vocabulary.map(kv => (
                  <span key={kv.word} className="rounded-lg border border-line bg-surface px-2.5 py-1 text-xs">
                    <strong className="text-brand">{kv.word}</strong>: {kv.meaning}
                  </span>
                ))}
              </div>
            </div>
          )}

          {(!content.reading.key_vocabulary || content.reading.key_vocabulary.length === 0) &&
            content.reading.vocabulary_highlights &&
            content.reading.vocabulary_highlights.length > 0 && (
              <div className="mt-3">
                <p className="mb-1.5 text-xs font-semibold uppercase tracking-wide text-muted">Từ vựng nổi bật trong bài đọc</p>
                <div className="flex flex-wrap gap-2">
                  {content.reading.vocabulary_highlights.map(item => (
                    <span key={item} className="rounded-lg border border-line bg-surface px-2.5 py-1 text-xs">
                      {item}
                    </span>
                  ))}
                </div>
              </div>
            )}

          {content.reading.strategy_tips && content.reading.strategy_tips.length > 0 && (
            <div className="mt-3 rounded-xl bg-brand/5 p-3 text-xs">
              <p className="font-semibold text-brand">Chiến lược đọc hiểu</p>
              <ul className="mt-1 list-disc pl-4 text-muted">
                {content.reading.strategy_tips.map(t => <li key={t}>{t}</li>)}
              </ul>
            </div>
          )}

          {content.reading.comprehension_questions && content.reading.comprehension_questions.length > 0 && (
            <div className="mt-3 text-sm">
              <p className="font-semibold">Câu hỏi tự kiểm tra nhanh:</p>
              <ul className="mt-1 list-disc pl-5 text-muted">
                {content.reading.comprehension_questions.map(q => <li key={q}>{q}</li>)}
              </ul>
            </div>
          )}

          {readingTranslation && (
            <div className="mt-3">
              <Button variant="ghost" onClick={() => setShowHint(s => !s)}>
                {showHint ? 'Ẩn bản dịch tiếng Việt' : 'Xem bản dịch tiếng Việt'}
              </Button>
              {showHint && (
                <p className="mt-2 whitespace-pre-line rounded-xl bg-bg/50 p-3 text-sm text-muted">
                  {readingTranslation}
                </p>
              )}
            </div>
          )}
        </Card>
      )}

      {/* Listening */}
      {content.listening && (
        <Card>
          <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
            <h2 className="text-xl font-bold">Bài luyện nghe</h2>
            <span className="rounded-full bg-amber-500/15 px-2.5 py-0.5 text-xs font-medium text-amber-800 dark:text-amber-200">
              {content.listening.audio_status === 'studio_audio'
                ? 'Nguồn phát: Audio chuẩn'
                : 'Nguồn phát: TTS trình duyệt + Transcript (chưa có audio phòng thu)'}
            </span>
          </div>
          {content.listening.scenario && <p className="mb-1 text-sm font-medium">{content.listening.scenario}</p>}
          {(content.listening.audio_notice || content.listening.audio_note || content.listening.speaker_notes) && (
            <p className="mb-2 text-xs text-muted">
              {content.listening.audio_notice ?? content.listening.audio_note ?? content.listening.speaker_notes}
            </p>
          )}
          {content.listening.playback_speed_hint && (
            <p className="mb-3 text-xs text-brand">Gợi ý tốc độ: {content.listening.playback_speed_hint}</p>
          )}
          <div className="flex flex-wrap items-center gap-2">
            {typeof window !== 'undefined' && 'speechSynthesis' in window ? (
              <>
                <Button
                  onClick={() => {
                    setAudioError('')
                    const ok = speakText(listeningText, langCode, audioRate)
                    if (!ok) setAudioError('Trình duyệt không hỗ trợ phát TTS.')
                  }}
                >
                  🔊 Phát đoạn nghe ({audioRate}x)
                </Button>
                <select
                  aria-label="Tốc độ phát đoạn nghe"
                  value={audioRate}
                  onChange={e => setAudioRate(Number(e.target.value))}
                  className="min-h-10 rounded-xl border border-line bg-surface px-2.5 text-sm"
                >
                  <option value={0.75}>0.75x (Chậm)</option>
                  <option value={0.9}>0.9x (Chuẩn)</option>
                  <option value={1.0}>1.0x (Tự nhiên)</option>
                </select>
              </>
            ) : (
              <span className="text-xs text-amber-700 dark:text-amber-300">
                Trình duyệt hiện không hỗ trợ TTS — hãy mở lời thoại bên dưới để đọc hiểu.
              </span>
            )}
            <Button variant="ghost" onClick={() => setShowScript(s => !s)}>
              {showScript ? 'Ẩn lời thoại & bản dịch' : 'Hiện lời thoại (Transcript)'}
            </Button>
          </div>
          {audioError && <p role="alert" className="mt-2 text-xs text-red-600">{audioError}</p>}

          {content.listening.listening_strategy && (
            <p className="mt-3 rounded-xl bg-brand/5 p-2.5 text-xs text-muted">
              <strong className="text-brand">Mẹo nghe:</strong> {content.listening.listening_strategy}
            </p>
          )}

          {listeningExpressions.length > 0 && (
            <div className="mt-3">
              <p className="mb-1 text-xs font-semibold uppercase tracking-wide text-muted">Cụm diễn đạt trọng tâm</p>
              <ul className="list-disc pl-5 text-xs text-muted">
                {listeningExpressions.map(exp => <li key={exp}>{exp}</li>)}
              </ul>
            </div>
          )}

          {showScript && listeningLines.length > 0 && (
            <div className="mt-3 grid gap-3 sm:grid-cols-2">
              <div className="grid gap-1 rounded-xl bg-bg/50 p-3 text-sm">
                <p className="text-xs font-semibold uppercase text-brand">
                  Transcript ({LANG_DISPLAY_VI[langCode] ?? langCode.toUpperCase()})
                </p>
                {listeningLines.map((line, i) => <p key={i}>{line}</p>)}
              </div>
              {listeningViLines.length > 0 && (
                <div className="grid gap-1 rounded-xl bg-bg/50 p-3 text-sm text-muted">
                  <p className="text-xs font-semibold uppercase text-muted">Bản dịch tiếng Việt</p>
                  {listeningViLines.map((line, i) => <p key={i}>{line}</p>)}
                </div>
              )}
            </div>
          )}
        </Card>
      )}

      {/* Speaking */}
      {content.speaking && (
        <Card>
          <h2 className="mb-1 text-xl font-bold">
            Luyện nói{content.speaking.topic ? `: ${content.speaking.topic}` : ''}
          </h2>
          {speakingScenario && <p className="mb-3 text-sm text-muted">{speakingScenario}</p>}
          {content.speaking.prompt && <p className="mb-3 text-sm leading-relaxed">{content.speaking.prompt}</p>}
          {content.speaking.model_response && (
            <div className="mb-3 rounded-xl border border-brand/20 bg-brand/5 p-3 text-sm">
              <div className="mb-1 flex flex-wrap items-center justify-between gap-2">
                <p className="text-xs font-semibold uppercase tracking-wide text-brand">Mẫu câu trả lời tham khảo</p>
                <button
                  type="button"
                  onClick={() => speakText(content.speaking?.model_response || '', langCode, 0.85)}
                  className="rounded-lg border border-line bg-surface px-2.5 py-1 text-xs font-medium hover:border-brand"
                >
                  🔊 Nghe mẫu (TTS)
                </button>
              </div>
              <p lang={langCode} className={langCode === 'ja' ? 'ja-text' : ''}>{content.speaking.model_response}</p>
            </div>
          )}
          {content.speaking.pronunciation_tips && content.speaking.pronunciation_tips.length > 0 && (
            <div className="mb-3 rounded-xl border border-line bg-surface p-3 text-xs text-muted">
              <p className="mb-1 font-semibold uppercase tracking-wide text-ink">Lưu ý phát âm & ngữ điệu</p>
              <ul className="list-disc space-y-0.5 pl-4">
                {content.speaking.pronunciation_tips.map(t => <li key={t}>{t}</li>)}
              </ul>
            </div>
          )}
          {speakingPhrases.length > 0 && (
            <div className="mb-3 rounded-xl border border-line bg-surface p-3 text-sm">
              <p className="mb-1 text-xs font-semibold uppercase tracking-wide text-brand">Mẫu câu hữu ích</p>
              <ul className="list-disc space-y-0.5 pl-5">
                {speakingPhrases.map(ph => <li key={ph}>{ph}</li>)}
              </ul>
            </div>
          )}
          {content.speaking.prompts && content.speaking.prompts.length > 0 && (
            <div className="mb-3 text-sm">
              <p className="font-semibold">Câu hỏi thực hành:</p>
              <ul className="mt-1 list-disc pl-5 text-muted">{content.speaking.prompts.map(p => <li key={p}>{p}</li>)}</ul>
            </div>
          )}
          {content.speaking.sample_dialogue && (
            <div className="grid gap-1.5 rounded-xl bg-bg/50 p-3 text-sm">
              <div className="flex items-center justify-between">
                <p className="font-semibold">Hội thoại mẫu:</p>
                <button
                  type="button"
                  onClick={() => speakText(content.speaking!.sample_dialogue!.join(' '), langCode, 0.9)}
                  className="rounded-lg border border-line px-2 py-0.5 text-xs hover:border-brand"
                >
                  🔊 Nghe hội thoại
                </button>
              </div>
              {content.speaking.sample_dialogue.map((line, i) => <p key={i}>{line}</p>)}
            </div>
          )}
          {(content.speaking.guided_task || content.speaking.independent_task) && (
            <div className="mt-2 grid gap-1 text-xs text-muted">
              {content.speaking.guided_task && <p><strong>Luyện có hướng dẫn:</strong> {content.speaking.guided_task}</p>}
              {content.speaking.independent_task && <p><strong>Luyện tự do:</strong> {content.speaking.independent_task}</p>}
            </div>
          )}
          {content.speaking.evaluation_criteria && content.speaking.evaluation_criteria.length > 0 && (
            <div className="mt-2 text-xs text-muted">
              <p className="font-semibold">Tiêu chí tự đánh giá nói:</p>
              <ul className="mt-0.5 list-disc pl-5">{content.speaking.evaluation_criteria.map(ec => <li key={ec}>{ec}</li>)}</ul>
            </div>
          )}
          {content.speaking.pronunciation_focus && (
            <p className="mt-2 rounded-lg bg-brand/5 p-2 text-xs">
              <strong className="text-brand">Trọng tâm phát âm:</strong> {content.speaking.pronunciation_focus}
            </p>
          )}
          {content.speaking.tips && <p className="mt-2 text-xs text-muted">💡 {content.speaking.tips}</p>}
          <div className="mt-3">
            <Link
              to={`/ai-tutor?lang=${encodeURIComponent(langCode)}&level=${encodeURIComponent(lesson.curriculum.level_code || '')}&mode=conversation&lessonId=${lesson.id}&topic=${encodeURIComponent(lesson.title.trim().slice(0, 100))}`}
              className={buttonClass('ghost')}
            >
              Luyện hội thoại thêm với AI Tutor →
            </Link>
          </div>
        </Card>
      )}

      {/* Part 29: Integrated Listening & Pronunciation Engine for this Lesson / Level */}
      {!lessonAudioLoading && lessonAudio && (lessonAudio.listening_activities.length > 0 || lessonAudio.pronunciation_items.length > 0) && (
        <section aria-label="Luyện nghe và phát âm tích hợp" className="grid gap-4">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div>
              <h2 className="text-xl font-bold text-ink">Luyện Nghe hiểu & Phát âm chuẩn hóa</h2>
              <p className="text-xs text-muted">
                {lessonAudio.listening_directly_linked
                  ? 'Bài nghe và mẫu phát âm gắn trực tiếp với bài học này.'
                  : `Bài nghe và mẫu phát âm đề xuất cho trình độ ${lessonAudio.language_code.toUpperCase()} · ${lessonAudio.level_code}.`}
              </p>
            </div>
            <Link
              to={`/skills?tab=listening&lang=${encodeURIComponent(langCode)}&level=${encodeURIComponent(lesson.curriculum.level_code || '')}`}
              className={buttonClass('ghost')}
            >
              Mở Trung tâm Nghe & Phát âm →
            </Link>
          </div>

          {lessonAudio.listening_activities.map(act => (
            <ListeningPracticeCard
              key={act.id}
              activity={act}
              onSubmitted={() => { void loadLessonAudio(true) }}
            />
          ))}

          {lessonAudio.pronunciation_items.map(item => (
            <PronunciationPracticeCard
              key={item.id}
              item={item}
              onPracticed={() => { void loadLessonAudio(true) }}
            />
          ))}
        </section>
      )}

      {/* Writing */}
      {content.writing && (
        <Card>
          <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
            <h2 className="text-xl font-bold">Luyện viết thực hành</h2>
            {content.writing.word_count_target && (
              <span className="rounded-full bg-brand/10 px-2.5 py-0.5 text-xs font-semibold text-brand">
                Độ dài mục tiêu: {content.writing.word_count_target}
              </span>
            )}
          </div>
          <p className="font-medium">{writingPrompt}</p>
          {content.writing.instructions && <p className="mt-1 text-sm text-muted">{content.writing.instructions}</p>}
          {writingStructure.length > 0 && (
            <div className="mt-3 rounded-xl bg-bg/40 p-3 text-xs">
              <p className="font-semibold text-brand">Gợi ý bố cục bài viết</p>
              <ol className="mt-1 list-decimal space-y-0.5 pl-4 text-muted">
                {writingStructure.map(step => <li key={step}>{step}</li>)}
              </ol>
            </div>
          )}
          {content.writing.key_language && content.writing.key_language.length > 0 && (
            <div className="mt-2 flex flex-wrap gap-1.5">
              {content.writing.key_language.map(kl => (
                <span key={kl} className="rounded-md bg-brand/10 px-2 py-0.5 text-xs text-brand">{kl}</span>
              ))}
            </div>
          )}
          <textarea
            rows={5}
            aria-label="Bản nháp bài viết thực hành"
            value={writingDraft}
            onChange={e => handleWritingDraftChange(e.target.value)}
            placeholder="Viết bài tập của bạn tại đây để tự luyện..."
            className="mt-3 w-full rounded-xl border border-line bg-surface p-3 text-sm"
          />
          <div className="mt-1.5 flex flex-wrap items-center justify-between gap-2 text-xs text-muted">
            <span>
              {draftSavedNotice
                ? '✓ Đã tự động lưu bản nháp cục bộ trên trình duyệt này (chỉ lưu theo tài khoản hiện tại, không tự động đồng bộ giữa các thiết bị và chưa chấm điểm tự động). Hãy bấm "Xóa bản nháp" nếu dùng máy tính công cộng.'
                : 'Bản nháp được lưu cục bộ trên trình duyệt này — không tự động đồng bộ giữa các thiết bị và chưa chấm điểm tự động.'}
            </span>
            <span className="font-medium">Số từ hiện tại: {draftWordCount}</span>
          </div>
          <div className="mt-2.5 flex flex-wrap items-center gap-2">
            <Button
              variant="ghost"
              onClick={() => {
                if (writingDraft.trim() && user?.id && typeof window !== 'undefined') {
                  window.sessionStorage.setItem(`bearlingo_ai_writing_handoff_u${user.id}`, writingDraft.trim())
                }
                navigate(
                  `/ai-tutor?lang=${encodeURIComponent(langCode)}&level=${encodeURIComponent(lesson.curriculum.level_code || '')}&mode=writing&lessonId=${lesson.id}&topic=${encodeURIComponent(lesson.title.trim().slice(0, 100))}`
                )
              }}
            >
              Gửi sang AI Tutor chấm viết →
            </Button>
            {writingDraft.length > 0 && (
              <Button variant="ghost" onClick={handleClearWritingDraft}>
                Xóa bản nháp
              </Button>
            )}
          </div>
          {writingChecklist.length > 0 && (
            <div className="mt-2 text-xs text-muted">
              <p className="font-semibold">Tiêu chí tự kiểm tra:</p>
              <ul className="mt-1 list-disc pl-5">{writingChecklist.map(r => <li key={r}>{r}</li>)}</ul>
            </div>
          )}
          {content.writing.common_errors && content.writing.common_errors.length > 0 && (
            <div className="mt-2 rounded-lg bg-amber-500/10 p-2.5 text-xs text-amber-800 dark:text-amber-200">
              <p className="font-semibold">Lỗi viết thường gặp:</p>
              <ul className="mt-1 list-disc pl-4">{content.writing.common_errors.map(err => <li key={err}>{err}</li>)}</ul>
            </div>
          )}
          {content.writing.sample_answer && (
            <details className="mt-3 text-sm">
              <summary className="cursor-pointer font-semibold text-brand">Xem bài mẫu tham khảo & bản dịch</summary>
              <div className="mt-2 grid gap-2 rounded-xl bg-bg/50 p-3 whitespace-pre-line">
                <p>{content.writing.sample_answer}</p>
                {content.writing.sample_vi && (
                  <p className="border-t border-line pt-2 text-xs text-muted">{content.writing.sample_vi}</p>
                )}
              </div>
            </details>
          )}
        </Card>
      )}

      {/* Guided & Independent Practice */}
      {(content.guided_practice || content.independent_practice) && (
        <div className="grid gap-4 md:grid-cols-2">
          {content.guided_practice && (
            <Card>
              <p className="text-xs font-semibold uppercase tracking-wide text-brand">Thực hành có hướng dẫn</p>
              {content.guided_practice.title && <h3 className="mt-1 text-base font-bold">{content.guided_practice.title}</h3>}
              {content.guided_practice.steps && content.guided_practice.steps.length > 0 && (
                <ol className="mt-2 list-decimal space-y-1 pl-5 text-sm text-muted">
                  {content.guided_practice.steps.map(st => <li key={st}>{st}</li>)}
                </ol>
              )}
              {content.guided_practice.worked_example && (
                <p className="mt-2 rounded-lg bg-surface p-2.5 text-xs">
                  <strong>Ví dụ mẫu:</strong> {content.guided_practice.worked_example}
                </p>
              )}
            </Card>
          )}

          {content.independent_practice && (
            <Card>
              <p className="text-xs font-semibold uppercase tracking-wide text-emerald-700 dark:text-emerald-300">Tự thực hành vận dụng</p>
              {content.independent_practice.title && <h3 className="mt-1 text-base font-bold">{content.independent_practice.title}</h3>}
              {content.independent_practice.task && <p className="mt-2 text-sm">{content.independent_practice.task}</p>}
              {content.independent_practice.self_check && content.independent_practice.self_check.length > 0 && (
                <ul className="mt-2 list-disc space-y-1 pl-5 text-xs text-muted">
                  {content.independent_practice.self_check.map(sc => <li key={sc}>{sc}</li>)}
                </ul>
              )}
            </Card>
          )}
        </div>
      )}

      {/* Graded Exercises */}
      <div>
        <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
          <h2 className="text-xl font-bold">Bài tập thực hành & Chấm điểm</h2>
          {sessionNotice && (
            <span role="status" data-testid="lesson-session-notice" className="text-xs text-brand">
              {sessionNotice}
            </span>
          )}
        </div>
        <ExerciseRunner
          key={lesson.id}
          exercises={lesson.exercises}
          onSubmit={submit}
          busy={busy || retrying}
          result={result}
          onRetry={handleRetry}
          initialAnswers={restoredAnswers}
          onAnswersChange={persistDraftAnswers}
        />
      </div>

      {/* Summary & Knowledge Connection */}
      {((Array.isArray(content.summary) && content.summary.length > 0) || content.knowledge_connection) && (
        <Card>
          {Array.isArray(content.summary) && content.summary.length > 0 && (
            <div>
              <h3 className="text-base font-bold text-brand">Ghi nhớ cốt lõi bài học</h3>
              <ul className="mt-2 list-disc space-y-1 pl-5 text-sm">
                {content.summary.map(item => <li key={item}>{item}</li>)}
              </ul>
            </div>
          )}
          {content.knowledge_connection && (
            <div className="mt-3 grid gap-2 border-t border-line pt-3 text-xs text-muted sm:grid-cols-2">
              {content.knowledge_connection.previous && (
                <div><strong>Kết nối bài trước:</strong> {content.knowledge_connection.previous}</div>
              )}
              {content.knowledge_connection.next && (
                <div><strong>Mở đường bài sau:</strong> {content.knowledge_connection.next}</div>
              )}
            </div>
          )}
        </Card>
      )}

      {/* Lesson Navigation Bar (Prev / Unit Assessment / Next) */}
      {lesson.navigation && (
        <Card>
          <div className="flex flex-wrap items-center justify-between gap-3">
            {lesson.navigation.prev_lesson ? (
              <Link to={`/curricula/lesson/${lesson.navigation.prev_lesson.id}`} className={buttonClass('ghost')}>
                ← Bài trước
              </Link>
            ) : (
              <Link to={`/curricula/${lesson.curriculum.slug}`} className={buttonClass('ghost')}>
                ← Danh sách bài
              </Link>
            )}

            <div className="flex flex-wrap items-center gap-2">
              {lesson.navigation.is_last_in_unit &&
                lesson.navigation.unit_id &&
                lesson.navigation.unit_assessment_count > 0 && (
                  <Link
                    to={`/curricula/unit/${lesson.navigation.unit_id}/assessment`}
                    className={buttonClass('ghost')}
                  >
                    Kiểm tra Unit ({lesson.navigation.unit_assessment_count} câu) →
                  </Link>
                )}
              {lesson.navigation.next_lesson ? (
                <Link to={`/curricula/lesson/${lesson.navigation.next_lesson.id}`} className={buttonClass()}>
                  Bài tiếp theo →
                </Link>
              ) : (
                <Link to={`/curricula/${lesson.curriculum.id}/final-assessment`} className={buttonClass()}>
                  Làm Final Assessment →
                </Link>
              )}
            </div>
          </div>
        </Card>
      )}

      {/* Submission History */}
      {lesson.recent_submissions.length > 0 && (
        <Card>
          <h3 className="mb-2 text-base font-bold">Lịch sử làm bài gần đây</h3>
          <div className="grid gap-1 text-sm">
            {lesson.recent_submissions.map(s => (
              <div key={s.id} className="flex justify-between border-b border-line py-1 last:border-0">
                <span>{new Date(s.submitted_at).toLocaleString('vi-VN')}</span>
                <span className={s.passed ? 'font-semibold text-emerald-600' : 'text-red-600'}>
                  {s.correct_count}/{s.total_questions} ({s.score_percent}%) · {s.passed ? 'Đạt' : 'Chưa đạt'}
                </span>
              </div>
            ))}
          </div>
        </Card>
      )}
    </div>
  )
}

export function ModuleAssessmentPage() {
  const { moduleId } = useParams()
  const [data, setData] = useState<{
    module: { id: number; title: string; curriculum_id: number; curriculum_slug: string }
    exercises: ExerciseItem[]
  } | null>(null)
  const [loading, setLoading] = useState(true)
  const [busy, setBusy] = useState(false)
  const [retrying, setRetrying] = useState(false)
  const [error, setError] = useState('')
  const [result, setResult] = useState<ExerciseSubmissionResult | null>(null)

  const load = useCallback(async (silent = false) => {
    if (!moduleId) return
    if (!silent) setLoading(true)
    setError('')
    try {
      const res = await api<{ module: { id: number; title: string; curriculum_id: number; curriculum_slug: string }; exercises: ExerciseItem[] }>(
        `/curriculum/modules/${moduleId}/assessment`
      )
      setData(res)
    } catch (e) {
      setError((e as Error).message)
    } finally {
      if (!silent) setLoading(false)
    }
  }, [moduleId])

  useEffect(() => {
    setResult(null)
    load(false)
  }, [load])

  const submit = async (answers: Record<string, unknown>, idempotencyKey: string) => {
    if (!moduleId) return
    setBusy(true)
    setError('')
    try {
      const res = await api<ExerciseSubmissionResult>(`/curriculum/modules/${moduleId}/assessment/submit`, 'POST', {
        answers,
        idempotency_key: idempotencyKey,
      })
      setResult(res)
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setBusy(false)
    }
  }

  const handleRetry = async () => {
    setResult(null)
    setRetrying(true)
    try {
      await load(true)
    } finally {
      setRetrying(false)
    }
  }

  if (loading) return <Loading />
  if (error || !data) return <p role="alert" className="text-red-600">{error || 'Không tìm thấy bài kiểm tra.'}</p>

  return (
    <div className="grid max-w-4xl gap-5">
      <Link to={`/curricula/${data.module.curriculum_slug}`} className="text-sm text-brand underline">← Quay lại giáo trình</Link>
      <Card>
        <h1 className="text-2xl font-bold">Kiểm tra chương: {data.module.title}</h1>
        <p className="text-sm text-muted">Đạt tối thiểu 70% để vượt qua bài kiểm tra chương và nhận XP thưởng.</p>
      </Card>
      <ExerciseRunner key={`mod-${moduleId}`} exercises={data.exercises} onSubmit={submit} busy={busy || retrying} result={result} onRetry={handleRetry} />
    </div>
  )
}

export function ScopedAssessmentPage({ scope }: { scope: 'unit' | 'final' }) {
  const { targetId } = useParams()
  const [title, setTitle] = useState('')
  const [backSlug, setBackSlug] = useState('')
  const [exercises, setExercises] = useState<ExerciseItem[]>([])
  const [loading, setLoading] = useState(true)
  const [busy, setBusy] = useState(false)
  const [retrying, setRetrying] = useState(false)
  const [error, setError] = useState('')
  const [result, setResult] = useState<ExerciseSubmissionResult | null>(null)

  const load = useCallback(async (silent = false) => {
    if (!targetId) return
    if (!silent) setLoading(true)
    setError('')
    const endpoint = scope === 'unit' ? `/curriculum/units/${targetId}/assessment` : `/curriculum/curricula/${targetId}/final-assessment`
    try {
      const r = await api<{
        unit?: { id: number; title: string; curriculum_slug: string }
        curriculum?: { id: number; slug: string; title: string }
        exercises: ExerciseItem[]
      }>(endpoint)
      setExercises(r.exercises)
      if (scope === 'unit' && r.unit) {
        setTitle(`Kiểm tra Unit: ${r.unit.title}`)
        setBackSlug(r.unit.curriculum_slug)
      } else if (r.curriculum) {
        setTitle(`Final Assessment: ${r.curriculum.title}`)
        setBackSlug(r.curriculum.slug)
      }
    } catch (e) {
      setError((e as Error).message)
    } finally {
      if (!silent) setLoading(false)
    }
  }, [scope, targetId])

  useEffect(() => {
    setResult(null)
    load(false)
  }, [load])

  const submit = async (answers: Record<string, unknown>, idempotencyKey: string) => {
    if (!targetId) return
    setBusy(true)
    setError('')
    try {
      const endpoint = scope === 'unit' ? `/curriculum/units/${targetId}/assessment/submit` : `/curriculum/curricula/${targetId}/final-assessment/submit`
      const res = await api<ExerciseSubmissionResult>(endpoint, 'POST', { answers, idempotency_key: idempotencyKey })
      setResult(res)
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setBusy(false)
    }
  }

  const handleRetry = async () => {
    setResult(null)
    setRetrying(true)
    try {
      await load(true)
    } finally {
      setRetrying(false)
    }
  }

  if (loading) return <Loading />
  if (error) return <p role="alert" className="text-red-600">{error}</p>

  return (
    <div className="grid max-w-4xl gap-5">
      <Link to={backSlug ? `/curricula/${backSlug}` : '/curricula'} className="text-sm text-brand underline">← Quay lại giáo trình</Link>
      <Card>
        <h1 className="text-2xl font-bold">{title}</h1>
        <p className="text-sm text-muted">Đạt tối thiểu 70% để vượt qua bài đánh giá và nhận XP thưởng.</p>
      </Card>
      <ExerciseRunner key={`${scope}-${targetId}`} exercises={exercises} onSubmit={submit} busy={busy || retrying} result={result} onRetry={handleRetry} />
    </div>
  )
}
