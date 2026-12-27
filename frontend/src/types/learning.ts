export interface Language { code: string; name: string; frameworks: Record<string, string[]> }
export interface Choice { language: string; framework: string; level: string; daily_minutes: number; goal: string }
export interface Path { level: string; completed: number; total: number; lessons: { key: string; topic: string; unit: string; title: string; status: 'done'|'open'|'locked' }[] }
