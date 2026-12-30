import { useEffect, useMemo, useState, type ReactNode } from 'react'
import { Link } from 'react-router-dom'
import { Button, Card, EmptyState } from './ui'
import { api } from '../services/api'
import type {
  VocabLearningStatus,
  VocabReviewRating,
  VocabularyEntryItem,
  VocabularyReviewResponse,
  VocabularyUserState,
} from '../types/vocabulary'

export const VOCAB_SPEECH_LANG: Record<string, string> = {
  en: 'en-US',
  zh: 'zh-CN',
  ja: 'ja-JP',
  ko: 'ko-KR',
  fr: 'fr-FR',
  de: 'de-DE',
  es: 'es-ES',
}

export const LEARNING_STATUS_META: Record<VocabLearningStatus, { label: string; tone: string }> = {
  new: { label: 'Mới', tone: 'bg-bg text-muted border-line' },
  learning: { label: 'Đang học', tone: 'bg-amber-500/15 text-amber-800 dark:text-amber-200 border-amber-500/30' },
  reviewing: { label: 'Đang ôn', tone: 'bg-brand/15 text-brand border-brand/30' },
  mastered: { label: 'Thành thạo', tone: 'bg-emerald-500/15 text-emerald-800 dark:text-emerald-200 border-emerald-500/30' },
}

export const ROLE_LABELS: Record<string, string> = {
  required: 'Trọng tâm',
  extension: 'Mở rộng',
  reading_highlight: 'Bài đọc',
  review: 'Ôn tập',
}

const SRS_BUTTONS: Array<{ rating: VocabReviewRating; label: string; hint: string; cls: string }> = [
  { rating: 'again', label: 'Quên', hint: '10 phút', cls: 'border-red-500/40 text-red-700 dark:text-red-300 hover:bg-red-500/10' },
  { rating: 'hard', label: 'Khó', hint: 'Sớm hơn', cls: 'border-amber-500/40 text-amber-800 dark:text-amber-200 hover:bg-amber-500/10' },
  { rating: 'good', label: 'Nhớ', hint: 'Đúng lịch', cls: 'border-brand/50 text-brand hover:bg-brand/10' },
  { rating: 'easy', label: 'Dễ', hint: 'Giãn dài', cls: 'border-emerald-500/40 text-emerald-800 dark:text-emerald-200 hover:bg-emerald-500/10' },
]

const HAS_KANA_RE = /[\u3040-\u30ff]/

export function isSpeechSupported(): boolean {
  return typeof window !== 'undefined' && 'speechSynthesis' in window && typeof SpeechSynthesisUtterance !== 'undefined'
}

export function speakVocabulary(text: string, languageCode: string): boolean {
  if (!isSpeechSupported()) return false
  window.speechSynthesis.cancel()
  const u = new SpeechSynthesisUtterance(text)
  u.lang = VOCAB_SPEECH_LANG[languageCode] ?? 'en-US'
  u.rate = 0.94
  window.speechSynthesis.speak(u)
  return true
}

export function formatNextReview(iso: string | null, intervalDays: number): string {
  if (!iso) return 'Chưa lên lịch'
  const dt = new Date(iso)
  if (Number.isNaN(dt.getTime())) return 'Đã lên lịch'
  const diffMs = dt.getTime() - Date.now()
  if (diffMs <= 0) return 'Đến hạn ôn ngay'
  if (diffMs < 3600_000) return `Ôn lại sau ~${Math.max(1, Math.round(diffMs / 60_000))} phút`
  if (intervalDays <= 1) return 'Ôn lại vào ngày mai'
  return `Ôn lại sau ${intervalDays} ngày`
}

export function LanguageMetaBadges({ item, hideLevel = false }: { item: VocabularyEntryItem; hideLevel?: boolean }) {
  const meta = item.language_metadata || {}
  const chips: string[] = []
  if (item.language_code === 'zh') {
    if (meta.pinyin) chips.push(`Pinyin: ${meta.pinyin}`)
    if (meta.traditional && meta.traditional !== item.word) chips.push(`Phồn thể: ${meta.traditional}`)
  } else if (item.language_code === 'ja') {
    const rawKana = (meta.kana || '').trim()
    const rawRomaji = (meta.romaji || '').trim()
    if (rawKana && HAS_KANA_RE.test(rawKana)) {
      chips.push(`Kana: ${rawKana}`)
    } else if (rawKana && !rawRomaji) {
      chips.push(`Romaji: ${rawKana}`)
    }
    if (rawRomaji) chips.push(`Romaji: ${rawRomaji}`)
    if (!rawKana && !rawRomaji && (item.pronunciation || item.phonetic)) {
      const val = item.pronunciation || item.phonetic
      chips.push(HAS_KANA_RE.test(val) ? `Kana: ${val}` : `Romaji: ${val}`)
    }
  } else if (item.language_code === 'ko') {
    if (meta.romanization) chips.push(`Phát âm: ${meta.romanization}`)
    else if (item.pronunciation || item.phonetic) chips.push(`Phát âm: ${item.pronunciation || item.phonetic}`)
  } else if (item.phonetic || item.pronunciation) {
    chips.push(item.phonetic || item.pronunciation)
  }
  if (item.pos) chips.push(item.pos)
  if (!hideLevel && item.difficulty_level) chips.push(item.difficulty_level)
  if (chips.length === 0) return null
  return (
    <div className="mt-1 flex flex-wrap items-center gap-1.5 text-xs text-muted">
      {chips.map((c, idx) => (
        <span key={`${idx}-${c}`} className="rounded-md border border-line bg-surface px-2 py-0.5">
          {c}
        </span>
      ))}
    </div>
  )
}

function makeReviewKey(vocabId: number, sessionNonce: string, round: number): string {
  return `rev-${vocabId}-${sessionNonce}-${round}`
}

interface VocabularyFlashcardsProps {
  items: VocabularyEntryItem[]
  title?: string
  defaultMode?: 'deck' | 'grid'
  onStateChange: (vocabId: number, nextState: VocabularyUserState) => void
  onReviewCompleted?: (vocabId: number, res: VocabularyReviewResponse) => void
  headerExtra?: ReactNode
  emptyTitle?: string
  emptyHint?: string
}

export function VocabularyFlashcards({
  items,
  title = 'Từ vựng chuẩn hóa & Flashcards SRS',
  defaultMode = 'grid',
  onStateChange,
  onReviewCompleted,
  headerExtra,
  emptyTitle = 'Chưa có từ vựng nào',
  emptyHint = 'Chọn ngôn ngữ hoặc bài học khác để luyện từ vựng.',
}: VocabularyFlashcardsProps) {
  const [mode, setMode] = useState<'deck' | 'grid'>(defaultMode)
  const [index, setIndex] = useState(0)
  const [revealed, setRevealed] = useState(false)
  const [flippedMap, setFlippedMap] = useState<Record<number, boolean>>({})
  const [busyId, setBusyId] = useState<number | null>(null)
  const [error, setError] = useState('')
  const [sessionExpired, setSessionExpired] = useState(false)
  const [feedback, setFeedback] = useState('')
  const [reviewedCount, setReviewedCount] = useState(0)
  const [roundMap, setRoundMap] = useState<Record<number, number>>({})
  const [sessionNonce] = useState(() => Math.random().toString(36).slice(2, 10))
  const speechAvailable = isSpeechSupported()

  const handleSpeak = (text: string, langCode: string) => {
    const ok = speakVocabulary(text, langCode)
    if (!ok) {
      setFeedback('Trình duyệt hiện không hỗ trợ đọc giọng nói Web Speech TTS — hãy tham khảo phiên âm hiển thị trên thẻ.')
    }
  }

  useEffect(() => {
    setIndex(prev => (items.length === 0 ? 0 : Math.min(prev, items.length - 1)))
  }, [items.length])

  const activeItem = items[index] ?? null
  const favoritesCount = useMemo(() => items.filter(i => i.user_state.is_favorite).length, [items])
  const masteredCount = useMemo(() => items.filter(i => i.user_state.learning_status === 'mastered').length, [items])

  const handleApiError = (err: unknown) => {
    const msg = (err as Error).message || 'Không thể kết nối máy chủ.'
    if (msg.includes('đăng nhập') || msg.includes('401')) {
      setSessionExpired(true)
    }
    setError(msg)
  }

  const toggleFavorite = async (item: VocabularyEntryItem) => {
    if (busyId !== null) return
    const prev = item.user_state
    const optimistic: VocabularyUserState = { ...prev, is_favorite: !prev.is_favorite }
    setBusyId(item.id)
    setError('')
    onStateChange(item.id, optimistic)
    try {
      const res = await api<{ vocabulary_id: number; user_state: VocabularyUserState }>(
        `/vocabulary/${item.id}/favorite`,
        'PUT',
        { is_favorite: optimistic.is_favorite },
      )
      onStateChange(item.id, res.user_state)
    } catch (err) {
      onStateChange(item.id, prev)
      handleApiError(err)
    } finally {
      setBusyId(null)
    }
  }

  const submitReview = async (item: VocabularyEntryItem, rating: VocabReviewRating, autoAdvance: boolean) => {
    if (busyId !== null) return
    setBusyId(item.id)
    setError('')
    setFeedback('')
    const round = roundMap[item.id] ?? 1
    const idempotencyKey = makeReviewKey(item.id, sessionNonce, round)
    try {
      const res = await api<VocabularyReviewResponse>(`/vocabulary/${item.id}/review`, 'POST', {
        rating,
        idempotency_key: idempotencyKey,
      })
      onStateChange(item.id, res.user_state)
      if (!res.idempotent_replay) {
        setReviewedCount(c => c + 1)
        setRoundMap(prev => ({ ...prev, [item.id]: round + 1 }))
      }
      const nextText = formatNextReview(res.user_state.next_review_at, res.user_state.review_interval_days)
      setFeedback(`Đã lưu "${item.word}" · ${LEARNING_STATUS_META[res.user_state.learning_status].label} · ${nextText}`)
      onReviewCompleted?.(item.id, res)
      if (autoAdvance) {
        setRevealed(false)
        if (index + 1 < items.length) {
          setIndex(i => i + 1)
        }
      }
    } catch (err) {
      handleApiError(err)
    } finally {
      setBusyId(null)
    }
  }

  if (items.length === 0) {
    return <EmptyState title={emptyTitle} hint={emptyHint} />
  }

  return (
    <Card>
      <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 className="text-xl font-bold">{title}</h2>
          <p className="mt-0.5 text-xs text-muted tabular-nums">
            {items.length} từ · {favoritesCount} yêu thích · {masteredCount} thành thạo
            {reviewedCount > 0 ? ` · Đã ôn ${reviewedCount} lượt phiên này` : ''}
            {' · '}
            {speechAvailable ? 'Âm thanh: Web Speech TTS trình duyệt' : 'Hiển thị phiên âm văn bản'}
          </p>
        </div>
        <div className="flex flex-wrap items-center gap-2">
          {headerExtra}
          <Button
            variant={mode === 'grid' ? 'primary' : 'ghost'}
            onClick={() => setMode('grid')}
          >
            Danh sách thẻ
          </Button>
          <Button
            variant={mode === 'deck' ? 'primary' : 'ghost'}
            onClick={() => {
              setMode('deck')
              setRevealed(false)
            }}
          >
            Ôn tập SRS
          </Button>
        </div>
      </div>

      {error && (
        <div role="alert" className="mb-3 rounded-xl border border-red-500/30 bg-red-500/10 p-3 text-sm text-red-700 dark:text-red-300">
          <span>{error}</span>
          {sessionExpired && (
            <Link to="/login" className="ml-2 font-semibold underline">
              Đăng nhập lại
            </Link>
          )}
        </div>
      )}

      {feedback && (
        <p role="status" className="mb-3 rounded-xl border border-brand/25 bg-brand/10 px-3 py-2 text-sm text-brand">
          {feedback}
        </p>
      )}

      {mode === 'deck' && activeItem ? (
        <div className="grid gap-4">
          <div className="flex items-center justify-between gap-2 text-xs text-muted tabular-nums">
            <span>
              Thẻ {index + 1} / {items.length}
            </span>
            <div className="flex items-center gap-2">
              <span
                className={`rounded-full border px-2.5 py-0.5 font-semibold ${LEARNING_STATUS_META[activeItem.user_state.learning_status].tone}`}
              >
                {LEARNING_STATUS_META[activeItem.user_state.learning_status].label} · {activeItem.user_state.mastery_score}%
              </span>
              {activeItem.lesson_context && (
                <span className="rounded-full border border-line bg-bg px-2 py-0.5">
                  {ROLE_LABELS[activeItem.lesson_context.role] ?? activeItem.lesson_context.role}
                </span>
              )}
            </div>
          </div>

          <div className="h-1.5 overflow-hidden rounded-full bg-bg">
            <div
              className="h-full rounded-full bg-brand transition-all"
              style={{ width: `${Math.round(((index + 1) / items.length) * 100)}%` }}
            />
          </div>

          <div className="rounded-2xl border border-line bg-bg/50 p-5 sm:p-6">
            <div className="flex items-start justify-between gap-3">
              <div>
                <p className="font-display text-3xl font-bold text-brand sm:text-4xl">{activeItem.word}</p>
                <LanguageMetaBadges item={activeItem} />
              </div>
              <div className="flex shrink-0 gap-2">
                <button
                  type="button"
                  onClick={() => handleSpeak(activeItem.word, activeItem.language_code)}
                  title="Đọc bằng Web Speech TTS của trình duyệt"
                  className="min-h-11 rounded-xl border border-line bg-surface px-3 text-sm font-medium hover:border-brand"
                  aria-label={`Nghe phát âm trình duyệt (TTS) cho ${activeItem.word}`}
                >
                  Nghe (TTS)
                </button>
                <button
                  type="button"
                  disabled={busyId === activeItem.id}
                  aria-pressed={activeItem.user_state.is_favorite}
                  onClick={() => toggleFavorite(activeItem)}
                  className={`min-h-11 rounded-xl border px-3 text-sm font-semibold ${
                    activeItem.user_state.is_favorite
                      ? 'border-honey bg-honey/15 text-amber-800 dark:text-amber-200'
                      : 'border-line bg-surface text-muted hover:border-brand'
                  }`}
                >
                  {activeItem.user_state.is_favorite ? '★ Đã lưu' : '☆ Lưu'}
                </button>
              </div>
            </div>

            {!revealed ? (
              <div className="mt-6 flex flex-col items-center gap-3 border-t border-line pt-6 text-center">
                <p className="text-sm text-muted">Thử nhớ nghĩa và cách dùng của từ trước khi lật đáp án.</p>
                <Button onClick={() => setRevealed(true)}>Hiện đáp án</Button>
              </div>
            ) : (
              <div className="mt-5 grid gap-3 border-t border-line pt-4 text-sm">
                <p className="text-lg font-bold">{activeItem.meaning}</p>
                {activeItem.example_sentence && (
                  <div className="rounded-xl border border-line bg-surface p-3">
                    <p className="font-medium">{activeItem.example_sentence}</p>
                    {activeItem.example_translation && (
                      <p className="mt-1 text-xs text-muted">{activeItem.example_translation}</p>
                    )}
                  </div>
                )}
                {activeItem.collocations.length > 0 && (
                  <div className="flex flex-wrap gap-1.5">
                    {activeItem.collocations.map(col => (
                      <span key={col} className="rounded-md bg-brand/10 px-2.5 py-1 text-xs font-medium text-brand">
                        {col}
                      </span>
                    ))}
                  </div>
                )}
                {activeItem.language_metadata?.context && (
                  <p className="text-xs text-muted">
                    <strong>Ngữ cảnh:</strong> {activeItem.language_metadata.context}
                  </p>
                )}
                {activeItem.language_metadata?.common_mistake && (
                  <p className="rounded-lg bg-amber-500/10 p-2 text-xs text-amber-800 dark:text-amber-200">
                    <strong>Lưu ý lỗi:</strong> {activeItem.language_metadata.common_mistake}
                  </p>
                )}
                {activeItem.language_metadata?.confusable_with && (
                  <p className="text-xs text-muted">
                    <strong>Dễ nhầm với:</strong> {activeItem.language_metadata.confusable_with}
                  </p>
                )}

                <div className="mt-2 border-t border-line pt-3">
                  <p className="mb-2 text-xs font-semibold text-muted">Đánh giá mức độ ghi nhớ (lưu lịch SRS):</p>
                  <div className="grid grid-cols-2 gap-2 sm:grid-cols-4">
                    {SRS_BUTTONS.map(btn => (
                      <button
                        key={btn.rating}
                        type="button"
                        disabled={busyId === activeItem.id}
                        onClick={() => submitReview(activeItem, btn.rating, true)}
                        className={`flex min-h-11 flex-col items-center justify-center rounded-xl border bg-surface px-3 py-2 text-sm font-semibold transition disabled:opacity-50 ${btn.cls}`}
                      >
                        <span>{btn.label}</span>
                        <span className="text-[11px] font-normal opacity-80">{btn.hint}</span>
                      </button>
                    ))}
                  </div>
                </div>
              </div>
            )}
          </div>

          <div className="flex items-center justify-between gap-2">
            <Button
              variant="ghost"
              disabled={index === 0}
              onClick={() => {
                setRevealed(false)
                setIndex(i => Math.max(0, i - 1))
              }}
            >
              ← Thẻ trước
            </Button>
            <Button
              variant="ghost"
              disabled={index + 1 >= items.length}
              onClick={() => {
                setRevealed(false)
                setIndex(i => Math.min(items.length - 1, i + 1))
              }}
            >
              Thẻ tiếp →
            </Button>
          </div>
        </div>
      ) : (
        <div className="grid gap-3 sm:grid-cols-2">
          {items.map((item, idx) => {
            const isFlipped = !!flippedMap[item.id]
            const stMeta = LEARNING_STATUS_META[item.user_state.learning_status]
            return (
              <div
                key={item.id}
                className="flex flex-col justify-between rounded-xl border border-line bg-bg/40 p-4 transition hover:border-brand"
              >
                <div>
                  <div className="flex items-start justify-between gap-2">
                    <button
                      type="button"
                      onClick={() => setFlippedMap(prev => ({ ...prev, [item.id]: !prev[item.id] }))}
                      className="text-left"
                    >
                      <p className="text-lg font-bold text-brand">{item.word}</p>
                      <LanguageMetaBadges item={item} />
                    </button>
                    <div className="flex shrink-0 gap-1.5">
                      <button
                        type="button"
                        onClick={() => handleSpeak(item.word, item.language_code)}
                        title="Đọc bằng Web Speech TTS của trình duyệt"
                        className="min-h-11 rounded-lg border border-line bg-surface px-3 text-xs font-medium hover:border-brand"
                        aria-label={`Nghe phát âm trình duyệt (TTS) cho ${item.word}`}
                      >
                        Nghe
                      </button>
                      <button
                        type="button"
                        disabled={busyId === item.id}
                        aria-pressed={item.user_state.is_favorite}
                        onClick={() => toggleFavorite(item)}
                        className={`min-h-11 min-w-11 rounded-lg border px-2.5 text-sm font-semibold ${
                          item.user_state.is_favorite
                            ? 'border-honey bg-honey/15 text-amber-800 dark:text-amber-200'
                            : 'border-line bg-surface text-muted hover:border-brand'
                        }`}
                        aria-label={item.user_state.is_favorite ? `Bỏ yêu thích ${item.word}` : `Yêu thích ${item.word}`}
                      >
                        {item.user_state.is_favorite ? '★' : '☆'}
                      </button>
                    </div>
                  </div>

                  {isFlipped ? (
                    <div className="mt-3 grid gap-1.5 border-t border-line pt-2.5 text-sm">
                      <p className="font-semibold">{item.meaning}</p>
                      {item.example_sentence && <p className="italic">{item.example_sentence}</p>}
                      {item.example_translation && <p className="text-xs text-muted">{item.example_translation}</p>}
                      {item.collocations.length > 0 && (
                        <div className="mt-1 flex flex-wrap gap-1">
                          {item.collocations.map(col => (
                            <span key={col} className="rounded-md bg-brand/10 px-2 py-0.5 text-xs text-brand">
                              {col}
                            </span>
                          ))}
                        </div>
                      )}
                      {item.language_metadata?.context && (
                        <p className="text-xs text-muted">
                          <strong>Ngữ cảnh:</strong> {item.language_metadata.context}
                        </p>
                      )}
                      {item.language_metadata?.common_mistake && (
                        <p className="rounded-lg bg-amber-500/10 p-1.5 text-xs text-amber-800 dark:text-amber-200">
                          <strong>Lưu ý lỗi:</strong> {item.language_metadata.common_mistake}
                        </p>
                      )}
                      <div className="mt-2 grid grid-cols-4 gap-1.5">
                        {SRS_BUTTONS.map(btn => (
                          <button
                            key={btn.rating}
                            type="button"
                            disabled={busyId === item.id}
                            onClick={() => submitReview(item, btn.rating, false)}
                            className={`min-h-11 rounded-lg border bg-surface px-1.5 text-xs font-semibold disabled:opacity-50 ${btn.cls}`}
                          >
                            {btn.label}
                          </button>
                        ))}
                      </div>
                    </div>
                  ) : (
                    <button
                      type="button"
                      onClick={() => setFlippedMap(prev => ({ ...prev, [item.id]: true }))}
                      className="mt-2 text-xs text-muted underline-offset-2 hover:underline"
                    >
                      Bấm để xem nghĩa, ví dụ & chấm mức độ nhớ
                    </button>
                  )}
                </div>

                <div className="mt-3 flex flex-wrap items-center justify-between gap-2 border-t border-line/70 pt-2 text-[11px] text-muted">
                  <span className={`rounded-full border px-2 py-0.5 font-semibold ${stMeta.tone}`}>
                    {stMeta.label} · {item.user_state.mastery_score}%
                  </span>
                  <button
                    type="button"
                    onClick={() => {
                      setIndex(idx)
                      setRevealed(false)
                      setMode('deck')
                    }}
                    className="font-medium text-brand hover:underline"
                  >
                    Ôn thẻ này →
                  </button>
                </div>
              </div>
            )
          })}
        </div>
      )}
    </Card>
  )
}
