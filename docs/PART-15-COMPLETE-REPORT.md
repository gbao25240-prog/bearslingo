# BEARLINGO – PART 15: COMPLETE LEARNING PLATFORM EXPANSION REPORT

## 1. Tổng quan những gì đã nâng cấp
Part 15 nâng cấp trực tiếp dự án BEARLINGO hiện tại (Parts 1–14) thành nền tảng học ngôn ngữ đa cấp độ có cơ sở dữ liệu giáo trình chuẩn hóa, bài học đa kỹ năng, hệ thống bài tập 9 dạng chấm điểm server-side idempotent, đồng bộ tiến độ thực tế và Admin Curriculum Management:

- **Phase 15.1**: Sửa triệt để lỗi nhấn **“Trang chủ”** khi đã đăng nhập bị đưa về giao diện đăng nhập/đăng ký công khai.
- **Phase 15.2 – 15.3**: Chuẩn hóa 7 ngôn ngữ trong PostgreSQL (`languages`) cùng 41 trình độ (`proficiency_levels`) theo đúng khung riêng từng ngôn ngữ (CEFR, HSK 2.0 6 cấp, JLPT N5–N1, TOPIK I–II, DELF/DALF, Goethe-Zertifikat, DELE).
- **Phase 15.4 – 15.7**: Xây dựng cấu trúc phân cấp `Language → ProficiencyLevel → Curriculum → Module → Unit → Lesson → Exercises` và `Module Assessment`, với 12 giáo trình xuất bản thực tế, 15 bài học đa kỹ năng (Vocabulary Flashcards + Web Speech, Grammar, Reading, Listening, Speaking, Writing) và 37 bài tập chấm điểm tự động.
- **Phase 15.8 & 15.12**: Đồng bộ tiến độ học tập thực tế theo từng tài khoản (`user_curriculum_enrollments`, `user_curriculum_lesson_progress`, `user_exercise_submissions`), tích hợp an toàn qua savepoint với **Gamification (Part 12)** và **Notifications (Part 11)**.
- **Phase 15.9 – 15.10**: Nâng cấp Admin Panel với tab **“Giáo trình (7 ngôn ngữ)”** (bật/tắt ngôn ngữ, tạo & xuất bản/lưu nháp/lưu trữ giáo trình, thống kê học viên & tỷ lệ sai) và nâng cấp giao diện responsive desktop/mobile + dark mode.

---

## 2. Nguyên nhân và cách sửa lỗi Trang chủ (Phase 15.1)
### Nguyên nhân gốc
1. Trong `frontend/src/layouts/Layouts.tsx`, mục `<NavLink to="/">Trang chủ</NavLink>` trong `AppLayout` và `<Logo />` trong `frontend/src/components/ui.tsx` luôn trỏ về `/`.
2. Route `/` nằm trong `<PublicLayout>` (`Landing.tsx`), nơi luôn hiển thị nút **“Đăng nhập”** / **“Tạo tài khoản”** ngay cả khi người dùng đã có phiên đăng nhập hợp lệ.
3. `Auth.tsx` chưa chờ `loading` của `useAuth()` trước khi render form đăng nhập, và `RequireAuth.tsx` chưa lưu `state.from` cho deep-link.

### Cách đã sửa
- `frontend/src/layouts/Layouts.tsx`: đổi liên kết **“Trang chủ”** và `<Logo to="/dashboard" />` trong `AppLayout` trỏ về `/dashboard`; đồng thời nâng cấp `PublicLayout` nhận biết `user` để hiển thị **“Vào học ngay”** nếu đã đăng nhập.
- `frontend/src/pages/Landing.tsx`: chờ `loading`, nếu `user` đã đăng nhập thì tự động `<Navigate to="/dashboard" replace />` (không tạo redirect loop khi chưa đăng nhập).
- `frontend/src/routes/RequireAuth.tsx` & `frontend/src/pages/Auth.tsx`: truyền `state={{ from }}` an toàn (chỉ chấp nhận đường dẫn tương đối bắt đầu bằng `/`, chặn open redirect `//`) và đợi `loading` xong trước khi quyết định điều hướng, đảm bảo F5 refresh không làm mất session.

---

## 3. Danh sách file đã tạo và chỉnh sửa
### Files tạo mới
- `backend/app/models/curriculum.py`
- `backend/alembic/versions/g5b9e31f8d42_curriculum_platform.py`
- `backend/app/services/curriculum_seed.py`
- `backend/app/services/curriculum.py`
- `backend/app/api/curriculum.py`
- `backend/app/api/admin_curriculum.py`
- `backend/tests/test_curriculum_part15.py`
- `frontend/src/types/curriculum.ts`
- `frontend/src/pages/Curricula.tsx`
- `frontend/src/components/AdminCurriculumTab.tsx`
- `docs/PART-15-COMPLETE-REPORT.md`

### Files chỉnh sửa
- `backend/alembic/env.py` (đăng ký `curriculum` models)
- `backend/app/main.py` (đăng ký `curriculum.router` và `admin_curriculum.router`)
- `frontend/src/components/ui.tsx` (`Logo` nhận prop `to`)
- `frontend/src/layouts/Layouts.tsx` (sửa điều hướng Trang chủ, thêm mục Giáo trình, mở rộng study timer cho `/curricula`)
- `frontend/src/pages/Landing.tsx` (redirect an toàn về `/dashboard` khi đã đăng nhập)
- `frontend/src/routes/RequireAuth.tsx` (lưu `from` khi chuyển về `/login`)
- `frontend/src/pages/Auth.tsx` (chờ `loading`, quay lại `safeReturnTo`)
- `frontend/src/routes/AppRoutes.tsx` (thêm các route lazy `/curricula`, `/curricula/:slug`, `/curricula/lesson/:lessonId`, `/curricula/module/:moduleId/assessment`)
- `frontend/src/pages/Dashboard.tsx` (thêm thẻ tổng quan tiến độ giáo trình & hàng đợi ôn tập)
- `frontend/src/pages/Admin.tsx` (tích hợp tab `Giáo trình (7 ngôn ngữ)`)

---

## 4. Database Schema và Migrations
Migration mới: `g5b9e31f8d42_curriculum_platform.py` (nối tiếp `f4a8d92e1c31`, giữ nguyên 100% dữ liệu bảng Parts 1–14):

| Bảng | Mục đích & Ràng buộc chính |
| --- | --- |
| `languages` | Danh mục ngôn ngữ (`PK code`, index `(is_active, sort_order)`) |
| `proficiency_levels` | Trình độ riêng từng ngôn ngữ (`FK language_code`, `UNIQUE (language_code, framework, code)`) |
| `curricula` | Giáo trình (`UNIQUE slug`, `FK language_code`, `FK level_id`, `CHECK status IN ('draft','published','archived')`) |
| `curriculum_modules` | Chương học (`FK curriculum_id`, `objectives JSONB`) |
| `curriculum_units` | Unit nhóm bài học (`FK module_id`) |
| `curriculum_lessons` | Bài học đa kỹ năng (`UNIQUE slug`, `FK unit_id`, `content JSONB`, `CHECK skill_focus`) |
| `curriculum_exercises` | Bài tập 9 dạng cho bài học hoặc bài kiểm tra chương (`CHECK lesson_id IS NOT NULL OR module_id IS NOT NULL`) |
| `user_curriculum_enrollments` | Đăng ký giáo trình (`UNIQUE (user_id, curriculum_id)`) |
| `user_curriculum_lesson_progress` | Tiến độ từng bài học (`UNIQUE (user_id, lesson_id)`, `CHECK best_score 0..100`) |
| `user_exercise_submissions` | Lịch sử nộp bài (`PARTIAL UNIQUE (user_id, idempotency_key)` chống nộp trùng) |

---

## 5. API đã tạo
### Learner APIs (`/api/v1/curriculum/*` — yêu cầu đăng nhập)
- `GET /api/v1/curriculum/languages` — Danh sách ngôn ngữ kèm tiến độ của user.
- `GET /api/v1/curriculum/languages/{code}/levels` — Danh sách trình độ kèm mục tiêu đầu ra, kiến thức cần đạt, điều kiện hoàn thành.
- `GET /api/v1/curriculum/curricula` — Lọc theo ngôn ngữ, trình độ, từ khóa, có phân trang.
- `GET /api/v1/curriculum/curricula/{slug_or_id}` — Chi tiết giáo trình, cây Module → Unit → Lesson, tiến độ chương & `next_lesson_id`.
- `POST /api/v1/curriculum/curricula/{curriculum_id}/enroll` — Đăng ký giáo trình (idempotent).
- `GET /api/v1/curriculum/lessons/{lesson_id}` — Nội dung bài học + bài tập (không lộ `correct_answer`) + lịch sử làm bài.
- `POST /api/v1/curriculum/lessons/{lesson_id}/submit` — Chấm điểm server-side (đạt >= 70% mới đánh dấu hoàn thành), idempotency, đồng bộ XP & thông báo.
- `GET /api/v1/curriculum/modules/{module_id}/assessment` & `POST /api/v1/curriculum/modules/{module_id}/assessment/submit` — Bài kiểm tra cuối chương.
- `GET /api/v1/curriculum/progress` — Tổng hợp tiến độ, phân tích theo kỹ năng và danh sách bài cần ôn tập (< 85%).

### Admin Curriculum APIs (`/api/v1/admin/curriculum/*` — RBAC `require_staff` / `require_content_staff` + `AdminAuditLog`)
- `GET / POST / PATCH` cho `languages`, `levels`, `curricula`
- `POST` tạo `modules`, `units`, `lessons`, `exercises` và `PATCH /lessons/{id}`
- `GET /api/v1/admin/curriculum/analytics` — Thống kê học viên, giáo trình phổ biến, tỷ lệ hoàn thành và bài học có điểm trung bình thấp.

---

## 6. Các ngôn ngữ & 7. Các trình độ đã triển khai (7 ngôn ngữ, 41 trình độ)
1. **Tiếng Anh (`en`)**: CEFR A1, A2, B1, B2, C1, C2 (6 trình độ).
2. **Tiếng Trung (`zh`)**: **HSK 2.0** (chuẩn 6 cấp: HSK 1 → HSK 6 — xác định rõ 1 hệ thống duy nhất, không trộn lẫn HSK 3.0).
3. **Tiếng Nhật (`ja`)**: JLPT N5, N4, N3, N2, N1 (5 trình độ).
4. **Tiếng Hàn (`ko`)**: TOPIK I (Level 1–2) và TOPIK II (Level 3–6) (6 trình độ).
5. **Tiếng Pháp (`fr`)**: CEFR A1–C2 (định hướng DELF/DALF, 6 trình độ).
6. **Tiếng Đức (`de`)**: CEFR A1–C2 (định hướng Goethe-Zertifikat, 6 trình độ).
7. **Tiếng Tây Ban Nha (`es`)**: CEFR A1–C2 (định hướng DELE, 6 trình độ).

Tất cả 41 trình độ đều có mô tả, mục tiêu đầu ra, kiến thức cần đạt, điều kiện hoàn thành và ghi chú không đồng nhất máy móc giữa các khung chứng chỉ.

---

## 8. Giáo trình thực tế đã xây dựng (Trung thực về phạm vi nội dung)
Đã biên soạn và xuất bản **12 giáo trình thực tế** (15 bài học đa kỹ năng + 37 bài tập chấm điểm + giải thích tiếng Việt, không dùng placeholder):

| # | Ngôn ngữ & Cấp độ | Slug | Nội dung thực tế |
| --- | --- | --- | --- |
| 1 | English A1 | `en-a1-foundations` | 2 chương, 4 bài học (Greetings/To Be, Daily Routine/Present Simple, Reading Weekend, Listening Coffee Shop) + Speaking/Writing + Kiểm tra Chương 1 |
| 2 | English A2 | `en-a2-everyday-past-travel` | 1 chương, 1 bài học Past Simple & Du lịch + 3 bài tập |
| 3 | English B1 | `en-b1-work-opinions` | 1 chương, 1 bài học Present Perfect (since/for) trong công việc + 2 bài tập |
| 4 | English B2 | `en-b2-argumentation` | 1 chương, 1 bài học Cấu trúc nhượng bộ (Although vs Despite) + Luyện viết + 2 bài tập |
| 5 | English C1 | `en-c1-nuanced-discourse` | 1 chương, 1 bài học Đảo ngữ phủ định (Not only / Seldom) + 2 bài tập |
| 6 | English C2 | `en-c2-rhetoric-precision` | 1 chương, 1 bài học Mandative Subjunctive + 2 bài tập |
| 7 | Chinese HSK 1 (HSK 2.0) | `zh-hsk1-starter` | 1 chương, 1 bài học Chào hỏi & Câu chữ 是 / 吗 + 3 bài tập |
| 8 | Japanese JLPT N5 | `ja-n5-starter` | 1 chương, 1 bài học Tự giới thiệu A は B です + 2 bài tập |
| 9 | Korean TOPIK I – Level 1 | `ko-topik1-starter` | 1 chương, 1 bài học Chào hỏi & Trợ từ 은/는 + 이에요/예요 + 2 bài tập |
| 10 | French A1 (DELF A1) | `fr-a1-delf-starter` | 1 chương, 1 bài học Salutations & Être + 2 bài tập |
| 11 | German A1 (Goethe A1) | `de-a1-goethe-starter` | 1 chương, 1 bài học Begrüßung & Sein + 2 bài tập |
| 12 | Spanish A1 (DELE A1) | `es-a1-dele-starter` | 1 chương, 1 bài học Saludos & Ser + 2 bài tập |

**Phần chưa hoàn thành nội dung bài học**: Các cấp độ trung–cao cấp của 6 ngôn ngữ còn lại (HSK 2–6, JLPT N4–N1, TOPIK 2–6, FR/DE/ES A2–C2) hiện đã có đầy đủ **cấu trúc trình độ (`proficiency_levels`)** trong DB và có thể thêm giáo trình/bài học trực tiếp qua Admin Curriculum API/UI, nhưng chưa có sẵn giáo trình xuất bản mặc định.

---

## 9. Các module đã tích hợp
- **Authentication & RBAC (Parts 1, 13)**: Mọi endpoint `/curriculum/*` bảo vệ bằng `current_user`; mọi endpoint `/admin/curriculum/*` bảo vệ bằng `require_staff` / `require_content_staff` và ghi `AdminAuditLog`.
- **Gamification (Part 12)**: Hoàn thành bài học giáo trình hoặc bài kiểm tra chương tự động gọi `record_learning_event` (XP, Streak, Achievements, Daily Challenges) trong savepoint.
- **Notifications (Part 11)**: Hoàn thành bài học tự động gọi `notify_lesson_completed` và cập nhật badge thông báo trên sidebar.
- **Study Timer & Dashboard (Parts 2–8)**: Mở rộng `useStudyTimer` theo dõi thời gian học trên `/curricula/*` và hiển thị tóm tắt tiến độ + hàng đợi ôn tập ngay trên Trang chủ (`/dashboard`).

---

## 10. Kết quả kiểm thử thực tế
| Hạng mục | Lệnh chạy | Kết quả |
| --- | --- | --- |
| Migration local PostgreSQL | `python -m alembic upgrade head` | **PASS** (`f4a8d92e1c31 -> g5b9e31f8d42 (head)`) |
| Idempotent Seed | `ensure_curriculum_seeded(db)` chạy 2 lần liên tiếp | **PASS** (Lần 1: 7 languages, 41 levels, 12 curricula, 15 lessons, 37 exercises; Lần 2: 0 bản ghi trùng) |
| Part 15 Backend Tests | `pytest tests/test_curriculum_part15.py -v` | **PASS** (4/4 passed — Auth, RBAC, 7 ngôn ngữ/HSK 2.0/JLPT/TOPIK, grading + idempotency + fail không hoàn thành + user isolation + Admin CRUD/Analytics/Audit) |
| Parts 1–14 Regression Suite | `pytest -v` (trên PostgreSQL `bear_test`) | **PASS** (74/74 tests Part 1–14 passed; tổng 78/78 passed) |
| Frontend TypeScript + Vite Build | `npm run build` (`tsc --noEmit && vite build`) | **PASS** (0 lỗi TS, 66 modules, build 1.51s, `Curricula` code-split 25.33 kB / 6.80 kB gzip) |
| Responsive E2E trình duyệt tự động | Playwright/Browser E2E | **NOT TESTED** (chưa chạy browser E2E tự động; đã kiểm tra layout mobile-first + build) |

---

## 11. Những lỗi còn tồn tại & 12. Những phần chưa hoàn thành
- **Nội dung cấp độ nâng cao ngoài tiếng Anh**: HSK 2–6, JLPT N4–N1, TOPIK 2–6, FR/DE/ES A2–C2 mới có khung trình độ trong DB, chưa biên soạn giáo trình mặc định.
- **Audio phát âm**: Hiện dùng Web Speech API của trình duyệt (miễn phí, không vi phạm bản quyền); chất lượng giọng đọc phụ thuộc hệ điều hành/trình duyệt người dùng.
- **Admin UI biên tập sâu Module/Unit/Lesson/Exercise**: Backend đã có đầy đủ API CRUD (`POST /modules`, `/units`, `/lessons`, `/exercises`, `PATCH /lessons/{id}`), giao diện Admin hiện đã có quản lý Ngôn ngữ, tạo/xuất bản/lưu trữ Giáo trình và Analytics; trình soạn thảo kéo-thả trực quan từng bài tập trên UI có thể bổ sung tiếp.

---

## 13. Hướng dẫn chạy và kiểm tra hệ thống (Local)
```powershell
# Backend
cd backend
python -m alembic upgrade head
python -m pytest -v
uvicorn app.main:app --reload --port 8000

# Frontend
cd frontend
npm run build
npm run dev
```

---

## 14. Các bước cần thực hiện trước khi Deploy Production
*(Theo quy tắc Part 15, chưa tự ý deploy lên Production)*:
1. Kiểm tra lại `git diff` và `git status`, sau đó commit & push toàn bộ thay đổi Part 15 lên `master`.
2. Đảm bảo biến `AUTO_MIGRATE=true` đang bật trên Vercel để `g5b9e31f8d42` tự chạy trên Neon Postgres khi khởi động (hoặc chạy `alembic upgrade head` trực tiếp vào `DATABASE_URL_UNPOOLED` sau khi đã backup Neon branch).
3. Kiểm tra lại luồng đăng nhập → bấm **Trang chủ** → mở **Giáo trình** → học bài & nộp bài tập trên môi trường preview/production sau khi được bạn xác nhận deploy.
