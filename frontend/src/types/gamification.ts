export interface GamificationSummary {
  display_name: string
  avatar_url: string | null
  level: number
  total_xp: number
  xp_in_current_level: number
  xp_for_next_level: number
  xp_to_next_level: number
  progress_percent: number
  current_streak: number
  longest_streak: number
  last_activity_date: string | null
  leaderboard_visible: boolean
  achievements_unlocked: number
  achievements_total: number
  challenges_completed: number
  challenges_total: number
}

export interface AchievementItem {
  code: string
  title: string
  description: string
  category: string
  target_value: number
  current_value: number
  xp_reward: number
  unlocked: boolean
  unlocked_at: string | null
}

export interface AchievementView {
  unlocked_count: number
  total_count: number
  items: AchievementItem[]
}

export interface DailyChallengeItem {
  code: string
  title: string
  description: string
  target_value: number
  current_value: number
  xp_reward: number
  status: 'not_started' | 'in_progress' | 'completed'
  completed_at: string | null
  link: string
  starts_at: string
  ends_at: string
}

export interface DailyChallengeView {
  local_date: string
  timezone: string
  starts_at: string
  ends_at: string
  completed_count: number
  total_count: number
  items: DailyChallengeItem[]
}

export interface XPTransactionItem {
  id: number
  source: string
  amount: number
  description: string
  created_at: string
}

export interface XPHistoryView {
  items: XPTransactionItem[]
  total: number
  has_more: boolean
}

export interface LeaderboardEntry {
  rank: number
  display_name: string
  avatar_url: string | null
  level: number
  total_xp: number
  current_streak: number
  is_current_user: boolean
}

export interface LeaderboardView {
  items: LeaderboardEntry[]
  total: number
  has_more: boolean
  current_user_visible: boolean
  current_user_rank: number | null
}
