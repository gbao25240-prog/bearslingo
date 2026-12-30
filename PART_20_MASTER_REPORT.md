# BEARLINGO — PART 20 MASTER REPORT
## English B1–B2 Master Curricula (Full Implementation, Validation, Testing & Verification)

> **Ngày lập báo cáo:** 2026-12-29  
> **Nhánh & Commit gốc:** `master` tại `8d1cc11` (chưa commit/push, chưa deploy Vercel, chưa chỉnh sửa Neon Production)  
> **Môi trường thao tác & kiểm thử:** Local PostgreSQL (`bearlingo @ localhost`) & Test PostgreSQL (`bear_test`)  
> **Alembic Schema Revision:** `i7d1a53b0f64` (không cần migration mới — tương thích 100% với cột `JSONB` và `assessment_scope` hiện hữu)

---

## 1. Executive Summary & 6-State Verification Matrix

Part 20 mở rộng trực tiếp kiến trúc Part 19 để hoàn thiện trọn vẹn hai giáo trình chuẩn bậc Trung cấp & Trung–Cao cấp tiếng Anh theo khung CEFR:
- **English B1 Master Curriculum (`en-b1-work-opinions`, `id=3`):** nâng cấp in-place từ 10 bài học / 40 bài tập lên **5 Chương, 10 Unit, 50 bài học đầy đủ và 222 bài tập chấm điểm** (150 bài tập bài học + 40 Unit Assessment + 20 Module Assessment + 12 Final Assessment), bảo toàn 100% 10 slug bài học legacy.
- **English B2 Master Curriculum (`en-b2-argumentation`, `id=4`):** nâng cấp in-place từ 5 bài học / 23 bài tập lên **5 Chương, 10 Unit, 50 bài học đầy đủ và 222 bài tập chấm điểm** (150 bài tập bài học + 40 Unit Assessment + 20 Module Assessment + 12 Final Assessment), bảo toàn 100% 5 slug bài học legacy.

### Bảng phân biệt 6 trạng thái thực tế (Minh bạch tuyệt đối)

| Hạng mục | 1. Content Created (Code) | 2. In Local DB (`bearlingo`) | 3. Available via API | 4. Rendered on Frontend | 5. Actually Tested | 6. Deployed to Production |
|---|---|---|---|---|---|---|
| **English B1 Master** (`en-b1-work-opinions`) | 5M / 10U / **50L** / **222 Ex** (`part20_en_b1_b2/en_b1_part1..3.py`) | Đã seed & idempotent (`0` dup, giữ nguyên `id=3` & 10 legacy slugs) | Đầy đủ + `navigation` prev/next + `/listening` (`total=10`) | Đã kiểm chứng render đầy đủ Flashcards, Grammar, Reading, TTS Listening, Speaking, Writing | QA `0 issues`, `pytest` **114/114 PASS**, Chrome `1440×900` PASS | **Chưa deploy** *(giữ nguyên Neon Production theo yêu cầu)* |
| **English B2 Master** (`en-b2-argumentation`) | 5M / 10U / **50L** / **222 Ex** (`part20_en_b1_b2/en_b2_part1..3.py`) | Đã seed & idempotent (`0` dup, giữ nguyên `id=4` & 5 legacy slugs, VD: Capstone giữ `id=70`) | Đầy đủ + `navigation` prev/next + `/listening` (`total=10`) | Đã kiểm chứng Desktop Capstone (Bài 50/50) & Mobile `390×844` Debate Listening | QA `0 issues`, `pytest` **114/114 PASS**, Chrome `1440×900` & `390×844` PASS | **Chưa deploy** *(giữ nguyên Neon Production theo yêu cầu)* |
| **English A1 & A2 Master** (Part 19) | Không chỉnh sửa nội dung | Bảo toàn 100% (A1: 50L/211Ex, A2: 50L/216Ex) | Hoạt động đầy đủ | Catalog hiển thị đồng bộ `50 bài học` cho A1–B2 | QA `0 issues`, regression `test_part19` PASS | **Chưa deploy** *(đang cùng working tree local với Part 19)* |
| **37 cấp độ còn lại (7 ngôn ngữ)** | Không mở rộng trong Part 20 | Bảo toàn 100% (`85` bài học, `371` bài tập) | Hoạt động bình thường | Tương thích ngược 100% | Full regression `pytest` **114/114 PASS** | Không đổi |
| **Audio phòng thu / Neural TTS** | Ngoài phạm vi Part 20 | Khai báo trung thực `audio_status: "tts_only"` & `audio_source: "web_speech_tts"` | Trả rõ cả hai cờ trên API | Hiển thị badge cảnh báo `TTS trình duyệt + Transcript (chưa có audio phòng thu)` | Đã kiểm chứng API & Mobile Chrome UI | Không đổi |

---

## 2. Skills Applied (Verified & Actually Read)

Toàn bộ các Agent Skills liên quan đều đã được kiểm tra tồn tại và đọc trực tiếp file `SKILL.md` trước khi áp dụng (chạy trên **một Agent chính duy nhất**, không dùng `/swarm` hay multi-agent):

| Skill | Đường dẫn thực tế đã đọc | Vai trò áp dụng trong Part 20 |
|---|---|---|
| `using-superpowers` | `C:\Users\PC\.gemini\config\plugins\superpowers\skills\using-superpowers\SKILL.md` | Quy trình điều phối: audit trước, lập kế hoạch theo pha, xác minh bằng chứng thực tế trước khi kết luận. |
| `curriculum-design` | `C:\Users\PC\.gemini\config\skills\curriculum-design\SKILL.md` | Thiết kế tiến trình CEFR B1 → B2 theo Backward Design, phân tầng độ khó rõ ràng, không lặp kiến thức A1–A2. |
| `instructional-design` | `C:\Users\PC\.gemini\config\skills\instructional-design\SKILL.md` | Chuẩn hóa 6 khung sư phạm trong mỗi bài học (`introduction`, `learning_objectives`, `guided_practice`, `independent_practice`, `summary`, `knowledge_connection`). |
| `assessment-design` | `C:\Users\PC\.gemini\config\skills\assessment-design\SKILL.md` | Thiết kế 444 bài tập chấm điểm phân tầng Bloom (ngữ cảnh thực tế, phương án nhiễu hợp lý, giải thích dạy học) cùng Unit/Module/Final Assessments. |
| `systematic-debugging` | `C:\Users\PC\.gemini\config\skills\systematic-debugging\SKILL.md` | Truy nguyên nhân gốc 2 lỗi thực tế phát hiện trong quá trình kiểm thử (schema shape ở `en_b2_part3.py` và monkeypatch `ALL_PART16_GROUP_EXPANSIONS`). |
| `frontend-design` & `design-taste-frontend` | `C:\Users\PC\.gemini\config\skills\frontend-design\SKILL.md` & `design-taste-frontend\SKILL.md` | Kiểm định hiển thị trực quan `Curricula.tsx` trên Desktop `1440×900` và Mobile `390×844`, thêm tự cuộn lên đầu trang khi chuyển bài và bảo vệ render `Array.isArray(content.summary)`. |
| `testing` | `C:\Users\PC\.gemini\config\skills\testing\SKILL.md` | Viết suite kiểm thử xác định `test_part20_en_b1_b2_master_curriculum.py`, kiểm tra idempotency, bảo toàn tiến độ, không rò rỉ đáp án, và chạy đủ 114 tests. |
| `code-review` | `C:\Users\PC\.gemini\config\skills\code-review\SKILL.md` | Rà soát tương thích ngược Part 15–19, bảo mật không rò rỉ `correct_answer`, không chạm Neon Production. |

---

## 3. Phase 1 Audit Summary (Pre-Part-20 Baseline vs. Post-Part-20 Local DB)

Trước khi triển khai Part 20, kiểm toán trực tiếp Local DB `bearlingo` cho thấy:
- `en-b1-work-opinions` (`id=3`): có 5 Modules / 6 Units / **10 bài học legacy** (`id=6, 59, 60, 61, 62, 63, 64, 65, 66, 113`) / 40 bài tập (29 bài tập bài học + 1 UA + 6 MA + 4 FA) — trạng thái `PARTIAL`.
- `en-b2-argumentation` (`id=4`): có 3 Modules / 3 Units / **5 bài học legacy** (`id=7, 67, 68, 69, 70`) / 23 bài tập (14 bài tập bài học + 1 UA + 4 MA + 4 FA) — trạng thái `INSUFFICIENT` (0 Listening, 0 Speaking).

### Biến động cơ sở dữ liệu Local (`bearlingo`)

| Chỉ số | Baseline Part 19 | Sau Part 20 (Local & Test DB) | Biến động |
|---|---:|---:|---:|
| Ngôn ngữ (`languages`) | 7 | **7** | 0 |
| Cấp độ (`proficiency_levels`) | 41 | **41** | 0 |
| Giáo trình (`curricula`) | 41 | **41** | 0 |
| Chương (`curriculum_modules`) | 99 | **101** | +2 (B1: 5→5 tái dùng; B2: 3→5) |
| Unit (`curriculum_units`) | 110 | **121** | +11 (B1: 6→10; B2: 3→10) |
| Bài học (`curriculum_lessons`) | 200 | **285** | **+85** (100 bài B1–B2 mới/nâng cấp, 15 bài legacy giữ nguyên ID) |
| Bài tập chấm điểm (`curriculum_exercises`) | 861 | **1,242** | **+381** (B1: 222, B2: 222, thay cho 40 + 23 cũ) |
| Cấp độ đạt chuẩn `COMPLETE` (≥ 50 bài, 4 kỹ năng) | 2 / 41 (EN A1, A2) | **4 / 41 (EN A1, A2, B1, B2)** | +2 |
| Cấp độ mức `PARTIAL` | 1 / 41 (EN B1) | **0 / 41** | -1 |
| Cấp độ mức `INSUFFICIENT` | 38 / 41 | **37 / 41** | -1 |

---

## 4. English B1 Master Curriculum Architecture (`en-b1-work-opinions`, `id=3`)

- **Quy mô chuẩn CEFR B1:** 5 Chương · 10 Unit · **50 bài học chuyên sâu** · **222 bài tập chấm điểm** (150 bài tập bài học + 40 Unit Assessment + 20 Module Assessment + 12 Final Assessment) · thời lượng ước tính: **48 giờ**.
- **Độ phủ kỹ năng thực tế trên DB:** `52` mục Từ vựng có IPA & lỗi thường gặp · `10` chuyên đề Ngữ pháp · `10` bài Đọc hiểu · `10` bài Nghe hiểu (Web Speech TTS + transcript song ngữ) · `10` hoạt động Luyện nói · `10` bài Luyện viết có rubric & bài mẫu.
- **10/10 legacy slugs được bảo toàn in-place:** `en-b1-l01-present-perfect-vs-past`, `en-b1-present-perfect-career`, `en-b1-p18-listening-office-schedule`, `en-b1-l02-workplace-emails-updates`, `en-b1-l07-reported-speech-basics`, `en-b1-l06-relative-clauses-defining`, `en-b1-l05-passive-present-past`, `en-b1-l08-modals-deduction-present`, `en-b1-l03-first-conditional-plans`, `en-b1-l04-second-conditional-hypothetical`.

| Chương (Module) | Unit | Bài học | Bài tập bài học | Unit Ass. | Mod Ass. | Trọng tâm CEFR B1 |
|---|---|---:|---:|---:|---:|---|
| **M1:** Trải nghiệm Bước ngoặt & Nền tảng Sự nghiệp | U1: Personal Experiences & Turning Points | 5 | 15 | 4 | 4 | Narrative Tenses (Past Simple/Continuous/Perfect), kể bước ngoặt cuộc sống |
| | U2: Education, Qualifications & Career Paths | 5 | 15 | 4 | | Present Perfect Simple vs. Continuous vs. Past Simple (`en-b1-l01`, `en-b1-present-perfect-career`) |
| **M2:** Giao tiếp Công sở & Các mối quan hệ Xã hội | U3: Workplace Communication & Project Teamwork | 5 | 15 | 4 | 4 | Modals of obligation/permission (`must/have to/be allowed to`), điều phối lịch & email công sở (`en-b1-p18-listening-office-schedule`, `en-b1-l02`) |
| | U4: Relationships, Social Life & Reported Speech | 5 | 15 | 4 | | Reported Speech (statements, questions, requests — `en-b1-l07`) |
| **M3:** Du lịch – Văn hóa & Truyền thông – Công nghệ số | U5: Travel, Cultural Encounters & Living Abroad | 5 | 15 | 4 | 4 | Defining & Non-defining Relative Clauses (`who/which/that/whose/where` — `en-b1-l06`) |
| | U6: Media, News & Digital Technology | 5 | 15 | 4 | | Passive Voice (Present/Past/Present Perfect/Modal — `en-b1-l05`), an ninh mạng |
| **M4:** Môi trường Bền vững & Sức khỏe – Cân bằng Lối sống | U7: Environment, Urban Sustainability & Community Action | 5 | 15 | 4 | 4 | Modals of Deduction in the Present (`must/might/could/can't be` — `en-b1-l08`) |
| | U8: Health, Mental Well-Being & Modern Lifestyle | 5 | 15 | 4 | | Gerunds vs. Infinitives nâng cao, `used to / be used to / get used to` |
| **M5:** Tranh luận Quan điểm, Thương lượng & Tổng kết B1 | U9: Expressing Opinions, Persuasion & Negotiating Plans | 5 | 15 | 4 | 4 | First Conditional & Time Clauses (`unless/as soon as/in case` — `en-b1-l03`), bày tỏ quan điểm |
| | U10: Problem-Solving, Decision-Making & CEFR B1 Capstone | 5 | 15 | 4 | | Second Conditional (`en-b1-l04`), so sánh nâng cao & bài viết giải quyết vấn đề Capstone |
| **Final Assessment B1** | Tổng hợp toàn bộ 10 Unit & 4 kỹ năng | — | — | — | **12 câu** | Đạt ≥ 70% để hoàn tất chuẩn đầu ra CEFR B1 |

---

## 5. English B2 Master Curriculum Architecture (`en-b2-argumentation`, `id=4`)

- **Quy mô chuẩn CEFR B2:** 5 Chương · 10 Unit · **50 bài học chuyên sâu** · **222 bài tập chấm điểm** (150 bài tập bài học + 40 Unit Assessment + 20 Module Assessment + 12 Final Assessment) · thời lượng ước tính: **55 giờ**.
- **Độ phủ kỹ năng thực tế trên DB:** `52` mục Từ vựng học thuật/chuyên ngành có IPA & cặp dễ nhầm · `14` chuyên đề Ngữ pháp nâng cao · `10` bài Đọc hiểu chuyên sâu · `10` bài Nghe hiểu (Web Speech TTS + transcript song ngữ) · `10` hoạt động Luyện nói phản biện/thương lượng · `10` bài Luyện viết học thuật có rubric & bài mẫu.
- **5/5 legacy slugs được bảo toàn in-place:** `en-b2-l02-past-modals-deduction`, `en-b2-l01-mixed-conditionals`, `en-b2-l03-reporting-passive-structures`, `en-b2-concession-writing`, `en-b2-l04-counterargument-essay-writing` (giữ nguyên PK `id=70`).

| Chương (Module) | Unit | Bài học | Bài tập bài học | Unit Ass. | Mod Ass. | Trọng tâm CEFR B2 |
|---|---|---:|---:|---:|---:|---|
| **M1:** Giao tiếp Chuyên sâu & Năng lực Lãnh đạo Công sở | U1: Professional Communication, Register & Stakeholder Alignment | 5 | 15 | 4 | 4 | Register (Formal vs. Semi-formal), Future Continuous & Future Perfect |
| | U2: Workplace Challenges, Accountability & Leadership | 5 | 15 | 4 | | Past Modals of Deduction & Criticism (`must/can't/should/needn't have` — `en-b2-l02`) |
| **M2:** Vấn đề Xã hội & Xã hội Số – Đạo đức Công nghệ | U3: Social Issues, Inequality & Civic Responsibility | 5 | 15 | 4 | 4 | Advanced Passive, Causative (`have/get sth done`) & Impersonal Passive |
| | U4: Technology, AI Ethics & Digital Transformation | 5 | 15 | 4 | | Advanced Reporting Verbs (`accuse of`, `warn against`, `insist on`, `deny + V-ing`) |
| **M3:** Toàn cầu hóa – Bản sắc Văn hóa & Kinh tế Tuần hoàn | U5: Globalization, Cultural Identity & Economic Interdependence | 5 | 15 | 4 | 4 | Third & Mixed Conditionals + Inverted Conditionals (`Had...` — `en-b2-l01`) |
| | U6: Climate Policy, Circular Economy & Sustainability | 5 | 15 | 4 | | `Wish / If only` (Present/Past/Criticism), `Would rather` & `It's high time` |
| **M4:** Năng lực Truyền thông Phản biện & Học tập Suốt đời | U7: Media Literacy, Misinformation & Evidence Evaluation | 5 | 15 | 4 | 4 | Reporting Passive Structures (`is alleged/believed to have...` — `en-b2-l03`) & đàm phán bằng chứng |
| | U8: Higher Education, Research & Lifelong Learning | 5 | 15 | 4 | | Non-defining Relative Clauses with Prepositions (`none of which`, `in which`) & Reduced Clauses |
| **M5:** Tư duy Phản biện, Lập luận Nhượng bộ & Tổng kết Học thuật B2 | U9: Critical Thinking, Concession & Balanced Argumentation | 5 | 15 | 4 | 4 | `Although/Even though/Whereas/Much as` vs. `Despite/In spite of` vs. `Albeit/Nonetheless` (`en-b2-concession-writing`) |
| | U10: Academic & Formal Communication — CEFR B2 Capstone | 5 | 15 | 4 | | Nominalization, Participle Clauses (tránh dangling modifier), Hedging & Counterargument Essay Capstone (`en-b2-l04`, 220–260 từ) |
| **Final Assessment B2** | Tổng hợp toàn bộ 10 Unit & 4 kỹ năng | — | — | — | **12 câu** | Đạt ≥ 70% để hoàn tất chuẩn đầu ra CEFR B2 |

---

## 6. CEFR Vertical Progression (A1 → A2 → B1 → B2)

Không có nội dung sao chép giữa các cấp độ; lộ trình nâng cấp dọc đảm bảo độ khó tăng dần theo chuẩn CEFR:
- **A1 → A2:** Từ câu đơn sinh tồn (To Be, Present Simple/Continuous) lên kể chuyện quá khứ, tương lai cơ bản, so sánh, liên từ đơn giản.
- **A2 → B1:** Nâng cấp sang giao tiếp độc lập: phân biệt sắc thái Present Perfect Simple/Continuous vs. Past Simple, Narrative Tenses, Reported Speech, Passive Voice đa thì, Modals suy luận hiện tại, First & Second Conditionals và viết đoạn quan điểm 120–160 từ.
- **B1 → B2:** Nâng cấp sang giao tiếp chuyên sâu & học thuật: kiểm soát Register, Future Perfect/Continuous, Past Modals of Deduction/Criticism, Impersonal & Causative Passive, Reporting Verbs đa cấu trúc, Mixed Conditionals, Wish/If only/Would rather, Concession đa tầng (`Albeit/Much as/Nonetheless`), Nominalization, Participle Clauses, Hedging và Counterargument Essay 220–260 từ.

---

## 7. Backend Architecture, Seeding & Data Integrity

1. **Tái sử dụng hoàn toàn kiến trúc Part 19 (Zero Schema Migration):**
   - Gói nội dung mới đặt tại `backend/app/services/curriculum_packs/part20_en_b1_b2/` gồm `en_b1_part1.py`, `en_b1_part2.py`, `en_b1_part3.py`, `en_b2_part1.py`, `en_b2_part2.py`, `en_b2_part3.py` và `__init__.py` (xuất `PART20_EN_B1_B2_MASTER_CURRICULA`).
2. **Idempotent Upsert & Bảo toàn tiến độ 100% (`backend/app/services/curriculum_seed.py`):**
   - `sync_part19_en_master_curricula` (có alias `sync_en_master_curricula`) hợp nhất đồng bộ cả 4 Master Curricula (A1, A2, B1, B2) dưới PostgreSQL transaction advisory lock (`pg_advisory_xact_lock`).
   - Tái sử dụng in-place các bản ghi `Curriculum`, `CurriculumModule`, `CurriculumUnit` và tìm `CurriculumLesson` theo `slug` để giữ nguyên toàn bộ khóa chính `id` và khóa ngoại tiến độ học tập (`UserCurriculumEnrollment`, `UserCurriculumLessonProgress`, `UserExerciseSubmission`).
   - Loại bỏ `en-b1-work-opinions` và `en-b2-argumentation` khỏi `ALL_PART16_GROUP_EXPANSIONS` trong `part16_groups/__init__.py` (và bỏ qua trong `_backfill_part17_quality_and_assessments`) để tránh tạo chương/unit trùng lặp khi re-seed, đồng thời vẫn giữ nguyên khả năng mở rộng động qua `sync_part16_group_expansions()` (chứng minh bởi `test_part16_safe_expansion_preserves_user_progress_and_is_idempotent` PASS).
   - Cập nhật ngưỡng kiểm tra nhanh `seed_if_empty(db)`: `lesson_count < 285`.
3. **Bằng chứng Idempotency trên Local DB `bearlingo`:**
   - Lần chạy 1: `{'languages': 0, 'levels': 0, 'curricula': 0, 'lessons': 85, 'exercises': 381}`.
   - Lần chạy 2: `{'languages': 0, 'levels': 0, 'curricula': 0, 'lessons': 0, 'exercises': 0}` (0 bản ghi trùng).

---

## 8. API Compatibility & Security Verification

- **Endpoints đã xác minh thực tế:**
  - `GET /api/v1/curriculum/curricula/en-b1-work-opinions` & `en-b2-argumentation` → `200 OK` (`50` bài học, `5` chương, `10` unit, `final_assessment_count=12`).
  - `POST /api/v1/curriculum/curricula/{id}/enroll` → `201 Created`.
  - `GET /api/v1/curriculum/lessons/{id}` → trả đầy đủ `content`, `navigation` (`prev_lesson`, `next_lesson`, `lesson_index`, `total_lessons_in_curriculum=50`, `is_last_in_unit`, `unit_assessment_count`), **tuyệt đối không rò rỉ `correct_answer`**.
  - `POST /api/v1/curriculum/lessons/{id}/submit` → chấm điểm phía server, ngưỡng đạt 70%, chống cộng trùng bằng `idempotency_key` (`idempotent_replay: true` ở lần gửi lại).
  - `GET /api/v1/curriculum/units/{id}/assessment`, `/modules/{id}/assessment`, `/curricula/{id}/final-assessment` → trả đúng số câu (`4`, `4`, `12`), **không rò rỉ `correct_answer`**.
  - **Tương thích Part 18 `/api/v1/curriculum/listening`:**
    - `?language_code=en&level_code=B1` → `total: 10`, `audio_pipeline: "web_speech_tts"`, toàn bộ `items` có `audio_source == "web_speech_tts"`.
    - `?language_code=en&level_code=B2` → `total: 10`, `audio_pipeline: "web_speech_tts"`, toàn bộ `items` có `audio_source == "web_speech_tts"`.

---

## 9. Frontend Experience & Improvements

- **Tương thích trực tiếp trên `frontend/src/pages/Curricula.tsx`:**
  - Hiển thị trọn vẹn toàn bộ thành phần B1 & B2: thẻ Flashcards có IPA, collocations, ngữ cảnh, lỗi thường gặp, cặp từ dễ nhầm; bảng công thức & so sánh ngữ pháp; bài đọc hiểu kèm bản dịch toggle & từ vựng nổi bật; bài luyện nghe có tốc độ 0.75x/0.9x/1.0x, badge TTS minh bạch và transcript song ngữ; phần luyện nói có hội thoại mẫu + cụm từ hữu ích; phần luyện viết có mục tiêu số từ, khung nháp đếm từ trực tiếp, rubric và bài mẫu.
- **Cải tiến trực tiếp trong Part 20 (`frontend/src/pages/Curricula.tsx`):**
  - Tự động cuộn lên đầu trang (`window.scrollTo({ top: 0 })`) khi người học chuyển sang `← Bài trước` / `Bài tiếp theo →` ở cuối các bài học B1–B2 dài.
  - Bổ sung kiểm tra phòng thủ `Array.isArray(content.summary)` để tránh lỗi runtime nếu dữ liệu legacy có dạng khác.
- **TypeScript & Production Build:**
  - `npm run typecheck` (`tsc --noEmit`): **PASS (0 errors)**.
  - `npm run build` (`tsc --noEmit && vite build`): **PASS (66 modules transformed, built in 1.46s)**.

---

## 10. Automated Content QA Validation

Đã nâng cấp bộ kiểm định `validate_master_curriculum()` trong `backend/app/services/content_validator.py` để kiểm tra bổ sung kiểu dữ liệu của `guided_practice` (`dict`), `independent_practice` (`dict`), `summary` (`list`) và `knowledge_connection` (`dict`), đảm bảo khớp 100% hợp đồng render của Frontend.

### Kết quả thực thi thực tế trên Local DB `bearlingo`

| Giáo trình | Modules | Units | Lessons | Exercises | Placeholder / Duplicate / Answer Errors | Kết quả `validate_master_curriculum()` |
|---|---:|---:|---:|---:|---:|---|
| `en-a1-foundations` (Part 19) | 5 | 10 | 50 | 211 | 0 | **PASS (`0 issues`)** |
| `en-a2-everyday-past-travel` (Part 19) | 5 | 10 | 50 | 216 | 0 | **PASS (`0 issues`)** |
| `en-b1-work-opinions` (Part 20) | 5 | 10 | 50 | 222 | 0 | **PASS (`0 issues`)** |
| `en-b2-argumentation` (Part 20) | 5 | 10 | 50 | 222 | 0 | **PASS (`0 issues`)** |

---

## 11. Backend & Frontend Automated Test Results

### Backend Full Regression Suite (`pytest -q`)
- **Lệnh chạy:** `pytest -q` trong `backend/` trên database kiểm thử `bear_test`.
- **Kết quả cuối cùng:** **`114 passed, 0 failed, 0 skipped, 0 errors`** (1 warning deprecate từ `starlette.testclient`, thời gian `132.78s`).
- **Bao gồm các test mới của Part 20 (`backend/tests/test_part20_en_b1_b2_master_curriculum.py`):**
  1. `test_part20_b1_b2_and_a1_a2_master_curricula_qa_validator_zero_issues` — PASS
  2. `test_part20_idempotent_reseed_preserves_legacy_b1_b2_ids_and_user_progress` — PASS
  3. `test_part20_b1_and_b2_api_learner_journey_listening_and_assessments` — PASS
- **Các regression suites cốt lõi tiếp tục PASS 100%:** Auth, Curriculum Part 15, Curriculum Part 16 (bao gồm `test_part16_safe_expansion_preserves_user_progress_and_is_idempotent`), AI Tutor Part 10 & Part 18, Listening & Speaking Part 18, Release Hardening & Concurrent Seed (`test_part18_2_release_hardening.py` cập nhật đúng baseline `(7, 41, 41, 101, 121, 285, 1242)`), Part 19 A1–A2 (`test_part19_en_master_curriculum.py`), Gamification, Notifications, Recommendations, Admin RBAC.

### Frontend Build & Type Check
- `npm run typecheck`: **PASS (0 errors)**.
- `npm run build`: **PASS (`dist/assets/Curricula-DtTRppty.js 45.45 kB`, 0 warnings/errors)**.

---

## 12. Live Headless Chrome Browser E2E Verification (Desktop & Mobile)

Kiểm thử chạy trên trình duyệt Chrome thật (headless CDP) kết nối đồng thời tới FastAPI local (`127.0.0.1:8000`) và Vite (`127.0.0.1:5173`), kiểm tra DOM + chụp ảnh màn hình và dọn sạch tài khoản QA tạm sau khi chạy:

| Kịch bản kiểm thử | Viewport | Kết quả xác minh thực tế | API Errors (`/api/`) | Horizontal Overflow |
|---|---|---|---|---|
| Catalog `/curricula` (hiển thị đồng bộ 50 bài cho A1–B2) | Desktop `1440×900` | PASS (`matches50Count=8`, `hasB1Title=true`, `hasB2Title=true`) | 0 | `false` (`1425/1440`) |
| Chi tiết B1 `/curricula/en-b1-work-opinions` | Desktop `1440×900` | PASS (`0/50 bài`, `5 chương`, bộ lọc kỹ năng, `Kiểm tra Unit`, `12 câu hỏi` Final) | 0 | `false` |
| B1 Bài 1.1 (`id=215`) — Flashcards & 6 khung sư phạm | Desktop `1440×900` | PASS (IPA, Ngữ cảnh, Lưu ý lỗi, Hướng dẫn, Tự thực hành, Ghi nhớ, `Bài 1/50`, `Bài tiếp theo →`) | 0 | `false` |
| B2 Capstone Bài 10.5 (`id=70` legacy preserved) | Desktop `1440×900` | PASS (`Bài 50/50`, Grammar, Speaking, Writing `220–260 từ`, Guided/Independent, Summary, `Kiểm tra Unit (4 câu)`, `Làm Final Assessment →`) | 0 | `false` |
| B2 Bài 9.4 Debate Listening (`id=295`) | Mobile `390×844` | PASS (Badge TTS minh bạch, bật/tắt Transcript song ngữ Anh–Việt, `← Bài trước` / `Bài tiếp theo →`, thanh cuộn Mobile Nav bên trái giữ nguyên) | 0 | `false` (`390/390`) |

> **Ghi chú minh bạch về console trong môi trường offline sandbox:** Không phát sinh bất kỳ JS runtime exception hay lỗi `/api/` nào (`failedRequests: []`). Các thông báo `net::ERR_NAME_NOT_RESOLVED` chỉ xuất phát từ việc sandbox không có internet để tải Google Fonts ngoài và `404` cho `/favicon.ico`.

---

## 13. Bugs Caught & Fixed During Part 20 Verification

1. **Lệch cấu trúc `en_b2_part3.py` so với schema chuẩn Frontend (`Curricula.tsx`):**
   - *Phát hiện:* Qua rà soát trực tiếp `Curricula.tsx` và script audit key JSONB, phát hiện 10 bài học cuối B2 ban đầu dùng `summary` dạng `str` và `guided_practice`/`independent_practice` dạng `list` (trong khi `Curricula.tsx` gọi `content.summary.map(...)` và đọc object `{steps, worked_example}`).
   - *Cách xử lý:* Chuẩn hóa 100% cả 10 bài trong `en_b2_part3.py` theo đúng schema canonical Part 19/20, nâng cấp `validate_master_curriculum()` để tự động chặn lỗi kiểu dữ liệu này trong tương lai, và thêm kiểm tra `Array.isArray(content.summary)` trong `Curricula.tsx`.
2. **Xung đột monkeypatch trong `test_part16_safe_expansion_preserves_user_progress_and_is_idempotent`:**
   - *Phát hiện:* Khi đặt bộ lọc bỏ qua slug master trực tiếp trong `sync_part16_group_expansions()`, bài test Part 16 monkeypatch `ALL_PART16_GROUP_EXPANSIONS` cho `en-b1-work-opinions` bị bỏ qua.
   - *Cách xử lý:* Chuyển việc loại trừ `en-b1-work-opinions` & `en-b2-argumentation` sang bước đăng ký `ALL_PART16_GROUP_EXPANSIONS` trong `part16_groups/__init__.py` để vừa chống trùng lặp khi seed thường vừa bảo toàn hoàn toàn khả năng mở rộng động trong bài test Part 16.
3. **Khớp đúng hợp đồng phản hồi `GET /api/v1/curriculum/listening`:**
   - *Phát hiện:* Endpoint trả về object `{total, audio_pipeline, items}` (không phải top-level array). Đã xác minh chính xác `total == 10` và `audio_source == "web_speech_tts"` cho cả B1 và B2.

---

## 14. Exact Files Created & Modified in Part 20

### File mới tạo trong Part 20
- `backend/app/services/curriculum_packs/part20_en_b1_b2/__init__.py`
- `backend/app/services/curriculum_packs/part20_en_b1_b2/en_b1_part1.py`
- `backend/app/services/curriculum_packs/part20_en_b1_b2/en_b1_part2.py`
- `backend/app/services/curriculum_packs/part20_en_b1_b2/en_b1_part3.py`
- `backend/app/services/curriculum_packs/part20_en_b1_b2/en_b2_part1.py`
- `backend/app/services/curriculum_packs/part20_en_b1_b2/en_b2_part2.py`
- `backend/app/services/curriculum_packs/part20_en_b1_b2/en_b2_part3.py`
- `backend/tests/test_part20_en_b1_b2_master_curriculum.py`
- `PART_20_MASTER_REPORT.md` *(báo cáo tổng hợp duy nhất của Part 20)*

### File đã cập nhật trong Part 20
- `backend/app/services/curriculum_packs/part16_groups/__init__.py` *(loại trừ B1–B2 đã nâng cấp lên Master Curricula khỏi bảng mở rộng legacy Part 16)*
- `backend/app/services/curriculum_seed.py` *(hợp nhất Part 19 A1–A2 và Part 20 B1–B2 vào luồng upsert in-place idempotent, cập nhật `seed_if_empty` lên `285`)*
- `backend/app/services/content_validator.py` *(bổ sung kiểm tra strict kiểu dữ liệu `guided_practice`, `independent_practice`, `summary`, `knowledge_connection`)*
- `frontend/src/pages/Curricula.tsx` *(tự động cuộn lên đầu trang khi đổi bài học và phòng thủ `Array.isArray(content.summary)`)*
- `backend/tests/test_part18_2_release_hardening.py` *(cập nhật hằng số baseline chính xác `(7, 41, 41, 101, 121, 285, 1242)` & `285` bài học)*
- `backend/tests/test_part19_en_master_curriculum.py` *(cập nhật hằng số baseline chính xác `(7, 41, 41, 101, 121, 285, 1242)`)*

---

## 15. Known Limitations & Honest Disclosures

1. **Âm thanh luyện nghe (Listening Audio):** Toàn bộ 20 bài nghe mới của English B1 (10 bài) và B2 (10 bài) sử dụng **Web Speech API TTS trình duyệt** kèm transcript song ngữ Anh–Việt, tốc độ điều chỉnh 0.75x/0.9x/1.0x và nhãn minh bạch `audio_status: "tts_only"` / `audio_source: "web_speech_tts"`. Chưa có file thu âm phòng thu hay Neural TTS (đúng giới hạn phạm vi Part 20).
2. **Độ phủ toàn nền tảng (4/41 cấp độ `COMPLETE`):** Sau Part 20, toàn bộ 4 cấp độ tiếng Anh phổ biến nhất (**A1, A2, B1, B2**) đã đạt chuẩn Master Curriculum (200 bài học, 871 bài tập). Còn **37/41 cấp độ** (English C1–C2, Chinese HSK 1–6, Japanese JLPT N5–N1, Korean TOPIK 1–6, French/German/Spanish A1–C2) vẫn giữ cấu trúc nền Part 16–18 (`85` bài học) để triển khai ở các Part tiếp theo.
3. **Môi trường Production chưa cập nhật:** Toàn bộ thay đổi Part 19 & Part 20 hiện chỉ tồn tại ở working tree local và database local/test. Neon PostgreSQL Production, GitHub `origin/master` và Vercel Production hoàn toàn chưa bị tác động.

---

## 16. Safe Next Steps (Awaiting Explicit User Approval)

Khi người dùng sẵn sàng đưa Part 19 + Part 20 lên Production (chỉ thực hiện khi có xác nhận rõ ràng):
1. Rà soát `git diff`, commit & push lên `origin/master` và chờ GitHub Actions CI PASS.
2. Backup Neon PostgreSQL Production (Neon Branch Snapshot + `pg_dump -Fc` qua `DATABASE_URL_UNPOOLED`).
3. Không cần chạy Alembic migration mới (schema giữ nguyên `i7d1a53b0f64`); chỉ chạy `ensure_curriculum_seeded()` idempotent trên Production và xác minh `(7, 41, 41, 101, 121, 285, 1242)` cùng toàn bộ dữ liệu người dùng được bảo toàn 100%.
4. Xác minh Vercel deployment và smoke test trên Production.
5. Kế hoạch nội dung tiếp theo (Part 21+): hoàn thiện **English C1–C2 Master Curricula** (khép kín 6/6 cấp độ tiếng Anh) hoặc mở rộng sang nhóm ngôn ngữ tiếp theo (Chinese HSK / Japanese JLPT / Korean TOPIK).

---

## 17. Final Verdict

- **Kết luận cho phạm vi Local/Test của Part 20:** **`PASS`**
  - **100% nội dung mục tiêu hoàn thành:** English B1 (5M / 10U / 50L / 222Ex) + English B2 (5M / 10U / 50L / 222Ex) đạt `0 issues` trên bộ kiểm định tự động `validate_master_curriculum()`.
  - **100% bảo toàn dữ liệu & idempotency:** Tất cả 15 slug legacy của B1–B2 giữ nguyên PK `id`, không trùng lặp khi seed lại nhiều lần hoặc song song đa luồng (`pg_advisory_xact_lock`).
  - **100% kiểm thử tự động & trình duyệt đạt:** Backend **`114/114 passed`**, Frontend `typecheck` & `vite build` **`0 errors`**, Headless Chrome Desktop `1440×900` & Mobile `390×844` **`5/5` trang đạt, `0` lỗi API, `0` horizontal overflow**.
  - **100% tuân thủ quy tắc an toàn:** Không chạm Neon Production, không deploy Vercel, không commit/push GitHub, không lộ credentials.
