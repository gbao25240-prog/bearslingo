import type { VocabularyEntryItem } from './vocabulary'

export interface LanguageLevelOption {
  id: number
  code: string
  name: string
  framework: string
}

export interface AvailableLanguageProfile {
  code: string
  name: string
  native_name: string
  flag_emoji: string
  proficiency_system: string
  levels: LanguageLevelOption[]
  frameworks: Record<string, string[]>
}

export interface EnrolledLanguageProfile {
  language: string
  language_name: string
  native_name: string
  flag_emoji: string
  framework: string
  level: string
  daily_minutes: number
  daily_lessons_target: number
  daily_reviews_target: number
  preferred_activities: string[]
  goal: string
  is_active: boolean
  curriculum_slug: string | null
  curriculum_title: string | null
  completed_lessons_count: number
  vocab_tracked: number
  vocab_due: number
  vocab_mastered: number
  last_activity_at: string | null
}

export interface LearnerProfileResponse {
  active_language: string | null
  enrolled_languages: EnrolledLanguageProfile[]
  available_languages: AvailableLanguageProfile[]
  allowed_activities: string[]
}

export interface ContinueLearningItem {
  kind: 'resume_lesson' | 'start_next_lesson'
  lesson_id: number
  title: string
  curriculum_title: string
  language_code: string
  level_code: string
  current_section: string
  draft_answers_count: number
  estimated_minutes: number
  last_activity_at: string | null
  reason: string
  link: string
}

export interface StudyPlanTask {
  id: string
  kind: string
  title: string
  reason: string
  estimated_minutes: number
  completed: boolean
  link: string
}

export interface DailyStudyPlan {
  date: string
  daily_minutes_target: number
  minutes_today: number
  daily_lessons_target: number
  lessons_completed_today: number
  daily_reviews_target: number
  reviews_completed_today: number
  tasks: StudyPlanTask[]
  note: string
}

export interface JourneyRecommendationFactor {
  key: string
  label: string
  weight: number
  raw: number
  points: number
}

export interface JourneyRecommendationItem {
  id: string
  category: string
  priority: 'high' | 'medium' | 'low'
  priority_rank: number
  score: number
  title: string
  reason: string
  estimated_minutes: number
  link: string
  language_code: string
  level_code: string
  factors: JourneyRecommendationFactor[]
}

export interface UnifiedPathLesson {
  id: number
  slug: string
  title: string
  skill_focus: string
  estimated_minutes: number
  exercises_count: number
  status: 'not_started' | 'in_progress' | 'completed' | 'review_recommended' | 'unavailable'
  best_score: number
  attempts_count: number
  mistakes_count: number
  has_saved_session: boolean
  saved_section: string | null
  link: string
}

export interface UnifiedPathUnit {
  id: number
  title: string
  completed_lessons: number
  total_lessons: number
  completion_percent: number
  has_unit_assessment: boolean
  unit_assessment_link: string | null
  lessons: UnifiedPathLesson[]
}

export interface UnifiedPathModule {
  id: number
  title: string
  completed_lessons: number
  total_lessons: number
  completion_percent: number
  has_module_assessment: boolean
  module_assessment_link: string | null
  units: UnifiedPathUnit[]
}

export interface UnifiedLearningPathResponse {
  language_code: string
  language_name: string
  level_code: string
  framework: string
  curriculum: {
    id: number
    slug: string
    title: string
    estimated_hours: number
    has_final_assessment: boolean
    final_assessment_link: string | null
  } | null
  has_content: boolean
  total_lessons: number
  completed_lessons: number
  in_progress_lessons: number
  review_recommended_lessons: number
  completion_percent: number
  next_lesson: (UnifiedPathLesson & { unit_title?: string; module_title?: string }) | null
  modules: UnifiedPathModule[]
  proficiency_disclaimer: string
  empty_reason: string | null
}

export interface JourneySkillMetric {
  skill: string
  label: string
  accuracy_percent: number | null
  questions_attempted: number
  status: 'weak' | 'fair' | 'strong' | 'insufficient' | 'not_assessed'
  assessment_basis: string
  note: string
}

export interface JourneyAnalyticsResponse {
  language_code: string
  level_code: string
  completion: {
    completed_lessons: number
    total_lessons: number
    completion_percent: number
    disclaimer: string
  }
  accuracy: {
    exercises_attempted: number
    correct_answers: number
    incorrect_answers: number
    accuracy_percent: number | null
    insufficient_data: boolean
  }
  estimated_mastery: {
    estimated_mastery_percent: number | null
    insufficient_data: boolean
    confidence: 'insufficient' | 'low' | 'moderate'
    evidence: {
      graded_questions: number
      min_graded_questions: number
      completed_lessons: number
      tracked_vocab: number
    }
    formula: string
    note: string
  }
  assessed_proficiency: {
    source: string
    estimated_level: string
    assessed_at: string
    correct: number
    total: number
    note: string
  } | null
  vocabulary: {
    learned: number
    mastered: number
    due: number
    average_mastery_score: number | null
  }
  skills: JourneySkillMetric[]
  performance_by_topic: {
    topic: string
    correct: number
    total: number
    accuracy_percent: number | null
  }[]
  recent_performance: {
    type: string
    title: string
    score_percent: number | null
    correct: number | null
    total: number | null
    at: string
  }[]
  as_of_date: string
}

export interface ReviewCenterSummary {
  due_vocabulary_count: number
  incorrect_exercises_count: number
  recent_mistakes_count: number
  recommended_lesson_reviews_count: number
  reviews_today: number
  daily_reviews_target: number
  daily_review_goal_met: boolean
}

export interface ReviewCenterResponse {
  language_code: string
  summary: ReviewCenterSummary
  scheduled_srs_due: VocabularyEntryItem[]
  optional_practice_vocab: VocabularyEntryItem[]
  incorrect_exercises: {
    lesson_id: number
    lesson_title: string
    exercise_id: number | null
    exercise_type: string
    prompt: string
    expected: unknown
    explanation: string
    submitted_at: string
    link: string
  }[]
  recent_mistakes: {
    id: number
    category: string
    level_code: string
    lesson_id: number | null
    lesson_title: string | null
    prompt_snippet: string
    mistake_detail: string
    expected_answer: string
    created_at: string
    link: string
  }[]
  recommended_lesson_reviews: {
    lesson_id: number
    title: string
    level_code: string
    skill_focus: string
    status: string
    best_score: number
    reason: string
    link: string
  }[]
  weak_topics: {
    topic: string
    label: string
    signal_count: number
    source: string
    reason: string
  }[]
  review_history: {
    type: string
    title: string
    status: string
    mastery_score: number
    reviewed_at: string
  }[]
  modes_note: {
    scheduled_review: string
    optional_practice: string
    lesson_review: string
  }
}

export interface LessonSessionState {
  lesson_id: number
  language_code: string
  exists: boolean
  current_section: string
  current_exercise_index: number
  draft_answers: Record<string, unknown>
  session_status: string
  revision: number
  content_hash: string
  content_changed: boolean
  last_activity_at: string | null
  server_progress: {
    status: string
    best_score: number
    attempts_count: number
  }
}

export interface JourneyOverviewResponse {
  has_enrolled_language: boolean
  active_language: string | null
  active_goal?: {
    language: string
    framework: string
    level: string
    daily_minutes: number
    daily_lessons_target: number
    daily_reviews_target: number
    preferred_activities: string[]
    goal: string
  }
  profile: LearnerProfileResponse
  continue_learning: ContinueLearningItem | null
  daily_study_plan: DailyStudyPlan
  recommendations: JourneyRecommendationItem[]
  recommendation_meta: {
    algorithm: string
    weights: Record<string, number>
  }
  path_summary: UnifiedLearningPathResponse | null
  review_summary: ReviewCenterSummary | null
  analytics_snapshot: JourneyAnalyticsResponse | null
  recent_activity: {
    type: string
    title: string
    score_percent: number | null
    correct: number | null
    total: number | null
    at: string
  }[]
}
