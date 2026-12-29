import { useCallback, useEffect, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { Button, Card, EmptyState, Loading, buttonClass } from '../components/ui'
import { api } from '../services/api'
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

function speakText(text: string, langCode: string, rate = 0.9) {
  if (typeof window === 'undefined' || !('speechSynthesis' in window)) return false
  window.speechSynthesis.cancel()
  const u = new SpeechSynthesisUtterance(text)
  u.lang = LANG_SPEECH[langCode] ?? 'en-US'
  u.rate = rate
  window.speechSynthesis.speak(u)
  return true
}

function ExerciseRunner({
  exercises,
  onSubmit,
  busy,
  result,
  onRetry,
}: {
  exercises: ExerciseItem[]
  onSubmit: (answers: Record<string, unknown>, idempotencyKey: string) => void
  busy: boolean
  result: ExerciseSubmissionResult | null
  onRetry: () => void
}) {
  const [answers, setAnswers] = useState<Record<string, unknown>>({})
  const [attemptKey, setAttemptKey] = useState(() => `att-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`)

  const setAns = (id: number, val: unknown) => setAnswers(prev => ({ ...prev, [String(id)]: val }))

  const handleReset = () => {
    setAnswers({})
    setAttemptKey(`att-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`)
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
            {ex.exercise_type === 'sentence_ordering' && words.length > 0 && (
              <div className="grid gap-3">
                <div className="min-h-12 rounded-xl border border-dashed border-line bg-bg/40 p-3 font-medium">
                  {Array.isArray(current) && current.length > 0 ? (current as string[]).join(' ') : <span className="text-muted">Bấm các từ bên dưới theo đúng thứ tự...</span>}
                </div>
                <div className="flex flex-wrap gap-2">
                  {words.map((w, wIdx) => {
                    const picked = Array.isArray(current) ? (current as string[]) : []
                    const totalAvailable = words.filter(x => x === w).length
                    const usedCount = picked.filter(x => x === w).length
                    const used = usedCount >= totalAvailable
                    return (
                      <button
                        key={`${w}-${wIdx}`}
                        type="button"
                        disabled={!!result || used}
                        onClick={() => setAns(ex.id, [...picked, w])}
                        className="min-h-10 rounded-lg border border-line px-3 text-sm font-medium disabled:opacity-40"
                      >
                        {w}
                      </button>
                    )
                  })}
                  {!result && Array.isArray(current) && current.length > 0 && (
                    <button
                      type="button"
                      onClick={() => setAns(ex.id, [])}
                      className="min-h-10 rounded-lg border border-line px-3 text-sm text-muted"
                    >
                      Xóa chọn lại
                    </button>
                  )}
                </div>
              </div>
            )}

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
                  {feedback.correct ? '✓ Chính xác!' : `✕ Chưa đúng. Đáp án: ${typeof feedback.expected === 'object' ? JSON.stringify(feedback.expected) : String(feedback.expected)}`}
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

  const load = useCallback(async () => {
    if (!slug) return
    setLoading(true)
    setError('')
    try {
      setData(await api<CurriculumDetail>(`/curriculum/curricula/${slug}`))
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

  if (loading) return <Loading />
  if (error || !data) return <div className="grid gap-3"><p role="alert" className="text-red-600">{error || 'Không tìm thấy giáo trình.'}</p><Link to="/curricula" className={buttonClass('ghost')}>← Về thư viện giáo trình</Link></div>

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
            <span>Tiến độ tổng thể: {data.completed_lessons}/{data.total_lessons} bài</span>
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

      {data.modules.map(mod => (
        <Card key={mod.id}>
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div>
              <h2 className="text-xl font-bold">{mod.title}</h2>
              {mod.description && <p className="text-sm text-muted">{mod.description}</p>}
            </div>
            <span className="text-sm font-semibold text-brand">{mod.completed_lessons}/{mod.total_lessons} bài ({mod.progress_percent}%)</span>
          </div>
          <progress className="my-3 w-full accent-[var(--brand)]" value={mod.completed_lessons} max={Math.max(mod.total_lessons, 1)} />

          <div className="grid gap-4">
            {mod.units.map(u => (
              <div key={u.id} className="grid gap-2">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <h3 className="text-sm font-semibold uppercase tracking-wide text-muted">{u.title}</h3>
                  {(u.unit_assessment_count ?? 0) > 0 && (
                    <Link to={`/curricula/unit/${u.id}/assessment`} className="text-xs font-semibold text-brand underline">
                      Kiểm tra Unit ({u.unit_assessment_count} câu) →
                    </Link>
                  )}
                </div>
                {u.lessons.map(lesson => (
                  <div key={lesson.id} className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-line bg-bg/40 p-3">
                    <div>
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
        </Card>
      ))}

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
  const [lesson, setLesson] = useState<LessonDetail | null>(null)
  const [loading, setLoading] = useState(true)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')
  const [result, setResult] = useState<ExerciseSubmissionResult | null>(null)
  const [flipped, setFlipped] = useState<Record<string, boolean>>({})
  const [showHint, setShowHint] = useState(false)
  const [showScript, setShowScript] = useState(false)
  const [audioRate, setAudioRate] = useState(0.9)
  const [audioError, setAudioError] = useState('')
  const [writingDraft, setWritingDraft] = useState('')
  const [startedAt, setStartedAt] = useState(() => Date.now())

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

  useEffect(() => {
    setResult(null)
    setFlipped({})
    setShowHint(false)
    setShowScript(false)
    setWritingDraft('')
    setStartedAt(Date.now())
    load(false)
  }, [load])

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
      window.dispatchEvent(new Event('notifications-updated'))
      await load(true)
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setBusy(false)
    }
  }

  if (loading) return <Loading />
  if (error || !lesson) return <div className="grid gap-3"><p role="alert" className="text-red-600">{error || 'Không tìm thấy bài học.'}</p><Link to="/curricula" className={buttonClass('ghost')}>← Về thư viện giáo trình</Link></div>

  const { content } = lesson
  const langCode = lesson.curriculum.language_code

  return (
    <div className="grid max-w-4xl gap-5">
      <div className="flex flex-wrap items-center justify-between gap-2 text-sm">
        <Link to={`/curricula/${lesson.curriculum.slug}`} className="text-brand underline">← {lesson.curriculum.title}</Link>
        <span className="text-muted">
          {lesson.progress.status === 'completed' ? `✓ Đã hoàn thành (Cao nhất: ${lesson.progress.best_score}%)` : 'Chưa hoàn thành'}
        </span>
      </div>

      <Card>
        <span className="rounded-full bg-brand/10 px-3 py-1 text-xs font-semibold text-brand">
          {SKILL_LABELS[lesson.skill_focus] ?? lesson.skill_focus} · ~{lesson.estimated_minutes} phút
        </span>
        <h1 className="mt-2 text-2xl font-bold md:text-3xl">{lesson.title}</h1>
        <p className="mt-1 text-muted">{lesson.objective}</p>
      </Card>

      {/* Vocabulary Flashcards */}
      {content.vocabulary && content.vocabulary.length > 0 && (
        <Card>
          <h2 className="mb-3 text-xl font-bold">1. Từ vựng & Flashcards (bấm thẻ để lật)</h2>
          <div className="grid gap-3 sm:grid-cols-2">
            {content.vocabulary.map(v => {
              const isFlipped = !!flipped[v.word]
              return (
                <div
                  key={v.word}
                  onClick={() => setFlipped(prev => ({ ...prev, [v.word]: !prev[v.word] }))}
                  role="button"
                  tabIndex={0}
                  onKeyDown={e => { if (e.key === 'Enter' || e.key === ' ') setFlipped(prev => ({ ...prev, [v.word]: !prev[v.word] })) }}
                  className="cursor-pointer rounded-xl border border-line bg-bg/40 p-4 transition hover:border-brand"
                >
                  <div className="flex items-start justify-between gap-2">
                    <div>
                      <p className="text-lg font-bold text-brand">{v.word}</p>
                      {v.reading && <p className="text-xs text-muted">{v.reading} {v.pos ? `· ${v.pos}` : ''}</p>}
                    </div>
                    <button
                      type="button"
                      onClick={e => { e.stopPropagation(); speakText(v.word, langCode) }}
                      className="rounded-lg border border-line px-2 py-1 text-xs hover:border-brand"
                      aria-label={`Nghe phát âm ${v.word}`}
                    >
                      🔊 Nghe
                    </button>
                  </div>
                  {isFlipped ? (
                    <div className="mt-2 border-t border-line pt-2 text-sm">
                      <p className="font-semibold">{v.meaning}</p>
                      {v.example && <p className="mt-1 italic">{v.example}</p>}
                      {v.example_vi && <p className="text-xs text-muted">{v.example_vi}</p>}
                    </div>
                  ) : (
                    <p className="mt-2 text-xs text-muted">Bấm để xem nghĩa & ví dụ</p>
                  )}
                </div>
              )
            })}
          </div>
        </Card>
      )}

      {/* Grammar */}
      {content.grammar && content.grammar.length > 0 && (
        <Card>
          <h2 className="mb-3 text-xl font-bold">Ngữ pháp trọng tâm</h2>
          <div className="grid gap-4">
            {content.grammar.map(g => (
              <div key={g.title} className="rounded-xl border border-line bg-bg/40 p-4 text-sm">
                <h3 className="text-base font-bold text-brand">{g.title}</h3>
                {g.formula && <p className="mt-2 rounded-lg bg-surface p-2 font-mono text-xs">{g.formula}</p>}
                {g.usage && <p className="mt-2">{g.usage}</p>}
                {g.examples && g.examples.length > 0 && (
                  <div className="mt-2">
                    <p className="font-semibold">Ví dụ:</p>
                    <ul className="list-disc pl-5 text-muted">{g.examples.map(ex => <li key={ex}>{ex}</li>)}</ul>
                  </div>
                )}
                {g.common_mistakes && g.common_mistakes.length > 0 && (
                  <div className="mt-2 rounded-lg bg-amber-500/10 p-2 text-amber-800 dark:text-amber-200">
                    <p className="font-semibold">Lỗi thường gặp:</p>
                    <ul className="list-disc pl-5">{g.common_mistakes.map(m => <li key={m}>{m}</li>)}</ul>
                  </div>
                )}
              </div>
            ))}
          </div>
        </Card>
      )}

      {/* Reading */}
      {content.reading && (
        <Card>
          <h2 className="mb-2 text-xl font-bold">Bài đọc hiểu</h2>
          <p className="leading-relaxed">{content.reading.passage}</p>
          {content.reading.translation_hint && (
            <div className="mt-3">
              <Button variant="ghost" onClick={() => setShowHint(s => !s)}>
                {showHint ? 'Ẩn gợi ý tóm tắt' : 'Xem gợi ý tóm tắt'}
              </Button>
              {showHint && <p className="mt-2 rounded-xl bg-bg/50 p-3 text-sm text-muted">{content.reading.translation_hint}</p>}
            </div>
          )}
        </Card>
      )}

      {/* Listening */}
      {content.listening && (
        <Card>
          <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
            <h2 className="text-xl font-bold">Bài luyện nghe</h2>
            <span className="rounded-full bg-bg px-2.5 py-0.5 text-xs text-muted">
              Nguồn phát: Giọng đọc TTS trình duyệt
            </span>
          </div>
          {content.listening.speaker_notes && <p className="mb-3 text-sm text-muted">{content.listening.speaker_notes}</p>}
          <div className="flex flex-wrap items-center gap-2">
            {typeof window !== 'undefined' && 'speechSynthesis' in window ? (
              <>
                <Button
                  onClick={() => {
                    setAudioError('')
                    const ok = speakText(content.listening!.audio_text, langCode, audioRate)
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
            <Button variant="ghost" onClick={() => setShowScript(s => !s)}>{showScript ? 'Ẩn lời thoại' : 'Hiện lời thoại (Transcript)'}</Button>
          </div>
          {audioError && <p role="alert" className="mt-2 text-xs text-red-600">{audioError}</p>}
          {showScript && content.listening.script && (
            <div className="mt-3 grid gap-1 rounded-xl bg-bg/50 p-3 text-sm">
              {content.listening.script.map(line => <p key={line}>{line}</p>)}
            </div>
          )}
        </Card>
      )}

      {/* Speaking */}
      {content.speaking && (
        <Card>
          <h2 className="mb-2 text-xl font-bold">Luyện nói: {content.speaking.topic}</h2>
          {content.speaking.prompts && (
            <ul className="mb-3 list-disc pl-5 text-sm">{content.speaking.prompts.map(p => <li key={p}>{p}</li>)}</ul>
          )}
          {content.speaking.sample_dialogue && (
            <div className="grid gap-1 rounded-xl bg-bg/50 p-3 text-sm">
              <p className="font-semibold">Hội thoại mẫu:</p>
              {content.speaking.sample_dialogue.map(line => <p key={line}>{line}</p>)}
            </div>
          )}
          {content.speaking.tips && <p className="mt-2 text-xs text-muted">💡 {content.speaking.tips}</p>}
          <div className="mt-3">
            <Link to={`/ai-tutor?lang=${langCode}&topic=${encodeURIComponent(lesson.title)}`} className={buttonClass('ghost')}>Luyện hội thoại thêm với AI Tutor →</Link>
          </div>
        </Card>
      )}

      {/* Writing */}
      {content.writing && (
        <Card>
          <h2 className="mb-2 text-xl font-bold">Luyện viết</h2>
          <p className="font-medium">{content.writing.prompt}</p>
          {content.writing.instructions && <p className="mt-1 text-sm text-muted">{content.writing.instructions}</p>}
          <textarea
            rows={4}
            value={writingDraft}
            onChange={e => setWritingDraft(e.target.value)}
            placeholder="Viết bài tập của bạn tại đây để tự luyện..."
            className="mt-3 w-full rounded-xl border border-line bg-surface p-3 text-sm"
          />
          {content.writing.sample_answer && (
            <details className="mt-2 text-sm">
              <summary className="cursor-pointer font-semibold text-brand">Xem bài mẫu tham khảo</summary>
              <p className="mt-2 rounded-xl bg-bg/50 p-3">{content.writing.sample_answer}</p>
            </details>
          )}
          {content.writing.rubric && (
            <ul className="mt-2 list-disc pl-5 text-xs text-muted">{content.writing.rubric.map(r => <li key={r}>{r}</li>)}</ul>
          )}
        </Card>
      )}

      {/* Graded Exercises */}
      <div>
        <h2 className="mb-3 text-xl font-bold">Bài tập thực hành & Chấm điểm</h2>
        <ExerciseRunner
          key={lesson.id}
          exercises={lesson.exercises}
          onSubmit={submit}
          busy={busy}
          result={result}
          onRetry={() => setResult(null)}
        />
      </div>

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
  const [error, setError] = useState('')
  const [result, setResult] = useState<ExerciseSubmissionResult | null>(null)

  useEffect(() => {
    if (!moduleId) return
    api<{ module: { id: number; title: string; curriculum_id: number; curriculum_slug: string }; exercises: ExerciseItem[] }>(
      `/curriculum/modules/${moduleId}/assessment`
    )
      .then(setData)
      .catch(e => setError((e as Error).message))
      .finally(() => setLoading(false))
  }, [moduleId])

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

  if (loading) return <Loading />
  if (error || !data) return <p role="alert" className="text-red-600">{error || 'Không tìm thấy bài kiểm tra.'}</p>

  return (
    <div className="grid max-w-4xl gap-5">
      <Link to={`/curricula/${data.module.curriculum_slug}`} className="text-sm text-brand underline">← Quay lại giáo trình</Link>
      <Card>
        <h1 className="text-2xl font-bold">Kiểm tra chương: {data.module.title}</h1>
        <p className="text-sm text-muted">Đạt tối thiểu 70% để vượt qua bài kiểm tra chương và nhận XP thưởng.</p>
      </Card>
      <ExerciseRunner exercises={data.exercises} onSubmit={submit} busy={busy} result={result} onRetry={() => setResult(null)} />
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
  const [error, setError] = useState('')
  const [result, setResult] = useState<ExerciseSubmissionResult | null>(null)

  useEffect(() => {
    if (!targetId) return
    const endpoint = scope === 'unit' ? `/curriculum/units/${targetId}/assessment` : `/curriculum/curricula/${targetId}/final-assessment`
    api<{
      unit?: { id: number; title: string; curriculum_slug: string }
      curriculum?: { id: number; slug: string; title: string }
      exercises: ExerciseItem[]
    }>(endpoint)
      .then(r => {
        setExercises(r.exercises)
        if (scope === 'unit' && r.unit) {
          setTitle(`Kiểm tra Unit: ${r.unit.title}`)
          setBackSlug(r.unit.curriculum_slug)
        } else if (r.curriculum) {
          setTitle(`Final Assessment: ${r.curriculum.title}`)
          setBackSlug(r.curriculum.slug)
        }
      })
      .catch(e => setError((e as Error).message))
      .finally(() => setLoading(false))
  }, [scope, targetId])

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

  if (loading) return <Loading />
  if (error) return <p role="alert" className="text-red-600">{error}</p>

  return (
    <div className="grid max-w-4xl gap-5">
      <Link to={backSlug ? `/curricula/${backSlug}` : '/curricula'} className="text-sm text-brand underline">← Quay lại giáo trình</Link>
      <Card>
        <h1 className="text-2xl font-bold">{title}</h1>
        <p className="text-sm text-muted">Đạt tối thiểu 70% để vượt qua bài đánh giá và nhận XP thưởng.</p>
      </Card>
      <ExerciseRunner key={`${scope}-${targetId}`} exercises={exercises} onSubmit={submit} busy={busy} result={result} onRetry={() => setResult(null)} />
    </div>
  )
}
