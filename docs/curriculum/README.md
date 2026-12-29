# BEARLINGO – Official Curriculum Architecture & Authoring Governance

Thư mục `docs/curriculum/` là **Nguồn chân lý sư phạm (Pedagogical Source of Truth)** cho toàn bộ 7 ngôn ngữ và 41 cấp độ của BEARLINGO, tách biệt rõ ràng giữa:
1. **Chuẩn năng lực chính thức** (từ cơ quan khảo thí & tổ chức giáo dục công nhận quốc tế).
2. **Tài liệu tham khảo biên soạn** (chỉ dùng để đối chiếu khung mục tiêu, không sao chép nguyên văn).
3. **Nội dung tự biên soạn của BEARLINGO** (câu ví dụ, hội thoại, đoạn đọc/nghe, bài tập gốc thuộc quyền sở hữu của dự án).

## Cấu trúc thư mục
```text
docs/curriculum/
├── README.md                    # Quy trình biên soạn & tiêu chuẩn bản quyền
├── source-references/           # Danh mục nguồn chính thức riêng từng ngôn ngữ (7 file)
├── curriculum-maps/             # Bản đồ chương trình 7 ngôn ngữ × 41 cấp độ (7 file)
├── lesson-plans/                # Giáo án chuẩn hóa theo cấp độ (từ Curriculum Map)
├── assessments/                 # Ma trận đánh giá Unit, Module và Final Assessment
└── quality-reports/             # Báo cáo kiểm định chất lượng & tương thích DB
```

## Quy trình biên soạn 5 bước bắt buộc
1. **Bước 1 – Xác minh nguồn (`source-references/`)**: Chỉ sử dụng chuẩn năng lực từ cơ quan khảo thí chính thức (CEFR/CoE, CTI HSK 2.0, Japan Foundation/JEES JLPT, NIIED TOPIK, France Éducation international DELF/DALF, Goethe-Institut, Instituto Cervantes PCIC/DELE). Ghi rõ URL, tên tài liệu, đơn vị phát hành, phiên bản và ngày truy cập.
2. **Bước 2 – Lập Bản đồ chương trình (`curriculum-maps/`)**: Xây dựng lộ trình riêng cho từng ngôn ngữ (không ép 7 ngôn ngữ dùng chung 1 khung kiến thức) gồm Mục tiêu đầu ra, Từ vựng/Ngữ pháp cốt lõi, Chủ đề giao tiếp, 4 kỹ năng (Nghe/Nói/Đọc/Viết) và cấu trúc Module → Unit → Lesson.
3. **Bước 3 – Kiểm định Bản đồ & Tương thích DB (`quality-reports/`)**: Đối chiếu cấu trúc `languages → proficiency_levels → curricula → curriculum_modules → curriculum_units → curriculum_lessons → curriculum_exercises` trong PostgreSQL, đảm bảo không phá vỡ dữ liệu tiến độ người dùng hiện có.
4. **Bước 4 – Biên soạn Giáo án & Đánh giá (`lesson-plans/`, `assessments/`)**: Chỉ biên soạn sau khi Curriculum Map đạt kiểm định; mỗi bài phải phục vụ trực tiếp mục tiêu đầu ra, có đáp án + giải thích tiếng Việt tự nhiên.
5. **Bước 5 – Kiểm duyệt 2 lớp**:
   - *Lớp 1 (Tự động)*: `backend/app/services/content_validator.py` kiểm tra placeholder, đáp án hợp lệ, giải thích, chống trùng lặp.
   - *Lớp 2 (Chuyên gia bản ngữ / Giảng viên)*: Đánh dấu rõ nội dung nào đã xác minh với chuẩn khảo thí và nội dung nào cần chuyên gia bản ngữ kiểm duyệt sắc thái văn phong (đặc biệt các cấp B2–C2, HSK 5–6, JLPT N2–N1, TOPIK 5–6).
