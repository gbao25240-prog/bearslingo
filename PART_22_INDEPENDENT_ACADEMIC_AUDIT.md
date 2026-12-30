# BEARLINGO — PART 22: INDEPENDENT ACADEMIC AUDIT (ENGLISH A1–C2)

> **Ngày kiểm định:** 2026-12-30  
> **Vai trò thực hiện:** Senior Academic QA Lead (đại diện góc nhìn liên ngành: Applied Linguist, CEFR Curriculum Specialist, Language Assessment Specialist, Instructional Designer, Content Editor, Senior QA Engineer & Software Engineer — vận hành trên **01 Agent chính duy nhất**, không dùng Multi-Agent/`/swarm`).  
> **Chế độ thực thi:** **AUDIT ONLY** — **KHÔNG** chỉnh sửa code, **KHÔNG** sửa nội dung bài học/đáp án, **KHÔNG** chạy seed, **KHÔNG** tạo migration, **KHÔNG** truy cập/sửa Neon Production, **KHÔNG** commit/push/deploy.  
> **Kết luận tổng thể (Final Verdict):** **`CONDITIONAL PASS`** — Điểm tổng hợp: **`72.0 / 100` (`Needs Improvement`)**.

---

## 1. Executive Summary

Cuộc kiểm định học thuật độc lập này đánh giá toàn bộ chương trình tiếng Anh BEARLINGO từ **A1 đến C2** (`300` bài học, `1.315` bài tập/đánh giá thực tế trong Local PostgreSQL `bearlingo @ localhost`) bằng kết hợp hai tầng kiểm chứng:
1. **Kiểm định tự động toàn phần (100% population — không bỏ sót):** truy vấn & phân tích thuật toán ngôn ngữ/trắc nghiệm trên toàn bộ **300/300 bài học**, **331 mục từ vựng**, **105 chuyên đề ngữ pháp**, **60 bài đọc**, **60 bài nghe**, **60 bài nói**, **60 bài viết**, **1.315/1.315 bài tập** và đối chiếu từng khóa JSONB với code render thực tế trong `frontend/src/pages/Curricula.tsx`, `frontend/src/pages/AiTutor.tsx`, `backend/app/services/curriculum.py`, `backend/app/api/curriculum.py`.
2. **Đọc thẩm định chuyên môn sâu (Deep Qualitative Review):** đọc nguyên văn **30 bài học đại diện** (`5 bài/cấp độ × 6 cấp độ`, bao phủ Vocabulary, Grammar, Reading, Listening và Capstone Writing/Speaking) cùng **100% toàn bộ 6 kỳ thi Final Assessment (`68/68 câu hỏi`)** và toàn bộ các mục bài tập có dấu hiệu bất thường.

### Phát hiện trọng tâm

- **Điểm mạnh thực chất:** Kiến trúc giáo trình 5 Chương / 10 Unit / 50 Bài học mỗi cấp độ có tính hệ thống cao; **C1 và C2 thực sự đạt chiều sâu học thuật – tu từ khác biệt về chất** (không phải "B2 thay từ khó"); toàn bộ `1.315` bài tập không trùng prompt (`0` trùng), có giải thích đầy đủ (`0` giải thích dưới 25 ký tự) và không rò rỉ `correct_answer` qua API.
- **Lý do KHÔNG ĐẠT `PASS` (4 lỗi P0 Critical mang tính hệ thống):**
  1. **`AUD-001` (P0):** **`685/687` (99,71%) câu trắc nghiệm MCQ đặt đáp án đúng ở vị trí đầu tiên (`options[0]` = Phương án A)** và cả Backend lẫn Frontend **không hề xáo trộn thứ tự lựa chọn**. Người học chỉ cần bấm nút đầu tiên là đạt ~100% trên hầu hết bài tập và **100% câu MCQ ở cả 6 kỳ thi Final Assessment**.
  2. **`AUD-002` (P0):** **`122/122` (100%) bài tập sắp xếp câu (`sentence_ordering`) không xáo trộn thật**, mà chỉ xoay vòng 1 vị trí (`order[1:] + [order[0]]`). Chỉ cần bấm từ cuối cùng trước rồi bấm lần lượt từ trái sang phải là giải đúng 100% mà không cần hiểu tiếng Anh.
  3. **`AUD-003` (P0):** **9 bài tập `fill_blank` ở A1–A2 (gồm cả A1 Final Q3 `EX_ID=703`, A2 Unit 2 `EX_ID=742` và A2 Final Q9 `EX_ID=918`) hiển thị nguyên đáp án đúng ngay trong placeholder gợi ý** (`"Gợi ý: Ví dụ: on at"`, `"Ví dụ: is / will take"`...).
  4. **`AUD-004` (P0):** **1 câu đánh giá C1 (`EX_ID=1447`, C1 Unit 8 Assessment) in thẳng đáp án `'cushion'` ngay trong đề bài**.
- **Các vấn đề P1 High đáng chú ý khác:** Thiên lệch độ dài đáp án MCQ nghiêm trọng ở B1–C2 (lên tới **83,9% ở C2** và **100% ở C2 Final Assessment**); **0/60 bài nghe có audio thu âm/Neural TTS** (100% Web Speech TTS đơn giọng); **22/30 bài mẫu Viết ở B2–C2 không đạt độ dài tối thiểu do chính đề bài yêu cầu** (10/10 C1 và 10/10 C2); **khung viết `writingDraft` không lưu/không nộp/không chấm**; nút `"Luyện hội thoại thêm với AI Tutor →"` gắn `?lang=...&topic=...` nhưng **`AiTutor.tsx` bỏ qua hoàn toàn query params**; 14 bài A1–A2 bị **rơi dữ liệu âm thầm trên UI** (`reading.vocabulary_highlights`, `listening.audio_note`); chấm `fill_blank` chưa chuẩn hóa dấu nháy cong di động (`’`).

### Bảng tổng hợp kết quả kiểm định theo cấp độ

| Level | Score | Critical (P0) | High (P1) | Medium (P2) | Low (P3) | Verdict |
|---|---:|---:|---:|---:|---:|---|
| **A1** | **68.5** | 3 (`AUD-001..003`) | 5 (`AUD-006,007,009,010,011`) | 2 (`AUD-012,015`) | 1 (`AUD-018`) | **Weak** |
| **A2** | **71.0** | 3 (`AUD-001..003`) | 5 (`AUD-006,007,009,010,011`) | 3 (`AUD-012,013,014`) | 1 (`AUD-018`) | **Needs Improvement** |
| **B1** | **74.0** | 2 (`AUD-001,002`) | 5 (`AUD-005,006,007,009,010`) | 5 (`AUD-012..015,017`) | 1 (`AUD-018`) | **Needs Improvement** |
| **B2** | **72.5** | 2 (`AUD-001,002`) | 6 (`AUD-005..010`) | 4 (`AUD-012,014,015,018*`) | 1 (`AUD-018`) | **Needs Improvement** |
| **C1** | **73.5** | 3 (`AUD-001,002,004`) | 5 (`AUD-005..008,010`) | 5 (`AUD-012..015,017`) | 1 (`AUD-018`) | **Needs Improvement** |
| **C2** | **72.5** | 2 (`AUD-001,002`) | 6 (`AUD-005..010`) | 6 (`AUD-012..017`) | 1 (`AUD-018`) | **Needs Improvement** |
| **Overall (EN A1–C2)** | **72.0** | **4 unique P0** | **7 unique P1** | **6 unique P2** | **1 unique P3** | **`CONDITIONAL PASS`** |

> *Ghi chú đếm lỗi:* Một số lỗi mang tính nền tảng/xuyên suốt nhiều cấp độ (như `AUD-001` MCQ không xáo trộn hay `AUD-006` Web Speech TTS) được phản ánh ở từng cấp độ bị ảnh hưởng trong bảng trên và tổng hợp thành **18 phát hiện duy nhất (`4 P0, 7 P1, 6 P2, 1 P3`)** ở Mục 17.

---

## 2. Environment & Database Verification

### Xác minh môi trường & trạng thái Git (Read-only)
- **Repository:** `C:\Users\PC\.gemini\antigravity\scratch\bearlingo-part9`
- **Git branch & commit gốc:** `master` tại `8d1cc11` (`feat(release): complete Parts 16-18.2 multilingual curriculum, AI Tutor, hardening & mobile nav`). Working tree chứa các thay đổi chưa commit của Parts 19–21 (không bị chỉnh sửa thêm trong Part 22).
- **Database kiểm định:** `DB_HOST=localhost`, `DB_NAME=bearlingo` (**Local PostgreSQL**, xác nhận bằng `assert engine.url.host in ("localhost", "127.0.0.1")` trong mọi script truy vấn).
- **Alembic revision hiện tại:** `i7d1a53b0f64`.
- **Neon Production & Vercel:** **Hoàn toàn KHÔNG truy cập và KHÔNG thay đổi.**
- **Báo cáo nền đã đọc trước khi kiểm định:** `PART_19_MASTER_REPORT.md`, `PART_20_MASTER_REPORT.md`, `PART_21_MASTER_REPORT.md`.

### Agent Skills đã kiểm tra tồn tại, đọc trực tiếp `SKILL.md` và áp dụng thực tế
1. `using-superpowers` (`C:\Users\PC\.gemini\config\plugins\superpowers\skills\using-superpowers\SKILL.md`) — khung điều phối audit có hệ thống, chỉ kết luận khi có bằng chứng thực thi.
2. `curriculum-design` (`C:\Users\PC\.gemini\config\skills\curriculum-design\SKILL.md`) — kiểm định Backward Design (UbD), tiến trình dọc CEFR và chuẩn mục tiêu Bloom.
3. `instructional-design` (`C:\Users\PC\.gemini\config\skills\instructional-design\SKILL.md`) — kiểm định khung sư phạm, tải nhận thức, tương tác chủ động và liên kết mục tiêu ↔ đánh giá.
4. `assessment-design` (`C:\Users\PC\.gemini\config\skills\assessment-design\SKILL.md`) — kiểm định độ nhiễu (distractors), thiên lệch độ dài/vị trí đáp án, khả năng đánh giá vận dụng vs. học vẹt và chất lượng phản hồi.
5. `systematic-debugging` (`C:\Users\PC\.gemini\config\skills\systematic-debugging\SKILL.md`) — truy vết tận gốc nguyên nhân rơi dữ liệu JSONB ↔ `Curricula.tsx` và lỗi bỏ qua query params ở `AiTutor.tsx`.
6. `testing` & `code-review` (`C:\Users\PC\.gemini\config\skills\testing\SKILL.md`, `code-review\SKILL.md`) — kiểm tra logic chấm điểm `grade_exercise()`, độ chặt assertion và hợp đồng API/UI.
7. `frontend-design` (`C:\Users\PC\.gemini\config\skills\frontend-design\SKILL.md`) — đánh giá trải nghiệm học tập thực tế trên `Curricula.tsx` và ảnh chụp Desktop/Mobile.

---

## 3. Curriculum Inventory (Đối chiếu trực tiếp từ Local DB `bearlingo`)

Toàn hệ thống Local DB hiện có: `7` ngôn ngữ, `41` cấp độ, `41` giáo trình, `106` chương, `136` unit, `378` bài học và `1.655` bài tập. Riêng **6 cấp độ tiếng Anh (A1–C2)** khớp chính xác 100% với số liệu nền:

| Level | Slug (`id`) | Modules | Units | Lessons | Lesson Ex | Unit Ass. | Module Ass. | Final Ass. | Total Ex | Status |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **A1** | `en-a1-foundations` (`1`) | 5 | 10 | 50 | 151 | 30 | 20 | 10 | **211** | Published |
| **A2** | `en-a2-everyday-past-travel` (`2`) | 5 | 10 | 50 | 150 | 36 | 20 | 10 | **216** | Published |
| **B1** | `en-b1-work-opinions` (`3`) | 5 | 10 | 50 | 150 | 40 | 20 | 12 | **222** | Published |
| **B2** | `en-b2-argumentation` (`4`) | 5 | 10 | 50 | 150 | 40 | 20 | 12 | **222** | Published |
| **C1** | `en-c1-nuanced-discourse` (`5`) | 5 | 10 | 50 | 150 | 40 | 20 | 12 | **222** | Published |
| **C2** | `en-c2-rhetoric-precision` (`6`) | 5 | 10 | 50 | 150 | 40 | 20 | 12 | **222** | Published |
| **Total** | **6 English Curricula** | **30** | **60** | **300** | **901** | **226** | **120** | **68** | **1,315** | **100% khớp** |

*(Lưu ý số lượng Lesson Ex A1 = 151 do một bài legacy giữ 4 câu, Unit Ass. A1 = 30 [3 câu/unit], A2 = 36 [3–4 câu/unit], B1–C2 = 40 [4 câu/unit]; Final Ass. A1–A2 = 10 câu vs. B1–C2 = 12 câu.)*

---

## 4. CEFR Alignment Report

Đánh giá đối chiếu theo chuẩn mô tả năng lực CEFR (Companion Volume 2020) dựa trên năng lực thực tế người học được luyện tập, không dựa vào nhãn cấp độ:

- **A1 (Breakthrough) — Khá đúng hướng nhưng thiếu nền tảng ngữ pháp vi mô & vốn từ hẹp:**
  - *Đạt:* Bao phủ đúng tình huống sinh tồn (chào hỏi, giới thiệu, giờ giấc, gia đình, thói quen, quán cà phê, nhà cửa, chỉ đường, mua sắm, sở thích), bài đọc ~53–109 từ (`FK Grade 3.9`, câu trung bình `9.5` từ) rất phù hợp người mới bắt đầu.
  - *Thiếu/Lệch:* Chỉ dạy tường minh `53` từ vựng trọng tâm (so với ngưỡng thực dụng A1 ~300–500 từ); **thiếu bài học ngữ pháp chuyên biệt cho Mạo từ (`a/an/the`/zero article), Đại từ tân ngữ (`me/him/her/us/them`) và Danh từ số nhiều bất quy tắc**.
- **A2 (Waystage) — Đúng chủ đề đời sống nhưng mật độ câu đọc hơi căng:**
  - *Đạt:* Bước nhảy rõ từ A1 sang quá khứ có bối cảnh (Past Simple + Continuous), lượng từ, so sánh, sức khỏe (`should/have to`), Present Perfect cơ bản, mệnh đề quan hệ xác định, V-ing/to V, tương lai & Điều kiện loại 1.
  - *Thiếu/Lệch:* Bài đọc A2 có độ dài câu trung bình `15.4` từ, `FK Grade 7.7` (max `9.9` — hơi dày so với chuẩn A2 thường nằm ở FK 4.5–6.0).
- **B1 (Threshold) — Lộ trình giao tiếp độc lập hợp lý nhưng văn bản đọc hơi nặng học thuật:**
  - *Đạt:* Bao phủ tốt Narrative Tenses, Present Perfect Simple vs. Continuous, Reported Speech, Passive đa thì, Modals suy luận hiện tại, `used to / be used to`, First & Second Conditionals.
  - *Thiếu/Lệch:* Bài đọc B1 đạt **`FK Grade 11.6`** (max `14.3`, `avg_sent_len=19.4`, `30.6%` từ ≥7 ký tự) — ngang trình độ THPT/B2 sớm hơn là văn bản trực diện chuẩn B1 (~FK 7–9).
- **B2 (Vantage) — Mạnh về lập luận & sắc thái nhưng trùng lặp cục bộ & hơi chồng chéo lên C1:**
  - *Đạt:* Bao phủ chuẩn Future Perfect/Continuous, Past Modals, Causative/Impersonal Passive, Reporting Verbs, Mixed Conditionals, Concession (`Albeit/Much as/Nonetheless`), Nominalization & Counterargument Essay.
  - *Thiếu/Lệch:* `Participle Clauses` được lặp lại trong 2 bài khác nhau của cùng B2 (`U6.2` và `U10.2`), và `B2 U8.2` đã đưa Đảo ngữ phủ định (`Negative/Restrictive Inversion`) + `Cleft Sentences` (vốn là trọng tâm mở đầu của C1 U1–U2) mà chưa tách rạch ròi phạm vi B2 vs. C1; thiếu bài chuyên về **Question Tags**.
- **C1 (Effective Operational Proficiency) — Đạt chiều sâu học thuật thực sự, nhưng văn bản đọc quá ngắn:**
  - *Đạt:* Rất mạnh về ngoại giao thanh ghi, Clefting, Epistemic Hedging, phê bình phương pháp luận, Given-to-New Nominalization, Complex Prepositions, Putative `should`/Mandative Subjunctive, tổng hợp đa nguồn và phản biện câu hỏi gài bẫy.
  - *Thiếu/Lệch:* Văn bản đọc C1 chỉ dài **171–203 từ** (median `187` từ — ngắn hơn cả B2 `209` từ!), chưa luyện được sức bền đọc văn bản dài và phức tạp (chuẩn C1 thực tế cần 450–700 từ).
- **C2 (Mastery) — Thực sự vượt hẳn C1 về chất, không phải "B2/C1 thay từ khó":**
  - *Đạt:* Đây là điểm sáng học thuật rõ nét nhất của bộ giáo trình: giảng dạy **Semantic Prosody** (`steadfast` vs `intransigent`), **Formulaic Subjunctive & `lest`**, **Ellipsis/Substitution kinh tế cú pháp**, **Dry Irony & Litotes**, **Nominative Absolutes**, **Dialectical Tri-Source Synthesis (`subsume`)**, **Antithesis/Chiasmus/Ascending Tricolon**, **Critical Discourse Analysis & Concessive Verb Fronting**, **Free Indirect Discourse** trong phê bình văn học, **Epistemology (`falsifiable`, `reify`) & Resumptive Modifiers**, **Cross-Register Agility 3 thanh ghi** và **Viva Voce Defense**.
  - *Thiếu/Lệch:* Văn bản đọc C2 cũng bị giới hạn ở **192–233 từ** (median `219` từ), còn quá ngắn so với diễn ngôn dài bậc C2; độ dài bài mẫu viết 10/10 bài đều ngắn hơn mục tiêu tự đặt (`330–390` từ nhưng mẫu Capstone chỉ `304` từ).

---

## 5. Vocabulary Audit (Kiểm định 100% — `331` mục từ vựng)

| Level | Tổng mục từ | Từ duy nhất | Trùng trong cấp | IPA hợp lệ `/.../` | Collocations | Word Forms | Synonyms | Antonyms | Context | Common Mistake | Example VI |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **A1** | 53 | 53 | 0 | 53/53 | 53/53 | **0** | **0** | **0** | 53/53 | 53/53 | 53/53 |
| **A2** | 50 | 50 | 0 | 50/50 | 50/50 | **0** | **0** | **0** | 50/50 | 50/50 | 50/50 |
| **B1** | 52 | 52 | 0 | 52/52 | 52/52 | **0** | **0** | **0** | 52/52 | 50/52 | 52/52 |
| **B2** | 52 | 51 | **1 (`corroborate`)** | 52/52 | 52/52 | **0** | **0** | **0** | 52/52 | 52/52 | 52/52 |
| **C1** | 68 | 68 | 0 | 68/68 | 68/68 | **0** | **0** | **0** | 68/68 | 68/68 | 68/68 |
| **C2** | 66 | 66 | 0 | 65/66 (`lacuna`) | 66/66 | **0** | **0** | **0** | 66/66 | 66/66 | 66/66 |
| **Total** | **341** | **340** *(0 trùng liên cấp)* | **1** | **340/341** | **341/341** | **0/341** | **0/341** | **0/341** | **341/341** | **339/341** | **341/341** |

- **Điểm mạnh:** **0 từ trùng lặp giữa 6 cấp độ**; 100% từ vựng được đặt trong ngữ cảnh câu tự nhiên kèm bản dịch Việt, collocations chuẩn và 99,4% có cảnh báo lỗi sai thực tế của người Việt.
- **Hạn chế xác nhận:**
  1. **Quy mô từ vựng lõi còn nhỏ** (`50–68` mục từ Flashcards/cấp độ; tổng `340` mục từ duy nhất cho cả 6 cấp độ) — mới đóng vai trò "từ khóa hạt nhân theo chủ đề", chưa đủ làm ngân hàng từ vựng trọn gói cho từng bậc CEFR.
  2. **0% trường có cấu trúc cho `word_forms`, `synonyms`, `antonyms`** (được đề cập rải rác trong text giải thích nhưng không có dữ liệu có cấu trúc để hiển thị/luyện tập).
  3. **Trùng lặp trong B2:** `corroborate` bị dạy 2 lần ở `id=283` (`en-b2-u7-l1-media-literacy-evidence-vocab`) và `id=296` (`en-b2-u10-l1-academic-register-nominalization-vocab`).
  4. **Định dạng IPA bất quy tắc (1 mục):** `lacuna` (`en-c2-u10-l1`) ghi `"/ləˈkuː.nə/ (plural: lacunae /-niː/ or lacunas)"` thay vì tách ghi chú số nhiều khỏi trường IPA.

---

## 6. Grammar Audit (Kiểm định 100% — `105` mục ngữ pháp)

- **Phân bổ:** A1 (`10`), A2 (`10`), B1 (`10`), B2 (`14`), C1 (`31`), C2 (`30`) — 100% có `formula`, `usage`, `examples`, `common_mistakes` (105/105).
- **Chất lượng chuyên môn (xác minh qua 30 bài đọc sâu):** Giải thích rõ ràng, tiếng Việt chuẩn sư phạm, ví dụ tự nhiên và sát lỗi điển hình của người Việt (ví dụ phân biệt `Although` vs `Despite`, `mustn't` vs `don't have to`, `dangling participle`, `lest` không kèm `not`, `did so` không dùng cho stative verbs).
- **Vấn đề xác nhận:**
  1. **Thiếu độ đồng nhất schema giữa các bậc:** A1–B1 có đủ `affirmative/negative/question` (`10/10`) và `comparison` (`10/10`), B2 giảm còn `8/14`, trong khi **C1 (`0/31`) và C2 (`0/30`) không dùng các trường này** (tất cả dồn vào `formula`/`usage`).
  2. **Ngoại lệ quan trọng (`exceptions`) ít được tách tường minh:** chỉ `2/105` mục ngữ pháp có trường/ghi chú ngoại lệ rõ ràng.
  3. **Khoảng trống ngữ pháp CEFR:** A1 thiếu bài riêng cho **Mạo từ `a/an/the`**, **Đại từ tân ngữ** và **Số nhiều bất quy tắc**; B1–B2 thiếu **Question Tags**; B2 lặp `Participle Clauses` ở cả `U6.2` và `U10.2`.

---

## 7. Reading Audit (Kiểm định 100% — `60` bài đọc)

| Level | Số bài | Độ dài (Min / Med / Max từ) | TB từ/câu | Flesch-Kincaid Grade (Min / Mean / Max) | Tỷ lệ từ ≥7 ký tự | Type-Token Ratio | Bản dịch VI | Vocab Highlights hiển thị trên UI |
|---|---:|---|---:|---|---:|---:|---|---|
| **A1** | 10 | 53 / **86** / 109 | 9.5 | 2.3 / **3.9** / 5.8 | 15.4% | 0.693 | 10/10 (`translation_hint`) | **0/10 (BỊ RƠI TRÊN UI!)** |
| **A2** | 10 | 105 / **127** / 156 | 15.4 | 6.3 / **7.7** / 9.9 | 21.0% | 0.717 | 10/10 (6 `translation`, 4 `hint`) | **6/10 (U1–U4 BỊ RƠI!)** |
| **B1** | 10 | 172 / **185** / 203 | 19.4 | 7.0 / **11.6** / 14.3 | 30.6% | 0.774 | 10/10 (`translation`) | 10/10 |
| **B2** | 10 | 197 / **209** / 232 | 21.5 | 13.4 / **15.9** / 19.3 | 42.0% | 0.803 | 10/10 (`translation`) | 10/10 |
| **C1** | 10 | 171 / **187** / 203 | 21.5 | 16.3 / **18.3** / 20.6 | 48.9% | 0.859 | 10/10 (`translation`) | 10/10 |
| **C2** | 10 | 192 / **219** / 233 | 21.4 | 12.5 / **16.6** / 20.5 | 44.1% | 0.827 | 10/10 (`translation`) | 10/10 |

- **Điểm mạnh:** Thể loại phong phú (nhật ký, bài báo đời sống, email/bản ghi nhớ, phân tích chính sách, phê bình tu từ Orwell, phê bình văn học FID, tiểu luận nhận thức luận), câu hỏi kiểm tra đọc hiểu đều có căn cứ trực tiếp trong văn bản.
- **Vấn đề xác nhận:**
  1. **Rơi dữ liệu UI nghiêm trọng ở A1 (10/10) và A2 U1–U4 (4/10):** DB lưu từ vựng bài đọc dưới khóa `reading.vocabulary_highlights`, nhưng `Curricula.tsx:937` chỉ đọc `reading.key_vocabulary` → người học mất hoàn toàn phần chú giải từ vựng bài đọc!
  2. **Trần độ dài văn bản quá ngắn ở C1–C2 (`171–233` từ):** C1 thậm chí ngắn hơn B2 (`median 187w` vs `209w`), chưa phản ánh yêu cầu đọc hiểu văn bản dài nhiều đoạn của CEFR C1–C2.
  3. **Mật độ đọc B1 quá cao (`FK 11.6`, max `14.3`):** vượt ngưỡng đọc hiểu chuẩn B1, dễ gây quá tải từ vựng/cú pháp cho người mới chuyển từ A2 lên B1.

---

## 8. Listening Audit (Kiểm định 100% — `60` bài nghe)

### Phân loại minh bạch công nghệ âm thanh thực tế
| Loại nguồn âm thanh | Số bài (trên 60 bài EN A1–C2) | Tỷ lệ |
|---|---:|---:|
| Audio phòng thu / người bản xứ thu âm thực tế | **0** | 0% |
| Neural TTS (cloud audio chất lượng cao) | **0** | 0% |
| **Web Speech TTS trình duyệt (`window.speechSynthesis`)** | **60** *(phụ thuộc hoàn toàn trình duyệt/HĐH)* | **100%** |
| Transcript-only fallback (khi trình duyệt không hỗ trợ SpeechSynthesis) | Tự động fallback | — |

### Thống kê chi tiết 60 bài nghe

| Level | Số bài | Độ dài (Min / Med / Max từ) | FK Mean | Số lượt thoại (Med) | `audio_status` | `audio_source` trong DB | `transcript_vi` | `lang_bcp47` |
|---|---:|---|---:|---:|---|---|---:|---:|
| **A1** | 10 | 46 / **61** / 74 | 1.0 | 0 *(mảng `script`)* | `tts_only` (10) | **`None` (10/10)** | **0/10** | **0/10** |
| **A2** | 10 | 84 / **98** / 148 | 3.7 | 5 | `tts_only` (10) | **`None` (10/10)** | **6/10** | **0/10** |
| **B1** | 10 | 105 / **174** / 216 | 7.0 | 6 | `tts_only` (10) | `web_speech_tts` (10) | 10/10 | 10/10 |
| **B2** | 10 | 183 / **199** / 216 | 10.9 | 5 | `tts_only` (10) | `web_speech_tts` (10) | 10/10 | 10/10 |
| **C1** | 10 | 160 / **174** / 197 | 13.4 | 4 | `tts_only` (10) | `web_speech_tts` (10) | 10/10 | 10/10 |
| **C2** | 10 | 159 / **180** / 221 | 13.4 | 4 | `tts_only` (10) | `web_speech_tts` (10) | 10/10 | 10/10 |

- **Đánh giá học thuật thẳng thắn:** Web Speech TTS **không thể coi là bài nghe đạt chuẩn hoàn chỉnh cho B2–C2**: một giọng máy đơn điệu đọc liền cả hai vai nhân vật (thậm chí đọc luôn tên nhãn `"Eleanor:"`, `"Marcus:"` thành tiếng!) làm triệt tiêu trọng âm tu từ, giọng mỉa mai khô (C2 Unit 3 Litotes/Irony), chất giọng vùng miền và nhịp đối thoại tự nhiên. Tuy nhiên, hệ thống **đã khai báo trung thực** qua badge vàng trên UI (`Nguồn phát: TTS trình duyệt + Transcript (chưa có audio phòng thu)`).
- **Lỗi dữ liệu xác nhận:**
  1. **A1 (10/10) và A2 U1–U4 (4/10) thiếu `transcript_vi`** (khi bấm "Hiện lời thoại & bản dịch", cột bản dịch tiếng Việt hoàn toàn biến mất) và dùng `audio_note` (bị `Curricula.tsx` bỏ qua).
  2. **Lỗi ngữ pháp tiếng Anh trong tiêu đề bài nghe C2 (`id=367`, `en-c2-u5-l4-speechwriting-critique-listening`):** `"Rewriting a Evasive Crisis Statement"` → sai mạo từ (`a` trước nguyên âm → phải là **`an Evasive`**).

---

## 9. Speaking Audit (Kiểm định 100% — `60` hoạt động nói)

- **Phân tích kỹ thuật – sư phạm thực tế (đã xác minh trực tiếp trong `Curricula.tsx`, `AiTutor.tsx` và `api/ai_tutor.py`):**
  1. **Trong trang bài học (`Curricula.tsx:1126-1190`):** Hoạt động Nói là **tài liệu hướng dẫn tĩnh** (đề bài, kịch bản, mẫu câu hữu ích, hội thoại mẫu có nút nghe TTS, ghi chú trọng tâm phát âm). **Không có nút ghi âm micro, không có nhận diện giọng nói, không có lưu bài nói.**
  2. **Lỗi tích hợp chuyển tiếp sang AI Tutor (`AUD-007`):** Nút cuối mục Nói dẫn đến `/ai-tutor?lang=${langCode}&topic=${encodeURIComponent(lesson.title)}`, nhưng **`frontend/src/pages/AiTutor.tsx` hoàn toàn không đọc `URLSearchParams`/`useSearchParams()`** — người học bấm từ bài C2 Viva Voce vẫn bị đưa về mặc định **English A1, chủ đề `introductions`**!
  3. **Xác nhận cơ chế đánh giá nói ở AI Tutor (`backend/app/api/ai_tutor.py:706-751`):** `AiTutor.tsx` dùng Web Speech API (`SpeechRecognition`) chuyển lời nói thành văn bản rồi gửi lên `POST /api/v1/ai-tutor/speaking/feedback`. Backend **KHÔNG đánh giá phát âm âm học** và **trung thực trả về** `pronunciation_evaluated: false`, `evaluation_scope: "text_grammar_vocabulary_expression"`, kèm `disclaimer` rõ ràng.
- **Độ phủ nội dung theo cấp độ:** A1 (`10/10`) thiếu `scenario`, `useful_phrases` và `pronunciation_focus`; A2 thiếu ở U1–U4 (`6/10`); B1–B2 đầy đủ nhất (`10/10`); C1–C2 có kịch bản & hội thoại mẫu chất lượng cao nhưng không dùng trường `prompts` (`0/20`) và số lượt hội thoại mẫu ngắn hơn (`TB 2.5 lượt`).

---

## 10. Writing Audit (Kiểm định 100% — `60` hoạt động viết)

- **Cơ chế hoạt động thực tế trên Frontend (`Curricula.tsx:708, 1200-1246`):**
  - Giao diện có `<textarea>` và bộ đếm từ tức thì (`Số từ hiện tại: {draftWordCount}`), đề bài, hướng dẫn, tiêu chí tự kiểm tra (`checklist`/`rubric`) và bài mẫu tham khảo.
  - **Hạn chế nghiêm trọng (`AUD-007`):** Toàn bộ bài viết chỉ nằm trong biến React `useState('')` cục bộ — **KHÔNG chấm tự động, KHÔNG nút lưu nháp, KHÔNG nút nộp bài, KHÔNG lưu `localStorage` hay DB, KHÔNG nút gửi thẳng sang AI Tutor `/ai-tutor/writing/check`**. Người học viết 350 từ rồi tải lại trang hoặc chuyển bài sẽ **mất trắng toàn bộ bài viết**.
- **Lỗi lệch độ dài bài mẫu có hệ thống (`AUD-008` — xác nhận trên `22/30` bài viết B2–C2):**

| Level | Số bài | Thiếu `word_count_target` | Bài mẫu lệch chuẩn độ dài | Ví dụ cụ thể (Slug · Mục tiêu vs. Thực tế bài mẫu) |
|---|---:|---:|---:|---|
| **A1** | 10 | **10/10** | — | Không có `word_count_target` (mẫu 34–106 từ) |
| **A2** | 10 | **4/10** (U1–U4) | 0/6 | U5–U10 đạt chuẩn (VD: Capstone mục tiêu `90–110`, mẫu `98` từ) |
| **B1** | 10 | 0 | **0/10** | 10/10 bài mẫu khớp mục tiêu (`122–176` từ) |
| **B2** | 10 | 0 | **2/10** | `en-b2-u3-l5`: `159w` vs `170–200`; `en-b2-l04` (Capstone): `209w` vs `220–260` |
| **C1** | 10 | 0 | **10/10 (100%)** | `en-c1-u1-l5`: `146w` vs `180–220`; `en-c1-u5-l5`: `158w` vs `200–240`; `en-c1-u10-l5` (Capstone): `234w` vs `280–320` |
| **C2** | 10 | 0 | **10/10 (100%)** | `en-c2-u2-l5`: `186w` vs `240–280`; `en-c2-u4-l5`: `191w` vs `260–310`; `en-c2-u10-l5` (Capstone): `304w` vs `330–390` |

---

## 11. Exercise & Assessment Audit (Kiểm định 100% — `1.315` bài tập & `68` câu Final Assessment)

Đây là khu vực phát hiện **các lỗ hổng nghiêm trọng nhất (toàn bộ 4 lỗi P0 Critical đều nằm tại đây)**:

### 11.1 Ma trận trắc nghiệm & tâm lý đo lường (Psychometric Audit)

| Level | Tổng Ex | MCQ ở vị trí A (`idx 0`) | MCQ đáp án đúng dài nhất tuyệt đối | MCQ dài ≥1.5× nhiễu | `sentence_ordering` chỉ xoay 1 vị trí | `matching` chưa xáo trộn | Tỷ lệ True trong `true_false` | Lộ đáp án trong `hint`/đề |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **A1** | 211 | **112/112 (100%)** | 39/112 (34.8%) | 10 | **25/25 (100%)** | 0/9 (Tốt) | 12/20 (60.0%) | **5 (`527,564,582,639,703`)** + `528` |
| **A2** | 216 | **120/120 (100%)** | 47/120 (39.2%) | 16 | **17/17 (100%)** | 0/8 (Tốt) | **8/26 (30.8%)** | **4 (`15,742,749,918`)** |
| **B1** | 222 | **117/119 (98.3%)** | **74/119 (62.2%)** | 24 | **16/16 (100%)** | 0/10 (Tốt) | **9/31 (29.0%)** | 0 |
| **B2** | 222 | **113/113 (100%)** | **88/113 (77.9%)** | 38 | **19/19 (100%)** | 0/10 (Tốt) | **11/33 (33.3%)** | 0 |
| **C1** | 222 | **111/111 (100%)** | **74/111 (66.7%)** | 43 | **24/24 (100%)** | 0/5 (Tốt) | **10/35 (28.6%)** | **1 (`1447` lộ trong đề!)** |
| **C2** | 222 | **112/112 (100%)** | **94/112 (83.9%)** *(Final: **8/8 = 100%**)* | **73 (65.2%)** | **21/21 (100%)** | 0/6 (Tốt) | **26/38 (68.4%)** | 0 |
| **Total** | **1,315** | **685/687 (99.71%)** | **416/687 (60.6%)** | **204** | **122/122 (100%)** | **0/48** | Lệch 70/30 ở 5/6 cấp | **10 lỗ hổng P0** |

### 11.2 Điểm đạt chuẩn kỹ thuật của bộ bài tập
- `0/1.315` prompt bị trùng lặp hoàn toàn.
- `0/687` câu MCQ có đáp án nằm ngoài danh sách `options`.
- `0/122` câu `sentence_ordering` bị lệch token giữa `words` và `order`; `0/48` câu `matching` bị lệch cặp và 100% `matching` đã được xáo trộn cột phải.
- `0/1.315` câu có giải thích quá ngắn (`< 25` ký tự) và `0/183` câu `true_false` có xung đột trực tiếp giữa nhãn `true/false` và câu mở đầu giải thích.

### 11.3 Lỗi logic chấm điểm & đề bài cụ thể đã xác minh (có ID chính xác)
- **Đáp án không tự nhiên trong A1 Final Q2 (`EX_ID=40`, `final:1`):** chọn `"Kenji is from Japan. He is Japanese, and his job is an engineer."` là đúng — cấu trúc `"his job is an engineer"` là lỗi dịch word-by-word từ tiếng Việt (*"nghề của anh ấy là kỹ sư"*), tiếng Anh chuẩn là `"He is an engineer"`.
- **Sai đếm số chữ cái ở 3 câu C2 (gồm C2 Final Q5):** `EX_ID=1562` (`en-c2-u4-l1`, đáp án `subsumed` 8 chữ cái), `EX_ID=1668` (`en-c2-u9-l2`, đáp án `distills` 8 chữ cái), `EX_ID=1706` (`final:6`, đáp án `subsumes` 8 chữ cái) — cả 3 đề đều ghi **`7 chữ cái`** (đếm theo động từ nguyên mẫu).
- **Mâu thuẫn đề bài / số từ:** `EX_ID=918` (`final:2`, A2 Final Q9) yêu cầu `"điền 2 từ"` cho đáp án `"is / will take"`; `EX_ID=931` (`en-b1-u1-l5`) ghi mâu thuẫn `"Điền 1 từ nối thay thế (2 từ cách nhau 1 dấu cách)"`.
- **Chấm viết tắt cứng nhắc / đề hỏng ở B2:** `EX_ID=271` (`en-b2-l01-mixed-conditionals`) ghi `"dạng rút gọn hoặc đầy đủ"` nhưng `accepted` chỉ nhận `["wouldn't have won"]`; `EX_ID=1138` (`module:5`) chứa **2 chỗ trống** (`an honest ____, so we ____ have blamed`) nhưng bỏ lửng chỗ trống 1 và chỉ nhận `["shouldn't have"]`.
- **Hạn chế hàm `_norm_text()` (`backend/app/services/curriculum.py:34`):** không chuẩn hóa dấu nháy cong di động (`’` `\u2019` → `'`), không bỏ dấu chấm/dấu hỏi cuối câu, và 8 câu multi-blank ở A1–A2 (`527, 564, 582, 639, 703, 15, 742, 749`) chỉ chấp nhận khoảng trắng (`"on at"`), đánh trượt nếu học viên gõ `"on, at"` hay `"on / at"`.

---

## 12. Learning Progression Audit (A1 → C2)

- **Cấu trúc xoắn ốc theo Unit rất chặt chẽ:** Cả 60 Unit (A1–C2) tuân thủ nhịp 5 bài thống nhất (`Từ vựng → Ngữ pháp → Đọc hiểu → Nghe hiểu → Viết & Nói`), tạo thói quen học tập rõ ràng và kết nối trực tiếp với Unit Assessment, Module Assessment và Final Assessment.
- **Tiến trình dọc giữa các cấp độ:**
  - `A1 → A2`: chuyển mượt từ hiện tại/mô tả tĩnh sang quá khứ, so sánh, lượng từ, tương lai & quan điểm ngắn.
  - `A2 → B1`: nâng tốt về ngữ pháp (Narrative Tenses, Passive, Reported Speech, Second Conditional) nhưng **bước nhảy độ khó bài đọc hơi dốc** (`FK 7.7 → 11.6`).
  - `B1 → B2`: mở rộng tốt sang tư duy phản biện, Past Modals, Mixed Conditionals, Concession; tuy nhiên có **sự trùng lặp cục bộ** ở B2 (`Participle Clauses` xuất hiện ở cả `U6.2` và `U10.2`) và một phần chồng chéo nhẹ sang C1 (`B2 U8.2` đã dạy Negative Inversion & Clefting trước khi `C1 U1–U2` dạy chuyên sâu).
  - `B2 → C1 → C2`: bước nhảy về **chiều sâu tư duy, sắc thái ngữ dụng, tu từ học và đa thanh ghi rất ấn tượng** — giải quyết triệt để rủi ro "C2 chỉ là C1 khó hơn".
- **Rò rỉ thông tin kỹ thuật trong `knowledge_connection`:** 5 bài học (`113` B1, `318` C1, `349, 350, 367` C2) in nguyên slug nội bộ (ví dụ `` `en-b1-p18-listening-office-schedule` ``, `"Part 18"`) vào dòng kết nối kiến thức dành cho người học.

---

## 13. Frontend Learning Experience Audit (`Curricula.tsx` & `AiTutor.tsx`)

Đối chiếu trực tiếp mã nguồn React (`frontend/src/pages/Curricula.tsx`, `frontend/src/pages/AiTutor.tsx`) và kiểm chứng ảnh chụp Chrome Desktop `1440×900` & Mobile `390×844` (chỉ quan sát, không sửa code):

- **Điểm đạt tốt:** Điều hướng thư viện 6 cấp độ tiếng Anh, lọc theo kỹ năng, thanh tiến độ, nút Bài trước / Bài tiếp theo / Kiểm tra Unit / Final Assessment, hiển thị IPA, thẻ Flashcards có nút nghe TTS, badge cảnh báo TTS minh bạch, và bố cục Responsive Mobile `390×844` không bị tràn ngang (`scrollWidth = 390`).
- **6 lỗi/khiếm khuyết UX – kỹ thuật xác nhận trên Frontend:**
  1. **Không xáo trộn `options` trong `ExerciseRunner` (`Curricula.tsx:97`)** → khuếch đại lỗi P0 99,7% Option A.
  2. **Rơi dữ liệu âm thầm từ Backend JSONB (`AUD-011`):** `reading.vocabulary_highlights` (14 bài A1–A2), `reading.context` (14 bài), `listening.audio_note` (14 bài), `listening.recommended_rates` (40 bài B1–C2) và `listening.lang_bcp47` (40 bài) có trong DB nhưng **không bao giờ được render trên UI**.
  3. **Liên kết sang AI Tutor bị hỏng ngữ cảnh (`Curricula.tsx:1188` → `AiTutor.tsx:55`):** truyền `?lang=...&topic=...` nhưng `AiTutor.tsx` bỏ qua hoàn toàn.
  4. **Khung luyện viết không lưu/không chấm (`Curricula.tsx:708, 1219`):** tải lại trang mất trắng bài viết.
  5. **11 chuỗi chứa ký tự backtick thô (`` ` ``) hiển thị nguyên văn trên UI** (8 ở C2, 2 ở C1, 1 ở B1) do `Curricula.tsx` render text thuần thay vì định dạng inline code; dấu `**` đã đạt `0` trên toàn bộ 300 bài & 1.315 bài tập.
  6. **Hiển thị đáp án `matching` khi sai (`Curricula.tsx:206`):** `JSON.stringify(feedback.expected)` in nguyên chuỗi JSON thô (`{"A":"B","C":"D"}`) thay vì danh sách cặp dễ đọc cho người học.

---

## 14. Technical QA Results (Chỉ đọc & không làm thay đổi dữ liệu)

- **Truy vấn kiểm toán toàn phần Local DB (`part22_deep_academic_audit.py`, `part22_schema_and_exercises_audit.py`, `part22_p0_bug_hunter.py`, `part22_deep_checks_and_qualitative.py`):** chạy thành công 100% chỉ đọc trên `localhost/bearlingo`, không ghi bất kỳ dòng dữ liệu nào.
- **Tình trạng test kỹ thuật đã ghi nhận ở Part 21 (tham chiếu đối chiếu, không tự coi là PASS học thuật):** `validate_master_curriculum()` = `0 issues` trên 6/6 cấp độ, Backend `pytest` = `117/117 PASS`, Frontend `tsc --noEmit && vite build` = `0 errors`, Chrome E2E = `6/6 PASS`.
- **Bài học QA quan trọng rút ra từ Part 22:** Bộ kiểm thử kỹ thuật trước đó chỉ xác minh **schema, sự tồn tại trường dữ liệu, không rò rỉ `correct_answer` trong payload, và render không lỗi**, nhưng **đã bỏ sót toàn bộ lỗi đo lường học thuật (psychometric)** như vị trí đáp án 99,7% ở index 0, `sentence_ordering` chỉ xoay 1 vị trí, gợi ý `hint` in thẳng đáp án, thiên lệch độ dài đáp án 83,9% ở C2, và rơi khóa JSONB giữa Backend ↔ Frontend.

---

## 15. Independent Scores for A1, A2, B1, B2, C1, C2 (Thang 100)

| Tiêu chí (Trọng số) | A1 | A2 | B1 | B2 | C1 | C2 |
|---|---:|---:|---:|---:|---:|---:|
| CEFR alignment (`/20`) | 15.5 | 15.5 | 15.0 | 16.0 | 16.5 | 17.0 |
| Vocabulary & Grammar accuracy (`/20`) | 16.0 | 16.5 | 17.0 | 16.5 | 17.5 | 17.0 |
| Reading & Listening quality (`/15`) | 9.5 | 10.5 | 11.5 | 11.5 | 11.0 | 11.0 |
| Speaking & Writing quality (`/15`) | 9.5 | 10.0 | 10.5 | 10.0 | 9.5 | 9.5 |
| Exercises & Assessments (`/15`) | 6.5 | 6.5 | 7.5 | 6.0 | 6.5 | 5.5 |
| Learning progression (`/10`) | 8.0 | 8.5 | 8.5 | 8.5 | 8.5 | 8.5 |
| Product learning experience (`/5`) | 3.5 | 3.5 | 4.0 | 4.0 | 4.0 | 4.0 |
| **Tổng điểm (`/100`)** | **68.5** | **71.0** | **74.0** | **72.5** | **73.5** | **72.5** |
| **Xếp loại** | **Weak** | **Needs Improvement** | **Needs Improvement** | **Needs Improvement** | **Needs Improvement** | **Needs Improvement** |

### Lý do ngắn gọn từng cấp độ
- **A1 (`68.5` — Weak):** Nội dung trực quan, độ khó đọc/nghe phù hợp người mới, nhưng bị kéo điểm nặng bởi 3 lỗi P0 (MCQ 100% Option A, `sentence_ordering` xoay 1 từ, **5 câu `fill_blank` lộ đáp án ngay trong placeholder gồm cả Final Q3**), mất `vocabulary_highlights` trên UI, thiếu `transcript_vi`, thiếu bài ngữ pháp Mạo từ/Đại từ tân ngữ và lỗi `"his job is an engineer"` ở Final Q2.
- **A2 (`71.0` — Needs Improvement):** Bước nhảy ngữ pháp tốt, U5–U10 viết chỉn chu hơn U1–U4, nhưng vướng 3 lỗi P0 (MCQ 100% Option A, `sentence_ordering` xoay 1 từ, **4 câu `fill_blank` lộ đáp án gồm Unit 2 & Final Q9**), mất `vocabulary_highlights`/`transcript_vi` ở U1–U4 và lệch T/F (`30.8%` true).
- **B1 (`74.0` — Needs Improvement):** Cấp độ cân đối nhất hiện tại (0 lộ đáp án `fill_blank`, 10/10 bài mẫu Viết khớp độ dài, 10/10 bài nghe có `transcript_vi`), nhưng vẫn mắc 2 lỗi P0 hệ thống (MCQ 98,3% Option A, `sentence_ordering` xoay 1 từ), bài đọc hơi nặng (`FK 11.6`), thiên lệch độ dài MCQ `62.2%`, và rò rỉ nhãn `"Part 18"` trong `id=113`.
- **B2 (`72.5` — Needs Improvement):** Chiều sâu lập luận và từ vựng tốt, nhưng bị trừ điểm nặng ở bài tập: MCQ 100% Option A + **77,9% đáp án đúng dài nhất**, lỗi đề/đáp án ở `EX_ID=271` & `1138`, lặp từ `corroborate`, lặp `Participle Clauses` và 2 bài mẫu Viết hụt từ.
- **C1 (`73.5` — Needs Improvement):** Thiết kế học thuật – chuyên môn rất sâu sắc, nhưng mắc lỗi P0 lộ đáp án `'cushion'` ngay trong đề Unit 8 (`EX_ID=1447`), 2 lỗi P0 xáo trộn, **10/10 bài mẫu Viết ngắn hơn mục tiêu**, văn bản đọc ngắn (`median 187w`) và thiên lệch độ dài MCQ `66.7%`.
- **C2 (`72.5` — Needs Improvement):** Đạt đẳng cấp C2 thực chất về tư duy, ngữ dụng, tu từ và phê bình văn học — cao nhất về `CEFR alignment (17/20)` — nhưng bị kéo điểm rất mạnh ở **Exercises & Assessments (`5.5/15`)** do MCQ 100% Option A + **83,9% đáp án đúng dài nhất (100% ở Final Assessment)**, 3 lỗi đếm sai số chữ cái (`7` vs `8`, gồm Final Q5), **10/10 bài mẫu Viết hụt từ**, và lỗi `"a Evasive"` ở tiêu đề Bài 5.4 (`id=367`).

---

## 16. Overall English Curriculum Score

- **Điểm trung bình toàn chương trình English A1–C2:** **`72.0 / 100`** — Phân loại: **`Needs Improvement`**.
- **Nhận định chuyên môn:** Nền tảng nội dung và sư phạm của BEARLINGO (đặc biệt độ sâu C1–C2 và tính nhất quán 300 bài học) là **rất đáng giá**, nhưng **hệ thống đo lường – đánh giá (Exercises & Assessments = `6.4/15` trung bình)** và **trải nghiệm thực hành Nói/Viết (`9.8/15`)** hiện đang là nút thắt cổ chai lớn nhất khiến điểm tổng bị kéo xuống `72.0/100`. Nếu chỉ xử lý trọn vẹn các lỗi P0 + P1 trong 1 sprint khắc phục, điểm tổng ước tính sẽ tăng ngay lên vùng **`84–88 / 100` (`Good`)**.

---

## 17. All Findings with Evidence (Phân loại đầy đủ 10 trường bắt buộc)

| ID | Sev. | Status | Level | Module / Unit / Lesson | ID / Slug | Mô tả vấn đề | Bằng chứng cụ thể | Tác động người học | Đề xuất sửa | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|
| **AUD-001** | **P0** | Confirmed | A1–C2 | Toàn bộ 6 giáo trình (Lesson/Unit/Mod/Final) | 685/687 MCQ (`Curricula.tsx:97`, `services/curriculum.py:72`) | 99,71% MCQ đặt đáp án đúng ở `options[0]` (Option A) và không xáo trộn | A1 112/112, A2 120/120, B1 117/119, B2 113/113, C1 111/111, C2 112/112 ở `idx=0`; `Curricula.tsx` render thẳng `options.map` | Người học bấm nút đầu tiên đạt ~100% mà không cần hiểu bài; vô hiệu hóa kiểm tra đánh giá | Xáo trộn deterministic theo `(user_id, exercise_id)` hoặc khi seed + thêm check vào `content_validator.py` | **High** |
| **AUD-002** | **P0** | Confirmed | A1–C2 | Toàn bộ 6 giáo trình | 122/122 `sentence_ordering` | 100% bài sắp xếp câu chỉ xoay vòng 1 từ (`order[1:] + [order[0]]`) | A1 25/25, A2 17/17, B1 16/16, B2 19/19, C1 24/24, C2 21/21 đều là cyclic shift 1 vị trí; `122/122` có dấu câu cuối ở thẻ cuối | Bấm thẻ cuối cùng rồi bấm tuần tự từ đầu là đúng 100% | Xáo trộn Fisher-Yates có kiểm tra `derangement` (không trùng mảng gốc và không xoay vòng 1 bước) + bỏ gợi ý viết hoa/dấu câu nếu muốn tăng độ khó B2–C2 | **High** |
| **AUD-003** | **P0** | Confirmed | A1–A2 | A1 U1,3,4,7,Final; A2 U2,3,Final | `EX_ID=527,564,582,639,703,15,742,749,918` (+`528`) | `payload.hint` in thẳng đáp án đúng trong ô nhập (`Gợi ý: Ví dụ: ...`) | `Curricula.tsx:143` hiển thị `hint` làm placeholder; VD `703` (A1 Final Q3): ans=`'on at'`, hint=`'Ví dụ: on at'`; `918` (A2 Final Q9): ans=`'is / will take'`, hint=`'Ví dụ: is / will take'` | Lộ trắng đáp án ngay cả trong bài thi tổng kết Final Assessment | Đổi `hint` thành ví dụ minh họa cấu trúc bằng từ khác (VD: `'Định dạng: từ1 từ2'`) và thêm rule chặn `val in hint` vào `content_validator.py` | **High** |
| **AUD-004** | **P0** | Confirmed | C1 | Module 4 / Unit 8 Assessment | `EX_ID=1447` (`unit:133`) | Đề bài tự in thẳng đáp án `'cushion'` trong ngoặc | Prompt: `"...Điền động từ (6 chữ cái hoặc 7 chữ cái: 'cushion') mang nghĩa..."` | Người học chép thẳng chữ `'cushion'` từ đề bài | Xóa chuỗi `"(6 chữ cái hoặc 7 chữ cái: 'cushion')"` và thay bằng `"(động từ 7 chữ cái)"` | **High** |
| **AUD-005** | **P1** | Confirmed | B1–C2 | Toàn bộ MCQ B1–C2 (nặng nhất B2, C2) | B1 74/119, B2 88/113, C1 74/111, C2 94/112 | Thiên lệch độ dài đáp án: đáp án đúng dài nhất tuyệt đối (tới 83,9% ở C2, **100% ở C2 Final**) | `73/112` câu MCQ C2 có đáp án đúng dài ≥1,5× trung bình phương án nhiễu | Ngay cả sau khi xáo trộn vị trí, người học vẫn đoán đúng ~80% bằng cách chọn câu dài nhất | Viết lại phương án nhiễu cân bằng độ dài (±20%) và bổ sung cảnh báo dài-nhất vào validator | **High** |
| **AUD-006** | **P1** | Confirmed | A1–C2 | 60 bài Listening (A1–C2) | 60/60 `listening` lessons | 0/60 bài nghe có audio thu âm/Neural TTS; A1 (10/10) & A2 U1–U4 (4/10) thiếu `transcript_vi`, `audio_source`, `lang_bcp47` | `audio_url=None` 60/60; `A1 transcript_vi=0/10`, `A2 transcript_vi=6/10`; giọng máy đơn đọc liền nhãn nhân vật | Không rèn được kỹ năng nghe đa giọng, ngữ điệu/châm biếm (C1–C2); người học A1 không có bản dịch đối chiếu | Bổ sung `transcript_vi` + `audio_source` + `lang_bcp47` cho 14 bài A1–A2; lên lộ trình sinh audio Neural TTS đa giọng nói (`audio_url`) | **High** |
| **AUD-007** | **P1** | Confirmed | A1–C2 | 60 bài Speaking & 60 bài Writing | `Curricula.tsx:708,1188,1219`, `AiTutor.tsx:55` | Khung viết không lưu/không nộp/không chấm; link sang AI Tutor bị hỏng truyền ngữ cảnh (`?lang=&topic=` bị bỏ qua) | `writingDraft` chỉ là `useState('')`; `AiTutor.tsx` không gọi `useSearchParams()`, luôn mở `en / A1 / introductions` | Mất bài viết khi reload; bấm luyện nói C2 bị đẩy về English A1 | Đọc `useSearchParams()` trong `AiTutor.tsx` (thêm cả `&level=`); lưu nháp Writing vào `localStorage`/DB + thêm nút `"Nhờ AI Tutor chấm bài viết →"` | **High** |
| **AUD-008** | **P1** | Confirmed | B2–C2 | 22/30 bài Writing (2 B2, 10 C1, 10 C2) | `en-b2-u3-l5`, `en-b2-l04`, toàn bộ 10 bài L5 C1 & 10 bài L5 C2 | `sample_answer` ngắn hơn đáng kể so với `word_count_target` tự quy định | VD: `en-c1-u10-l5` mục tiêu `280–320` nhưng mẫu `234w`; `en-c2-u4-l5` mục tiêu `260–310` nhưng mẫu `191w`; `en-c2-u10-l5` mục tiêu `330–390` nhưng mẫu `304w` | Gây bối rối cho người học khi bài mẫu chính thức không đạt chuẩn độ dài của chính đề bài | Mở rộng bài mẫu đạt đúng khoảng từ mục tiêu (hoặc hiệu chỉnh `word_count_target` khớp chuẩn CEFR) + thêm check độ dài mẫu vào validator | **High** |
| **AUD-009** | **P1** | Confirmed | A1,A2,B1,B2,C2 | 7 bài tập cụ thể (gồm 3 câu Final Assessment) | `EX_ID=40, 918, 931, 271, 1138, 1562, 1668, 1706` | Lỗi ngôn ngữ đáp án đúng (`"his job is an engineer"`), mâu thuẫn số từ (`2 từ` vs `is / will take`), sai số chữ cái (`7` vs `8` ở `subsumed/distills/subsumes`), đề hỏng 2 chỗ trống (`1138`) và loại trừ dạng đầy đủ (`271`) | Xác minh nguyên văn prompt & `correct_answer` trực tiếp từ DB (`part22_p0_bug_hunter.py` & `final_assessments_dump.json`) | Người học bị đánh sai oan dù hiểu đúng kiến thức, hoặc học phải cách diễn đạt thiếu tự nhiên | Sửa chính xác từng prompt/`accepted` của cả 8 câu trên và thêm regex check số từ/số chữ cái vào validator | **High** |
| **AUD-010** | **P1** | Confirmed | A1–C2 | Tất cả `fill_blank` (275 câu) | `services/curriculum.py:34` + 8 câu multi-blank A1–A2 | `_norm_text()` không chuẩn hóa nháy cong di động (`’` → `'`) hay dấu câu thừa; multi-blank chỉ nhận dấu cách (`"on at"`) | `re.sub(r"\s+", " ", text)` không xử lý `\u2019` hay `,`/`/` | Người dùng iOS/mobile gõ `isn’t`/`wouldn’t` hoặc `on, at` bị chấm 0 điểm oan | Chuẩn hóa `\u2018\u2019` → `'`, bỏ dấu câu cuối vô hại, chấp nhận dấu `,` hoặc `/` làm phân cách cho câu nhiều chỗ trống | **High** |
| **AUD-011** | **P1** | Confirmed | A1–A2 | A1 U1–U10 & A2 U1–U4 (14 bài Reading/Listening) | `Curricula.tsx:937,1007` + 14 bài Part 19 | Rơi dữ liệu âm thầm trên Frontend: `reading.vocabulary_highlights`, `reading.context`, `listening.audio_note` không được render | `part22_schema_and_exercises_audit.py`: `DROPPED reading.vocabulary_highlights: 14`, `listening.audio_note: 14` | Người học A1 & A2 U1–U4 mất toàn bộ hộp chú giải từ vựng trong bài đọc | Chuẩn hóa key về `key_vocabulary` / `audio_notice` trong pack Part 19 hoặc thêm fallback trong `Curricula.tsx` | **High** |
| **AUD-012** | **P2** | Confirmed | A1–C2 | Toàn bộ 60 bài Vocabulary | 341 mục từ + B2 `id=283, 296` (`corroborate`) | Vốn từ tường minh còn nhỏ (`340` mục từ duy nhất cho 6 cấp), `0%` trường `word_forms/synonyms/antonyms`, trùng `corroborate` trong B2 | Truy vấn toàn phần bảng `vocabulary[]` across 300 lessons | Chưa thay thế được giáo trình từ vựng toàn diện cho từng bậc CEFR; lặp 1 mục từ ở B2 | Thay `corroborate` ở B2 `id=296` bằng từ học thuật mới; mở rộng từ vựng kèm `word_forms/synonyms/antonyms` có cấu trúc | **High** |
| **AUD-013** | **P2** | Confirmed | A2,B1,C1,C2 | 40 bài Reading (A2, B1, C1, C2) | 10 bài/cấp độ | Độ khó đọc B1 hơi cao (`FK 11.6`); văn bản đọc C1 (`171–203w`) & C2 (`192–233w`) quá ngắn so với chuẩn đọc dài CEFR C1–C2 | Đo readability thực tế trên 60/60 bài đọc (`part22_deep_academic_audit.py`) | B1 dễ gây quá tải; C1–C2 thiếu luyện sức bền đọc văn bản dài nhiều luận điểm | Làm mượt câu văn B1 về vùng FK 7.5–9.0; bổ sung bài đọc mở rộng 400–650 từ cho C1–C2 ở giai đoạn nâng cấp | **Medium-High** |
| **AUD-014** | **P2** | Confirmed | A2–C2 | Toàn bộ `true_false` A2–C2 | 163/183 câu `true_false` | Tỷ lệ Đúng/Sai mất cân bằng ~70/30 ở 5/6 cấp (A2 30.8%, B1 29.0%, B2 33.3%, C1 28.6%, C2 68.4% True) | Đếm 100% nhãn `true`/`false` trên DB | Tạo xu hướng đoán theo xác suất nghiêng về False (A2–C1) hoặc True (C2) | Cân chỉnh về vùng 45–55% True cho từng cấp độ | **High** |
| **AUD-015** | **P2** | Confirmed | A1,B1,B2,C1,C2 | Syllabus ngữ pháp A1–C2 | 105 mục ngữ pháp | Thiếu bài chuyên biệt ở A1 (Mạo từ `a/an/the`, Đại từ tân ngữ, Số nhiều), B1/B2 (Question Tags); lặp `Participle Clauses` ở B2 `U6.2`/`U10.2`; C1–C2 thiếu trường `comparison`/`exceptions` | Kiểm kê 100% 105 tiêu đề & khóa ngữ pháp | Một số khoảng trống nền tảng A1 và thiếu chuẩn hiển thị ngoại lệ ở C1–C2 | Bổ sung tiểu mục Mạo từ/Đại từ tân ngữ vào A1, Question Tags vào B1/B2, hợp nhất trùng lặp B2 `U10.2`, bổ sung mục `exceptions` cho C1–C2 | **High** |
| **AUD-016** | **P2** | Confirmed | C2 | Module 3 / Unit 5 / Lesson 4 | `id=367` (`en-c2-u5-l4-speechwriting-critique-listening`) | Lỗi mạo từ tiếng Anh ngay trong tiêu đề bài C2 (`"a Evasive"`) | Tiêu đề DB: `"Bài 5.4: ... — Rewriting a Evasive Crisis Statement"` | Giảm độ tin cậy học thuật ngay ở cấp độ C2 Proficiency | Sửa `"a Evasive"` → `"an Evasive"` | **High** |
| **AUD-017** | **P2** | Confirmed | B1,C1,C2 | 11 vị trí nội dung (gồm 5 `knowledge_connection`) | `id=113, 318, 342, 346, 349, 350, 367, 387, 392` | Lộ nhãn kỹ thuật nội bộ (`"Part 18"`, slug `` `en-c2-...` ``) và 11 ký tự backtick thô hiển thị nguyên văn trên UI | Quét 100% chuỗi JSONB toàn bộ 300 bài học | Gây mất tự nhiên và thiếu chuyên nghiệp trong trải nghiệm học tập | Xóa toàn bộ slug kỹ thuật / `"Part 18"` và ký tự `` ` `` khỏi nội dung hiển thị cho người học | **High** |
| **AUD-018** | **P3** | Confirmed | A1–C2 | Các mục nhỏ về metadata & hiển thị | `lacuna` (`388`), 12 `accepted[]` trùng hoa/thường, `Curricula.tsx:206`, `word_count_target` A1/A2, `recommended_rates` | IPA `lacuna` kèm ghi chú số nhiều; `accepted[]` lặp `['What','what']`; `matching` sai in `JSON.stringify`; A1 thiếu `word_count_target` & `pronunciation_focus` | Xác minh trực tiếp qua script & đọc `Curricula.tsx` | Ảnh hưởng nhẹ tới thẩm mỹ và tính nhất quán giao diện | Dọn sạch metadata, format đẹp đáp án `matching` khi sai, bổ sung `word_count_target` cho A1/A2 | **High** |

*(Ghi chú phân biệt: Cả 18 mục trên đều là **Confirmed Issues** có bằng chứng trực tiếp từ DB/source code. **Potential Issue** cần theo dõi thêm khi thử nghiệm với người học thật: độ khó nghe bằng giọng Web Speech trên Safari/Firefox/Android khác nhau tùy giọng cài đặt sẵn của hệ điều hành. **Improvement Opportunity** dài hạn: chấm phát âm âm học thực thụ và mở rộng văn bản đọc C1–C2 lên 500+ từ.)*

---

## 18. Prioritized Remediation Roadmap (Đề xuất cho Part 22.1 trước khi mở rộng sang 6 ngôn ngữ còn lại)

### Đợt 1 — Chặn toàn bộ lỗi P0 & Logic chấm điểm nền tảng (BẮT BUỘC trước khi làm Part 23+)
1. **Sửa nền tảng đánh giá (`backend` + `frontend` + `content_validator.py`):**
   - Triển khai xáo trộn deterministic cho MCQ `options` và xáo trộn thật (derangement) cho `sentence_ordering` `words` (xử lý dứt điểm **`AUD-001` & `AUD-002`** cho cả 7 ngôn ngữ tương lai!).
   - Nâng cấp `_norm_text()` trong `backend/app/services/curriculum.py` chuẩn hóa nháy cong `\u2018\u2019` → `'`, dấu câu thừa, và hỗ trợ phân cách `,`/`/` cho multi-blank (**`AUD-010`**).
   - Bổ sung rule vào `content_validator.py`: cấm đáp án trùng `hint` hoặc nằm trong prompt, cấm `words == order[1:] + [order[0]]`, cảnh báo MCQ đáp án đúng dài hơn trung bình nhiễu >1.5×, kiểm tra độ dài `sample_answer` khớp `word_count_target`.
2. **Sửa ngay 10 câu hỏi lỗi P0/P1 rõ rệt:** 9 `hint` lộ đáp án A1–A2 (`527, 564, 582, 639, 703, 15, 742, 749, 918` + `528`), đề lộ `'cushion'` (`1447`), lỗi ngôn ngữ/số chữ cái/số từ (`40, 271, 931, 1138, 1562, 1668, 1706`) và tiêu đề C2 `"a Evasive"` (`367`) (**`AUD-003, 004, 009, 016`**).

### Đợt 2 — Sửa các lỗi P1 ảnh hưởng trải nghiệm học tập cốt lõi
3. **Sửa UX Frontend & kết nối AI Tutor:**
   - Hỗ trợ `useSearchParams()` (`lang`, `level`, `topic`) trong `AiTutor.tsx` và truyền thêm `&level=` từ `Curricula.tsx` (**`AUD-007`**).
   - Lưu nháp `writingDraft` vào `localStorage` theo `lesson.id` và bổ sung nút chuyển thẳng sang AI Tutor Writing Check (**`AUD-007`**).
   - Bổ sung fallback đọc `vocabulary_highlights`, `audio_note` và format đẹp feedback `matching` trong `Curricula.tsx` (**`AUD-011, AUD-018`**).
4. **Hiệu chỉnh chất lượng nội dung B1–C2:**
   - Cân bằng độ dài phương án nhiễu MCQ (ưu tiên 100% C2 Final + các câu dài ≥1.5× ở B2/C2 — **`AUD-005`**) và cân bằng tỷ lệ True/False (**`AUD-014`**).
   - Đồng bộ độ dài 22 `sample_answer` B2–C2 với `word_count_target` (**`AUD-008`**); bổ sung `transcript_vi` cho 14 bài nghe A1–A2 (**`AUD-006`**); xóa 5 slug kỹ thuật & 11 backtick (**`AUD-017`**).

### Đợt 3 — Nâng cao học thuật trung hạn (song song hoặc sau khi mở rộng ngôn ngữ khác)
5. Tích hợp pipeline sinh file audio **Neural TTS đa giọng nói** (`audio_url`) cho 60 bài nghe tiếng Anh (ưu tiên B2–C2 trước vì phụ thuộc ngữ điệu & châm biếm).
6. Mở rộng chiều sâu từ vựng (`word_forms`, `synonyms`, `antonyms`), bổ sung bài ngữ pháp Mạo từ/Đại từ tân ngữ (A1) & Question Tags (B1/B2), và tăng độ dài bài đọc C1–C2 lên 450–650 từ.

---

## 19. Known Limitations & Audit Coverage Transparency

Để bảo đảm minh bạch tuyệt đối về phạm vi kiểm định:
- **Kiểm định toàn phần 100% bằng thuật toán + truy vấn DB trực tiếp (Exhaustive Automated Audit):**
  - `300 / 300` bài học (100% cấu trúc, trường JSONB, độ khó readability 60 bài đọc & 60 bài nghe, độ dài 60 bài mẫu viết, 341 mục từ vựng, 105 mục ngữ pháp, quét ký tự markdown/backtick/slug/mạo từ).
  - `1.315 / 1.315` bài tập (100% vị trí đáp án MCQ, thiên lệch độ dài MCQ, xáo trộn `sentence_ordering` & `matching`, phân bố T/F, kiểm tra `hint`/prompt lộ đáp án, kiểm tra khớp số từ/số chữ cái, kiểm tra trùng lặp prompt & tính nhất quán giải thích T/F).
- **Đọc thẩm định ngôn ngữ học sâu theo phương pháp lấy mẫu phân tầng (Deep Qualitative Linguist Review):**
  - Đã đọc trực tiếp **30 / 300 bài học (10%)** chọn phân tầng đều trên cả 6 cấp độ (`5 bài/cấp độ`: Bài 1.1 Vocab, Bài 1.2 Grammar, Bài 5.3 Reading, Bài 5.4 Listening, Bài 10.5 Capstone) và **68 / 68 câu hỏi Final Assessment (100% kỳ thi tổng kết của cả 6 cấp độ)** cùng toàn bộ các câu hỏi bất thường do bước quét tự động gắn cờ.
  - **270 bài học còn lại và ~1.180 câu bài tập lesson/unit/module không bị cờ tự động** chưa được đọc thẩm định thủ công từng câu bởi hội đồng bản ngữ độc lập; do đó các lỗi diễn đạt tinh tế (như lỗi L1 transfer tương tự `EX_ID=40`) vẫn có xác suất nhỏ tồn tại ở phần chưa đọc thủ công.
- **Môi trường kiểm định:** Thực hiện hoàn toàn trên **Local PostgreSQL (`localhost/bearlingo`)** và mã nguồn local; **không kiểm định trực tiếp trên Neon Production / Vercel Production** (vì Parts 19–21 chưa được phát hành lên Production).

---

## 20. Final Verdict

### **`CONDITIONAL PASS`** — *Có vấn đề nghiêm trọng cần giải quyết trước khi mở rộng sang các ngôn ngữ khác hoặc phát hành Production.*

- **Không kết luận `FAIL`:** Vì toàn bộ nền tảng nội dung 300 bài học tiếng Anh A1–C2 có giá trị sư phạm thực chất, đặc biệt C1–C2 đạt chiều sâu ngôn ngữ – tu từ rõ nét, cấu trúc DB/API/UI vận hành ổn định và hoàn toàn không cần viết lại từ đầu.
- **Không kết luận `PASS` hay `PASS WITH IMPROVEMENTS`:** Vì 4 lỗi **P0 Critical** về tính toàn vẹn đo lường (`AUD-001` MCQ 99,7% Option A không xáo trộn, `AUD-002` 100% `sentence_ordering` chỉ xoay 1 vị trí, `AUD-003` 9 gợi ý `fill_blank` lộ thẳng đáp án gồm cả A1/A2 Final Assessment, `AUD-004` lộ `'cushion'` trong đề C1 Unit 8) cùng lỗi `AiTutor.tsx` bỏ qua query params và 14 bài A1–A2 bị rơi `vocabulary_highlights` là **các lỗi hệ thống sẽ bị nhân bản sang 35 cấp độ của 6 ngôn ngữ còn lại nếu tiếp tục mở rộng ngay**.
- **Điều kiện chuyển sang `PASS`:** Hoàn thành Đợt 1 (toàn bộ 4 lỗi P0 + `_norm_text()` + sửa 8 câu hỏi lỗi) và các hạng mục P1 trọng yếu của Đợt 2 (cân bằng độ dài MCQ B2–C2, fix query params `AiTutor.tsx`, fix rơi `vocabulary_highlights`, lưu nháp Writing & đồng bộ độ dài bài mẫu C1–C2), sau đó chạy tái kiểm định xác nhận 0 lỗi P0.
