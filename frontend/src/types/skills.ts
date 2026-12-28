export interface Exercise { id: string; title: string; lines: string[]; questions: { type: 'choice'|'fill'; prompt: string; options: string[] }[] }
export interface Task { id: string; kind: string; prompt: string; draft: string }
export interface Skills { listening: Exercise[]; reading: Exercise[]; writing: Task[] }
export interface Written { checks: { name: string; ok: boolean }[] }
export interface SkillStat { language: string; level: string; skill: string; attempts: number; average: number; history: { id: number; score: number; total: number; text: string; created_at: string }[] }
