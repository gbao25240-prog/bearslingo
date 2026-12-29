"""Part 16 multilingual curriculum packs covering all remaining 29 proficiency levels + assessment backfills."""

from __future__ import annotations

from app.services.curriculum_packs.asian_packs import ASIAN_CURRICULA_SEED
from app.services.curriculum_packs.european_packs import EUROPEAN_CURRICULA_SEED

EXTRA_CURRICULA_SEED: list[dict] = [*ASIAN_CURRICULA_SEED, *EUROPEAN_CURRICULA_SEED]

# Authentic Unit & Final Assessments for the 12 curricula initially seeded in Part 15
PART15_ASSESSMENT_BACKFILL: dict[str, dict[str, list[dict]]] = {
    "en-a1-foundations": {
        "unit": [
            {"exercise_type": "multiple_choice", "prompt": "[Unit Check A1] Choose the correct sentence:", "payload": {"options": ["I am a teacher.", "I is a teacher.", "She are happy.", "They am friends."]}, "correct_answer": {"value": "I am a teacher."}, "explanation": "I + am là cấu trúc chuẩn của động từ to be."},
        ],
        "final": [
            {"exercise_type": "multiple_choice", "prompt": "[Final English A1] My brother ___ breakfast at 7:00 every day.", "payload": {"options": ["eat", "eats", "eating", "is eat"]}, "correct_answer": {"value": "eats"}, "explanation": "Ngôi thứ 3 số ít ở thì hiện tại đơn thêm -s → eats."},
            {"exercise_type": "fill_blank", "prompt": "[Final English A1] Complete: Nice to ___ you!", "payload": {"hint": "m..."}, "correct_answer": {"value": "meet"}, "explanation": "Cụm giao tiếp chuẩn A1: Nice to meet you."},
        ],
    },
    "en-a2-everyday-past-travel": {
        "unit": [
            {"exercise_type": "true_false", "prompt": "[Unit Check A2] True or False: 'Did she went to Hue?' is grammatically correct.", "payload": {"statement": "Did she went to Hue?"}, "correct_answer": {"value": "false"}, "explanation": "Sai — sau Did động từ về nguyên mẫu: 'Did she go to Hue?'"},
        ],
        "module": [
            {"exercise_type": "multiple_choice", "prompt": "[Kiểm tra Chương 1 A2] Last month, they ___ a homestay near the river and ___ local noodles.", "payload": {"options": ["book / eat", "booked / ate", "booked / eated", "booking / ate"]}, "correct_answer": {"value": "booked / ate"}, "explanation": "'book' thêm -ed (booked) và 'eat' bất quy tắc thành 'ate' ở thì quá khứ đơn."},
            {"exercise_type": "fill_blank", "prompt": "[Kiểm tra Chương 1 A2] We didn't ___ (take) a taxi because the hotel was close.", "payload": {"hint": "động từ nguyên mẫu sau didn't"}, "correct_answer": {"value": "take"}, "explanation": "Sau trợ động từ phủ định 'didn't', động từ chính luôn ở dạng nguyên mẫu 'take'."},
        ],
        "final": [
            {"exercise_type": "multiple_choice", "prompt": "[Final English A2] We ___ many local dishes in Hoi An last week.", "payload": {"options": ["eat", "ate", "eaten", "eating"]}, "correct_answer": {"value": "ate"}, "explanation": "Quá khứ đơn của 'eat' là 'ate'."},
        ],
    },
    "en-b1-work-opinions": {
        "unit": [
            {"exercise_type": "multiple_choice", "prompt": "[Unit Check B1] I have lived in this city ___ five years.", "payload": {"options": ["since", "for", "ago", "from"]}, "correct_answer": {"value": "for"}, "explanation": "'five years' là khoảng thời gian nên dùng 'for'."},
        ],
        "final": [
            {"exercise_type": "fill_blank", "prompt": "[Final English B1] She has ___ (work) here since 2020.", "payload": {"hint": "worked"}, "correct_answer": {"value": "worked"}, "explanation": "Present Perfect: has + worked."},
        ],
    },
    "en-b2-argumentation": {
        "unit": [
            {"exercise_type": "multiple_choice", "prompt": "[Unit Check B2] ___ it rained heavily, the outdoor workshop continued.", "payload": {"options": ["Despite", "In spite of", "Although", "Because of"]}, "correct_answer": {"value": "Although"}, "explanation": "Theo sau là mệnh đề đầy đủ 'it rained heavily' nên dùng 'Although'."},
        ],
        "final": [
            {"exercise_type": "true_false", "prompt": "[Final English B2] True or False: 'Despite the delay, we met the target.' is correct.", "payload": {"statement": "Despite the delay, we met the target."}, "correct_answer": {"value": "true"}, "explanation": "Đúng — Despite đi với cụm danh từ 'the delay'."},
        ],
    },
    "en-c1-nuanced-discourse": {
        "unit": [
            {"exercise_type": "multiple_choice", "prompt": "[Unit Check C1] Rarely ___ such consistent progress in a single quarter.", "payload": {"options": ["we see", "have we seen", "we have seen", "did we saw"]}, "correct_answer": {"value": "have we seen"}, "explanation": "Đảo ngữ sau trạng từ phủ định 'Rarely': trợ động từ 'have' đảo trước chủ ngữ 'we'."},
        ],
        "final": [
            {"exercise_type": "fill_blank", "prompt": "[Final English C1] Not only ___ she design the syllabus, but she also trained the tutors. (did/does)", "payload": {"hint": "did"}, "correct_answer": {"value": "did"}, "explanation": "Quá khứ đảo ngữ với Not only: 'Not only did she design...'."},
        ],
    },
    "en-c2-rhetoric-precision": {
        "unit": [
            {"exercise_type": "multiple_choice", "prompt": "[Unit Check C2] The chair insisted that every delegate ___ the charter before voting.", "payload": {"options": ["reads", "read", "reading", "to read"]}, "correct_answer": {"value": "read"}, "explanation": "Mandative subjunctive dùng động từ nguyên mẫu không -s: 'read'."},
        ],
        "final": [
            {"exercise_type": "true_false", "prompt": "[Final English C2] True or False: 'It is essential that the report be verified.' uses the mandative subjunctive correctly.", "payload": {"statement": "It is essential that the report be verified."}, "correct_answer": {"value": "true"}, "explanation": "Đúng — 'be' là nguyên mẫu chuẩn của thức giả định bậc C2."},
        ],
    },
    "zh-hsk1-starter": {
        "unit": [
            {"exercise_type": "multiple_choice", "prompt": "[Unit Check HSK 1] Chọn câu hỏi đúng: 'Bạn là học sinh phải không?'", "payload": {"options": ["你是学生吗？", "你是吗学生？", "你吗是学生？", "是学生你吗？"]}, "correct_answer": {"value": "你是学生吗？"}, "explanation": "Trợ từ nghi vấn 吗 luôn đứng cuối câu trần thuật."},
        ],
        "final": [
            {"exercise_type": "fill_blank", "prompt": "[Final HSK 1] Hoàn thành câu: 我___越南人。(là)", "payload": {"hint": "shì"}, "correct_answer": {"value": "是"}, "explanation": "Câu chữ 是 nối chủ ngữ với danh từ quốc tịch."},
        ],
    },
    "ja-n5-starter": {
        "unit": [
            {"exercise_type": "multiple_choice", "prompt": "[Unit Check JLPT N5] Chọn câu đúng nghĩa 'Tôi là người Việt Nam':", "payload": {"options": ["わたしはベトナムじんです。", "わたしをベトナムじんです。", "ベトナムじんはわたしですか。", "わたしはベトナムじんをです。"]}, "correct_answer": {"value": "わたしはベトナムじんです。"}, "explanation": "Mẫu câu chuẩn N5: A は B です."},
        ],
        "final": [
            {"exercise_type": "true_false", "prompt": "[Final JLPT N5] Đúng hay Sai: Trợ từ chủ đề は được phát âm là 'wa'.", "payload": {"statement": "は đọc là wa"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — khi làm trợ từ chủ đề, は đọc là 'wa'."},
        ],
    },
    "ko-topik1-starter": {
        "unit": [
            {"exercise_type": "multiple_choice", "prompt": "[Unit Check TOPIK 1] Chọn trợ từ đúng cho '선생님' (có patchim ㅁ):", "payload": {"options": ["은", "는", "를", "가"]}, "correct_answer": {"value": "은"}, "explanation": "Danh từ có patchim đi với trợ từ chủ đề '은' → 선생님은."},
        ],
        "final": [
            {"exercise_type": "fill_blank", "prompt": "[Final TOPIK 1] Điền đuôi lịch sự cho '수지' (không patchim): 제 이름은 수지___.", "payload": {"hint": "예요"}, "correct_answer": {"value": "예요"}, "explanation": "Danh từ không có patchim đi với '예요'."},
        ],
    },
    "fr-a1-delf-starter": {
        "unit": [
            {"exercise_type": "multiple_choice", "prompt": "[Unit Check French A1] Nous ___ étudiants.", "payload": {"options": ["sommes", "êtes", "sont", "suis"]}, "correct_answer": {"value": "sommes"}, "explanation": "Ngôi 'Nous' chia động từ être thành 'sommes'."},
        ],
        "final": [
            {"exercise_type": "true_false", "prompt": "[Final French A1] Đúng hay Sai: 'Je suis étudiant' không cần mạo từ 'un' trước nghề nghiệp.", "payload": {"statement": "Je suis étudiant"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — trong tiếng Pháp không dùng mạo từ trước nghề nghiệp đứng trực tiếp sau être."},
        ],
    },
    "de-a1-goethe-starter": {
        "unit": [
            {"exercise_type": "multiple_choice", "prompt": "[Unit Check German A1] Woher ___ Sie?", "payload": {"options": ["kommen", "komme", "kommst", "kommt"]}, "correct_answer": {"value": "kommen"}, "explanation": "Đại từ lịch sự 'Sie' luôn đi với động từ đuôi -en: 'kommen'."},
        ],
        "final": [
            {"exercise_type": "fill_blank", "prompt": "[Final German A1] Chia động từ 'sein' với ngôi 'er': Er ___ Lehrer.", "payload": {"hint": "ist"}, "correct_answer": {"value": "ist"}, "explanation": "Ngôi 'er/sie/es' của sein là 'ist'."},
        ],
    },
    "es-a1-dele-starter": {
        "unit": [
            {"exercise_type": "multiple_choice", "prompt": "[Unit Check Spanish A1] Ella ___ de España.", "payload": {"options": ["es", "soy", "eres", "somos"]}, "correct_answer": {"value": "es"}, "explanation": "Ngôi 'ella' của động từ 'ser' là 'es'."},
        ],
        "final": [
            {"exercise_type": "true_false", "prompt": "[Final Spanish A1] Đúng hay Sai: Dùng động từ 'ser' để nói về quốc tịch và nghề nghiệp.", "payload": {"statement": "ser cho quốc tịch/nghề nghiệp"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — bản chất lâu dài dùng 'ser'."},
        ],
    },
}
