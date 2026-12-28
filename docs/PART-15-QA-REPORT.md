# BEARLINGO PART 15 – POST-IMPLEMENTATION QA AUDIT REPORT

- **Ngày kiểm thử**: 2026-12-29
- **Phạm vi**: Toàn bộ chức năng Part 15 (7 nhóm kiểm thử) + Regression Parts 1–14
- **Môi trường kiểm thử**: Local PostgreSQL (`bear_test`), Python 3.15.2 / Pytest 9.2.0, TypeScript 5.7 / Vite 6.4.6
- **Trạng thái Production**: Không chạm production DB, không thay đổi credentials, chưa deploy production.

---

## 1. Bảng tổng hợp Test Cases & Kết quả (PASS / FAIL / BLOCKED / NOT TESTED)

| ID | Nhóm | Test Case | Trạng thái | Bằng chứng thực tế |
| --- | --- | --- | --- | --- |
| QA-01 | 1. Homepage & Auth | Backend session login, logout, expiry, protected route 401 | **PASS** | `tests/test_auth.py` (7/7 passed) |
| QA-02 | 1. Homepage & Auth | Code audit routing: Login → `/dashboard`, Logo → `/dashboard`, `/` khi đã đăng nhập → `/dashboard`, `RequireAuth` lưu `from` không redirect loop | **PASS** (Static + Build) | Đã rà soát `Layouts.tsx`, `Landing.tsx`, `Auth.tsx`, `RequireAuth.tsx`, `ui.tsx`; `tsc --noEmit && vite build` PASS |
| QA-03 | 1. Homepage & Auth | Kiểm thử trình duyệt tương tác trực tiếp (F5 refresh, click Logo/Trang chủ/Logout trên Chrome) | **NOT TESTED** | Chưa chạy automated browser E2E (Playwright) |
| QA-04 | 2. Curriculum DB | Kiểm tra đủ 10 bảng, foreign keys, unique/check constraints, indexes trong PostgreSQL | **PASS** | `test_qa_db_schema_constraints_indexes_and_seed_idempotency` |
| QA-05 | 2. Curriculum DB | Seed idempotency chạy 3 lần liên tiếp không tạo trùng; đúng 7 ngôn ngữ & 41 trình độ (HSK 2.0 chỉ 6 cấp, JLPT 5 cấp, TOPIK 6 cấp) | **PASS** | `test_qa_db_schema_constraints_indexes_and_seed_idempotency` + `test_seven_languages_and_distinct_proficiency_systems` |
| QA-06 | 3. Learning APIs | Server-side grading cho đủ 9 dạng bài tập (đúng & sai) | **PASS** | `test_qa_all_nine_exercise_types_server_side_grading` |
| QA-07 | 3. Learning APIs | Ngưỡng hoàn thành chính xác 70% (6/10 = 60% FAIL & `in_progress`; 7/10 = 70% PASS & `completed`) | **PASS** | `test_qa_seventy_percent_threshold_cross_lesson_idempotency_and_unpublished_block` |
| QA-08 | 3. Learning APIs | Chống nộp trùng bằng `idempotency_key` + chặn tái sử dụng key chéo bài (409) + chặn nộp bài cho giáo trình chưa xuất bản (404) | **PASS** | `test_full_learning_flow_grading_idempotency_and_user_isolation` + `test_qa_seventy_percent_threshold_cross_lesson_idempotency_and_unpublished_block` |
| QA-09 | 3. Learning APIs | User data isolation (User B không thấy đăng ký/tiến độ/điểm của User A) & không lộ `correct_answer` trước khi nộp | **PASS** | `test_full_learning_flow_grading_idempotency_and_user_isolation` |
| QA-10 | 4. Gamification & Notif | Hoàn thành bài cộng XP 1 lần, streak 1 lần, notification 1 lần; nộp lại đạt điểm với key mới không cộng trùng | **PASS** (sau sửa Bug #5) | `test_qa_gamification_notifications_no_duplicate_and_savepoint_isolation` |
| QA-11 | 4. Gamification & Notif | Savepoint fault isolation: khi `record_learning_event` ném lỗi, bài học vẫn lưu kết quả và đánh dấu hoàn thành bình thường | **PASS** | `test_qa_gamification_notifications_no_duplicate_and_savepoint_isolation` |
| QA-12 | 5. Admin & RBAC | Ma trận RBAC (`anon` 401, `user` 403, `moderator` chỉ đọc 200 / ghi 403, `content_manager` & `admin` CRUD 201/200) | **PASS** | `test_qa_admin_rbac_matrix_and_full_crud_audit` + `test_curriculum_requires_auth_and_admin_rbac` |
| QA-13 | 5. Admin & RBAC | CRUD Language, Level, Curriculum (Draft/Published/Archived), Module, Unit, Lesson, Exercise + Analytics + `AdminAuditLog` | **PASS** | `test_admin_curriculum_crud_publishing_and_analytics` + `test_qa_admin_rbac_matrix_and_full_crud_audit` |
| QA-14 | 6. Frontend | TypeScript strict check + Vite production bundle (`Dashboard`, `Curricula`, `AdminCurriculumTab`) | **PASS** | `npm run build` (`tsc --noEmit && vite build`) PASS 1.39s, 66 modules |
| QA-15 | 6. Frontend | Kiểm thử UI trực quan Desktop/Mobile, Flashcards lật thẻ, Web Speech phát âm thực tế | **NOT TESTED** | Chưa chạy browser E2E tự động; cần kiểm tra thủ công trên trình duyệt/điện thoại |
| QA-16 | 7. Regression | Toàn bộ bộ test Parts 1–14 (Admin, AI Providers, AI Tutor, Analytics, Auth, Errors, Gamification, Learning, Notifications, Placement, Recommendations, Skills, Study) | **PASS** | **74/74 passed** trên PostgreSQL `bear_test` |

---

## 2. Các lỗi thực tế phát hiện trong QA Audit & Cách đã sửa

### Bug #1 (High) – Bỏ sót kiểm tra trạng thái `published` của giáo trình cha khi nộp bài học / bài kiểm tra chương
- **Nguyên nhân**: `submit_lesson` và `submit_module_test` trong `backend/app/api/curriculum.py` chỉ kiểm tra `lesson.status == "published"` (hoặc sự tồn tại của `module`), không kiểm tra `curriculum.status == "published"`. Nếu Admin chuyển giáo trình sang `draft`/`archived`, học viên vẫn có thể gọi API nộp bài.
- **File đã sửa**: `backend/app/api/curriculum.py`
- **Kết quả sau sửa**: Trả về `404` khi giáo trình cha không ở trạng thái `published` (đã xác minh bằng `test_qa_seventy_percent_threshold_cross_lesson_idempotency_and_unpublished_block`).

### Bug #2 (High) – Tái sử dụng `idempotency_key` chéo bài học & thiếu xử lý `IntegrityError` khi double-click đồng thời
- **Nguyên nhân**: Trong `backend/app/services/curriculum.py`, truy vấn kiểm tra `idempotency_key` không đối chiếu `existing.lesson_id == lesson.id` (hoặc `module_id`), có thể trả nhầm kết quả của bài khác; đồng thời chưa bắt `IntegrityError` nếu 2 request song song cùng chạm ràng buộc `uq_user_ex_sub_idempotency`.
- **File đã sửa**: `backend/app/services/curriculum.py`
- **Kết quả sau sửa**: Tái sử dụng `idempotency_key` cho bài khác trả `409 Conflict`; double-click song song xử lý an toàn trả idempotent replay.

### Bug #3 (High) – Sai tên tham số khi đồng bộ Gamification (`score_percent` thay vì `score`, `total`)
- **Nguyên nhân**: `submit_lesson_exercises` và `submit_module_assessment` trong `backend/app/services/curriculum.py` gọi `record_learning_event(..., score_percent=score_percent)`, trong khi chữ ký hàm là `record_learning_event(..., score=..., total=...)`. Do nằm trong `try/except` của savepoint nên `TypeError` bị nuốt và **không cộng XP / không tạo Notification** cho học viên khi hoàn thành bài giáo trình.
- **File đã sửa**: `backend/app/services/curriculum.py`
- **Kết quả sau sửa**: Đổi sang `score=correct_count, total=total`; `test_qa_gamification_notifications_no_duplicate_and_savepoint_isolation` xác nhận XP, Streak và Notification được ghi nhận chính xác 1 lần và không bị cộng trùng.

### Bug #4 (Medium) – Không reset trạng thái bài tập/flashcards khi chuyển trực tiếp sang bài học khác
- **Nguyên nhân**: `LessonDetailPage` không reset `result`, `flipped`, `showHint`, `showScript`, `writingDraft` khi `lessonId` thay đổi và `<ExerciseRunner />` không có `key={lesson.id}`.
- **File đã sửa**: `frontend/src/pages/Curricula.tsx`
- **Kết quả sau sửa**: Reset toàn bộ state khi chuyển bài + gắn `key={lesson.id}`; `npm run build` PASS.

### Bug #5 (Medium) – Bài tập `sentence_ordering` khóa sai từ khi câu có 2 từ giống nhau
- **Nguyên nhân**: `ExerciseRunner` dùng `picked.includes(w)` để disable nút từ, khiến nếu một câu có 2 từ trùng nhau thì chọn 1 lần sẽ khóa luôn từ thứ 2.
- **File đã sửa**: `frontend/src/pages/Curricula.tsx`
- **Kết quả sau sửa**: Đếm số lần xuất hiện còn lại (`usedCount >= totalAvailable`) và dùng key `${w}-${wIdx}`; `npm run build` PASS.

---

## 3. Kết quả kiểm thử sau khi sửa lỗi
- **Part 15 Core + QA Audit Tests** (`pytest tests/test_part15_qa_audit.py tests/test_curriculum_part15.py -v`): **9/9 PASS** (`10.79s`).
- **Parts 1–14 Regression Suite** (`pytest -v` trên `bear_test`): **74/74 PASS** (tổng **83/83 backend tests PASS**).
- **Frontend TypeScript + Production Build** (`npm run build`): **PASS** (`1.39s`, 0 lỗi TS, 66 modules).

---

## 4. Những chức năng chưa thể xác minh tự động (NOT TESTED)
1. **Browser E2E tự động (Desktop & Mobile viewport)**: Chưa chạy Playwright E2E để click thực tế trên trình duyệt các luồng Login → Trang chủ → F5 → Logout, lật Flashcards, chọn từ `sentence_ordering`, và kiểm tra tràn layout trên màn hình điện thoại thật.
2. **Web Speech API phát âm (`speechSynthesis`)**: Phụ thuộc bộ giọng đọc (TTS voices) cài trên hệ điều hành/trình duyệt của người dùng (đặc biệt với tiếng Trung/Nhật/Hàn/Pháp/Đức/Tây Ban Nha), cần nghe thử thủ công trên Chrome/Edge thực tế.
