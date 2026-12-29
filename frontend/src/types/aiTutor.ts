export type TutorMode =
  | 'explain'
  | 'practice'
  | 'conversation'
  | 'correct'
  | 'vocabulary'
  | 'grammar'
  | 'lesson_assistant'
  | 'chat'
  | 'learning'
  | 'writing'

export interface ProviderInfo {
  name: string
  model: string
  configured: boolean
  in_cooldown: boolean
  cooldown_remaining_seconds: number
  available: boolean
}

export interface UsageInfo {
  used_today: number
  daily_limit: number
  remaining_today: number
}

export interface AiLanguageLevel {
  code: string
  name: string
  framework: string
}

export interface AiLanguageCatalog {
  code: string
  name: string
  native_name: string
  flag_emoji: string
  proficiency_system: string
  levels: AiLanguageLevel[]
}

export interface EnrolledCurriculumItem {
  id: number
  slug: string
  title: string
  language_code: string
  level_code: string
}

export interface AiMistakeItem {
  category: string
  prompt: string
  expected: string
}

export interface AiTutorStatus {
  cefr_scope: string
  supported_levels: string[]
  multilingual_enabled?: boolean
  languages?: AiLanguageCatalog[]
  enrolled_curricula?: EnrolledCurriculumItem[]
  recent_mistakes_count?: number
  provider_status: {
    available: boolean
    providers: ProviderInfo[]
  }
  usage: UsageInfo
  modes: { id: TutorMode; label: string; description: string }[]
  conversation_topics: { id: string; label: string }[]
  learner_context: {
    language_code?: string
    level_code?: string
    framework?: string
    curriculum_title?: string | null
    lessons_completed: number
    lessons_total: number
    weak_skills: string[]
    due_words: string[]
    placement_level: string | null
    official_a1_words: { word: string; reading: string; meaning: string }[]
    official_a1_grammar: string | null
    relevant_vocabulary?: { word: string; reading: string; meaning: string }[]
    relevant_grammar?: string[]
    recent_mistakes?: AiMistakeItem[]
  }
}

export interface AiConversation {
  id: number
  mode: TutorMode
  cefr_level: string
  language_code?: string
  level_code?: string
  curriculum_id?: number | null
  lesson_id?: number | null
  topic: string
  title: string
  created_at: string
  updated_at: string
}

export interface AiMessage {
  id: number
  role: 'user' | 'assistant'
  content: string
  provider: string | null
  model: string | null
  created_at: string
}

export interface AiConversationDetail extends AiConversation {
  messages: AiMessage[]
}

export interface AiTurnResponse {
  conversation: AiConversation
  user_message: AiMessage
  assistant_message: AiMessage
  used_fallback: boolean
  usage: UsageInfo
  pronunciation_evaluated?: boolean
  disclaimer?: string
}
