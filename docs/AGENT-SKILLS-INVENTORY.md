# BEARLINGO – AGENT SKILLS INVENTORY (PART 16 PREPARATION)

- **Ngày cập nhật**: 2026-12-29
- **Mục tiêu**: Chuẩn hóa, kiểm tra bảo mật và cài đặt bộ Agent Skills tương thích **Google Antigravity** để chuẩn bị cho **BEARLINGO Part 16 – Complete Learning Content**.
- **An toàn dự án**: Không thay đổi source code, database, migration hay cấu hình deployment của BEARLINGO.

---

## 1. Hiện trạng Skill trước khi cài đặt
- **Thư mục dự án `.agents/skills/`**: Chưa tồn tại trước thời điểm kiểm tra.
- **Thư mục Global (`C:\Users\PC\.gemini\config\skills\`)**: Đã có **11 Skills** đang hoạt động ổn định:
  - `frontend-design` *(đáp ứng nhóm Frontend Design)*
  - `testing` *(đáp ứng nhóm Testing)*
  - `code-review` *(đáp ứng nhóm Code Review)*
  - `database-design`, `deployment`, `performance-optimization`, `security-review`, `systematic-debugging`, `ponytail`, `agent-desktop`, `agent-desktop-windows`.
- **Trùng lặp ghi nhận (giữ nguyên, không xóa)**: `systematic-debugging` có mặt ở cả Global (`~/.gemini/config/skills/systematic-debugging`) và Plugin (`superpowers/skills/systematic-debugging`). Antigravity tự ưu tiên theo thứ tự Workspace > Global > Built-in.
- **Thiếu cho Part 16**: Instructional Design, Curriculum Design, Assessment Design, Localization & i18n.

---

## 2. Danh mục đầy đủ 7 nhóm Skill cho BEARLINGO Part 16

| # | Tên Skill | Vị trí cài đặt | Nguồn tải & Phiên bản / Commit | Công dụng | Trạng thái cài đặt | Kiểm tra bảo mật |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `master-instructional-design` | `.agents/skills/master-instructional-design/` | `github.com/narosemena/master-instructional-design` (`v3.0.0`, commit `38d2c522260b`, **CC BY-NC-ND 4.0**) | Instructional Design (ADDIE, SAM, cognitive load, inclusive & emotional design, evaluation architecture) | **INSTALLED (verbatim + LICENSE)** | **PASS** — Thuần Markdown, 0 script, 0 network/env read. *Lưu ý bản quyền*: CC BY-NC-ND 4.0 (phi thương mại, không chỉnh sửa; giữ nguyên bản gốc). |
| 2 | `language-curriculum-design` | `.agents/skills/language-curriculum-design/` | Nội bộ BEARLINGO (`v1.0.0`, biên soạn riêng cho Part 16) | Curriculum Design cho 7 ngôn ngữ (CEFR A1–C2, HSK 2.0 6 cấp, JLPT N5–N1, TOPIK I–II), backward design, spiral progression, chống nội dung placeholder | **INSTALLED** | **PASS** — Thuần Markdown, 0 script, 0 dependency ngoài. |
| 3 | `language-assessment-design` | `.agents/skills/language-assessment-design/` | Nội bộ BEARLINGO (`v1.0.0`, biên soạn riêng cho Part 16) | Assessment Design cho 9 dạng bài tập chấm điểm server-side, thiết kế distractor chuẩn sư phạm, giải thích tiếng Việt, ngưỡng đạt 70% | **INSTALLED** | **PASS** — Thuần Markdown, 0 script, 0 dependency ngoài. |
| 4 | `i18next-localization` | `.agents/skills/i18next-localization/` | `github.com/i18next/i18next-cli` (Official i18next org, **MIT**, commit `6b3cd1a7c41a`) | Localization & i18n cho React/TypeScript (`react-i18next`, ICU/MF2, AST wrapping `t()`, key extraction, lint placeholder) | **INSTALLED** | **PASS** — Thuần Markdown (`SKILL.md` + `references/icu-mf2.md`, `stacks.md`), 0 script. Locize hoàn toàn tùy chọn và chỉ kích hoạt khi người dùng đồng ý. |
| 5 | `frontend-design` | `~/.gemini/config/skills/frontend-design/` | Đã cài sẵn (Global) | Thiết kế giao diện học tập Blue theme, responsive, accessibility | **ALREADY INSTALLED (Reused)** | **PASS** (giữ nguyên, không ghi đè/trùng lặp). |
| 6 | `testing` | `~/.gemini/config/skills/testing/` | Đã cài sẵn (Global) | Kiểm thử unit, integration, API, regression | **ALREADY INSTALLED (Reused)** | **PASS** (giữ nguyên, không ghi đè/trùng lặp). |
| 7 | `code-review` | `~/.gemini/config/skills/code-review/` | Đã cài sẵn (Global) | Rà soát chất lượng code, phát hiện bug & edge cases | **ALREADY INSTALLED (Reused)** | **PASS** (giữ nguyên, không ghi đè/trùng lặp). |

---

## 3. Các Skill bị từ chối sau đánh giá chất lượng & bảo mật

| Nguồn ứng viên | Lý do từ chối |
| --- | --- |
| `weihaoqu/gemini-curriculum-designer` (3 stars) | Không có giấy phép mã nguồn mở (`license: null`), kèm thư mục `scripts/`, `index.js` và `package.json` không cần thiết, độ kiểm chứng cộng đồng thấp. |
| `educates/educates-course-design-skill` (4 stars, commit `c333de4b`) | Không có giấy phép (`license: null`) và thiết kế chuyên biệt cho nền tảng Kubernetes Educates Workshops, không phù hợp giáo trình ngoại ngữ. |

---

## 4. Kết quả kiểm tra sau cài đặt & Xác minh nhận diện của Antigravity
- **Cấu trúc & Frontmatter YAML**: Đã chạy script kiểm tra tự động toàn bộ 4 thư mục trong `.agents/skills/`:
  - `i18next-localization`: `SKILL.md` + 2 file `references/`, YAML `name` + `description` hợp lệ, `0` script thực thi, không trùng tên Global.
  - `master-instructional-design`: `SKILL.md` + `LICENSE` + 4 file `references/`, YAML `name` + `description` hợp lệ, `0` script thực thi, không trùng tên Global.
  - `language-curriculum-design`: `SKILL.md`, YAML `name` + `description` hợp lệ, `0` script thực thi, không trùng tên Global.
  - `language-assessment-design`: `SKILL.md`, YAML `name` + `description` hợp lệ, `0` script thực thi, không trùng tên Global.
- **Dependency**: Không yêu cầu cài thêm gói nào cho việc đọc/áp dụng Skill. Riêng `i18next-localization` chỉ dùng `npx i18next-cli` khi bạn chủ động yêu cầu quốc tế hóa UI React.
- **Lưu ý xác minh nhận diện của Antigravity**: Theo chuẩn `agy-customizations`, Antigravity tự động quét `.agents/skills/*/SKILL.md` từ thư mục workspace hiện tại lên gốc repo. Do phiên chat hiện tại chưa đặt thư mục dự án làm **Active Workspace**, **4 Skill mới trong `.agents/skills/` sẽ tự động xuất hiện trong danh sách Skill của Agent ngay khi bạn mở `C:\Users\PC\.gemini\antigravity\scratch\bearlingo-part9` làm Active Workspace**. (3 Skill Global `frontend-design`, `testing`, `code-review` đã được Agent nhận diện trực tiếp ngay lúc này.)

---

## 5. Hướng dẫn sử dụng trong BEARLINGO Part 16
- **Thiết kế khung sư phạm & lộ trình học**: Gọi `/master-instructional-design` kết hợp `/language-curriculum-design` khi lập kế hoạch giáo trình và bài học cho các cấp độ HSK 2–6, JLPT N4–N1, TOPIK 2–6, FR/DE/ES A2–C2 và mở rộng EN A1–C2.
- **Biên soạn bài tập & bài kiểm tra chương**: Gọi `/language-assessment-design` để đảm bảo mỗi bài học có 3–5 câu hỏi đa dạng trong 9 dạng bài tập, distractor hợp lý và giải thích tiếng Việt rõ ràng.
- **Bản địa hóa giao diện đa ngôn ngữ (nếu triển khai i18n UI)**: Gọi `/i18next-localization` (chọn chế độ local JSON trong repo, không cần Locize).
- **UI/UX, Kiểm thử & Review**: Tiếp tục dùng 3 Skill Global đã cài sẵn: `/frontend-design`, `/testing`, `/code-review`.
