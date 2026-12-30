import { useCallback, useEffect, useRef, useState, type FormEvent } from 'react'
import { Link } from 'react-router-dom'
import { Button, Card, EmptyState, Input, Loading } from '../components/ui'
import {
  LEARNING_STATUS_META,
  LanguageMetaBadges,
  ROLE_LABELS,
  VocabularyFlashcards,
  formatNextReview,
  speakVocabulary,
} from '../components/VocabularyFlashcards'
import { api } from '../services/api'
import type { CurriculumLanguage, ProficiencyLevelItem } from '../types/curriculum'
import type { Choice } from '../types/learning'
import type { Grammar, Result, StudyData } from '../types/study'
import type {
  DueVocabularyResponse,
  UserVocabularyStatesResponse,
  VocabLearningStatus,
  VocabularyEntryItem,
  VocabularyListResponse,
  VocabularyUserState,
} from '../types/vocabulary'

const TABS = [
  { id: 'srs', label: 'Ôn tập SRS' },
  { id: 'bank', label: 'Kho từ vựng' },
  { id: 'favorites', label: 'Yêu thích & Tiến độ' },
  { id: 'grammar', label: 'Ngữ pháp nhanh' },
] as const

type StudyTab = (typeof TABS)[number]['id']

const FIELD = 'min-h-11 w-full min-w-0 rounded-xl border border-line bg-surface px-3 text-base text-ink'

function LegacyGrammarQuiz({ g, lang, done }: { g: Grammar; lang: string; done: () => void }) {
  const [given, setGiven] = useState<string[]>(() => g.questions.map(() => ''))
  const [result, setResult] = useState<Result>()
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)
  const set = (i: number, v: string) => setGiven(a => a.map((x, n) => (n === i ? v : x)))

  const submit = async (e: FormEvent) => {
    e.preventDefault()
    setBusy(true)
    setError('')
    try {
      setResult(await api<Result>(`/study/${lang}/quiz`, 'POST', { answers: given }))
      done()
    } catch (x) {
      setError((x as Error).message)
    } finally {
      setBusy(false)
    }
  }

  return (
    <form onSubmit={submit} className="grid gap-5">
      {g.questions.map((q, i) => (
        <fieldset key={i} className="grid gap-2" disabled={!!result}>
          <legend className="mb-2 font-semibold">
            {i + 1}. {q.prompt}
          </legend>
          {q.type === 'choice' &&
            q.options.map(o => (
              <label key={o} className="flex min-h-11 items-center gap-2">
                <input
                  type="radio"
                  name={`q${i}`}
                  required
                  checked={given[i] === o}
                  onChange={() => set(i, o)}
                />
                {o}
              </label>
            ))}
          {(q.type === 'fill' || q.type === 'translate') && (
            <Input label="Câu trả lời" required value={given[i]} onChange={e => set(i, e.target.value)} />
          )}
          {q.type === 'order' && (
            <>
              <div className="flex flex-wrap gap-2">
                {q.options.map(o => (
                  <Button
                    key={o}
                    variant="ghost"
                    disabled={given[i].split(' ').includes(o)}
                    onClick={() => set(i, `${given[i]} ${o}`.trim())}
                  >
                    {o}
                  </Button>
                ))}
              </div>
              <p>{given[i] || 'Bấm các từ theo đúng thứ tự.'}</p>
              {given[i] && (
                <button type="button" className="justify-self-start underline" onClick={() => set(i, '')}>
                  Xếp lại
                </button>
              )}
            </>
          )}
          {q.type === 'match' &&
            q.options.map((left, n) => (
              <label key={left} className="flex items-center justify-between gap-3">
                {left}
                <select
                  className={FIELD}
                  required
                  value={given[i].split('|')[n] ?? ''}
                  onChange={e => {
                    const parts = q.options.map((_, k) => given[i].split('|')[k] ?? '')
                    parts[n] = e.target.value
                    set(i, parts.join('|'))
                  }}
                >
                  <option value="">Chọn nghĩa</option>
                  {q.targets?.map(t => (
                    <option key={t}>{t}</option>
                  ))}
                </select>
              </label>
            ))}
          {result && (
            <p className={result.results[i].correct ? 'text-brand' : 'text-red-600'}>
              {result.results[i].correct
                ? 'Đúng.'
                : `Sai. Đáp án: ${result.results[i].answer.split('|').join(', ')}.`}{' '}
              {result.results[i].why}
            </p>
          )}
        </fieldset>
      ))}
      {error && (
        <p role="alert" className="text-red-600">
          {error}
        </p>
      )}
      {result ? (
        <>
          <p role="status" className="text-lg font-semibold">
            Điểm: {result.score}/{result.total}
          </p>
          <Button
            onClick={() => {
              setResult(undefined)
              setGiven(g.questions.map(() => ''))
            }}
          >
            Làm lại
          </Button>
        </>
      ) : (
        <Button type="submit" disabled={busy || g.questions.some((_, i) => !given[i])}>
          {busy ? 'Đang chấm…' : 'Nộp bài'}
        </Button>
      )}
    </form>
  )
}

export default function Study() {
  const [tab, setTab] = useState<StudyTab>('srs')
  const [languages, setLanguages] = useState<CurriculumLanguage[]>([])
  const [levels, setLevels] = useState<ProficiencyLevelItem[]>([])
  const [selectedLang, setSelectedLang] = useState<string>('')
  const [selectedLevel, setSelectedLevel] = useState<string>('')
  const [statusFilter, setStatusFilter] = useState<'' | VocabLearningStatus>('')
  const [favoriteOnly, setFavoriteOnly] = useState(false)
  const [search, setSearch] = useState('')
  const [debouncedSearch, setDebouncedSearch] = useState('')
  const [page, setPage] = useState(1)
  const reqSeqRef = useRef(0)

  const [dueData, setDueData] = useState<DueVocabularyResponse | null>(null)
  const [bankData, setBankData] = useState<VocabularyListResponse | null>(null)
  const [statesData, setStatesData] = useState<UserVocabularyStatesResponse | null>(null)
  const [summary, setSummary] = useState<UserVocabularyStatesResponse['summary'] | null>(null)
  const [detailItem, setDetailItem] = useState<VocabularyEntryItem | null>(null)
  const [detailLoading, setDetailLoading] = useState(false)
  const [loading, setLoading] = useState(true)
  const [busyActionId, setBusyActionId] = useState<number | null>(null)
  const [error, setError] = useState('')

  useEffect(() => {
    const timer = window.setTimeout(() => setDebouncedSearch(search), 250)
    return () => window.clearTimeout(timer)
  }, [search])

  useEffect(() => {
    if (!detailItem && !detailLoading) return
    const onKeyDown = (ev: KeyboardEvent) => {
      if (ev.key === 'Escape') setDetailItem(null)
    }
    window.addEventListener('keydown', onKeyDown)
    return () => window.removeEventListener('keydown', onKeyDown)
  }, [detailItem, detailLoading])

  // Legacy grammar tab state
  const [enrolledChoices, setEnrolledChoices] = useState<Choice[]>([])
  const [legacyLang, setLegacyLang] = useState('')
  const [legacyStudy, setLegacyStudy] = useState<StudyData | null>(null)

  // Initial load: all 7 canonical languages + enrolled legacy choices
  useEffect(() => {
    let active = true
    Promise.all([
      api<CurriculumLanguage[]>('/curriculum/languages'),
      api<Choice[]>('/learning').catch(() => [] as Choice[]),
    ])
      .then(([langs, choices]) => {
        if (!active) return
        setLanguages(langs)
        setEnrolledChoices(choices)
        if (choices.length > 0) {
          setLegacyLang(choices[0].language)
        }
      })
      .catch(e => {
        if (active) setError((e as Error).message)
      })
    return () => {
      active = false
    }
  }, [])

  // Load levels dynamically whenever a specific language is selected
  useEffect(() => {
    if (!selectedLang) {
      setLevels([])
      setSelectedLevel('')
      return
    }
    let active = true
    api<{ levels: ProficiencyLevelItem[] }>(`/curriculum/languages/${selectedLang}/levels`)
      .then(res => {
        if (active) setLevels(res.levels || [])
      })
      .catch(() => {
        if (active) setLevels([])
      })
    return () => {
      active = false
    }
  }, [selectedLang])

  const refreshSummary = useCallback(async () => {
    try {
      const qs = new URLSearchParams({ page: '1', page_size: '1' })
      if (selectedLang) qs.set('language', selectedLang)
      if (selectedLevel) qs.set('level_code', selectedLevel)
      const res = await api<UserVocabularyStatesResponse>(`/vocabulary/states?${qs.toString()}`)
      setSummary(res.summary)
      setDueData(prev => (prev ? { ...prev, total_due: res.summary.due } : prev))
    } catch {
      // Keep existing summary silently if background refresh fails
    }
  }, [selectedLang, selectedLevel])

  const loadDue = useCallback(async () => {
    const seq = ++reqSeqRef.current
    setLoading(true)
    setError('')
    try {
      const dueQs = new URLSearchParams({ limit: '30' })
      const stQs = new URLSearchParams({ page: '1', page_size: '5' })
      if (selectedLang) {
        dueQs.set('language', selectedLang)
        stQs.set('language', selectedLang)
      }
      if (selectedLevel) {
        dueQs.set('level_code', selectedLevel)
        stQs.set('level_code', selectedLevel)
      }
      const [dueRes, stateRes] = await Promise.all([
        api<DueVocabularyResponse>(`/vocabulary/due?${dueQs.toString()}`),
        api<UserVocabularyStatesResponse>(`/vocabulary/states?${stQs.toString()}`),
      ])
      if (seq !== reqSeqRef.current) return
      setDueData(dueRes)
      setStatesData(stateRes)
      setSummary(stateRes.summary)
    } catch (e) {
      if (seq === reqSeqRef.current) setError((e as Error).message)
    } finally {
      if (seq === reqSeqRef.current) setLoading(false)
    }
  }, [selectedLang, selectedLevel])

  const loadBank = useCallback(async () => {
    const seq = ++reqSeqRef.current
    setLoading(true)
    setError('')
    try {
      const qs = new URLSearchParams({ page: String(page), page_size: '20' })
      if (selectedLang) qs.set('language', selectedLang)
      if (selectedLevel) qs.set('level_code', selectedLevel)
      if (debouncedSearch.trim()) qs.set('q', debouncedSearch.trim())
      if (statusFilter) qs.set('learning_status', statusFilter)
      if (favoriteOnly) qs.set('favorite_only', 'true')
      const res = await api<VocabularyListResponse>(`/vocabulary?${qs.toString()}`)
      if (seq !== reqSeqRef.current) return
      setBankData(res)
    } catch (e) {
      if (seq === reqSeqRef.current) setError((e as Error).message)
    } finally {
      if (seq === reqSeqRef.current) setLoading(false)
    }
  }, [page, selectedLang, selectedLevel, debouncedSearch, statusFilter, favoriteOnly])

  const loadStates = useCallback(async () => {
    const seq = ++reqSeqRef.current
    setLoading(true)
    setError('')
    try {
      const qs = new URLSearchParams({ page: String(page), page_size: '20' })
      if (selectedLang) qs.set('language', selectedLang)
      if (selectedLevel) qs.set('level_code', selectedLevel)
      if (favoriteOnly) qs.set('favorite_only', 'true')
      if (statusFilter) qs.set('learning_status', statusFilter)
      const res = await api<UserVocabularyStatesResponse>(`/vocabulary/states?${qs.toString()}`)
      if (seq !== reqSeqRef.current) return
      setStatesData(res)
      setSummary(res.summary)
      setDueData(prev => (prev ? { ...prev, total_due: res.summary.due } : prev))
    } catch (e) {
      if (seq === reqSeqRef.current) setError((e as Error).message)
    } finally {
      if (seq === reqSeqRef.current) setLoading(false)
    }
  }, [page, selectedLang, selectedLevel, favoriteOnly, statusFilter])

  const loadLegacyGrammar = useCallback(async () => {
    if (!legacyLang) {
      setLegacyStudy(null)
      setLoading(false)
      return
    }
    setLoading(true)
    setError('')
    try {
      setLegacyStudy(await api<StudyData>(`/study/${legacyLang}`))
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setLoading(false)
    }
  }, [legacyLang])

  useEffect(() => {
    if (tab === 'srs') loadDue()
    else if (tab === 'bank') {
      loadBank()
      refreshSummary()
    } else if (tab === 'favorites') loadStates()
    else loadLegacyGrammar()
  }, [tab, loadDue, loadBank, loadStates, loadLegacyGrammar, refreshSummary])

  const patchItemStateEverywhere = (vocabId: number, nextState: VocabularyUserState) => {
    setDueData(prev => {
      if (!prev) return prev
      const oldItem = prev.items.find(i => i.id === vocabId)
      const wasDue = oldItem ? oldItem.user_state.is_due : false
      const nowDue = nextState.is_due
      const dueDelta = (nowDue ? 1 : 0) - (wasDue ? 1 : 0)
      return {
        ...prev,
        total_due: Math.max(0, prev.total_due + dueDelta),
        items: prev.items.map(i => (i.id === vocabId ? { ...i, user_state: nextState } : i)),
      }
    })
    setBankData(prev =>
      prev ? { ...prev, items: prev.items.map(i => (i.id === vocabId ? { ...i, user_state: nextState } : i)) } : prev,
    )
    setStatesData(prev =>
      prev ? { ...prev, items: prev.items.map(i => (i.id === vocabId ? { ...i, user_state: nextState } : i)) } : prev,
    )
    setDetailItem(prev => (prev && prev.id === vocabId ? { ...prev, user_state: nextState } : prev))
    void refreshSummary()
  }

  const openDetail = async (vocabId: number) => {
    setDetailLoading(true)
    setError('')
    try {
      setDetailItem(await api<VocabularyEntryItem>(`/vocabulary/${vocabId}`))
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setDetailLoading(false)
    }
  }

  const toggleFavorite = async (item: VocabularyEntryItem) => {
    if (busyActionId !== null) return
    setBusyActionId(item.id)
    setError('')
    try {
      const res = await api<{ vocabulary_id: number; user_state: VocabularyUserState }>(
        `/vocabulary/${item.id}/favorite`,
        'PUT',
        { is_favorite: !item.user_state.is_favorite },
      )
      patchItemStateEverywhere(item.id, res.user_state)
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setBusyActionId(null)
    }
  }

  const updateLearningStatus = async (item: VocabularyEntryItem, learning_status: VocabLearningStatus) => {
    if (busyActionId !== null) return
    setBusyActionId(item.id)
    setError('')
    try {
      const res = await api<{ vocabulary_id: number; user_state: VocabularyUserState }>(
        `/vocabulary/${item.id}/state`,
        'PATCH',
        { learning_status },
      )
      patchItemStateEverywhere(item.id, res.user_state)
    } catch (e) {
      setError((e as Error).message)
    } finally {
      setBusyActionId(null)
    }
  }

  const dueBadgeCount = summary ? summary.due : dueData?.total_due ?? 0

  return (
    <div className="grid max-w-5xl gap-5">
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <h1 className="text-3xl font-bold">Học & Ôn tập Từ vựng</h1>
          <p className="mt-1 text-sm text-muted">
            Kho từ vựng thống nhất cho cả 7 ngôn ngữ · Đồng bộ tiến độ SRS & yêu thích với Giáo trình và AI Tutor
          </p>
        </div>
        {summary && (
          <div className="flex flex-wrap gap-2 text-xs tabular-nums">
            <span className="rounded-xl border border-line bg-surface px-3 py-1.5 font-semibold">
              Đã theo dõi: <span className="text-brand">{summary.tracked}</span>
            </span>
            <span className="rounded-xl border border-line bg-surface px-3 py-1.5 font-semibold">
              Đến hạn ôn: <span className="text-brand">{summary.due}</span>
            </span>
            <span className="rounded-xl border border-line bg-surface px-3 py-1.5 font-semibold">
              Yêu thích: <span className="text-amber-700 dark:text-amber-300">{summary.favorites}</span>
            </span>
            <span className="rounded-xl border border-line bg-surface px-3 py-1.5 font-semibold">
              Thành thạo: <span className="text-emerald-700 dark:text-emerald-300">{summary.mastered}</span>
            </span>
          </div>
        )}
      </div>

      {/* Primary tabs */}
      <div className="flex flex-wrap gap-2" role="tablist" aria-label="Chế độ học từ vựng">
        {TABS.map(t => (
          <Button
            key={t.id}
            role="tab"
            aria-selected={tab === t.id}
            variant={tab === t.id ? 'primary' : 'ghost'}
            onClick={() => {
              setTab(t.id)
              setPage(1)
              setDetailItem(null)
            }}
          >
            {t.label}
            {t.id === 'srs' && dueBadgeCount > 0 ? ` (${dueBadgeCount})` : ''}
          </Button>
        ))}
      </div>

      {/* Unified Language & Level Filters (for SRS, Bank, Favorites) */}
      {tab !== 'grammar' && (
        <Card>
          <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
            <label className="grid min-w-0 gap-1 text-xs font-medium text-muted">
              Ngôn ngữ
              <select
                aria-label="Lọc ngôn ngữ"
                className={FIELD}
                value={selectedLang}
                onChange={e => {
                  setSelectedLang(e.target.value)
                  setSelectedLevel('')
                  setPage(1)
                }}
              >
                <option value="">Tất cả 7 ngôn ngữ</option>
                {languages.map(l => (
                  <option key={l.code} value={l.code}>
                    {l.flag_emoji} {l.name} ({l.native_name})
                  </option>
                ))}
              </select>
            </label>

            <label className="grid min-w-0 gap-1 text-xs font-medium text-muted">
              Trình độ
              <select
                aria-label="Lọc trình độ"
                className={FIELD}
                value={selectedLevel}
                disabled={!selectedLang}
                onChange={e => {
                  setSelectedLevel(e.target.value)
                  setPage(1)
                }}
              >
                <option value="">{selectedLang ? 'Tất cả trình độ' : 'Chọn ngôn ngữ trước'}</option>
                {levels.map(lv => (
                  <option key={lv.id} value={lv.code}>
                    {lv.code} · {lv.framework}
                  </option>
                ))}
              </select>
            </label>

            {tab !== 'srs' && (
              <label className="grid min-w-0 gap-1 text-xs font-medium text-muted">
                Trạng thái học
                <select
                  aria-label="Lọc trạng thái học"
                  className={FIELD}
                  value={statusFilter}
                  onChange={e => {
                    setStatusFilter(e.target.value as '' | VocabLearningStatus)
                    setPage(1)
                  }}
                >
                  <option value="">Tất cả trạng thái</option>
                  <option value="new">Mới</option>
                  <option value="learning">Đang học</option>
                  <option value="reviewing">Đang ôn</option>
                  <option value="mastered">Thành thạo</option>
                </select>
              </label>
            )}

            {tab === 'bank' && (
              <div className="min-w-0">
                <Input
                  label="Tìm từ, phiên âm hoặc nghĩa"
                  type="search"
                  placeholder="VD: collaborate, 学生, à mon avis…"
                  className={FIELD}
                  value={search}
                  onChange={e => {
                    setSearch(e.target.value)
                    setPage(1)
                  }}
                />
              </div>
            )}
          </div>

          {tab !== 'srs' && (
            <div className="mt-3 flex flex-wrap items-center justify-between gap-2 border-t border-line pt-3 text-sm">
              <label className="flex min-h-11 cursor-pointer items-center gap-2">
                <input
                  type="checkbox"
                  checked={favoriteOnly}
                  onChange={e => {
                    setFavoriteOnly(e.target.checked)
                    setPage(1)
                  }}
                />
                Chỉ hiện từ đã đánh dấu yêu thích (★)
              </label>
              {(selectedLang || selectedLevel || statusFilter || favoriteOnly || search) && (
                <button
                  type="button"
                  className="text-xs font-medium text-brand underline"
                  onClick={() => {
                    setSelectedLang('')
                    setSelectedLevel('')
                    setStatusFilter('')
                    setFavoriteOnly(false)
                    setSearch('')
                    setPage(1)
                  }}
                >
                  Đặt lại bộ lọc
                </button>
              )}
            </div>
          )}
        </Card>
      )}

      {error && (
        <div role="alert" className="rounded-xl border border-red-500/30 bg-red-500/10 p-3 text-sm text-red-700 dark:text-red-300">
          {error}{' '}
          <button
            type="button"
            className="ml-2 font-semibold underline"
            onClick={() => {
              if (tab === 'srs') loadDue()
              else if (tab === 'bank') loadBank()
              else if (tab === 'favorites') loadStates()
              else loadLegacyGrammar()
            }}
          >
            Thử lại
          </button>
        </div>
      )}

      {/* TAB 1: SRS DUE REVIEW QUEUE */}
      {tab === 'srs' &&
        (loading ? (
          <Loading />
        ) : dueData && dueData.items.length > 0 ? (
          <VocabularyFlashcards
            items={dueData.items}
            title={`Hàng đợi ôn tập SRS (${dueData.total_due} từ đến hạn)`}
            defaultMode="deck"
            onStateChange={patchItemStateEverywhere}
          />
        ) : (
          <Card>
            <EmptyState
              title="Hàng đợi ôn tập đã hoàn tất"
              hint="Hiện không có từ vựng nào đến hạn SRS theo bộ lọc này. Bạn có thể mở Kho từ vựng hoặc Giáo trình để học thêm từ mới."
            />
            <div className="mt-4 flex flex-wrap gap-2">
              <Button onClick={() => setTab('bank')}>Mở Kho từ vựng</Button>
              <Link
                to="/curricula"
                className="inline-flex min-h-11 items-center justify-center rounded-xl border border-line px-4 font-semibold hover:border-brand"
              >
                Vào Giáo trình
              </Link>
            </div>
          </Card>
        ))}

      {/* TAB 2: GLOBAL VOCABULARY BANK */}
      {tab === 'bank' &&
        (loading ? (
          <Loading />
        ) : bankData && bankData.items.length > 0 ? (
          <div className="grid gap-4">
            <p className="text-sm text-muted tabular-nums">
              Tìm thấy <strong>{bankData.total}</strong> từ vựng chuẩn hóa · Trang {bankData.page}
            </p>
            <div className="grid gap-3 md:grid-cols-2">
              {bankData.items.map(item => {
                const stMeta = LEARNING_STATUS_META[item.user_state.learning_status]
                return (
                  <Card key={item.id}>
                    <div className="flex items-start justify-between gap-2">
                      <div>
                        <div className="flex flex-wrap items-center gap-2">
                          <span className="rounded-md bg-brand/10 px-2 py-0.5 text-xs font-bold uppercase text-brand">
                            {item.language_code}
                          </span>
                          <button
                            type="button"
                            onClick={() => openDetail(item.id)}
                            className="text-left text-lg font-bold text-ink hover:text-brand hover:underline"
                          >
                            {item.word}
                          </button>
                        </div>
                        <LanguageMetaBadges item={item} />
                      </div>
                      <div className="flex shrink-0 gap-1.5">
                        <button
                          type="button"
                          onClick={() => speakVocabulary(item.word, item.language_code)}
                          title="Đọc bằng Web Speech TTS của trình duyệt"
                          className="min-h-11 rounded-lg border border-line px-3 text-xs font-medium hover:border-brand"
                          aria-label={`Nghe phát âm trình duyệt (TTS) cho ${item.word}`}
                        >
                          Nghe
                        </button>
                        <button
                          type="button"
                          disabled={busyActionId === item.id}
                          aria-pressed={item.user_state.is_favorite}
                          aria-label={item.user_state.is_favorite ? `Bỏ yêu thích ${item.word}` : `Yêu thích ${item.word}`}
                          onClick={() => toggleFavorite(item)}
                          className={`min-h-11 min-w-11 rounded-lg border px-2.5 text-sm font-semibold ${
                            item.user_state.is_favorite
                              ? 'border-honey bg-honey/15 text-amber-800 dark:text-amber-200'
                              : 'border-line text-muted hover:border-brand'
                          }`}
                        >
                          {item.user_state.is_favorite ? '★' : '☆'}
                        </button>
                      </div>
                    </div>

                    <p className="mt-2 font-semibold">{item.meaning}</p>
                    {item.example_sentence && (
                      <p className="mt-1 text-sm italic text-muted">{item.example_sentence}</p>
                    )}

                    <div className="mt-3 flex flex-wrap items-center justify-between gap-2 border-t border-line pt-2.5 text-xs">
                      <span className={`rounded-full border px-2.5 py-0.5 font-semibold ${stMeta.tone}`}>
                        {stMeta.label} · {item.user_state.mastery_score}%
                      </span>
                      <div className="flex items-center gap-3">
                        <button
                          type="button"
                          onClick={() => openDetail(item.id)}
                          className="font-medium text-brand hover:underline"
                        >
                          Chi tiết & bài học →
                        </button>
                      </div>
                    </div>
                  </Card>
                )
              })}
            </div>

            <div className="flex items-center justify-between gap-2">
              <Button variant="ghost" disabled={page <= 1} onClick={() => setPage(p => Math.max(1, p - 1))}>
                ← Trang trước
              </Button>
              <span className="text-sm text-muted tabular-nums">Trang {bankData.page}</span>
              <Button variant="ghost" disabled={!bankData.has_more} onClick={() => setPage(p => p + 1)}>
                Trang sau →
              </Button>
            </div>
          </div>
        ) : (
          <EmptyState
            title="Không tìm thấy từ vựng phù hợp"
            hint="Thử bỏ bớt bộ lọc trình độ hoặc nhập từ khóa ngắn hơn (hỗ trợ tìm không dấu)."
          />
        ))}

      {/* TAB 3: FAVORITES & RECENT PROGRESS */}
      {tab === 'favorites' &&
        (loading ? (
          <Loading />
        ) : statesData && statesData.items.length > 0 ? (
          <div className="grid gap-4">
            <VocabularyFlashcards
              items={statesData.items}
              title="Từ vựng đã học gần đây & Yêu thích"
              defaultMode="grid"
              onStateChange={patchItemStateEverywhere}
            />
            <div className="flex items-center justify-between gap-2">
              <Button variant="ghost" disabled={page <= 1} onClick={() => setPage(p => Math.max(1, p - 1))}>
                ← Trang trước
              </Button>
              <span className="text-sm text-muted tabular-nums">Trang {statesData.page}</span>
              <Button variant="ghost" disabled={!statesData.has_more} onClick={() => setPage(p => p + 1)}>
                Trang sau →
              </Button>
            </div>
          </div>
        ) : (
          <EmptyState
            title="Chưa có từ vựng nào được lưu hoặc ôn tập"
            hint="Đánh dấu ★ Yêu thích hoặc chấm thẻ Flashcard trong Giáo trình / Kho từ vựng để bắt đầu theo dõi tiến độ SRS."
          />
        ))}

      {/* TAB 4: LEGACY QUICK GRAMMAR (Preserved backward compatibility) */}
      {tab === 'grammar' &&
        (enrolledChoices.length === 0 ? (
          <Card>
            <EmptyState
              title="Chưa chọn lộ trình luyện tập nhanh"
              hint="Chọn ngôn ngữ tại Trang chủ hoặc học trực tiếp trong mục Giáo trình."
            />
            <div className="mt-3 flex gap-3">
              <Link className="font-medium text-brand underline" to="/dashboard">
                Về Trang chủ
              </Link>
              <Link className="font-medium text-brand underline" to="/curricula">
                Mở Giáo trình
              </Link>
            </div>
          </Card>
        ) : (
          <div className="grid gap-4">
            <label className="grid max-w-xs gap-1 text-xs font-medium text-muted">
              Lộ trình ngữ pháp nhanh
              <select
                aria-label="Ngôn ngữ ngữ pháp nhanh"
                className={FIELD}
                value={legacyLang}
                onChange={e => setLegacyLang(e.target.value)}
              >
                {enrolledChoices.map(m => (
                  <option key={m.language} value={m.language}>
                    {m.language.toUpperCase()} · {m.level}
                  </option>
                ))}
              </select>
            </label>
            {loading ? (
              <Loading />
            ) : legacyStudy?.grammar ? (
              <Card>
                <h2 className="text-xl font-bold">
                  {legacyStudy.grammar.title}
                  {legacyStudy.grammar.completed && ' ✓'}
                </h2>
                <p className="my-2">{legacyStudy.grammar.explain}</p>
                <ul className="mb-5 list-disc pl-5 text-sm">
                  {legacyStudy.grammar.examples.map(x => (
                    <li key={x}>{x}</li>
                  ))}
                </ul>
                <LegacyGrammarQuiz key={legacyLang} g={legacyStudy.grammar} lang={legacyLang} done={loadLegacyGrammar} />
              </Card>
            ) : (
              <EmptyState
                title="Bài ngữ pháp nhanh chưa mở cho cấp độ này"
                hint="Hãy học đầy đủ ngữ pháp & bài tập của cả 41 cấp độ trong mục Giáo trình."
              />
            )}
          </div>
        ))}

      {/* VOCABULARY DETAIL MODAL OVERLAY (immediately visible in viewport) */}
      {(detailLoading || detailItem) && (
        <div
          role="dialog"
          aria-modal="true"
          aria-label={detailItem ? `Chi tiết từ vựng ${detailItem.word}` : 'Đang tải chi tiết từ vựng'}
          onClick={e => {
            if (e.target === e.currentTarget) setDetailItem(null)
          }}
          className="fixed inset-0 z-50 flex items-center justify-center bg-black/50 p-4 backdrop-blur-[1px]"
        >
          <div className="max-h-[88vh] w-full max-w-2xl overflow-y-auto rounded-2xl border border-line bg-surface p-5 shadow-xl">
            {detailLoading || !detailItem ? (
              <Loading />
            ) : (
              <div className="grid gap-4">
                <div className="flex flex-wrap items-start justify-between gap-3">
                  <div>
                    <div className="flex flex-wrap items-center gap-2">
                      <span className="rounded-md bg-brand/10 px-2 py-0.5 text-xs font-bold uppercase text-brand">
                        {detailItem.language_code}
                      </span>
                      <h2 className="text-2xl font-bold text-brand">{detailItem.word}</h2>
                    </div>
                    <LanguageMetaBadges item={detailItem} />
                  </div>
                  <div className="flex flex-wrap gap-2">
                    <Button
                      variant="ghost"
                      title="Đọc bằng Web Speech TTS của trình duyệt"
                      onClick={() => speakVocabulary(detailItem.word, detailItem.language_code)}
                    >
                      Nghe (TTS)
                    </Button>
                    <Button
                      variant="ghost"
                      disabled={busyActionId === detailItem.id}
                      onClick={() => toggleFavorite(detailItem)}
                    >
                      {detailItem.user_state.is_favorite ? '★ Đã yêu thích' : '☆ Yêu thích'}
                    </Button>
                    <Button variant="ghost" onClick={() => setDetailItem(null)}>
                      Đóng
                    </Button>
                  </div>
                </div>

                <div className="grid gap-2 text-sm">
                  <p className="text-base font-semibold">{detailItem.meaning}</p>
                  {detailItem.example_sentence && (
                    <div className="rounded-xl border border-line bg-bg/50 p-3">
                      <p className="font-medium">{detailItem.example_sentence}</p>
                      {detailItem.example_translation && (
                        <p className="mt-1 text-xs text-muted">{detailItem.example_translation}</p>
                      )}
                    </div>
                  )}
                  {detailItem.collocations.length > 0 && (
                    <div className="flex flex-wrap gap-1.5">
                      {detailItem.collocations.map(col => (
                        <span key={col} className="rounded-md bg-brand/10 px-2.5 py-1 text-xs font-medium text-brand">
                          {col}
                        </span>
                      ))}
                    </div>
                  )}
                  {detailItem.language_metadata?.context && (
                    <p className="text-xs text-muted">
                      <strong>Ngữ cảnh:</strong> {detailItem.language_metadata.context}
                    </p>
                  )}
                  {detailItem.language_metadata?.common_mistake && (
                    <p className="rounded-lg bg-amber-500/10 p-2 text-xs text-amber-800 dark:text-amber-200">
                      <strong>Lưu ý lỗi:</strong> {detailItem.language_metadata.common_mistake}
                    </p>
                  )}
                </div>

                <div className="flex flex-wrap items-center justify-between gap-3 border-t border-line pt-3 text-xs">
                  <div className="flex flex-wrap items-center gap-2">
                    <span className="font-semibold text-muted">Trạng thái:</span>
                    {(['new', 'learning', 'reviewing', 'mastered'] as VocabLearningStatus[]).map(st => (
                      <button
                        key={st}
                        type="button"
                        disabled={busyActionId === detailItem.id}
                        onClick={() => updateLearningStatus(detailItem, st)}
                        className={`min-h-11 rounded-lg border px-3 font-semibold transition ${
                          detailItem.user_state.learning_status === st
                            ? 'border-brand bg-brand text-on-brand'
                            : 'border-line bg-surface text-muted hover:border-brand'
                        }`}
                      >
                        {LEARNING_STATUS_META[st].label}
                      </button>
                    ))}
                  </div>
                  <span className="text-muted tabular-nums">
                    Đúng {detailItem.user_state.correct_count} · Sai {detailItem.user_state.incorrect_count} ·{' '}
                    {formatNextReview(detailItem.user_state.next_review_at, detailItem.user_state.review_interval_days)}
                  </span>
                </div>

                {detailItem.lessons && detailItem.lessons.length > 0 && (
                  <div className="border-t border-line pt-3">
                    <p className="mb-2 text-xs font-semibold uppercase tracking-wide text-muted">
                      Xuất hiện trong {detailItem.lessons.length} bài học giáo trình
                    </p>
                    <div className="grid gap-2 sm:grid-cols-2">
                      {detailItem.lessons.map(ls => (
                        <Link
                          key={ls.link_id}
                          to={`/curricula/lesson/${ls.lesson_id}`}
                          className="rounded-xl border border-line bg-bg/40 p-3 text-sm transition hover:border-brand"
                        >
                          <p className="font-semibold text-brand">{ls.lesson_title}</p>
                          <p className="mt-0.5 text-xs text-muted">
                            {ls.curriculum_title} ({ls.level_code}) · {ROLE_LABELS[ls.role] ?? ls.role}
                          </p>
                        </Link>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  )
}
