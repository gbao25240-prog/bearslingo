import { useCallback, useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { Button, Card, EmptyState, buttonClass } from '../components/ui'
import { api } from '../services/api'
import type { RecommendationItem, RecommendationPayload } from '../types/recommendations'

const TIER_LABELS: Record<RecommendationPayload['proficiency_tier'], string> = {
  beginner: 'Sơ cấp',
  intermediate: 'Trung cấp',
  advanced: 'Nâng cao',
}

const PRIORITY_BADGE: Record<RecommendationItem['priority'], { label: string; cls: string }> = {
  high: { label: 'Ưu tiên cao', cls: 'bg-brand text-on-brand' },
  medium: { label: 'Nên làm', cls: 'bg-honey text-[#16261f]' },
  low: { label: 'Gợi ý thêm', cls: 'border border-line text-muted' },
}

const SKILL_LABELS: Record<string, string> = {
  vocabulary: 'Từ vựng',
  grammar: 'Ngữ pháp',
  listening: 'Nghe',
  reading: 'Đọc',
  writing: 'Viết',
  speaking: 'Nói (tự đánh giá)',
}

const STATUS_LABELS = {
  weak: 'Cần cải thiện',
  fair: 'Ổn định',
  strong: 'Tốt',
  insufficient: 'Chưa đủ dữ liệu',
}

const SUFFICIENCY_NOTE: Record<RecommendationPayload['engine_meta']['data_sufficiency'], string> = {
  none: 'Chưa có lịch sử học cho ngôn ngữ này — hệ thống đang dùng gợi ý khởi đầu theo trình độ.',
  low: 'Dữ liệu học còn ít — gợi ý sẽ tự động chính xác hơn sau vài bài luyện tập.',
  sufficient: 'Gợi ý được chấm điểm tự động từ kết quả xếp lớp, lịch sử học, kỹ năng yếu và mục tiêu hằng ngày.',
}

function RecommendationSkeleton() {
  return (
    <div className="grid max-w-5xl gap-5" role="status" aria-label="Đang tải gợi ý học tập">
      <div className="h-9 w-64 animate-pulse rounded-xl bg-line/60" />
      <div className="grid gap-4 lg:grid-cols-3">
        <div className="h-44 animate-pulse rounded-2xl border border-line bg-surface lg:col-span-2" />
        <div className="h-44 animate-pulse rounded-2xl border border-line bg-surface" />
      </div>
      <div className="grid gap-4 md:grid-cols-2">
        {[0, 1, 2, 3].map(i => (
          <div key={i} className="h-36 animate-pulse rounded-2xl border border-line bg-surface" />
        ))}
      </div>
    </div>
  )
}

function RecommendationCard({
  item,
  featured = false,
  expanded,
  onToggleWhy,
}: {
  item: RecommendationItem
  featured?: boolean
  expanded: boolean
  onToggleWhy: (id: string) => void
}) {
  const badge = PRIORITY_BADGE[item.priority]
  return (
    <article
      className={`flex flex-col justify-between gap-3 rounded-2xl border bg-surface p-5 ${
        featured ? 'border-brand ring-1 ring-brand/20' : 'border-line'
      }`}
    >
      <div className="grid gap-2">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div className="flex flex-wrap items-center gap-2">
            <span className={`rounded-full px-2.5 py-0.5 text-xs font-semibold ${badge.cls}`}>
              {badge.label}
            </span>
            {item.tags.map(tag => (
              <span key={tag} className="rounded-full border border-line px-2.5 py-0.5 text-xs text-muted">
                {tag}
              </span>
            ))}
          </div>
          <span className="font-mono text-xs font-semibold tabular-nums text-muted" title="Điểm ưu tiên theo luật">
            {item.score}/100
          </span>
        </div>

        <h3 className={`font-display leading-snug ${featured ? 'text-xl' : 'text-lg'}`}>{item.title}</h3>
        <p className="text-sm text-muted">{item.subtitle}</p>
        <p className="text-sm leading-relaxed">{item.reason}</p>
      </div>

      <div className="grid gap-3 pt-1">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <Link to={item.link} className={buttonClass(featured ? 'primary' : 'ghost')}>
            Bắt đầu · {item.estimated_minutes} phút
          </Link>
          <button
            type="button"
            aria-expanded={expanded}
            onClick={() => onToggleWhy(item.id)}
            className="min-h-11 rounded-xl px-3 text-sm font-medium text-muted underline decoration-dotted hover:text-ink"
          >
            {expanded ? 'Ẩn chi tiết điểm' : 'Vì sao gợi ý?'}
          </button>
        </div>

        {expanded && (
          <div className="rounded-xl border border-line bg-bg p-3 text-xs">
            <p className="mb-2 font-semibold text-ink">Chi tiết chấm điểm minh bạch (Rule-based)</p>
            <ul className="grid gap-1.5">
              {item.factors.map(f => (
                <li key={f.key} className="grid gap-0.5">
                  <div className="flex justify-between gap-2">
                    <span className="text-muted">{f.label}</span>
                    <span className="font-mono tabular-nums font-semibold">
                      +{f.contribution}/{f.weight}
                    </span>
                  </div>
                  <div className="h-1.5 rounded-full bg-line">
                    <div
                      className="h-1.5 rounded-full bg-brand"
                      style={{ width: `${Math.min(100, Math.round(f.raw_score * 100))}%` }}
                    />
                  </div>
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>
    </article>
  )
}

export default function Recommendations() {
  const [selectedLang, setSelectedLang] = useState<string>('')
  const [data, setData] = useState<RecommendationPayload>()
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [openWhy, setOpenWhy] = useState<Record<string, boolean>>({})

  const load = useCallback((lang?: string) => {
    setLoading(true)
    setError('')
    const tz = -new Date().getTimezoneOffset()
    const qs = new URLSearchParams({ tz: String(tz), limit: '6' })
    if (lang) qs.set('language', lang)
    api<RecommendationPayload>(`/recommendations?${qs.toString()}`)
      .then(res => {
        setData(res)
        if (!lang && res.language) setSelectedLang(res.language)
      })
      .catch(e => setError((e as Error).message))
      .finally(() => setLoading(false))
  }, [])

  useEffect(() => {
    load(selectedLang || undefined)
  }, [load, selectedLang])

  const toggleWhy = (id: string) => setOpenWhy(prev => ({ ...prev, [id]: !prev[id] }))

  if (loading && !data) return <RecommendationSkeleton />
  if (error) {
    return (
      <div className="grid max-w-xl justify-start gap-3">
        <h1 className="text-3xl">Gợi ý học tập</h1>
        <p role="alert" className="text-red-600">{error}</p>
        <Button onClick={() => load(selectedLang || undefined)}>Thử lại</Button>
      </div>
    )
  }
  if (!data) return <RecommendationSkeleton />

  const dailyPct = Math.min(
    100,
    Math.round((data.daily_context.minutes_today / Math.max(1, data.daily_context.daily_minutes)) * 100),
  )
  const topRecommendation = data.recommended_for_you[0]
  const otherRecommendations = data.recommended_for_you.slice(1)

  return (
    <div className="grid max-w-5xl grid-cols-1 gap-6">
      {/* Header & Language Switcher */}
      <header className="flex flex-wrap items-end justify-between gap-4">
        <div className="grid gap-1">
          <h1 className="text-3xl">Gợi ý học tập</h1>
          <p className="text-sm text-muted">
            {data.language_name
              ? `${data.language_name} · ${data.framework} ${data.level} (${TIER_LABELS[data.proficiency_tier]})`
              : 'Lộ trình cá nhân hóa theo dữ liệu học thực tế'}
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          {data.enrolled_languages.length > 1 && (
            <label className="flex items-center gap-2 text-sm">
              <span className="sr-only">Chọn ngôn ngữ</span>
              <select
                aria-label="Ngôn ngữ gợi ý"
                className="min-h-11 rounded-xl border border-line bg-surface px-3 text-base"
                value={selectedLang || data.language || ''}
                onChange={e => setSelectedLang(e.target.value)}
              >
                {data.enrolled_languages.map(l => (
                  <option key={l.language} value={l.language}>
                    {l.name} · {l.level}
                  </option>
                ))}
              </select>
            </label>
          )}
          <Button variant="ghost" disabled={loading} onClick={() => load(selectedLang || undefined)}>
            {loading ? 'Đang cập nhật…' : 'Làm mới gợi ý'}
          </Button>
        </div>
      </header>

      {/* Hero Band: Focal Recommendation + Daily Context */}
      <section aria-labelledby="rec-for-you-heading" className="grid gap-4 lg:grid-cols-3">
        <div className="grid gap-3 lg:col-span-2">
          <h2 id="rec-for-you-heading" className="text-xl">Gợi ý dành cho bạn</h2>
          {topRecommendation ? (
            <RecommendationCard
              item={topRecommendation}
              featured
              expanded={!!openWhy[topRecommendation.id]}
              onToggleWhy={toggleWhy}
            />
          ) : (
            <EmptyState
              title="Chưa có gợi ý"
              hint="Hãy chọn một ngôn ngữ ở mục Tổng quan để nhận kế hoạch học cá nhân hóa."
            />
          )}
        </div>

        <Card>
          <div className="grid gap-3">
            <h2 className="text-xl">Mục tiêu hôm nay</h2>
            <div className="flex items-baseline justify-between gap-2">
              <p className="font-display text-3xl tabular-nums">
                {data.daily_context.minutes_today}
                <span className="text-base font-normal text-muted">/{data.daily_context.daily_minutes} phút</span>
              </p>
              <span className="rounded-full bg-bg px-3 py-1 text-xs font-semibold tabular-nums">
                Chuỗi {data.daily_context.streak} ngày
              </span>
            </div>
            <div className="h-2.5 rounded-full bg-line" aria-label={`Tiến độ hôm nay ${dailyPct}%`}>
              <div className="h-2.5 rounded-full bg-brand" style={{ width: `${dailyPct}%` }} />
            </div>
            <p className="text-sm text-muted">
              {data.daily_context.remaining_minutes > 0
                ? `Còn ${data.daily_context.remaining_minutes} phút để hoàn thành mục tiêu hôm nay.`
                : 'Bạn đã đạt mục tiêu hôm nay — có thể luyện thêm các hoạt động ngắn bên dưới.'}
            </p>
            {data.daily_context.goal && (
              <p className="rounded-xl bg-bg p-2.5 text-xs text-muted">
                Mục tiêu cá nhân: <strong className="text-ink">{data.daily_context.goal}</strong>
              </p>
            )}
          </div>
        </Card>
      </section>

      {/* Remaining Recommended for You */}
      {otherRecommendations.length > 0 && (
        <section aria-label="Thêm gợi ý dành cho bạn" className="grid gap-4 md:grid-cols-2">
          {otherRecommendations.map(item => (
            <RecommendationCard
              key={item.id}
              item={item}
              expanded={!!openWhy[item.id]}
              onToggleWhy={toggleWhy}
            />
          ))}
        </section>
      )}

      {/* Continue Learning & Daily Learning Suggestions */}
      <div className="grid gap-6 lg:grid-cols-2">
        <section aria-labelledby="continue-heading" className="grid content-start gap-3">
          <h2 id="continue-heading" className="text-xl">Tiếp tục học</h2>
          {data.continue_learning.length > 0 ? (
            <div className="grid gap-3">
              {data.continue_learning.map(item => (
                <RecommendationCard
                  key={item.id}
                  item={item}
                  expanded={!!openWhy[`cont:${item.id}`]}
                  onToggleWhy={() => toggleWhy(`cont:${item.id}`)}
                />
              ))}
            </div>
          ) : (
            <EmptyState
              title="Không có bài đang dở dang"
              hint="Chọn ngôn ngữ tại Tổng quan hoặc bắt đầu bài mới trong mục Gợi ý dành cho bạn."
            />
          )}
        </section>

        <section aria-labelledby="daily-heading" className="grid content-start gap-3">
          <h2 id="daily-heading" className="text-xl">Gợi ý học hôm nay</h2>
          {data.daily_suggestions.length > 0 ? (
            <div className="grid gap-3">
              {data.daily_suggestions.map(item => (
                <RecommendationCard
                  key={item.id}
                  item={item}
                  expanded={!!openWhy[`daily:${item.id}`]}
                  onToggleWhy={() => toggleWhy(`daily:${item.id}`)}
                />
              ))}
            </div>
          ) : (
            <EmptyState
              title="Chưa có lịch gợi ý hôm nay"
              hint="Tạo lộ trình học để hệ thống phân bổ hoạt động theo thời lượng hằng ngày của bạn."
            />
          )}
        </section>
      </div>

      {/* Improve Your Weak Skills */}
      <section aria-labelledby="weak-skills-heading" className="grid gap-4">
        <div className="flex flex-wrap items-baseline justify-between gap-2">
          <h2 id="weak-skills-heading" className="text-xl">Cải thiện kỹ năng yếu</h2>
          <Link to="/analytics" className="text-sm text-muted underline">
            Xem phân tích chi tiết
          </Link>
        </div>

        {Object.keys(data.skill_overview).length > 0 && (
          <Card>
            <ul className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
              {Object.entries(data.skill_overview).map(([skill, info]) => (
                <li key={skill} className="grid gap-1">
                  <div className="flex justify-between gap-2 text-sm">
                    <span className="font-medium">{SKILL_LABELS[skill] ?? skill}</span>
                    <span className="tabular-nums text-muted">
                      {info.accuracy === null ? STATUS_LABELS.insufficient : `${info.accuracy}% · ${STATUS_LABELS[info.status]}`}
                    </span>
                  </div>
                  <div className="h-2 rounded-full bg-line">
                    <div
                      className={`h-2 rounded-full ${
                        info.status === 'weak'
                          ? 'bg-honey'
                          : info.status === 'insufficient'
                          ? 'bg-muted'
                          : 'bg-brand'
                      }`}
                      style={{ width: `${info.accuracy ?? 0}%` }}
                    />
                  </div>
                </li>
              ))}
            </ul>
          </Card>
        )}

        {data.improve_weak_skills.length > 0 ? (
          <div className="grid gap-4 md:grid-cols-2">
            {data.improve_weak_skills.map(item => (
              <RecommendationCard
                key={item.id}
                item={item}
                expanded={!!openWhy[`weak:${item.id}`]}
                onToggleWhy={() => toggleWhy(`weak:${item.id}`)}
              />
            ))}
          </div>
        ) : (
          <EmptyState
            title="Chưa phát hiện kỹ năng yếu"
            hint="Các kỹ năng hiện có đều đạt ngưỡng tốt hoặc bạn chưa có đủ dữ liệu bài tập cho trình độ này."
          />
        )}
      </section>

      {/* Review Recommendations */}
      <section aria-labelledby="review-heading" className="grid gap-3">
        <h2 id="review-heading" className="text-xl">Nội dung cần ôn tập</h2>
        {data.review_recommendations.length > 0 ? (
          <div className="grid gap-4 md:grid-cols-2">
            {data.review_recommendations.map(item => (
              <RecommendationCard
                key={item.id}
                item={item}
                expanded={!!openWhy[`rev:${item.id}`]}
                onToggleWhy={() => toggleWhy(`rev:${item.id}`)}
              />
            ))}
          </div>
        ) : (
          <EmptyState
            title="Không có nội dung tồn đọng cần ôn"
            hint="Khi có từ vựng đến hạn ôn ngắt quãng hoặc bài đạt dưới 70%, hệ thống sẽ hiển thị tại đây."
          />
        )}
      </section>

      {/* Why This Is Recommended (Transparent Rule-Based Engine Summary) */}
      <section aria-labelledby="why-engine-heading">
        <Card>
          <div className="grid gap-3">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h2 id="why-engine-heading" className="text-xl">Vì sao hệ thống gợi ý những hoạt động này?</h2>
              <span className="rounded-full border border-line px-3 py-1 font-mono text-xs text-muted">
                Rule-based v{data.engine_meta.version} · {data.engine_meta.total_signals} tín hiệu học
              </span>
            </div>
            <p className="text-sm text-muted">{SUFFICIENCY_NOTE[data.engine_meta.data_sufficiency]}</p>
            <div className="grid gap-2 sm:grid-cols-2 lg:grid-cols-5">
              {Object.entries(data.engine_meta.weights).map(([key, weight]) => (
                <div key={key} className="rounded-xl border border-line bg-bg p-3">
                  <p className="font-mono text-lg font-semibold tabular-nums">{weight}%</p>
                  <p className="text-xs text-muted">
                    {key === 'skill_gap' && 'Khoảng trống kỹ năng'}
                    {key === 'urgency' && 'Độ cấp thiết & dở dang'}
                    {key === 'proficiency_fit' && 'Phù hợp trình độ'}
                    {key === 'goal_fit' && 'Mục tiêu & thời gian'}
                    {key === 'freshness' && 'Độ mới & đa dạng'}
                  </p>
                </div>
              ))}
            </div>
            <p className="text-xs text-muted">
              Hệ thống sử dụng thuật toán chấm điểm có trọng số minh bạch (không dùng mô hình AI/ML hộp đen) dựa hoàn toàn trên dữ liệu học thật của tài khoản bạn và tách biệt độc lập giữa từng ngôn ngữ.
            </p>
          </div>
        </Card>
      </section>
    </div>
  )
}
