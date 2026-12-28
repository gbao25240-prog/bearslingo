export type SkillMap = Record<string, { accuracy: number | null; questions: number; status: 'weak'|'fair'|'strong'|'insufficient' }>
export interface Analytics { total_minutes: number; minutes_today: number; goal: { daily_minutes: number } | null; streak: number; longest_streak: number; lessons: number; words: number; accuracy: number | null
  daily: { day: string; minutes: number; activities: number }[]; skills: SkillMap; languages: { language: string; activities: number; skills: SkillMap }[]
  placements: { language: string; at: string; level: string; correct: number; total: number }[]; usual_time: 'morning'|'afternoon'|'evening'|null
  history: { at: string; language: string; kind: string; score: number; total: number }[]; recommendations: { title: string; reason: string; link: string }[] }
