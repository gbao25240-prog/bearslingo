export type PublishStatus = 'draft' | 'published' | 'archived'

export interface AdminDashboardData {
  window_days: number
  users: { total: number; new: number; active: number }
  content: {
    official_a1_lessons: number
    official_courses: number
    cms_courses: number
    cms_lessons: number
    cms_vocabularies: number
    cms_skill_contents: number
    cms_questions: number
    total_managed_items: number
  }
  learning: {
    total_activities: number
    recent_study_activities: number
    lessons_completed: number
    skill_attempts: number
    placements_completed: number
  }
  ai_tutor: { total_requests: number; recent_requests: number; recent_errors: number }
  gamification: { total_xp_awarded: number; achievements_unlocked: number; active_streaks: number }
  notifications: { total: number; unread: number; reminders_enabled: number }
}

export interface AdminUserItem {
  id: number
  email: string
  display_name: string
  email_verified: boolean
  role: 'user' | 'content_manager' | 'moderator' | 'admin'
  is_active: boolean
  created_at: string
  last_active_at: string | null
}

export interface CMSCourse {
  id: number
  code: string
  language: string
  framework: string
  cefr_level: string
  title: string
  description: string
  status: PublishStatus
  updated_at: string
}

export interface CMSVocab {
  id: number
  language: string
  cefr_level: string
  word: string
  reading: string
  pos: string
  meaning: string
  example: string
  topic: string
  status: PublishStatus
}

export interface CMSSkill {
  id: number
  skill: 'grammar' | 'listening' | 'reading'
  language: string
  cefr_level: string
  title: string
  topic: string
  explanation: string
  audio_url: string
  transcript: string[]
  examples: string[]
  status: PublishStatus
}

export interface CMSQuestion {
  id: number
  bank_type: 'practice' | 'placement'
  language: string
  cefr_level: string
  skill: 'vocabulary' | 'grammar' | 'listening' | 'reading'
  difficulty: number
  prompt: string
  options: string[]
  correct_answer: string
  explanation: string
  status: PublishStatus
}

export interface AuditLogItem {
  id: number
  actor_email: string
  action: string
  target_type: string
  target_id: string
  result: string
  details: Record<string, unknown>
  created_at: string
}
