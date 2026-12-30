import { useEffect, useState, type FormEvent } from 'react'
import { api } from '../services/api'
import type { ListeningActivityItem, ListeningSubmitResponse } from '../types/listening'
import { AudioEnginePlayer } from './AudioEnginePlayer'
import { Button, Card, Input } from './ui'

interface ListeningPracticeCardProps {
  activity: ListeningActivityItem
  onSubmitted?: (result: ListeningSubmitResponse) => void
}

const ACTIVITY_TYPE_LABELS: Record<string, string> = {
  vocabulary_listening: 'Nghe nhận diện từ vựng',
  phrase_recognition: 'Nghe cụm từ & sắc thái',
  dialogue_comprehension: 'Nghe hiểu hội thoại',
  short_passage: 'Nghe hiểu đoạn văn ngắn',
  dictation_fill_blank: 'Nghe chép & điền từ',
}

function makeIdempotencyKey(prefix: string, id: number): string {
  const rand = typeof crypto !== 'undefined' && 'randomUUID' in crypto
    ? crypto.randomUUID().slice(0, 12)
    : `${Date.now()}-${Math.random().toString(36).slice(2, 8)}`
  return `${prefix}-${id}-${rand}`
}

export function ListeningPracticeCard({ activity, onSubmitted }: ListeningPracticeCardProps) {
  const questions = activity.questions ?? []
  const [answers, setAnswers] = useState<string[]>(() => questions.map(() => ''))
  const [playCount, setPlayCount] = useState(0)
  const [lastRate, setLastRate] = useState('1.0')
  const [idempotencyKey, setIdempotencyKey] = useState(() => makeIdempotencyKey('listen', activity.id))
  const [submitting, setSubmitting] = useState(false)
  const [error, setError] = useState('')
  const [result, setResult] = useState<ListeningSubmitResponse | null>(null)
  const [showTranscript, setShowTranscript] = useState(false)

  useEffect(() => {
    setAnswers((activity.questions ?? []).map(() => ''))
    setPlayCount(0)
    setLastRate('1.0')
    setIdempotencyKey(makeIdempotencyKey('listen', activity.id))
    setResult(null)
    setError('')
    setShowTranscript(false)
  }, [activity.id, activity.questions?.length])

  const transcriptUnlocked = Boolean(result?.transcript_unlocked || activity.transcript_unlocked)
  const unlockedTranscript = result?.transcript ?? activity.audio_asset?.transcript ?? ''
  const unlockedTranslation = result?.transcript_translation ?? activity.audio_asset?.transcript_translation ?? ''

  const setAnswerAt = (idx: number, val: string) => {
    setAnswers(prev => prev.map((old, i) => (i === idx ? val : old)))
  }

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault()
    if (!questions.length) return
    setSubmitting(true)
    setError('')
    try {
      const res = await api<ListeningSubmitResponse>(`/listening/activities/${activity.id}/submit`, 'POST', {
        answers,
        play_count: playCount,
        playback_rate_used: lastRate,
        transcript_viewed: showTranscript,
        idempotency_key: idempotencyKey,
      })
      setResult(res)
      setShowTranscript(true)
      onSubmitted?.(res)
    } catch (err) {
      setError((err as Error).message || 'Không thể chấm bài nghe. Vui lòng thử lại.')
    } finally {
      setSubmitting(false)
    }
  }

  const handleRetry = () => {
    setAnswers(questions.map(() => ''))
    setResult(null)
    setError('')
    setIdempotencyKey(makeIdempotencyKey('listen', activity.id))
  }

  const allAnswered = questions.length > 0 && answers.every(a => a.trim().length > 0)

  return (
    <Card>
      <div className="grid gap-4">
        {/* Header & metadata */}
        <div className="grid gap-1.5">
          <div className="flex flex-wrap items-center gap-2 text-xs">
            <span className="rounded-full bg-brand/10 px-2.5 py-0.5 font-semibold text-brand">
              {activity.language_code.toUpperCase()} · {activity.difficulty_level}
            </span>
            <span className="rounded-full border border-line bg-bg px-2.5 py-0.5 text-muted">
              {ACTIVITY_TYPE_LABELS[activity.activity_type] ?? activity.activity_type}
            </span>
            <span className="text-muted">~{activity.estimated_minutes} phút</span>
            {activity.user_progress.completed && (
              <span className="rounded-full bg-emerald-500/15 px-2.5 py-0.5 font-medium text-emerald-800 dark:text-emerald-200">
                ✓ Đã đạt ({activity.user_progress.best_score}%)
              </span>
            )}
          </div>
          <h2 className="text-xl font-bold text-ink">{activity.title}</h2>
          <p className="text-sm text-muted">{activity.instructions}</p>
        </div>

        {/* Audio Player */}
        <AudioEnginePlayer
          asset={activity.audio_asset}
          activityIdForCue={activity.id}
          onPlayStarted={rate => {
            setPlayCount(c => c + 1)
            setLastRate(String(rate))
          }}
        />

        {/* Listening strategy tip */}
        {activity.listening_tips && (
          <div className="rounded-xl border border-brand/20 bg-brand/5 p-3 text-xs leading-relaxed text-ink">
            <strong className="text-brand">Mẹo nghe:</strong> {activity.listening_tips}
          </div>
        )}

        {/* Anti-spoiler Transcript Policy */}
        {!transcriptUnlocked ? (
          <div
            data-testid="transcript-locked-notice"
            className="flex items-start gap-2 rounded-xl border border-dashed border-line bg-bg/40 p-3 text-xs text-muted"
          >
            <span aria-hidden="true">🔒</span>
            <span>
              <strong>Lời thoại (Transcript) đang được ẩn trước khi nộp bài</strong> để đảm bảo bạn luyện nghe thực chất thay vì đọc chữ. Lời thoại song ngữ sẽ tự động mở khóa ngay sau khi bạn nộp bài.
            </span>
          </div>
        ) : (
          <div className="grid gap-2">
            <div className="flex items-center justify-between">
              <span className="text-xs font-semibold text-emerald-700 dark:text-emerald-300">
                🔓 Lời thoại đã mở khóa
              </span>
              <Button variant="ghost" onClick={() => setShowTranscript(v => !v)}>
                {showTranscript ? 'Ẩn lời thoại' : 'Xem lời thoại song ngữ'}
              </Button>
            </div>
            {showTranscript && unlockedTranscript && (
              <div
                data-testid="listening-transcript-panel"
                className="grid gap-3 rounded-xl border border-line bg-bg/50 p-3.5 text-sm sm:grid-cols-2"
              >
                <div className="grid gap-1">
                  <p className="text-xs font-semibold uppercase tracking-wide text-brand">
                    Transcript ({activity.language_code.toUpperCase()})
                  </p>
                  {unlockedTranscript.split('\n').filter(Boolean).map((line, idx) => (
                    <p key={idx} className="leading-relaxed text-ink">{line}</p>
                  ))}
                </div>
                {unlockedTranslation && (
                  <div className="grid gap-1 border-t border-line pt-2 sm:border-l sm:border-t-0 sm:pl-3 sm:pt-0">
                    <p className="text-xs font-semibold uppercase tracking-wide text-muted">
                      Bản dịch tiếng Việt
                    </p>
                    {unlockedTranslation.split('\n').filter(Boolean).map((line, idx) => (
                      <p key={idx} className="leading-relaxed text-muted">{line}</p>
                    ))}
                  </div>
                )}
              </div>
            )}
          </div>
        )}

        {/* Questions form */}
        {questions.length > 0 && (
          <form onSubmit={handleSubmit} className="grid gap-4 border-t border-line pt-4">
            {questions.map((q, idx) => {
              const qResult = result?.results[idx]
              return (
                <fieldset
                  key={q.id}
                  disabled={Boolean(result) || submitting}
                  className="grid gap-2 rounded-xl border border-line bg-surface p-3.5"
                >
                  <legend className="px-1 text-sm font-semibold text-ink">
                    Câu {idx + 1}. {q.prompt}
                  </legend>

                  {q.type === 'fill_blank' ? (
                    <div className="grid gap-1">
                      <Input
                        label={q.hint ? `Nhập từ/cụm nghe được (Gợi ý: ${q.hint})` : 'Nhập từ/cụm nghe được'}
                        value={answers[idx] ?? ''}
                        onChange={e => setAnswerAt(idx, e.target.value)}
                        placeholder="Gõ đáp án nghe được..."
                        required
                      />
                    </div>
                  ) : (
                    <div className="grid gap-1.5">
                      {q.options.map(opt => {
                        const checked = answers[idx] === opt
                        return (
                          <label
                            key={opt}
                            className={`flex min-h-11 cursor-pointer items-center gap-2.5 rounded-xl border px-3 py-2 text-sm transition-colors ${
                              checked
                                ? 'border-brand bg-brand/10 font-medium text-ink'
                                : 'border-line bg-bg/30 text-ink hover:border-brand/50'
                            }`}
                          >
                            <input
                              type="radio"
                              name={`listening-${activity.id}-${q.id}`}
                              value={opt}
                              checked={checked}
                              onChange={() => setAnswerAt(idx, opt)}
                              required
                              className="h-4 w-4 accent-brand"
                            />
                            <span>{opt}</span>
                          </label>
                        )
                      })}
                    </div>
                  )}

                  {qResult && (
                    <div
                      className={`mt-1 rounded-lg p-2.5 text-xs leading-relaxed ${
                        qResult.correct
                          ? 'bg-emerald-500/10 text-emerald-900 dark:text-emerald-200'
                          : 'bg-red-500/10 text-red-900 dark:text-red-200'
                      }`}
                    >
                      <p className="font-semibold">
                        {qResult.correct ? '✓ Chính xác!' : `✗ Chưa đúng — Đáp án đúng: ${qResult.correct_answer}`}
                      </p>
                      {qResult.explanation && <p className="mt-1">{qResult.explanation}</p>}
                    </div>
                  )}
                </fieldset>
              )
            })}

            {error && (
              <p role="alert" className="text-sm text-red-600 dark:text-red-400">
                {error}
              </p>
            )}

            {result ? (
              <div
                role="status"
                data-testid="listening-submit-result"
                className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-line bg-bg/60 p-3.5"
              >
                <div className="grid gap-0.5">
                  <p className="text-base font-bold text-ink tabular-nums">
                    Kết quả: {result.score}/{result.total} ({result.score_percent}%) —{' '}
                    <span className={result.passed ? 'text-emerald-700 dark:text-emerald-300' : 'text-amber-700 dark:text-amber-300'}>
                      {result.passed ? 'Đạt chuẩn nghe hiểu (≥ 70%)' : 'Cần luyện lại (< 70%)'}
                    </span>
                  </p>
                  <p className="text-xs text-muted">
                    {result.idempotent_replay
                      ? 'Yêu cầu gửi trùng đã được bảo vệ — không cộng trùng XP.'
                      : result.xp_awarded > 0
                        ? `+${result.xp_awarded} XP đã được ghi nhận vào tiến độ học.`
                        : 'Tiến độ bài nghe đã được lưu.'}
                  </p>
                </div>
                <Button variant="ghost" onClick={handleRetry}>
                  ↻ Làm lại bài nghe
                </Button>
              </div>
            ) : (
              <div className="flex flex-wrap items-center justify-between gap-2">
                <span className="text-xs text-muted tabular-nums">
                  Số lần nghe: {playCount} · Tốc độ gần nhất: {lastRate}x
                </span>
                <Button type="submit" disabled={submitting || !allAnswered}>
                  {submitting ? 'Đang chấm điểm…' : 'Nộp bài nghe & mở lời thoại'}
                </Button>
              </div>
            )}
          </form>
        )}
      </div>
    </Card>
  )
}
