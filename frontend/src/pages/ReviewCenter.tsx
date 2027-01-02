import { useCallback, useEffect, useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import { Button, Card, EmptyState, Loading, buttonClass } from '../components/ui'
import { speakVocabulary } from '../components/VocabularyFlashcards'
import { api } from '../services/api'
import type { LearnerProfileResponse, ReviewCenterResponse } from '../types/journey'
import type { VocabularyEntryItem } from '../types/vocabulary'

type ReviewTab = 'srs' | 'mistakes' | 'optional' | 'history'

const TABS: { id: ReviewTab; label: string }[] = [
  { id: 'srs', label: 'Ôn theo lịch SRS' },
  { id: 'mistakes', label: 'Lỗi sai & Bài yếu' },
  { id: 'optional', label: 'Luyện tự do' },
  { id: 'history', label: 'Lịch sử ôn' },
]

const RATINGS = [
  { value: 'again', label: 'Quên (Ôn lại sớm)' },
  { value: 'hard', label: 'Hơi khó' },
  { value: 'good', label: 'Nhớ tốt' },
  { value: 'easy', label: 'Rất dễ' },
] as const

function makeReviewKey(vocabId: number): string {
  const rand =
    typeof crypto !== 'undefined' && 'randomUUID' in crypto
      ? crypto.randomUUID().slice(0, 12)
      : `${Date.now()}-${Math.random().toString(36).slice(2, 8)}`
  return `rev31-${vocabId}-${rand}`
}

function formatExpected(val: unknown): string {
  if (Array.isArray(val)) return val.map(String).join(' ')
  if (val && typeof val === 'object') {
    return Object.entries(val as Record<string, unknown>)
      .map(([k, v]) => `${k} → ${String(v)}`)
      .join(' · ')
  }
  return String(val ?? '')
}

export default function ReviewCenter() {
  const [searchParams, setSearchParams] = useSearchParams()
  const initialLang = searchParams.get('lang') || ''
  const initialTab = (searchParams.get('tab') as ReviewTab | null) || 'srs'

  const [profile, setProfile] = useState<LearnerProfileResponse | null>(null)
  const [lang, setLang] = useState(initialLang)
  const [tab, setTab] = useState<ReviewTab>(TABS.some(t => t.id === initialTab) ? initialTab : 'srs')
  const [data, setData] = useState<ReviewCenterResponse | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  // Scheduled SRS flashcard state
  const [srsIndex, setSrsIndex] = useState(0)
  const [srsFlipped, setSrsFlipped] = useState(false)
  const [srsBusy, setSrsBusy] = useState(false)
  const [srsFeedback, setSrsFeedback] = useState('')
  const [srsKey, setSrsKey] = useState('')

  // Optional non-mutating flashcard state
  const [optIndex, setOptIndex] = useState(0)
  const [optFlipped, setOptFlipped] = useState(false)

  const loadData = useCallback(async (targetLang?: string) => {
    setLoading(true)
    setError('')
    try {
      const prof = await api<LearnerProfileResponse>('/journey/profile')
      setProfile(prof)
      const resolvedLang = targetLang || prof.active_language || prof.enrolled_languages[0]?.language || 'en'
      setLang(resolvedLang)
      const tz = -new Date().getTimezoneOffset()
      const res = await api<ReviewCenterResponse>(
        `/journey/review-center?language=${encodeURIComponent(resolvedLang)}&tz=${tz}`
      )
      setData(res)
      setSrsIndex(0)
      setSrsFlipped(false)
      setSrsFeedback('')
      setOptIndex(0)
      setOptFlipped(false)
      if (res.scheduled_srs_due[0]) {
        setSrsKey(makeReviewKey(res.scheduled_srs_due[0].id))
      }
    } catch (e) {
      setError((e as Error).message || 'Không thể tải Trung tâm ôn tập.')
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    void loadData(initialLang || undefined)
  }, [loadData, initialLang])

  const handleLangChange = (nextLang: string) => {
    setLang(nextLang)
    const next = new URLSearchParams(searchParams)
    next.set('lang', nextLang)
    setSearchParams(next, { replace: true })
    void loadData(nextLang)
  }

  const handleTabChange = (nextTab: ReviewTab) => {
    setTab(nextTab)
    const next = new URLSearchParams(searchParams)
    next.set('tab', nextTab)
    setSearchParams(next, { replace: true })
  }

  const activeSrsItem: VocabularyEntryItem | undefined = data?.scheduled_srs_due[srsIndex]
  const activeOptItem: VocabularyEntryItem | undefined = data?.optional_practice_vocab[optIndex]

  const submitSrsRating = async (rating: (typeof RATINGS)[number]['value']) => {
    if (!activeSrsItem || !data) return
    setSrsBusy(true)
    setSrsFeedback('')
    try {
      const idem = srsKey || makeReviewKey(activeSrsItem.id)
      await api(`/vocabulary/${activeSrsItem.id}/review`, 'POST', {
        rating,
        idempotency_key: idem,
      })
      const remaining = data.scheduled_srs_due.filter(item => item.id !== activeSrsItem.id)
      setData({
        ...data,
        scheduled_srs_due: remaining,
        summary: {
          ...data.summary,
          due_vocabulary_count: Math.max(0, data.summary.due_vocabulary_count - 1),
          reviews_today: data.summary.reviews_today + 1,
        },
      })
      setSrsIndex(0)
      setSrsFlipped(false)
      setSrsKey(remaining[0] ? makeReviewKey(remaining[0].id) : '')
      setSrsFeedback(`Đã cập nhật lịch ôn SRS cho “${activeSrsItem.word}”.`)
    } catch (e) {
      setSrsFeedback((e as Error).message || 'Không thể lưu kết quả ôn tập.')
    } finally {
      setSrsBusy(false)
    }
  }

  if (loading && !data) return <Loading />
  if (error) {
    return (
      <div className="grid max-w-xl justify-start gap-3">
        <h1 className="text-3xl">Trung tâm ôn tập</h1>
        <p role="alert" className="text-red-700 dark:text-red-300">{error}</p>
        <Button onClick={() => void loadData(lang || undefined)}>Thử lại</Button>
      </div>
    )
  }
  if (!data) return null

  const langsToShow =
    profile && profile.enrolled_languages.length > 0
      ? profile.enrolled_languages.map(e => ({ code: e.language, label: `${e.flag_emoji} ${e.language_name} · ${e.level}` }))
      : (profile?.available_languages ?? []).map(a => ({ code: a.code, label: `${a.flag_emoji} ${a.name}` }))

  return (
    <div className="grid max-w-5xl gap-5">
      <header className="flex flex-wrap items-end justify-between gap-4">
        <div className="grid gap-1">
          <h1 className="text-3xl">Trung tâm ôn tập</h1>
          <p className="text-sm text-muted">
            Hợp nhất từ vựng SRS đến hạn, lỗi sai bài tập và bài học cần củng cố — tách biệt theo từng ngôn ngữ.
          </p>
        </div>
        {langsToShow.length > 0 && (
          <label className="grid gap-1 text-xs font-semibold uppercase tracking-wide text-muted">
            Ngôn ngữ ôn tập
            <select
              aria-label="Chọn ngôn ngữ ôn tập"
              value={lang}
              onChange={e => handleLangChange(e.target.value)}
              className="min-h-11 rounded-xl border border-line bg-surface px-3 text-sm font-medium text-ink"
            >
              {langsToShow.map(l => (
                <option key={l.code} value={l.code}>{l.label}</option>
              ))}
            </select>
          </label>
        )}
      </header>

      {/* Review Summary Metrics */}
      <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
        <Card>
          <p className="text-xs text-muted">Từ SRS đến hạn</p>
          <p className="font-display text-2xl font-bold tabular-nums text-brand">{data.summary.due_vocabulary_count}</p>
        </Card>
        <Card>
          <p className="text-xs text-muted">Bài học nên ôn</p>
          <p className="font-display text-2xl font-bold tabular-nums">{data.summary.recommended_lesson_reviews_count}</p>
        </Card>
        <Card>
          <p className="text-xs text-muted">Lỗi sai gần đây</p>
          <p className="font-display text-2xl font-bold tabular-nums">{data.summary.recent_mistakes_count + data.summary.incorrect_exercises_count}</p>
        </Card>
        <Card>
          <p className="text-xs text-muted">Đã ôn hôm nay</p>
          <p className="font-display text-2xl font-bold tabular-nums">
            {data.summary.reviews_today}/{data.summary.daily_reviews_target}
          </p>
        </Card>
      </div>

      {/* Tabs */}
      <div role="tablist" aria-label="Chế độ ôn tập" className="study-tabs">
        {TABS.map(t => (
          <Button
            key={t.id}
            role="tab"
            aria-selected={tab === t.id}
            variant={tab === t.id ? 'primary' : 'ghost'}
            onClick={() => handleTabChange(t.id)}
          >
            {t.label}
          </Button>
        ))}
      </div>

      {/* TAB 1: SCHEDULED SRS REVIEW */}
      {tab === 'srs' && (
        <div className="grid gap-4">
          <p className="text-xs text-muted">{data.modes_note.scheduled_review}</p>
          {srsFeedback && (
            <p role="status" className="rounded-xl border border-brand/30 bg-brand/5 px-3 py-2 text-sm text-brand">
              {srsFeedback}
            </p>
          )}
          {!activeSrsItem ? (
            <Card>
              <h2 className="text-lg font-bold">Không còn từ vựng đến hạn cho {lang.toUpperCase()}</h2>
              <p className="mt-1 text-sm text-muted">
                Bạn đã hoàn thành toàn bộ lịch ôn SRS hiện tại cho ngôn ngữ này. Bạn có thể chuyển sang tab “Luyện tự do” (không làm lệch lịch SRS) hoặc học bài mới.
              </p>
              <div className="mt-3 flex flex-wrap gap-2">
                <Button variant="ghost" onClick={() => handleTabChange('optional')}>
                  Mở Luyện tự do →
                </Button>
                <Link to="/curricula" className={buttonClass('primary')}>
                  Mở Giáo trình →
                </Link>
              </div>
            </Card>
          ) : (
            <Card>
              <div className="grid gap-4">
                <div className="flex flex-wrap items-center justify-between gap-2 text-xs text-muted">
                  <span>
                    Thẻ đến hạn ({data.scheduled_srs_due.length} còn lại) · {activeSrsItem.difficulty_level}
                  </span>
                  <Button variant="ghost" onClick={() => speakVocabulary(activeSrsItem.word, activeSrsItem.language_code)}>
                    🔊 Nghe phát âm
                  </Button>
                </div>

                <div className="rounded-2xl border border-line bg-bg/50 p-6 text-center">
                  <p className="font-display text-3xl font-bold text-ink">{activeSrsItem.word}</p>
                  {(activeSrsItem.phonetic || activeSrsItem.pronunciation) && (
                    <p className="mt-1 font-mono text-sm text-brand">
                      {activeSrsItem.phonetic || activeSrsItem.pronunciation}
                    </p>
                  )}
                  {srsFlipped ? (
                    <div className="mt-4 grid gap-2 border-t border-line pt-4 text-left">
                      <p className="text-base font-semibold text-ink">{activeSrsItem.meaning}</p>
                      {activeSrsItem.example_sentence && (
                        <p className="text-sm text-ink">{activeSrsItem.example_sentence}</p>
                      )}
                      {activeSrsItem.example_translation && (
                        <p className="text-xs text-muted">{activeSrsItem.example_translation}</p>
                      )}
                    </div>
                  ) : (
                    <div className="mt-4">
                      <Button onClick={() => setSrsFlipped(true)}>Hiện nghĩa & ví dụ</Button>
                    </div>
                  )}
                </div>

                {srsFlipped && (
                  <div className="grid gap-2">
                    <p className="text-xs font-semibold text-muted">Đánh giá mức nhớ của bạn (cập nhật lịch SRS):</p>
                    <div className="grid grid-cols-2 gap-2 sm:grid-cols-4">
                      {RATINGS.map(r => (
                        <Button
                          key={r.value}
                          variant={r.value === 'good' ? 'primary' : 'ghost'}
                          disabled={srsBusy}
                          onClick={() => void submitSrsRating(r.value)}
                        >
                          {r.label}
                        </Button>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            </Card>
          )}
        </div>
      )}

      {/* TAB 2: MISTAKES, INCORRECT EXERCISES & WEAK LESSONS */}
      {tab === 'mistakes' && (
        <div className="grid gap-4">
          <p className="text-xs text-muted">{data.modes_note.lesson_review}</p>

          {data.weak_topics.length > 0 && (
            <Card>
              <h2 className="mb-2 text-lg font-bold">Chủ đề cần củng cố ({lang.toUpperCase()})</h2>
              <ul className="grid gap-2 sm:grid-cols-2">
                {data.weak_topics.map(wt => (
                  <li key={wt.topic} className="rounded-xl border border-line bg-bg/40 p-3 text-sm">
                    <p className="font-semibold text-ink">{wt.label}</p>
                    <p className="text-xs text-muted">{wt.reason}</p>
                  </li>
                ))}
              </ul>
            </Card>
          )}

          <Card>
            <h2 className="mb-3 text-lg font-bold">Bài học nên ôn lại</h2>
            {data.recommended_lesson_reviews.length === 0 ? (
              <p className="text-sm text-muted">Chưa có bài học nào điểm thấp hoặc làm dở trong ngôn ngữ này.</p>
            ) : (
              <ul className="grid gap-2">
                {data.recommended_lesson_reviews.map(lr => (
                  <li
                    key={lr.lesson_id}
                    className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-line p-3"
                  >
                    <div className="grid gap-0.5">
                      <span className="text-xs font-semibold text-brand">{lr.level_code} · Điểm cao nhất: {lr.best_score}%</span>
                      <span className="font-semibold text-ink">{lr.title}</span>
                      <span className="text-xs text-muted">{lr.reason}</span>
                    </div>
                    <Link to={lr.link} className={buttonClass('ghost')}>Ôn lại bài →</Link>
                  </li>
                ))}
              </ul>
            )}
          </Card>

          <Card>
            <h2 className="mb-3 text-lg font-bold">Câu bài tập từng làm sai</h2>
            {data.incorrect_exercises.length === 0 && data.recent_mistakes.length === 0 ? (
              <p className="text-sm text-muted">Chưa ghi nhận lỗi sai gần đây cho ngôn ngữ này.</p>
            ) : (
              <ul className="grid gap-3">
                {data.incorrect_exercises.map((ex, i) => (
                  <li key={`${ex.lesson_id}-${ex.exercise_id}-${i}`} className="grid gap-1 rounded-xl border border-line bg-bg/40 p-3 text-sm">
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <span className="text-xs font-semibold text-brand">{ex.lesson_title}</span>
                      <Link to={ex.link} className="text-xs font-semibold text-brand underline">Làm lại bài →</Link>
                    </div>
                    <p className="font-medium text-ink">{ex.prompt}</p>
                    <p className="text-xs text-emerald-700 dark:text-emerald-300">
                      Đáp án đúng: <strong>{formatExpected(ex.expected)}</strong>
                    </p>
                    {ex.explanation && <p className="text-xs text-muted">{ex.explanation}</p>}
                  </li>
                ))}
                {data.incorrect_exercises.length === 0 &&
                  data.recent_mistakes.map(m => (
                    <li key={m.id} className="grid gap-1 rounded-xl border border-line bg-bg/40 p-3 text-sm">
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <span className="text-xs font-semibold text-brand">{m.level_code} · {m.category}</span>
                        <Link to={m.link} className="text-xs font-semibold text-brand underline">Luyện lại →</Link>
                      </div>
                      <p className="font-medium text-ink">{m.prompt_snippet || m.mistake_detail}</p>
                      {m.expected_answer && (
                        <p className="text-xs text-emerald-700 dark:text-emerald-300">Gợi ý đúng: {m.expected_answer}</p>
                      )}
                    </li>
                  ))}
              </ul>
            )}
          </Card>
        </div>
      )}

      {/* TAB 3: OPTIONAL PRACTICE (EXPLICITLY NON-MUTATING SRS) */}
      {tab === 'optional' && (
        <div className="grid gap-4">
          <div
            data-testid="optional-practice-notice"
            className="rounded-xl border border-brand/25 bg-brand/5 p-3 text-xs text-ink"
          >
            <strong>Chế độ luyện tập tự do:</strong> {data.modes_note.optional_practice}
          </div>
          {!activeOptItem ? (
            <EmptyState
              title="Chưa có từ vựng để luyện tự do"
              hint="Hãy chọn một giáo trình hoặc mở Kho từ vựng (/study) để thêm từ mới."
            />
          ) : (
            <Card>
              <div className="grid gap-4">
                <div className="flex flex-wrap items-center justify-between gap-2 text-xs text-muted">
                  <span className="tabular-nums">
                    Thẻ {optIndex + 1} / {data.optional_practice_vocab.length} · {activeOptItem.difficulty_level}
                  </span>
                  <Button variant="ghost" onClick={() => speakVocabulary(activeOptItem.word, activeOptItem.language_code)}>
                    🔊 Nghe phát âm
                  </Button>
                </div>
                <div className="rounded-2xl border border-line bg-bg/50 p-6 text-center">
                  <p className="font-display text-3xl font-bold text-ink">{activeOptItem.word}</p>
                  {(activeOptItem.phonetic || activeOptItem.pronunciation) && (
                    <p className="mt-1 font-mono text-sm text-brand">
                      {activeOptItem.phonetic || activeOptItem.pronunciation}
                    </p>
                  )}
                  {optFlipped ? (
                    <div className="mt-4 grid gap-1.5 border-t border-line pt-4 text-left">
                      <p className="font-semibold text-ink">{activeOptItem.meaning}</p>
                      {activeOptItem.example_sentence && <p className="text-sm">{activeOptItem.example_sentence}</p>}
                      {activeOptItem.example_translation && (
                        <p className="text-xs text-muted">{activeOptItem.example_translation}</p>
                      )}
                    </div>
                  ) : (
                    <div className="mt-4">
                      <Button variant="ghost" onClick={() => setOptFlipped(true)}>Lật xem nghĩa (không đổi SRS)</Button>
                    </div>
                  )}
                </div>
                <div className="flex flex-wrap justify-between gap-2">
                  <Button
                    variant="ghost"
                    disabled={optIndex === 0}
                    onClick={() => {
                      setOptIndex(i => Math.max(0, i - 1))
                      setOptFlipped(false)
                    }}
                  >
                    ← Thẻ trước
                  </Button>
                  <Button
                    variant="primary"
                    onClick={() => {
                      setOptIndex(i => (i + 1) % data.optional_practice_vocab.length)
                      setOptFlipped(false)
                    }}
                  >
                    Thẻ tiếp theo →
                  </Button>
                </div>
              </div>
            </Card>
          )}
        </div>
      )}

      {/* TAB 4: REVIEW HISTORY */}
      {tab === 'history' && (
        <Card>
          <h2 className="mb-3 text-lg font-bold">Lịch sử ôn tập gần đây ({lang.toUpperCase()})</h2>
          {data.review_history.length === 0 ? (
            <p className="text-sm text-muted">Chưa có lượt ôn tập nào được ghi nhận cho ngôn ngữ này.</p>
          ) : (
            <ul className="grid gap-2 text-sm">
              {data.review_history.map((h, i) => (
                <li key={i} className="flex flex-wrap items-center justify-between gap-2 border-b border-line py-2">
                  <span>{h.title}</span>
                  <span className="text-xs text-muted tabular-nums">
                    Nắm vững: {h.mastery_score}% · {new Date(h.reviewed_at).toLocaleDateString('vi-VN')}
                  </span>
                </li>
              ))}
            </ul>
          )}
        </Card>
      )}
    </div>
  )
}
