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
    learning_objectives?: string[]
    introduction?: string
    kana_table?: Array<{
      row: string
      chars: string[]
    }>
    kanji_list?: Array<{
      char: string
      meaning: string
      on?: string
      kun?: string
      examples?: string[]
      note?: string
    }>
    vocabulary?: Array<{
      word: string
      reading?: string
      pos?: string
      meaning: string
      example?: string
      example_vi?: string
      collocations?: string[]
      context?: string
      common_mistake?: string
      confusable_with?: string
    }>
    grammar?: Array<{
      title: string
      formula?: string
      explanation?: string
      conditions?: string
      affirmative?: string | string[]
      negative?: string | string[]
      question?: string | string[]
      comparison?: string
      usage?: string
      examples?: string[]
      common_mistakes?: string[]
    }>
    reading?: {
      title?: string
      context?: string
      text?: string
      passage?: string
      translation?: string
      translation_hint?: string
      key_vocabulary?: Array<{ word: string; meaning: string }>
      vocabulary_highlights?: string[]
      strategy_tips?: string[]
      comprehension_questions?: string[]
    }
    listening?: {
      audio_status?: 'tts_only' | 'studio_audio' | string
      audio_source?: string
      audio_notice?: string
      audio_note?: string
      playback_speed_hint?: string
      scenario?: string
      transcript?: string
      transcript_vi?: string
      audio_text?: string
      script?: string[]
      speaker_notes?: string
      key_expressions?: string[]
      key_phrases?: string[]
      listening_strategy?: string
    }
    speaking?: {
      topic?: string
      prompt?: string
      model_response?: string
      pronunciation_tips?: string[]
      scenario?: string
      situation?: string
      objective?: string
      useful_phrases?: string[]
      useful_expressions?: string[]
      prompts?: string[]
      sample_dialogue?: string[]
      guided_task?: string
      independent_task?: string
      evaluation_criteria?: string[]
      pronunciation_focus?: string
      tips?: string
    }
    writing?: {
      task?: string
      prompt?: string
      objective?: string
      word_count_target?: string
      instructions?: string
      structure_guide?: string[]
      structure?: string[]
      key_language?: string[]
      checklist?: string[]
      sample_answer?: string
      sample_vi?: string
      rubric?: string[]
      common_errors?: string[]
    }
    guided_practice?: {
      title?: string
      steps?: string[]
      worked_example?: string
    }
    independent_practice?: {
      title?: string
      task?: string
      self_check?: string[]
    }
    summary?: string[]
    knowledge_connection?: {
      previous?: string
      next?: string
    }
  }
  curriculum: { id: number; slug: string; title: string; language_code: string; level_code?: string }
  module: { id: number; title: string } | null
  unit: { id: number; title: string } | null
  navigation?: {
    prev_lesson: { id: number; slug: string; title: string } | null
    next_lesson: { id: number; slug: string; title: string } | null
    lesson_index: number
    total_lessons_in_curriculum: number
    unit_id: number | null
    unit_assessment_count: number
    is_last_in_unit: boolean
  }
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
