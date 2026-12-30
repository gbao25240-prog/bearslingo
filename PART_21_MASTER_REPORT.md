# BEARLINGO — PART 21 MASTER REPORT
## English C1–C2 Master Curricula (Full Implementation, Validation, Regression & Verification)

> **Ngày lập báo cáo:** 2026-12-30  
> **Nhánh & Commit gốc:** `master` tại `8d1cc11` *(chưa commit/push GitHub, chưa deploy Vercel, chưa chỉnh sửa Neon Production)*  
> **Môi trường thao tác & kiểm thử:** Local PostgreSQL (`bearlingo @ localhost`) & Test PostgreSQL (`bear_test`)  
> **Alembic Schema Revision:** `i7d1a53b0f64` *(không cần migration mới — tương thích 100% với cấu trúc bảng & cột `JSONB` hiện hữu)*  
> **Tuyên bố phạm vi học thuật:** Nội dung C1–C2 được biên soạn **định hướng theo khung CEFR (CEFR-oriented)** cho mục tiêu học tập chuyên sâu, **không tuyên bố là chứng chỉ khảo thí CEFR chính thức**.

---

## 1. Tóm tắt điều hành & Ma trận 6 trạng thái xác minh

Part 21 hoàn tất trọn vẹn **hệ giáo trình chuẩn tiếng Anh đầy đủ 6/6 cấp độ CEFR (A1 → C2)** trên BEARLINGO bằng cách mở rộng trực tiếp kiến trúc Part 19–20 (không tạo hệ thống song song, không phá vỡ dữ liệu hay tiến độ cũ):

- **English C1 — Advanced (`en-c1-nuanced-discourse`, `id=5`):** nâng cấp in-place từ 4 bài học / 18 bài tập lên **5 Chương, 10 Unit, 50 bài học đầy đủ và 222 bài tập chấm điểm tự động** (150 bài tập bài học + 40 Unit Assessment + 20 Module Assessment + 12 Final Assessment), bảo toàn nguyên vẹn ID của cả **4/4 slug legacy**.
- **English C2 — Proficiency (`en-c2-rhetoric-precision`, `id=6`):** nâng cấp in-place từ 3 bài học / 13 bài tập lên **5 Chương, 10 Unit, 50 bài học đầy đủ và 222 bài tập chấm điểm tự động** (150 bài tập bài học + 40 Unit Assessment + 20 Module Assessment + 12 Final Assessment), bảo toàn nguyên vẹn ID của cả **3/3 slug legacy**.
- **Toàn hệ tiếng Anh (A1–C2):** đạt tròn **300 bài học chuyên sâu** (`6 × 50`) và **1.315 bài tập chấm điểm** (`211 + 216 + 222 + 222 + 222 + 222`), tất cả **6/6 cấp độ đạt `0 issues`** qua trình kiểm định tự động `validate_master_curriculum()`.

### Ma trận 6 trạng thái xác minh (Minh bạch tuyệt đối)

| Hạng mục | 1. Đã tạo trong Code | 2. Trong Local DB (`bearlingo`) | 3. Hoạt động qua API | 4. Render trên Frontend | 5. Đã kiểm thử thực tế | 6. Triển khai Production |
|---|---|---|---|---|---|---|
| **English C1 Master** (`en-c1-nuanced-discourse`) | 5M / 10U / **50L** / **222 Ex** (`part21_en_c1_c2/en_c1_part1..3.py`) | Đã seed & idempotent (`0` dup, giữ `id=5` & 4 legacy IDs `8, 71, 72, 73`) | Đầy đủ + `navigation` prev/next + `/listening` (`total=10`) + 0 lộ `correct_answer` | Đã kiểm chứng `/curricula`, trang C1 & Bài 1.1 (`1440×900`) | QA `0 issues`, `pytest` **117/117 PASS** + **3/3** sau polish, Chrome E2E PASS | **Chưa deploy** *(giữ nguyên Neon Production theo yêu cầu)* |
| **English C2 Master** (`en-c2-rhetoric-precision`) | 5M / 10U / **50L** / **222 Ex** (`part21_en_c1_c2/en_c2_part1..3.py`) | Đã seed & idempotent (`0` dup, giữ `id=6` & 3 legacy IDs `9, 74, 75`) | Đầy đủ + `navigation` prev/next + `/listening` (`total=10`) + 0 lộ `correct_answer` | Đã kiểm chứng trang C2, Capstone Bài 50/50 (`1440×900`) & Viva Voce Listening (`390×844`) | QA `0 issues`, `pytest` **117/117 PASS** + **3/3** sau polish, Chrome Desktop & Mobile E2E PASS | **Chưa deploy** *(giữ nguyên Neon Production theo yêu cầu)* |
| **English A1–B2 Master** (Parts 19–20) | Không sửa nội dung (chỉ cập nhật assertion tổng DB trong test) | Bảo toàn 100% (`200L / 871Ex`) | Hoạt động đầy đủ | Catalog hiển thị đồng bộ `50 bài học` cho đủ **6/6 cấp độ A1–C2** | QA `0 issues` cả 4 cấp độ, regression `test_part19` & `test_part20` PASS | **Chưa deploy** *(đang cùng working tree local)* |
| **35 cấp độ của 6 ngôn ngữ còn lại** | Không mở rộng trong Part 21 | Bảo toàn 100% (`78` bài học, `340` bài tập) | Hoạt động bình thường | Tương thích ngược 100% | Full backend regression **117/117 PASS** | Không đổi |
| **Audio phòng thu / Neural TTS** | Ngoài phạm vi Part 21 | Khai báo trung thực `audio_status: "tts_only"` & `audio_source: "web_speech_tts"` | Trả rõ cả hai cờ trên API & `/listening` | Hiển thị badge cảnh báo `TTS trình duyệt + Transcript (chưa có audio phòng thu)` | Đã kiểm chứng API & Mobile Chrome `390×844` | Không đổi |

---

## 2. Agent Skills đã xác minh và áp dụng

Toàn bộ công việc Part 21 được thực hiện bởi **một Agent chính duy nhất** (không dùng `/swarm` hay multi-agent). Các Skills dưới đây đều đã được kiểm tra tồn tại và đọc trực tiếp tệp `SKILL.md` trước khi áp dụng:

| Skill | Đường dẫn thực tế đã đọc | Vai trò áp dụng thực tế trong Part 21 |
|---|---|---|
| `using-superpowers` | `C:\Users\PC\.gemini\config\plugins\superpowers\skills\using-superpowers\SKILL.md` | Quy trình điều phối 5 pha (Audit → C1 → C2 → Seed/Test/E2E → Report), yêu cầu bằng chứng thực thi trước mọi tuyên bố PASS. |
| `curriculum-design` | `C:\Users\PC\.gemini\config\skills\curriculum-design\SKILL.md` | Thiết kế Backward Design (UbD) cho C1 & C2, đảm bảo phân tầng năng lực thực chất giữa B2 → C1 → C2 và không sao chép nội dung. |
| `instructional-design` | `C:\Users\PC\.gemini\config\skills\instructional-design\SKILL.md` | Chuẩn hóa 6 thành phần sư phạm trong toàn bộ 100 bài học (`introduction`, `learning_objectives`, `guided_practice`, `independent_practice`, `summary`, `knowledge_connection`). |
| `assessment-design` | `C:\Users\PC\.gemini\config\skills\assessment-design\SKILL.md` | Xây dựng 444 bài tập chấm điểm phân tầng Bloom bậc cao (phân tích, đánh giá, tổng hợp, biên tập tu từ), phương án nhiễu hợp lý và giải thích dạy học chi tiết. |
| `testing` | `C:\Users\PC\.gemini\config\skills\testing\SKILL.md` | Viết suite kiểm thử xác định `test_part21_en_c1_c2_master_curriculum.py`, chạy đủ 117 backend tests + build frontend + Chrome E2E. |
| `code-review` | `C:\Users\PC\.gemini\config\skills\code-review\SKILL.md` | Rà soát tích hợp seed, tương thích ngược Part 15–20, bảo mật không rò rỉ `correct_answer`, không chạm Production. |
| `systematic-debugging` | `C:\Users\PC\.gemini\config\skills\systematic-debugging\SKILL.md` | Truy vết chính xác các lỗi văn bản/hiển thị thực tế (7 chuỗi drafting artifact và 28 cặp `**...**` markdown thô phát hiện từ ảnh chụp Chrome). |
| `frontend-design` & `design-taste-frontend` | `C:\Users\PC\.gemini\config\skills\frontend-design\SKILL.md` & `design-taste-frontend\SKILL.md` | Kiểm định trực quan ảnh chụp Chrome thực tế trên Desktop `1440×900` và Mobile `390×844` (hierarchy, typography, badge TTS trung thực, không tràn ngang). |

---

## 3. Kiến trúc & dữ liệu trước Part 21 (Baseline vs. Sau Part 21)

### Hiện trạng trước Part 21 (đọc trực tiếp từ Local DB `bearlingo`)
- `en-c1-nuanced-discourse` (`id=5`, `level_id=5`): 3 Modules / 3 Units / **4 bài học legacy** (`id=8` `en-c1-negative-inversion`, `id=71` `en-c1-l01-cleft-sentences-emphasis`, `id=72` `en-c1-l02-participle-clauses-hedging`, `id=73` `en-c1-l03-nominalization-cohesion`) / **18 bài tập** (11 lesson + 1 UA + 3 MA + 3 FA) — xếp loại `INSUFFICIENT` (thiếu toàn bộ Listening & Speaking).
- `en-c2-rhetoric-precision` (`id=6`, `level_id=6`): 2 Modules / 2 Units / **3 bài học legacy** (`id=9` `en-c2-subjunctive-precision`, `id=74` `en-c2-l01-inverted-conditionals`, `id=75` `en-c2-l02-rhetorical-editing-precision`) / **13 bài tập** (8 lesson + 1 UA + 1 MA + 3 FA) — xếp loại `INSUFFICIENT` (thiếu toàn bộ Reading, Listening & Speaking).
- Kiến trúc tái sử dụng nguyên vẹn: `curriculum_seed.py` (transaction advisory lock + in-place upsert bảo toàn khóa chính), `content_validator.py` (`validate_master_curriculum()`), `api/curriculum.py` (chấm điểm server-side + idempotency + `navigation` prev/next + `/listening`), và `frontend/src/pages/Curricula.tsx` (không cần sửa 1 dòng Frontend hay Alembic migration nào).

### Biến động cơ sở dữ liệu Local (`bearlingo`) & Test (`bear_test`)

| Chỉ số | Baseline sau Part 20 | Sau Part 21 (Local & Test DB) | Biến động |
|---|---:|---:|---:|
| Ngôn ngữ (`languages`) | 7 | **7** | 0 |
| Cấp độ (`proficiency_levels`) | 41 | **41** | 0 |
| Giáo trình (`curricula`) | 41 | **41** | 0 |
| Chương (`curriculum_modules`) | 101 | **106** | **+5** (C1: 3→5 tái dùng 3; C2: 2→5 tái dùng 2) |
| Unit (`curriculum_units`) | 121 | **136** | **+15** (C1: 3→10; C2: 2→10) |
| Bài học (`curriculum_lessons`) | 285 | **378** | **+93** (100 bài C1–C2, giữ nguyên 7 PK legacy `8,9,71,72,73,74,75`) |
| Bài tập chấm điểm (`curriculum_exercises`) | 1,242 | **1,655** | **+413** (C1: 222 + C2: 222, thay cho 18 + 13 cũ) |
| Cấp độ đạt chuẩn `COMPLETE` (≥ 50 bài, 4 kỹ năng) | 4 / 41 (EN A1–B2) | **6 / 41 (100% English A1–C2)** | **+2** |
| Cấp độ mức `PARTIAL` | 0 / 41 | **0 / 41** | 0 |
| Cấp độ mức `INSUFFICIENT` | 37 / 41 | **35 / 41** *(6 ngôn ngữ ngoài tiếng Anh)* | **-2** |

---

## 4. Cấu trúc giáo trình English C1 — Advanced (`en-c1-nuanced-discourse`, `id=5`)

- **Tiêu đề:** *English C1: Diễn ngôn Học thuật, Sắc thái Chuyên môn & Tổng hợp Phản biện (Định hướng CEFR C1 — 10 Unit)*
- **Quy mô:** 5 Chương · 10 Unit · **50 bài học chuyên sâu** · **222 bài tập chấm điểm** (150 lesson + 40 Unit Assessment + 20 Module Assessment + 12 Final Assessment) · thời lượng ước tính: **65 giờ**.
- **4/4 slug legacy bảo toàn PK in-place:** `en-c1-negative-inversion` (`id=8` → U1.2), `en-c1-l01-cleft-sentences-emphasis` (`id=71` → U2.2), `en-c1-l02-participle-clauses-hedging` (`id=72` → U3.2), `en-c1-l03-nominalization-cohesion` (`id=73` → U5.2).

| Chương (Module) | Unit | Bài học | Bài tập bài học | Unit Ass. | Mod Ass. | Trọng tâm năng lực định hướng CEFR C1 |
|---|---|---:|---:|---:|---:|---|
| **M1:** Giao tiếp Chuyên sâu, Cấu trúc Nhấn mạnh & Sắc thái Ngữ dụng C1 | U1: Register Shifting, Diplomatic Hedging & Negative Inversion | 5 | 15 | 4 | 4 | Giao tiếp ngoại giao, phủ định/giới hạn đảo ngữ (`Not only/Seldom/Only after/Under no circumstances` — `en-c1-negative-inversion`), biên bản họp chiến lược |
| | U2: Information Focus, Clefting & Implicit Stance | 5 | 15 | 4 | | Câu chẻ It/Wh/All-clefts (`en-c1-l01`), đọc vị thái độ ẩn ý, đối thoại đa bên |
| **M2:** Tư duy Phản biện, Rào đón Nhận thức luận & Lập luận Phức hợp | U3: Epistemic Modality, Participle Clauses & Academic Caution | 5 | 15 | 4 | 4 | Perfect/Passive Participles, `With`-absolutes, hedging nhận thức luận (`en-c1-l02`), tránh dangling modifier |
| | U4: Evaluating Methodology, Causal Fallacies & Counter-Evidence | 5 | 15 | 4 | | Fronted Adjective + `though/as`, `Notwithstanding`, `Be that as it may`, phê bình phương pháp luận & ngụy biện nhân quả |
| **M3:** Diễn ngôn Học thuật, Liên kết Văn bản & Đề xuất Điều hành C1 | U5: Nominalization, Shell Nouns & Cross-Paragraph Cohesion | 5 | 15 | 4 | 4 | Danh từ hóa học thuật, Given-to-New flow, Shell Nouns (`en-c1-l03`), liên kết văn bản đa đoạn |
| | U6: Executive Proposals, Complex Prepositions & Stakeholder Persuasion | 5 | 15 | 4 | | Cụm giới từ phức (`in light of`, `pursuant to`, `with a view to`), thuyết phục cổ đông & đề xuất điều hành |
| **M4:** Xã hội, Quản trị Công nghệ Mới & Chuyển dịch Vĩ mô Toàn cầu | U7: Algorithmic Governance, Bioethics & Institutional Trust | 5 | 15 | 4 | 4 | Putative `should` & Mandative Subjunctive trong quy định công nghệ/đạo đức sinh học, điều trần chính sách AI |
| | U8: Geoeconomics, Demographic Shifts & Urban Resilience | 5 | 15 | 4 | | Cấu trúc dự báo/tương lai trong quá khứ (`was/were to have V3`, `be poised/set to`), phân tích vĩ mô & nhân khẩu học |
| **M5:** Tổng hợp Đa nguồn, Thuyết trình Trừu tượng & Tổng kết CEFR C1 | U9: Multi-Source Critical Synthesis & Analytical Report Writing | 5 | 15 | 4 | 4 | Cấu trúc tương phản định chuẩn (`not X so much as Y`, `far from V-ing`), tổng hợp báo cáo đa nguồn 240–280 từ |
| | U10: Abstract Topic Presentation, Hostile Q&A & CEFR C1 Capstone | 5 | 15 | 4 | | Điều hướng diễn ngôn trình bày, tháo gỡ câu hỏi gài bẫy (`beg the question`), Capstone C1 (280–320 từ + thuyết trình) |
| **Final Assessment C1** | Đánh giá tổng hợp toàn bộ 10 Unit | — | — | — | **12 câu** | Đạt ≥ 70% để hoàn tất chuẩn đầu ra định hướng CEFR C1 |

---

## 5. Cấu trúc giáo trình English C2 — Proficiency (`en-c2-rhetoric-precision`, `id=6`)

- **Tiêu đề:** *English C2: Tinh thông Ngôn ngữ, Tu từ Học, Triết luận & Biến hóa Đa Thanh ghi (Định hướng CEFR C2 — 10 Unit)*
- **Quy mô:** 5 Chương · 10 Unit · **50 bài học chuyên sâu** · **222 bài tập chấm điểm** (150 lesson + 40 Unit Assessment + 20 Module Assessment + 12 Final Assessment) · thời lượng ước tính: **75 giờ**.
- **3/3 slug legacy bảo toàn PK in-place:** `en-c2-subjunctive-precision` (`id=9` → U1.2), `en-c2-l01-inverted-conditionals` (`id=74` → U2.2), `en-c2-l02-rhetorical-editing-precision` (`id=75` → U5.5).

| Chương (Module) | Unit | Bài học | Bài tập bài học | Unit Ass. | Mod Ass. | Trọng tâm năng lực định hướng CEFR C2 |
|---|---|---:|---:|---:|---:|---|
| **M1:** Tinh thông Ngôn ngữ, Vi Sắc thái Từ vựng & Tính Kinh tế Cú pháp C2 | U1: Near-Synonym Discrimination, Semantic Prosody & Subjunctive Mastery | 5 | 15 | 4 | 4 | Hào quang định giá từ vựng (`intransigent` vs `steadfast`), toàn phổ Mandative & Formulaic Subjunctive (`lest`, `be it`, `suffice it to say` — `en-c2-subjunctive-precision`) |
| | U2: Formal Conditional Inversion, Ellipsis & Syntactic Economy | 5 | 15 | 4 | | Đảo ngữ điều kiện `Were... to / Should / Had` (`en-c2-l01`), Ellipsis & Substitution (`do so`, `if so`, `if not`, `so as not to`) |
| **M2:** Giải mã Hàm ý Sâu, Châm biếm – Nói giảm (Litotes) & Tổng hợp Biện chứng C2 | U3: Irony, Understatement (Litotes) & Pragmatic Subtext | 5 | 15 | 4 | 4 | Giải mã châm biếm khô (dry irony), Litotes (`not without`, `anything but`, `less than candid`, `scarcely`), sắc thái ngoại giao lạnh |
| | U4: Nominative Absolute Constructions & Dialectical Tri-Source Synthesis | 5 | 15 | 4 | | Mệnh đề Phân từ Tuyệt đối không dùng `With` (`All remedies having been exhausted...`), tổng hợp biện chứng 3 trường phái (`subsume`) |
| **M3:** Nghệ thuật Tu từ Học, Biên tập Sắc thái & Phân tích Diễn ngôn Phê phán C2 | U5: Rhetorical Architecture, Prosodic Rhythm & Precision Editing | 5 | 15 | 4 | 4 | Antithesis, Chiasmus (`A–B → B'–A'`), Ascending Tricolon, biên tập diệt tautology & mixed metaphor (`en-c2-l02`) |
| | U6: Conceptual Metaphor, Ideological Framing & Concessive Verb Fronting | 5 | 15 | 4 | | Phân tích diễn ngôn phê phán (CDA), phát hiện tiền giả định & ẩn dụ ý thức hệ, Concessive Verb Fronting (`Try as they might`, `Fail though it may`) |
| **M4:** Văn học, Phong cách học Tự sự, Triết học Khoa học & Phi hư cấu Phức hợp C2 | U7: Literary Stylistics, Narrative Voice & Free Indirect Discourse | 5 | 15 | 4 | 4 | Phong cách học văn chương, diễn ngôn gián tiếp tự do (Free Indirect Discourse), điểm nhìn tự sự & người kể bất khả tín |
| | U8: Epistemology, Philosophy of Science & Resumptive Multi-Clause Prose | 5 | 15 | 4 | | Nhận thức luận (`falsifiable`, `epistemic humility`, `reify`), Resumptive & Summative Modifiers duy trì sự trong sáng trong câu dài 40+ từ |
| **M5:** Biến hóa Đa Thanh ghi Chuyên gia, Bảo vệ Học thuật Viva Voce & Tổng kết CEFR C2 | U9: Cross-Register Agility — Translating Specialist Discourse Across Audiences | 5 | 15 | 4 | 4 | Chuyển dịch nội ngôn ngữ 3 thanh ghi (Statutory/Peer ↔ Editorial ↔ Public Vernacular) không làm sai lệch sự thật khoa học |
| | U10: Dialectical Critique, Viva Voce Defense & CEFR C2 Mastery Capstone | 5 | 15 | 4 | | Nhịp Periodic-to-Pithy Verdict, Bảo vệ Luận án Viva Voce & Tiểu luận Capstone C2 (330–390 từ) |
| **Final Assessment C2** | Đánh giá tổng hợp toàn bộ 10 Unit | — | — | — | **12 câu** | Đạt ≥ 70% để hoàn tất chuẩn đầu ra định hướng CEFR C2 |

---

## 6. Thống kê định lượng toàn hệ thống (Đo trực tiếp từ Local DB `bearlingo`)

| Cấp độ / Nhóm | Trạng thái | Modules | Units | Lessons | Lesson Ex | Unit Ass. | Mod Ass. | Final Ass. | Tổng Ex | QA Validator |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **English A1** (`en-a1-foundations`) | `COMPLETE` | 5 | 10 | **50** | 141 | 40 | 20 | 10 | **211** | `0 issues` (PASS) |
| **English A2** (`en-a2-everyday-past-travel`) | `COMPLETE` | 5 | 10 | **50** | 146 | 40 | 20 | 10 | **216** | `0 issues` (PASS) |
| **English B1** (`en-b1-work-opinions`) | `COMPLETE` | 5 | 10 | **50** | 150 | 40 | 20 | 12 | **222** | `0 issues` (PASS) |
| **English B2** (`en-b2-argumentation`) | `COMPLETE` | 5 | 10 | **50** | 150 | 40 | 20 | 12 | **222** | `0 issues` (PASS) |
| **English C1** (`en-c1-nuanced-discourse`) | `COMPLETE` | 5 | 10 | **50** | 150 | 40 | 20 | 12 | **222** | `0 issues` (PASS) |
| **English C2** (`en-c2-rhetoric-precision`) | `COMPLETE` | 5 | 10 | **50** | 150 | 40 | 20 | 12 | **222** | `0 issues` (PASS) |
| **Tổng cộng English (6/6 CEFR A1–C2)** | **6/6 COMPLETE** | **30** | **60** | **300** | **887** | **240** | **120** | **68** | **1,315** | **6/6 PASS (0 issues)** |
| **35 cấp độ của 6 ngôn ngữ khác** *(ZH, JA, KO, FR, DE, ES)* | `INSUFFICIENT` | 76 | 76 | **78** | — | — | — | — | **340** | Bảo toàn nguyên trạng |
| **TOÀN HỆ THỐNG BEARLINGO (7 ngôn ngữ / 41 cấp độ)** | **6 COMPLETE · 35 INSUFF.** | **106** | **136** | **378** | — | — | — | — | **1,655** | **100% đồng nhất** |

---

## 7. Phân bổ kỹ năng & dạng bài tập (English C1 & C2)

### Phân bổ theo `skill_focus` và sự hiện diện nội dung thực tế trong mỗi Unit
Trong cả C1 và C2, mỗi Unit gồm 5 bài học tuần tự (`Vocabulary → Grammar → Reading → Listening → Writing/Speaking`), đảm bảo **10/10 Unit đều tích hợp trọn vẹn cả 6 mảng nội dung**:

| Giáo trình | `skill_focus` của 50 bài học | Số bài chứa mảng nội dung thực tế (`content.*`) |
|---|---|---|
| **English C1** | `vocabulary`: 10 · `grammar`: 10 · `reading`: 10 · `listening`: 10 · `writing`: 8 · `speaking`: 2 | `vocabulary`: **14** · `grammar`: **21** · `reading`: **10** · `listening`: **10** · `speaking`: **10** · `writing`: **10** |
| **English C2** | `vocabulary`: 10 · `grammar`: 10 · `reading`: 10 · `listening`: 10 · `writing`: 10 *(mọi bài L5 đều tích hợp đồng thời cả Speaking Viva/Seminar & Writing)* | `vocabulary`: **13** · `grammar`: **20** · `reading`: **10** · `listening`: **10** · `speaking`: **10** · `writing`: **10** |

### Phân bổ đủ 9 dạng bài tập chấm điểm tự động (444 bài tập C1–C2)

| Dạng bài tập (`exercise_type`) | English C1 (222 câu) | English C2 (222 câu) | Tổng Part 21 (444 câu) |
|---|---:|---:|---:|
| `fill_blank` | 47 | 45 | **92** |
| `true_false` | 35 | 38 | **73** |
| `grammar_practice` | 33 | 33 | **66** |
| `reading_comprehension` | 21 | 22 | **43** |
| `multiple_choice` | 21 | 21 | **42** |
| `sentence_ordering` | 24 | 21 | **45** |
| `listening_comprehension` | 20 | 20 | **40** |
| `vocabulary_practice` | 16 | 16 | **32** |
| `matching` | 5 | 6 | **11** |
| **Tổng theo phạm vi (`assessment_scope`)** | Lesson 150 · Unit 40 · Mod 20 · Final 12 | Lesson 150 · Unit 40 · Mod 20 · Final 12 | **444 câu (0 lỗi đáp án)** |

---

## 8. Phân biệt chất lượng & độ khó C1 vs. C2 (và tiến trình dọc A1 → C2)

**C2 trong BEARLINGO không phải là "C1 thay bằng từ vựng khó hơn"** — hai cấp độ được thiết kế khác biệt rõ rệt về **năng lực nhận thức ngôn ngữ, kiến trúc cú pháp và độ tinh xảo ngữ dụng**:

| Trục năng lực | English C1 — Advanced | English C2 — Proficiency |
|---|---|---|
| **Từ vựng & Ngữ nghĩa** | Collocations học thuật – công sở chuẩn xác (`voice reservations`, `skew`, `robustness`, `headwinds`, `germane to`, `beg the question`) và điều chỉnh sắc thái lịch sự. | **Semantic Prosody** phân biệt hào quang định giá của từ gần nghĩa (`steadfast` vs `intransigent`, `ostensible`, `insidious`), diệt tautology & mixed metaphor, thuật ngữ nhận thức luận (`falsifiable`, `reify`, `epistemic humility`, `sine qua non`). |
| **Kiến trúc Cú pháp** | Đảo ngữ phủ định/giới hạn (`Not only`, `Only after`), It/Wh/All-clefts, Perfect/Passive Participles, `With`-absolutes, Nominalization & Shell Nouns, Putative `should`. | Formulaic & Mandative Subjunctive (`lest`, `be it`, `suffice it to say`), Ellipsis & Substitution kinh tế cú pháp (`do so`, `if so`), **Nominative Absolutes** không dùng `With`, **Concessive Verb Fronting** (`Try as they might`), **Resumptive & Summative Modifiers** cho câu dài 40+ từ, nhịp **Periodic-to-Pithy Verdict**. |
| **Ngữ dụng & Giải mã Diễn ngôn** | Đọc vị hàm ý & thái độ dè dặt (hedged dissent), phê bình phương pháp luận nghiên cứu, tổng hợp đa nguồn (`not X so much as Y`). | Giải mã **châm biếm khô (dry irony) & Litotes** (`less than candid`, `not without`), **Phân tích Diễn ngôn Phê phán (CDA)** vạch trần ẩn dụ ý thức hệ, **Free Indirect Discourse** trong phê bình văn học, tổng hợp biện chứng 3 trường phái (`subsume`). |
| **Sản xuất Nói & Viết** | Biên bản chiến lược, đề xuất điều hành, báo cáo tổng hợp 240–320 từ, xử lý Q&A gây áp lực. | **Biến hóa 3 thanh ghi** (Statutory/Peer ↔ Editorial ↔ Public Vernacular) không bóp méo sự thật, kiến trúc tu từ (Chiasmus, Antithesis, Tricolon), bảo vệ luận án **Viva Voce** và Tiểu luận Capstone **330–390 từ**. |
| **Chống trùng lặp** | 50 slug & 50 tiêu đề bài học hoàn toàn riêng biệt (đã kiểm định bằng automated assertion). | 0 trùng lặp slug, tiêu đề hay nội dung sao chép với C1 hay A1–B2. |

---

## 9. Danh sách file đã tạo mới và chỉnh sửa trong Part 21

### File tạo mới (8 files)
1. `backend/app/services/curriculum_packs/part21_en_c1_c2/__init__.py` — Đăng ký `PART21_EN_C1_C2_MASTER_CURRICULA` (C1 + C2).
2. `backend/app/services/curriculum_packs/part21_en_c1_c2/en_c1_part1.py` — English C1 Modules 1–2 (Units 1–4, 20 bài học + `_c1_listening()`).
3. `backend/app/services/curriculum_packs/part21_en_c1_c2/en_c1_part2.py` — English C1 Modules 3–4 (Units 5–8, 20 bài học).
4. `backend/app/services/curriculum_packs/part21_en_c1_c2/en_c1_part3.py` — English C1 Module 5 (Units 9–10, 10 bài học + `EN_C1_FINAL_ASSESSMENT` 12 câu).
5. `backend/app/services/curriculum_packs/part21_en_c1_c2/en_c2_part1.py` — English C2 Modules 1–2 (Units 1–4, 20 bài học + `_c2_listening()`).
6. `backend/app/services/curriculum_packs/part21_en_c1_c2/en_c2_part2.py` — English C2 Modules 3–4 (Units 5–8, 20 bài học).
7. `backend/app/services/curriculum_packs/part21_en_c1_c2/en_c2_part3.py` — English C2 Module 5 (Units 9–10, 10 bài học + `EN_C2_FINAL_ASSESSMENT` 12 câu).
8. `backend/tests/test_part21_en_c1_c2_master_curriculum.py` — Suite kiểm thử tự động QA validator 6/6 cấp độ EN, idempotency, bảo toàn 7 legacy IDs + tiến độ, và E2E learner API journey C1–C2.
9. `PART_21_MASTER_REPORT.md` — Báo cáo tổng hợp duy nhất của Part 21.

### File chỉnh sửa (5 files)
1. `backend/app/services/curriculum_packs/part16_groups/__init__.py` — Bổ sung `"en-c1-nuanced-discourse"` và `"en-c2-rhetoric-precision"` vào danh sách pop khỏi `ALL_PART16_GROUP_EXPANSIONS` để tránh chèn trùng module legacy khi re-seed.
2. `backend/app/services/curriculum_seed.py` — Tích hợp `PART21_EN_C1_C2_MASTER_CURRICULA` vào `_backfill_part17_quality_and_assessments` (`master_slugs`) và `sync_part19_en_master_curricula` (gắn nhãn `quality_notes` `"Part 21"`), cập nhật ngưỡng `seed_if_empty()` từ `lesson_count < 285` lên `lesson_count < 378`.
3. `backend/tests/test_part18_2_release_hardening.py` — Cập nhật assertion tổng số bản ghi sau seed từ `(7, 41, 41, 101, 121, 285, 1242)` lên `(7, 41, 41, 106, 136, 378, 1655)` và `curriculum_lessons == 378`.
4. `backend/tests/test_part19_en_master_curriculum.py` — Cập nhật assertion tổng số bản ghi sau double re-seed lên `(7, 41, 41, 106, 136, 378, 1655)`.
5. `backend/tests/test_part20_en_b1_b2_master_curriculum.py` — Cập nhật assertion tổng số bản ghi sau double re-seed lên `(7, 41, 41, 106, 136, 378, 1655)`.

---

## 10. Tích hợp Backend API, Seeding, Idempotency & Frontend

- **Database & Migration:** 0 migration mới; sử dụng trọn vẹn schema hiện tại (`alembic_version = i7d1a53b0f64`).
- **Seeding Idempotency & Concurrency:** `ensure_curriculum_seeded()` chạy dưới `pg_advisory_xact_lock`, lần seed đầu trên Local DB tạo chính xác `93` bài học mới & `413` bài tập mới (nâng cấp in-place 7 bài legacy), lần seed thứ 2 trả về `{'languages': 0, 'levels': 0, 'curricula': 0, 'lessons': 0, 'exercises': 0}`. Test đa luồng 6 worker song song (`test_concurrent_seed_is_race_free_and_preserves_user_progress`) PASS 100%.
- **API Security & Contract:** Toàn bộ endpoint Lesson, Unit Assessment, Module Assessment và Final Assessment của C1–C2 đều chấm điểm server-side, hỗ trợ `idempotency_key`, trả `navigation` (`prev_lesson`, `next_lesson`, `lesson_index`, `total_lessons_in_curriculum = 50`, `unit_assessment_count = 4`), và **tuyệt đối không rò rỉ `correct_answer`**.
- **Part 18 Listening Compatibility:** `GET /api/v1/curriculum/listening?language_code=en&level_code=C1` và `level_code=C2` đều trả `total = 10`, `audio_pipeline = "web_speech_tts"`, `audio_source = "web_speech_tts"`.
- **Frontend Reuse:** `frontend/src/pages/Curricula.tsx` tự động render đầy đủ 6/6 cấp độ tiếng Anh (`50 bài học`), bộ lọc theo kỹ năng, Flashcards kèm ngữ cảnh & lỗi thường gặp, Grammar, Reading, Web Speech TTS Listening kèm badge minh bạch + transcript song ngữ EN/VI, Speaking, Writing và điều hướng tới Unit/Final Assessment mà **không cần sửa code Frontend**.

---

## 11. Kết quả kiểm thử thực tế

| Hạng mục kiểm thử | Lệnh thực thi thực tế | Kết quả thực tế | Trạng thái |
|---|---|---|---|
| **Local DB Seed + Idempotency + QA 6/6 EN Levels** | `python scratch/seed_and_audit_p21.py` | `SEED_2 = all 0`; `LOCAL_COUNTS = (7, 41, 41, 106, 136, 378, 1655)`; 7/7 legacy IDs giữ nguyên; **6/6 EN levels (`A1–C2`) `passed=True, issues=0`** | **PASS** |
| **Full Backend Regression Suite** | `pytest -q` (tại `backend/`) | **`117 passed, 0 failed, 0 skipped`** (1 warning Starlette/httpx cũ) trong `158.07s` | **PASS** |
| **Post-Polish Targeted Part 21 Suite** | `pytest tests/test_part21_en_c1_c2_master_curriculum.py -q` | **`3 passed, 0 failed`** trong `11.93s` (chạy lại ngay sau khi làm sạch ký tự `**` trong C2) | **PASS** |
| **Frontend TypeScript & Production Build** | `npm run typecheck; npm run build` (tại `frontend/`) | `tsc --noEmit` `0 errors`; `vite build` tạo 66 modules thành công trong `1.27s` | **PASS** |
| **Chrome Headless E2E — Desktop `1440×900` & Mobile `390×844`** | `node scratch/verify_part21_ui.mjs` | **6/6 trang PASS**: `/curricula` (đủ 6 thẻ `50 bài học`), `/curricula/en-c1-nuanced-discourse`, C1 Lesson 1, `/curricula/en-c2-rhetoric-precision`, C2 Capstone Lesson 50 (`noRawMarkdown: true`, Speaking + Writing `330–390 từ`), Mobile `390×844` C2 Viva Voce Listening (honest TTS badge + EN/VI transcript + `scrollW=390 <= innerW=390`). **`consoleErrors: []`, `failedRequests: []`** *(chỉ bỏ qua lỗi offline sandbox của Google Fonts/favicon)*. Tài khoản QA tạm `p21_browser_qa@example.com` đã được xóa sạch khỏi Local DB sau khi kiểm thử. | **PASS** |

---

## 12. Kết quả kiểm thử hồi quy English A1–B2 và Parts 1–20

- **English A1 & A2 (Part 19):** `validate_master_curriculum()` trả `passed=True, issues=0` (A1: 50L/211Ex; A2: 50L/216Ex); toàn bộ `test_part19_en_master_curriculum.py` PASS.
- **English B1 & B2 (Part 20):** `validate_master_curriculum()` trả `passed=True, issues=0` (B1: 50L/222Ex; B2: 50L/222Ex); toàn bộ `test_part20_en_b1_b2_master_curriculum.py` PASS.
- **Parts 1–18.2:** Toàn bộ kiểm thử Auth, Placement Test, Analytics, Recommendations, AI Tutor đa ngôn ngữ, Listening/Speaking, Notifications, Gamification, Admin CRUD/RBAC/AuditLog, Seed Concurrency, Migration Downgrade Guard & Backup Verify (`35 tables`, head `i7d1a53b0f64`) đều **PASS trong tổng số 117/117 test**.

---

## 13. Lỗi thực tế đã phát hiện và khắc phục trong Part 21

| # | Nguồn phát hiện | Lỗi thực tế phát hiện | Cách khắc phục & Xác minh |
|---|---|---|---|
| 1 | Rà soát văn bản pha biên soạn | 3 lỗi chính tả/ngoại ngữ sót (`vijf` → `five` trong `en_c1_part2.py`; `konkret` → `concrete` và `reassurance` → `reassured` trong `en_c2_part2.py`). | Đã sửa trực tiếp trong source trước khi seed. |
| 2 | Script quét drafting artifact pha 21C | 7 chuỗi ghi chú nháp dạng mũi tên `->` trong `title`/`objective` (`en_c1_part1..3.py`, `en_c2_part1..3.py`), thiếu dấu cách (`complicit,equivocal`, `hypothesisironed`), và thiếu âm đầu (`ẩm chất` → `Phẩm chất`). | Đã chuẩn hóa toàn bộ 9 vị trí trên 6 file và xác minh lại bằng validator (`0 issues`). |
| 3 | Kiểm định trực quan ảnh chụp Chrome (`p21_desktop_c2_capstone.png`) | `Curricula.tsx` render văn bản thuần (không parse Markdown), nên 28 cặp dấu `**...**` và `*'*...*'*` trong `en_c2_part1..3.py` hiển thị nguyên ký tự `*` trên giao diện bài học C2. | Đã lọc sạch toàn bộ 28 cặp markdown thô khỏi chuỗi nội dung C2, re-seed Local DB (`0` dup), thêm assertion `noRawMarkdown: true` vào `verify_part21_ui.mjs`, chạy lại Chrome E2E (**6/6 PASS**) và xác nhận trực tiếp trên ảnh chụp mới + `pytest` (**3/3 PASS**). |

---

## 14. Giới hạn hiện tại còn tồn tại (Minh bạch tuyệt đối)

1. **Âm thanh bài nghe vẫn là Web Speech TTS:** Tất cả 60 bài nghe của English A1–C2 (bao gồm 20 bài C1–C2 mới) sử dụng trình đọc trình duyệt (`audio_status: "tts_only"`, `audio_source: "web_speech_tts"`) kèm lời thoại song ngữ EN/VI đầy đủ — **chưa có audio phòng thu hay Neural TTS đa giọng nói**. Giao diện đã hiển thị badge minh bạch để không gây hiểu lầm.
2. **Đánh giá Speaking & Writing tự do:** Các hoạt động Speaking (Viva Voce / Seminar) và Writing (Essay 280–390 từ) cung cấp đầy đủ đề bài, hội thoại/bài mẫu chuẩn mức và rubric chấm điểm tự đánh giá chi tiết, kết hợp bài tập tự động chấm điểm đi kèm — **chưa tích hợp chấm điểm phát âm tự động hoặc AI chấm luận thời gian thực ngay trong màn hình bài học** (người học có thể luyện thêm qua module AI Tutor đa ngôn ngữ ở Part 18).
3. **35/41 cấp độ của 6 ngôn ngữ ngoài tiếng Anh vẫn ở mức `INSUFFICIENT`:** Tiếng Trung (HSK 1–6), Tiếng Nhật (JLPT N5–N1), Tiếng Hàn (TOPIK 1–6), Tiếng Pháp (A1–C2), Tiếng Đức (A1–C2) và Tiếng Tây Ban Nha (A1–C2) hiện có tổng cộng `78` bài học / `340` bài tập nền tảng (ngoài phạm vi Part 21).
4. **Định hướng CEFR, không phải chứng chỉ khảo thí:** Giáo trình C1–C2 được biên soạn chuẩn hóa theo mô tả năng lực CEFR, nhưng không thay thế kỳ thi cấp chứng chỉ chính thức (như IELTS, Cambridge CAE/CPE).

---

## 15. Trạng thái Git, Database & Production (Tuân thủ giới hạn an toàn)

- **Git:** Nhánh `master` vẫn ở commit `8d1cc11`. Toàn bộ thay đổi Parts 19–21 đang nằm an toàn trong working tree local (**chưa `git commit`, chưa `git push`**).
- **Neon Production Database:** **Hoàn toàn không bị đụng chạm** (không chạy migration, không chạy seed, không đọc/ghi dữ liệu người dùng thật).
- **Vercel Production Deployment:** **Chưa deploy**.
- **Bảo mật:** Không in hay lưu bất kỳ API key, mật khẩu hoặc connection string nào trong code, log hay báo cáo.
- **Điều kiện trước khi phát hành Production (khi người dùng xác nhận):**
  1. Review diff & commit Parts 19–21 lên `origin/master`, chờ GitHub Actions CI xanh.
  2. Tạo backup Neon Production trước khi đồng bộ seed mới (`pg_dump -Fc` + Neon Branch Snapshot).
  3. Chạy `ensure_curriculum_seeded()` idempotent trên Production bằng `DATABASE_URL_UNPOOLED` (0 migration mới, bảo toàn 100% dữ liệu & tiến độ người dùng).
  4. Deploy Frontend/Backend lên Vercel và chạy post-deploy smoke test.

---

## 16. Lộ trình đề xuất cho các giai đoạn tiếp theo

1. **Phát hành gói English A1–C2 Master Curriculum (300 bài học / 1.315 bài tập) lên Production** khi bạn sẵn sàng cho phép commit, backup Neon, seed Production và deploy Vercel.
2. **Mở rộng theo chuẩn riêng từng ngôn ngữ (Parts 22+)** dựa trên khung kiến trúc Master Curriculum đã kiểm chứng:
   - **Chinese HSK 1–6 (HSK 2.0):** giữ đúng chuẩn 6 cấp HSK 2.0, bổ sung Pinyin + phân tích bộ thủ/chữ Hán + ngữ pháp đặc thù.
   - **Japanese JLPT N5–N1:** giữ đúng chuẩn 5 cấp JLPT, tích hợp Kanji/Furigana, kính ngữ (Keigo) và cấu trúc đọc/nghe theo từng bậc.
   - **Korean TOPIK 1–6:** giữ đúng chuẩn 6 cấp TOPIK I & II, Hangul, kính ngữ và bài viết học thuật 쓰기 (51–54).
   - **French / German / Spanish CEFR A1–C2:** xây dựng theo chuẩn DELF/DALF, Goethe và DELE/PCIC riêng biệt, tuyệt đối không dịch máy từ tiếng Anh.
3. **Nâng cấp hạ tầng Audio & Đánh giá mở rộng:** Tích hợp Neural TTS / audio đa giọng bản xứ cho 60+ bài nghe tiếng Anh để chuyển dần trạng thái từ `tts_only` sang audio chất lượng cao, và kết nối AI Tutor để chấm rubric tự động cho bài viết/nói Capstone.

---

## Kết luận tổng thể Part 21

**VERDICT (Phạm vi Local & Test): `PASS`**  
Toàn bộ mục tiêu của **BEARLINGO Part 21 — English C1–C2 Master Curricula** đã hoàn thành đầy đủ, nâng tổng quy mô tiếng Anh lên **6/6 cấp độ CEFR A1–C2 hoàn chỉnh (300 bài học, 1.315 bài tập, 0 lỗi QA)**, bảo toàn 100% dữ liệu & 7 ID legacy C1–C2, đạt **117/117 backend pytest PASS**, **TypeScript/Vite build PASS**, và **6/6 Chrome Desktop & Mobile E2E PASS**, trong khi giữ nguyên tuyệt đối sự an toàn cho GitHub, Vercel và Neon Production.
