"""Part 21 English C1 & C2 Master Curricula package (CEFR-oriented).

Exports `PART21_EN_C1_C2_MASTER_CURRICULA` keyed by canonical curriculum slug:
- `en-c1-nuanced-discourse`: 5 Modules, 10 Units, 50 full lessons, 10 Unit Assessments,
  5 Module Assessments, 12 Final Assessment questions (222 graded exercises).
- `en-c2-rhetoric-precision`: 5 Modules, 10 Units, 50 full lessons, 10 Unit Assessments,
  5 Module Assessments, 12 Final Assessment questions (222 graded exercises).

All 4 legacy C1 lesson slugs and all 3 legacy C2 lesson slugs are preserved inside
their natural pedagogical units so existing user progress, enrollments, and submissions
remain 100% intact across upgrades and re-seeds.

Note: These curricula are designed with CEFR-oriented C1 (Advanced) and C2 (Proficiency)
descriptors; they do not claim official accreditation or endorsement by the Council of Europe.
"""

from __future__ import annotations

from app.services.curriculum_packs.part21_en_c1_c2.en_c1_part1 import EN_C1_MODULES_1_2
from app.services.curriculum_packs.part21_en_c1_c2.en_c1_part2 import EN_C1_MODULES_3_4
from app.services.curriculum_packs.part21_en_c1_c2.en_c1_part3 import (
    EN_C1_FINAL_ASSESSMENT,
    EN_C1_MODULE_5,
)
from app.services.curriculum_packs.part21_en_c1_c2.en_c2_part1 import EN_C2_MODULES_1_2
from app.services.curriculum_packs.part21_en_c1_c2.en_c2_part2 import EN_C2_MODULES_3_4
from app.services.curriculum_packs.part21_en_c1_c2.en_c2_part3 import (
    EN_C2_FINAL_ASSESSMENT,
    EN_C2_MODULE_5,
)

PART21_EN_C1_C2_MASTER_CURRICULA: dict[str, dict] = {
    "en-c1-nuanced-discourse": {
        "title": "English C1: Diễn ngôn Học thuật, Sắc thái Chuyên môn & Tổng hợp Phản biện (Định hướng CEFR C1 — 10 Unit)",
        "description": (
            "Giáo trình tiếng Anh trình độ Cao cấp định hướng CEFR C1 gồm 5 Chương, 10 Unit và 50 bài học chuyên sâu: "
            "điều chỉnh thanh ghi ngoại giao, Đảo ngữ phủ định/giới hạn, Câu chẻ điều hướng trọng tâm (Clefting), "
            "Phân từ hoàn thành & Hedging nhận thức luận, phản biện phương pháp luận, Danh từ hóa & liên kết Given-to-New bằng Shell Nouns, "
            "Đề xuất điều hành với cụm giới từ phức, Quản trị thuật toán (Putative 'should' & Mandative Subjunctive), "
            "phân tích vĩ mô ('was/were to have V3'), tổng hợp nghiên cứu đa nguồn và tháo gỡ câu hỏi gài bẫy (Web Speech TTS + transcript song ngữ minh bạch)."
        ),
        "learning_goals": [
            "Hiểu sâu văn bản học thuật – chính sách dài và hội thoại chuyên gia tốc độ tự nhiên, nhận diện chính xác hàm ý, thái độ dè dặt (hedged dissent) và tiền đề ẩn.",
            "Làm chủ cú pháp nhấn mạnh và nén thông tin bậc C1: Negative/Restrictive Inversion, It/Wh/All-clefts, Perfect Passive Participles, With-absolutes, Nominalization & Shell-Noun Cohesion.",
            "Thẩm định phương pháp luận nghiên cứu, tổng hợp chéo nhiều nguồn bằng chứng trái chiều ('not X so much as Y') và hóa giải điềm tĩnh các câu hỏi chất vấn gài bẫy.",
            "Viết Bản ghi nhớ điều hành, Tóm lược chính sách, Báo cáo tổng hợp đa nguồn và Đề án Capstone 280–320 từ; đạt >= 70% kỳ kiểm tra Tổng kết định hướng CEFR C1.",
        ],
        "estimated_hours": 62,
        "prerequisites": "Hoàn thành English B2 hoặc có năng lực lập luận độc lập và đọc hiểu văn bản học thuật/báo chí tổng quát vững chắc (~4.000+ từ vựng).",
        "modules": [
            *EN_C1_MODULES_1_2,
            *EN_C1_MODULES_3_4,
            *EN_C1_MODULE_5,
        ],
        "final_assessment": EN_C1_FINAL_ASSESSMENT,
    },
    "en-c2-rhetoric-precision": {
        "title": "English C2: Tinh thông Ngôn ngữ, Tu từ Học, Triết luận & Biến hóa Đa Thanh ghi (Định hướng CEFR C2 — 10 Unit)",
        "description": (
            "Giáo trình tiếng Anh trình độ Tinh thông định hướng CEFR C2 gồm 5 Chương, 10 Unit và 50 bài học đỉnh cao — "
            "vượt hẳn lên trên C1 về chất: kiểm soát Semantic Prosody giữa các từ đồng nghĩa gần, toàn phổ Mandative & Formulaic Subjunctive ('lest', 'suffice it to say'), "
            "Đảo ngữ điều kiện không viết tắt & tính kinh tế cú pháp (Ellipsis/Substitution), giải mã châm biếm khô & nói giảm phủ định kép (Litotes), "
            "Mệnh đề Phân từ Tuyệt đối (Nominative Absolutes) & tổng hợp biện chứng 3 trường phái, kiến trúc tu từ (Chiasmus, Antithesis, Ascending Tricolon), "
            "phân tích khung ẩn dụ ý thức hệ ('Try as they might'), bình giảng văn học (Free Indirect Discourse), nhận thức luận (Resumptive Modifiers), "
            "chuyển dịch đa thanh ghi chuyên gia – công chúng và bảo vệ học thuật Viva Voce."
        ),
        "learning_goals": [
            "Đọc hiểu và thẩm định gần như mọi thể loại diễn ngôn phức hợp—từ điều khoản hiến chương, tiểu luận châm biếm, phê bình văn chương (Free Indirect Discourse) đến triết học khoa học.",
            "Kiểm soát vi sắc thái từ vựng (Semantic Prosody), loại bỏ 100% từ thừa (tautology/obfuscation) và vận dụng tự nhiên Subjunctive ('lest'), Ellipsis, Litotes, Nominative Absolutes, Concessive Verb Fronting & Resumptive Modifiers.",
            "Thực hiện tổng hợp biện chứng vượt gộp các hệ tư tưởng đối cực ('subsume') và biến hóa linh hoạt cùng một nội dung chuyên môn qua 3 thanh ghi đối tượng mà không sai lệch sự thật.",
            "Sáng tác Tiểu luận Tổng hợp Biện chứng – Tu từ Capstone C2 (330–390 từ) giàu nhạc tính Periodic-to-Pithy, bảo vệ vấn đáp Viva Voce và đạt >= 70% kỳ kiểm tra Tổng kết định hướng CEFR C2.",
        ],
        "estimated_hours": 70,
        "prerequisites": "Hoàn thành English C1 hoặc sử dụng thành thạo tiếng Anh học thuật – chuyên nghiệp ở mức tự chủ cao (~7.000+ từ vựng).",
        "modules": [
            *EN_C2_MODULES_1_2,
            *EN_C2_MODULES_3_4,
            *EN_C2_MODULE_5,
        ],
        "final_assessment": EN_C2_FINAL_ASSESSMENT,
    },
}
