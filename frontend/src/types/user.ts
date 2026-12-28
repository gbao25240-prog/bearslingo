export interface User {
  id: number
  email: string
  display_name: string
  avatar_url: string | null
  role: 'user' | 'content_manager' | 'moderator' | 'admin'
  is_active: boolean
  created_at: string
}
