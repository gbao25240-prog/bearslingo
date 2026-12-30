import { useCallback, useEffect, useMemo, useRef, useState, type FormEvent } from 'react'
import { useSearchParams } from 'react-router-dom'
import { Button, Card, EmptyState, Input, Loading } from '../components/ui'
import { useAuth } from '../hooks/useAuth'
import { api } from '../services/api'
import type {
  AiConversation,
  AiConversationDetail,
  AiMessage,
  AiTurnResponse,
  AiTutorStatus,
  TutorMode,
} from '../types/aiTutor'

const PRIMARY_MODES: { id: TutorMode; label: string }[] = [
  { id: 'explain', label: 'Giải thích' },
  { id: 'practice', label: 'Luyện tập' },
  { id: 'conversation', label: 'Hội thoại' },
  { id: 'writing', label: 'Chấm viết' },
  { id: 'correct', label: 'Sửa lỗi' },
  { id: 'vocabulary', label: 'Từ vựng' },
  { id: 'grammar', label: 'Ngữ pháp' },
  { id: 'lesson_assistant', label: 'Trợ lý Bài học' },
]

const VALID_QUERY_MODES = new Set<TutorMode>([
  'explain',
  'practice',
  'conversation',
  'writing',
  'correct',
  'vocabulary',
  'grammar',
  'lesson_assistant',
])

const LANG_SPEECH: Record<string, string> = {
  en: 'en-US',
  zh: 'zh-CN',
  ja: 'ja-JP',
  ko: 'ko-KR',
  fr: 'fr-FR',
  de: 'de-DE',
  es: 'es-ES',
}

const ACTIVE_CONV_KEY = 'bearlingo_ai_active_conv'
const formatTime = (iso: string) =>
  new Date(iso).toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })

interface BrowserSpeechRecognition {
  lang: string
  interimResults: boolean
  maxAlternatives: number
  onresult: ((ev: { results: ArrayLike<ArrayLike<{ transcript: string }>> }) => void) | null
  onerror: ((ev: { error: string }) => void) | null
  onend: (() => void) | null
  start: () => void
  stop: () => void
}

function getSpeechRecognitionCtor(): (new () => BrowserSpeechRecognition) | null {
  if (typeof window === 'undefined') return null
  const w = window as unknown as Record<string, unknown>
  return (w.SpeechRecognition || w.webkitSpeechRecognition || null) as (new () => BrowserSpeechRecognition) | null
}

export default function AiTutor() {
  const { user } = useAuth()
  const [searchParams] = useSearchParams()
  const [status, setStatus] = useState<AiTutorStatus>()
  const [conversations, setConversations] = useState<AiConversation[]>([])
  const [active, setActive] = useState<AiConversationDetail | null>(null)
  const [languageCode, setLanguageCode] = useState('en')
  const [levelCode, setLevelCode] = useState('A1')
  const [mode, setMode] = useState<TutorMode>('explain')
  const [topic, setTopic] = useState('introductions')
  const [lessonId, setLessonId] = useState<number | null>(null)
  const [lessonContextBanner, setLessonContextBanner] = useState('')
  const [input, setInput] = useState('')
  const [vocabWord, setVocabWord] = useState('')
  const [loadingPage, setLoadingPage] = useState(true)
  const [loadingConv, setLoadingConv] = useState(false)
  const [sending, setSending] = useState(false)
  const [error, setError] = useState('')
  const [sendError, setSendError] = useState('')
  const [lastRetry, setLastRetry] = useState<(() => void) | null>(null)
  const [fallbackNotice, setFallbackNotice] = useState(false)
  const [ttsRate, setTtsRate] = useState(0.9)
  const [ttsError, setTtsError] = useState('')
  const [speakingMsgId, setSpeakingMsgId] = useState<number | null>(null)
  const [recording, setRecording] = useState(false)
  const [micError, setMicError] = useState('')
  const [speakingDisclaimer, setSpeakingDisclaimer] = useState('')
  const recRef = useRef<BrowserSpeechRecognition | null>(null)
  const bottomRef = useRef<HTMLDivElement>(null)

  const ttsSupported = typeof window !== 'undefined' && 'speechSynthesis' in window
  const sttSupported = useMemo(() => getSpeechRecognitionCtor() !== null, [])

  const selectedLangObj = useMemo(
    () => status?.languages?.find(l => l.code === languageCode),
    [status?.languages, languageCode],
  )

  const refreshStatus = useCallback((lang = languageCode, lvl = levelCode) => {
    api<AiTutorStatus>(`/ai-tutor/status?language_code=${encodeURIComponent(lang)}&level_code=${encodeURIComponent(lvl)}`)
      .then(setStatus)
      .catch(() => {})
  }, [languageCode, levelCode])

  const loadOverview = useCallback(async () => {
    setError('')
    const qLang = (searchParams.get('lang') || '').trim().toLowerCase()
    const qLevel = (searchParams.get('level') || '').trim()
    const qMode = (searchParams.get('mode') || '').trim().toLowerCase()
    const qTopic = (searchParams.get('topic') || '').trim().slice(0, 100)
    const rawLessonId = Number(searchParams.get('lessonId') || 0)
    const qLessonId = Number.isInteger(rawLessonId) && rawLessonId > 0 ? rawLessonId : null
    const hasQueryContext = Boolean(qLang || qLevel || qMode || qTopic || qLessonId)

    try {
      const [initialStatus, list] = await Promise.all([
        api<AiTutorStatus>('/ai-tutor/status?language_code=en&level_code=A1'),
        api<AiConversation[]>('/ai-tutor/conversations'),
      ])
      setConversations(list)

      if (hasQueryContext) {
        const langs = initialStatus.languages || []
        const matchedLang = langs.find(l => l.code.toLowerCase() === qLang) ?? langs.find(l => l.code === 'en')
        const targetLang = matchedLang?.code || 'en'
        const matchedLevel =
          matchedLang?.levels.find(lv => lv.code.toLowerCase() === qLevel.toLowerCase()) ??
          matchedLang?.levels[0]
        const targetLevel = matchedLevel?.code || 'A1'
        const targetMode: TutorMode = VALID_QUERY_MODES.has(qMode as TutorMode)
          ? (qMode as TutorMode)
          : qTopic
            ? 'conversation'
            : 'explain'

        setLanguageCode(targetLang)
        setLevelCode(targetLevel)
        setMode(targetMode)
        setLessonId(qLessonId)
        if (qTopic) {
          setTopic(qTopic)
          setLessonContextBanner(qTopic)
        } else {
          setLessonContextBanner('')
        }
        setActive(null)
        sessionStorage.removeItem(ACTIVE_CONV_KEY)

        if (targetMode === 'writing' && user?.id) {
          const handoffKey = `bearlingo_ai_writing_handoff_u${user.id}`
          const handoffText = sessionStorage.getItem(handoffKey)
          if (handoffText) {
            setInput(handoffText)
            sessionStorage.removeItem(handoffKey)
          }
        }

        if (targetLang !== 'en' || targetLevel !== 'A1') {
          const scopedStatus = await api<AiTutorStatus>(
            `/ai-tutor/status?language_code=${encodeURIComponent(targetLang)}&level_code=${encodeURIComponent(targetLevel)}`
          )
          setStatus(scopedStatus)
        } else {
          setStatus(initialStatus)
        }
      } else {
        setStatus(initialStatus)
        const savedId = Number(sessionStorage.getItem(ACTIVE_CONV_KEY) || 0)
        if (savedId && list.some(c => c.id === savedId)) {
          const detail = await api<AiConversationDetail>(`/ai-tutor/conversations/${savedId}`)
          setActive(detail)
          setMode(detail.mode)
          if (detail.language_code) setLanguageCode(detail.language_code)
          if (detail.level_code) setLevelCode(detail.level_code)
          if (detail.topic) setTopic(detail.topic)
        }
      }
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setLoadingPage(false)
    }
  }, [searchParams, user?.id])

  useEffect(() => {
    loadOverview()
  }, [loadOverview])

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [active?.messages.length, sending])

  const handleLanguageChange = (nextLang: string) => {
    setLanguageCode(nextLang)
    const langObj = status?.languages?.find(l => l.code === nextLang)
    const firstLevel = langObj?.levels[0]?.code || 'A1'
    setLevelCode(firstLevel)
    setLessonId(null)
    setActive(null)
    sessionStorage.removeItem(ACTIVE_CONV_KEY)
    refreshStatus(nextLang, firstLevel)
  }

  const handleLevelChange = (nextLevel: string) => {
    setLevelCode(nextLevel)
    setLessonId(null)
    setActive(null)
    sessionStorage.removeItem(ACTIVE_CONV_KEY)
    refreshStatus(languageCode, nextLevel)
  }

  const playTts = (msgId: number, text: string) => {
    setTtsError('')
    if (!ttsSupported) {
      setTtsError('Trình duyệt hiện tại không hỗ trợ Web Speech TTS.')
      return
    }
    try {
      window.speechSynthesis.cancel()
      if (speakingMsgId === msgId) {
        setSpeakingMsgId(null)
        return
      }
      const utter = new SpeechSynthesisUtterance(text.slice(0, 600))
      utter.lang = LANG_SPEECH[languageCode] ?? 'en-US'
      utter.rate = ttsRate
      utter.onend = () => setSpeakingMsgId(null)
      utter.onerror = () => {
        setSpeakingMsgId(null)
        setTtsError('Không thể phát âm TTS trên thiết bị này.')
      }
      setSpeakingMsgId(msgId)
      window.speechSynthesis.speak(utter)
    } catch {
      setSpeakingMsgId(null)
      setTtsError('Lỗi phát âm thanh trình duyệt.')
    }
  }

  const toggleMic = () => {
    setMicError('')
    if (recording) {
      recRef.current?.stop()
      setRecording(false)
      return
    }
    const Ctor = getSpeechRecognitionCtor()
    if (!Ctor) {
      setMicError('Trình duyệt không hỗ trợ nhận diện giọng nói. Hãy nhập văn bản trực tiếp.')
      return
    }
    try {
      const rec = new Ctor()
      rec.lang = LANG_SPEECH[languageCode] ?? 'en-US'
      rec.interimResults = false
      rec.maxAlternatives = 1
      rec.onresult = ev => {
        const transcript = ev.results?.[0]?.[0]?.transcript || ''
        if (transcript) {
          setInput(prev => (prev ? `${prev} ${transcript}` : transcript))
        }
      }
      rec.onerror = ev => {
        setRecording(false)
        if (ev.error === 'not-allowed') {
          setMicError('Bạn đã từ chối quyền micro. Bạn vẫn có thể nhập văn bản để luyện tập.')
        } else {
          setMicError(`Không nhận diện được giọng nói (${ev.error}). Hãy thử lại hoặc gõ văn bản.`)
        }
      }
      rec.onend = () => setRecording(false)
      recRef.current = rec
      setRecording(true)
      rec.start()
    } catch {
      setRecording(false)
      setMicError('Không thể khởi động micro. Hãy nhập văn bản trực tiếp.')
    }
  }

  const openConversation = async (id: number) => {
    setLoadingConv(true)
    setSendError('')
    setLastRetry(null)
    setFallbackNotice(false)
    setSpeakingDisclaimer('')
    try {
      const detail = await api<AiConversationDetail>(`/ai-tutor/conversations/${id}`)
      setActive(detail)
      setMode(detail.mode)
      if (detail.language_code) setLanguageCode(detail.language_code)
      if (detail.level_code) setLevelCode(detail.level_code)
      if (detail.topic) setTopic(detail.topic)
      sessionStorage.setItem(ACTIVE_CONV_KEY, String(detail.id))
    } catch (e) {
      setSendError((e as Error).message)
    } finally {
      setLoadingConv(false)
    }
  }

  const startNewConversation = async (targetMode: TutorMode, targetTopic = '') => {
    setSendError('')
    setLastRetry(null)
    setFallbackNotice(false)
    setSpeakingDisclaimer('')
    setMode(targetMode)
    if (targetMode === 'conversation' && targetTopic) setTopic(targetTopic)
    try {
      const effectiveTopic = (targetMode === 'conversation' ? targetTopic || topic : targetTopic).trim().slice(0, 100)
      const created = await api<AiConversation>('/ai-tutor/conversations', 'POST', {
        mode: targetMode,
        topic: effectiveTopic,
        language_code: languageCode,
        level_code: levelCode,
        ...(lessonId ? { lesson_id: lessonId } : {}),
      })
      setConversations(prev => [created, ...prev])
      setActive({ ...created, messages: [] })
      sessionStorage.setItem(ACTIVE_CONV_KEY, String(created.id))
      return created
    } catch (e) {
      setSendError((e as Error).message)
      return null
    }
  }

  const deleteConversation = async (id: number) => {
    try {
      await api(`/ai-tutor/conversations/${id}`, 'DELETE')
      setConversations(prev => prev.filter(c => c.id !== id))
      if (active?.id === id) {
        setActive(null)
        sessionStorage.removeItem(ACTIVE_CONV_KEY)
      }
    } catch (e) {
      setSendError((e as Error).message)
    }
  }

  const applyTurnResult = (res: AiTurnResponse) => {
    setFallbackNotice(res.used_fallback)
    if (res.disclaimer) setSpeakingDisclaimer(res.disclaimer)
    setStatus(prev => (prev ? { ...prev, usage: res.usage } : prev))
    setConversations(prev => [res.conversation, ...prev.filter(c => c.id !== res.conversation.id)])
    sessionStorage.setItem(ACTIVE_CONV_KEY, String(res.conversation.id))
    setActive(prev => {
      const existingMessages: AiMessage[] = prev && prev.id === res.conversation.id ? prev.messages : []
      return {
        ...res.conversation,
        messages: [...existingMessages, res.user_message, res.assistant_message],
      }
    })
  }

  const submitMessage = async (textOverride?: string) => {
    const text = (textOverride ?? input).trim()
    if (!text || sending) return
    setSending(true)
    setSendError('')
    setLastRetry(null)

    try {
      const sameScope =
        active &&
        active.mode === mode &&
        (active.language_code || 'en') === languageCode &&
        (active.level_code || active.cefr_level) === levelCode

      if (mode === 'writing') {
        const res = await api<AiTurnResponse>('/ai-tutor/writing/check', 'POST', {
          text,
          language_code: languageCode,
          level_code: levelCode,
          conversation_id: sameScope ? active.id : null,
        })
        applyTurnResult(res)
        setInput('')
        return
      }

      let convId = sameScope ? active.id : null
      if (convId === null) {
        const created = await startNewConversation(mode, mode === 'conversation' ? topic : '')
        if (!created) return
        convId = created.id
      }
      const res = await api<AiTurnResponse>(`/ai-tutor/conversations/${convId}/messages`, 'POST', {
        content: text,
      })
      applyTurnResult(res)
      setInput('')
    } catch (e) {
      setSendError((e as Error).message)
      setLastRetry(() => () => submitMessage(text))
      refreshStatus()
    } finally {
      setSending(false)
    }
  }

  const submitSpeakingFeedback = async () => {
    const text = input.trim()
    if (!text || sending) return
    setSending(true)
    setSendError('')
    try {
      const res = await api<AiTurnResponse>('/ai-tutor/speaking/feedback', 'POST', {
        transcript: text,
        language_code: languageCode,
        level_code: levelCode,
        conversation_id: active?.id ?? null,
      })
      applyTurnResult(res)
      setInput('')
    } catch (e) {
      setSendError((e as Error).message)
    } finally {
      setSending(false)
    }
  }

  const submitVocabularyPractice = async (wordOverride?: string) => {
    if (sending) return
    const chosenWord = (wordOverride ?? vocabWord).trim()
    const promptCopy = input.trim()
    setSending(true)
    setSendError('')
    setLastRetry(null)
    try {
      const sameVocab = active?.mode === 'vocabulary' && (active.language_code || 'en') === languageCode && (active.level_code || 'A1') === levelCode
      const res = await api<AiTurnResponse>('/ai-tutor/vocabulary/practice', 'POST', {
        word: chosenWord,
        prompt: promptCopy,
        language_code: languageCode,
        level_code: levelCode,
        conversation_id: sameVocab ? active.id : null,
      })
      applyTurnResult(res)
      setVocabWord('')
      setInput('')
    } catch (e) {
      setSendError((e as Error).message)
      setLastRetry(() => () => submitVocabularyPractice(chosenWord))
      refreshStatus()
    } finally {
      setSending(false)
    }
  }

  const handleFormSubmit = (e: FormEvent) => {
    e.preventDefault()
    if (mode === 'vocabulary' && vocabWord.trim()) {
      submitVocabularyPractice()
    } else {
      submitMessage()
    }
  }

  if (loadingPage) return <Loading />
  if (error || !status) {
    return (
      <div className="grid max-w-xl justify-start gap-3">
        <h1 className="text-3xl">BEARLINGO AI Tutor</h1>
        <p role="alert" className="text-red-600">{error || 'Không tải được dữ liệu AI Tutor.'}</p>
        <Button onClick={loadOverview}>Thử lại</Button>
      </div>
    )
  }

  const quotaExhausted = status.usage.remaining_today <= 0
  const starters = [
    `Giải thích 1 chủ điểm ngữ pháp cốt lõi ở trình độ ${selectedLangObj?.name || languageCode.toUpperCase()} ${levelCode}.`,
    `Tạo 1 bài tập ngắn (${levelCode}) dựa trên giáo trình BEARLINGO của tôi.`,
    `Bắt đầu hội thoại ngắn bằng ${selectedLangObj?.native_name || languageCode} ở cấp độ ${levelCode}.`,
  ]

  return (
    <div className="grid gap-5">
      {/* Header & Multilingual Scope Controls */}
      <Card>
        <div className="flex flex-wrap items-start justify-between gap-4">
          <div>
            <span className="rounded-full bg-brand/10 px-3 py-1 text-xs font-semibold text-brand">
              AI Tutor Đa ngôn ngữ · 7 ngôn ngữ · 41 cấp độ
            </span>
            <h1 className="mt-2 text-2xl font-bold md:text-3xl">BEARLINGO AI Tutor</h1>
            <p className="mt-1 text-sm text-muted">
              Học theo đúng giáo trình, cấp độ và lịch sử lỗi của bạn. Hôm nay: <strong>{status.usage.used_today}/{status.usage.daily_limit}</strong> lượt.
            </p>
          </div>
          <div className="flex flex-wrap items-center gap-2">
            <label className="grid gap-1 text-xs font-semibold text-muted">
              Ngôn ngữ mục tiêu
              <select
                aria-label="Ngôn ngữ mục tiêu"
                value={languageCode}
                onChange={e => handleLanguageChange(e.target.value)}
                className="min-h-10 rounded-xl border border-line bg-surface px-3 text-sm font-medium text-ink"
              >
                {(status.languages || []).map(lg => (
                  <option key={lg.code} value={lg.code}>
                    {lg.flag_emoji} {lg.name} ({lg.proficiency_system})
                  </option>
                ))}
              </select>
            </label>
            <label className="grid gap-1 text-xs font-semibold text-muted">
              Cấp độ ({selectedLangObj?.proficiency_system || 'CEFR'})
              <select
                aria-label="Cấp độ học"
                value={levelCode}
                onChange={e => handleLevelChange(e.target.value)}
                className="min-h-10 rounded-xl border border-line bg-surface px-3 text-sm font-medium text-ink"
              >
                {(selectedLangObj?.levels || [{ code: 'A1', name: 'A1 – Beginner', framework: 'CEFR' }]).map(lv => (
                  <option key={lv.code} value={lv.code}>
                    {lv.name}
                  </option>
                ))}
              </select>
            </label>
            {ttsSupported && (
              <label className="grid gap-1 text-xs font-semibold text-muted">
                Tốc độ TTS
                <select
                  aria-label="Tốc độ đọc TTS"
                  value={ttsRate}
                  onChange={e => setTtsRate(Number(e.target.value))}
                  className="min-h-10 rounded-xl border border-line bg-surface px-2 text-sm text-ink"
                >
                  <option value={0.75}>0.75x (Chậm)</option>
                  <option value={0.9}>0.9x (Chuẩn)</option>
                  <option value={1.0}>1.0x (Tự nhiên)</option>
                </select>
              </label>
            )}
          </div>
        </div>

        {/* Mode selector */}
        <div className="mt-4 flex flex-wrap gap-2 border-t border-line pt-3">
          {PRIMARY_MODES.map(m => (
            <button
              key={m.id}
              type="button"
              onClick={() => setMode(m.id)}
              className={`min-h-9 rounded-xl border px-3 text-sm font-medium transition ${
                mode === m.id ? 'border-brand bg-brand text-on-brand' : 'border-line bg-bg/40 hover:border-brand'
              }`}
            >
              {m.label}
            </button>
          ))}
        </div>

        {/* Conversation topic selector */}
        {mode === 'conversation' && (
          <div className="mt-3 flex flex-wrap items-center gap-2">
            <span className="text-xs font-semibold text-muted">Chủ đề hội thoại:</span>
            <select
              aria-label="Chủ đề hội thoại"
              value={topic}
              onChange={e => setTopic(e.target.value)}
              className="min-h-9 rounded-xl border border-line bg-surface px-3 text-sm"
            >
              {topic && !status.conversation_topics.some(t => t.id === topic) && (
                <option value={topic}>Chủ đề bài học: {topic}</option>
              )}
              {status.conversation_topics.map(t => (
                <option key={t.id} value={t.id}>{t.label}</option>
              ))}
            </select>
          </div>
        )}

        {/* Lesson context handoff banner */}
        {lessonContextBanner && (
          <div className="mt-3 flex flex-wrap items-center justify-between gap-2 rounded-xl border border-brand/30 bg-brand/5 px-3 py-2 text-xs">
            <span>
              <strong className="text-brand">Chuyển tiếp từ bài học:</strong> {lessonContextBanner} ({languageCode.toUpperCase()} · {levelCode})
            </span>
            <button
              type="button"
              onClick={() => setLessonContextBanner('')}
              className="text-muted underline hover:text-ink"
            >
              Ẩn
            </button>
          </div>
        )}

        {/* Active Curriculum Context Pill */}
        {status.learner_context.curriculum_title && (
          <div className="mt-3 flex flex-wrap items-center gap-2 rounded-xl bg-bg/50 px-3 py-2 text-xs text-muted">
            <span className="font-semibold text-brand">Ngữ cảnh giáo trình:</span>
            <span>{status.learner_context.curriculum_title}</span>
            <span>· Tiến độ: {status.learner_context.lessons_completed}/{status.learner_context.lessons_total} bài</span>
            {(status.recent_mistakes_count ?? 0) > 0 && (
              <span>· {status.recent_mistakes_count} lỗi gần đây đang được theo dõi</span>
            )}
          </div>
        )}
      </Card>

      {!status.provider_status.available && (
        <div role="alert" className="rounded-xl border border-amber-400 bg-amber-500/10 p-3 text-sm text-amber-900 dark:text-amber-200">
          AI Provider hiện tạm thời không khả dụng. Bạn vẫn có thể xem lại lịch sử hội thoại và học trên Thư viện Giáo trình.
        </div>
      )}

      {/* Main Grid: Sidebar History + Chat Workspace */}
      <div className="grid gap-4 lg:grid-cols-[260px_1fr]">
        {/* History Sidebar */}
        <div className="h-fit">
          <Card>
            <div className="mb-3 flex items-center justify-between gap-2">
              <h2 className="text-sm font-bold uppercase tracking-wide text-muted">Lịch sử ({conversations.length})</h2>
              <Button variant="ghost" onClick={() => startNewConversation(mode, mode === 'conversation' ? topic : '')}>
                + Mới
              </Button>
            </div>
            {conversations.length === 0 ? (
              <p className="text-xs text-muted">Chưa có cuộc trò chuyện nào. Hãy chọn chế độ và bắt đầu hỏi AI Tutor!</p>
            ) : (
              <div className="grid max-h-[460px] gap-2 overflow-y-auto pr-1">
                {conversations.map(c => (
                  <div
                    key={c.id}
                    className={`flex items-start justify-between gap-2 rounded-xl border p-2.5 text-left text-xs transition ${
                      active?.id === c.id ? 'border-brand bg-brand/10' : 'border-line bg-bg/40 hover:border-brand/50'
                    }`}
                  >
                    <button type="button" onClick={() => openConversation(c.id)} className="flex-1 text-left">
                      <span className="inline-block rounded bg-surface px-1.5 py-0.5 text-[10px] font-semibold uppercase text-brand">
                        {(c.language_code || 'en').toUpperCase()} · {c.level_code || c.cefr_level}
                      </span>
                      <p className="mt-1 line-clamp-2 font-medium text-ink">{c.title}</p>
                    </button>
                    <button
                      type="button"
                      aria-label="Xóa cuộc trò chuyện"
                      onClick={() => deleteConversation(c.id)}
                      className="rounded px-1.5 py-0.5 text-muted hover:text-red-600"
                    >
                      ✕
                    </button>
                  </div>
                ))}
              </div>
            )}
          </Card>
        </div>

        {/* Chat Area */}
        <Card>
          <div className="flex min-h-[500px] flex-col justify-between gap-4">
          <div className="grid gap-3 overflow-y-auto pr-1" style={{ maxHeight: '460px' }}>
            {loadingConv ? (
              <Loading />
            ) : !active || active.messages.length === 0 ? (
              <div className="grid gap-3 py-4">
                <EmptyState
                  title={`Bắt đầu học ${selectedLangObj?.name || languageCode.toUpperCase()} (${levelCode})`}
                  hint="Chọn 1 gợi ý nhanh bên dưới hoặc nhập câu hỏi của bạn. AI sẽ giải thích bằng tiếng Việt và giữ đúng ngôn ngữ mục tiêu."
                />
                <div className="flex flex-wrap gap-2">
                  {starters.map(s => (
                    <button
                      key={s}
                      type="button"
                      onClick={() => submitMessage(s)}
                      disabled={sending || quotaExhausted}
                      className="rounded-xl border border-line bg-bg/40 px-3 py-2 text-left text-xs transition hover:border-brand"
                    >
                      {s}
                    </button>
                  ))}
                </div>
              </div>
            ) : (
              active.messages.map(m => (
                <div
                  key={m.id}
                  className={`max-w-[90%] rounded-2xl px-4 py-3 text-sm leading-relaxed ${
                    m.role === 'user'
                      ? 'ml-auto bg-brand text-on-brand'
                      : 'mr-auto border border-line bg-bg/60 text-ink'
                  }`}
                >
                  <div className="whitespace-pre-wrap">{m.content}</div>
                  <div className="mt-2 flex flex-wrap items-center justify-between gap-2 text-[11px] opacity-75">
                    <span>{formatTime(m.created_at)}{m.provider ? ` · ${m.provider}` : ''}</span>
                    {m.role === 'assistant' && ttsSupported && (
                      <button
                        type="button"
                        onClick={() => playTts(m.id, m.content)}
                        className="rounded border border-line px-2 py-0.5 text-[11px] font-medium hover:border-brand"
                      >
                        {speakingMsgId === m.id ? '⏹ Dừng đọc' : '🔊 Nghe (TTS)'}
                      </button>
                    )}
                  </div>
                </div>
              ))
            )}
            {sending && <p className="text-xs text-muted">AI Tutor đang suy nghĩ và kiểm tra ngữ cảnh giáo trình…</p>}
            <div ref={bottomRef} />
          </div>

          {/* Alerts */}
          {fallbackNotice && (
            <p className="text-xs text-amber-700 dark:text-amber-300">Đang dùng AI Provider dự phòng (fallback) để đảm bảo ổn định.</p>
          )}
          {speakingDisclaimer && (
            <p className="rounded-xl bg-bg/50 px-3 py-2 text-xs text-muted">ℹ️ {speakingDisclaimer}</p>
          )}
          {ttsError && <p role="alert" className="text-xs text-red-600">{ttsError}</p>}
          {micError && <p role="alert" className="text-xs text-amber-700 dark:text-amber-300">{micError}</p>}
          {sendError && (
            <div role="alert" className="flex flex-wrap items-center justify-between gap-2 rounded-xl border border-red-400 bg-red-500/10 p-3 text-xs text-red-700 dark:text-red-300">
              <span>{sendError}</span>
              {lastRetry && <Button variant="ghost" onClick={lastRetry}>Thử lại</Button>}
            </div>
          )}

          {/* Input Composer */}
          <form onSubmit={handleFormSubmit} className="grid gap-2 border-t border-line pt-3">
            {mode === 'vocabulary' && (
              <Input
                label="Từ vựng muốn luyện (tùy chọn)"
                value={vocabWord}
                onChange={e => setVocabWord(e.target.value)}
                placeholder={`Nhập từ vựng ${selectedLangObj?.name || ''} muốn luyện (để trống để AI chọn theo giáo trình)…`}
              />
            )}
            <div className="flex flex-wrap items-end gap-2">
              <div className="min-w-[220px] flex-1">
                <Input
                  label="Tin nhắn gửi AI Tutor"
                  value={input}
                  onChange={e => setInput(e.target.value)}
                  disabled={sending || quotaExhausted}
                  placeholder={
                    quotaExhausted
                      ? 'Bạn đã dùng hết hạn mức AI Tutor hôm nay.'
                      : `Nhập câu hỏi hoặc câu trả lời (${selectedLangObj?.name || languageCode} · ${levelCode})…`
                  }
                />
              </div>
              {sttSupported && (
                <Button
                  type="button"
                  variant={recording ? 'primary' : 'ghost'}
                  disabled={sending || quotaExhausted}
                  onClick={toggleMic}
                >
                  {recording ? '🎙 Đang nghe…' : '🎙 Nói'}
                </Button>
              )}
              <Button type="submit" disabled={sending || quotaExhausted || (!input.trim() && mode !== 'vocabulary')}>
                {sending ? 'Đang gửi…' : 'Gửi'}
              </Button>
              {input.trim() && (
                <Button type="button" variant="ghost" disabled={sending || quotaExhausted} onClick={submitSpeakingFeedback}>
                  Nhận xét nói
                </Button>
              )}
            </div>
            <p className="text-[11px] text-muted">
              {ttsSupported ? 'Âm thanh dùng giọng đọc TTS trình duyệt (không phải thu âm phòng thu). ' : ''}
              {sttSupported
                ? 'Nút 🎙 dùng Speech Recognition trình duyệt và chấm ngữ pháp/từ vựng từ văn bản (không chấm phát âm âm học).'
                : 'Trình duyệt không hỗ trợ Speech Recognition — hãy nhập văn bản trực tiếp.'}
            </p>
          </form>
          </div>
        </Card>
      </div>
    </div>
  )
}
