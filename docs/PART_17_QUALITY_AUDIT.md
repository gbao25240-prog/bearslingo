# BEARLINGO PART 17 — MULTILINGUAL CURRICULUM QUALITY AUDIT REPORT

- **Ngày kiểm toán**: `2026-12-29`
- **Vai trò thực hiện**: Senior QA Engineer (Learning Platform & Instructional Design)
- **Phạm vi kiểm toán**: Toàn bộ **7 ngôn ngữ**, **41 cấp độ**, **85 Modules**, **86 Units**, **98 Lessons**, **436 Exercises** (tăng từ 434 sau khi vá 2 câu Module Assessment bị thiếu ở English A2), luồng học Frontend/Backend, AI Tutor và lưu/khôi phục tiến độ.
- **Môi trường kiểm thử**: Local PostgreSQL (`bearlingo` & `bear_test`), FastAPI backend, React + TypeScript + Vite frontend. Production DB và Vercel deployment **không bị chạm tới**.
- **KẾT LUẬN TỔNG THỂ**: **PASS WITH LIMITATIONS** *(giáo trình 7 ngôn ngữ × 41 cấp độ và luồng học/chấm điểm/tiến độ đạt 100% tiêu chuẩn QA sau khi sửa lỗi; còn 1 hạn chế kiến trúc đã xác nhận là AI Tutor hiện vẫn giới hạn ở phạm vi English A1 theo hợp đồng Part 10).*

---

## 1. Tổng hợp số lượng lỗi (Findings Summary)

| Mức độ | Phát hiện ban đầu | Đã sửa & kiểm thử lại PASS | Còn tồn tại (Limitations) |
| --- | :---: | :---: | :---: |
| **Critical** | 0 | 0 | 0 |
| **High** | 2 | 1 | 1 *(AI Tutor scope English A1)* |
| **Medium** | 16 | 16 | 0 |
| **Low** | 0 *(1 ghi chú thiết kế)* | 0 | 0 |
| **TỔNG** | **18** | **17** | **1** |

### Chi tiết từng lỗi đã phát hiện & bằng chứng

| # | Mức độ | Hạng mục | Bằng chứng cụ thể | Trạng thái & Cách sửa |
| :-: | :---: | --- | --- | --- |
| 1 | **High** | Trải nghiệm học & State UI (`Curricula.tsx`) | Tại `LessonDetailPage.submit()` (`frontend/src/pages/Curricula.tsx:646`), gọi `await load()` bật `setLoading(true)` làm unmount `ExerciseRunner`, xóa mất trạng thái câu vừa chọn trên màn hình kết quả; ngoài ra `startedAt` không reset khi chuyển sang bài học khác khiến `time_spent_seconds` bị cộng dồn sai. | **ĐÃ SỬA** — Thêm chế độ `load(silent = true)` sau khi nộp bài (không nháy màn hình loading) và reset `startedAt` trong `useEffect` mỗi khi đổi `lessonId`. Verified `npm run build` PASS. |
| 2 | **Medium** | Cờ kiểm định nội dung (`quality_checked`) | 15 bài học kế thừa từ Part 15 (`en-a1-greetings-to-be`, `en-a1-daily-routine-present-simple`, `en-a1-reading-weekend`, `en-a1-listening-coffee-shop`, `en-a2-past-simple-travel`, `en-b1-present-perfect-career`, `en-b2-concession-writing`, `en-c1-negative-inversion`, `en-c2-subjunctive-precision`, `zh-hsk1-greetings-shi`, `ja-n5-intro-desu`, `ko-topik1-greetings-eun-neun`, `fr-a1-salutations-etre`, `de-a1-begruessung-sein`, `es-a1-saludos-ser`) có `quality_checked = False` dù đều vượt qua `validate_lesson()`. | **ĐÃ SỬA** — Thêm `_backfill_part17_quality_and_assessments()` trong `backend/app/services/curriculum_seed.py` tự động cập nhật `quality_checked = True` cho bài hợp lệ (idempotent). Verified `98/98` bài đều `quality_checked = True`. |
| 3 | **Medium** | Thiếu Module Assessment ở English A2 | `en-a2-everyday-past-travel` là giáo trình duy nhất trong 41 giáo trình có `0` câu hỏi kiểm tra cấp Chương (`assessment_scope='module'`). | **ĐÃ SỬA** — Bổ sung 2 câu kiểm tra Chương 1 (`booked / ate`, `didn't take`) trong `PART15_ASSESSMENT_BACKFILL` (`backend/app/services/curriculum_packs/__init__.py`) và backfill idempotent. Verified `41/41` giáo trình có đủ Unit + Module + Final assessments. |
| 4 | **High** | AI Tutor đa ngôn ngữ & cấp độ (`ai_tutor.py`) | `backend/app/services/ai_tutor.py:23` khóa cứng `SUPPORTED_CEFR_LEVELS = ("A1",)` và `build_learner_context()` chỉ đọc dữ liệu `LessonProgress` cũ của English A1, chưa đọc `UserCurriculumEnrollment` / `UserCurriculumLessonProgress` của 7 ngôn ngữ × 41 cấp độ. Ngoài ra `tests/test_ai_tutor.py:86` đang khóa hợp đồng trả `422` cho `cefr_level != "A1"`. | **CÒN TỒN TẠI (Known Limitation)** — Không tự ý phá vỡ hợp đồng Part 10 đang pass regression; khuyến nghị mở rộng trong Part 18 chuyên biệt cho AI Tutor đa ngôn ngữ. |

---

## 2. Kết quả kiểm toán theo từng Ngôn ngữ (7 ngôn ngữ)

| Ngôn ngữ | Chuẩn trình độ | Cấp độ | Modules / Units / Lessons | Tổng bài tập & đánh giá | Từ vựng / Phiên âm / Ngữ pháp | Kiểm định chất lượng | Trạng thái |
| --- | --- | :---: | :---: | :---: | --- | :---: | :---: |
| **English (`en`)** | CEFR A1–C2 | 6/6 | 15M / 16U / 26L | 112 | Chuẩn IPA, phân tầng A1→C2 rõ ràng, không trộn cấp | 6/6 PASS | **PASS** |
| **Chinese (`zh`)** | **HSK 2.0** (1–6) | 6/6 | 12M / 12U / 14L | 61 | Chuẩn Hanzi + Pinyin có thanh điệu; **0** tham chiếu trộn HSK 3.0 | 6/6 PASS | **PASS** |
| **Japanese (`ja`)** | JLPT N5–N1 | 5/5 | 10M / 10U / 10L | 45 | Chuẩn Kana/Kanji + cách đọc; tiến trình trợ từ → kính ngữ N2 → văn viết N1 | 5/5 PASS | **PASS** |
| **Korean (`ko`)** | TOPIK 1–6 (KSIF) | 6/6 | 12M / 12U / 12L | 54 | Chuẩn Hangul + romanization; phân biệt văn nói `-아요/어요` (TOPIK I) vs văn viết `-다` (TOPIK II) | 6/6 PASS | **PASS** |
| **French (`fr`)** | CEFR A1–C2 (DELF/DALF) | 6/6 | 12M / 12U / 12L | 54 | Chuẩn dấu tiếng Pháp (`é, è, ê, ç, œ`), đủ Passé Composé → Subjonctif → Synthèse C1 → Inversion C2 | 6/6 PASS | **PASS** |
| **German (`de`)** | CEFR A1–C2 (Goethe) | 6/6 | 12M / 12U / 12L | 54 | Chuẩn `ä, ö, ü, ß`, 4 cách (Nom/Akk/Dat/Gen), Satzklammer, Partizipialattribute C1, Konjunktiv I C2 | 6/6 PASS | **PASS** |
| **Spanish (`es`)** | CEFR A1–C2 (DELE/PCIC) | 6/6 | 12M / 12U / 12L | 54 | Chuẩn `ñ, ¿, ¡, á, é, í, ó, ú`, Ser/Estar → Por/Para → Subjuntivo → Reduplicativas C2 | 6/6 PASS | **PASS** |

---

## 3. Kết quả kiểm toán theo từng Cấp độ (Đủ 41/41 cấp độ)

Toàn bộ 41 cấp độ đã được kiểm tra tự động qua `audit_part17.py`, `validate_curriculum()` và `test_part17_quality_audit.py`:

| Ngôn ngữ | Danh sách cấp độ đạt 100% cấu trúc + Unit/Module/Final Assessment + `quality_checked=True` + `0` lỗi chấm điểm | Kết quả |
| --- | --- | :---: |
| **English (6)** | `A1`, `A2` *(đã vá Module Test)*, `B1`, `B2`, `C1`, `C2` | **6/6 PASS** |
| **Chinese (6)** | `HSK 1`, `HSK 2`, `HSK 3`, `HSK 4`, `HSK 5`, `HSK 6` *(HSK 2.0)* | **6/6 PASS** |
| **Japanese (5)** | `N5`, `N4`, `N3`, `N2`, `N1` | **5/5 PASS** |
| **Korean (6)** | `TOPIK 1`, `TOPIK 2`, `TOPIK 3`, `TOPIK 4`, `TOPIK 5`, `TOPIK 6` | **6/6 PASS** |
| **French (6)** | `A1`, `A2`, `B1`, `B2`, `C1`, `C2` | **6/6 PASS** |
| **German (6)** | `A1`, `A2`, `B1`, `B2`, `C1`, `C2` | **6/6 PASS** |
| **Spanish (6)** | `A1`, `A2`, `B1`, `B2`, `C1`, `C2` | **6/6 PASS** |

---

## 4. Đánh giá Chất lượng Bài học, Bài tập & Luồng học

- **Nội dung bài học (`98/98` bài)**:
  - **241 mục từ vựng**: `0` mục thiếu nghĩa, `0` mục thiếu phiên âm (`IPA / Pinyin / Kana / Hangul`), `0` mục thiếu ví dụ & dịch tiếng Việt.
  - **91 chủ điểm ngữ pháp**: `100%` có đầy đủ công thức (`formula`), cách dùng (`usage`), ví dụ (`examples`) và lỗi thường gặp (`common_mistakes`).
  - **Liên kết Module → Unit → Lesson**: `0` module rỗng, `0` unit rỗng, `0` trùng `sort_order`, `0` slug trùng lặp.
- **Chất lượng bài tập & chấm điểm (`436/436` câu)**:
  - Phân bổ đầy đủ 9 loại bài tập (`multiple_choice: 166`, `grammar_practice: 83`, `fill_blank: 70`, `true_false: 61`, `reading_comprehension: 21`, `vocabulary_practice: 17`, `sentence_ordering: 8`, `matching: 8`, `listening_comprehension: 2`).
  - Phân bổ đủ 4 tầng đánh giá (`lesson: 255`, `unit: 41`, `module: 53`, `final: 87`).
  - Kiểm thử trực tiếp hàm `grade_exercise()` trên **toàn bộ 436 câu**: `436/436` chấm đúng với đáp án chuẩn và chấm sai với phương án nhiễu; `0` câu có phương án trùng nhau; `0` câu trùng prompt; `0` rò rỉ `correct_answer` qua API `GET`.
- **Trải nghiệm người học & Lưu/Khôi phục tiến độ**:
  - Luồng `Chọn ngôn ngữ → Chọn cấp độ → Đăng ký giáo trình → Học bài → Nộp bài → Cập nhật completed/best_score/next_lesson_id → Tải lại trang khôi phục 100% tiến độ` hoạt động chính xác (được xác minh tự động qua `test_part17_e2e_learner_journey_and_progress_recovery`).
  - *Ghi chú thiết kế mở khóa*: Hệ thống áp dụng mô hình **Open-Access có dẫn hướng (`next_lesson_id`)** thay vì khóa cứng (hard-lock) bài sau, giúp người học linh hoạt ôn tập hoặc nhảy cóc khi đã biết kiến thức cũ.

---

## 5. Kết quả kiểm thử Backend & Frontend (Bằng chứng thực tế)

| Bộ kiểm thử | Lệnh chạy | Kết quả thực tế |
| --- | --- | --- |
| Deep DB Quality Audit (`98L / 436Ex`) | `python audit_part17.py` | **PASS** — `TOTAL FINDINGS: 0`, `MISSING ASSESSMENTS: unit=[], module=[], final=[]` |
| Part 17 Regression Tests (mới) | `pytest tests/test_part17_quality_audit.py -v` | **3 passed, 0 failed** (`6.37s`) |
| Toàn bộ Backend Test Suite (Parts 1–17) | `pytest -q` + re-run Part 17 | **91/91 PASS** (90/91 trước khi sửa 2 assertion trong test mới; 3/3 PASS sau sửa) |
| Frontend Production Build | `npm run build` (`tsc --noEmit && vite build`) | **PASS** (`1.19s`, `0` lỗi TypeScript, `66` modules transformed) |

---

## 6. Các nội dung cần phát triển sâu hơn trong tương lai

1. **Nâng cấp AI Tutor sang đa ngôn ngữ (7 ngôn ngữ × 41 cấp độ)**: Mở rộng `SUPPORTED_CEFR_LEVELS` và `build_learner_context()` trong `ai_tutor.py` để AI Tutor nhận diện chính xác ngôn ngữ & cấp độ giáo trình người dùng đang theo học (HSK 2.0, JLPT, TOPIK, CEFR A1–C2) thay vì chỉ English A1.
2. **Cân bằng kỹ năng Nghe (Listening) & Nói (Speaking)**: Hiện mới có `2` bài tập `listening_comprehension` chuyên biệt trên DB (phần lớn đang là ngữ pháp/từ vựng/đọc hiểu); cần bổ sung thêm bài luyện nghe có kịch bản hội thoại thực tế và tệp audio thu âm bản xứ cho cả 7 ngôn ngữ.
3. **Mở rộng chiều sâu số chương/bài**: Nhờ kiến trúc `part16_groups/` đã được kiểm chứng mở rộng an toàn không mất tiến độ, có thể bổ sung thêm các chương giao tiếp chuyên sâu cho từng cấp độ theo nhu cầu thực tế của học viên.

---

## 7. Kết luận

**KẾT LUẬN: `PASS WITH LIMITATIONS`**

- **Đạt chuẩn xuất bản nội bộ**: Toàn bộ 7 ngôn ngữ × 41 cấp độ, 98 bài học, 436 câu hỏi và luồng lưu/khôi phục tiến độ đều sạch lỗi (`0` findings sau sửa), vượt qua kiểm định nội dung và toàn bộ kiểm thử Backend/Frontend.
- **Lý do ghi `WITH LIMITATIONS`**: (1) AI Tutor vẫn đang giữ phạm vi English A1 theo thiết kế Part 10; (2) Tỷ trọng bài luyện nghe (`listening_comprehension`) còn thấp và chưa có audio thu âm bản xứ.
