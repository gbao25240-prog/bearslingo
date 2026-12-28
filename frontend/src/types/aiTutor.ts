export type TutorMode = 'chat' | 'learning' | 'conversation' | 'writing' | 'vocabulary'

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

export interface AiTutorStatus {
  cefr_scope: string
  supported_levels: string[]
  provider_status: {
    available: boolean
    providers: ProviderInfo[]
  }
  usage: UsageInfo
  modes: { id: TutorMode; label: string; description: string }[]
  conversation_topics: { id: string; label: string }[]
  learner_context: {
    lessons_completed: number
    lessons_total: number
    weak_skills: string[]
    due_words: string[]
    placement_level: string | null
    official_a1_words: { word: string; reading: string; meaning: string }[]
    official_a1_grammar: string | null
  }
}

export interface AiConversation {
  id: number
  mode: TutorMode
  cefr_level: string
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
}
