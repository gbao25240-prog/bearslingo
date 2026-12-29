"""Group 5: Japanese JLPT (N5-N1) Core Curriculum Expansion."""

from __future__ import annotations

from app.services.curriculum_packs.part16_groups.helpers import (
    fill,
    grammar,
    lesson,
    match_ex,
    mcq,
    tf,
    vocab,
)

GROUP5_JA_JLPT: dict[str, dict] = {
    "ja-n5-starter": {
        "modules": [
            {
                "title": "Chương 2: Trợ từ Cốt lõi (を・に・で) & Động từ Thể ます (JLPT N5)",
                "description": "Phân biệt chuẩn xác trợ từ chỉ địa điểm に vs で và chia động từ thể lịch sự ます / ません / ました.",
                "objectives": ["Phân biệt địa điểm tồn tại/đích đến (に) và nơi diễn ra hành động (で)", "Chia đúng 4 dạng thể ます ở hiện tại và quá khứ"],
                "units": [
                    {
                        "title": "Unit 2.1: Trợ từ Địa điểm & Thể ます",
                        "description": "Nền tảng câu động từ tiếng Nhật N5.",
                        "lessons": [
                            lesson(
                                "ja-n5-l01-particles-ni-de-o",
                                "Phân biệt trợ từ を・に・で trong sinh hoạt hằng ngày",
                                "grammar",
                                "Chọn đúng trợ từ tân ngữ を, đích đến/thời điểm に và nơi thực hiện hành động で.",
                                {
                                    "vocabulary": [
                                        vocab("図書館", "としょかん (toshokan)", "noun", "thư viện", "図書館で日本語を勉強します。", "Tôi học tiếng Nhật ở thư viện."),
                                        vocab("駅", "えき (eki)", "noun", "nhà ga", "毎日七時に駅へ行きます。", "Mỗi ngày tôi đến ga lúc 7 giờ."),
                                        vocab("食べる", "たべる (taberu)", "verb", "ăn", "食堂で昼ご飯を食べます。", "Tôi ăn trưa ở căng tin."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Trợ từ を・に・で (N5)",
                                            "N(tân ngữ) を V | N(thời gian cụ thể / đích đến) に V | N(nơi diễn ra hành động) で V",
                                            "Người học hay nhầm に và で: hành động tích cực (ăn, học, làm việc) tại đâu dùng で; đích đến (行きます/来ます) hoặc tồn tại (あります/います) dùng に.",
                                            ["カフェでコーヒーを飲みます。", "八時に学校に行きます。"],
                                            ["Sai: 図書館に勉強します → Đúng: 図書館で勉強します。"],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn trợ từ đúng: 'レストラン___ラーメンを食べます。'", ["に", "で", "へ", "が"], "で", "Hành động 'ăn ramen' diễn ra tại nhà hàng nên dùng trợ từ で.", "grammar_practice"),
                                    mcq("Chọn trợ từ đúng chỉ thời gian cụ thể: '毎朝六時半___起きます。'", ["で", "を", "に", "は"], "に", "Mốc giờ cụ thể (六時半) đi với trợ từ に.", "grammar_practice"),
                                    fill("きのう日本語を勉強し______。(quá khứ khẳng định lịch sự của 勉強します)", ["ました"], "Thể quá khứ khẳng định lịch sự của ます là ました.", "mashita"),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 N5] 会社___働きます (Làm việc tại công ty):", ["に", "で", "を", "へ"], "で", "Hành động làm việc (働きます) diễn ra tại công ty dùng で."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final JLPT N5] きのう映画を見___。(Hôm qua tôi đã không xem phim)", ["ます", "ました", "ません", "ませんでした"], "ませんでした", "Quá khứ phủ định lịch sự của động từ thể ます là ませんでした."),
        ],
    },
    "ja-n4-te-form-daily": {
        "modules": [
            {
                "title": "Chương 2: Thể khả năng, Xin phép & So sánh (JLPT N4)",
                "description": "Sử dụng ～てもいいですか (xin phép), ～てはいけません (cấm đoán) và thể khả năng (可能形) trong đời sống.",
                "objectives": ["Đặt câu xin phép lịch sự và diễn đạt quy định cấm đoán", "Biến đổi động từ sang thể khả năng và dùng trợ từ が"],
                "units": [
                    {
                        "title": "Unit 2.1: Xin phép, Cấm đoán & Thể khả năng",
                        "description": "Các mẫu câu giao tiếp cốt lõi bậc JLPT N4.",
                        "lessons": [
                            lesson(
                                "ja-n4-l01-permission-potential-form",
                                "Mẫu câu ～てもいいですか / ～てはいけません & Thể khả năng",
                                "grammar",
                                "Xin phép tự nhiên bằng V-て + もいいですか và nói khả năng với V(可能形).",
                                {
                                    "vocabulary": [
                                        vocab("写真", "しゃしん (shashin)", "noun", "bức ảnh", "ここで写真を撮ってもいいですか。", "Tôi chụp ảnh ở đây được không?"),
                                        vocab("漢字", "かんじ (kanji)", "noun", "chữ Hán", "ひらがなは読めますが、漢字はまだ難しいです。", "Tôi đọc được Hiragana nhưng Kanji vẫn còn khó."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Xin phép & Cấm đoán (N4)",
                                            "V-て + もいいですか (Làm ... có được không?) | V-て + はいけません (Không được phép làm ...)",
                                            "Thể khả năng (Nhóm 1: u→e+る; Nhóm 2: る→られる; する→できる; くる→こられる) thường đổi trợ từ tân ngữ を thành が.",
                                            ["ここに座ってもいいですか。", "美術館の中で写真を撮ってはいけません。"],
                                            ["Sai: 日本語を話せます (nên ưu tiên が) → Tự nhiên hơn: 日本語が話せます。"],
                                        )
                                    ],
                                },
                                [
                                    mcq("Trong bảo tàng có biển cấm chụp ảnh. Câu diễn đạt đúng quy định là:", ["写真を撮ってもいいです。", "写真を撮ってはいけません。", "写真を撮らなければなりません。", "写真を撮ることができます。"], "写真を撮ってはいけません。", "～てはいけません diễn đạt sự cấm đoán.", "grammar_practice"),
                                    mcq("Chọn thể khả năng đúng của động từ nhóm 1 書く (viết):", ["書られる", "書ける", "書くできる", "書きる"], "書ける", "Động từ nhóm 1 đổi đuôi cột う sang cột え + る: 書く (ku) → 書ける (keru).", "grammar_practice"),
                                    fill("ここで電話をかけ______いいですか。(xin phép gọi điện ở đây)", ["ても"], "Mẫu xin phép: V-て + もいいですか (かけてもいいですか).", "temo"),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 N4] 田中さんは英語___話せます。", ["を", "が", "で", "に"], "が", "Thể khả năng (話せます) chuẩn ngữ pháp dùng trợ từ が."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final JLPT N4] 明日テストがあるので、今晩勉強し___。", ["てもいいです", "てはいけません", "なければなりません", "たことがあります"], "なければなりません", "～なければなりません diễn tả nghĩa vụ 'phải làm gì'."),
        ],
    },
    "ja-n3-passive-habits": {
        "modules": [
            {
                "title": "Chương 2: Sai khiến (使役形) & Liên kết Lý do – Mục đích (JLPT N3)",
                "description": "Phân biệt thể bị động, thể sai khiến và các mẫu câu N3 hay thi: ～おかげで, ～せいで, ～ために, ～ように.",
                "objectives": ["Phân biệt sắc thái tích cực (おかげで) và tiêu cực (せいで)", "Phân biệt mục đích có ý chí (ために) với mục đích không ý chí/khả năng (ように)"],
                "units": [
                    {
                        "title": "Unit 2.1: ～おかげで vs ～せいで & ～ために vs ～ように",
                        "description": "Hai cặp ngữ pháp phân loại thí sinh kinh điển của JLPT N3.",
                        "lessons": [
                            lesson(
                                "ja-n3-l01-okagede-seide-tameni-youni",
                                "Phân biệt ～おかげで / ～せいで và ～ために / ～ように",
                                "reading",
                                "Chọn chính xác mẫu nguyên nhân tích cực/tiêu cực và mẫu chỉ mục đích trong ngữ cảnh thực tế N3.",
                                {
                                    "vocabulary": [
                                        vocab("おかげで", "okage de", "expression", "nhờ có (kết quả tốt)", "先生のおかげで、N3に合格できました。", "Nhờ có thầy/cô mà tôi đã đỗ N3."),
                                        vocab("せいで", "sei de", "expression", "tại vì (kết quả xấu)", "台風のせいで、電車が止まりました。", "Tại vì bão nên tàu điện đã dừng chạy."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "ために vs ように (Mục đích N3)",
                                            "V(ý chí - từ điển) + ために | V(khả năng / không ý chí / ない) + ように",
                                            "Cùng nghĩa 'để mà', nhưng trước ために là động từ có chủ ý (日本へ行くために), còn trước ように là động từ khả năng/phủ định (日本語が話せるように / 忘れないように).",
                                            ["留学するために、毎日貯金しています。", "忘れないように、メモを取りました。"],
                                            ["Sai: 日本語が話せるために勉強します → Đúng: 日本語が話せるように勉強します。"],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn mẫu câu đúng: '忘れない___、手帳に予定を書いておきます。'", ["ために", "ように", "せいで", "おかげで"], "ように", "Trước chỗ trống là thể phủ định 忘れない (không ý chí) nên bắt buộc dùng ように.", "grammar_practice"),
                                    mcq("Chọn mẫu câu đúng: '渋滞の___、会議に十分遅れてしまった。'", ["おかげで", "せいで", "ように", "ために"], "せいで", "Kết quả tiêu cực ('trễ họp 10 phút') do tắc đường → dùng せいで.", "grammar_practice"),
                                    tf("Đúng hay Sai: 'おかげで' chỉ dùng cho kết quả tích cực (trừ trường hợp nói mỉa mai).", "おかげで dùng cho kết quả tốt.", True, "Đúng — おかげで mang sắc thái biết ơn vì kết quả tốt đẹp."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 N3] 家族の___、新しい仕事を頑張れます。", ["せいで", "おかげで", "ように", "ばかり"], "おかげで", "Kết quả tích cực ('có thể cố gắng ở công việc mới') → おかげで."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final JLPT N3] 自分の店を持つ___、三年間アルバイトをしてお金を貯めた。", ["ように", "ために", "せいで", "わりに"], "ために", "Động từ ý chí 持つ (có/mở cửa hàng của riêng mình) đi với ために."),
        ],
    },
    "ja-n2-keigo-business": {
        "modules": [
            {
                "title": "Chương 2: Kính ngữ Thương mại (尊敬語・謙譲語) & Ngữ pháp Văn viết N2",
                "description": "Phân biệt chuẩn xác Tôn kính ngữ (nâng đối phương) với Khiêm nhường ngữ (hạ bản thân) và các mẫu liên kết N2 (～に際して, ～をもとに).",
                "objectives": ["Chọn đúng cặp kính ngữ đặc biệt (いらっしゃる/参る, ご覧になる/拝見する)", "Đọc hiểu email và thông báo doanh nghiệp Nhật bậc N2"],
                "units": [
                    {
                        "title": "Unit 2.1: Kính ngữ Công sở & Mẫu văn viết N2",
                        "description": "Tránh lỗi đảo ngược Tôn kính ngữ và Khiêm nhường ngữ trong giao tiếp công ty.",
                        "lessons": [
                            lesson(
                                "ja-n2-l01-sonkeigo-kenjougo-business",
                                "Tôn kính ngữ (尊敬語) vs Khiêm nhường ngữ (謙譲語) trong Email & Hội họp",
                                "grammar",
                                "Áp dụng đúng động từ kính ngữ đặc biệt cho hành động của khách hàng/cấp trên và hành động của bản thân.",
                                {
                                    "vocabulary": [
                                        vocab("拝見する", "はいけんする (haiken suru)", "verb (謙譲語)", "xem (khiêm nhường của 見る)", "先ほどお送りいただいた資料を拝見いたしました。", "Tôi vừa xem tài liệu quý vị gửi."),
                                        vocab("ご覧になる", "ごらんになる (goran ni naru)", "verb (尊敬語)", "xem (tôn kính của 見る)", "こちらの報告書をご覧になりましたか。", "Ngài đã xem bản báo cáo này chưa ạ?"),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Quy tắc vàng Kính ngữ N2",
                                            "Hành động của Khách/Sếp → 尊敬語 (いらっしゃる, おっしゃる, ご覧になる) | Hành động của Mình → 謙譲語 (参る, 申す, 拝見する)",
                                            "Tuyệt đối không dùng 尊敬語 cho chính bản thân mình và không dùng 謙譲語 cho hành động của khách hàng.",
                                            ["社長はもうお帰りになりました。", "明日、私が御社へ参ります。"],
                                            ["Sai: 社長が資料を拝見しました → Đúng: 社長が資料をご覧になりました。"],
                                        )
                                    ],
                                },
                                [
                                    mcq("Bạn muốn nói với khách hàng: 'Tôi đã xem email của ngài rồi ạ.' Câu kính ngữ đúng là:", ["メールをご覧になりました。", "メールを拝見いたしました。", "メールをおっしゃいました。", "メールにいらっしゃいました。"], "メールを拝見いたしました。", "Hành động xem của BẢN THÂN mình phải dùng Khiêm nhường ngữ 拝見いたしました.", "grammar_practice"),
                                    mcq("Chọn câu hỏi lịch sự hỏi cấp trên đã đọc báo cáo chưa:", ["もう報告書を拝見しましたか。", "もう報告書をご覧になりましたか。", "もう報告書を申しましたか。", "もう報告書を参りましたか。"], "もう報告書をご覧になりましたか。", "Hành động của cấp trên phải dùng Tôn kính ngữ ご覧になる.", "grammar_practice"),
                                    match_ex("Nối động từ thường với dạng Khiêm nhường ngữ (謙譲語) đúng:", {"行く": "参る", "言う": "申す", "見る": "拝見する", "聞く": "伺う"}, "4 động từ Khiêm nhường ngữ tần suất cao nhất JLPT N2."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 N2] アンケート結果___、新しいサービスを改善しました。", ["をもとに", "にかかわらず", "につれて", "に反して"], "をもとに", "～をもとに = dựa trên (kết quả khảo sát) làm nền tảng để cải tiến."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final JLPT N2] 経験の有無___、意欲のある方を歓迎します。", ["をもとに", "にかかわらず", "にとって", "を通じて"], "にかかわらず", "～にかかわらず = bất kể (có kinh nghiệm hay không)."),
        ],
    },
    "ja-n1-academic-discourse": {
        "modules": [
            {
                "title": "Chương 2: Diễn ngôn Học thuật & Ngữ pháp Cao cấp JLPT N1",
                "description": "Làm chủ các mẫu câu văn viết học thuật và phản biện sắc sảo bậc N1 (～ざるを得ない, ～をもって, ～たところで, ～いかんによって).",
                "objectives": ["Đọc hiểu sắc thái bắt buộc bất đắc dĩ (～ざるを得ない) và giả định vô ích (～たところで)", "Phân tích lập luận phức tạp trong xã luận tiếng Nhật N1"],
                "units": [
                    {
                        "title": "Unit 2.1: Ngữ pháp Văn viết Cao cấp N1",
                        "description": "Nhận diện cấu trúc tinh vi trong đề Đọc hiểu & Ngữ pháp JLPT N1.",
                        "lessons": [
                            lesson(
                                "ja-n1-l01-zaru-o-enai-tokorode",
                                "Mẫu câu N1: ～ざるを得ない (Đành phải) & ～たところで (Dù có... cũng vô ích)",
                                "reading",
                                "Phân tích đúng sắc thái phủ định hàm ẩn và lập trường tác giả trong văn bản N1.",
                                {
                                    "vocabulary": [
                                        vocab("ざるを得ない", "zaru o enai", "grammar", "buộc phải, đành phải (dù không muốn)", "予算不足のため、計画を見直さざるを得ない。", "Vì thiếu ngân sách, chúng ta buộc phải xem xét lại kế hoạch."),
                                        vocab("たところで", "ta tokoro de", "grammar", "cho dù có làm... đi nữa thì cũng không ích gì", "今さら後悔したところで、過去は変えられない。", "Giờ có hối hận đi nữa thì cũng không thể thay đổi quá khứ."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Chia động từ trước ざるを得ない (N1)",
                                            "V-ない (bỏ ない) + ざるを得ない | Ngoại lệ quan trọng: する → せざるを得ない",
                                            "Mang sắc thái bất đắc dĩ trước hoàn cảnh khách quan, thường dùng trong báo chí và báo cáo chính sách.",
                                            ["事実を認めざるを得ない。", "イベントを中止せざるを得なくなった。"],
                                            ["Sai: 中止しざるを得ない → Đúng: 中止せざるを得ない (động từ する luôn biến thành せざる)."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn dạng chia đúng của する với mẫu ～ざるを得ない: '安全上の理由から、工事を一時中断___。'", ["しざるを得ない", "せざるを得ない", "すざるを得ない", "さざるを得ない"], "せざるを得ない", "Bất quy tắc kinh điển của JLPT N1: する → せざるを得ない.", "grammar_practice"),
                                    mcq("Chọn vế sau phù hợp logic cho '今から急いで出発したところで、___。'", ["きっと間に合うだろう", "終電には間に合わないだろう", "とても楽しいに違いない", "早く着けるはずだ"], "終電には間に合わないだろう", "～たところで luôn đi với kết quả tiêu cực/vô ích ('cũng không kịp chuyến tàu cuối').", "grammar_practice"),
                                    tf("Đúng hay Sai: Mẫu '～いかんによって' mang nghĩa 'tùy thuộc vào (kết quả/tình hình...)' và thường dùng trong văn bản trang trọng.", "～いかんによって = tùy thuộc vào.", True, "Đúng — ví dụ: 交渉の結果いかんによって方針を決める."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 N1] 新しい証拠が出た以上、従来の仮説を修正___。", ["せざるを得ない", "たところで", "にかたくない", "を禁じ得ない"], "せざるを得ない", "Ngữ cảnh: Đã có bằng chứng mới nên buộc phải điều chỉnh giả thuyết cũ → 修正せざるを得ない."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final JLPT N1] どれほど優れた制度を作った___、運用する側に透明性がなければ信頼は得られない。", ["ところで", "からには", "ばかりに", "ものなら"], "ところで", "Vế sau mang nghĩa tiêu cực/không đạt hiệu quả → V-た + ところで."),
        ],
    },
}
