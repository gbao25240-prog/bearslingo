export interface Attempt { id: number; language: string; framework: string; levels: string[]; answered: number; total: number; created_at: string
  question?: { id: string; skill: string; prompt: string; audio: string; options: string[] } | null
  result: { overall: number; skills: Record<string, { level: number; correct: number; total: number }>; review: { prompt: string; audio: string; choice: string; answer: string; correct: boolean; why: string }[] } | null }
