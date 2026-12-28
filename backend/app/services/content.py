"""Nội dung mẫu. Từ: (từ, phiên âm, loại, nghĩa, ví dụ, nghĩa ví dụ, ghi chú)."""


def q(kind, prompt, answer, why, options=()):
    return {"type": kind, "prompt": prompt, "answer": answer, "why": why, "options": list(options)}


COURSES = {
    ("en", "CEFR", "A1"): {
        "topic": "Gia đình và ăn uống",
        "words": [
            ("mother", "/ˈmʌðə(r)/", "danh từ", "mẹ", "My mother is a teacher.", "Mẹ tôi là giáo viên.", "Thân mật: mum (Anh), mom (Mỹ)."),
            ("brother", "/ˈbrʌðə(r)/", "danh từ", "anh/em trai", "I have one brother.", "Tôi có một anh (em) trai.", "Tiếng Anh không phân biệt anh và em."),
            ("water", "/ˈwɔːtə(r)/", "danh từ", "nước", "I drink water every day.", "Tôi uống nước mỗi ngày.", "Thường không đếm được."),
            ("rice", "/raɪs/", "danh từ", "cơm, gạo", "We eat rice for lunch.", "Chúng tôi ăn cơm trưa.", "Không đếm được."),
            ("eat", "/iːt/", "động từ", "ăn", "They eat at seven.", "Họ ăn lúc bảy giờ.", "Quá khứ: ate."),
        ],
        "grammar": {
            "title": "Động từ to be ở hiện tại",
            "explain": "Dùng am với I; is với he, she, it; are với you, we, they.",
            "examples": ["I am a student.", "She is happy.", "They are at home."],
            "questions": [
                q("choice", "She ___ my mother.", "is", "Chủ ngữ she đi với is.", ["am", "is", "are"]),
                q("fill", "I ___ a student.", "am", "Chủ ngữ I đi với am."),
                q("order", "Xếp câu: Họ đang ở nhà.", "they are at home", "Chủ ngữ + be + nơi chốn.", ["home", "are", "they", "at"]),
                q("translate", "Dịch sang tiếng Anh: Tôi là sinh viên.", ["i am a student", "i'm a student"], "Cần mạo từ a trước student."),
            ],
        },
    },
    ("ja", "JLPT", "N5"): {
        "topic": "Trường học và ăn uống",
        "words": [
            ("学生", "がくせい (gakusei)", "danh từ", "học sinh, sinh viên", "私は学生です。", "Tôi là sinh viên.", "Thường chỉ sinh viên, học sinh nói chung."),
            ("先生", "せんせい (sensei)", "danh từ", "giáo viên", "田中さんは先生です。", "Anh/chị Tanaka là giáo viên.", "Không dùng để tự xưng."),
            ("水", "みず (mizu)", "danh từ", "nước", "水を飲みます。", "Tôi uống nước.", "Thường là nước lạnh."),
            ("食べる", "たべる (taberu)", "động từ", "ăn", "ご飯を食べます。", "Tôi ăn cơm.", "Thể lịch sự: 食べます."),
            ("本", "ほん (hon)", "danh từ", "sách", "これは本です。", "Đây là quyển sách.", "Đếm sách dùng 冊 (さつ)."),
        ],
        "grammar": {
            "title": "Câu khẳng định A は B です",
            "explain": "は (đọc là wa) đánh dấu chủ đề, です đứng cuối câu để khẳng định lịch sự.",
            "examples": ["私は学生です。", "これは本です。"],
            "questions": [
                q("choice", "私 ___ 学生です。", "は", "Trợ từ chủ đề là は.", ["は", "を", "に"]),
                q("fill", "これは本 ___。 (kết câu lịch sự)", "です", "です kết thúc câu danh từ."),
                q("order", "Xếp câu: Tanaka là giáo viên.", "田中さん は 先生 です", "Chủ đề + は + danh từ + です.", ["です", "先生", "は", "田中さん"]),
                q("translate", "Dịch sang tiếng Nhật: Đây là quyển sách.", ["これは本です", "これはほんです"], "これ nghĩa là cái này."),
            ],
        },
    },
    ("zh", "HSK 2.0", "HSK 1"): {
        "topic": "Giới thiệu và ăn uống",
        "words": [
            ("学生", "xuésheng", "danh từ", "học sinh, sinh viên", "我是学生。", "Tôi là sinh viên.", "生 ở đây đọc thanh nhẹ."),
            ("老师", "lǎoshī", "danh từ", "giáo viên", "他是老师。", "Anh ấy là giáo viên.", "Dùng được để xưng hô."),
            ("水", "shuǐ", "danh từ", "nước", "我喝水。", "Tôi uống nước.", "Lượng từ thường dùng: 杯."),
            ("吃", "chī", "động từ", "ăn", "你吃什么？", "Bạn ăn gì?", "Uống dùng 喝."),
            ("书", "shū", "danh từ", "sách", "这是我的书。", "Đây là sách của tôi.", "Lượng từ: 本."),
        ],
        "grammar": {
            "title": "Câu với 是",
            "explain": "A 是 B nghĩa là A là B. Phủ định thêm 不 trước 是.",
            "examples": ["我是学生。", "他不是老师。"],
            "questions": [
                q("choice", "我 ___ 学生。", "是", "是 nối hai danh từ.", ["是", "吃", "很"]),
                q("fill", "他 ___ 是老师。 (phủ định)", "不", "Phủ định của 是 là 不是."),
                q("order", "Xếp câu: Đây là sách của tôi.", "这 是 我的 书", "这 + 是 + sở hữu + danh từ.", ["书", "是", "这", "我的"]),
                q("translate", "Dịch sang tiếng Trung: Tôi là sinh viên.", ["我是学生"], "Chủ ngữ + 是 + danh từ."),
            ],
        },
    },
}

for course in COURSES.values():
    pairs = course["words"][:3]
    course["grammar"]["questions"].append(q(
        "match", "Ghép từ với nghĩa.", [w[3] for w in pairs], "Xem lại thẻ từ vựng.", [w[0] for w in pairs]))

WORDS = {f"{key[0]}:{w[0]}": key for key, c in COURSES.items() for w in c["words"]}
