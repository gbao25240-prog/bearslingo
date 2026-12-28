# BEARLINGO PART 16 – CONTENT QUALITY GOVERNANCE REPORT

## 1. Quy trình kiểm định nội dung 4 trạng thái
Mọi `Curriculum` và `CurriculumLesson` đều tuân theo vòng đời kiểm định bắt buộc trong PostgreSQL:

`draft` (Biên soạn nháp) → `review` (Chờ kiểm định) → `published` (Đã đạt kiểm định, hiển thị cho học viên) → `archived` (Lưu trữ an toàn, không xóa dữ liệu học viên).

- API kiểm định: `POST /api/v1/admin/curriculum/curricula/{id}/validate` (yêu cầu quyền `content_manager` hoặc `admin`, ghi nhận `AdminAuditLog`).
- API báo cáo tổng hợp: `GET /api/v1/admin/curriculum/quality-report`.

## 2. Bộ tiêu chí kiểm định tự động (`backend/app/services/content_validator.py`)
Mỗi giáo trình được kiểm tra tự động qua 8 nhóm quy tắc trước khi đánh dấu `quality_checked = true`:
1. **Mô tả & mục tiêu học tập**: Không trống, độ dài tối thiểu hợp lệ.
2. **Chống nội dung placeholder**: Chặn các cụm `lorem ipsum`, `todo`, `tbd`, `placeholder`, `sample text here`.
3. **Cấu trúc phân cấp đầy đủ**: Bắt buộc có `Module` → `Unit` → `Lesson`.
4. **Nội dung giảng dạy thực tế**: Mỗi bài học phải có nội dung thực trong ít nhất các mục `vocabulary / grammar / reading / listening / speaking / writing` (29 gói Part 16 mới đều đủ cả 6 kỹ năng).
5. **Số lượng bài tập tối thiểu**: Mỗi bài học có `>= 2` bài tập chấm điểm; mỗi giáo trình có `Final Assessment`.
6. **Tính chính xác của đáp án**: Đáp án đúng của câu trắc nghiệm phải nằm chính xác trong `payload.options`; câu `true_false` chỉ nhận `'true' | 'false'`; `sentence_ordering` có `order >= 2`; `matching` có `>= 2` cặp nối.
7. **Giải thích đáp án tiếng Việt**: Mọi câu hỏi bắt buộc có `explanation >= 5` ký tự.
8. **Chống trùng lặp toàn hệ thống**: Kiểm tra 0 `lesson.slug` trùng lặp và 0 `exercise.prompt` trùng lặp trên toàn bộ 41 giáo trình.

## 3. Kết quả kiểm định thực tế (2026-12-29)
- **Số giáo trình kiểm định**: `41 / 41`
- **Số giáo trình ĐẠT (0 lỗi)**: **`41 / 41 (100%)`**
- **Số giáo trình KHÔNG ĐẠT**: `0`
- **Trùng lặp `lesson.slug`**: `0`
- **Trùng lặp `exercise.prompt`**: `0`
- **Phát hiện placeholder**: `0`
- **Trường hợp âm tính (Negative Test)**: `test_part16_admin_review_workflow_and_quality_validation_gate` đã xác nhận một giáo trình `draft/review` rỗng bị validator từ chối (`passed: False`, `issue_count >= 2`).
