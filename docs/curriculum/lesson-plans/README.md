# Standardized Lesson Plan Specification (BEARLINGO)

Mọi giáo án biên soạn mới cho BEARLINGO **chỉ được viết sau khi cấp độ đã có trong `curriculum-maps/`** và phải ánh xạ 1-1 vào JSONB `curriculum_lessons.content` của PostgreSQL.

## Cấu trúc Giáo án Chuẩn 6 Kỹ năng (Áp dụng cho mọi ngôn ngữ)

```yaml
curriculum_slug: "<lang>-<level>-<topic>"
lesson_slug: "<lang>-<level>-<lesson-key>"
skill_focus: "mixed | vocabulary | grammar | reading | listening | speaking | writing"
estimated_minutes: 15-20
status: "draft -> review -> published"
objective: "1 câu mục tiêu đầu ra đo lường được bằng tiếng Việt (tối thiểu 10 ký tự)."
```

### 1. Vocabulary (`content.vocabulary[]` — 3 đến 8 từ cốt lõi/bài)
- `word`: Từ gốc theo đúng chữ viết ngôn ngữ đích (Latinh có dấu / Hán tự / Hiragana-Kanji / Hangul).
- `reading`: Phiên âm chuẩn ngôn ngữ (`IPA` cho EN/FR/DE/ES, `Pinyin` có dấu thanh cho ZH, `Romaji/Kana` cho JA, `Romanization` cho KO).
- `pos`: Từ loại.
- `meaning`: Nghĩa tiếng Việt tự nhiên theo ngữ cảnh bài học.
- `example` & `example_vi`: Câu ví dụ thực tế (tự biên soạn) + bản dịch tiếng Việt tự nhiên.

### 2. Grammar (`content.grammar[]` — 1 đến 2 chủ điểm trọng tâm/bài)
- `title`, `formula`, `usage`, `examples[]`, `common_mistakes[]` (chỉ rõ lỗi chuyển di thường gặp của người Việt).

### 3. Reading (`content.reading`)
- `passage`: Đoạn văn đúng độ khó cấp độ (A1: 40–80 từ; B1–B2: 80–150 từ; C1–C2: 120–220 từ).
- `translation_hint`: Tóm tắt ý chính tiếng Việt (không dịch word-by-word cứng nhắc).

### 4. Listening (`content.listening`)
- `audio_text`: Chuỗi văn bản tối ưu cho phát âm TTS/thu âm.
- `script[]`: Lời thoại tách dòng theo vai nói để bật/tắt Transcript.
- `speaker_notes`: Ghi chú trọng âm, nối âm hoặc thanh điệu cần chú ý.

### 5. Speaking (`content.speaking`)
- `topic`, `prompts[]`, `sample_dialogue[]`, `tips` (liên kết trực tiếp sang `/ai-tutor?lang=<code>&topic=<title>`).

### 6. Writing (`content.writing`)
- `prompt`, `instructions`, `sample_answer`, `rubric[]` (3 tiêu chí tự đánh giá rõ ràng).

## Yêu cầu bắt buộc trước khi chuyển từ `review` sang `published`
1. Phải có ít nhất **2 bài tập thực hành** bám sát mục tiêu bài học (có đáp án + giải thích tiếng Việt).
2. Vượt qua `POST /api/v1/admin/curriculum/curricula/{id}/validate` với `0` lỗi.
3. Ghi rõ trạng thái: `Verified (Automated)` và đánh dấu `SME Review Required` nếu thuộc nhóm trung–cao cấp.
