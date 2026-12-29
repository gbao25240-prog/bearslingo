# Assessment Blueprint – Unit, Module & Final Assessments

Tài liệu này quy định chuẩn thiết kế đánh giá năng lực cho cả 7 ngôn ngữ, tương thích trực tiếp với bảng `curriculum_exercises` (`assessment_scope IN ('lesson', 'unit', 'module', 'final')`) và `user_exercise_submissions`.

## 1. Phân tầng 3 lớp đánh giá trong BEARLINGO

| Lớp đánh giá | `assessment_scope` | Mục đích sư phạm | Ngưỡng đạt | Tích hợp hệ thống |
| --- | --- | --- | :---: | --- |
| **Bài tập cuối bài** | `lesson` | Củng cố tức thời từ vựng/ngữ pháp/đọc/nghe vừa học (2–5 câu) | `>= 70%` | Đánh dấu hoàn thành bài + XP + Notification |
| **Đánh giá Unit / Chương** | `unit` / `module` | Tổng hợp kiến thức cả Unit/Chương, phát hiện lỗ hổng trước khi qua chương mới | `>= 70%` | Lưu lịch sử idempotent + XP thưởng |
| **Đánh giá cuối cấp độ** | `final` | Kiểm chứng chuẩn đầu ra cấp độ theo khung chính thức (CEFR / HSK 2.0 / JLPT / TOPIK) | `>= 70%` (khuyến nghị `>= 75%` B1–B2, `>= 80%` C1–C2) | Lưu kết quả cuối cấp + XP thưởng |

## 2. Phân bổ 9 dạng bài tập chấm điểm tự động (Server-Side)
1. `multiple_choice` – Nhận diện cấu trúc, kính ngữ, trợ từ, sắc thái từ vựng.
2. `fill_blank` – Điền từ chính xác (hỗ trợ `accepted[]` cho các biến thể hợp lệ như `don't` / `do not`).
3. `true_false` – Kiểm tra hiểu đúng quy tắc ngữ pháp hoặc thông tin bài đọc.
4. `sentence_ordering` – Kiểm tra trật tự câu đặc thù (ví dụ *Satzklammer* tiếng Đức, câu chữ 把 tiếng Trung).
5. `matching` – Nối cặp chủ ngữ–động từ, Hán tự–nghĩa, trợ từ–danh từ.
6. `reading_comprehension` – Câu hỏi đọc hiểu bám sát 100% đoạn `reading.passage`.
7. `listening_comprehension` – Câu hỏi nghe hiểu bám sát 100% `listening.script`.
8. `vocabulary_practice` – Ứng dụng từ vựng đúng ngữ cảnh.
9. `grammar_practice` – Kiểm tra vận dụng quy tắc ngữ pháp mục tiêu.

## 3. Tiêu chuẩn kiểm định câu hỏi
- Không lộ `correct_answer` trong API `GET` cho học viên.
- Mọi câu trắc nghiệm có phương án nhiễu hợp lý (phản ánh lỗi thực tế của người học, không tạo đáp án vô lý).
- Mọi câu đều có `explanation` bằng tiếng Việt giải thích *vì sao đúng* và *lỗi sai thường gặp*.
- Chống nộp trùng bằng `idempotency_key` (trùng bài → replay; khác bài → `409 Conflict`).
