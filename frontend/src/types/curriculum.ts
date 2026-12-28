export interface CurriculumLanguage {
  code: string
  name: string
  native_name: string
  flag_emoji: string
  description: string
  proficiency_system: string
  is_active: boolean
  levels_count: number
  curricula_count: number
  completed_lessons: number
  total_lessons: number
}

export interface ProficiencyLevelItem {
  id: number
  code: string
  name: string
  framework: string
  certificate_note: string
  description: string
  learning_outcomes: string[]
  required_knowledge: string[]
  completion_criteria: string
  sort_order: number
  curricula_count: number
}

export interface CurriculumSummary {
  id: number
  slug: string
  title: string
  description: string
  language_code: string
  language_name: string
  flag_emoji: string
  level_id: number
  level_code: string
  level_name: string
  framework: string
  estimated_hours: number
  modules_count: number
  lessons_count: number
  completed_lessons: number
  progress_percent: number
  enrolled: boolean
}

export interface CurriculumLessonBrief {
  id: number
  slug: string
  title: string
  skill_focus: string
  objective: string
  estimated_minutes: number
  exercises_count: number
  status: 'not_started' | 'in_progress' | 'completed'
  best_score: number
  attempts_count: number
}

export interface CurriculumDetail {
  id: number
  slug: string
  title: string
  description: string
  learning_goals: string[]
  estimated_hours: number
  prerequisites: string
  language: { code: string; name: string; native_name: string; flag_emoji: string; proficiency_system: string } | null
  level: {
    id: number
    code: string
    name: string
    framework: string
    certificate_note: string
    learning_outcomes: string[]
    completion_criteria: string
  } | null
  enrolled: boolean
  enrolled_at: string | null
  completed_at: string | null
  total_lessons: number
  completed_lessons: number
  progress_percent: number
  next_lesson_id: number | null
  final_assessment_count?: number
  quality_checked?: boolean
  modules: Array<{
    id: number
    title: string
    description: string
    objectives: string[]
    sort_order: number
    total_lessons: number
    completed_lessons: number
    progress_percent: number
    assessment_questions_count: number
    units: Array<{
      id: number
      title: string
      description: string
      unit_assessment_count?: number
      lessons: CurriculumLessonBrief[]
    }>
  }>
}

export interface ExerciseItem {
  id: number
  exercise_type:
    | 'multiple_choice'
    | 'fill_blank'
    | 'matching'
    | 'sentence_ordering'
    | 'true_false'
    | 'reading_comprehension'
    | 'listening_comprehension'
    | 'vocabulary_practice'
    | 'grammar_practice'
  prompt: string
  payload: Record<string, unknown>
  points: number
  sort_order: number
}

export interface LessonDetail {
  id: number
  slug: string
  title: string
  skill_focus: string
  objective: string
  estimated_minutes: number
  content: {
    vocabulary?: Array<{ word: string; reading?: string; pos?: string; meaning: string; example?: string; example_vi?: string }>
    grammar?: Array<{ title: string; formula?: string; usage?: string; examples?: string[]; common_mistakes?: string[] }>
    reading?: { passage: string; translation_hint?: string }
    listening?: { audio_text: string; script?: string[]; speaker_notes?: string }
    speaking?: { topic: string; prompts?: string[]; sample_dialogue?: string[]; tips?: string }
    writing?: { prompt: string; instructions?: string; sample_answer?: string; rubric?: string[] }
  }
  curriculum: { id: number; slug: string; title: string; language_code: string }
  module: { id: number; title: string } | null
  unit: { id: number; title: string } | null
  progress: {
    status: string
    best_score: number
    attempts_count: number
    time_spent_seconds: number
    completed_at: string | null
  }
  exercises: ExerciseItem[]
  recent_submissions: Array<{
    id: number
    score_percent: number
    correct_count: number
    total_questions: number
    passed: boolean
    submitted_at: string
  }>
}

export interface ExerciseSubmissionResult {
  submission_id: number
  idempotent_replay: boolean
  total_questions: number
  correct_count: number
  score_percent: number
  passed: boolean
  lesson_completed?: boolean
  newly_completed?: boolean
  answers_detail: Array<{
    exercise_id: number
    exercise_type: string
    prompt: string
    submitted: unknown
    correct: boolean
    expected: unknown
    explanation: string
  }>
  submitted_at: string
}

export interface UserCurriculumProgressSummary {
  enrolled_curricula_count: number
  completed_lessons_count: number
  in_progress_lessons_count: number
  average_score_percent: number
  total_time_minutes: number
  skill_breakdown: Array<{ skill: string; completed: number; average_score: number }>
  review_queue: Array<{ lesson_id: number; title: string; skill_focus: string; best_score: number; status: string }>
}
