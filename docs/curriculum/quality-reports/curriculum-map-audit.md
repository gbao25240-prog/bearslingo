# Curriculum Map Quality & Database Compatibility Audit

- **Ngày kiểm định**: `2026-12-29`
- **Phạm vi**: 7 danh mục nguồn (`source-references/`), 7 bản đồ chương trình (`curriculum-maps/`), đối chiếu trực tiếp với schema PostgreSQL hiện tại (`h6c0f42a9e53`).

---

## 1. Kiểm tra tính đầy đủ & hợp lý của 7 Bản đồ chương trình
| Tiêu chí kiểm định | Trạng thái | Bằng chứng đối chiếu |
| --- | :---: | --- |
| Đủ 7 ngôn ngữ & 41 cấp độ theo đúng khung riêng | **PASS** | EN CEFR (6), ZH HSK 2.0 (6), JA JLPT (5), KO TOPIK (6), FR CEFR/DELF-DALF (6), DE CEFR/Goethe (6), ES CEFR/PCIC-DELE (6) = 41/41. |
| Không trộn hệ thống đánh giá (đặc biệt HSK 2.0 vs 3.0) | **PASS** | `chinese.md` và `chinese-map.md` khóa cứng HSK 2.0 (6 cấp, 150 → 5.000 từ tích lũy). |
| Không ép 7 ngôn ngữ dùng chung 1 danh sách ngữ pháp/từ vựng | **PASS** | Mỗi ngôn ngữ tập trung đúng cấu trúc đặc thù (ZH: 比/把/被/既然; JA: て/ようにする/敬語/ざるを得ない; KO: patchim/니까/반면/마련이다; FR: Passé composé/Imparfait/Subjonctif/Synthèse; DE: Satzklammer/Nebensatz/Nominalstil/Konjunktiv I; ES: Indefinido vs Imperfecto/Subjuntivo/PCIC). |
| Độ khó tăng dần rõ rệt (Sơ cấp → Trung cấp → Cao cấp) | **PASS** | Sơ cấp: giao tiếp sinh tồn; Trung cấp: kể chuyện/công việc/ý kiến; Cao cấp: học thuật/báo chí/phản biện/tu từ. |
| Tương thích 100% với PostgreSQL hiện có (`h6c0f42a9e53`) | **PASS** | Khớp hoàn toàn các bảng `languages`, `proficiency_levels`, `curricula`, `curriculum_modules`, `curriculum_units`, `curriculum_lessons`, `curriculum_exercises`; **0 thay đổi phá hủy, 0 xóa tiến độ người học**. |
| Không sao chép giáo trình có bản quyền | **PASS** | Toàn bộ ví dụ, hội thoại, đoạn đọc/nghe và bài tập là nội dung tự biên soạn của BEARLINGO; chuẩn khảo thí chỉ dùng để tham chiếu mục tiêu đầu ra. |

---

## 2. Phân định rõ: Nội dung Đã Xác Minh vs Cần Chuyên Gia Kiểm Duyệt

### A. Đã được xác minh kỹ thuật & chuẩn khảo thí (`VERIFIED`)
1. **Nguồn cơ quan khảo thí & URL chính thức** của cả 7 ngôn ngữ (Council of Europe, Cambridge English, CTI/CLEC `chinesetest.cn`, Japan Foundation/JEES `jlpt.jp`, NIIED `topik.go.kr`, France Éducation international, Goethe-Institut, Instituto Cervantes PCIC) — đã truy cập xác minh ngày `2026-12-29`.
2. **Tính nhất quán cấu trúc dữ liệu & đáp án**: Toàn bộ 41 giáo trình lõi, 44 bài học và 178 bài tập hiện có trong DB đã pass 100% kiểm định tự động (`content_validator.py`: 0 lỗi, 0 placeholder, 0 trùng lặp slug/prompt) và 87/87 pytest.

### B. Cần Chuyên gia Ngôn ngữ / Giảng viên Bản ngữ Kiểm duyệt (`NEEDS SME REVIEW`)
1. **Sắc thái tự nhiên & văn phong học thuật bậc cao**: Các bài đọc, lời thoại và bài mẫu viết ở bậc **C1–C2** (EN/FR/DE/ES), **HSK 5–6** (ZH), **JLPT N2–N1** (JA) và **TOPIK 5–6** (KO) cần chuyên gia bản ngữ kiểm duyệt thêm về tính tự nhiên của câu ví dụ và độ tinh tế của các phương án nhiễu (distractors).
2. **Mở rộng chiều sâu nhiều chương (Module 2–6)**: Trước khi nhân rộng thêm chương mới cho từng cấp độ, mỗi chương mới phải đi qua quy trình `draft → review → content_validator → SME review → published`.
3. **Ngữ âm / Audio thực tế**: Hiện dùng Web Speech API của trình duyệt; nếu hướng tới phát âm chuẩn khảo thí (đặc biệt thanh điệu tiếng Trung, cao độ pitch-accent tiếng Nhật, nối âm tiếng Pháp), cần thu âm giọng bản ngữ hợp pháp hoặc TTS chuyên dụng ở giai đoạn sau.
