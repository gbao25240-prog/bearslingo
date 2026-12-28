export type NotificationType =
  | 'learning_reminder'
  | 'lesson_completed'
  | 'learning_progress'
  | 'review_suggestion'
  | 'weekly_summary'
  | 'system'

export interface NotificationItem {
  id: number
  type: NotificationType
  title: string
  message: string
  link: string
  meta: Record<string, unknown>
  is_read: boolean
  created_at: string
  read_at: string | null
}

export interface NotificationList {
  items: NotificationItem[]
  unread_count: number
  total: number
  has_more: boolean
}

export interface NotificationPreference {
  in_app_enabled: boolean
  learning_reminder_enabled: boolean
  weekly_summary_enabled: boolean
  preferred_timezone: string
  updated_at: string | null
}

export interface LearningReminder {
  enabled: boolean
  reminder_time: string
  reminder_days: number[]
  timezone: string
  last_sent_local_date: string | null
  updated_at: string | null
}

export interface WeeklySummary {
  week_label: string
  week_start: string
  week_end: string
  timezone: string
  has_activity: boolean
  lessons_completed: number
  total_activities: number
  tracked_minutes: number | null
  study_time_tracked: boolean
  breakdown: {
    vocabulary_reviews: number
    grammar_quizzes: number
    listening: number
    reading: number
    writing: number
    speaking: number
  }
  due_words: number
  weak_skills: string[]
  review_suggestions: string[]
}
