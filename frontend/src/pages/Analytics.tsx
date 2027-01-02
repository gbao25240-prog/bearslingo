import { useCallback, useEffect, useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import { Button, Card, EmptyState, Loading } from '../components/ui'
import { api } from '../services/api'
import type { Analytics as Data } from '../types/analytics'
import type { JourneyAnalyticsResponse, LearnerProfileResponse } from '../types/journey'

const KINDS: Record<string, string> = {
  review: 'Ôn từ',
  quiz: 'Quiz ngữ pháp',
  lesson: 'Xong bài học',
  listening: 'Nghe',
  speaking: 'Nói',
  reading: 'Đọc',
  writing: 'Viết',
}
const TIMES = { morning: 'buổi sáng', afternoon: 'buổi chiều', evening: 'buổi tối' }
const fmtDate = (s: string) => new Date(s).toLocaleDateString('vi-VN', { day: 'numeric', month: 'numeric' })

function Chart({ title, bars }: { title: string; bars: { label: string; value: number }[] }) {
  const max = Math.max(1, ...bars.map(b => b.value))
  return (
    <Card>
      <h2 className="mb-3 text-xl">{title}</h2>
      <ol className="flex h-36 items-end gap-1">
        {bars.map((b, i) => (
          <li
            key={i}
            title={`${b.label}: ${b.value}`}
            aria-label={`${b.label}: ${b.value}`}
            className="flex h-full min-w-0 flex-1 flex-col justify-end text-center text-[10px]"
          >
            <span>{b.value || ''}</span>
            <div className="rounded-t bg-brand" style={{ height: `${(b.value / max) * 80}%`, minHeight: 2 }} />
          </li>
        ))}
      </ol>
      <div className="flex justify-between text-xs text-muted">
        <span>{bars[0].label}</span>
        <span>{bars[bars.length - 1].label}</span>
      </div>
    </Card>
  )
}

export default function Analytics() {
  const [searchParams, setSearchParams] = useSearchParams()
  const initialLang = searchParams.get('lang') || ''

  const [data, setData] = useState<Data>()
  const [profile, setProfile] = useState<LearnerProfileResponse | null>(null)
  const [selectedLang, setSelectedLang] = useState(initialLang)
  const [journeyAnalytics, setJourneyAnalytics] = useState<JourneyAnalyticsResponse | null>(null)
  const [error, setError] = useState('')

  const load = useCallback(async (langOverride?: string) => {
    setError('')
    const tz = -new Date().getTimezoneOffset()
    try {
      const [legacy, prof] = await Promise.all([
        api<Data>(`/analytics?tz=${tz}`),
        api<LearnerProfileResponse>('/journey/profile'),
      ])
      setData(legacy)
      setProfile(prof)
      const targetLang = langOverride || prof.active_language || prof.enrolled_languages[0]?.language || 'en'
      setSelectedLang(targetLang)
      const ja = await api<JourneyAnalyticsResponse>(
        `/journey/analytics?language=${encodeURIComponent(targetLang)}&tz=${tz}`
      )
      setJourneyAnalytics(ja)
    } catch (e) {
      setError((e as Error).message)
    }
  }, [])

  useEffect(() => {
    void load(initialLang || undefined)
  }, [load, initialLang])

  const handleLangChange = (nextLang: string) => {
    setSelectedLang(nextLang)
    const next = new URLSearchParams(searchParams)
    next.set('lang', nextLang)
    setSearchParams(next, { replace: true })
    void load(nextLang)
  }

  if (error) {
    return (
      <div className="grid justify-start gap-3">
        <p role="alert">{error}</p>
        <Button onClick={() => void load(selectedLang || undefined)}>Thử lại</Button>
      </div>
    )
  }
  if (!data) return <Loading />

  const weeks = [0, 1, 2, 3].map(i => {
    const w = data.daily.slice(i * 7, i * 7 + 7)
    return { label: fmtDate(w[0].day), value: w.reduce((n, d) => n + d.activities, 0) }
  })

  const langChoices =
    profile && profile.enrolled_languages.length > 0
      ? profile.enrolled_languages.map(e => ({ code: e.language, label: `${e.flag_emoji} ${e.language_name} · ${e.level}` }))
      : (profile?.available_languages ?? []).map(a => ({ code: a.code, label: `${a.flag_emoji} ${a.name}` }))

  return (
    <div className="grid max-w-4xl grid-cols-1 gap-5">
      <header className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <h1 className="text-3xl">Phân tích học tập</h1>
          <p className="text-sm text-muted">
            Tách biệt rõ Tiến độ hoàn thành, Độ chính xác, Ước tính nắm vững nội bộ và Đánh giá năng lực.
          </p>
        </div>
        {langChoices.length > 0 && (
          <label className="grid gap-1 text-xs font-semibold uppercase tracking-wide text-muted">
            Ngôn ngữ phân tích
            <select
              aria-label="Chọn ngôn ngữ phân tích"
              value={selectedLang}
              onChange={e => handleLangChange(e.target.value)}
              className="min-h-11 rounded-xl border border-line bg-surface px-3 text-sm font-medium text-ink"
            >
              {langChoices.map(c => (
                <option key={c.code} value={c.code}>{c.label}</option>
              ))}
            </select>
          </label>
        )}
      </header>

      {/* Part 31.6: Language-Isolated Honest Mastery & 4-Metric Separation */}
      {journeyAnalytics && (
        <section aria-label="Phân tích năng lực theo ngôn ngữ" className="grid gap-4">
          <div className="grid grid-cols-2 gap-3 md:grid-cols-4">
            <Card>
              <p className="text-xs text-muted">Hoàn thành cấp độ ({journeyAnalytics.level_code})</p>
              <p className="font-display text-2xl font-bold tabular-nums">
                {journeyAnalytics.completion.completion_percent}%
              </p>
              <p className="text-xs text-muted tabular-nums">
                {journeyAnalytics.completion.completed_lessons}/{journeyAnalytics.completion.total_lessons} bài
              </p>
            </Card>
            <Card>
              <p className="text-xs text-muted">Độ chính xác bài tập</p>
              <p className="font-display text-2xl font-bold tabular-nums">
                {journeyAnalytics.accuracy.accuracy_percent !== null
                  ? `${journeyAnalytics.accuracy.accuracy_percent}%`
                  : '—'}
              </p>
              <p className="text-xs text-muted tabular-nums">
                {journeyAnalytics.accuracy.correct_answers}/{journeyAnalytics.accuracy.exercises_attempted} câu đúng
              </p>
            </Card>
            <Card>
              <p className="text-xs text-muted">Ước tính nắm vững nội bộ</p>
              <p className="font-display text-2xl font-bold tabular-nums text-brand">
                {journeyAnalytics.estimated_mastery.insufficient_data
                  ? 'Chưa đủ dữ liệu'
                  : `${journeyAnalytics.estimated_mastery.estimated_mastery_percent}%`}
              </p>
              <p className="text-xs text-muted">
                {journeyAnalytics.estimated_mastery.insufficient_data
                  ? `Cần ≥ ${journeyAnalytics.estimated_mastery.evidence.min_graded_questions} câu chấm điểm`
                  : `Độ tin cậy: ${journeyAnalytics.estimated_mastery.confidence}`}
              </p>
            </Card>
            <Card>
              <p className="text-xs text-muted">Đánh giá xếp lớp</p>
              <p className="font-display text-2xl font-bold">
                {journeyAnalytics.assessed_proficiency
                  ? journeyAnalytics.assessed_proficiency.estimated_level
                  : 'Chưa đánh giá'}
              </p>
              <p className="text-xs text-muted">
                {journeyAnalytics.assessed_proficiency
                  ? `${journeyAnalytics.assessed_proficiency.correct}/${journeyAnalytics.assessed_proficiency.total} câu`
                  : 'Chưa có bài đánh giá'}
              </p>
            </Card>
          </div>

          <Card>
            <h2 className="mb-3 text-xl">
              Kỹ năng theo dữ liệu thực tế ({journeyAnalytics.language_code.toUpperCase()})
            </h2>
            <ul className="grid gap-3">
              {journeyAnalytics.skills.map(sk => (
                <li key={sk.skill} className="grid gap-1">
                  <div className="flex flex-wrap items-center justify-between gap-2 text-sm">
                    <span className="font-medium text-ink">{sk.label}</span>
                    <span className="text-xs text-muted tabular-nums">
                      {sk.accuracy_percent !== null
                        ? `${sk.accuracy_percent}% · ${sk.questions_attempted} câu`
                        : sk.status === 'not_assessed'
                          ? 'Không hiển thị điểm tự động'
                          : 'Chưa đủ dữ liệu'}
                    </span>
                  </div>
                  {sk.accuracy_percent !== null && (
                    <div className="h-2 rounded-full bg-line">
                      <div
                        className={`h-2 rounded-full ${sk.status === 'weak' ? 'bg-honey' : 'bg-brand'}`}
                        style={{ width: `${sk.accuracy_percent}%` }}
                      />
                    </div>
                  )}
                  <p className="text-xs text-muted">{sk.note}</p>
                </li>
              ))}
            </ul>
            <details className="mt-3 text-xs text-muted">
              <summary className="cursor-pointer font-semibold text-ink">
                Công thức ước tính nắm vững & giới hạn đánh giá
              </summary>
              <p className="mt-1.5 leading-relaxed">{journeyAnalytics.estimated_mastery.formula}</p>
              <p className="mt-1 leading-relaxed">{journeyAnalytics.completion.disclaimer}</p>
            </details>
          </Card>

          {journeyAnalytics.performance_by_topic.length > 0 && (
            <Card>
              <h2 className="mb-2 text-xl">Hiệu suất theo chủ đề / bài học ({journeyAnalytics.language_code.toUpperCase()})</h2>
              <ul className="grid gap-2 text-sm">
                {journeyAnalytics.performance_by_topic.map(tp => (
                  <li key={tp.topic} className="flex items-center justify-between gap-2 border-b border-line py-1.5">
                    <span className="min-w-0 truncate">{tp.topic}</span>
                    <span className="shrink-0 font-mono text-xs tabular-nums">
                      {tp.correct}/{tp.total} ({tp.accuracy_percent ?? 0}%)
                    </span>
                  </li>
                ))}
              </ul>
            </Card>
          )}
        </section>
      )}

      {/* Existing Activity Timelines (Preserved) */}
      <div className="grid grid-cols-2 gap-3 md:grid-cols-3">
        <Card>
          <p className="text-sm text-muted">Hôm nay</p>
          <p className="font-display text-2xl tabular-nums">{data.minutes_today} phút</p>
          <p className="text-xs text-muted">{data.goal ? `Mục tiêu: ${data.goal.daily_minutes} phút` : 'Chưa đặt mục tiêu'}</p>
        </Card>
        <Card>
          <p className="text-sm text-muted">Tổng thời gian</p>
          <p className="font-display text-2xl tabular-nums">{data.total_minutes} phút</p>
          <p className="text-xs text-muted">Đo tự động theo phiên học</p>
        </Card>
        <Card>
          <p className="text-sm text-muted">Nhịp học đều</p>
          <p className="font-display text-2xl tabular-nums">{data.streak} ngày</p>
          <p className="text-xs text-muted">Dài nhất: {data.longest_streak} ngày</p>
        </Card>
      </div>

      {!data.history.length && !data.placements.length && !(journeyAnalytics?.recent_performance.length) ? (
        <EmptyState title="Chưa có dữ liệu hoạt động" hint="Hoàn thành một bài học hoặc ôn một thẻ để xem biểu đồ tiến độ." />
      ) : (
        <>
          <div className="grid gap-4 md:grid-cols-2">
            <Chart
              title="14 ngày qua (lượt học)"
              bars={data.daily.slice(-14).map(d => ({ label: fmtDate(d.day), value: d.activities }))}
            />
            <Chart title="4 tuần qua (lượt học)" bars={weeks} />
          </div>
          <Chart
            title="Phút học mỗi ngày"
            bars={data.daily.slice(-14).map(d => ({ label: fmtDate(d.day), value: d.minutes }))}
          />
          {data.usual_time && (
            <Card>
              <p className="text-sm">Bạn thường học tập trung nhất vào <strong>{TIMES[data.usual_time]}</strong>.</p>
            </Card>
          )}
          {data.languages.length > 0 && (
            <Card>
              <h2 className="mb-2 text-xl">Lịch sử hoạt động gần đây</h2>
              <ul className="grid gap-1.5 text-sm">
                {data.placements.map(p => (
                  <li key={p.at}>
                    {fmtDate(p.at)} · Xếp lớp {p.language.toUpperCase()}: {p.level}, đúng {p.correct}/{p.total}
                  </li>
                ))}
                {data.history.map((h, i) => (
                  <li key={i}>
                    {fmtDate(h.at)} · {h.language.toUpperCase()} · {KINDS[h.kind]}
                    {h.total ? ` ${h.score}/${h.total}` : ''}
                  </li>
                ))}
              </ul>
              <div className="mt-3">
                <Link to="/review" className="text-sm font-semibold text-brand">Mở Trung tâm ôn tập →</Link>
              </div>
            </Card>
          )}
        </>
      )}
    </div>
  )
}
