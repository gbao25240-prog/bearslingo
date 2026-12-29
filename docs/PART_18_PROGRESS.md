# BEARLINGO PART 18 — MULTILINGUAL AI TUTOR & LISTENING SYSTEM REPORT

- **Ngày hoàn thành**: `2026-12-29`
- **Trạng thái Production**: **Không thay đổi** (chưa chạy migration trên Neon production, chưa deploy Vercel, chưa commit/push).
- **Tổng kết nghiệm thu**: **PASS** (102/102 backend tests PASS, frontend `tsc --noEmit && vite build` PASS, `41/41` content validator PASS; các giới hạn về audio TTS trình duyệt và chưa chấm phát âm âm học được ghi nhận minh bạch).

---

## 1. Tổng quan Part 18
Part 18 giải quyết hạn chế lớn nhất được ghi nhận từ Part 17: mở rộng **AI Tutor** từ phạm vi chỉ hỗ trợ English A1 thành hệ thống **AI Tutor đa ngôn ngữ thực sự cho toàn bộ 7 ngôn ngữ × 41 cấp độ** theo đúng chuẩn riêng từng ngôn ngữ (CEFR / HSK 2.0 / JLPT / TOPIK), đồng thời tích hợp **bộ nhớ tiến độ & lỗi sai học tập (`user_learning_mistakes`)**, mở rộng **Listening Practice & Assessment cho đủ cả 7 ngôn ngữ**, và bổ sung **Speaking Support** trung thực về phạm vi đánh giá.

---

## 2. Kiến trúc Trước & Sau Thay đổi

| Thành phần | Trước Part 18 (Part 10–17) | Sau Part 18 |
| --- | --- | --- |
| **Phạm vi AI Tutor** | Khóa cứng `SUPPORTED_CEFR_LEVELS = ("A1",)`, chỉ English A1 | Hỗ trợ **7 ngôn ngữ × 41 cấp độ** xác thực trực tiếp từ bảng `languages` & `proficiency_levels` (tôn trọng CEFR, HSK 2.0, JLPT, TOPIK); giữ nguyên 100% tương thích ngược cho hợp đồng English A1 cũ |
| **Chế độ AI Tutor** | 5 chế độ (`chat, learning, conversation, writing, vocabulary`) | 7 chế độ Part 18 (`explain, practice, conversation, correct, vocabulary, grammar, lesson_assistant`) + giữ nguyên 5 chế độ cũ |
| **Ngữ cảnh & Bộ nhớ học tập** | Chỉ đọc `LessonProgress` cũ của English A1 | Đọc trực tiếp `Curriculum`, `CurriculumLesson`, `UserCurriculumEnrollment`, `UserCurriculumLessonProgress`, và bảng mới `user_learning_mistakes` theo từng `(user_id, language_code)` |
| **Listening Coverage** | Chỉ có `2` câu `listening_comprehension` (chỉ English A1) | Thêm `7` bài Listening thực tế + `21` câu chấm điểm server-side phủ đủ **7/7 ngôn ngữ** (`en, zh, ja, ko, fr, de, es`), nâng tổng DB lên `105` bài học / `457` bài tập |
| **Audio & Speaking** | Nút phát TTS đơn giản, chưa có Speaking feedback | TTS trình duyệt có chọn tốc độ (`0.75x / 0.9x / 1.0x`), trạng thái lỗi/fallback, gắn nhãn trung thực `web_speech_tts`; hỗ trợ Web Speech Recognition (bật/tắt + fallback gõ chữ) + endpoint `/ai-tutor/speaking/feedback` đánh dấu `pronunciation_evaluated: false` |

---

## 3. Danh sách File được Thêm
1. `backend/alembic/versions/i7d1a53b0f64_part18_multilingual_ai_tutor.py` — Migration mở rộng `ai_conversations` + tạo bảng `user_learning_mistakes` (có `downgrade()` đầy đủ).
2. `backend/app/services/curriculum_packs/part18_listening.py` — 7 bài học Listening & 21 câu hỏi nghe hiểu cho đủ 7 ngôn ngữ.
3. `backend/tests/test_part18_multilingual_ai_listening.py` — 11 test tự động (7 ngôn ngữ, 7 chế độ, framework validation, listening 7 ngôn ngữ, mistake tracking & isolation, speaking disclaimer).
4. `docs/PART_18_PROGRESS.md` — Tài liệu báo cáo nghiệm thu Part 18 (tệp này).

## 4. Danh sách File được Sửa
1. `backend/app/models/ai_tutor.py` — Bổ sung cột đa ngôn ngữ trên `AIConversation`, mở rộng `VALID_MODES`, thêm model `UserLearningMistake`.
2. `backend/app/services/ai_tutor.py` — Thiết kế lại `build_learner_context()`, `build_system_prompt()`, `resolve_language_and_level()`, `record_exercise_mistakes()`, 10 chủ đề hội thoại, phân tầng độ khó theo 41 cấp độ.
3. `backend/app/api/ai_tutor.py` — Mở rộng `/status`, `/conversations` (đa ngôn ngữ + phân trang + lọc ngôn ngữ), `/writing/check`, `/vocabulary/practice`; thêm `/mistakes` và `/speaking/feedback`.
4. `backend/app/services/curriculum.py` — Tự động ghi nhận câu làm sai vào `user_learning_mistakes` trong savepoint an toàn khi nộp bài học.
5. `backend/app/api/curriculum.py` — Thêm `GET /api/v1/curriculum/listening` lọc theo ngôn ngữ & cấp độ (không lộ `correct_answer`).
6. `backend/app/services/curriculum_packs/part16_groups/__init__.py` & `backend/app/services/curriculum_seed.py` — Hợp nhất seed idempotent cho gói Listening Part 18.
7. `frontend/src/types/aiTutor.ts`, `frontend/src/pages/AiTutor.tsx`, `frontend/src/pages/Curricula.tsx` — Giao diện chọn 7 ngôn ngữ × 41 cấp độ, 7 chế độ AI Tutor, TTS có chỉnh tốc độ, nút micro Speech Recognition + fallback văn bản.

---

## 5. API Mới & API được Mở rộng (Backward-Compatible)
- `GET /api/v1/ai-tutor/status?language_code=&level_code=` *(mở rộng)*: trả thêm `multilingual_enabled`, danh mục `7` ngôn ngữ × `41` cấp độ, `enrolled_curricula`, `recent_mistakes_count`, giữ nguyên `cefr_scope="A1"` và `official_a1_words` cho tương thích Part 10.
- `POST /api/v1/ai-tutor/conversations` *(mở rộng)*: hỗ trợ `language_code`, `level_code`, `curriculum_id`, `lesson_id`, 7 chế độ mới và 10 chủ đề hội thoại.
- `GET /api/v1/ai-tutor/conversations?language_code=&mode=&limit=&offset=` *(mở rộng)*: lọc theo ngôn ngữ và phân trang.
- `GET /api/v1/ai-tutor/mistakes` *(mới)*: xem lịch sử lỗi học tập của riêng người dùng hiện tại.
- `POST /api/v1/ai-tutor/speaking/feedback` *(mới)*: nhận xét ngữ pháp, từ vựng & cách diễn đạt tự nhiên từ bản ghi nói/văn bản (`pronunciation_evaluated: false`).
- `GET /api/v1/curriculum/listening` *(mới)*: danh sách bài luyện nghe đã xuất bản trên cả 7 ngôn ngữ.

---

## 6. Database Migration
- Revision: `h6c0f42a9e53` → `i7d1a53b0f64` (`i7d1a53b0f64_part18_multilingual_ai_tutor.py`).
- Đã chạy thành công trên cả DB local `bearlingo` và DB test `bear_test`.
- Bảo toàn 100% dữ liệu bảng cũ; chạy seed lại 2 lần liên tiếp tạo `0` bản ghi trùng.

---

## 7. Kết quả Kiểm thử & Security Audit

| Hạng mục | Trạng thái | Bằng chứng thực tế |
| --- | :---: | --- |
| **Backend Tests (Part 18 mới)** | **PASS** | `11/11` tests trong `test_part18_multilingual_ai_listening.py` PASS (7 ngôn ngữ, 7 chế độ, framework guard, listening 7 ngôn ngữ, mistake isolation, speaking honesty). |
| **Backend Regression Suite (Parts 1–17)** | **PASS** | `pytest -q`: **102 passed, 0 failed** trong `89.17s` (bao gồm toàn bộ `test_ai_tutor.py` English A1 cũ, Curriculum Parts 15–17, Auth, Admin, Gamification, Notifications, Recommendations). |
| **Content Validator (41/41 giáo trình)** | **PASS** | `41/41 PASS`, `105` bài học, `457` bài tập, seed lần 2 tạo `0` bản ghi trùng. |
| **Security & Isolation Audit** | **PASS** | Đã xác minh tự động: (1) User B không đọc được hội thoại/lỗi của User A (`404`/`[]`); (2) Chặn gắn `lesson_id` khác ngôn ngữ (`422`); (3) Chặn cấp độ sai chuẩn (`zh+B2`, `ja+HSK1` → `422`); (4) Không lộ API key trong `/status` hay phản hồi AI; (5) Không lộ `correct_answer` trong `/curriculum/listening` và `/lessons/{id}`; (6) Sanitize control chars & giới hạn context window chống prompt injection. |
| **Frontend TypeScript & Production Build** | **PASS** | `npm run build` (`tsc --noEmit && vite build`): **0 lỗi TS**, build thành công trong `1.32s`. |
| **Live Browser E2E (Micro/TTS thật trên trình duyệt)** | **NOT TESTED** | Chưa chạy kiểm thử tương tác micro/loa trực tiếp trên trình duyệt thật; đã kiểm tra build sạch và xử lý fallback khi API trình duyệt vắng mặt. |
| **Server-side Neural TTS / Acoustic Pronunciation** | **BLOCKED / NOT CONFIGURED** | Hệ thống chưa cấu hình API key cho nhà cung cấp TTS/ASR trả phí phía server; sử dụng Web Speech TTS & Speech Recognition phía trình duyệt làm tầng thực thi hiện tại và gắn nhãn minh bạch. |

---

## 8. Hạn chế còn tồn tại & Hướng phát triển Part 19
1. **Audio & Pronunciation**: Âm thanh Listening hiện dựa vào Web Speech TTS của trình duyệt (phụ thuộc gói giọng nói trên thiết bị người dùng); Speaking chỉ phân tích văn bản/transcript chứ chưa chấm điểm phát âm âm học (phoneme/intonation scoring).
2. **Đề xuất Part 19**: Tích hợp server-side TTS có cache (hoặc bộ audio thu âm bản xứ lưu trên Vercel Blob/R2), chấm điểm phát âm âm học (ASR + Forced Alignment), và bổ sung bài kiểm tra tổng hợp đủ 4 kỹ năng cho các cấp độ trung/cao cấp.
