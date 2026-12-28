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
    ("en", "CEFR", "A2"): {
        "topic": "Du lịch và di chuyển",
        "words": [
            ("ticket", "/ˈtɪkɪt/", "danh từ", "vé", "I bought a train ticket.", "Tôi đã mua vé tàu.", "Dùng cho tàu, xe, máy bay, phim."),
            ("station", "/ˈsteɪʃn/", "danh từ", "nhà ga, trạm", "The station is near my hotel.", "Nhà ga ở gần khách sạn của tôi.", "train station: ga tàu."),
            ("luggage", "/ˈlʌɡɪdʒ/", "danh từ", "hành lý", "My luggage is heavy.", "Hành lý của tôi rất nặng.", "Danh từ không đếm được."),
            ("arrive", "/əˈraɪv/", "động từ", "đến nơi", "We arrived at nine.", "Chúng tôi đã đến lúc chín giờ.", "arrive at (địa điểm nhỏ), arrive in (thành phố)."),
            ("hotel", "/həʊˈtel/", "danh từ", "khách sạn", "They stayed at a small hotel.", "Họ đã ở một khách sạn nhỏ.", "check in: nhận phòng."),
        ],
        "grammar": {
            "title": "Thì quá khứ đơn (Past Simple)",
            "explain": "Dùng động từ V-ed hoặc dạng bất quy tắc (went, bought, stayed) để kể việc đã kết thúc trong quá khứ.",
            "examples": ["We arrived at nine.", "I bought a train ticket yesterday."],
            "questions": [
                q("choice", "Yesterday we ___ to the station.", "went", "Quá khứ của go là went.", ["go", "went", "gone"]),
                q("fill", "She ___ at a small hotel last week. (stay)", "stayed", "Động từ có quy tắc thêm -ed."),
                q("order", "Xếp câu: Tôi đã mua một vé tàu.", "i bought a train ticket", "Chủ ngữ + V2 + tân ngữ.", ["ticket", "bought", "i", "train", "a"]),
                q("translate", "Dịch sang tiếng Anh: Chúng tôi đã đến lúc chín giờ.", ["we arrived at nine", "we arrived at 9"], "Quá khứ của arrive là arrived."),
            ],
        },
    },
    ("en", "CEFR", "B1"): {
        "topic": "Công việc và thói quen",
        "words": [
            ("deadline", "/ˈdedlaɪn/", "danh từ", "hạn chót", "We must meet the deadline.", "Chúng tôi phải hoàn thành đúng hạn.", "miss a deadline: trễ hạn."),
            ("colleague", "/ˈkɒliːɡ/", "danh từ", "đồng nghiệp", "My colleague helped me finish the report.", "Đồng nghiệp đã giúp tôi xong báo cáo.", "Dùng trong môi trường công sở."),
            ("schedule", "/ˈʃedjuːl/", "danh từ", "lịch trình", "My schedule is very tight today.", "Lịch trình hôm nay của tôi rất kín.", "on schedule: đúng tiến độ."),
            ("improve", "/ɪmˈpruːv/", "động từ", "cải thiện", "Daily practice helps you improve.", "Luyện tập mỗi ngày giúp bạn tiến bộ.", "Danh từ: improvement."),
            ("prepare", "/prɪˈpeə(r)/", "động từ", "chuẩn bị", "She prepared for the meeting.", "Cô ấy đã chuẩn bị cho cuộc họp.", "prepare for + danh từ."),
        ],
        "grammar": {
            "title": "Thì hiện tại hoàn thành với since và for",
            "explain": "Dùng have/has + V3 để diễn tả hành động bắt đầu trong quá khứ và kéo dài đến hiện tại. Dùng since với mốc thời gian, for với khoảng thời gian.",
            "examples": ["I have worked here since 2022.", "She has studied English for three years."],
            "questions": [
                q("choice", "I have worked with this colleague ___ 2022.", "since", "since đi với mốc thời gian cụ thể.", ["since", "for", "during"]),
                q("fill", "She ___ improved her English a lot. (have/has)", "has", "Chủ ngữ she đi với has."),
                q("order", "Xếp câu: Chúng tôi đã chuẩn bị cho cuộc họp.", "we have prepared for the meeting", "Chủ ngữ + have + V3 + giới từ.", ["meeting", "have", "we", "the", "prepared", "for"]),
                q("translate", "Dịch sang tiếng Anh: Tôi đã làm việc ở đây hai năm.", ["i have worked here for two years", "i have worked here for 2 years"], "Khoảng thời gian dùng for."),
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
    ("ja", "JLPT", "N4"): {
        "topic": "Đi lại và kế hoạch",
        "words": [
            ("駅", "えき (eki)", "danh từ", "nhà ga", "駅まで歩きます。", "Tôi đi bộ đến nhà ga.", "Dùng cho ga tàu điện."),
            ("電車", "でんしゃ (densha)", "danh từ", "tàu điện", "電車に乗ります。", "Tôi lên tàu điện.", "Đi bằng phương tiện dùng で."),
            ("切符", "きっぷ (kippu)", "danh từ", "vé tàu/xe", "切符を買いました。", "Tôi đã mua vé.", "買う: mua."),
            ("旅行", "りょこう (ryokou)", "danh từ", "du lịch", "日本へ旅行したいです。", "Tôi muốn đi du lịch Nhật Bản.", "Danh động từ: 旅行する."),
            ("約束", "やくそく (yakusoku)", "danh từ", "cuộc hẹn, lời hứa", "友達と約束があります。", "Tôi có hẹn với bạn.", "約束を守る: giữ lời hứa."),
        ],
        "grammar": {
            "title": "Diễn tả mong muốn với V-たいです",
            "explain": "Bỏ ます ở động từ thể lịch sự rồi thêm たいです để nói bản thân muốn làm gì.",
            "examples": ["日本へ行きたいです。", "切符を買いたいです。"],
            "questions": [
                q("choice", "日本へ旅行し ___ です。", "たい", "V-ます bỏ ます + たい để chỉ mong muốn.", ["たい", "ながら", "ので"]),
                q("fill", "駅まで歩き ___ です。 (muốn đi bộ)", "たい", "歩きます -> 歩きたい."),
                q("order", "Xếp câu: Tôi muốn mua vé.", "切符 を 買いたい です", "Tân ngữ + を + V-たい + です.", ["です", "買いたい", "を", "切符"]),
                q("translate", "Dịch sang tiếng Nhật: Tôi muốn đi Nhật Bản.", ["日本へ行きたいです", "にほんへいきたいです"], "行きます -> 行きたいです."),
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
    ("zh", "HSK 2.0", "HSK 2"): {
        "topic": "Thời tiết và mua sắm",
        "words": [
            ("天气", "tiānqì", "danh từ", "thời tiết", "今天天气很好。", "Hôm nay thời tiết rất đẹp.", "Hỏi thời tiết: 天气怎么样？"),
            ("准备", "zhǔnbèi", "động từ", "chuẩn bị", "我准备去旅游。", "Tôi chuẩn bị đi du lịch.", "Có thể cộng động từ phía sau."),
            ("便宜", "piányi", "tính từ", "rẻ", "这件衣服很便宜。", "Cái áo này rất rẻ.", "Trái nghĩa: 贵 (đắt)."),
            ("旅游", "lǚyóu", "động từ", "du lịch", "我们想去北京旅游。", "Chúng tôi muốn đi Bắc Kinh du lịch.", "去 + địa điểm + 旅游."),
            ("运动", "yùndòng", "động từ", "tập thể thao", "我每天早上运动。", "Tôi tập thể thao mỗi sáng.", "Cũng dùng như danh từ."),
        ],
        "grammar": {
            "title": "Trợ từ động thái 了",
            "explain": "Đặt 了 sau động từ hoặc cuối câu để diễn tả hành động đã hoàn thành hoặc có sự thay đổi.",
            "examples": ["我买了一本书。", "天气冷了。"],
            "questions": [
                q("choice", "我昨天去旅游 ___。", "了", "了 biểu thị hành động đã xảy ra.", ["了", "吗", "呢"]),
                q("fill", "他买 ___ 一件便宜的衣服。", "了", "Đặt 了 ngay sau động từ 买."),
                q("order", "Xếp câu: Hôm nay thời tiết rất đẹp.", "今天 天气 很 好", "Thời gian + chủ ngữ + 很 + tính từ.", ["好", "天气", "今天", "很"]),
                q("translate", "Dịch sang tiếng Trung: Tôi chuẩn bị đi du lịch.", ["我准备去旅游"], "准备 + 去 + 旅游."),
            ],
        },
    },
}

for course in COURSES.values():
    pairs = course["words"][:3]
    course["grammar"]["questions"].append(q(
        "match", "Ghép từ với nghĩa.", [w[3] for w in pairs], "Xem lại thẻ từ vựng.", [w[0] for w in pairs]))

WORDS = {f"{key[0]}:{w[0]}": key for key, c in COURSES.items() for w in c["words"]}
