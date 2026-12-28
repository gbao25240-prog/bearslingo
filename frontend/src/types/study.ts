export interface Word { id: string; word: string; reading: string; pos: string; meaning: string; example: string; example_vi: string; note: string; favorite: boolean; due: boolean }
export interface Grammar { title: string; explain: string; examples: string[]; completed: boolean; questions: { type: 'choice'|'fill'|'order'|'translate'|'match'; prompt: string; options: string[]; targets?: string[] }[] }
export interface StudyData { topic: string | null; words: Word[]; grammar: Grammar | null }
export interface Result { score: number; total: number; results: { correct: boolean; answer: string; why: string }[] }
export interface Progress { languages: { language: string; words: number; grammar: number }[]; history: { id: number; language: string; kind: string; ref: string; score: number; total: number; created_at: string }[] }
