"""Part 20 English B1 & B2 Master Curricula package.

Exports `PART20_EN_B1_B2_MASTER_CURRICULA` keyed by canonical curriculum slug:
- `en-b1-work-opinions`: 5 Modules, 10 Units, 50 full lessons, 10 Unit Assessments,
  5 Module Assessments, 12 Final Assessment questions (222 graded exercises).
- `en-b2-argumentation`: 5 Modules, 10 Units, 50 full lessons, 10 Unit Assessments,
  5 Module Assessments, 12 Final Assessment questions (222 graded exercises).

All 10 legacy B1 lesson slugs and all 5 legacy B2 lesson slugs are preserved inside
their natural pedagogical units so existing user progress, enrollments, and submissions
remain 100% intact across upgrades and re-seeds.
"""

from __future__ import annotations

from app.services.curriculum_packs.part20_en_b1_b2.en_b1_part1 import EN_B1_MODULES_1_2
from app.services.curriculum_packs.part20_en_b1_b2.en_b1_part2 import EN_B1_MODULES_3_4
from app.services.curriculum_packs.part20_en_b1_b2.en_b1_part3 import (
    EN_B1_FINAL_ASSESSMENT,
    EN_B1_MODULE_5,
)
from app.services.curriculum_packs.part20_en_b1_b2.en_b2_part1 import EN_B2_MODULES_1_2
from app.services.curriculum_packs.part20_en_b1_b2.en_b2_part2 import EN_B2_MODULES_3_4
from app.services.curriculum_packs.part20_en_b1_b2.en_b2_part3 import (
    EN_B2_FINAL_ASSESSMENT,
    EN_B2_MODULE_5,
)

PART20_EN_B1_B2_MASTER_CURRICULA: dict[str, dict] = {
    "en-b1-work-opinions": {
        "title": "English B1: Giao tiếp Độc lập, Công việc & Nêu Quan điểm (Giáo trình Chuẩn 10 Unit)",
        "description": (
            "Giáo trình mẫu tiếng Anh CEFR B1 hoàn chỉnh gồm 5 Chương, 10 Unit và 50 bài học chuyên sâu "
            "nâng cấp trực tiếp từ A2: Present Perfect vs. Past Simple & Continuous, giao tiếp công sở – email – lịch họp, "
            "câu tường thuật (Reported Speech), mệnh đề quan hệ (defining & non-defining), câu bị động (Passive Voice), "
            "động từ khuyết thiếu suy luận (must/might/can't), điều kiện loại 1 & 2, so sánh nâng cao và trình bày quan điểm "
            "độc lập bằng đủ 4 kỹ năng Nghe (Web Speech TTS minh bạch) – Nói – Đọc – Viết."
        ),
        "learning_goals": [
            "Sử dụng chính xác Present Perfect (Simple & Continuous) vs. Past Simple để trình bày kinh nghiệm, dự án và thành tựu công việc.",
            "Xử lý thành thạo tình huống độc lập bậc B1: email & điều phối lịch công sở, tường thuật thông tin (Reported Speech), miêu tả sự việc bằng Relative Clauses và Passive Voice.",
            "Suy luận logic hiện tại (must/might/can't be), lập kế hoạch và giả định bằng First & Second Conditional, và trình bày – bảo vệ quan điểm cá nhân mạch lạc.",
            "Hoàn thành 10 bài kiểm tra Unit, 5 bài kiểm tra Chương và đạt >= 70% bài Tổng kết CEFR B1 (12 câu đa kỹ năng).",
        ],
        "estimated_hours": 48,
        "prerequisites": "Hoàn thành English A2 hoặc có nền tảng giao tiếp đời sống vững chắc (tương đương ~1.200–1.500 từ vựng A1–A2).",
        "modules": [
            *EN_B1_MODULES_1_2,
            *EN_B1_MODULES_3_4,
            *EN_B1_MODULE_5,
        ],
        "final_assessment": EN_B1_FINAL_ASSESSMENT,
    },
    "en-b2-argumentation": {
        "title": "English B2: Lập luận Chuyên sâu, Giao tiếp Học thuật & Lãnh đạo (Giáo trình Chuẩn 10 Unit)",
        "description": (
            "Giáo trình mẫu tiếng Anh CEFR B2 hoàn chỉnh gồm 5 Chương, 10 Unit và 50 bài học chuyên sâu "
            "dành cho người học trung-cao cấp: kiểm soát sắc thái trang trọng (register), Future Continuous & Future Perfect, "
            "Past Modals of Deduction & Criticism, bị động nâng cao – truyền khiến – khách quan, động từ tường thuật nâng cao, "
            "Mixed Conditionals, Wish / If only / Would rather, đàm phán chiến lược, mệnh đề quan hệ có giới từ, "
            "nhượng bộ đa tầng (Although/Despite/Albeit/Much as/Nonetheless), Nominalization, Participle Clauses, Hedging "
            "và bài luận phản biện Counterargument Capstone."
        ),
        "learning_goals": [
            "Điều phối giao tiếp công sở và học thuật chuẩn văn phong (register) với Future Perfect/Continuous, Past Modals (must/can't/should/needn't have) và Causative / Impersonal Passive.",
            "Lập luận điều kiện phức tạp (Mixed Conditionals), diễn đạt tiếc nuối – ưu tiên (Wish / If only / Would rather), đàm phán và xử lý Q&A chuyên nghiệp.",
            "Đọc hiểu xã luận – tóm lược chính sách dài và nghe hiểu hội thảo phản biện B2 với tốc độ tự nhiên.",
            "Viết bài luận Counterargument & Rebuttal 220–260 từ sử dụng Nominalization, Participle Clauses, Hedging và đạt >= 70% bài Tổng kết CEFR B2.",
        ],
        "estimated_hours": 55,
        "prerequisites": "Hoàn thành English B1 hoặc có khả năng giao tiếp độc lập và đọc hiểu văn bản tổng quát vững chắc (~2.500+ từ vựng).",
        "modules": [
            *EN_B2_MODULES_1_2,
            *EN_B2_MODULES_3_4,
            *EN_B2_MODULE_5,
        ],
        "final_assessment": EN_B2_FINAL_ASSESSMENT,
    },
}
