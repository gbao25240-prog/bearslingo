export type AudioSourceType = 'native_recorded' | 'licensed_external' | 'browser_tts' | 'text_only'
export type AudioQualityStatus = 'verified' | 'draft' | 'fallback_tts' | 'needs_native_recording'

export type ListeningActivityType =
  | 'vocabulary_listening'
  | 'phrase_recognition'
  | 'dialogue_comprehension'
  | 'short_passage'
  | 'dictation_fill_blank'

export type PronunciationPracticeMode = 'speech_recognition' | 'self_recording' | 'shadowing_fallback'

export interface AudioAssetInfo {
  id: number
  asset_key: string
  language_code: string
  source_type: AudioSourceType
  source_label: string
  is_native_audio: boolean
  provider: string
  audio_url: string | null
  voice_name: string
  accent: string
  speech_lang: string
  duration_seconds: number | null
  license_info: string
  quality_status: AudioQualityStatus
  transcript: string | null
  transcript_translation: string | null
}

export interface ListeningQuestion {
  id: string
  type: 'multiple_choice' | 'word_recognition' | 'fill_blank'
  prompt: string
  options: string[]
  hint: string
}

export interface ListeningActivityProgress {
  attempts_count: number
  best_score: number | null
  completed: boolean
}

export interface ListeningRecentAttempt {
  id: number
  score: number
  total: number
  score_percent: number
  passed: boolean
  created_at: string
}

export interface ListeningActivityItem {
  id: number
  slug: string
  language_code: string
  level_id: number | null
  difficulty_level: string
  difficulty_rank: number
  lesson_id: number | null
  title: string
  topic: string
  activity_type: ListeningActivityType
  listening_skill: string
  transcript_policy: 'after_submit' | 'after_first_play' | 'always_available'
  transcript_unlocked: boolean
  instructions: string
  listening_tips: string
  estimated_minutes: number
  questions_count: number
  audio_asset: AudioAssetInfo | null
  user_progress: ListeningActivityProgress
  questions?: ListeningQuestion[]
  recent_attempts?: ListeningRecentAttempt[]
}

export interface ListeningListResponse {
  total: number
  page: number
  page_size: number
  has_more: boolean
  items: ListeningActivityItem[]
}

export interface ListeningPlaybackCue {
  activity_id: number
  source_type: AudioSourceType
  source_label: string
  audio_url: string | null
  speech_lang: string
  speech_segments: string[]
  recommended_rates: number[]
}

export interface ListeningQuestionResult {
  question_id: string
  given: string
  correct: boolean
  correct_answer: string
  explanation: string
}

export interface ListeningSubmitResponse {
  attempt_id: number
  activity_id: number
  score: number
  total: number
  score_percent: number
  passed: boolean
  xp_awarded: number
  idempotent_replay: boolean
  results: ListeningQuestionResult[]
  transcript_unlocked: boolean
  transcript: string
  transcript_translation: string
}

export interface MinimalPairItem {
  a: string
  b: string
  note: string
}

export interface SubstitutedToken {
  expected: string
  heard: string
}

export interface PronunciationRecentAttempt {
  id: number
  practice_mode: PronunciationPracticeMode
  recognized_text: string | null
  match_ratio: number | null
  self_rating: number | null
  missing_tokens: string[]
  substituted_tokens: SubstitutedToken[]
  feedback_summary: string
  created_at: string
}

export interface PronunciationItemData {
  id: number
  slug: string
  language_code: string
  level_id: number | null
  difficulty_level: string
  difficulty_rank: number
  lesson_id: number | null
  title: string
  target_text: string
  pronunciation_guide: string
  meaning_vi: string
  focus_category: string
  coaching_notes: string
  common_errors: string
  minimal_pairs: (string | MinimalPairItem)[]
  topic: string
  speech_lang: string
  audio_asset: AudioAssetInfo | null
  stt_disclaimer: string
  user_progress: {
    attempts_count: number
    best_stt_match_ratio: number | null
    practiced: boolean
  }
  recent_attempts?: PronunciationRecentAttempt[]
}

export interface PronunciationListResponse {
  total: number
  page: number
  page_size: number
  has_more: boolean
  items: PronunciationItemData[]
}

export interface PronunciationAttemptResponse {
  attempt_id: number
  item_id: number
  practice_mode: PronunciationPracticeMode
  assessment_type: 'stt_lexical_match' | 'self_practice_fallback'
  recognized_text: string | null
  match_ratio: number | null
  self_rating: number | null
  missing_tokens: string[]
  substituted_tokens: SubstitutedToken[]
  feedback_summary: string
  disclaimer: string
  xp_awarded: number
  idempotent_replay: boolean
}

export interface LessonListeningPronunciationResponse {
  lesson_id: number
  lesson_title: string
  language_code: string
  level_code: string
  listening_directly_linked: boolean
  pronunciation_directly_linked: boolean
  listening_activities: ListeningActivityItem[]
  pronunciation_items: PronunciationItemData[]
}

export interface ListeningWeakArea {
  domain: 'listening' | 'pronunciation_stt'
  language_code: string
  skill_or_focus: string
  average_percent: number
  attempts: number
}

export interface ListeningRecommendedReview {
  type: 'listening' | 'pronunciation'
  id: number
  language_code: string
  level: string
  title: string
  reason: string
}

export interface ListeningProgressSummary {
  listening_attempts: number
  listening_activities_completed: number
  listening_accuracy: number | null
  pronunciation_attempts: number
  pronunciation_items_practiced: number
  weak_areas: ListeningWeakArea[]
  recommended_reviews: ListeningRecommendedReview[]
}
