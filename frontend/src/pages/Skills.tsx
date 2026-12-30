import { useCallback, useEffect, useRef, useState, type FormEvent } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import { ListeningPracticeCard } from '../components/ListeningPracticeCard'
import { PronunciationPracticeCard } from '../components/PronunciationPracticeCard'
import { Button, Card, EmptyState, Input, Loading, buttonClass } from '../components/ui'
import { api } from '../services/api'
import type { CurriculumLanguage, ProficiencyLevelItem } from '../types/curriculum'
import type { Choice } from '../types/learning'
import type {
  ListeningActivityItem,
  ListeningListResponse,
  ListeningProgressSummary,
  PronunciationItemData,
  PronunciationListResponse,
} from '../types/listening'
import type { Exercise, Skills as LegacySkillsData, Task, Written } from '../types/skills'
import type { Result, StudyData } from '../types/study'

type SkillTab = 'listening' | 'pronunciation' | 'reading' | 'writing'

const TABS: { id: SkillTab; label: string }[] = [
  { id: 'listening', label: 'Nghe hiểu' },
  { id: 'pronunciation', label: 'Phát âm' },
  { id: 'reading', label: 'Đọc' },
  { id: 'writing', label: 'Viết' },
]

function LegacyQuestions({ x, path, done }: { x: Exercise; path: string; done: () => void }) {
  const [given, setGiven] = useState(() => x.questions.map(() => ''))
  const [result, setResult] = useState<Result>()
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)
  const set = (i: number, v: string) => setGiven(a => a.map((old, n) => (n === i ? v : old)))
  const submit = async (e: FormEvent) => {
    e.preventDefault()
    setBusy(true)
    setError('')
    try {
      setResult(await api<Result>(path, 'POST', { answers: given }))
      done()
    } catch (er) {
      setError((er as Error).message)
    } finally {
      setBusy(false)
    }
  }
  return (
    <form onSubmit={submit} className="mt-4 grid gap-4">
      {x.questions.map((q, i) => (
        <fieldset key={i} disabled={!!result} className="grid gap-1">
          <legend className="font-semibold">{q.prompt}</legend>
          {q.type === 'choice' ? (
            q.options.map(o => (
              <label key={o} className="flex min-h-11 items-center gap-2">
                <input type="radio" name={`${x.id}${i}`} required onChange={() => set(i, o)} />
                {o}
              </label>
            ))
          ) : (
            <Input label="Điền từ" required value={given[i]} onChange={e => set(i, e.target.value)} />
          )}
          {result && (
            <p className={result.results[i].correct ? 'text-brand' : 'text-red-600'}>
              {result.results[i].correct ? 'Đúng.' : `Đáp án: ${result.results[i].answer}.`} {result.results[i].why}
            </p>
          )}
        </fieldset>
      ))}
      {error && <p role="alert" className="text-red-600">{error}</p>}
      {result ? (
        <p role="status">Điểm: {result.score}/{result.total}</p>
      ) : (
        <Button type="submit" disabled={busy}>Nộp bài</Button>
      )}
    </form>
  )
}

function LegacyWriting({ task, lang, done }: { task: Task; lang: string; done: () => void }) {
  const [text, setText] = useState(task.draft)
  const [result, setResult] = useState<Written>()
  const [msg, setMsg] = useState('')
  const [busy, setBusy] = useState(false)
  const path = `/skills/${lang}/writing/${task.id}`
  const run = async (job: () => Promise<void>) => {
    setBusy(true)
    setMsg('')
    try {
      await job()
      done()
    } catch (e) {
      setMsg((e as Error).message)
    } finally {
      setBusy(false)
    }
  }
  return (
    <Card>
      <label className="grid gap-2 font-semibold">
        {task.kind}: {task.prompt}
        <textarea
          rows={4}
          maxLength={3000}
          value={text}
          onChange={e => {
            setText(e.target.value)
            setResult(undefined)
          }}
          className="rounded-xl border border-line bg-surface p-3 font-normal"
        />
      </label>
      <div className="mt-3 flex flex-wrap gap-2">
        <Button variant="ghost" disabled={busy || !text} onClick={() => run(async () => setMsg((await api(`${path}/draft`, 'PUT', { text })).message))}>
          Lưu nháp
        </Button>
        <Button disabled={busy || !text.trim()} onClick={() => run(async () => setResult(await api<Written>(path, 'POST', { text })))}>
          Nộp bài
        </Button>
      </div>
      {msg && <p role="status" className="mt-2 text-sm">{msg}</p>}
      {result && (
        <ul className="mt-3 grid gap-1 text-sm">
          {result.checks.map(c => (
            <li key={c.name}>{c.ok ? '✓' : '✗'} {c.name}</li>
          ))}
          <li className="text-xs text-muted">Chỉ kiểm tra tiêu chí hình thức, chưa chấm ngữ pháp hay ý nghĩa.</li>
        </ul>
      )}
    </Card>
  )
}

export default function Skills() {
  const [searchParams, setSearchParams] = useSearchParams()
  const initialTabParam = searchParams.get('tab') as SkillTab | null
  const initialLangParam = searchParams.get('lang') || ''
  const initialLevelParam = searchParams.get('level') || ''

  const [tab, setTab] = useState<SkillTab>(
    initialTabParam && TABS.some(t => t.id === initialTabParam) ? initialTabParam : 'listening'
  )
  const [languages, setLanguages] = useState<CurriculumLanguage[]>([])
  const [enrolled, setEnrolled] = useState<Choice[]>([])
  const [lang, setLang] = useState(initialLangParam)
  const [levels, setLevels] = useState<ProficiencyLevelItem[]>([])
  const [levelCode, setLevelCode] = useState(initialLevelParam)

  // Listening & Pronunciation state (Part 29)
  const [progress, setProgress] = useState<ListeningProgressSummary | null>(null)
  const [listeningItems, setListeningItems] = useState<ListeningActivityItem[]>([])
  const [selectedListeningId, setSelectedListeningId] = useState<number | null>(null)
  const [selectedListeningDetail, setSelectedListeningDetail] = useState<ListeningActivityItem | null>(null)
  const [listeningDetailLoading, setListeningDetailLoading] = useState(false)

  const [pronItems, setPronItems] = useState<PronunciationItemData[]>([])
  const [selectedPronId, setSelectedPronId] = useState<number | null>(null)
  const [engineLoading, setEngineLoading] = useState(false)
  const listRequest = useRef(0)
  const detailRequest = useRef(0)
  const progressRequest = useRef(0)

  // Legacy Reading & Writing state (preserved for backward compatibility)
  const [legacyData, setLegacyData] = useState<{ skills: LegacySkillsData | null; words: StudyData['words'] }>()
  const [legacyLoading, setLegacyLoading] = useState(false)
  const [word, setWord] = useState('')

  const [initLoading, setInitLoading] = useState(true)
  const [error, setError] = useState('')
  const [retry, setRetry] = useState(0)

  // Load 7 languages + enrolled learning choices
  useEffect(() => {
    let active = true
    setInitLoading(true)
    setError('')
    Promise.all([
      api<CurriculumLanguage[]>('/curriculum/languages'),
      api<Choice[]>('/learning').catch(() => [] as Choice[]),
    ])
      .then(([langs, mine]) => {
        if (!active) return
        setLanguages(langs)
        setEnrolled(mine)
        setLang(prev => prev || mine[0]?.language || langs[0]?.code || 'en')
      })
      .catch(e => {
        if (active) setError((e as Error).message)
      })
      .finally(() => {
        if (active) setInitLoading(false)
      })
    return () => { active = false }
  }, [retry])

  // Load levels for selected language
  useEffect(() => {
    if (!lang) return
    let active = true
    api<{ levels: ProficiencyLevelItem[] }>(`/curriculum/languages/${lang}/levels`)
      .then(res => {
        if (!active) return
        setLevels(res.levels)
        setLevelCode(prev => (prev && res.levels.some(l => l.code === prev) ? prev : ''))
      })
      .catch(() => {
        if (active) setLevels([])
      })
    return () => { active = false }
  }, [lang])

  const loadProgress = useCallback(async (targetLang: string) => {
    const request = ++progressRequest.current
    try {
      const qs = targetLang ? `?language=${encodeURIComponent(targetLang)}` : ''
      const summary = await api<ListeningProgressSummary>(`/listening/progress${qs}`)
      if (request === progressRequest.current) setProgress(summary)
    } catch {
      // Non-blocking progress bar
    }
  }, [])

  // Load Listening & Pronunciation lists when lang/level changes
  const loadEngineLists = useCallback(async (targetLang: string, targetLevel: string, silent = false) => {
    if (!targetLang) return
    const request = ++listRequest.current
    // Refresh counters after practice without unmounting the result card.
    if (!silent) setEngineLoading(true)
    setError('')
    try {
      const qs = new URLSearchParams({ language: targetLang, page_size: '50' })
      if (targetLevel) qs.set('level_code', targetLevel)

      const [lRes, pRes] = await Promise.all([
        api<ListeningListResponse>(`/listening/activities?${qs}`),
        api<PronunciationListResponse>(`/listening/pronunciation?${qs}`),
      ])
      if (request !== listRequest.current) return
      setListeningItems(lRes.items)
      setPronItems(pRes.items)
      setSelectedListeningId(prev =>
        prev && lRes.items.some(i => i.id === prev) ? prev : (lRes.items[0]?.id ?? null)
      )
      setSelectedPronId(prev =>
        prev && pRes.items.some(i => i.id === prev) ? prev : (pRes.items[0]?.id ?? null)
      )
    } catch (e) {
      if (request === listRequest.current) setError((e as Error).message)
    } finally {
      if (request === listRequest.current) setEngineLoading(false)
    }
  }, [])

  useEffect(() => {
    if (!lang) return
    void loadEngineLists(lang, levelCode)
    void loadProgress(lang)
  }, [lang, levelCode, retry, loadEngineLists, loadProgress])

  // Fetch full Listening detail (including sanitized questions & user attempts) when active listening changes
  const loadListeningDetail = useCallback(async (activityId: number | null, silent = false) => {
    const request = ++detailRequest.current
    if (!activityId) {
      setSelectedListeningDetail(null)
      setListeningDetailLoading(false)
      return
    }
    if (!silent) setListeningDetailLoading(true)
    try {
      const detail = await api<ListeningActivityItem>(`/listening/activities/${activityId}`)
      if (request === detailRequest.current) setSelectedListeningDetail(detail)
    } catch (e) {
      if (request === detailRequest.current) setError((e as Error).message)
    } finally {
      if (request === detailRequest.current) setListeningDetailLoading(false)
    }
  }, [])

  useEffect(() => {
    if (tab === 'listening') {
      void loadListeningDetail(selectedListeningId)
    }
  }, [tab, selectedListeningId, loadListeningDetail])

  // Load legacy Reading & Writing content only when on reading/writing tab and language is enrolled
  useEffect(() => {
    if (!lang || (tab !== 'reading' && tab !== 'writing')) return
    const isEnrolled = enrolled.some(m => m.language === lang)
    if (!isEnrolled) {
      setLegacyData({ skills: null, words: [] })
      return
    }
    let stale = false
    setLegacyLoading(true)
    setWord('')
    Promise.all([
      api<LegacySkillsData | null>(`/skills/${lang}`).catch(() => null),
      api<StudyData>(`/study/${lang}`).catch(() => ({ words: [] as StudyData['words'] })),
    ])
      .then(([skills, study]) => {
        if (!stale) setLegacyData({ skills, words: study.words || [] })
      })
      .finally(() => {
        if (!stale) setLegacyLoading(false)
      })
    return () => { stale = true }
  }, [lang, tab, enrolled, retry])

  const handleTabChange = (nextTab: SkillTab) => {
    setTab(nextTab)
    const next = new URLSearchParams(searchParams)
    next.set('tab', nextTab)
    setSearchParams(next, { replace: true })
  }

  const handleLanguageChange = (nextLang: string) => {
    setLang(nextLang)
    setLevelCode('')
    const next = new URLSearchParams(searchParams)
    next.set('lang', nextLang)
    next.delete('level')
    setSearchParams(next, { replace: true })
  }

  const handleLevelChange = (nextLevel: string) => {
    setLevelCode(nextLevel)
    const next = new URLSearchParams(searchParams)
    if (nextLevel) next.set('level', nextLevel)
    else next.delete('level')
    setSearchParams(next, { replace: true })
  }

  if (initLoading) return <Loading />

  const activePron = pronItems.find(p => p.id === selectedPronId) ?? pronItems[0] ?? null
  const legacySkills = legacyData?.skills ?? null
  const foundWord = legacyData?.words.find(w => w.word === word)

  return (
    <div className="grid max-w-5xl gap-5">
      {/* Page Heading */}
      <div className="grid gap-1">
        <h1 className="text-3xl font-bold text-ink">Luyện 4 kỹ năng & Nghe – Phát âm</h1>
        <p className="text-sm text-muted">
          Hệ thống luyện nghe hiểu và phát âm chuẩn hóa cho 7 ngôn ngữ · 41 cấp độ (CEFR, HSK 2.0, JLPT, TOPIK).
        </p>
      </div>

      {/* Filters Row (7 Languages + Dynamic Level Selector) */}
      <div className="grid gap-3 rounded-2xl border border-line bg-surface p-4 sm:grid-cols-2">
        <label className="grid gap-1 text-xs font-semibold uppercase tracking-wide text-muted">
          Ngôn ngữ học tập
          <select
            aria-label="Chọn ngôn ngữ luyện kỹ năng"
            className="min-h-11 w-full min-w-0 rounded-xl border border-line bg-bg/50 px-3 text-sm font-medium text-ink"
            value={lang}
            onChange={e => handleLanguageChange(e.target.value)}
          >
            {languages.map(l => (
              <option key={l.code} value={l.code}>
                {l.flag_emoji} {l.name} ({l.native_name}) · {l.proficiency_system}
              </option>
            ))}
          </select>
        </label>

        <label className="grid gap-1 text-xs font-semibold uppercase tracking-wide text-muted">
          Trình độ ({levels.length} cấp độ)
          <select
            aria-label="Lọc theo cấp độ"
            className="min-h-11 w-full min-w-0 rounded-xl border border-line bg-bg/50 px-3 text-sm font-medium text-ink"
            value={levelCode}
            onChange={e => handleLevelChange(e.target.value)}
          >
            <option value="">Tất cả trình độ của ngôn ngữ này</option>
            {levels.map(lv => (
              <option key={lv.id} value={lv.code}>
                {lv.code} — {lv.name}
              </option>
            ))}
          </select>
        </label>
      </div>

      {/* Progress & Weak Areas Compact Strip */}
      {progress && (
        <div className="grid gap-3 rounded-2xl border border-line bg-surface p-4">
          <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
            <div>
              <p className="text-xs text-muted">Bài nghe đã đạt</p>
              <p className="text-xl font-bold text-ink tabular-nums">{progress.listening_activities_completed}</p>
            </div>
            <div>
              <p className="text-xs text-muted">Độ chính xác nghe</p>
              <p className="text-xl font-bold text-brand tabular-nums">
                {progress.listening_accuracy !== null ? `${progress.listening_accuracy}%` : '—'}
              </p>
            </div>
            <div>
              <p className="text-xs text-muted">Lượt luyện phát âm</p>
              <p className="text-xl font-bold text-ink tabular-nums">{progress.pronunciation_attempts}</p>
            </div>
            <div>
              <p className="text-xs text-muted">Mẫu âm đã luyện</p>
              <p className="text-xl font-bold text-ink tabular-nums">{progress.pronunciation_items_practiced}</p>
            </div>
          </div>

          {progress.recommended_reviews.length > 0 && (
            <div className="flex flex-wrap items-center gap-2 border-t border-line pt-2.5 text-xs">
              <span className="font-semibold text-amber-800 dark:text-amber-200">Gợi ý ôn lại điểm yếu:</span>
              {progress.recommended_reviews.slice(0, 3).map(rec => (
                <button
                  key={`${rec.type}-${rec.id}`}
                  type="button"
                  onClick={() => {
                    if (rec.type === 'listening') {
                      handleTabChange('listening')
                      setSelectedListeningId(rec.id)
                    } else {
                      handleTabChange('pronunciation')
                      setSelectedPronId(rec.id)
                    }
                  }}
                  className="min-h-11 rounded-lg border border-amber-500/30 bg-amber-500/10 px-2.5 py-1 text-left text-ink hover:border-brand"
                >
                  {rec.level} · {rec.title}
                </button>
              ))}
            </div>
          )}
        </div>
      )}

      {/* Accessible Tablist */}
      <div role="tablist" aria-label="Chọn kỹ năng luyện tập" className="flex flex-wrap gap-2">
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

      {error && (
        <div role="alert" className="flex flex-wrap items-center justify-between gap-2 rounded-xl border border-red-500/30 bg-red-500/10 p-3 text-sm text-red-700 dark:text-red-300">
          <span>{error}</span>
          <button type="button" className="min-h-11 px-2 underline" onClick={() => setRetry(n => n + 1)}>
            Thử lại
          </button>
        </div>
      )}

      {/* TAB 1: LISTENING ENGINE */}
      {tab === 'listening' && (
        engineLoading ? (
          <Loading />
        ) : listeningItems.length === 0 ? (
          <EmptyState
            title="Chưa có bài nghe khớp bộ lọc"
            hint="Hãy chọn 'Tất cả trình độ' hoặc đổi sang ngôn ngữ khác để luyện tập."
          />
        ) : (
          <div className="grid gap-4 lg:grid-cols-[17rem_minmax(0,1fr)]">
            {/* Activity Selector Rail */}
            <div className="grid content-start gap-2">
              <p className="text-xs font-semibold uppercase tracking-wide text-muted">
                Danh sách bài nghe ({listeningItems.length})
              </p>
              <div className="grid gap-2">
                {listeningItems.map(item => {
                  const active = item.id === selectedListeningId
                  return (
                    <button
                      key={item.id}
                      type="button"
                      onClick={() => setSelectedListeningId(item.id)}
                      className={`grid min-h-11 w-full gap-0.5 rounded-xl border p-3 text-left transition-colors ${
                        active
                          ? 'border-brand bg-brand/10 text-ink'
                          : 'border-line bg-surface text-ink hover:border-brand/50'
                      }`}
                    >
                      <div className="flex items-center justify-between gap-2 text-xs">
                        <span className="font-semibold text-brand">{item.difficulty_level}</span>
                        {item.user_progress.completed ? (
                          <span className="text-emerald-700 dark:text-emerald-300 tabular-nums">
                            ✓ {item.user_progress.best_score}%
                          </span>
                        ) : (
                          <span className="text-muted tabular-nums">{item.questions_count} câu</span>
                        )}
                      </div>
                      <span className="text-sm font-medium leading-snug">{item.title}</span>
                    </button>
                  )
                })}
              </div>
            </div>

            {/* Active Listening Player + Questions */}
            <div className="min-w-0">
              {listeningDetailLoading || !selectedListeningDetail || selectedListeningDetail.id !== selectedListeningId ? (
                <Loading />
              ) : (
                <ListeningPracticeCard
                  key={selectedListeningDetail.id}
                  activity={selectedListeningDetail}
                  onSubmitted={() => {
                    void loadProgress(lang)
                    void loadEngineLists(lang, levelCode, true)
                    void loadListeningDetail(selectedListeningDetail.id, true)
                  }}
                />
              )}
            </div>
          </div>
        )
      )}

      {/* TAB 2: PRONUNCIATION ENGINE */}
      {tab === 'pronunciation' && (
        engineLoading ? (
          <Loading />
        ) : pronItems.length === 0 ? (
          <EmptyState
            title="Chưa có bài phát âm khớp bộ lọc"
            hint="Hãy chọn 'Tất cả trình độ' hoặc đổi sang ngôn ngữ khác."
          />
        ) : (
          <div className="grid gap-4 lg:grid-cols-[17rem_minmax(0,1fr)]">
            <div className="grid content-start gap-2">
              <p className="text-xs font-semibold uppercase tracking-wide text-muted">
                Mẫu luyện phát âm ({pronItems.length})
              </p>
              <div className="grid gap-2">
                {pronItems.map(item => {
                  const active = item.id === activePron?.id
                  return (
                    <button
                      key={item.id}
                      type="button"
                      onClick={() => setSelectedPronId(item.id)}
                      className={`grid min-h-11 w-full gap-0.5 rounded-xl border p-3 text-left transition-colors ${
                        active
                          ? 'border-brand bg-brand/10 text-ink'
                          : 'border-line bg-surface text-ink hover:border-brand/50'
                      }`}
                    >
                      <div className="flex items-center justify-between gap-2 text-xs">
                        <span className="font-semibold text-brand">{item.difficulty_level}</span>
                        {item.user_progress.practiced && (
                          <span className="text-emerald-700 dark:text-emerald-300 tabular-nums">
                            ✓ {item.user_progress.attempts_count} lượt
                          </span>
                        )}
                      </div>
                      <span className="text-sm font-medium leading-snug">{item.title}</span>
                    </button>
                  )
                })}
              </div>
            </div>

            <div className="min-w-0">
              {activePron && (
                <PronunciationPracticeCard
                  key={activePron.id}
                  item={activePron}
                  onPracticed={() => {
                    void loadProgress(lang)
                    void loadEngineLists(lang, levelCode, true)
                  }}
                />
              )}
            </div>
          </div>
        )
      )}

      {/* TAB 3: READING (Preserved Legacy + Curriculum Link) */}
      {tab === 'reading' && (
        legacyLoading ? (
          <Loading />
        ) : !legacySkills?.reading?.length ? (
          <Card>
            <div className="grid gap-2">
              <h2 className="text-lg font-bold">Luyện đọc theo giáo trình</h2>
              <p className="text-sm text-muted">
                Các bài đọc hiểu chuyên sâu cho ngôn ngữ và trình độ này nằm trong thư viện Giáo trình (đủ 7 ngôn ngữ · 41 cấp độ).
              </p>
              <div>
                <Link to="/curricula" className={buttonClass('primary')}>
                  Mở Thư viện Giáo trình →
                </Link>
              </div>
            </div>
          </Card>
        ) : (
          <div className="grid max-w-2xl gap-4">
            {legacySkills.reading.map(x => (
              <Card key={x.id}>
                <h2 className="mb-3 text-xl font-bold">{x.title}</h2>
                {x.lines.map(line => (
                  <p key={line} className="text-lg">
                    {legacyData?.words.length
                      ? line.split(new RegExp(`(${legacyData.words.map(w => w.word.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|')})`)).map((part, i) =>
                          legacyData.words.some(w => w.word === part) ? (
                            <button key={i} type="button" className="underline decoration-dotted" onClick={() => setWord(part)}>
                              {part}
                            </button>
                          ) : (
                            part
                          )
                        )
                      : line}
                  </p>
                ))}
                {foundWord && legacyData && (
                  <div role="status" className="mt-3 rounded-xl border border-line p-3">
                    <p>{foundWord.word} ({foundWord.reading}): {foundWord.meaning}</p>
                    <button
                      type="button"
                      className="min-h-11 underline"
                      onClick={() =>
                        api(`/study/words/${encodeURIComponent(foundWord.id)}/favorite`, 'PUT', { favorite: !foundWord.favorite })
                          .then(() =>
                            setLegacyData({
                              ...legacyData,
                              words: legacyData.words.map(w => (w.id === foundWord.id ? { ...w, favorite: !w.favorite } : w)),
                            })
                          )
                          .catch(e => setError((e as Error).message))
                      }
                    >
                      {foundWord.favorite ? '★ Đã lưu' : '☆ Lưu từ'}
                    </button>
                  </div>
                )}
                <LegacyQuestions x={x} path={`/skills/${lang}/reading/${x.id}`} done={() => {}} />
              </Card>
            ))}
          </div>
        )
      )}

      {/* TAB 4: WRITING (Preserved Legacy + Curriculum Link) */}
      {tab === 'writing' && (
        legacyLoading ? (
          <Loading />
        ) : !legacySkills?.writing?.length ? (
          <Card>
            <div className="grid gap-2">
              <h2 className="text-lg font-bold">Luyện viết theo giáo trình & AI Tutor</h2>
              <p className="text-sm text-muted">
                Bạn có thể luyện viết thực hành theo từng bài học trong Giáo trình hoặc gửi bài viết trực tiếp cho AI Tutor nhận xét.
              </p>
              <div className="flex flex-wrap gap-2">
                <Link to="/curricula" className={buttonClass('primary')}>
                  Mở Thư viện Giáo trình →
                </Link>
                <Link to={`/ai-tutor?lang=${encodeURIComponent(lang)}&mode=writing`} className={buttonClass('ghost')}>
                  Luyện viết với AI Tutor
                </Link>
              </div>
            </div>
          </Card>
        ) : (
          <div className="grid max-w-2xl gap-4">
            {legacySkills.writing.map(t => (
              <LegacyWriting
                key={t.id}
                task={t}
                lang={lang}
                done={() =>
                  api<LegacySkillsData>(`/skills/${lang}`)
                    .then(skills => setLegacyData(d => d && { ...d, skills }))
                    .catch(e => setError((e as Error).message))
                }
              />
            ))}
          </div>
        )
      )}
    </div>
  )
}
