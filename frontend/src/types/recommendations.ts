export interface ScoreFactor {
  key: string
  label: string
  weight: number
  raw_score: number
  contribution: number
}

export interface RecommendationItem {
  id: string
  category:
    | 'lesson'
    | 'vocabulary'
    | 'grammar'
    | 'listening'
    | 'reading'
    | 'speaking'
    | 'writing'
    | 'review'
    | 'placement'
    | 'onboarding'
  skill: string
  language: string | null
  title: string
  subtitle: string
  link: string
  score: number
  priority: 'high' | 'medium' | 'low'
  estimated_minutes: number
  reason: string
  factors: ScoreFactor[]
  tags: string[]
}

export interface EnrolledLanguage {
  language: string
  name: string
  framework: string
  level: string
}

export interface SkillStatus {
  accuracy: number | null
  questions: number
  status: 'weak' | 'fair' | 'strong' | 'insufficient'
  self_rated?: boolean
}

export interface DailyContext {
  minutes_today: number
  daily_minutes: number
  remaining_minutes: number
  streak: number
  goal: string
  usual_time: 'morning' | 'afternoon' | 'evening' | null
}

export interface RecommendationPayload {
  language: string | null
  language_name: string | null
  framework: string | null
  level: string | null
  proficiency_tier: 'beginner' | 'intermediate' | 'advanced'
  enrolled_languages: EnrolledLanguage[]
  daily_context: DailyContext
  skill_overview: Record<string, SkillStatus>
  recommended_for_you: RecommendationItem[]
  continue_learning: RecommendationItem[]
  improve_weak_skills: RecommendationItem[]
  daily_suggestions: RecommendationItem[]
  review_recommendations: RecommendationItem[]
  engine_meta: {
    algorithm: string
    version: string
    data_sufficiency: 'none' | 'low' | 'sufficient'
    total_signals: number
    weights: Record<string, number>
  }
}
