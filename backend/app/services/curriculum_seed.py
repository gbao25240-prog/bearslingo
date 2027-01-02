"""Idempotent seed data for BEARLINGO Part 15 – 7 languages, 35 proficiency levels, and 12 real curricula."""

from __future__ import annotations

from sqlalchemy import func, select, text
from sqlalchemy.orm import Session

_SEED_LOCK_KEY = 814002


def _acquire_seed_xact_lock(db: Session) -> None:
    """Acquire a PostgreSQL transaction-scoped advisory lock (safe under PgBouncer transaction pooling)."""
    bind = db.get_bind()
    if bind is not None and bind.dialect.name == "postgresql":
        db.execute(text("SELECT pg_advisory_xact_lock(:k)"), {"k": _SEED_LOCK_KEY})

from app.models.curriculum import (
    Curriculum,
    CurriculumExercise,
    CurriculumLesson,
    CurriculumModule,
    CurriculumUnit,
    Language,
    ProficiencyLevel,
)
from app.models.user import now

LANGUAGES_SEED = [
    {
        "code": "en",
        "name": "Tiếng Anh",
        "native_name": "English",
        "flag_emoji": "🇬🇧",
        "description": "Ngôn ngữ quốc tế phổ biến nhất, xây dựng theo khung tham chiếu châu Âu CEFR từ A1 đến C2.",
        "proficiency_system": "CEFR (A1–C2)",
        "sort_order": 1,
    },
    {
        "code": "zh",
        "name": "Tiếng Trung",
        "native_name": "中文",
        "flag_emoji": "🇨🇳",
        "description": "Tiếng Trung phổ thông chuẩn hóa theo hệ thống HSK 2.0 (6 cấp độ rõ ràng, không trộn lẫn HSK 3.0).",
        "proficiency_system": "HSK 2.0 (6 cấp)",
        "sort_order": 2,
    },
    {
        "code": "ja",
        "name": "Tiếng Nhật",
        "native_name": "日本語",
        "flag_emoji": "🇯🇵",
        "description": "Tiếng Nhật hiện đại theo lộ trình kỳ thi năng lực Nhật ngữ JLPT từ N5 đến N1.",
        "proficiency_system": "JLPT (N5–N1)",
        "sort_order": 3,
    },
    {
        "code": "ko",
        "name": "Tiếng Hàn",
        "native_name": "한국어",
        "flag_emoji": "🇰🇷",
        "description": "Tiếng Hàn tiêu chuẩn theo kỳ thi năng lực TOPIK I (Cấp 1–2) và TOPIK II (Cấp 3–6).",
        "proficiency_system": "TOPIK (I–II / Cấp 1–6)",
        "sort_order": 4,
    },
    {
        "code": "fr",
        "name": "Tiếng Pháp",
        "native_name": "Français",
        "flag_emoji": "🇫🇷",
        "description": "Tiếng Pháp theo khung CEFR A1–C2, có định hướng liên kết chứng chỉ DELF và DALF.",
        "proficiency_system": "CEFR (DELF/DALF)",
        "sort_order": 5,
    },
    {
        "code": "de",
        "name": "Tiếng Đức",
        "native_name": "Deutsch",
        "flag_emoji": "🇩🇪",
        "description": "Tiếng Đức theo khung CEFR A1–C2, định hướng chứng chỉ Goethe-Zertifikat.",
        "proficiency_system": "CEFR (Goethe-Zertifikat)",
        "sort_order": 6,
    },
    {
        "code": "es",
        "name": "Tiếng Tây Ban Nha",
        "native_name": "Español",
        "flag_emoji": "🇪🇸",
        "description": "Tiếng Tây Ban Nha theo khung CEFR A1–C2, định hướng chứng chỉ DELE.",
        "proficiency_system": "CEFR (DELE)",
        "sort_order": 7,
    },
]


def _cefr_levels(lang_code: str, framework: str, cert_prefix: str) -> list[dict]:
    specs = [
        ("A1", "A1 – Beginner", "Hiểu và sử dụng các mẫu câu quen thuộc hằng ngày, tự giới thiệu bản thân.", ["Giới thiệu bản thân, gia đình, thói quen", "Hỏi đáp thông tin cá nhân cơ bản", "Đọc hiểu biển báo và câu ngắn"], ["500–800 từ vựng thiết yếu", "Thì hiện tại đơn, động từ to be/cơ bản", "Câu hỏi cơ bản và phủ định"], "Hoàn thành 100% bài học và đạt >= 70% bài kiểm tra cuối cấp."),
        ("A2", "A2 – Elementary", "Giao tiếp trong tình huống đời sống thường nhật, kể lại trải nghiệm đơn giản.", ["Mô tả quá khứ gần, mua sắm, đi lại", "Viết tin nhắn và đoạn văn ngắn", "Nghe hiểu hội thoại chậm, rõ ràng"], ["1.200–1.500 từ vựng", "Thì quá khứ đơn, tương lai gần, so sánh", "Liên từ nối ý cơ bản"], "Hoàn thành giáo trình A2 và đạt >= 70% bài đánh giá."),
        ("B1", "B1 – Intermediate", "Xử lý hầu hết tình huống khi đi du lịch, học tập và trình bày quan điểm cá nhân.", ["Trình bày ý kiến, kế hoạch và lý do", "Đọc hiểu bài báo phổ thông", "Viết bài luận ngắn có bố cục"], ["2.500+ từ vựng chủ đề xã hội & công việc", "Câu điều kiện, mệnh đề quan hệ, bị động", "Ngôn ngữ nối mạch lạc"], "Hoàn thành giáo trình B1 và đạt >= 75% bài kiểm tra."),
        ("B2", "B2 – Upper Intermediate", "Hiểu ý chính văn bản phức tạp và trao đổi lưu loát, tự nhiên với người bản xứ.", ["Tranh luận có dẫn chứng rõ ràng", "Hiểu bài giảng và tin tức tốc độ chuẩn", "Viết báo cáo, bài phân tích chặt chẽ"], ["4.000+ từ vựng học thuật & nghề nghiệp", "Cấu trúc đảo ngữ, giả định, cụm động từ", "Phân biệt văn phong trang trọng/thân mật"], "Hoàn thành giáo trình B2 và đạt >= 75% bài đánh giá."),
        ("C1", "C1 – Advanced", "Sử dụng ngôn ngữ linh hoạt, hiệu quả cho mục đích học thuật và chuyên môn cao.", ["Hiểu hàm ý và sắc thái tinh tế", "Thuyết trình mạch lạc chủ đề phức tạp", "Viết văn bản chuyên sâu chuẩn xác"], ["7.000+ từ vựng và thành ngữ nâng cao", "Cấu trúc liên kết học thuật cao cấp", "Kiểm soát sắc thái và giọng điệu"], "Hoàn thành giáo trình C1 và đạt >= 80% bài đánh giá."),
        ("C2", "C2 – Proficiency", "Hiểu hầu như mọi nội dung nghe/đọc và diễn đạt sắc sảo tương đương mức tinh thông.", ["Tổng hợp thông tin từ nhiều nguồn phức tạp", "Diễn đạt tự nhiên, chính xác sắc thái nhỏ", "Hùng biện và biên tập văn bản nâng cao"], ["10.000+ từ vựng chuyên sâu", "Làm chủ tu từ, ẩn dụ và văn phong đa dạng", "Tự hiệu đính lỗi tinh vi"], "Hoàn thành giáo trình C2 và đạt >= 80% bài đánh giá."),
    ]
    out = []
    for idx, (code, name, desc, outcomes, knowledge, criteria) in enumerate(specs, start=1):
        cert = f"Định hướng {cert_prefix} {code} (lưu ý: các chứng chỉ không đồng nhất tuyệt đối với khung ngôn ngữ khác)." if cert_prefix else "Theo chuẩn khung tham chiếu châu Âu CEFR."
        out.append({
            "language_code": lang_code,
            "code": code,
            "name": name,
            "framework": framework,
            "certificate_note": cert,
            "description": desc,
            "learning_outcomes": outcomes,
            "required_knowledge": knowledge,
            "completion_criteria": criteria,
            "sort_order": idx,
        })
    return out


def _build_all_levels() -> list[dict]:
    levels: list[dict] = []
    levels.extend(_cefr_levels("en", "CEFR", ""))

    # Chinese — strictly HSK 2.0 (6 levels, never mixed with HSK 3.0)
    hsk_specs = [
        ("HSK 1", "HSK 1 – Nhập môn (HSK 2.0)", "Hiểu và dùng câu đơn giản về chào hỏi, số đếm, gia đình (~150 từ).", ["Phát âm chuẩn 4 thanh điệu Pinyin", "Chào hỏi, hỏi tên, tuổi, ngày giờ", "Đọc nhận diện 150 từ Hán cơ bản"], ["Pinyin & 4 thanh điệu", "150 từ vựng HSK 2.0 cấp 1", "Câu chữ 是, 有, 吗, 呢"], "Hoàn thành bài học và đạt >= 70% bài kiểm tra HSK 1."),
        ("HSK 2", "HSK 2 – Sơ cấp (HSK 2.0)", "Giao tiếp trực tiếp các chủ đề quen thuộc hằng ngày (~300 từ).", ["Mua sắm, hỏi đường, đặt món", "Mô tả sở thích và lịch trình", "Đọc đoạn hội thoại ngắn"], ["300 từ vựng HSK 2.0", "Trợ từ 了, 着, 过 và câu so sánh 比", "Bổ ngữ kết quả cơ bản"], "Đạt >= 70% bài đánh giá HSK 2."),
        ("HSK 3", "HSK 3 – Sơ trung cấp (HSK 2.0)", "Xử lý tình huống giao tiếp cơ bản khi du lịch và học tập (~600 từ).", ["Trình bày kế hoạch và trải nghiệm", "Đọc hiểu thông báo và đoạn văn ngắn", "Viết câu hoàn chỉnh không cần Pinyin"], ["600 từ vựng HSK 2.0", "Câu chữ 把, 被 và liên từ 因为…所以…", "Viết chữ Hán chuẩn nét"], "Đạt >= 75% bài đánh giá HSK 3."),
        ("HSK 4", "HSK 4 – Trung cấp (HSK 2.0)", "Thảo luận đa dạng chủ đề xã hội, công việc và văn hóa (~1.200 từ).", ["Đọc báo ngắn và hiểu ý chính", "Trình bày quan điểm rõ ràng", "Viết đoạn văn 80–120 chữ Hán"], ["1.200 từ vựng HSK 2.0", "Cấu trúc liên kết câu phức", "Thành ngữ thông dụng"], "Đạt >= 75% bài đánh giá HSK 4."),
        ("HSK 5", "HSK 5 – Trung cao cấp (HSK 2.0)", "Đọc báo chí, xem phim tiếng Trung và thuyết trình hoàn chỉnh (~2.500 từ).", ["Đọc hiểu bài viết dài nhiều đoạn", "Thuyết trình mạch lạc", "Viết bài luận ngắn theo chủ đề"], ["2.500 từ vựng HSK 2.0", "Phân biệt từ đồng nghĩa tinh tế", "Văn phong viết trang trọng"], "Đạt >= 80% bài đánh giá HSK 5."),
        ("HSK 6", "HSK 6 – Cao cấp (HSK 2.0)", "Nghe đọc thông tin phức tạp và tóm tắt, diễn đạt trôi chảy (~5.000+ từ).", ["Nghe hiểu tốc độ bản xứ", "Tóm tắt văn bản dài chuẩn xác", "Viết bài phân tích chuyên sâu"], ["5.000+ từ vựng HSK 2.0", "Thành ngữ, tục ngữ và cấu trúc viết cao cấp", "Kiểm soát sắc thái ngữ nghĩa"], "Đạt >= 80% bài đánh giá HSK 6."),
    ]
    for idx, (code, name, desc, outcomes, knowledge, criteria) in enumerate(hsk_specs, start=1):
        levels.append({
            "language_code": "zh",
            "code": code,
            "name": name,
            "framework": "HSK 2.0",
            "certificate_note": "Chuẩn HSK 2.0 (6 cấp). Không trộn lẫn với chuẩn HSK 3.0 (9 cấp) và không đồng nhất máy móc với CEFR.",
            "description": desc,
            "learning_outcomes": outcomes,
            "required_knowledge": knowledge,
            "completion_criteria": criteria,
            "sort_order": idx,
        })

    # Japanese — JLPT N5 -> N1
    jlpt_specs = [
        ("N5", "JLPT N5 – Nhập môn", "Đọc Hiragana, Katakana, ~100 Kanji và hiểu câu cơ bản.", ["Đọc viết thành thạo Hiragana & Katakana", "Tự giới thiệu và hỏi đáp sinh hoạt", "Nghe hiểu hội thoại chậm"], ["~800 từ vựng & ~100 Kanji", "Thể です/ます, trợ từ は・が・を・に・で", "Tính từ い và な"], "Hoàn thành bài học và đạt >= 70% bài kiểm tra N5."),
        ("N4", "JLPT N4 – Sơ cấp", "Hiểu tiếng Nhật giao tiếp hằng ngày ở tốc độ vừa phải.", ["Kể trải nghiệm, xin phép, đưa lời khuyên", "Đọc đoạn văn ngắn có ~300 Kanji", "Sử dụng thể ngắn (普通形) cơ bản"], ["~1.500 từ vựng & ~300 Kanji", "Thể て, た, ない, khả năng, điều kiện", "Kính ngữ sơ lược"], "Đạt >= 70% bài đánh giá N4."),
        ("N3", "JLPT N3 – Trung cấp", "Đọc hiểu tin tức tóm tắt và giao tiếp trong công việc, đời sống.", ["Hiểu bài viết đời sống có ~650 Kanji", "Theo dõi hội thoại tốc độ gần tự nhiên", "Diễn đạt ý kiến và lý do rõ ràng"], ["~3.700 từ vựng & ~650 Kanji", "Bị động, sai khiến, kính ngữ thực dụng", "Mẫu câu nối ý trung cấp"], "Đạt >= 75% bài đánh giá N3."),
        ("N2", "JLPT N2 – Trung cao cấp", "Đọc báo, tạp chí và làm việc trong môi trường doanh nghiệp Nhật.", ["Đọc hiểu bài bình luận & báo cáo", "Nghe hiểu tin tức và thảo luận", "Sử dụng kính ngữ chuẩn công sở"], ["~6.000 từ vựng & ~1.000 Kanji", "Ngữ pháp văn viết & thương mại", "Sắc thái diễn đạt lịch sự"], "Đạt >= 75% bài đánh giá N2."),
        ("N1", "JLPT N1 – Cao cấp", "Hiểu văn bản học thuật, văn học và sắc thái hàm ẩn tinh vi.", ["Đọc hiểu lập luận trừu tượng, chuyên ngành", "Nghe hiểu bài giảng và tranh luận nhanh", "Làm chủ ~2.000 Kanji thường dụng"], ["~10.000 từ vựng & ~2.000 Kanji", "Ngữ pháp cao cấp & văn viết cổ điển hiện đại", "Phân tích hàm ý sâu"], "Đạt >= 80% bài đánh giá N1."),
    ]
    for idx, (code, name, desc, outcomes, knowledge, criteria) in enumerate(jlpt_specs, start=1):
        levels.append({
            "language_code": "ja",
            "code": code,
            "name": name,
            "framework": "JLPT",
            "certificate_note": "Theo thang JLPT (N5 → N1). Không đồng nhất trực tiếp 1-1 với CEFR.",
            "description": desc,
            "learning_outcomes": outcomes,
            "required_knowledge": knowledge,
            "completion_criteria": criteria,
            "sort_order": idx,
        })

    # Korean — TOPIK I (Level 1-2) & TOPIK II (Level 3-6)
    topik_specs = [
        ("TOPIK 1", "TOPIK I – Level 1", "Đọc viết Hangul và giao tiếp sinh tồn cơ bản (~800 từ).", ["Đọc viết chuẩn bảng chữ cái Hangul", "Chào hỏi, mua sắm, gọi món", "Đặt câu cơ bản với đuôi -아요/어요"], ["~800 từ vựng cơ bản", "Trợ từ 은/는, 이/가, 을/를, 에/에서", "Đuôi lịch sự thân mật -아요/어요"], "Hoàn thành bài học và đạt >= 70% bài kiểm tra Level 1."),
        ("TOPIK 2", "TOPIK I – Level 2", "Giao tiếp tình huống quen thuộc như ngân hàng, bưu điện, du lịch.", ["Hỏi đường, đặt lịch hẹn, kể chuyện ngắn", "Phân biệt văn nói lịch sự & trang trọng", "Đọc hiểu thông báo ngắn"], ["1.500–2.000 từ vựng", "Thì quá khứ, tương lai, liên kết -고/-지만", "Cấu trúc đề nghị và lý do"], "Đạt >= 70% bài đánh giá Level 2."),
        ("TOPIK 3", "TOPIK II – Level 3", "Sinh hoạt độc lập tại Hàn Quốc và xử lý tình huống xã hội cơ bản.", ["Trình bày trải nghiệm và ý kiến", "Đọc đoạn văn báo chí đơn giản", "Viết đoạn văn giải thích ngắn"], ["3.000+ từ vựng xã hội", "Câu gián tiếp, điều kiện, so sánh", "Phân biệt văn nói và văn viết"], "Đạt >= 75% bài đánh giá Level 3."),
        ("TOPIK 4", "TOPIK II – Level 4", "Hiểu tin tức, công việc văn phòng và chủ đề văn hóa xã hội.", ["Đọc hiểu bài báo phổ thông", "Viết bài luận ngắn có lập luận", "Giao tiếp tự tin trong công việc"], ["4.500+ từ vựng & từ Hán-Hàn", "Ngữ pháp biểu thị nguyên nhân, tương phản", "Thành ngữ thông dụng"], "Đạt >= 75% bài đánh giá Level 4."),
        ("TOPIK 5", "TOPIK II – Level 5", "Sử dụng tiếng Hàn trong nghiên cứu và công việc chuyên môn.", ["Đọc hiểu bài phân tích kinh tế, xã hội", "Viết bài nghị luận chặt chẽ", "Nghe hiểu bài giảng đại học"], ["7.000+ từ vựng chuyên môn", "Cấu trúc văn viết trang trọng", "Sắc thái kính ngữ nâng cao"], "Đạt >= 80% bài đánh giá Level 5."),
        ("TOPIK 6", "TOPIK II – Level 6", "Sử dụng tiếng Hàn chính xác, trôi chảy trong học thuật và nghề nghiệp cao cấp.", ["Tổng hợp và phản biện thông tin phức tạp", "Viết luận chuyên sâu chuẩn xác", "Hiểu sắc thái văn hóa bản xứ"], ["10.000+ từ vựng nâng cao", "Thành ngữ bốn chữ (사자성어)", "Kiểm soát phong cách học thuật"], "Đạt >= 80% bài đánh giá Level 6."),
    ]
    for idx, (code, name, desc, outcomes, knowledge, criteria) in enumerate(topik_specs, start=1):
        levels.append({
            "language_code": "ko",
            "code": code,
            "name": name,
            "framework": "TOPIK",
            "certificate_note": "Theo thang TOPIK I (Cấp 1–2) và TOPIK II (Cấp 3–6). Không quy đổi cứng sang CEFR.",
            "description": desc,
            "learning_outcomes": outcomes,
            "required_knowledge": knowledge,
            "completion_criteria": criteria,
            "sort_order": idx,
        })

    levels.extend(_cefr_levels("fr", "CEFR (DELF/DALF)", "DELF/DALF"))
    levels.extend(_cefr_levels("de", "CEFR (Goethe-Zertifikat)", "Goethe-Zertifikat"))
    levels.extend(_cefr_levels("es", "CEFR (DELE)", "DELE"))
    return levels


# Real, self-authored curricula following Section XIV priority order
CURRICULA_SEED = [
    # 1. English A1 (Full flagship multi-module curriculum)
    {
        "slug": "en-a1-foundations",
        "language_code": "en",
        "level_code": "A1",
        "title": "English A1: Nền tảng Giao tiếp Hằng ngày",
        "description": "Giáo trình tiếng Anh A1 hoàn chỉnh giúp người mới xây nền từ vựng, ngữ pháp hiện tại đơn, đọc hiểu, nghe, nói và viết câu ngắn.",
        "learning_goals": [
            "Tự giới thiệu tên, nghề nghiệp, quê quán bằng câu hoàn chỉnh",
            "Sử dụng đúng động từ to be và thì hiện tại đơn (Present Simple)",
            "Đọc hiểu và nghe hiểu đoạn hội thoại đời sống ngắn",
            "Viết đoạn giới thiệu bản thân 5–7 câu chuẩn ngữ pháp A1",
        ],
        "estimated_hours": 18,
        "prerequisites": "Không yêu cầu kiến thức đầu vào.",
        "modules": [
            {
                "title": "Chương 1: Chào hỏi & Giới thiệu bản thân",
                "description": "Làm chủ câu chào lịch sự, động từ to be và cách giới thiệu thông tin cá nhân.",
                "objectives": ["Phân biệt am/is/are", "Hỏi đáp tên, tuổi, quốc tịch", "Luyện hội thoại gặp mặt đầu tiên"],
                "units": [
                    {
                        "title": "Unit 1.1: Làm quen & Động từ To Be",
                        "description": "Từ vựng chào hỏi và cấu trúc S + am/is/are.",
                        "lessons": [
                            {
                                "slug": "en-a1-greetings-to-be",
                                "title": "Chào hỏi & Động từ To Be (am / is / are)",
                                "skill_focus": "mixed",
                                "objective": "Nắm 6 từ vựng chào hỏi thiết yếu và chia đúng am/is/are theo chủ ngữ.",
                                "estimated_minutes": 15,
                                "content": {
                                    "vocabulary": [
                                        {"word": "hello", "reading": "/həˈloʊ/", "pos": "interjection", "meaning": "xin chào", "example": "Hello, I am Minh.", "example_vi": "Xin chào, tôi là Minh."},
                                        {"word": "student", "reading": "/ˈstuːdənt/", "pos": "noun", "meaning": "học sinh, sinh viên", "example": "She is a university student.", "example_vi": "Cô ấy là sinh viên đại học."},
                                        {"word": "teacher", "reading": "/ˈtiːtʃər/", "pos": "noun", "meaning": "giáo viên", "example": "My teacher is very kind.", "example_vi": "Giáo viên của tôi rất tốt bụng."},
                                        {"word": "from", "reading": "/frʌm/", "pos": "preposition", "meaning": "đến từ", "example": "I am from Vietnam.", "example_vi": "Tôi đến từ Việt Nam."},
                                        {"word": "nice", "reading": "/naɪs/", "pos": "adjective", "meaning": "vui, dễ mến", "example": "Nice to meet you!", "example_vi": "Rất vui được gặp bạn!"},
                                        {"word": "friend", "reading": "/frend/", "pos": "noun", "meaning": "người bạn", "example": "They are my good friends.", "example_vi": "Họ là những người bạn tốt của tôi."},
                                    ],
                                    "grammar": [
                                        {
                                            "title": "Động từ To Be ở thì hiện tại",
                                            "formula": "I + am | He/She/It + is | You/We/They + are",
                                            "usage": "Dùng để giới thiệu tên, nghề nghiệp, quốc tịch, cảm xúc và tính chất.",
                                            "examples": ["I am a student.", "He is from Hanoi.", "We are happy today."],
                                            "common_mistakes": ["Sai: I is a student → Đúng: I am a student.", "Sai: They is my friends → Đúng: They are my friends."],
                                        }
                                    ],
                                    "speaking": {
                                        "topic": "Giới thiệu bản thân khi gặp người mới",
                                        "prompts": ["What is your name?", "Where are you from?", "What do you do?"],
                                        "sample_dialogue": [
                                            "A: Hello! I am Lan. What is your name?",
                                            "B: Hi Lan! I am David. Nice to meet you.",
                                            "A: Nice to meet you too. Where are you from?",
                                            "B: I am from Canada. I am an English teacher.",
                                        ],
                                        "tips": "Giữ câu ngắn, nhấn rõ tên riêng và mỉm cười khi nói 'Nice to meet you'.",
                                    },
                                },
                                "exercises": [
                                    {
                                        "exercise_type": "multiple_choice",
                                        "prompt": "Chọn động từ to be đúng: She ___ a student from Da Nang.",
                                        "payload": {"options": ["am", "is", "are", "be"]},
                                        "correct_answer": {"value": "is"},
                                        "explanation": "Chủ ngữ 'She' (ngôi thứ 3 số ít) luôn đi với 'is'.",
                                    },
                                    {
                                        "exercise_type": "fill_blank",
                                        "prompt": "Điền 1 từ thích hợp: I ___ from Vietnam.",
                                        "payload": {"hint": "Động từ to be đi với I"},
                                        "correct_answer": {"value": "am"},
                                        "explanation": "Chủ ngữ 'I' đi với 'am': I am from Vietnam.",
                                    },
                                    {
                                        "exercise_type": "sentence_ordering",
                                        "prompt": "Sắp xếp thành câu chào hoàn chỉnh:",
                                        "payload": {"words": ["meet", "Nice", "you", "to"]},
                                        "correct_answer": {"order": ["Nice", "to", "meet", "you"]},
                                        "explanation": "Mẫu câu chuẩn khi làm quen là 'Nice to meet you'.",
                                    },
                                    {
                                        "exercise_type": "matching",
                                        "prompt": "Nối chủ ngữ với động từ to be đúng:",
                                        "payload": {"left": ["I", "He", "They"], "right": ["am", "is", "are"]},
                                        "correct_answer": {"pairs": {"I": "am", "He": "is", "They": "are"}},
                                        "explanation": "I → am; He/She/It → is; You/We/They → are.",
                                    },
                                ],
                            },
                            {
                                "slug": "en-a1-daily-routine-present-simple",
                                "title": "Thói quen hằng ngày & Hiện tại đơn (Present Simple)",
                                "skill_focus": "grammar",
                                "objective": "Nói về lịch trình hằng ngày và chia động từ ngôi thứ 3 số ít (-s/-es).",
                                "estimated_minutes": 15,
                                "content": {
                                    "vocabulary": [
                                        {"word": "wake up", "reading": "/weɪk ʌp/", "pos": "phrasal verb", "meaning": "thức dậy", "example": "I wake up at 6:30 every day.", "example_vi": "Tôi thức dậy lúc 6:30 mỗi ngày."},
                                        {"word": "breakfast", "reading": "/ˈbrekfəst/", "pos": "noun", "meaning": "bữa sáng", "example": "He eats breakfast at home.", "example_vi": "Anh ấy ăn sáng ở nhà."},
                                        {"word": "study", "reading": "/ˈstʌdi/", "pos": "verb", "meaning": "học tập", "example": "She studies English every evening.", "example_vi": "Cô ấy học tiếng Anh mỗi tối."},
                                        {"word": "work", "reading": "/wɜːrk/", "pos": "verb", "meaning": "làm việc", "example": "My father works in an office.", "example_vi": "Bố tôi làm việc ở văn phòng."},
                                    ],
                                    "grammar": [
                                        {
                                            "title": "Thì hiện tại đơn với động từ thường",
                                            "formula": "I/You/We/They + V | He/She/It + V-s/es",
                                            "usage": "Diễn tả thói quen lặp lại, lịch trình và sự thật hiển nhiên.",
                                            "examples": ["I drink coffee every morning.", "She goes to school by bus.", "He doesn't watch TV at night."],
                                            "common_mistakes": ["Sai: She study English → Đúng: She studies English (y sau phụ âm đổi thành ies).", "Sai: Does he works? → Đúng: Does he work?"],
                                        }
                                    ],
                                    "writing": {
                                        "prompt": "Viết 4–5 câu mô tả một ngày bình thường của bạn bằng thì hiện tại đơn.",
                                        "instructions": "Dùng ít nhất 3 mốc giờ (at 7:00, in the afternoon, in the evening) và động từ thường.",
                                        "sample_answer": "I wake up at 6:30 every morning. I eat breakfast at 7:00 and go to work at 7:45. In the evening, I study English for 20 minutes. I go to bed at 10:30.",
                                        "rubric": ["Chia đúng động từ hiện tại đơn", "Dùng đúng giới từ chỉ thời gian (at / in)", "Câu rõ nghĩa, không thiếu chủ ngữ"],
                                    },
                                },
                                "exercises": [
                                    {
                                        "exercise_type": "grammar_practice",
                                        "prompt": "Chọn đáp án đúng: My sister ___ English every night.",
                                        "payload": {"options": ["study", "studies", "studying", "is study"]},
                                        "correct_answer": {"value": "studies"},
                                        "explanation": "'My sister' là ngôi thứ 3 số ít, 'study' đổi y → ies thành 'studies'.",
                                    },
                                    {
                                        "exercise_type": "true_false",
                                        "prompt": "Câu sau ĐÚNG hay SAI ngữ pháp: 'Does he works on Sunday?'",
                                        "payload": {"statement": "Does he works on Sunday?"},
                                        "correct_answer": {"value": "false"},
                                        "explanation": "Sai. Sau trợ động từ 'Does', động từ chính trở về nguyên mẫu 'work'.",
                                    },
                                    {
                                        "exercise_type": "fill_blank",
                                        "prompt": "Hoàn thành câu phủ định: I ___ like cold coffee. (viết 1 từ viết tắt hoặc 2 từ)",
                                        "payload": {"hint": "do not / don't"},
                                        "correct_answer": {"accepted": ["don't", "do not"]},
                                        "explanation": "Phủ định thì hiện tại đơn với chủ ngữ 'I' dùng 'don't' hoặc 'do not'.",
                                    },
                                ],
                            },
                        ],
                    }
                ],
                "chapter_assessment": [
                    {
                        "exercise_type": "multiple_choice",
                        "prompt": "[Kiểm tra Chương 1] Chọn câu đúng hoàn toàn:",
                        "payload": {"options": ["He am from Hue.", "She goes to school at 7:00.", "They is happy.", "Does she likes tea?"]},
                        "correct_answer": {"value": "She goes to school at 7:00."},
                        "explanation": "Chỉ 'She goes to school at 7:00.' chia đúng động từ hiện tại đơn.",
                    },
                    {
                        "exercise_type": "fill_blank",
                        "prompt": "[Kiểm tra Chương 1] We ___ students at BEARLINGO.",
                        "payload": {"hint": "to be số nhiều"},
                        "correct_answer": {"value": "are"},
                        "explanation": "Chủ ngữ 'We' đi với 'are'.",
                    },
                ],
            },
            {
                "title": "Chương 2: Đọc hiểu & Nghe hiểu Đời sống",
                "description": "Rèn kỹ năng đọc đoạn văn ngắn và nghe hiểu hội thoại mua sắm, quán cà phê.",
                "objectives": ["Đọc tìm thông tin chi tiết", "Nghe hiểu giá cả và đồ uống", "Trả lời câu hỏi trắc nghiệm và đúng/sai"],
                "units": [
                    {
                        "title": "Unit 2.1: Cuối tuần & Quán cà phê",
                        "description": "Thực hành đọc hiểu và nghe hiểu tình huống thực tế.",
                        "lessons": [
                            {
                                "slug": "en-a1-reading-weekend",
                                "title": "Đọc hiểu: Cuối tuần của Nam (Nam's Weekend)",
                                "skill_focus": "reading",
                                "objective": "Đọc hiểu đoạn văn 70 từ và xác định thông tin đúng/sai.",
                                "estimated_minutes": 15,
                                "content": {
                                    "reading": {
                                        "passage": "On Saturday morning, Nam visits his grandparents with his family. They drink green tea and eat fresh fruit together. In the afternoon, Nam plays badminton with his friends in the park near his house. On Sunday, he stays at home, cleans his room, and reads an English book for thirty minutes. He loves his quiet weekends.",
                                        "translation_hint": "Sáng thứ Bảy Nam thăm ông bà; chiều chơi cầu lông ở công viên; Chủ nhật ở nhà dọn phòng và đọc sách tiếng Anh 30 phút.",
                                    },
                                    "vocabulary": [
                                        {"word": "grandparents", "reading": "/ˈɡrænperənts/", "pos": "noun", "meaning": "ông bà", "example": "I visit my grandparents on Sunday.", "example_vi": "Tôi thăm ông bà vào Chủ nhật."},
                                        {"word": "park", "reading": "/pɑːrk/", "pos": "noun", "meaning": "công viên", "example": "The park is near my house.", "example_vi": "Công viên gần nhà tôi."},
                                    ],
                                },
                                "exercises": [
                                    {
                                        "exercise_type": "reading_comprehension",
                                        "prompt": "Theo đoạn văn, Nam chơi cầu lông ở đâu?",
                                        "payload": {"options": ["At school", "In the park", "At his grandparents' house", "In his room"]},
                                        "correct_answer": {"value": "In the park"},
                                        "explanation": "Đoạn văn nêu rõ: 'Nam plays badminton with his friends in the park near his house.'",
                                    },
                                    {
                                        "exercise_type": "true_false",
                                        "prompt": "Đúng hay Sai: Nam đọc sách tiếng Anh 30 phút vào Chủ nhật.",
                                        "payload": {"statement": "Nam reads an English book for thirty minutes on Sunday."},
                                        "correct_answer": {"value": "true"},
                                        "explanation": "Đúng — 'On Sunday... reads an English book for thirty minutes.'",
                                    },
                                ],
                            },
                            {
                                "slug": "en-a1-listening-coffee-shop",
                                "title": "Nghe hiểu: Gọi đồ uống ở quán cà phê",
                                "skill_focus": "listening",
                                "objective": "Nghe hiểu câu gọi món, số lượng và giá tiền đơn giản.",
                                "estimated_minutes": 15,
                                "content": {
                                    "listening": {
                                        "audio_text": "Barista: Good morning! What would you like? Customer: Hi! I would like one iced coffee and one orange juice, please. Barista: Sure. That is five dollars in total. Customer: Here you are. Thank you!",
                                        "script": [
                                            "Barista: Good morning! What would you like?",
                                            "Customer: Hi! I would like one iced coffee and one orange juice, please.",
                                            "Barista: Sure. That is five dollars in total.",
                                            "Customer: Here you are. Thank you!",
                                        ],
                                        "speaker_notes": "Bấm nút nghe (Web Speech) để nghe giọng tiếng Anh chậm rõ rồi trả lời câu hỏi.",
                                    },
                                    "vocabulary": [
                                        {"word": "iced coffee", "reading": "/aɪst ˈkɒfi/", "pos": "noun", "meaning": "cà phê đá", "example": "One iced coffee, please.", "example_vi": "Cho tôi một cà phê đá."},
                                        {"word": "in total", "reading": "/ɪn ˈtoʊtəl/", "pos": "phrase", "meaning": "tổng cộng", "example": "It is five dollars in total.", "example_vi": "Tổng cộng là năm đô la."},
                                    ],
                                },
                                "exercises": [
                                    {
                                        "exercise_type": "listening_comprehension",
                                        "prompt": "Khách hàng gọi những đồ uống nào?",
                                        "payload": {"options": ["Two iced coffees", "One iced coffee and one orange juice", "One green tea and one cake", "One milk tea"]},
                                        "correct_answer": {"value": "One iced coffee and one orange juice"},
                                        "explanation": "Khách nói: 'I would like one iced coffee and one orange juice, please.'",
                                    },
                                    {
                                        "exercise_type": "fill_blank",
                                        "prompt": "Tổng hóa đơn là bao nhiêu đô la? (nhập số hoặc chữ tiếng Anh)",
                                        "payload": {"hint": "5 / five"},
                                        "correct_answer": {"accepted": ["5", "five"]},
                                        "explanation": "Nhân viên nói: 'That is five dollars in total.'",
                                    },
                                ],
                            },
                        ],
                    }
                ],
            },
        ],
    },
    # 2. English A2
    {
        "slug": "en-a2-everyday-past-travel",
        "language_code": "en",
        "level_code": "A2",
        "title": "English A2: Trải nghiệm Quá khứ & Du lịch",
        "description": "Phát triển khả năng kể lại chuyến đi bằng thì quá khứ đơn (Past Simple) và so sánh địa điểm.",
        "learning_goals": ["Sử dụng thành thạo Past Simple (động từ có quy tắc & bất quy tắc)", "Hỏi đường và đặt phòng khách sạn", "So sánh hơn và so sánh nhất"],
        "estimated_hours": 20,
        "prerequisites": "Đã nắm vững English A1.",
        "modules": [
            {
                "title": "Chương 1: Kể chuyện quá khứ & Chuyến đi",
                "description": "Thì quá khứ đơn và từ vựng du lịch thiết yếu.",
                "objectives": ["Chia động từ quá khứ đơn", "Đặt câu hỏi Did you...?"],
                "units": [
                    {
                        "title": "Unit 1.1: Past Simple trong du lịch",
                        "description": "Kể lại kỳ nghỉ cuối tuần vừa qua.",
                        "lessons": [
                            {
                                "slug": "en-a2-past-simple-travel",
                                "title": "Thì Quá khứ đơn (Past Simple) & Chuyến du lịch",
                                "skill_focus": "grammar",
                                "objective": "Phân biệt động từ -ed và bất quy tắc (went, saw, ate) khi kể chuyện quá khứ.",
                                "estimated_minutes": 15,
                                "content": {
                                    "vocabulary": [
                                        {"word": "itinerary", "reading": "/aɪˈtɪnəreri/", "pos": "noun", "meaning": "lịch trình chuyến đi", "example": "We planned a three-day itinerary.", "example_vi": "Chúng tôi lên lịch trình 3 ngày."},
                                        {"word": "souvenir", "reading": "/ˌsuːvəˈnɪr/", "pos": "noun", "meaning": "quà lưu niệm", "example": "I bought souvenirs for my family.", "example_vi": "Tôi mua quà lưu niệm cho gia đình."},
                                    ],
                                    "grammar": [
                                        {
                                            "title": "Thì Quá khứ đơn (Past Simple)",
                                            "formula": "S + V2/V-ed | S + didn't + V | Did + S + V?",
                                            "usage": "Diễn tả hành động đã xảy ra và kết thúc hoàn toàn trong quá khứ.",
                                            "examples": ["We visited Hoi An last month.", "She didn't take the bus; she went by train."],
                                            "common_mistakes": ["Sai: Did you went there? → Đúng: Did you go there?"],
                                        }
                                    ],
                                },
                                "exercises": [
                                    {
                                        "exercise_type": "multiple_choice",
                                        "prompt": "Last weekend, we ___ to Da Lat by bus.",
                                        "payload": {"options": ["go", "went", "gone", "going"]},
                                        "correct_answer": {"value": "went"},
                                        "explanation": "Quá khứ đơn của 'go' là 'went'.",
                                    },
                                    {
                                        "exercise_type": "fill_blank",
                                        "prompt": "Did you ___ the museum yesterday? (visit)",
                                        "payload": {"hint": "Động từ nguyên mẫu sau Did"},
                                        "correct_answer": {"value": "visit"},
                                        "explanation": "Sau 'Did', động từ luôn giữ ở dạng nguyên mẫu 'visit'.",
                                    },
                                    {
                                        "exercise_type": "sentence_ordering",
                                        "prompt": "Sắp xếp câu quá khứ đơn:",
                                        "payload": {"words": ["yesterday", "bought", "She", "souvenirs"]},
                                        "correct_answer": {"order": ["She", "bought", "souvenirs", "yesterday"]},
                                        "explanation": "Trật tự chuẩn: Chủ ngữ + Động từ + Tân ngữ + Trạng từ thời gian.",
                                    },
                                ],
                            }
                        ],
                    }
                ],
            }
        ],
    },
    # 3. English B1
    {
        "slug": "en-b1-work-opinions",
        "language_code": "en",
        "level_code": "B1",
        "title": "English B1: Công việc, Truyền thông & Quan điểm",
        "description": "Giao tiếp tự tin trong công việc, sử dụng Present Perfect và câu điều kiện loại 1–2.",
        "learning_goals": ["Phân biệt Past Simple và Present Perfect", "Nêu quan điểm và lý do thuyết phục", "Viết email công việc rõ ràng"],
        "estimated_hours": 24,
        "prerequisites": "Hoàn thành English A2.",
        "modules": [
            {
                "title": "Chương 1: Kinh nghiệm nghề nghiệp & Present Perfect",
                "description": "Nói về thành tựu và trải nghiệm kéo dài đến hiện tại.",
                "objectives": ["Dùng đúng have/has + V3 với since/for"],
                "units": [
                    {
                        "title": "Unit 1.1: Present Perfect & Workplace",
                        "description": "Ứng dụng thì hiện tại hoàn thành trong phỏng vấn.",
                        "lessons": [
                            {
                                "slug": "en-b1-present-perfect-career",
                                "title": "Present Perfect với Since / For trong công việc",
                                "skill_focus": "grammar",
                                "objective": "Phân biệt since (mốc thời gian) và for (khoảng thời gian) trong Present Perfect.",
                                "estimated_minutes": 18,
                                "content": {
                                    "vocabulary": [
                                        {"word": "deadline", "reading": "/ˈdedlaɪn/", "pos": "noun", "meaning": "hạn chót", "example": "We have met every deadline this quarter.", "example_vi": "Chúng tôi đã kịp mọi hạn chót quý này."},
                                        {"word": "collaborate", "reading": "/kəˈlæbəreɪt/", "pos": "verb", "meaning": "cộng tác", "example": "Our team collaborates with designers.", "example_vi": "Nhóm chúng tôi cộng tác với các nhà thiết kế."},
                                    ],
                                    "grammar": [
                                        {
                                            "title": "Present Perfect (Hiện tại hoàn thành)",
                                            "formula": "S + have/has + V3 (past participle)",
                                            "usage": "Dùng cho trải nghiệm không rõ mốc thời gian hoặc hành động bắt đầu trong quá khứ và còn tiếp diễn.",
                                            "examples": ["I have worked here for three years.", "She has lived in Hanoi since 2021."],
                                            "common_mistakes": ["Sai: I have worked here since 3 years → Đúng: for 3 years."],
                                        }
                                    ],
                                },
                                "exercises": [
                                    {
                                        "exercise_type": "multiple_choice",
                                        "prompt": "She has worked as a product designer ___ 2022.",
                                        "payload": {"options": ["for", "since", "during", "ago"]},
                                        "correct_answer": {"value": "since"},
                                        "explanation": "'2022' là mốc thời gian cụ thể nên dùng 'since'.",
                                    },
                                    {
                                        "exercise_type": "fill_blank",
                                        "prompt": "We have ___ (complete) the report already.",
                                        "payload": {"hint": "Quá khứ phân từ của complete"},
                                        "correct_answer": {"value": "completed"},
                                        "explanation": "Have + V3/V-ed → 'have completed'.",
                                    },
                                ],
                            }
                        ],
                    }
                ],
            }
        ],
    },
    # 4. English B2
    {
        "slug": "en-b2-argumentation",
        "language_code": "en",
        "level_code": "B2",
        "title": "English B2: Lập luận Học thuật & Chuyên nghiệp",
        "description": "Nâng cao khả năng phản biện, dùng mệnh đề nhượng bộ và câu điều kiện hỗn hợp.",
        "learning_goals": ["Xây dựng lập luận có dẫn chứng", "Sử dụng Although / Despite / Whereas chính xác"],
        "estimated_hours": 28,
        "prerequisites": "Hoàn thành English B1.",
        "modules": [
            {
                "title": "Chương 1: Liên kết lập luận & Nhượng bộ",
                "description": "Phân biệt cấu trúc nhượng bộ trong văn viết B2.",
                "objectives": ["Dùng chuẩn Although vs Despite"],
                "units": [
                    {
                        "title": "Unit 1.1: Concession Clauses",
                        "description": "Biểu đạt quan điểm đa chiều trong bài luận.",
                        "lessons": [
                            {
                                "slug": "en-b2-concession-writing",
                                "title": "Cấu trúc nhượng bộ: Although / Even though vs Despite / In spite of",
                                "skill_focus": "writing",
                                "objective": "Dùng đúng liên từ và giới từ nhượng bộ trong bài luận B2.",
                                "estimated_minutes": 20,
                                "content": {
                                    "grammar": [
                                        {
                                            "title": "Although vs Despite",
                                            "formula": "Although/Even though + Clause (S+V) | Despite/In spite of + Noun/V-ing",
                                            "usage": "Diễn tả sự tương phản giữa hai mệnh đề một cách học thuật.",
                                            "examples": ["Although remote work saves time, it can reduce team cohesion.", "Despite the tight budget, the project succeeded."],
                                            "common_mistakes": ["Sai: Despite it rained → Đúng: Despite the rain / Although it rained."],
                                        }
                                    ],
                                    "writing": {
                                        "prompt": "Viết đoạn văn ngắn (80–100 từ) bàn về ưu và nhược điểm của học trực tuyến.",
                                        "instructions": "Sử dụng ít nhất 1 câu với 'Although' và 1 câu với 'Despite'.",
                                        "sample_answer": "Although online learning offers remarkable flexibility, it demands strong self-discipline. Despite the convenience of studying from home, learners can still feel isolated without active peer interaction.",
                                        "rubric": ["Đúng cấu trúc nhượng bộ", "Ý tưởng cân bằng hai chiều", "Từ vựng chuẩn B2"],
                                    },
                                },
                                "exercises": [
                                    {
                                        "exercise_type": "multiple_choice",
                                        "prompt": "___ the heavy traffic, she arrived at the conference on time.",
                                        "payload": {"options": ["Although", "Despite", "Even though", "Whereas"]},
                                        "correct_answer": {"value": "Despite"},
                                        "explanation": "'the heavy traffic' là cụm danh từ nên phải dùng giới từ 'Despite'.",
                                    },
                                    {
                                        "exercise_type": "true_false",
                                        "prompt": "Đúng hay Sai: 'In spite of working late, he finished the proposal.'",
                                        "payload": {"statement": "In spite of working late, he finished the proposal."},
                                        "correct_answer": {"value": "true"},
                                        "explanation": "Đúng — 'In spite of' đi với V-ing ('working late').",
                                    },
                                ],
                            }
                        ],
                    }
                ],
            }
        ],
    },
    # 5. English C1
    {
        "slug": "en-c1-nuanced-discourse",
        "language_code": "en",
        "level_code": "C1",
        "title": "English C1: Diễn ngôn Chuyên sâu & Đảo ngữ",
        "description": "Làm chủ cấu trúc đảo ngữ nhấn mạnh, sắc thái học thuật và từ vựng cao cấp C1.",
        "learning_goals": ["Dùng thành thạo đảo ngữ phủ định (Not only..., Seldom...)", "Nâng cao độ chính xác sắc thái từ vựng"],
        "estimated_hours": 32,
        "prerequisites": "Hoàn thành English B2.",
        "modules": [
            {
                "title": "Chương 1: Đảo ngữ nhấn mạnh (Negative Inversion)",
                "description": "Tạo sức nặng tu từ trong bài viết và thuyết trình C1.",
                "objectives": ["Viết đúng đảo ngữ với Not only / Rarely / Seldom"],
                "units": [
                    {
                        "title": "Unit 1.1: Emphasis through Inversion",
                        "description": "Ứng dụng đảo ngữ trong báo cáo và bài luận.",
                        "lessons": [
                            {
                                "slug": "en-c1-negative-inversion",
                                "title": "Đảo ngữ phủ định: Not only... but also & Seldom / Rarely",
                                "skill_focus": "grammar",
                                "objective": "Áp dụng đảo ngữ đúng trợ động từ trong văn phong trang trọng.",
                                "estimated_minutes": 20,
                                "content": {
                                    "grammar": [
                                        {
                                            "title": "Negative Adverbial Inversion",
                                            "formula": "Not only / Seldom / Rarely / Never + Auxiliary + Subject + Main Verb",
                                            "usage": "Nhấn mạnh ý trong diễn văn, báo chí và văn viết học thuật.",
                                            "examples": ["Not only did the policy cut costs, but it also improved retention.", "Rarely have we seen such rapid adoption."],
                                            "common_mistakes": ["Sai: Not only she won → Đúng: Not only did she win."],
                                        }
                                    ],
                                },
                                "exercises": [
                                    {
                                        "exercise_type": "multiple_choice",
                                        "prompt": "Not only ___ the deadline, but the team also exceeded quality targets.",
                                        "payload": {"options": ["they met", "did they meet", "they did meet", "met they"]},
                                        "correct_answer": {"value": "did they meet"},
                                        "explanation": "Sau 'Not only' đầu câu phải đảo trợ động từ lên trước chủ ngữ: 'did they meet'.",
                                    },
                                    {
                                        "exercise_type": "fill_blank",
                                        "prompt": "Seldom ___ I encountered such a well-structured argument. (have/has)",
                                        "payload": {"hint": "Trợ động từ đi với I"},
                                        "correct_answer": {"value": "have"},
                                        "explanation": "Đảo ngữ hiện tại hoàn thành với chủ ngữ 'I': 'Seldom have I encountered...'.",
                                    },
                                ],
                            }
                        ],
                    }
                ],
            }
        ],
    },
    # 6. English C2
    {
        "slug": "en-c2-rhetoric-precision",
        "language_code": "en",
        "level_code": "C2",
        "title": "English C2: Tinh thông Ngôn ngữ & Sắc thái Tu từ",
        "description": "Tinh chỉnh diễn đạt chính xác, câu chẻ (cleft sentences) và ngôn ngữ lập luận tinh vi bậc C2.",
        "learning_goals": ["Kiểm soát sắc thái học thuật và hàm ý", "Ứng dụng câu chẻ và cấu trúc giả định cao cấp"],
        "estimated_hours": 36,
        "prerequisites": "Hoàn thành English C1.",
        "modules": [
            {
                "title": "Chương 1: Sắc thái & Cấu trúc Nhấn mạnh C2",
                "description": "Sử dụng Subjunctive và Cleft Sentences trong diễn ngôn cao cấp.",
                "objectives": ["Phân biệt sắc thái từ đồng nghĩa gần", "Dùng đúng mandative subjunctive"],
                "units": [
                    {
                        "title": "Unit 1.1: Precision & Mandative Subjunctive",
                        "description": "Diễn đạt khuyến nghị trang trọng ở bậc C2.",
                        "lessons": [
                            {
                                "slug": "en-c2-subjunctive-precision",
                                "title": "Mandative Subjunctive & Sắc thái từ vựng C2",
                                "skill_focus": "writing",
                                "objective": "Dùng chính xác thức giả định trang trọng (recommend/insist that + S + V-bare).",
                                "estimated_minutes": 20,
                                "content": {
                                    "grammar": [
                                        {
                                            "title": "Mandative Subjunctive",
                                            "formula": "insist / recommend / stipulate / it is imperative + that + S + V (bare infinitive)",
                                            "usage": "Dùng trong văn bản pháp lý, chính sách, nghị quyết và học thuật bậc C2.",
                                            "examples": ["The committee recommended that the framework be revised.", "It is imperative that every stakeholder adhere to the protocol."],
                                            "common_mistakes": ["Sai: It is vital that he submits → Chuẩn giả định C2: It is vital that he submit."],
                                        }
                                    ],
                                },
                                "exercises": [
                                    {
                                        "exercise_type": "multiple_choice",
                                        "prompt": "The board stipulated that the audit report ___ published before Friday.",
                                        "payload": {"options": ["is", "be", "was", "being"]},
                                        "correct_answer": {"value": "be"},
                                        "explanation": "Sau 'stipulated that', thức giả định trang trọng dùng động từ nguyên mẫu 'be'.",
                                    },
                                    {
                                        "exercise_type": "true_false",
                                        "prompt": "Đúng hay Sai: 'It is imperative that the applicant provide verifiable references.' dùng chuẩn mandative subjunctive.",
                                        "payload": {"statement": "It is imperative that the applicant provide verifiable references."},
                                        "correct_answer": {"value": "true"},
                                        "explanation": "Đúng — 'provide' giữ nguyên mẫu không chia -s trong thức giả định C2.",
                                    },
                                ],
                            }
                        ],
                    }
                ],
            }
        ],
    },
    # 7. Chinese HSK 1 (HSK 2.0)
    {
        "slug": "zh-hsk1-starter",
        "language_code": "zh",
        "level_code": "HSK 1",
        "title": "Tiếng Trung HSK 1 (HSK 2.0): Chào hỏi & Câu chữ 是",
        "description": "Giáo trình nhập môn chuẩn HSK 2.0 (6 cấp), học Pinyin, chào hỏi và cấu trúc khẳng định/hỏi cơ bản.",
        "learning_goals": ["Chào hỏi lịch sự bằng tiếng Trung", "Sử dụng chuẩn câu chữ 是 (shì) và trợ từ nghi vấn 吗 (ma)"],
        "estimated_hours": 16,
        "prerequisites": "Dành cho người mới bắt đầu.",
        "modules": [
            {
                "title": "Chương 1: Xin chào & Giới thiệu tên",
                "description": "Làm quen chữ Hán, Pinyin và mẫu câu giao tiếp đầu tiên.",
                "objectives": ["Đọc hiểu 你好, 谢谢, 我叫...", "Đặt câu với 是 và 吗"],
                "units": [
                    {
                        "title": "Unit 1.1: Chào hỏi & Tự giới thiệu",
                        "description": "Các từ vựng HSK 1 cốt lõi.",
                        "lessons": [
                            {
                                "slug": "zh-hsk1-greetings-shi",
                                "title": "Chào hỏi cơ bản & Câu chữ 是 (shì)",
                                "skill_focus": "mixed",
                                "objective": "Ghi nhớ 5 từ HSK 1 và đặt câu giới thiệu với 是 / 叫.",
                                "estimated_minutes": 15,
                                "content": {
                                    "vocabulary": [
                                        {"word": "你好", "reading": "nǐ hǎo", "pos": "phrase", "meaning": "xin chào", "example": "你好！很高兴认识你。", "example_vi": "Xin chào! Rất vui được quen bạn."},
                                        {"word": "谢谢", "reading": "xièxie", "pos": "verb", "meaning": "cảm ơn", "example": "谢谢你的帮助。", "example_vi": "Cảm ơn sự giúp đỡ của bạn."},
                                        {"word": "是", "reading": "shì", "pos": "verb", "meaning": "là", "example": "我是越南人。", "example_vi": "Tôi là người Việt Nam."},
                                        {"word": "学生", "reading": "xuésheng", "pos": "noun", "meaning": "học sinh, sinh viên", "example": "她是大学生。", "example_vi": "Cô ấy là sinh viên đại học."},
                                        {"word": "老师", "reading": "lǎoshī", "pos": "noun", "meaning": "giáo viên", "example": "王老师很好。", "example_vi": "Thầy/Cô Vương rất tốt."},
                                    ],
                                    "grammar": [
                                        {
                                            "title": "Câu chữ 是 và câu hỏi 吗",
                                            "formula": "Chủ ngữ + 是 + Danh từ | Câu trần thuật + 吗？",
                                            "usage": "Dùng 是 để nối danh từ (nghề nghiệp, quốc tịch); thêm 吗 cuối câu để tạo câu hỏi Có/Không.",
                                            "examples": ["我是学生。(Tôi là học sinh.)", "你是老师吗？(Bạn là giáo viên phải không?)"],
                                            "common_mistakes": ["Không dùng 是 trước tính từ đơn thuần: Sai 我是很好 → Đúng 我很好."],
                                        }
                                    ],
                                },
                                "exercises": [
                                    {
                                        "exercise_type": "multiple_choice",
                                        "prompt": "Chọn từ điền vào chỗ trống: 我 ___ 学生。(Tôi là học sinh)",
                                        "payload": {"options": ["是", "吗", "很", "不"]},
                                        "correct_answer": {"value": "是"},
                                        "explanation": "'是' (shì) có nghĩa là 'là', dùng nối chủ ngữ với danh từ '学生'.",
                                    },
                                    {
                                        "exercise_type": "fill_blank",
                                        "prompt": "Thêm 1 chữ Hán cuối câu để tạo câu hỏi: 你是老师___？",
                                        "payload": {"hint": "trợ từ nghi vấn ma"},
                                        "correct_answer": {"value": "吗"},
                                        "explanation": "Thêm '吗' (ma) vào cuối câu trần thuật để biến thành câu hỏi Có/Không.",
                                    },
                                    {
                                        "exercise_type": "matching",
                                        "prompt": "Nối chữ Hán với nghĩa tiếng Việt:",
                                        "payload": {"left": ["你好", "谢谢", "老师"], "right": ["xin chào", "cảm ơn", "giáo viên"]},
                                        "correct_answer": {"pairs": {"你好": "xin chào", "谢谢": "cảm ơn", "老师": "giáo viên"}},
                                        "explanation": "你好 (nǐ hǎo) = xin chào; 谢谢 (xièxie) = cảm ơn; 老师 (lǎoshī) = giáo viên.",
                                    },
                                ],
                            }
                        ],
                    }
                ],
            }
        ],
    },
    # 8. Japanese JLPT N5
    {
        "slug": "ja-n5-starter",
        "language_code": "ja",
        "level_code": "N5",
        "title": "Tiếng Nhật JLPT N5: Tự giới thiệu & Cấu trúc です",
        "description": "Giáo trình nhập môn JLPT N5 giúp bạn nắm mẫu câu A は B です, trợ từ cơ bản và chào hỏi lịch sự.",
        "learning_goals": ["Chào hỏi đúng ngữ cảnh Nhật Bản", "Sử dụng mẫu câu A は B です / ではありません / ですか"],
        "estimated_hours": 18,
        "prerequisites": "Nên làm quen bảng Hiragana cơ bản.",
        "modules": [
            {
                "title": "Chương 1: はじめまして & Mẫu câu です",
                "description": "Tự giới thiệu bản thân theo phép lịch sự Nhật Bản.",
                "objectives": ["Dùng đúng trợ từ は (wa) và か (ka)"],
                "units": [
                    {
                        "title": "Unit 1.1: Tự giới thiệu (じこしょうかい)",
                        "description": "Mẫu câu N5 nền tảng.",
                        "lessons": [
                            {
                                "slug": "ja-n5-intro-desu",
                                "title": "Tự giới thiệu với A は B です",
                                "skill_focus": "mixed",
                                "objective": "Giới thiệu tên, quốc tịch và nghề nghiệp với です và đặt câu hỏi với か.",
                                "estimated_minutes": 15,
                                "content": {
                                    "vocabulary": [
                                        {"word": "わたし", "reading": "watashi", "pos": "pronoun", "meaning": "tôi", "example": "わたしはミンです。", "example_vi": "Tôi là Minh."},
                                        {"word": "がくせい", "reading": "gakusei", "pos": "noun", "meaning": "học sinh, sinh viên", "example": "わたしはがくせいです。", "example_vi": "Tôi là sinh viên."},
                                        {"word": "せんせい", "reading": "sensei", "pos": "noun", "meaning": "giáo viên", "example": "たなかさんはせんせいです。", "example_vi": "Anh/Chị Tanaka là giáo viên."},
                                        {"word": "ベトナムじん", "reading": "betonamujin", "pos": "noun", "meaning": "người Việt Nam", "example": "わたしはベトナムじんです。", "example_vi": "Tôi là người Việt Nam."},
                                    ],
                                    "grammar": [
                                        {
                                            "title": "Mẫu câu danh từ A は B です",
                                            "formula": "A は B です (khẳng định) | A は B ですか (câu hỏi)",
                                            "usage": "Trợ từ chủ đề は đọc là 'wa'. Thêm か vào cuối câu để tạo câu hỏi lịch sự.",
                                            "examples": ["わたしはがくせいです。", "あなたはせんせいですか。"],
                                            "common_mistakes": ["Chú ý: trợ từ chủ đề viết là は nhưng phát âm là 'wa', không đọc 'ha'."],
                                        }
                                    ],
                                },
                                "exercises": [
                                    {
                                        "exercise_type": "multiple_choice",
                                        "prompt": "Chọn trợ từ chủ đề đúng: わたし ___ がくせいです。",
                                        "payload": {"options": ["は", "を", "へ", "と"]},
                                        "correct_answer": {"value": "は"},
                                        "explanation": "Trợ từ は (đọc là 'wa') đánh dấu chủ đề của câu.",
                                    },
                                    {
                                        "exercise_type": "fill_blank",
                                        "prompt": "Điền 1 ký tự Hiragana cuối câu hỏi: あなたはがくせいです___。",
                                        "payload": {"hint": "ka trong Hiragana"},
                                        "correct_answer": {"value": "か"},
                                        "explanation": "Thêm か (ka) vào cuối câu để tạo câu hỏi lịch sự trong tiếng Nhật.",
                                    },
                                ],
                            }
                        ],
                    }
                ],
            }
        ],
    },
    # 9. Korean TOPIK I - Level 1
    {
        "slug": "ko-topik1-starter",
        "language_code": "ko",
        "level_code": "TOPIK 1",
        "title": "Tiếng Hàn TOPIK I – Level 1: Chào hỏi & Trợ từ 은/는",
        "description": "Giáo trình nhập môn TOPIK I Cấp 1 giúp bạn giao tiếp chào hỏi và phân biệt trợ từ chủ đề 은/는.",
        "learning_goals": ["Chào hỏi lịch sự bằng 안녕하세요", "Chia đúng 은/는 và 이에요/예요 theo phụ âm cuối (받침)"],
        "estimated_hours": 16,
        "prerequisites": "Nên đọc được bảng chữ cái Hangul.",
        "modules": [
            {
                "title": "Chương 1: 안녕하세요 & Giới thiệu bản thân",
                "description": "Nền tảng câu danh từ và trợ từ chủ đề trong tiếng Hàn.",
                "objectives": ["Phân biệt 은/는 theo patchim", "Dùng đúng 이에요/예요"],
                "units": [
                    {
                        "title": "Unit 1.1: Chào hỏi & 이에요/예요",
                        "description": "Mẫu câu giao tiếp TOPIK 1 đầu tiên.",
                        "lessons": [
                            {
                                "slug": "ko-topik1-greetings-eun-neun",
                                "title": "Chào hỏi & Trợ từ 은/는 + 이에요/예요",
                                "skill_focus": "mixed",
                                "objective": "Đặt câu tự giới thiệu chính xác theo quy tắc có/không có patchim.",
                                "estimated_minutes": 15,
                                "content": {
                                    "vocabulary": [
                                        {"word": "안녕하세요", "reading": "annyeonghaseyo", "pos": "phrase", "meaning": "xin chào (lịch sự)", "example": "안녕하세요! 저는 민이에요.", "example_vi": "Xin chào! Tôi là Minh."},
                                        {"word": "학생", "reading": "haksaeng", "pos": "noun", "meaning": "học sinh, sinh viên", "example": "저는 학생이에요.", "example_vi": "Tôi là sinh viên."},
                                        {"word": "선생님", "reading": "seonsaengnim", "pos": "noun", "meaning": "giáo viên", "example": "김 선생님은 한국 사람이에요.", "example_vi": "Thầy Kim là người Hàn Quốc."},
                                        {"word": "감사합니다", "reading": "gamsahamnida", "pos": "phrase", "meaning": "cảm ơn (trang trọng)", "example": "도와주셔서 감사합니다.", "example_vi": "Cảm ơn bạn đã giúp đỡ."},
                                    ],
                                    "grammar": [
                                        {
                                            "title": "Trợ từ chủ đề 은/는 và đuôi 이에요/예요",
                                            "formula": "Có patchim + 은 / 이에요 | Không patchim + 는 / 예요",
                                            "usage": "Dùng để giới thiệu chủ đề và danh từ tương ứng ở mức lịch sự thân mật.",
                                            "examples": ["저는 학생이에요. (저 không patchim → 는; 학생 có patchim ㅇ → 이에요)", "제 이름은 수지예요. (수지 không patchim → 예요)"],
                                            "common_mistakes": ["Sai: 저는 학생예요 → Đúng: 저는 학생이에요 (vì 생 có patchim ㅇ)."],
                                        }
                                    ],
                                },
                                "exercises": [
                                    {
                                        "exercise_type": "multiple_choice",
                                        "prompt": "Chọn đuôi đúng cho '학생' (có phụ âm cuối ㅇ): 저는 학생___.",
                                        "payload": {"options": ["이에요", "예요", "은", "는"]},
                                        "correct_answer": {"value": "이에요"},
                                        "explanation": "'학생' kết thúc bằng phụ âm cuối (받침 ㅇ) nên đi với '이에요'.",
                                    },
                                    {
                                        "exercise_type": "true_false",
                                        "prompt": "Đúng hay Sai: '저' không có patchim nên đi với trợ từ '는' (저는).",
                                        "payload": {"statement": "저 + 는 = 저는"},
                                        "correct_answer": {"value": "true"},
                                        "explanation": "Đúng — danh từ không có patchim đi với 는.",
                                    },
                                ],
                            }
                        ],
                    }
                ],
            }
        ],
    },
    # 10. French CEFR A1 (DELF A1)
    {
        "slug": "fr-a1-delf-starter",
        "language_code": "fr",
        "level_code": "A1",
        "title": "Tiếng Pháp A1 (DELF A1): Salutations & Être",
        "description": "Giáo trình tiếng Pháp A1 giúp làm quen chào hỏi lịch sự, động từ être và tự giới thiệu.",
        "learning_goals": ["Phân biệt chào hỏi Bonjour / Salut", "Chia động từ être ở thì hiện tại"],
        "estimated_hours": 16,
        "prerequisites": "Dành cho người mới bắt đầu.",
        "modules": [
            {
                "title": "Chương 1: Se présenter (Tự giới thiệu)",
                "description": "Chào hỏi và động từ nền tảng être.",
                "objectives": ["Chia Je suis / Tu es / Il est"],
                "units": [
                    {
                        "title": "Unit 1.1: Salutations & Être",
                        "description": "Mẫu câu giao tiếp tiếng Pháp A1.",
                        "lessons": [
                            {
                                "slug": "fr-a1-salutations-etre",
                                "title": "Chào hỏi & Động từ Être (là)",
                                "skill_focus": "mixed",
                                "objective": "Nắm cách chào lịch sự và chia động từ être cho 6 ngôi.",
                                "estimated_minutes": 15,
                                "content": {
                                    "vocabulary": [
                                        {"word": "Bonjour", "reading": "/bɔ̃.ʒuʁ/", "pos": "interjection", "meaning": "xin chào (ban ngày)", "example": "Bonjour, je suis Linh.", "example_vi": "Xin chào, tôi là Linh."},
                                        {"word": "Merci", "reading": "/mɛʁ.si/", "pos": "interjection", "meaning": "cảm ơn", "example": "Merci beaucoup!", "example_vi": "Cảm ơn rất nhiều!"},
                                        {"word": "étudiant", "reading": "/e.ty.djɑ̃/", "pos": "noun", "meaning": "sinh viên (nam)", "example": "Je suis étudiant à Hanoï.", "example_vi": "Tôi là sinh viên ở Hà Nội."},
                                    ],
                                    "grammar": [
                                        {
                                            "title": "Động từ Être (thì hiện tại)",
                                            "formula": "Je suis | Tu es | Il/Elle est | Nous sommes | Vous êtes | Ils/Elles sont",
                                            "usage": "Dùng để giới thiệu tên, nghề nghiệp, quốc tịch và tính cách.",
                                            "examples": ["Je suis vietnamien.", "Nous sommes amis."],
                                            "common_mistakes": ["Không dùng mạo từ un/une trước nghề nghiệp đứng ngay sau être: 'Je suis étudiant' (không phải 'Je suis un étudiant')."],
                                        }
                                    ],
                                },
                                "exercises": [
                                    {
                                        "exercise_type": "multiple_choice",
                                        "prompt": "Chọn dạng đúng của động từ être: Je ___ étudiant.",
                                        "payload": {"options": ["suis", "es", "est", "sommes"]},
                                        "correct_answer": {"value": "suis"},
                                        "explanation": "Ngôi 'Je' chia động từ être thành 'suis'.",
                                    },
                                    {
                                        "exercise_type": "fill_blank",
                                        "prompt": "Điền từ chào buổi sáng/ban ngày bằng tiếng Pháp: ___, Madame!",
                                        "payload": {"hint": "B..."},
                                        "correct_answer": {"value": "Bonjour"},
                                        "explanation": "'Bonjour' là cách chào lịch sự phổ biến nhất vào ban ngày.",
                                    },
                                ],
                            }
                        ],
                    }
                ],
            }
        ],
    },
    # 11. German CEFR A1 (Goethe-Zertifikat A1)
    {
        "slug": "de-a1-goethe-starter",
        "language_code": "de",
        "level_code": "A1",
        "title": "Tiếng Đức A1 (Goethe A1): Begrüßung & Sein",
        "description": "Giáo trình tiếng Đức A1 nhập môn với chào hỏi, động từ sein và cách giới thiệu bản thân.",
        "learning_goals": ["Chào hỏi lịch sự trong tiếng Đức", "Chia động từ sein (ich bin / du bist / er ist)"],
        "estimated_hours": 16,
        "prerequisites": "Dành cho người mới bắt đầu.",
        "modules": [
            {
                "title": "Chương 1: Hallo & Sich vorstellen",
                "description": "Chào hỏi và động từ sein ở thì hiện tại.",
                "objectives": ["Chia chuẩn động từ sein", "Hỏi đáp tên và quê quán"],
                "units": [
                    {
                        "title": "Unit 1.1: Begrüßung & Sein",
                        "description": "Nền tảng giao tiếp tiếng Đức A1.",
                        "lessons": [
                            {
                                "slug": "de-a1-begruessung-sein",
                                "title": "Chào hỏi & Động từ Sein (là)",
                                "skill_focus": "mixed",
                                "objective": "Giới thiệu tên, quê quán và chia đúng động từ sein.",
                                "estimated_minutes": 15,
                                "content": {
                                    "vocabulary": [
                                        {"word": "Guten Tag", "reading": "/ˈɡuːtn̩ taːk/", "pos": "phrase", "meaning": "chào buổi trưa/ngày (lịch sự)", "example": "Guten Tag! Ich bin Anna.", "example_vi": "Xin chào! Tôi là Anna."},
                                        {"word": "Danke", "reading": "/ˈdaŋkə/", "pos": "interjection", "meaning": "cảm ơn", "example": "Danke schön!", "example_vi": "Cảm ơn nhiều!"},
                                        {"word": "kommen aus", "reading": "/ˈkɔmən aʊs/", "pos": "verb phrase", "meaning": "đến từ", "example": "Ich komme aus Vietnam.", "example_vi": "Tôi đến từ Việt Nam."},
                                    ],
                                    "grammar": [
                                        {
                                            "title": "Động từ Sein (hiện tại)",
                                            "formula": "ich bin | du bist | er/sie/es ist | wir sind | ihr seid | sie/Sie sind",
                                            "usage": "Động từ 'là' cơ bản nhất trong tiếng Đức; chú ý viết hoa danh từ và đại từ lịch sự Sie.",
                                            "examples": ["Ich bin Student.", "Woher kommen Sie?"],
                                            "common_mistakes": ["Trong tiếng Đức, mọi danh từ đều viết hoa chữ cái đầu (Student, Tag, Name)."],
                                        }
                                    ],
                                },
                                "exercises": [
                                    {
                                        "exercise_type": "multiple_choice",
                                        "prompt": "Chọn dạng đúng của động từ sein: Ich ___ aus Vietnam.",
                                        "payload": {"options": ["bin", "bist", "ist", "sind"]},
                                        "correct_answer": {"value": "bin"},
                                        "explanation": "Ngôi 'ich' đi với 'bin': Ich bin aus Vietnam.",
                                    },
                                    {
                                        "exercise_type": "fill_blank",
                                        "prompt": "Hoàn thành câu: Ich ___ aus Vietnam. (đến từ — chia động từ kommen với ich)",
                                        "payload": {"hint": "k..."},
                                        "correct_answer": {"value": "komme"},
                                        "explanation": "Động từ 'kommen' chia theo ngôi 'ich' bỏ -n thành 'komme'.",
                                    },
                                ],
                            }
                        ],
                    }
                ],
            }
        ],
    },
    # 12. Spanish CEFR A1 (DELE A1)
    {
        "slug": "es-a1-dele-starter",
        "language_code": "es",
        "level_code": "A1",
        "title": "Tiếng Tây Ban Nha A1 (DELE A1): Saludos & Ser",
        "description": "Giáo trình tiếng Tây Ban Nha A1 nhập môn với chào hỏi, động từ ser và giới thiệu bản thân.",
        "learning_goals": ["Chào hỏi bằng tiếng Tây Ban Nha", "Chia động từ ser (soy / eres / es) và phân biệt cơ bản với estar"],
        "estimated_hours": 16,
        "prerequisites": "Dành cho người mới bắt đầu.",
        "modules": [
            {
                "title": "Chương 1: Hola & Presentaciones",
                "description": "Chào hỏi và động từ ser ở thì hiện tại.",
                "objectives": ["Chia động từ ser", "Giới thiệu tên và quốc tịch"],
                "units": [
                    {
                        "title": "Unit 1.1: Saludos & Ser",
                        "description": "Mẫu câu giao tiếp DELE A1 đầu tiên.",
                        "lessons": [
                            {
                                "slug": "es-a1-saludos-ser",
                                "title": "Chào hỏi & Động từ Ser (là)",
                                "skill_focus": "mixed",
                                "objective": "Chào hỏi tự nhiên và chia động từ ser cho các ngôi cơ bản.",
                                "estimated_minutes": 15,
                                "content": {
                                    "vocabulary": [
                                        {"word": "Hola", "reading": "/ˈo.la/", "pos": "interjection", "meaning": "xin chào", "example": "¡Hola! Soy Carlos.", "example_vi": "Xin chào! Tôi là Carlos."},
                                        {"word": "Gracias", "reading": "/ˈɡɾa.sjas/", "pos": "interjection", "meaning": "cảm ơn", "example": "¡Muchas gracias!", "example_vi": "Cảm ơn rất nhiều!"},
                                        {"word": "estudiante", "reading": "/es.tuˈðjan.te/", "pos": "noun", "meaning": "học sinh, sinh viên", "example": "Soy estudiante de español.", "example_vi": "Tôi là sinh viên tiếng Tây Ban Nha."},
                                    ],
                                    "grammar": [
                                        {
                                            "title": "Động từ Ser (thì hiện tại)",
                                            "formula": "yo soy | tú eres | él/ella/usted es | nosotros somos | ellos/ustedes son",
                                            "usage": "Dùng 'ser' cho bản chất lâu dài: tên, quốc tịch, nghề nghiệp; 'estar' dùng cho trạng thái/vị trí tạm thời.",
                                            "examples": ["Soy de Vietnam.", "Ella es profesora."],
                                            "common_mistakes": ["Nhớ dùng 'ser' (soy) chứ không dùng 'estar' (estoy) khi nói quốc tịch hoặc nghề nghiệp."],
                                        }
                                    ],
                                },
                                "exercises": [
                                    {
                                        "exercise_type": "multiple_choice",
                                        "prompt": "Chọn dạng đúng của động từ ser: Yo ___ de Vietnam.",
                                        "payload": {"options": ["soy", "eres", "es", "estoy"]},
                                        "correct_answer": {"value": "soy"},
                                        "explanation": "Giới thiệu quê quán dùng động từ 'ser'; ngôi 'yo' là 'soy'.",
                                    },
                                    {
                                        "exercise_type": "fill_blank",
                                        "prompt": "Từ 'cảm ơn' trong tiếng Tây Ban Nha là gì?",
                                        "payload": {"hint": "G..."},
                                        "correct_answer": {"value": "Gracias"},
                                        "explanation": "'Gracias' nghĩa là 'cảm ơn'.",
                                    },
                                ],
                            }
                        ],
                    }
                ],
            }
        ],
    },
]


def ensure_curriculum_seeded(db: Session) -> dict[str, int]:
    """Idempotently seed languages, proficiency levels, curricula, modules, units, lessons, and exercises.

    Uses a PostgreSQL transaction-level advisory lock (pg_advisory_xact_lock) across the entire
    seed transaction so concurrent requests/workers never race or duplicate curriculum records.
    """
    _acquire_seed_xact_lock(db)
    created = {"languages": 0, "levels": 0, "curricula": 0, "lessons": 0, "exercises": 0}
    ts = now()

    # 1. Languages
    for item in LANGUAGES_SEED:
        if db.get(Language, item["code"]) is None:
            db.add(Language(**item, created_at=ts, updated_at=ts))
            created["languages"] += 1
    db.flush()

    # 2. Proficiency Levels
    level_lookup: dict[tuple[str, str], ProficiencyLevel] = {}
    existing_levels = db.scalars(select(ProficiencyLevel)).all()
    for lv in existing_levels:
        level_lookup[(lv.language_code, lv.code)] = lv

    for lv_data in _build_all_levels():
        key = (lv_data["language_code"], lv_data["code"])
        if key not in level_lookup:
            lv = ProficiencyLevel(**lv_data, created_at=ts, updated_at=ts)
            db.add(lv)
            db.flush()
            level_lookup[key] = lv
            created["levels"] += 1

    # 3. Curricula, Modules, Units, Lessons, Exercises (Part 15 + Part 16 all 41 levels)
    from app.services.curriculum_packs import EXTRA_CURRICULA_SEED, PART15_ASSESSMENT_BACKFILL

    all_curricula_seed = [*CURRICULA_SEED, *EXTRA_CURRICULA_SEED]

    for c_data in all_curricula_seed:
        existing = db.scalar(select(Curriculum).where(Curriculum.slug == c_data["slug"]))
        if existing is not None:
            # Idempotent backfill for Part 15 curricula: ensure quality_checked + unit/final assessments exist
            if not existing.quality_checked:
                existing.quality_checked = True
                existing.quality_notes = "Validated by Part 16 automated quality gate."
            bf = PART15_ASSESSMENT_BACKFILL.get(existing.slug)
            if bf:
                first_mod = db.scalar(
                    select(CurriculumModule).where(CurriculumModule.curriculum_id == existing.id).order_by(CurriculumModule.sort_order)
                )
                first_unit = (
                    db.scalar(select(CurriculumUnit).where(CurriculumUnit.module_id == first_mod.id).order_by(CurriculumUnit.sort_order))
                    if first_mod
                    else None
                )
                if first_unit is not None:
                    has_unit_test = (
                        db.scalar(
                            select(func.count(CurriculumExercise.id)).where(
                                CurriculumExercise.unit_id == first_unit.id,
                                CurriculumExercise.assessment_scope == "unit",
                            )
                        )
                        or 0
                    )
                    if has_unit_test == 0:
                        for ua_idx, ua_data in enumerate(bf.get("unit", []), start=1):
                            db.add(
                                CurriculumExercise(
                                    unit_id=first_unit.id,
                                    assessment_scope="unit",
                                    exercise_type=ua_data["exercise_type"],
                                    prompt=ua_data["prompt"],
                                    payload=ua_data.get("payload", {}),
                                    correct_answer=ua_data.get("correct_answer", {}),
                                    explanation=ua_data.get("explanation", ""),
                                    points=ua_data.get("points", 15),
                                    sort_order=ua_idx,
                                )
                            )
                            created["exercises"] += 1
                has_final = (
                    db.scalar(
                        select(func.count(CurriculumExercise.id)).where(
                            CurriculumExercise.curriculum_id == existing.id,
                            CurriculumExercise.assessment_scope == "final",
                        )
                    )
                    or 0
                )
                if has_final == 0:
                    for fa_idx, fa_data in enumerate(bf.get("final", []), start=1):
                        db.add(
                            CurriculumExercise(
                                curriculum_id=existing.id,
                                assessment_scope="final",
                                exercise_type=fa_data["exercise_type"],
                                prompt=fa_data["prompt"],
                                payload=fa_data.get("payload", {}),
                                correct_answer=fa_data.get("correct_answer", {}),
                                explanation=fa_data.get("explanation", ""),
                                points=fa_data.get("points", 20),
                                sort_order=fa_idx,
                            )
                        )
                        created["exercises"] += 1
            continue

        level = level_lookup.get((c_data["language_code"], c_data["level_code"]))
        if level is None:
            continue

        curr = Curriculum(
            slug=c_data["slug"],
            language_code=c_data["language_code"],
            level_id=level.id,
            title=c_data["title"],
            description=c_data["description"],
            learning_goals=c_data.get("learning_goals", []),
            estimated_hours=c_data.get("estimated_hours", 10),
            prerequisites=c_data.get("prerequisites", ""),
            status="published",
            quality_checked=True,
            quality_notes="Validated by Part 16 automated quality gate.",
            sort_order=level.sort_order,
            created_at=ts,
            updated_at=ts,
            published_at=ts,
        )
        db.add(curr)
        db.flush()
        created["curricula"] += 1

        bf_new = PART15_ASSESSMENT_BACKFILL.get(curr.slug, {})

        for m_idx, m_data in enumerate(c_data.get("modules", []), start=1):
            mod = CurriculumModule(
                curriculum_id=curr.id,
                title=m_data["title"],
                description=m_data.get("description", ""),
                objectives=m_data.get("objectives", []),
                sort_order=m_idx,
                created_at=ts,
                updated_at=ts,
            )
            db.add(mod)
            db.flush()

            for u_idx, u_data in enumerate(m_data.get("units", []), start=1):
                unit = CurriculumUnit(
                    module_id=mod.id,
                    title=u_data["title"],
                    description=u_data.get("description", ""),
                    sort_order=u_idx,
                )
                db.add(unit)
                db.flush()

                for l_idx, l_data in enumerate(u_data.get("lessons", []), start=1):
                    lesson = CurriculumLesson(
                        unit_id=unit.id,
                        slug=l_data["slug"],
                        title=l_data["title"],
                        skill_focus=l_data.get("skill_focus", "mixed"),
                        objective=l_data.get("objective", ""),
                        estimated_minutes=l_data.get("estimated_minutes", 15),
                        sort_order=l_idx,
                        content=l_data.get("content", {}),
                        status="published",
                        quality_checked=True,
                        quality_notes="Validated by Part 16 automated quality gate.",
                        created_at=ts,
                        updated_at=ts,
                    )
                    db.add(lesson)
                    db.flush()
                    created["lessons"] += 1

                    for e_idx, e_data in enumerate(l_data.get("exercises", []), start=1):
                        db.add(
                            CurriculumExercise(
                                lesson_id=lesson.id,
                                assessment_scope="lesson",
                                exercise_type=e_data["exercise_type"],
                                prompt=e_data["prompt"],
                                payload=e_data.get("payload", {}),
                                correct_answer=e_data.get("correct_answer", {}),
                                explanation=e_data.get("explanation", ""),
                                points=e_data.get("points", 10),
                                sort_order=e_idx,
                            )
                        )
                        created["exercises"] += 1

                # Unit Assessment
                unit_tests = u_data.get("unit_assessment") or (bf_new.get("unit", []) if m_idx == 1 and u_idx == 1 else [])
                for ua_idx, ua_data in enumerate(unit_tests, start=1):
                    db.add(
                        CurriculumExercise(
                            unit_id=unit.id,
                            assessment_scope="unit",
                            exercise_type=ua_data["exercise_type"],
                            prompt=ua_data["prompt"],
                            payload=ua_data.get("payload", {}),
                            correct_answer=ua_data.get("correct_answer", {}),
                            explanation=ua_data.get("explanation", ""),
                            points=ua_data.get("points", 15),
                            sort_order=ua_idx,
                        )
                    )
                    created["exercises"] += 1

            # Optional chapter-level assessment exercises
            for ca_idx, ca_data in enumerate(m_data.get("chapter_assessment", []), start=1):
                db.add(
                    CurriculumExercise(
                        module_id=mod.id,
                        assessment_scope="module",
                        exercise_type=ca_data["exercise_type"],
                        prompt=ca_data["prompt"],
                        payload=ca_data.get("payload", {}),
                        correct_answer=ca_data.get("correct_answer", {}),
                        explanation=ca_data.get("explanation", ""),
                        points=ca_data.get("points", 15),
                        sort_order=ca_idx,
                    )
                )
                created["exercises"] += 1

        # Final Assessment for Curriculum
        final_tests = c_data.get("final_assessment") or bf_new.get("final", [])
        for fa_idx, fa_data in enumerate(final_tests, start=1):
            db.add(
                CurriculumExercise(
                    curriculum_id=curr.id,
                    assessment_scope="final",
                    exercise_type=fa_data["exercise_type"],
                    prompt=fa_data["prompt"],
                    payload=fa_data.get("payload", {}),
                    correct_answer=fa_data.get("correct_answer", {}),
                    explanation=fa_data.get("explanation", ""),
                    points=fa_data.get("points", 20),
                    sort_order=fa_idx,
                )
            )
            created["exercises"] += 1

    db.flush()
    exp_created = sync_part16_group_expansions(db, commit=False)
    created["lessons"] += exp_created["lessons"]
    created["exercises"] += exp_created["exercises"]
    audit_fixed = _backfill_part17_quality_and_assessments(db, commit=False)
    created["exercises"] += audit_fixed["exercises"]
    p19_stats = sync_part19_en_master_curricula(db, commit=False)
    created["lessons"] += p19_stats["lessons"]
    created["exercises"] += p19_stats["exercises"]
    from sqlalchemy import inspect as sa_inspect
    from app.services.vocabulary_migration import migrate_existing_vocabulary
    from app.services.listening_packs import sync_part29_listening_and_pronunciation

    bind = db.get_bind()
    if bind is not None:
        inspector = sa_inspect(bind)
        if inspector.has_table("vocabulary_entries"):
            migrate_existing_vocabulary(db, commit=False)
        if inspector.has_table("listening_activities"):
            sync_part29_listening_and_pronunciation(db, commit=False)
    db.commit()
    return created


def _backfill_part17_quality_and_assessments(db: Session, commit: bool = True) -> dict[str, int]:
    """Idempotently backfill missing Part 15 module assessments and quality_checked flags on validated lessons."""
    from app.services.content_validator import validate_lesson
    from app.services.curriculum_packs import PART15_ASSESSMENT_BACKFILL
    from app.services.curriculum_packs.part19_en_master import PART19_EN_MASTER_CURRICULA
    from app.services.curriculum_packs.part20_en_b1_b2 import PART20_EN_B1_B2_MASTER_CURRICULA
    from app.services.curriculum_packs.part21_en_c1_c2 import PART21_EN_C1_C2_MASTER_CURRICULA
    from app.services.curriculum_packs.part32_ja_master import PART32_JA_MASTER_CURRICULA

    master_slugs = (
        set(PART19_EN_MASTER_CURRICULA)
        | set(PART20_EN_B1_B2_MASTER_CURRICULA)
        | set(PART21_EN_C1_C2_MASTER_CURRICULA)
        | set(PART32_JA_MASTER_CURRICULA)
    )
    fixed = {"lessons_checked": 0, "exercises": 0}

    # 1. Backfill module assessments defined in PART15_ASSESSMENT_BACKFILL
    #    (skip curricula managed directly by Part 19/20/21 Master Curricula to guarantee exact idempotency)
    for slug, bf in PART15_ASSESSMENT_BACKFILL.items():
        if slug in master_slugs:
            continue
        mod_items = bf.get("module") or []
        if not mod_items:
            continue
        curr = db.scalar(select(Curriculum).where(Curriculum.slug == slug))
        if curr is None:
            continue
        first_mod = db.scalar(
            select(CurriculumModule)
            .where(CurriculumModule.curriculum_id == curr.id)
            .order_by(CurriculumModule.sort_order, CurriculumModule.id)
        )
        if first_mod is None:
            continue
        existing_prompts = set(
            db.scalars(
                select(CurriculumExercise.prompt).where(
                    CurriculumExercise.module_id == first_mod.id,
                    CurriculumExercise.assessment_scope == "module",
                )
            ).all()
        )
        sort_idx = len(existing_prompts)
        for item in mod_items:
            if item["prompt"] in existing_prompts:
                continue
            sort_idx += 1
            db.add(
                CurriculumExercise(
                    module_id=first_mod.id,
                    assessment_scope="module",
                    exercise_type=item["exercise_type"],
                    prompt=item["prompt"],
                    payload=item.get("payload", {}),
                    correct_answer=item.get("correct_answer", {}),
                    explanation=item.get("explanation", ""),
                    points=item.get("points", 15),
                    sort_order=sort_idx,
                )
            )
            existing_prompts.add(item["prompt"])
            fixed["exercises"] += 1

    # 2. Mark published legacy lessons as quality_checked=True if they pass validate_lesson()
    unchecked = db.scalars(
        select(CurriculumLesson).where(
            CurriculumLesson.status == "published",
            CurriculumLesson.quality_checked.is_(False),
        )
    ).all()
    for lesson_obj in unchecked:
        if not validate_lesson(db, lesson_obj):
            lesson_obj.quality_checked = True
            if not lesson_obj.quality_notes:
                lesson_obj.quality_notes = "Validated by Part 17 automated quality audit."
            fixed["lessons_checked"] += 1

    if commit:
        db.commit()
    else:
        db.flush()
    return fixed


def sync_part16_group_expansions(db: Session, commit: bool = True) -> dict[str, int]:
    """Idempotently upsert Part 16 Groups 2-9 modules, units, lessons & assessments.

    Never modifies Group 1 (en-a1-foundations, en-a2-everyday-past-travel) and never
    deletes existing lessons or user progress.
    """
    if commit:
        _acquire_seed_xact_lock(db)
    from app.services.curriculum_packs.part16_groups import ALL_PART16_GROUP_EXPANSIONS
    from app.services.curriculum_packs.part32_ja_master import PART32_JA_MASTER_CURRICULA

    part32_master_slugs = set(PART32_JA_MASTER_CURRICULA)
    ts = now()
    created = {"modules": 0, "units": 0, "lessons": 0, "exercises": 0}

    for slug, spec in ALL_PART16_GROUP_EXPANSIONS.items():
        if slug in part32_master_slugs:
            continue
        curr = db.scalar(select(Curriculum).where(Curriculum.slug == slug))
        if curr is None:
            continue

        existing_mods = {
            m.title: m
            for m in db.scalars(select(CurriculumModule).where(CurriculumModule.curriculum_id == curr.id)).all()
        }
        next_mod_sort = max((m.sort_order for m in existing_mods.values()), default=0)

        for m_data in spec.get("modules", []):
            mod = existing_mods.get(m_data["title"])
            if mod is None:
                next_mod_sort += 1
                mod = CurriculumModule(
                    curriculum_id=curr.id,
                    title=m_data["title"],
                    description=m_data.get("description", ""),
                    objectives=m_data.get("objectives", []),
                    sort_order=next_mod_sort,
                    created_at=ts,
                    updated_at=ts,
                )
                db.add(mod)
                db.flush()
                existing_mods[mod.title] = mod
                created["modules"] += 1

            existing_units = {
                u.title: u
                for u in db.scalars(select(CurriculumUnit).where(CurriculumUnit.module_id == mod.id)).all()
            }
            next_unit_sort = max((u.sort_order for u in existing_units.values()), default=0)

            for u_data in m_data.get("units", []):
                unit = existing_units.get(u_data["title"])
                if unit is None:
                    next_unit_sort += 1
                    unit = CurriculumUnit(
                        module_id=mod.id,
                        title=u_data["title"],
                        description=u_data.get("description", ""),
                        sort_order=next_unit_sort,
                    )
                    db.add(unit)
                    db.flush()
                    existing_units[unit.title] = unit
                    created["units"] += 1

                existing_lesson_sort = (
                    db.scalar(select(func.max(CurriculumLesson.sort_order)).where(CurriculumLesson.unit_id == unit.id))
                    or 0
                )
                for l_data in u_data.get("lessons", []):
                    lesson_obj = db.scalar(select(CurriculumLesson).where(CurriculumLesson.slug == l_data["slug"]))
                    if lesson_obj is None:
                        existing_lesson_sort += 1
                        lesson_obj = CurriculumLesson(
                            unit_id=unit.id,
                            slug=l_data["slug"],
                            title=l_data["title"],
                            skill_focus=l_data.get("skill_focus", "mixed"),
                            objective=l_data.get("objective", ""),
                            estimated_minutes=l_data.get("estimated_minutes", 20),
                            sort_order=existing_lesson_sort,
                            content=l_data.get("content", {}),
                            status="published",
                            quality_checked=True,
                            quality_notes="Validated by Part 16 Group expansion quality gate.",
                            created_at=ts,
                            updated_at=ts,
                        )
                        db.add(lesson_obj)
                        db.flush()
                        created["lessons"] += 1

                        for e_idx, e_data in enumerate(l_data.get("exercises", []), start=1):
                            db.add(
                                CurriculumExercise(
                                    lesson_id=lesson_obj.id,
                                    assessment_scope="lesson",
                                    exercise_type=e_data["exercise_type"],
                                    prompt=e_data["prompt"],
                                    payload=e_data.get("payload", {}),
                                    correct_answer=e_data.get("correct_answer", {}),
                                    explanation=e_data.get("explanation", ""),
                                    points=e_data.get("points", 10),
                                    sort_order=e_idx,
                                )
                            )
                            created["exercises"] += 1

            # Idempotent module assessment upsert keyed by prompt
            existing_mod_prompts = set(
                db.scalars(
                    select(CurriculumExercise.prompt).where(
                        CurriculumExercise.module_id == mod.id,
                        CurriculumExercise.assessment_scope == "module",
                    )
                ).all()
            )
            mod_ex_sort = len(existing_mod_prompts)
            for ca_data in m_data.get("chapter_assessment", []):
                if ca_data["prompt"] in existing_mod_prompts:
                    continue
                mod_ex_sort += 1
                db.add(
                    CurriculumExercise(
                        module_id=mod.id,
                        assessment_scope="module",
                        exercise_type=ca_data["exercise_type"],
                        prompt=ca_data["prompt"],
                        payload=ca_data.get("payload", {}),
                        correct_answer=ca_data.get("correct_answer", {}),
                        explanation=ca_data.get("explanation", ""),
                        points=ca_data.get("points", 15),
                        sort_order=mod_ex_sort,
                    )
                )
                existing_mod_prompts.add(ca_data["prompt"])
                created["exercises"] += 1

        # Idempotent final assessment upsert keyed by prompt
        existing_final_prompts = set(
            db.scalars(
                select(CurriculumExercise.prompt).where(
                    CurriculumExercise.curriculum_id == curr.id,
                    CurriculumExercise.assessment_scope == "final",
                )
            ).all()
        )
        final_ex_sort = len(existing_final_prompts)
        for fa_data in spec.get("final_assessment", []):
            if fa_data["prompt"] in existing_final_prompts:
                continue
            final_ex_sort += 1
            db.add(
                CurriculumExercise(
                    curriculum_id=curr.id,
                    assessment_scope="final",
                    exercise_type=fa_data["exercise_type"],
                    prompt=fa_data["prompt"],
                    payload=fa_data.get("payload", {}),
                    correct_answer=fa_data.get("correct_answer", {}),
                    explanation=fa_data.get("explanation", ""),
                    points=fa_data.get("points", 20),
                    sort_order=final_ex_sort,
                )
            )
            existing_final_prompts.add(fa_data["prompt"])
            created["exercises"] += 1

    if commit:
        db.commit()
    else:
        db.flush()
    return created


def _upsert_scoped_exercises(
    db: Session,
    existing_rows: list[CurriculumExercise],
    desired_items: list[dict],
    *,
    assessment_scope: str,
    default_points: int,
    lesson_id: int | None = None,
    unit_id: int | None = None,
    module_id: int | None = None,
    curriculum_id: int | None = None,
) -> int:
    """Idempotently reconcile exercises for a single scope in-place without duplicates."""
    created_count = 0
    for idx, item in enumerate(desired_items, start=1):
        ex_type = item["exercise_type"]
        prompt = item["prompt"]
        payload = item.get("payload", {})
        correct_answer = item.get("correct_answer", {})
        explanation = item.get("explanation", "")
        points = item.get("points", default_points)

        if idx - 1 < len(existing_rows):
            row = existing_rows[idx - 1]
            if (
                row.exercise_type != ex_type
                or row.prompt != prompt
                or row.payload != payload
                or row.correct_answer != correct_answer
                or row.explanation != explanation
                or row.points != points
                or row.sort_order != idx
            ):
                row.exercise_type = ex_type
                row.prompt = prompt
                row.payload = payload
                row.correct_answer = correct_answer
                row.explanation = explanation
                row.points = points
                row.sort_order = idx
        else:
            db.add(
                CurriculumExercise(
                    lesson_id=lesson_id,
                    unit_id=unit_id,
                    module_id=module_id,
                    curriculum_id=curriculum_id,
                    assessment_scope=assessment_scope,
                    exercise_type=ex_type,
                    prompt=prompt,
                    payload=payload,
                    correct_answer=correct_answer,
                    explanation=explanation,
                    points=points,
                    sort_order=idx,
                )
            )
            created_count += 1

    # Remove only extra obsolete rows if any exist beyond the canonical master spec
    for extra in existing_rows[len(desired_items) :]:
        db.delete(extra)

    return created_count


def sync_part19_en_master_curricula(db: Session, commit: bool = True) -> dict[str, int]:
    """Idempotently upgrade English A1-A2 (Part 19), B1-B2 (Part 20), and C1-C2 (Part 21) into 50-lesson Master Curricula.

    - Reuses existing Module, Unit, and Legacy Lesson IDs in-place (preserving 100% of
      UserCurriculumEnrollment, UserCurriculumLessonProgress, and UserExerciseSubmission).
    - Safe to run repeatedly under PostgreSQL transaction advisory lock (0 duplicates).
    - Leaves all other 35 non-English proficiency levels untouched.
    """
    if commit:
        _acquire_seed_xact_lock(db)

    from app.services.curriculum_packs.part19_en_master import PART19_EN_MASTER_CURRICULA
    from app.services.curriculum_packs.part20_en_b1_b2 import PART20_EN_B1_B2_MASTER_CURRICULA
    from app.services.curriculum_packs.part21_en_c1_c2 import PART21_EN_C1_C2_MASTER_CURRICULA
    from app.services.curriculum_packs.part32_ja_master import PART32_JA_MASTER_CURRICULA

    all_master_curricula = {
        **PART19_EN_MASTER_CURRICULA,
        **PART20_EN_B1_B2_MASTER_CURRICULA,
        **PART21_EN_C1_C2_MASTER_CURRICULA,
        **PART32_JA_MASTER_CURRICULA,
    }

    ts = now()
    stats = {"modules": 0, "units": 0, "lessons": 0, "lessons_updated": 0, "exercises": 0}

    for curr_slug, spec in all_master_curricula.items():
        curr = db.scalar(select(Curriculum).where(Curriculum.slug == curr_slug))
        if curr is None:
            continue

        if curr_slug in PART32_JA_MASTER_CURRICULA:
            part_label = "Part 32"
        elif curr_slug in PART21_EN_C1_C2_MASTER_CURRICULA:
            part_label = "Part 21"
        elif curr_slug in PART20_EN_B1_B2_MASTER_CURRICULA:
            part_label = "Part 20"
        else:
            part_label = "Part 19"
        lesson_total = sum(
            len(u.get("lessons", []))
            for m in spec.get("modules", [])
            for u in m.get("units", [])
        )
        curr.title = spec["title"]
        curr.description = spec["description"]
        curr.learning_goals = spec["learning_goals"]
        curr.estimated_hours = spec["estimated_hours"]
        curr.prerequisites = spec["prerequisites"]
        curr.status = "published"
        curr.quality_checked = True
        curr.quality_notes = f"Validated by {part_label} Master Curriculum quality gate ({lesson_total} full lessons, 4 skills)."
        curr.updated_at = ts

        existing_mods = list(
            db.scalars(
                select(CurriculumModule)
                .where(CurriculumModule.curriculum_id == curr.id)
                .order_by(CurriculumModule.sort_order, CurriculumModule.id)
            ).all()
        )

        for m_idx, m_data in enumerate(spec.get("modules", []), start=1):
            if m_idx - 1 < len(existing_mods):
                mod = existing_mods[m_idx - 1]
                mod.title = m_data["title"]
                mod.description = m_data.get("description", "")
                mod.objectives = m_data.get("objectives", [])
                mod.sort_order = m_idx
                mod.updated_at = ts
            else:
                mod = CurriculumModule(
                    curriculum_id=curr.id,
                    title=m_data["title"],
                    description=m_data.get("description", ""),
                    objectives=m_data.get("objectives", []),
                    sort_order=m_idx,
                    created_at=ts,
                    updated_at=ts,
                )
                db.add(mod)
                db.flush()
                stats["modules"] += 1

            existing_units = list(
                db.scalars(
                    select(CurriculumUnit)
                    .where(CurriculumUnit.module_id == mod.id)
                    .order_by(CurriculumUnit.sort_order, CurriculumUnit.id)
                ).all()
            )

            for u_idx, u_data in enumerate(m_data.get("units", []), start=1):
                if u_idx - 1 < len(existing_units):
                    unit = existing_units[u_idx - 1]
                    unit.title = u_data["title"]
                    unit.description = u_data.get("description", "")
                    unit.sort_order = u_idx
                else:
                    unit = CurriculumUnit(
                        module_id=mod.id,
                        title=u_data["title"],
                        description=u_data.get("description", ""),
                        sort_order=u_idx,
                    )
                    db.add(unit)
                    db.flush()
                    stats["units"] += 1

                for l_idx, l_data in enumerate(u_data.get("lessons", []), start=1):
                    lesson_obj = db.scalar(
                        select(CurriculumLesson).where(CurriculumLesson.slug == l_data["slug"])
                    )
                    if lesson_obj is None:
                        lesson_obj = CurriculumLesson(
                            unit_id=unit.id,
                            slug=l_data["slug"],
                            title=l_data["title"],
                            skill_focus=l_data.get("skill_focus", "mixed"),
                            objective=l_data.get("objective", ""),
                            estimated_minutes=l_data.get("estimated_minutes", 18),
                            sort_order=l_idx,
                            content=l_data.get("content", {}),
                            status="published",
                            quality_checked=True,
                            quality_notes=f"Validated by {part_label} Master Curriculum quality gate.",
                            created_at=ts,
                            updated_at=ts,
                        )
                        db.add(lesson_obj)
                        db.flush()
                        stats["lessons"] += 1
                    else:
                        lesson_obj.unit_id = unit.id
                        lesson_obj.title = l_data["title"]
                        lesson_obj.skill_focus = l_data.get("skill_focus", "mixed")
                        lesson_obj.objective = l_data.get("objective", "")
                        lesson_obj.estimated_minutes = l_data.get("estimated_minutes", 18)
                        lesson_obj.sort_order = l_idx
                        lesson_obj.content = l_data.get("content", {})
                        lesson_obj.status = "published"
                        lesson_obj.quality_checked = True
                        lesson_obj.quality_notes = f"Validated by {part_label} Master Curriculum quality gate."
                        lesson_obj.updated_at = ts
                        stats["lessons_updated"] += 1

                    existing_lesson_ex = list(
                        db.scalars(
                            select(CurriculumExercise)
                            .where(
                                CurriculumExercise.lesson_id == lesson_obj.id,
                                CurriculumExercise.assessment_scope == "lesson",
                            )
                            .order_by(CurriculumExercise.sort_order, CurriculumExercise.id)
                        ).all()
                    )
                    stats["exercises"] += _upsert_scoped_exercises(
                        db,
                        existing_lesson_ex,
                        l_data.get("exercises", []),
                        assessment_scope="lesson",
                        default_points=10,
                        lesson_id=lesson_obj.id,
                    )

                existing_unit_ex = list(
                    db.scalars(
                        select(CurriculumExercise)
                        .where(
                            CurriculumExercise.unit_id == unit.id,
                            CurriculumExercise.assessment_scope == "unit",
                        )
                        .order_by(CurriculumExercise.sort_order, CurriculumExercise.id)
                    ).all()
                )
                stats["exercises"] += _upsert_scoped_exercises(
                    db,
                    existing_unit_ex,
                    u_data.get("unit_assessment", []),
                    assessment_scope="unit",
                    default_points=15,
                    unit_id=unit.id,
                )

            existing_mod_ex = list(
                db.scalars(
                    select(CurriculumExercise)
                    .where(
                        CurriculumExercise.module_id == mod.id,
                        CurriculumExercise.assessment_scope == "module",
                    )
                    .order_by(CurriculumExercise.sort_order, CurriculumExercise.id)
                ).all()
            )
            stats["exercises"] += _upsert_scoped_exercises(
                db,
                existing_mod_ex,
                m_data.get("chapter_assessment", []),
                assessment_scope="module",
                default_points=15,
                module_id=mod.id,
            )

        existing_final_ex = list(
            db.scalars(
                select(CurriculumExercise)
                .where(
                    CurriculumExercise.curriculum_id == curr.id,
                    CurriculumExercise.assessment_scope == "final",
                )
                .order_by(CurriculumExercise.sort_order, CurriculumExercise.id)
            ).all()
        )
        stats["exercises"] += _upsert_scoped_exercises(
            db,
            existing_final_ex,
            spec.get("final_assessment", []),
            assessment_scope="final",
            default_points=20,
            curriculum_id=curr.id,
        )

    if commit:
        db.commit()
    else:
        db.flush()
    return stats


sync_en_master_curricula = sync_part19_en_master_curricula


def seed_if_empty(db: Session) -> None:
    """Fast check used on startup so already-seeded databases cost a single COUNT(*)."""
    curr_count = db.scalar(select(func.count(Curriculum.id))) or 0
    lesson_count = db.scalar(select(func.count(CurriculumLesson.id))) or 0
    if curr_count < 41 or lesson_count < 453:
        ensure_curriculum_seeded(db)
        return
    from sqlalchemy import inspect as sa_inspect
    from app.models.listening import ListeningActivity
    from app.services.listening_packs import sync_part29_listening_and_pronunciation

    bind = db.get_bind()
    if bind is not None and sa_inspect(bind).has_table("listening_activities"):
        listening_count = db.scalar(select(func.count(ListeningActivity.id))) or 0
        if listening_count < 47:
            sync_part29_listening_and_pronunciation(db, commit=True)
