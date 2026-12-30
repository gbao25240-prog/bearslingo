# BEARLINGO — PART 19 MASTER REPORT
## Full 41-Level Curriculum Audit & English A1–A2 Master Curricula

> **Ngày lập báo cáo:** 2026-12-29  
> **Phạm vi môi trường:** Local PostgreSQL (`bearlingo`) & Test PostgreSQL (`bear_test`) — **KHÔNG** thay đổi Neon Production, **KHÔNG** deploy Vercel, **KHÔNG** commit/push GitHub.  
> **Alembic Schema Revision:** `i7d1a53b0f64` (không cần tạo migration mới — tương thích 100% với cột `JSONB` và `assessment_scope` hiện hữu).

---

## A. Executive Summary & 5-State Verification Matrix

Part 19 hoàn thành đồng thời hai mục tiêu cốt lõi:
1. **Nhiệm vụ A (Audit toàn diện 7 ngôn ngữ × 41 cấp độ):** Kiểm toán trực tiếp trên cơ sở dữ liệu PostgreSQL thật, đối chiếu đủ 4 trạng thái (*Docs ↔ Database ↔ API ↔ Frontend*) và giữ nguyên tuyệt đối hệ quy chiếu của từng ngôn ngữ (CEFR, HSK 2.0, JLPT, TOPIK).
2. **Nhiệm vụ B (Xây dựng bộ giáo trình mẫu chuẩn chất lượng English A1 & English A2):** Nâng cấp trực tiếp `en-a1-foundations` (từ 4 bài → **50 bài học chuyên sâu**) và `en-a2-everyday-past-travel` (từ 1 bài → **50 bài học chuyên sâu**), đầy đủ 4 kỹ năng + Từ vựng/Ngữ pháp + Kiểm tra từng Unit, từng Chương và Tổng kết cuối cấp, kèm nâng cấp Frontend hiển thị toàn diện, điều hướng Bài trước/Bài sau và bộ kiểm định QA tự động.

### Bảng phân biệt 5 trạng thái thực tế (Minh bạch tuyệt đối)

| Hạng mục | 1. Content Created (Code) | 2. In Local DB (`bearlingo`) | 3. Accessible via API | 4. Rendered on Frontend | 5. Tested & Verified | Neon Production |
|---|---:|---:|---:|---:|---|---|
| **English A1 Master** (`en-a1-foundations`) | 5M / 10U / **50L** / **211 Ex** | Đã seed & idempotent (`0` dup) | Đầy đủ + `navigation` prev/next | Đã render đủ 100% trường sư phạm | QA `0 issues`, `pytest` PASS, Chrome `1440×900` PASS | **Chưa đẩy (giữ nguyên baseline Part 18)** |
| **English A2 Master** (`en-a2-everyday-past-travel`) | 5M / 10U / **50L** / **216 Ex** | Đã seed & idempotent (`0` dup) | Đầy đủ + `navigation` prev/next | Đã render đủ + badge TTS trung thực | QA `0 issues`, `pytest` PASS, Chrome `390×844` PASS | **Chưa đẩy (giữ nguyên baseline Part 18)** |
| **39 cấp độ còn lại (7 ngôn ngữ)** | Giữ nguyên (không sao chép từ A1–A2) | Bảo toàn 100% (`100` bài học, `434` bài tập) | Hoạt động bình thường | Tương thích ngược 100% | Regression `pytest` PASS (`111/111`) | Không đổi |
| **Audio phòng thu / Neural TTS** | Không thuộc phạm vi Part 19 | `audio_status: "tts_only"` | Trả rõ `audio_status: "tts_only"` | Hiển thị badge cảnh báo TTS + Transcript | Đã kiểm chứng trên API & Mobile UI | Không đổi |

### Tổng hợp biến động cơ sở dữ liệu Local (`bearlingo`)

| Chỉ số | Trước Part 19 (Baseline Part 18.1) | Sau Part 19 (Local & Test DB) | Thay đổi |
|---|---:|---:|---:|
| Ngôn ngữ (`languages`) | 7 | 7 | 0 (giữ nguyên 7 ngôn ngữ) |
| Cấp độ (`proficiency_levels`) | 41 | 41 | 0 (giữ nguyên 41 cấp độ) |
| Giáo trình (`curricula`) | 41 | 41 | 0 |
| Chương (`curriculum_modules`) | 92 | **99** | +7 (A1: +3, A2: +4) |
| Unit (`curriculum_units`) | 93 | **110** | +17 (A1: +8, A2: +9) |
| Bài học (`curriculum_lessons`) | 105 | **200** | **+95** (5 bài legacy được nâng cấp in-place giữ nguyên ID) |
| Bài tập chấm điểm (`curriculum_exercises`) | 457 | **861** | **+404** (A1: 211, A2: 216, 39 cấp còn lại: 434) |
| Cấp độ đạt chuẩn `COMPLETE` | 0 / 41 | **2 / 41** (EN A1, EN A2) | +2 |
| Cấp độ mức `PARTIAL` | 1 / 41 (EN B1) | **1 / 41** (EN B1) | 0 |
| Cấp độ mức `INSUFFICIENT` | 40 / 41 | **38 / 41** | -2 |

---

## B. Full 41-Level Curriculum Audit (7 Ngôn ngữ × 41 Cấp độ)

### 1. Bảng đối chiếu 4 trạng thái (Docs ↔ Database ↔ API ↔ Frontend) trước Part 19
- **Docs (`docs/curriculum/lesson-plans/`):** Có 10 file giáo án Markdown cho EN A1 (20 bài dự kiến) và EN A2 (20 bài dự kiến) nhưng trước Part 19 **chưa từng được đồng bộ vào PostgreSQL**.
- **Database trước Part 19:** EN A1 chỉ có 4 bài học / 11 bài tập (nhiều Unit thiếu hẳn Reading/Listening/Writing); EN A2 chỉ có 1 bài học / 3 bài tập và **0** hoạt động Reading/Listening/Speaking/Writing; **0/105** bài học có đầy đủ 6 khung sư phạm (`introduction`, `learning_objectives`, `guided_practice`, `independent_practice`, `summary`, `knowledge_connection`).
- **API trước Part 19:** Endpoint `GET /api/v1/curriculum/lessons/{id}` trả `content` JSONB nhưng thiếu object `navigation` (bài trước, bài sau, chỉ số bài, nút kiểm tra cuối Unit).
- **Frontend trước Part 19:** `Curricula.tsx` chỉ render tập trường tối giản (`passage`, `audio_text`, `script`), chưa hỗ trợ collocations, ngữ cảnh, lỗi thường gặp của từ vựng, cấu trúc `(+)/(-)/(?)` của ngữ pháp, bản dịch song ngữ transcript, thực hành có hướng dẫn/tự thực hành, tóm tắt, kết nối kiến thức, hay thanh điều hướng giữa 50 bài học.

### 2. Bảng kiểm toán chi tiết toàn bộ 41 cấp độ (Số liệu thực tế từ Local DB sau Part 19)

> **Chú thích cột:** `C`=Curricula, `M`=Modules, `U`=Units, `L`=Lessons, `V`=Vocab items, `G`=Grammar topics, `R`=Reading, `Li`=Listening, `S`=Speaking, `W`=Writing, `LEx`=Lesson Exercises, `UA`=Unit Assessment, `MA`=Module Assessment, `FA`=Final Assessment.

| # | Ngôn ngữ | Cấp độ | Hệ quy chiếu | C | M | U | L | V | G | R | Li | S | W | LEx | UA | MA | FA | Trạng thái sau Part 19 |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | English (`en`) | **A1** | CEFR | 1 | 5 | 10 | **50** | 53 | 10 | 10 | 10 | 10 | 10 | 151 | 30 | 20 | 10 | **`COMPLETE`** *(trước: INSUFFICIENT, 4L)* |
| 2 | English (`en`) | **A2** | CEFR | 1 | 5 | 10 | **50** | 50 | 10 | 10 | 10 | 10 | 10 | 150 | 36 | 20 | 10 | **`COMPLETE`** *(trước: INSUFFICIENT, 1L)* |
| 3 | English (`en`) | B1 | CEFR | 1 | 5 | 6 | 10 | 22 | 8 | 1 | 2 | 1 | 1 | 29 | 1 | 6 | 4 | `PARTIAL` |
| 4 | English (`en`) | B2 | CEFR | 1 | 3 | 3 | 5 | 8 | 4 | 1 | 0 | 0 | 2 | 14 | 1 | 4 | 4 | `INSUFFICIENT` |
| 5 | English (`en`) | C1 | CEFR | 1 | 3 | 3 | 4 | 6 | 3 | 1 | 0 | 0 | 0 | 11 | 1 | 3 | 3 | `INSUFFICIENT` |
| 6 | English (`en`) | C2 | CEFR | 1 | 2 | 2 | 3 | 4 | 2 | 0 | 0 | 0 | 1 | 8 | 1 | 1 | 3 | `INSUFFICIENT` |
| 7 | Chinese (`zh`) | HSK 1 | HSK 2.0 | 1 | 2 | 2 | 3 | 11 | 3 | 0 | 0 | 0 | 0 | 9 | 1 | 1 | 2 | `INSUFFICIENT` |
| 8 | Chinese (`zh`) | HSK 2 | HSK 2.0 | 1 | 3 | 3 | 4 | 9 | 3 | 1 | 2 | 1 | 1 | 11 | 1 | 1 | 2 | `INSUFFICIENT` |
| 9 | Chinese (`zh`) | HSK 3 | HSK 2.0 | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 10 | Chinese (`zh`) | HSK 4 | HSK 2.0 | 1 | 2 | 2 | 2 | 5 | 1 | 2 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 11 | Chinese (`zh`) | HSK 5 | HSK 2.0 | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 12 | Chinese (`zh`) | HSK 6 | HSK 2.0 | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 13 | Japanese (`ja`) | N5 | JLPT | 1 | 2 | 2 | 2 | 7 | 2 | 0 | 0 | 0 | 0 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 14 | Japanese (`ja`) | N4 | JLPT | 1 | 3 | 3 | 3 | 7 | 2 | 1 | 2 | 1 | 1 | 8 | 1 | 1 | 2 | `INSUFFICIENT` |
| 15 | Japanese (`ja`) | N3 | JLPT | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 16 | Japanese (`ja`) | N2 | JLPT | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 17 | Japanese (`ja`) | N1 | JLPT | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 18 | Korean (`ko`) | TOPIK 1 | TOPIK | 1 | 2 | 2 | 2 | 7 | 2 | 0 | 0 | 0 | 0 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 19 | Korean (`ko`) | TOPIK 2 | TOPIK | 1 | 3 | 3 | 3 | 7 | 2 | 1 | 2 | 1 | 1 | 8 | 1 | 1 | 2 | `INSUFFICIENT` |
| 20 | Korean (`ko`) | TOPIK 3 | TOPIK | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 21 | Korean (`ko`) | TOPIK 4 | TOPIK | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 22 | Korean (`ko`) | TOPIK 5 | TOPIK | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 23 | Korean (`ko`) | TOPIK 6 | TOPIK | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 24 | French (`fr`) | A1 | CEFR (DELF/DALF) | 1 | 2 | 2 | 2 | 5 | 2 | 0 | 0 | 0 | 0 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 25 | French (`fr`) | A2 | CEFR (DELF/DALF) | 1 | 3 | 3 | 3 | 7 | 2 | 1 | 2 | 1 | 1 | 8 | 1 | 1 | 2 | `INSUFFICIENT` |
| 26 | French (`fr`) | B1 | CEFR (DELF/DALF) | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 27 | French (`fr`) | B2 | CEFR (DELF/DALF) | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 28 | French (`fr`) | C1 | CEFR (DELF/DALF) | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 29 | French (`fr`) | C2 | CEFR (DELF/DALF) | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 30 | German (`de`) | A1 | CEFR (Goethe) | 1 | 2 | 2 | 2 | 5 | 2 | 0 | 0 | 0 | 0 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 31 | German (`de`) | A2 | CEFR (Goethe) | 1 | 3 | 3 | 3 | 7 | 2 | 1 | 2 | 1 | 1 | 8 | 1 | 1 | 2 | `INSUFFICIENT` |
| 32 | German (`de`) | B1 | CEFR (Goethe) | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 33 | German (`de`) | B2 | CEFR (Goethe) | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 34 | German (`de`) | C1 | CEFR (Goethe) | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 35 | German (`de`) | C2 | CEFR (Goethe) | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 36 | Spanish (`es`) | A1 | CEFR (DELE) | 1 | 2 | 2 | 2 | 5 | 2 | 0 | 0 | 0 | 0 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 37 | Spanish (`es`) | A2 | CEFR (DELE) | 1 | 3 | 3 | 3 | 7 | 2 | 1 | 2 | 1 | 1 | 8 | 1 | 1 | 2 | `INSUFFICIENT` |
| 38 | Spanish (`es`) | B1 | CEFR (DELE) | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 39 | Spanish (`es`) | B2 | CEFR (DELE) | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 40 | Spanish (`es`) | C1 | CEFR (DELE) | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |
| 41 | Spanish (`es`) | C2 | CEFR (DELE) | 1 | 2 | 2 | 2 | 5 | 2 | 1 | 1 | 1 | 1 | 5 | 1 | 1 | 2 | `INSUFFICIENT` |

---

## C. English A1 Master Curriculum (`en-a1-foundations`)

- **Tổng quan:** 5 Modules · 10 Units · **50 bài học hoàn chỉnh** · **211 bài tập chấm điểm** (151 Lesson Exercises + 30 Unit Assessment + 20 Module Assessment + 10 Final Assessment) · ~35 giờ học.
- **Bảo toàn dữ liệu cũ:** Giữ nguyên ID & slug của cả 4 bài legacy (`en-a1-greetings-to-be` ở Unit 1, `en-a1-daily-routine-present-simple` ở Unit 5, `en-a1-listening-coffee-shop` ở Unit 6, `en-a1-reading-weekend` ở Unit 10).
- **Cấu trúc sư phạm chuẩn hóa trên 100% bài học (50/50):** Mỗi Unit gồm đúng 5 bài nối tiếp theo tiến trình sư phạm *Từ vựng (IPA, collocations, context, common_mistake) → Ngữ pháp (`(+)/(-)/(?)`, comparison, common_mistakes) → Đọc hiểu (text, translation, key_vocabulary, strategy) → Nghe & Nói (`audio_status: "tts_only"`, transcript, dialogue, prompts) → Viết & Tổng hợp (rubric, sample_answer)*; 100% bài có `learning_objectives`, `introduction`, `guided_practice`, `independent_practice`, `summary`, `knowledge_connection`.

| Module | Units | Chủ đề & Ngữ pháp cốt lõi | Bài học | Kiểm tra |
|---|---|---|---:|---:|
| **Chương 1** | Unit 1–2 | Bảng chữ cái, Lời chào, Động từ To Be (`am/is/are`), Quốc gia – Quốc tịch, Nghề nghiệp, Tính từ sở hữu, Wh-questions | 10 | 6 UA + 4 MA |
| **Chương 2** | Unit 3–4 | Số đếm, Giờ giấc, Ngày tháng, Giới từ `in/on/at`, Gia đình, `have/has`, Sở hữu cách `'s` | 10 | 6 UA + 4 MA |
| **Chương 3** | Unit 5–6 | Thói quen hằng ngày, Present Simple, Trạng từ tần suất, Đồ ăn – Đồ uống, Đếm được/Không đếm được, `some/any`, Gọi món (`I'd like`) | 10 | 6 UA + 4 MA |
| **Chương 4** | Unit 7–8 | Nhà cửa & Đồ đạc, `There is/are`, Giới từ vị trí, Địa điểm công cộng, Câu mệnh lệnh hỏi – chỉ đường | 10 | 6 UA + 4 MA |
| **Chương 5** | Unit 9–10 | Quần áo & Mua sắm, `this/that/these/those`, Present Continuous, Sở thích cuối tuần, `can/can't`, Tổng kết CEFR A1 | 10 | 6 UA + 4 MA + **10 FA** |

---

## D. English A2 Master Curriculum (`en-a2-everyday-past-travel`)

- **Tổng quan:** 5 Modules · 10 Units · **50 bài học hoàn chỉnh** · **216 bài tập chấm điểm** (150 Lesson Exercises + 36 Unit Assessment + 20 Module Assessment + 10 Final Assessment) · ~40 giờ học.
- **Bảo toàn dữ liệu cũ:** Giữ nguyên ID & slug của bài legacy `en-a2-past-simple-travel` trong Unit 2.
- **Bước nhảy năng lực A1 → A2 rõ ràng:** Chuyển từ câu đơn hiện tại sang kể chuyện quá khứ có bối cảnh (Past Simple + Past Continuous), diễn đạt trải nghiệm kéo dài tới hiện tại (Present Perfect), so sánh & đánh giá tiêu dùng, lời khuyên/nghĩa vụ sức khỏe, mệnh đề quan hệ xác định, cấu trúc động từ kép (`V-ing` vs. `to V`), 3 sắc thái tương lai + Điều kiện loại 1, và trình bày quan điểm kèm liên từ lập luận (`because/so/although/however`) dài 90–110 từ chuẩn đầu ra A2 sẵn sàng lên B1.

| Module | Units | Chủ đề & Ngữ pháp cốt lõi | Bài học | Kiểm tra |
|---|---|---|---:|---:|
| **Chương 1** | Unit 1–2 | Cột mốc cuộc đời, Tính từ `-ed/-ing`, Past Simple & Past Continuous (`when/while`), Du lịch, Sân bay, Khách sạn | 10 | 6 UA + 4 MA |
| **Chương 2** | Unit 3–4 | Ẩm thực & Nấu ăn, Lượng từ (`much/many/a few/a little/a lot of`), Mua sắm & Đổi trả, So sánh hơn/nhất, `too / enough` | 10 | 6 UA + 4 MA |
| **Chương 3** | Unit 5–6 | Triệu chứng sức khỏe & Khám bác sĩ, `should/shouldn't` vs. `have to/don't have to`, Học tập & Công sở, Present Perfect (`ever/never/already/yet/since/for`) vs. Past Simple | 10 | 8 UA + 4 MA |
| **Chương 4** | Unit 7–8 | Giao thông đô thị & Ngoại ô, Mệnh đề quan hệ (`who/which/that/where`), Giải trí – Phim ảnh – Lời mời lịch sự, Gerunds & Infinitives (`V-ing` vs. `to V`) | 10 | 8 UA + 4 MA |
| **Chương 5** | Unit 9–10 | Mục tiêu & Kế hoạch dự phòng, 3 dạng Tương lai (`be going to` / Present Continuous / `will`), First Conditional, Nêu quan điểm & Liên từ (`because/so/although/however`), Tổng kết A2 | 10 | 8 UA + 4 MA + **10 FA** |

---

## E. Technical Implementation & Modified Files

### 1. Files tạo mới
- `backend/app/services/curriculum_packs/part19_en_master/en_a1_part1.py` — English A1 Modules 1–2 (20 bài học) & helper constructors (`_mcq`, `_fill`, `_order`, `_tf`, `_match`).
- `backend/app/services/curriculum_packs/part19_en_master/en_a1_part2.py` — English A1 Modules 3–4 (20 bài học).
- `backend/app/services/curriculum_packs/part19_en_master/en_a1_part3.py` — English A1 Module 5 (10 bài học) + `EN_A1_FINAL_ASSESSMENT` (10 câu).
- `backend/app/services/curriculum_packs/part19_en_master/en_a2_part1.py` — English A2 Modules 1–2 (20 bài học).
- `backend/app/services/curriculum_packs/part19_en_master/en_a2_part2.py` — English A2 Modules 3–4 (20 bài học).
- `backend/app/services/curriculum_packs/part19_en_master/en_a2_part3.py` — English A2 Module 5 (10 bài học) + `EN_A2_FINAL_ASSESSMENT` (10 câu).
- `backend/app/services/curriculum_packs/part19_en_master/__init__.py` — Xuất `PART19_EN_MASTER_CURRICULA`.
- `backend/tests/test_part19_en_master_curriculum.py` — Bộ test QA & hồi quy chuyên biệt cho Part 19.
- `PART_19_MASTER_REPORT.md` — Báo cáo tổng hợp duy nhất của Part 19.

### 2. Files đã nâng cấp (Backward-compatible 100%)
- `backend/app/services/curriculum_seed.py`: Bổ sung `_upsert_scoped_exercises()` và `sync_part19_en_master_curricula()` chạy trong transaction advisory lock `pg_advisory_xact_lock(814002)` của `ensure_curriculum_seeded()`, giữ nguyên toàn bộ Module/Unit/Legacy Lesson IDs và tiến độ người học; cập nhật ngưỡng `seed_if_empty` lên `lesson_count < 200`.
- `backend/app/api/curriculum.py`: Bổ sung trường additive `navigation` (`prev_lesson`, `next_lesson`, `lesson_index`, `total_lessons_in_curriculum`, `unit_id`, `unit_assessment_count`, `is_last_in_unit`) trong `GET /api/v1/curriculum/lessons/{lesson_id}`.
- `backend/app/services/content_validator.py`: Bổ sung `validate_master_curriculum()` kiểm tra độ sâu sư phạm, độ phủ 4 kỹ năng mỗi Unit, phát hiện placeholder đệ quy, chống trùng lặp slug/prompt, và bắt buộc khai báo trung thực `audio_status == "tts_only"` trên mọi bài Listening.
- `frontend/src/types/curriculum.ts` & `frontend/src/pages/Curricula.tsx`: Nâng cấp `CurriculumDetailPage` (thu gọn/mở chương, bộ lọc kỹ năng cho giáo trình 50 bài) và `LessonDetailPage` (hiển thị đầy đủ dẫn nhập, mục tiêu, Flashcard từ vựng mở rộng + nút Mở/Úp tất cả, ngữ pháp `(+)/(-)/(?)` & so sánh, đọc hiểu + từ vựng bài đọc + chiến lược + bản dịch, nghe hiểu + badge TTS trung thực + transcript song ngữ, luyện nói + phát hội thoại TTS, luyện viết + đếm từ trực tiếp + bố cục + bài mẫu song ngữ, thực hành có hướng dẫn & tự vận dụng, tóm tắt, kết nối kiến thức, và thanh điều hướng `← Bài trước` / `Kiểm tra Unit` / `Bài tiếp theo →`).
- `backend/tests/test_curriculum_part15.py` & `backend/tests/test_part18_2_release_hardening.py`: Cập nhật kỳ vọng số lượng bài học/bài tập mới của Part 19 (`200` bài học, `861` bài tập, chương 1 có 4 câu kiểm tra) mà không bỏ qua hay làm yếu bất kỳ kiểm tra chức năng/bảo mật nào.

---

## F. Content QA, Automated Testing & Real Browser Verification

### 1. Các lỗi thực tế phát hiện trong quá trình QA & đã sửa triệt để
1. **`_match` helper mismatch:** Ban đầu truyền `list[tuple]` thay vì `dict` ở 5 bài A2 → đã sửa về `dict` và kiểm định nhập liệu 0 lỗi.
2. **4 prompt bài tập trùng lặp trên toàn hệ thống 860 bài tập** (bị bắt bởi `test_part16_automated_content_validation_and_zero_duplicates`) → đã viết lại chi tiết từng prompt theo chủ điểm ngữ pháp để 100% trong **861** bài tập có prompt duy nhất.
3. **Lỗi grading phân biệt hoa/thường ở Bài 1.5 (`en-a1-u1-l5-writing-intro-card`)** (bị bắt bởi `test_part17_exhaustive_grading_accuracy_on_all_exercises`): do bộ chấm điểm chuẩn hóa `.lower()`, các phương án nhiễu chỉ khác chữ hoa/thường bị chấm đúng nhầm → đã viết lại phương án nhiễu kiểm tra lỗi ngữ pháp To Be rõ ràng; toàn bộ **861/861** bài tập qua kiểm thử chấm đúng/sai tuyệt đối.
4. **Chuẩn hóa payload `true_false` & `fill_blank`:** Xóa `options` thừa trong `_tf` để giao diện không render trùng nút trắc nghiệm, và bổ sung `value` song song `accepted` trong `_fill` để tương thích 100% với luồng cũ và mới.
5. **Tương thích hai biến thể schema trên UI:** Mở rộng `Curricula.tsx` hỗ trợ cả `text`/`passage`, `transcript`/`audio_text`/`script`, `key_expressions`/`key_phrases`, `scenario`/`situation`, `structure_guide`/`structure` và mảng `affirmative`/`negative`/`question`.

### 2. Bằng chứng thực thi kiểm thử

| Hạng mục kiểm thử | Lệnh / Công cụ thực thi | Kết quả thực tế |
|---|---|---|
| **Content QA Validator (Part 19)** | `validate_master_curriculum()` trên local & test DB | **PASS** — `en-a1-foundations`: `0 issues` (5M/10U/50L/211Ex); `en-a2-everyday-past-travel`: `0 issues` (5M/10U/50L/216Ex) |
| **Seed Idempotency & Progress Preservation** | `ensure_curriculum_seeded()` chạy lặp & đồng thời 6 luồng + kiểm tra 5 legacy IDs | **PASS** — Chạy lại lần 2 tạo `0` bản ghi mới; 100% tiến độ người học trên bài legacy được giữ nguyên |
| **Full Backend Regression Suite (Parts 1–19)** | `pytest -q` trên `bear_test` | **PASS — 111 passed, 0 failed, 0 errors** (2m 01s) |
| **Frontend TypeScript & Production Build** | `npm run typecheck && npm run build` | **PASS** — `tsc --noEmit` 0 lỗi; `vite build` thành công trong `1.70s` |
| **Live Headless Chrome E2E (Desktop `1440×900` & Mobile `390×844`)** | Chrome CDP chạy trực tiếp trên local uvicorn + Vite (`verify_part19_ui.mjs`) | **PASS 4/4 màn hình** (`/curricula`, `/curricula/en-a1-foundations`, A1 Lesson 1 Desktop, A2 Unit 5 Lesson 4 Listening Mobile `390×844`): `overflow: false`, `scrollW === innerW`, `failedRequests: []` |

### 3. Skills đã kiểm tra & sử dụng thực tế
- **Đã đọc và áp dụng thực tế:** `using-superpowers`, `curriculum-design` (Backward Design & vertical progression A1→A2), `instructional-design` (mục tiêu Bloom, phân mảnh nhận thức, thực hành dẫn dắt/tự lập), `assessment-design` (phương án nhiễu hợp lý & phản hồi có tính dạy học), `frontend-design`, `design-taste-frontend`, `taste-copywriting`, `testing`.
- **Báo cáo trung thực về Skill không có:** `document_deliverables` **không tồn tại** trong danh sách Skills được cài đặt; phần tổ chức tài liệu báo cáo do Agent trực tiếp đảm nhiệm theo đúng chuẩn cấu trúc yêu cầu.

---

## G. Honest Limitations & Production Status

1. **Âm thanh luyện nghe (`tts_only`):** Toàn bộ 20 bài Listening mới ở English A1 & A2 sử dụng giọng đọc Web Speech TTS của trình duyệt kèm transcript song ngữ đầy đủ, được gắn nhãn minh bạch `audio_status: "tts_only"` trên cả DB, API và UI (không ngụy tạo audio phòng thu).
2. **39 cấp độ còn lại chưa mở rộng nội dung:** Theo đúng phạm vi Part 19, 39 cấp độ còn lại (1 `PARTIAL` là EN B1, 38 `INSUFFICIENT` thuộc EN B2–C2, ZH HSK 1–6, JA N5–N1, KO TOPIK 1–6, FR/DE/ES A1–C2) được kiểm toán và giữ nguyên vẹn, tuyệt đối không sao chép nội dung từ A1–A2.
3. **Trạng thái Production:** Chưa chạy seed trên Neon Production, chưa deploy Vercel và chưa commit/push GitHub. Khi người dùng phê duyệt release, chỉ cần: (1) commit & push lên `origin/master`, (2) sao lưu Neon Production rồi chạy idempotent `ensure_curriculum_seeded()` (không cần chạy Alembic migration mới vì schema `i7d1a53b0f64` đã tương thích), (3) deploy Vercel và smoke-test Production.

---

## H. Roadmap Đề xuất cho 39 Cấp độ Còn lại (Part 20+)

1. **Part 20 — English B1–B2 Master Curricula:** Nâng cấp EN B1 (từ 10 → 40–50 bài) và EN B2 (từ 5 → 40–50 bài) theo cùng chuẩn khung sư phạm Part 19, tập trung tranh luận, viết luận ngắn, đọc hiểu báo chí và giao tiếp công sở.
2. **Part 21 — English C1–C2 & Audio Upgrade:** Hoàn thiện EN C1–C2 chuyên sâu học thuật/tu từ và triển khai pipeline tạo/lưu trữ audio chất lượng cao (Neural TTS / CDN) thay thế dần `tts_only`.
3. **Part 22 — Asian Languages Foundation (ZH HSK 1–2, JA N5–N4, KO TOPIK 1–2):** Phát triển giáo trình sơ cấp đúng đặc thù chữ viết (Pinyin + Hán tự HSK 2.0, Hiragana/Katakana/Kanji JLPT, Hangul + Patchim TOPIK), không ép theo mẫu tiếng Anh.
4. **Part 23 — European Languages Foundation (FR/DE/ES A1–A2) & Intermediate/Advanced Expansion:** Mở rộng nhóm ngôn ngữ châu Âu chuẩn DELF/Goethe/DELE rồi hoàn thiện dần trung–cao cấp cho toàn bộ 7 ngôn ngữ.

---

## I. Final Conclusion

- **Kết luận nghiệm thu Part 19:** **PASS (Đã kiểm định toàn diện trên Local DB, Test DB, API, Frontend Build và Chrome Headless Desktop/Mobile; sẵn sàng cho người dùng review trước khi quyết định commit/release).**
- Mọi nguyên tắc an toàn đã được tuân thủ nghiêm ngặt: dữ liệu Production nguyên vẹn, 0 migration phá hủy, 0 bài tập trùng lặp, 0 lỗi kiểm thử trên 111/111 test backend và 4/4 kiểm thử giao diện thực tế.
