"""BEARLINGO Part 32 — Japanese JLPT N5–N4 Master Curricula package."""

from __future__ import annotations

from app.services.curriculum_packs.part32_ja_master.ja_n4_m1 import JA_N4_MODULE_1
from app.services.curriculum_packs.part32_ja_master.ja_n4_m2 import JA_N4_MODULE_2
from app.services.curriculum_packs.part32_ja_master.ja_n4_m3 import JA_N4_MODULE_3
from app.services.curriculum_packs.part32_ja_master.ja_n4_m4 import JA_N4_MODULE_4
from app.services.curriculum_packs.part32_ja_master.ja_n4_m5 import (
    JA_N4_FINAL_ASSESSMENT,
    JA_N4_MODULE_5,
)
from app.services.curriculum_packs.part32_ja_master.ja_n5_m1_kana import JA_N5_MODULE_1
from app.services.curriculum_packs.part32_ja_master.ja_n5_m2 import JA_N5_MODULE_2
from app.services.curriculum_packs.part32_ja_master.ja_n5_m3 import JA_N5_MODULE_3
from app.services.curriculum_packs.part32_ja_master.ja_n5_m4 import JA_N5_MODULE_4
from app.services.curriculum_packs.part32_ja_master.ja_n5_m5 import (
    JA_N5_FINAL_ASSESSMENT,
    JA_N5_MODULE_5,
)

PART32_JA_MASTER_CURRICULA: dict[str, dict] = {
    "ja-n5-starter": {
        "title": "JLPT N5 Master Curriculum: Kana, Kanji & Giao tiếp Nền tảng Tiếng Nhật",
        "description": (
            "Giáo trình Tiếng Nhật sơ cấp toàn diện định hướng chuẩn JLPT N5 gồm 5 Chương, 8 Unit và 40 bài học: "
            "làm chủ trọn bộ 46 Hiragana + 46 Katakana + phát âm nhịp mora, ~105 chữ Kanji nền tảng, "
            "ngữ pháp cốt lõi (trợ từ, tính từ い・な, 4 thể động từ て・Từ điển・ない・た) cùng 4 kỹ năng Đọc – Nghe – Nói – Viết."
        ),
        "learning_goals": [
            "Đọc, viết và phát âm chuẩn trọn bộ 46 Hiragana, 46 Katakana, biến âm, âm ngắt, trường âm và nhịp mora.",
            "Nhận diện và vận dụng ~105 chữ Kanji nền tảng định hướng JLPT N5 cùng từ vựng giao tiếp đời sống.",
            "Làm chủ trợ từ cốt lõi (は・が・を・に・で・へ・と・の), tính từ い・な và 4 thể động từ (て・Từ điển・ない・た).",
            "Đọc hiểu thông báo ngắn, nghe hiểu hội thoại cơ bản và sẵn sàng chuyển tiếp lên JLPT N4.",
        ],
        "estimated_hours": 60,
        "prerequisites": "Dành cho người mới bắt đầu hoàn toàn (chưa biết bảng chữ cái tiếng Nhật).",
        "modules": [
            JA_N5_MODULE_1,
            JA_N5_MODULE_2,
            JA_N5_MODULE_3,
            JA_N5_MODULE_4,
            JA_N5_MODULE_5,
        ],
        "final_assessment": JA_N5_FINAL_ASSESSMENT,
    },
    "ja-n4-te-form-daily": {
        "title": "JLPT N4 Master Curriculum: Thể Thông thường, Điều kiện, Bị động & Kính ngữ Cơ bản",
        "description": (
            "Giáo trình Tiếng Nhật sơ trung cấp toàn diện định hướng chuẩn JLPT N4 gồm 5 Chương, 8 Unit và 40 bài học "
            "(kế thừa trực tiếp N5): làm chủ Thể thông thường, mệnh đề định ngữ, 6 mẫu Thể て mở rộng, Thể Khả năng, "
            "Tự/Tha động từ, 4 Câu điều kiện, Cho – Nhận, Bị động – Sai khiến, Kính ngữ nền tảng và ~100 Kanji N4 mới."
        ),
        "learning_goals": [
            "Làm chủ Thể thông thường (普通形), danh từ hóa (こと/の), mệnh đề định ngữ và 6 mẫu Thể て mở rộng.",
            "Vận dụng chuẩn xác Thể Khả năng, Tự/Tha động từ, 4 Câu điều kiện (と・ば・たら・なら), Nguyên nhân – Tương phản và Mục đích.",
            "Thành thạo hệ thống Cho – Nhận (あげる・もらう・くれる), Thể Ý chí, Tường thuật, Bị động – Sai khiến và Kính ngữ nền tảng.",
            "Đọc hiểu văn bản trung bình, nghe hội thoại công sở – sinh hoạt thực tế và sẵn sàng chuyển tiếp lên JLPT N3.",
        ],
        "estimated_hours": 75,
        "prerequisites": "Đã hoàn thành JLPT N5 (đọc trôi chảy Kana, ~100 Kanji N5 và 4 thể động từ cơ bản).",
        "modules": [
            JA_N4_MODULE_1,
            JA_N4_MODULE_2,
            JA_N4_MODULE_3,
            JA_N4_MODULE_4,
            JA_N4_MODULE_5,
        ],
        "final_assessment": JA_N4_FINAL_ASSESSMENT,
    },
}
