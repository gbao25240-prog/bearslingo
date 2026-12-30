export type VocabLearningStatus = 'new' | 'learning' | 'reviewing' | 'mastered'
export type VocabStatus = 'draft' | 'review' | 'published' | 'archived'
export type VocabReviewRating = 'again' | 'hard' | 'good' | 'easy'
export type LessonVocabRole = 'required' | 'extension' | 'reading_highlight' | 'review'

export interface VocabularyUserState {
  is_favorite: boolean
  learning_status: VocabLearningStatus
  mastery_score: number
  review_interval_days: number
  next_review_at: string | null
  last_reviewed_at: string | null
  correct_count: number
  incorrect_count: number
  consecutive_correct: number
  is_due: boolean
}

export interface VocabularyLessonContext {
  link_id: number
  lesson_id: number
  teaching_order: number
  role: LessonVocabRole
  context_note: string
}

export interface VocabularyLinkedLesson {
  link_id: number
  lesson_id: number
  lesson_slug: string
  lesson_title: string
  curriculum_slug: string
  curriculum_title: string
  level_code: string
  teaching_order: number
  role: LessonVocabRole
  context_note: string
}

export interface VocabularyEntryItem {
  id: number
  canonical_key: string
  language_code: string
  level_id: number | null
  difficulty_level: string
  difficulty_rank: number
  word: string
  normalized_word: string
  meaning: string
  pos: string
  sense_key: string
  pronunciation: string
  phonetic: string
  example_sentence: string
  example_translation: string
  collocations: string[]
  language_metadata: Record<string, string | undefined>
  topic: string
  source_type: string
  status: VocabStatus
  user_state: VocabularyUserState
  lesson_context?: VocabularyLessonContext
  lessons?: VocabularyLinkedLesson[]
  created_at: string | null
  updated_at: string | null
}

export interface VocabularyListResponse {
  total: number
  page: number
  page_size: number
  has_more: boolean
  items: VocabularyEntryItem[]
}

export interface LessonVocabularyResponse {
  lesson_id: number
  lesson_slug: string
  lesson_title: string
  total: number
  items: VocabularyEntryItem[]
}

export interface DueVocabularyResponse {
  total_due: number
  items: VocabularyEntryItem[]
}

export interface UserVocabularyStatesResponse {
  summary: {
    tracked: number
    favorites: number
    mastered: number
    due: number
  }
  total: number
  page: number
  page_size: number
  has_more: boolean
  items: VocabularyEntryItem[]
}

export interface VocabularyReviewResponse {
  vocabulary_id: number
  rating: VocabReviewRating
  idempotent_replay?: boolean
  user_state: VocabularyUserState
}

export interface LessonSearchOption {
  id: number
  slug: string
  title: string
  language_code: string
  level_code: string
}
