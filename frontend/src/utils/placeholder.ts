import type { LanguageTrack } from '../types/language'
/* Dữ liệu mẫu, chưa lấy từ backend */
export const TRACKS: LanguageTrack[] = [
  { name: 'Tiếng Anh', framework: 'CEFR', levels: ['A1','A2','B1','B2','C1','C2'] },
  { name: 'Tiếng Trung', framework: 'HSK 2.0', levels: ['1','2','3','4','5','6'] },
  { name: 'Tiếng Nhật', framework: 'JLPT', levels: ['N5','N4','N3','N2','N1'] },
  { name: 'Tiếng Hàn', framework: 'TOPIK', levels: ['I: 1','I: 2','II: 3','II: 4','II: 5','II: 6'] },
  { name: 'Tiếng Pháp', framework: 'CEFR (DELF, DALF)', levels: ['A1','A2','B1','B2','C1','C2'] },
  { name: 'Tiếng Đức', framework: 'CEFR', levels: ['A1','A2','B1','B2','C1','C2'] },
  { name: 'Tiếng Tây Ban Nha', framework: 'CEFR (DELE)', levels: ['A1','A2','B1','B2','C1','C2'] },
]
