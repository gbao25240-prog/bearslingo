import { useCallback, useEffect, useRef, useState, type FormEvent } from 'react'
import { Button, Card, EmptyState, Input, Loading } from '../components/ui'
import { api } from '../services/api'
import type {
  AiConversation,
  AiConversationDetail,
  AiMessage,
  AiTurnResponse,
  AiTutorStatus,
  TutorMode,
} from '../types/aiTutor'

const MODE_LABELS: Record<TutorMode, string> = {
  chat: 'Chat Tutor',
  learning: 'Chế độ Học',
  conversation: 'Hội thoại A1',
  writing: 'Sửa viết',
  vocabulary: 'Từ vựng A1',
}

const CHAT_STARTERS: Record<TutorMode, string[]> = {
  chat: [
    'Phân biệt am, is, are ở trình độ A1 giúp mình với.',
    'Cách dùng a và an kèm ví dụ đơn giản.',
    'Làm sao giới thiệu gia đình bằng tiếng Anh A1?',
  ],
  learning: [
    'Giải thích bài ngữ pháp Động từ to be ở hiện tại và cho 1 bài tập ngắn.',
    'Dạy mình cách đặt câu phủ định và câu hỏi ở trình độ A1.',
  ],
  conversation: [
    'Hello! Let us start a short A1 conversation.',
    'Hi! My name is Linh. Nice to meet you.',
  ],
  writing: [
    'She am my mother and we eats rice every day.',
    'I have one brother. He are a student at school.',
  ],
  vocabulary: [
    'Giải thích từ mother và cho 1 câu luyện tập A1.',
    'Ôn tập các từ vựng A1 đến hạn của tôi.',
  ],
}

const ACTIVE_CONV_KEY = 'bearlingo_ai_active_conv'
const formatTime = (iso: string) =>
  new Date(iso).toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })

export default function AiTutor() {
  const [status, setStatus] = useState<AiTutorStatus>()
  const [conversations, setConversations] = useState<AiConversation[]>([])
  const [active, setActive] = useState<AiConversationDetail | null>(null)
  const [mode, setMode] = useState<TutorMode>('chat')
  const [topic, setTopic] = useState('introductions')
  const [input, setInput] = useState('')
  const [vocabWord, setVocabWord] = useState('')
  const [loadingPage, setLoadingPage] = useState(true)
  const [loadingConv, setLoadingConv] = useState(false)
  const [sending, setSending] = useState(false)
  const [error, setError] = useState('')
  const [sendError, setSendError] = useState('')
  const [lastRetry, setLastRetry] = useState<(() => void) | null>(null)
  const [fallbackNotice, setFallbackNotice] = useState(false)
  const bottomRef = useRef<HTMLDivElement>(null)

  const refreshStatus = useCallback(() => {
    api<AiTutorStatus>('/ai-tutor/status').then(setStatus).catch(() => {})
  }, [])

  const loadOverview = useCallback(async () => {
    setError('')
    try {
      const [st, list] = await Promise.all([
        api<AiTutorStatus>('/ai-tutor/status'),
        api<AiConversation[]>('/ai-tutor/conversations'),
      ])
      setStatus(st)
      setConversations(list)
      const savedId = Number(sessionStorage.getItem(ACTIVE_CONV_KEY) || 0)
      if (savedId && list.some(c => c.id === savedId)) {
        const detail = await api<AiConversationDetail>(`/ai-tutor/conversations/${savedId}`)
        setActive(detail)
        setMode(detail.mode)
        if (detail.topic) setTopic(detail.topic)
      }
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setLoadingPage(false)
    }
  }, [])

  useEffect(() => {
    loadOverview()
  }, [loadOverview])

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [active?.messages.length, sending])

  const openConversation = async (id: number) => {
    setLoadingConv(true)
    setSendError('')
    setLastRetry(null)
    setFallbackNotice(false)
    try {
      const detail = await api<AiConversationDetail>(`/ai-tutor/conversations/${id}`)
      setActive(detail)
      setMode(detail.mode)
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
    setMode(targetMode)
    if (targetMode === 'conversation' && targetTopic) setTopic(targetTopic)
    try {
      const created = await api<AiConversation>('/ai-tutor/conversations', 'POST', {
        mode: targetMode,
        topic: targetMode === 'conversation' ? targetTopic || topic : targetTopic,
        cefr_level: 'A1',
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
      if (mode === 'writing') {
        const res = await api<AiTurnResponse>('/ai-tutor/writing/check', 'POST', {
          text,
          conversation_id: active?.mode === 'writing' ? active.id : null,
        })
        applyTurnResult(res)
        setInput('')
        return
      }

      let convId = active && active.mode === mode ? active.id : null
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

  const submitVocabularyPractice = async (wordOverride?: string) => {
    if (sending) return
    const chosenWord = (wordOverride ?? vocabWord).trim()
    const promptCopy = input.trim()
    setSending(true)
    setSendError('')
    setLastRetry(null)
    try {
      const res = await api<AiTurnResponse>('/ai-tutor/vocabulary/practice', 'POST', {
        word: chosenWord,
        prompt: promptCopy,
        conversation_id: active?.mode === 'vocabulary' ? active.id : null,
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

  const providerAvailable = status.provider_status.available
  const limitReached = status.usage.remaining_today <= 0
  const usagePct = Math.min(
    100,
    Math.round((status.usage.used_today / Math.max(1, status.usage.daily_limit)) * 100),
  )

  return (
    <div className="grid max-w-6xl gap-5">
      {/* Header */}
      <header className="flex flex-wrap items-end justify-between gap-4">
        <div className="grid gap-1">
          <div className="flex flex-wrap items-center gap-2">
            <h1 className="text-3xl">AI Tutor</h1>
            <span className="rounded-full bg-brand px-3 py-0.5 text-xs font-semibold text-on-brand">
              English {status.cefr_scope}
            </span>
          </div>
          <p className="text-sm text-muted">
            Gia sư AI hỗ trợ học tiếng Anh A1 — sử dụng dữ liệu học thật của bạn và tách biệt rõ bài tập AI tạo thêm.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-3 rounded-2xl border border-line bg-surface px-4 py-2.5 text-sm">
          <div>
            <span className="text-muted">Lượt hôm nay: </span>
            <strong className="font-mono tabular-nums">
              {status.usage.used_today}/{status.usage.daily_limit}
            </strong>
            <div className="mt-1 h-1.5 w-32 rounded-full bg-line">
              <div
                className={`h-1.5 rounded-full ${limitReached ? 'bg-honey' : 'bg-brand'}`}
                style={{ width: `${usagePct}%` }}
              />
            </div>
          </div>
          <span
            className={`rounded-full px-2.5 py-1 text-xs font-semibold ${
              providerAvailable ? 'bg-bg text-brand' : 'bg-honey text-[#0f1d33]'
            }`}
          >
            {providerAvailable ? 'AI sẵn sàng' : 'AI chưa sẵn sàng'}
          </span>
        </div>
      </header>

      {/* Provider Unavailable / Usage Limit Notices */}
      {!providerAvailable && (
        <div role="status" className="rounded-2xl border border-honey bg-surface p-4 text-sm">
          <p className="font-semibold">Dịch vụ AI Tutor hiện tạm thời không khả dụng</p>
          <p className="mt-1 text-muted">
            Máy chủ chưa cấu hình khóa API (Gemini / Groq) hoặc tất cả nhà cung cấp đang tạm nghỉ do giới hạn tốc độ. Bạn vẫn có thể xem lại lịch sử trò chuyện cũ và tiếp tục học tại mục Học tập / Kỹ năng.
          </p>
        </div>
      )}

      {limitReached && (
        <div role="status" className="rounded-2xl border border-honey bg-surface p-4 text-sm">
          <p className="font-semibold">Bạn đã đạt hạn mức {status.usage.daily_limit} lượt AI Tutor hôm nay</p>
          <p className="mt-1 text-muted">Hạn mức sẽ tự đặt lại vào ngày mai (UTC). Bạn vẫn có thể đọc lại lịch sử trò chuyện.</p>
        </div>
      )}

      {/* Mode Switcher */}
      <nav aria-label="Chế độ AI Tutor" className="flex flex-wrap gap-2">
        {status.modes.map(m => (
          <Button
            key={m.id}
            variant={mode === m.id ? 'primary' : 'ghost'}
            onClick={() => {
              setMode(m.id)
              if (active && active.mode !== m.id) setActive(null)
              setSendError('')
            }}
          >
            {MODE_LABELS[m.id]}
          </Button>
        ))}
      </nav>

      {/* Main Split Workspace */}
      <div className="grid gap-5 lg:grid-cols-[17rem_1fr]">
        {/* Sidebar: Conversation History & Real A1 Learner Context */}
        <aside className="grid content-start gap-4">
          <Card>
            <div className="grid gap-3">
              <div className="flex items-center justify-between gap-2">
                <h2 className="text-lg">Lịch sử trò chuyện</h2>
                <Button variant="ghost" className="px-3 text-sm" onClick={() => startNewConversation(mode)}>
                  + Mới
                </Button>
              </div>
              {conversations.length === 0 ? (
                <p className="text-sm text-muted">Chưa có cuộc trò chuyện nào. Hãy gửi tin nhắn đầu tiên!</p>
              ) : (
                <ul className="grid max-h-72 gap-1.5 overflow-y-auto">
                  {conversations.map(c => (
                    <li
                      key={c.id}
                      className={`flex items-center justify-between gap-1 rounded-xl border px-2.5 py-1.5 text-sm ${
                        active?.id === c.id ? 'border-brand bg-bg font-semibold' : 'border-line'
                      }`}
                    >
                      <button
                        type="button"
                        className="min-h-11 flex-1 truncate text-left"
                        onClick={() => openConversation(c.id)}
                      >
                        <span className="block truncate">{c.title}</span>
                        <span className="text-xs font-normal text-muted">{MODE_LABELS[c.mode]}</span>
                      </button>
                      <button
                        type="button"
                        aria-label={`Xóa ${c.title}`}
                        className="min-h-11 px-2 text-xs text-muted hover:text-red-600"
                        onClick={() => deleteConversation(c.id)}
                      >
                        ✕
                      </button>
                    </li>
                  ))}
                </ul>
              )}
            </div>
          </Card>

          <Card>
            <div className="grid gap-2 text-sm">
              <h2 className="text-lg">Tiến độ A1 của bạn</h2>
              <p className="text-muted">
                Bài học A1:{' '}
                <strong className="font-mono text-ink">
                  {status.learner_context.lessons_completed}/{status.learner_context.lessons_total}
                </strong>
              </p>
              {status.learner_context.placement_level && (
                <p className="text-muted">
                  Xếp lớp gần nhất: <strong className="text-ink">{status.learner_context.placement_level}</strong>
                </p>
              )}
              {status.learner_context.weak_skills.length > 0 && (
                <p className="text-muted">
                  Kỹ năng cần luyện: <strong className="text-ink">{status.learner_context.weak_skills.join(', ')}</strong>
                </p>
              )}
              {status.learner_context.due_words.length > 0 && (
                <p className="text-muted">
                  Từ đến hạn ôn: <strong className="text-ink">{status.learner_context.due_words.join(', ')}</strong>
                </p>
              )}
            </div>
          </Card>
        </aside>

        {/* Active Chat / Mode Panel */}
        <section className="grid content-start gap-4">
          {/* Mode-Specific Controls */}
          {mode === 'conversation' && (
            <Card>
              <div className="grid gap-2">
                <h2 className="text-lg">Chọn tình huống giao tiếp A1</h2>
                <div className="flex flex-wrap gap-2">
                  {status.conversation_topics.map(t => (
                    <button
                      key={t.id}
                      type="button"
                      aria-pressed={topic === t.id}
                      onClick={() => {
                        setTopic(t.id)
                        startNewConversation('conversation', t.id)
                      }}
                      className="min-h-11 rounded-full border border-line px-3 text-sm aria-pressed:border-brand aria-pressed:bg-brand aria-pressed:text-on-brand"
                    >
                      {t.label}
                    </button>
                  ))}
                </div>
              </div>
            </Card>
          )}

          {mode === 'vocabulary' && (
            <Card>
              <div className="grid gap-3">
                <h2 className="text-lg">Luyện từ vựng A1 chính thức</h2>
                <div className="flex flex-wrap gap-2">
                  {status.learner_context.official_a1_words.map(w => (
                    <button
                      key={w.word}
                      type="button"
                      disabled={sending || limitReached}
                      onClick={() => submitVocabularyPractice(w.word)}
                      className="min-h-11 rounded-xl border border-line bg-bg px-3 text-sm hover:border-brand disabled:opacity-50"
                    >
                      <strong>{w.word}</strong> <span className="text-muted">({w.meaning})</span>
                    </button>
                  ))}
                </div>
                <div className="flex flex-wrap items-end gap-2">
                  <div className="min-w-48 flex-1">
                    <Input
                      label="Hoặc nhập từ tiếng Anh muốn hỏi"
                      value={vocabWord}
                      maxLength={80}
                      placeholder="VD: teacher, breakfast…"
                      onChange={e => setVocabWord(e.target.value)}
                    />
                  </div>
                  <Button disabled={sending || limitReached} onClick={() => submitVocabularyPractice()}>
                    Luyện từ này
                  </Button>
                </div>
              </div>
            </Card>
          )}

          {/* Conversation Thread */}
          <Card>
            <div className="grid gap-4">
              <div className="flex flex-wrap items-center justify-between gap-2 border-b border-line pb-3">
                <div>
                  <h2 className="text-xl">{active ? active.title : MODE_LABELS[mode]}</h2>
                  <p className="text-xs text-muted">
                    {status.modes.find(m => m.id === mode)?.description}
                  </p>
                </div>
                {fallbackNotice && (
                  <span className="rounded-full bg-honey px-2.5 py-1 text-xs font-semibold text-[#0f1d33]">
                    Đang dùng nhà cung cấp dự phòng (Groq)
                  </span>
                )}
              </div>

              {loadingConv ? (
                <Loading />
              ) : !active || active.messages.length === 0 ? (
                <div className="grid gap-3 py-2">
                  <EmptyState
                    title={`Bắt đầu ${MODE_LABELS[mode]}`}
                    hint="Chọn một gợi ý nhanh bên dưới hoặc nhập câu hỏi của bạn (tiếng Việt hoặc tiếng Anh)."
                  />
                  <div className="flex flex-wrap gap-2">
                    {CHAT_STARTERS[mode].map(sample => (
                      <button
                        key={sample}
                        type="button"
                        disabled={sending || limitReached}
                        onClick={() => submitMessage(sample)}
                        className="min-h-11 rounded-xl border border-line bg-bg px-3 py-2 text-left text-sm hover:border-brand disabled:opacity-50"
                      >
                        {sample}
                      </button>
                    ))}
                  </div>
                </div>
              ) : (
                <ol className="grid max-h-[28rem] gap-3 overflow-y-auto pr-1">
                  {active.messages.map(m => (
                    <li
                      key={m.id}
                      className={`grid gap-1 rounded-2xl p-3.5 text-sm leading-relaxed whitespace-pre-wrap ${
                        m.role === 'user'
                          ? 'ml-8 bg-brand text-on-brand'
                          : 'mr-8 border border-line bg-bg text-ink'
                      }`}
                    >
                      <div className="flex items-center justify-between gap-2 text-xs opacity-80">
                        <span className="font-semibold">{m.role === 'user' ? 'Bạn' : 'BEARLINGO AI Tutor'}</span>
                        <span className="font-mono tabular-nums">
                          {m.provider ? `${m.provider} · ` : ''}{formatTime(m.created_at)}
                        </span>
                      </div>
                      <p>{m.content}</p>
                    </li>
                  ))}
                  {sending && (
                    <li role="status" className="mr-8 rounded-2xl border border-line bg-bg p-3.5 text-sm text-muted animate-pulse">
                      AI Tutor đang soạn phản hồi A1…
                    </li>
                  )}
                  <div ref={bottomRef} />
                </ol>
              )}

              {sendError && (
                <div role="alert" className="flex flex-wrap items-center justify-between gap-2 rounded-xl border border-red-300 bg-bg p-3 text-sm text-red-700">
                  <span>{sendError}</span>
                  {lastRetry && (
                    <Button variant="ghost" onClick={() => lastRetry()}>
                      Thử lại
                    </Button>
                  )}
                </div>
              )}

              {/* Composer */}
              <form onSubmit={handleFormSubmit} className="grid gap-2">
                <label className="grid gap-1 text-sm font-medium">
                  {mode === 'writing'
                    ? 'Nhập câu hoặc đoạn văn tiếng Anh cần sửa (tối đa 1500 ký tự)'
                    : 'Tin nhắn của bạn'}
                  <textarea
                    rows={mode === 'writing' ? 4 : 2}
                    maxLength={1500}
                    value={input}
                    disabled={sending || limitReached}
                    onChange={e => setInput(e.target.value)}
                    placeholder={
                      mode === 'writing'
                        ? 'Ví dụ: My mother are a teacher. We eats rice for lunch.'
                        : 'Nhập câu hỏi bằng tiếng Việt hoặc tiếng Anh A1…'
                    }
                    className="rounded-xl border border-line bg-surface p-3 text-base font-normal disabled:opacity-60"
                  />
                </label>
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <span className="text-xs text-muted tabular-nums">{input.length}/1500 ký tự</span>
                  <Button type="submit" disabled={sending || limitReached || (!input.trim() && !vocabWord.trim())}>
                    {sending ? 'Đang gửi…' : mode === 'writing' ? 'Kiểm tra & Sửa bài' : 'Gửi'}
                  </Button>
                </div>
              </form>
            </div>
          </Card>
        </section>
      </div>
    </div>
  )
}
