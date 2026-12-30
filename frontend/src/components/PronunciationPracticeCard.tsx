import { useEffect, useRef, useState } from 'react'
import { api } from '../services/api'
import type { PronunciationAttemptResponse, PronunciationItemData, PronunciationPracticeMode } from '../types/listening'
import { AudioEnginePlayer } from './AudioEnginePlayer'
import { Button, Card } from './ui'

interface PronunciationPracticeCardProps {
  item: PronunciationItemData
  onPracticed?: (res: PronunciationAttemptResponse) => void
}

interface SpeechRecognitionEventLike {
  results: ArrayLike<ArrayLike<{ transcript: string }>>
}

interface SpeechRecognitionErrorEventLike {
  error: string
}

interface SpeechRecognitionLike {
  lang: string
  interimResults: boolean
  maxAlternatives: number
  continuous: boolean
  start: () => void
  stop: () => void
  abort: () => void
  onresult: ((ev: SpeechRecognitionEventLike) => void) | null
  onerror: ((ev: SpeechRecognitionErrorEventLike) => void) | null
  onend: (() => void) | null
}

type SpeechRecognitionCtor = new () => SpeechRecognitionLike

function getSpeechRecognitionCtor(): SpeechRecognitionCtor | null {
  if (typeof window === 'undefined') return null
  const w = window as unknown as Record<string, unknown>
  return (w.SpeechRecognition || w.webkitSpeechRecognition || null) as SpeechRecognitionCtor | null
}

function makePronKey(itemId: number): string {
  const rand = typeof crypto !== 'undefined' && 'randomUUID' in crypto
    ? crypto.randomUUID().slice(0, 12)
    : `${Date.now()}-${Math.random().toString(36).slice(2, 8)}`
  return `pron-${itemId}-${rand}`
}

const FOCUS_LABELS: Record<string, string> = {
  phonemes: 'Âm vị & nguyên âm/phụ âm',
  stress_rhythm: 'Trọng âm & nhịp điệu',
  connected_speech: 'Nối âm & lược âm',
  intonation: 'Ngữ điệu câu',
  tones: 'Thanh điệu (HSK 2.0)',
  initials_finals: 'Thanh mẫu & vận mẫu',
  tone_sandhi: 'Biến điệu thanh điệu',
  mora_length: 'Trường âm & nhịp mora',
  gemination: 'Âm ngắt (促音 っ)',
  pitch_accent: 'Trọng âm cao độ (Pitch Accent)',
  batchim_sound_change: 'Phụ âm cuối (받침) & biến âm',
  nasal_vowels: 'Nguyên âm mũi (Tiếng Pháp)',
  liaison: 'Nối âm (Liaison)',
  vowel_length_umlaut: 'Trường âm & Umlaut (Tiếng Đức)',
  consonant_clusters: 'Cụm phụ âm',
  spanish_vowels_r: 'Nguyên âm & âm R rung (Tiếng Tây Ban Nha)',
}

const SELF_RATINGS = [
  { value: 1, label: 'Cần luyện thêm' },
  { value: 2, label: 'Tạm ổn' },
  { value: 3, label: 'Tự tin' },
]

export function PronunciationPracticeCard({ item, onPracticed }: PronunciationPracticeCardProps) {
  const sttCtor = getSpeechRecognitionCtor()
  const sttSupported = Boolean(sttCtor)
  const recorderSupported =
    typeof navigator !== 'undefined' &&
    Boolean(navigator.mediaDevices?.getUserMedia) &&
    typeof window !== 'undefined' &&
    'MediaRecorder' in window

  const [sttListening, setSttListening] = useState(false)
  const [sttText, setSttText] = useState('')
  const [sttError, setSttError] = useState('')
  const [micDenied, setMicDenied] = useState(false)

  const [recState, setRecState] = useState<'idle' | 'asking' | 'recording'>('idle')
  const [recUrl, setRecUrl] = useState('')
  const [recError, setRecError] = useState('')

  const [busy, setBusy] = useState(false)
  const [submitError, setSubmitError] = useState('')
  const [attemptResult, setAttemptResult] = useState<PronunciationAttemptResponse | null>(null)

  const sttRef = useRef<SpeechRecognitionLike | null>(null)
  const recorderRef = useRef<MediaRecorder | null>(null)
  const aliveRef = useRef(true)

  useEffect(() => {
    aliveRef.current = true
    setSttListening(false)
    setSttText('')
    setSttError('')
    setMicDenied(false)
    setRecState('idle')
    setRecUrl('')
    setRecError('')
    setSubmitError('')
    setAttemptResult(null)
    return () => {
      aliveRef.current = false
      try { sttRef.current?.abort() } catch { /* ignore */ }
      recorderRef.current?.stream.getTracks().forEach(t => t.stop())
    }
  }, [item.id])

  useEffect(() => () => {
    if (recUrl) URL.revokeObjectURL(recUrl)
  }, [recUrl])

  const speakShortText = (text: string) => {
    if (typeof window === 'undefined' || !('speechSynthesis' in window)) return
    window.speechSynthesis.cancel()
    const u = new SpeechSynthesisUtterance(text)
    u.lang = item.speech_lang
    u.rate = 0.85
    window.speechSynthesis.speak(u)
  }

  const submitPractice = async (
    mode: PronunciationPracticeMode,
    opts?: { recognizedText?: string; selfRating?: number }
  ) => {
    setBusy(true)
    setSubmitError('')
    try {
      const res = await api<PronunciationAttemptResponse>(`/listening/pronunciation/${item.id}/attempt`, 'POST', {
        practice_mode: mode,
        recognized_text: opts?.recognizedText ?? null,
        self_rating: opts?.selfRating ?? null,
        idempotency_key: makePronKey(item.id),
      })
      if (aliveRef.current) {
        setAttemptResult(res)
        onPracticed?.(res)
      }
    } catch (e) {
      if (aliveRef.current) {
        setSubmitError((e as Error).message || 'Không thể lưu lượt luyện phát âm.')
      }
    } finally {
      if (aliveRef.current) setBusy(false)
    }
  }

  const startSpeechRecognition = () => {
    if (!sttCtor) return
    setSttError('')
    setSubmitError('')
    setSttText('')
    try {
      const rec = new sttCtor()
      rec.lang = item.speech_lang
      rec.interimResults = false
      rec.maxAlternatives = 1
      rec.continuous = false

      rec.onresult = ev => {
        if (!aliveRef.current) return
        const transcript = ev.results?.[0]?.[0]?.transcript?.trim() ?? ''
        setSttText(transcript)
        setSttListening(false)
        if (transcript) {
          void submitPractice('speech_recognition', { recognizedText: transcript })
        } else {
          setSttError('Không nghe rõ lời nói. Hãy nói lại gần micro hoặc chuyển sang chế độ đọc đuổi bên dưới.')
        }
      }

      rec.onerror = ev => {
        if (!aliveRef.current) return
        setSttListening(false)
        if (ev.error === 'not-allowed' || ev.error === 'service-not-allowed') {
          setMicDenied(true)
          setSttError('Trình duyệt chưa được cấp quyền micro. Bạn có thể bật quyền micro hoặc dùng ngay chế độ luyện đọc đuổi không cần micro bên dưới.')
        } else if (ev.error === 'no-speech') {
          setSttError('Chưa thu được giọng nói. Hãy bấm thử lại và nói rõ vào micro.')
        } else if (ev.error === 'audio-capture') {
          setMicDenied(true)
          setSttError('Không tìm thấy thiết bị micro. Hãy dùng chế độ luyện đọc đuổi (shadowing) bên dưới.')
        } else {
          setSttError(`Nhận diện giọng nói tạm gián đoạn (${ev.error}). Bạn có thể thử lại hoặc dùng chế độ đọc đuổi bên dưới.`)
        }
      }

      rec.onend = () => {
        if (aliveRef.current) setSttListening(false)
      }

      sttRef.current = rec
      setSttListening(true)
      rec.start()
    } catch {
      setSttListening(false)
      setSttError('Không khởi tạo được nhận diện giọng nói trình duyệt. Hãy dùng chế độ luyện đọc đuổi bên dưới.')
    }
  }

  const stopSpeechRecognition = () => {
    try { sttRef.current?.stop() } catch { /* ignore */ }
    setSttListening(false)
  }

  const startSelfRecording = async () => {
    setRecError('')
    setSubmitError('')
    if (!recorderSupported) {
      setRecError('Trình duyệt không hỗ trợ ghi âm MediaRecorder (cần HTTPS hoặc localhost). Hãy dùng chế độ đọc đuổi bên dưới.')
      return
    }
    setRecState('asking')
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
      if (!aliveRef.current) {
        stream.getTracks().forEach(t => t.stop())
        return
      }
      const recorder = new MediaRecorder(stream)
      const chunks: Blob[] = []
      recorder.ondataavailable = e => { if (e.data.size > 0) chunks.push(e.data) }
      recorder.onstop = () => {
        stream.getTracks().forEach(t => t.stop())
        if (aliveRef.current) {
          const blob = new Blob(chunks, { type: recorder.mimeType || 'audio/webm' })
          setRecUrl(prev => {
            if (prev) URL.revokeObjectURL(prev)
            return URL.createObjectURL(blob)
          })
          setRecState('idle')
        }
      }
      recorder.onerror = () => {
        stream.getTracks().forEach(t => t.stop())
        if (aliveRef.current) {
          setRecState('idle')
          setRecError('Ghi âm gặp lỗi. Hãy thử lại hoặc chuyển sang chế độ đọc đuổi.')
        }
      }
      recorderRef.current = recorder
      recorder.start()
      setRecState('recording')
    } catch (e) {
      const errName = (e as Error).name
      setRecState('idle')
      if (errName === 'NotAllowedError' || errName === 'PermissionDeniedError') {
        setMicDenied(true)
        setRecError('Quyền micro đang bị từ chối. Hãy cấp quyền ở thanh địa chỉ hoặc dùng chế độ đọc đuổi không cần micro bên dưới.')
      } else if (errName === 'NotFoundError') {
        setMicDenied(true)
        setRecError('Không phát hiện thiết bị micro trên máy. Hãy dùng chế độ luyện đọc đuổi bên dưới.')
      } else {
        setRecError('Không thể mở micro. Có thể ứng dụng khác đang sử dụng micro.')
      }
    }
  }

  return (
    <Card>
      <div className="grid gap-4">
        {/* Header */}
        <div className="grid gap-1.5">
          <div className="flex flex-wrap items-center gap-2 text-xs">
            <span className="rounded-full bg-brand/10 px-2.5 py-0.5 font-semibold text-brand">
              {item.language_code.toUpperCase()} · {item.difficulty_level}
            </span>
            <span className="rounded-full border border-line bg-bg px-2.5 py-0.5 text-muted">
              {FOCUS_LABELS[item.focus_category] ?? item.focus_category}
            </span>
            {item.user_progress.practiced && (
              <span className="rounded-full bg-emerald-500/15 px-2.5 py-0.5 font-medium text-emerald-800 dark:text-emerald-200">
                ✓ Đã luyện ({item.user_progress.attempts_count} lượt)
              </span>
            )}
          </div>
          <h2 className="text-xl font-bold text-ink">{item.title}</h2>
        </div>

        {/* Target Phrase & Phonetic Guide */}
        <div className="grid gap-1.5 rounded-xl border border-brand/25 bg-brand/5 p-4">
          <p className="text-lg font-bold leading-snug text-ink">{item.target_text}</p>
          <p className="font-mono text-sm text-brand">{item.pronunciation_guide}</p>
          <p className="text-sm text-muted">{item.meaning_vi}</p>
        </div>

        {/* Model Audio Player */}
        <AudioEnginePlayer
          asset={item.audio_asset}
          directSegments={[item.target_text]}
          speechLangFallback={item.speech_lang}
        />

        {/* Coaching notes & common errors */}
        <div className="grid gap-2.5 sm:grid-cols-2">
          <div className="rounded-xl border border-line bg-bg/40 p-3 text-xs leading-relaxed">
            <p className="mb-1 font-semibold text-brand">Hướng dẫn khẩu hình & phát âm</p>
            <p className="text-ink">{item.coaching_notes}</p>
          </div>
          {item.common_errors && (
            <div className="rounded-xl border border-amber-500/30 bg-amber-500/10 p-3 text-xs leading-relaxed">
              <p className="mb-1 font-semibold text-amber-900 dark:text-amber-200">Lỗi người học Việt thường gặp</p>
              <p className="text-ink">{item.common_errors}</p>
            </div>
          )}
        </div>

        {/* Minimal Pairs */}
        {item.minimal_pairs.length > 0 && (
          <div className="grid gap-2">
            <p className="text-xs font-semibold uppercase tracking-wide text-muted">
              Ví dụ đối chiếu phát âm
            </p>
            <div data-testid="pronunciation-comparisons" className="grid gap-2 sm:grid-cols-2">
              {item.minimal_pairs.map((mp, idx) => typeof mp === 'string' ? (
                <div key={idx} className="rounded-xl border border-line bg-surface p-3 text-sm leading-relaxed text-ink">
                  {mp}
                </div>
              ) : (
                <div
                  key={`${mp.a}-${mp.b}-${idx}`}
                  className="grid gap-1.5 rounded-xl border border-line bg-surface p-3 text-xs"
                >
                  <div className="flex flex-wrap items-center gap-1.5">
                    <button
                      type="button"
                      onClick={() => speakShortText(mp.a)}
                      className="min-h-11 rounded-lg border border-line bg-bg/60 px-2.5 py-1 font-semibold text-ink hover:border-brand"
                    >
                      🔊 {mp.a}
                    </button>
                    <span className="text-muted">vs</span>
                    <button
                      type="button"
                      onClick={() => speakShortText(mp.b)}
                      className="min-h-11 rounded-lg border border-line bg-bg/60 px-2.5 py-1 font-semibold text-ink hover:border-brand"
                    >
                      🔊 {mp.b}
                    </button>
                  </div>
                  <p className="text-muted">{mp.note}</p>
                </div>
              ))}
            </div>
            {item.minimal_pairs.some(mp => typeof mp === 'string') && (
              <p className="text-xs text-muted">Các ví dụ dạng văn bản dùng để quan sát ký hiệu và đối chiếu; chưa có âm thanh thu âm riêng cho từng ví dụ.</p>
            )}
          </div>
        )}

        {/* Interactive Speaking / Pronunciation Practice Panel */}
        <div className="grid gap-3 rounded-xl border border-line bg-bg/40 p-4">
          <div className="grid gap-1">
            <h3 className="text-sm font-bold text-ink">Thực hành đọc & kiểm tra</h3>
            <p
              data-testid="stt-honesty-disclaimer"
              className="rounded-lg border border-line bg-surface p-2.5 text-xs leading-relaxed text-muted"
            >
              <strong>Lưu ý trung thực:</strong> {item.stt_disclaimer}
            </p>
          </div>

          {/* Honest browser capability / mic denial fallback banner */}
          {(!sttSupported || micDenied) && (
            <div
              role="status"
              data-testid="speech-fallback-banner"
              className="rounded-lg border border-amber-500/30 bg-amber-500/10 p-3 text-xs leading-relaxed text-amber-950 dark:text-amber-100"
            >
              {!sttSupported
                ? 'Trình duyệt hiện tại không hỗ trợ Web Speech Recognition (nhận diện giọng nói tự động). Hệ thống đã tự động chuyển sẵn chế độ Tự ghi âm đối chiếu và Đọc đuổi (Shadowing) — không giả lập điểm số.'
                : 'Micro hiện chưa được cấp quyền hoặc không khả dụng. Bạn vẫn có thể luyện nghe mẫu và đánh dấu lượt đọc đuổi (Shadowing) bên dưới mà không cần micro.'}
            </div>
          )}

          {/* Mode 1: Optional Browser Web Speech Recognition */}
          {sttSupported && (
            <div className="flex flex-wrap items-center gap-2">
              <Button
                variant="primary"
                disabled={busy}
                onClick={sttListening ? stopSpeechRecognition : startSpeechRecognition}
              >
                {sttListening ? '■ Dừng nhận diện…' : '🎙️ Nói để đối chiếu văn bản (STT)'}
              </Button>
              {sttText && (
                <span className="text-xs text-muted">
                  Trình duyệt nghe thành: <strong className="text-ink">“{sttText}”</strong>
                </span>
              )}
            </div>
          )}
          {sttError && <p role="alert" className="text-xs text-red-600 dark:text-red-400">{sttError}</p>}

          {/* Mode 2: Self-recording & Playback Comparison */}
          <div className="grid gap-2 border-t border-line pt-3">
            <div className="flex flex-wrap items-center gap-2">
              <Button
                variant="ghost"
                disabled={busy || recState === 'asking'}
                onClick={recState === 'recording' ? () => recorderRef.current?.stop() : startSelfRecording}
              >
                {recState === 'asking'
                  ? 'Đang xin quyền micro…'
                  : recState === 'recording'
                    ? '■ Dừng tự ghi âm'
                    : '● Tự ghi âm để nghe lại'}
              </Button>
              <span className="text-xs text-muted">Nghe lại giọng của bạn so với mẫu (không chấm điểm ảo).</span>
            </div>
            {recError && <p role="alert" className="text-xs text-red-600 dark:text-red-400">{recError}</p>}
            {recUrl && (
              <div className="grid gap-2 rounded-lg border border-line bg-surface p-3">
                <audio controls src={recUrl} className="w-full" />
                <p className="text-xs text-muted">Tự đánh giá sau khi nghe đối chiếu:</p>
                <div className="flex flex-wrap gap-2">
                  {SELF_RATINGS.map(r => (
                    <Button
                      key={r.value}
                      variant="ghost"
                      disabled={busy}
                      onClick={() => void submitPractice('self_recording', { selfRating: r.value })}
                    >
                      {r.label}
                    </Button>
                  ))}
                </div>
              </div>
            )}
          </div>

          {/* Mode 3: Always-available Shadowing Fallback (No Microphone Required) */}
          <div className="grid gap-2 border-t border-line pt-3">
            <p className="text-xs font-medium text-ink">
              Luyện đọc đuổi (Shadowing — không cần micro): Nghe mẫu ở trên, đọc theo to rõ 2–3 lần rồi chọn mức độ tự tin của bạn:
            </p>
            <div className="flex flex-wrap gap-2">
              {SELF_RATINGS.map(r => (
                <Button
                  key={r.value}
                  variant="ghost"
                  disabled={busy}
                  data-testid={`shadowing-rate-${r.value}`}
                  onClick={() => void submitPractice('shadowing_fallback', { selfRating: r.value })}
                >
                  Lưu đọc đuổi: {r.label}
                </Button>
              ))}
            </div>
          </div>

          {submitError && <p role="alert" className="text-xs text-red-600 dark:text-red-400">{submitError}</p>}

          {/* Result Panel */}
          {attemptResult && (
            <div
              role="status"
              data-testid="pronunciation-attempt-result"
              className="grid gap-2 rounded-xl border border-brand/30 bg-surface p-3.5 text-xs"
            >
              <div className="flex flex-wrap items-center justify-between gap-2">
                <strong className="text-sm text-ink">
                  {attemptResult.assessment_type === 'stt_lexical_match'
                    ? `Khớp văn bản STT: ${attemptResult.match_ratio ?? 0}% (so khớp từ/ký tự, không phải điểm âm vị)`
                    : 'Đã lưu lượt tự luyện phát âm (không chấm điểm ảo)'}
                </strong>
                {attemptResult.xp_awarded > 0 && (
                  <span className="rounded-full bg-brand/10 px-2.5 py-0.5 font-semibold text-brand">
                    +{attemptResult.xp_awarded} XP
                  </span>
                )}
              </div>
              <p className="leading-relaxed text-ink">{attemptResult.feedback_summary}</p>
              {attemptResult.missing_tokens.length > 0 && (
                <p className="text-amber-800 dark:text-amber-200">
                  <strong>Từ/ký tự chưa thấy trong STT:</strong> {attemptResult.missing_tokens.join(', ')}
                </p>
              )}
              {attemptResult.substituted_tokens.length > 0 && (
                <p className="text-amber-800 dark:text-amber-200">
                  <strong>Nhận diện khác câu mẫu:</strong>{' '}
                  {attemptResult.substituted_tokens.map(s => `“${s.expected}” → “${s.heard}”`).join('; ')}
                </p>
              )}
            </div>
          )}
        </div>
      </div>
    </Card>
  )
}
