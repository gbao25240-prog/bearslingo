"""JLPT N5 Master Curriculum — Module 1: Japanese Writing System & Pronunciation Foundations.

Structure: 2 Units × 5 Lessons = 10 Full Master Lessons + 2 Unit Assessments + Module 1 Assessment.
Covers:
- Unit 1.1: All 46 Hiragana + Dakuten/Handakuten/Yōon/Sokuon/Long Vowels + Mora Pronunciation + Reading/Writing.
- Unit 1.2: All 46 Katakana + Confusable Pairs + ー + Foreign Combinations + Mixed Kana Reading + Kana Mastery Check.
"""

from __future__ import annotations

from app.services.curriculum_packs.part32_ja_master.helpers import (
    j_fill,
    j_grammar,
    j_lesson,
    j_listening,
    j_match,
    j_mcq,
    j_order,
    j_pedagogy,
    j_reading,
    j_speaking,
    j_tf,
    j_vocab,
    j_writing,
)

JA_N5_MODULE_1: dict = {
    "title": "Chương 1: Nền tảng Hệ chữ Kana & Phát âm Tiếng Nhật",
    "description": (
        "Làm chủ trọn vẹn 46 chữ Hiragana, 46 chữ Katakana, âm đục, bán đục, ảo âm, âm ngắt, trường âm "
        "và nhịp phát âm mora để đọc tiếng Nhật tự tin không lệ thuộc Romaji."
    ),
    "objectives": [
        "Nhận diện và đọc đúng trọn bộ 46 chữ Hiragana cùng các quy tắc biến âm và âm ngắt.",
        "Nhận diện và đọc đúng trọn bộ 46 chữ Katakana, dấu trường âm ー và từ vay mượn thông dụng.",
        "Phát âm chuẩn 5 nguyên âm, trường âm, âm ngắt và âm mũi ん theo nhịp mora đều nhau.",
    ],
    "units": [
        # =====================================================================
        # UNIT 1.1: HIRAGANA COMPLETE & MORA PRONUNCIATION (5 LESSONS)
        # =====================================================================
        {
            "title": "Unit 1.1: Bảng chữ mềm Hiragana trọn bộ & Nhịp Mora",
            "description": "46 chữ Hiragana cơ bản, âm đục, bán đục, ảo âm, âm ngắt っ, trường âm và luyện phát âm mora.",
            "lessons": [
                j_lesson(
                    "ja-n5-u1-l1-hiragana-basic-1",
                    "Bài 1.1: Hiragana cơ bản Phần 1 (あ～の · 25 chữ) & 5 nguyên âm",
                    "vocabulary",
                    "Nhận diện và đọc đúng 25 chữ Hiragana đầu tiên (hàng あ, か, さ, た, な) cùng 5 nguyên âm chuẩn tiếng Nhật.",
                    {
                        "introduction": (
                            "Hiragana (ひらがな) là bảng chữ mềm dùng cho từ thuần Nhật, trợ từ và đuôi chia ngữ pháp. "
                            "Tiếng Nhật có đúng 5 nguyên âm ngắn: あ (a), い (i), う (u), え (e), お (o). "
                            "Người Việt cần đặc biệt lưu ý âm う: môi thả lỏng hơi dẹt, không chu tròn môi mạnh như chữ u tiếng Việt."
                        ),
                        "learning_objectives": [
                            "Đọc chuẩn 5 hàng đầu tiên: あいうえお, かきくけこ, さしすせそ, たちつてと, なにぬねの.",
                            "Phát âm đúng 3 âm ngoại lệ quan trọng: し (shi), ち (chi), つ (tsu).",
                            "Ghép đọc ngay 8 từ thuần Nhật 2–3 nhịp không cần nhìn Romaji.",
                        ],
                        "kana_table": [
                            {"row": "あ (Nguyên âm)", "chars": ["あ a", "い i", "う u", "え e", "お o"]},
                            {"row": "か (Hàng K)", "chars": ["か ka", "き ki", "く ku", "け ke", "こ ko"]},
                            {"row": "さ (Hàng S)", "chars": ["さ sa", "し shi", "す su", "せ se", "そ so"]},
                            {"row": "た (Hàng T)", "chars": ["た ta", "ち chi", "つ tsu", "て te", "と to"]},
                            {"row": "な (Hàng N)", "chars": ["な na", "に ni", "ぬ nu", "ね ne", "の no"]},
                        ],
                        "vocabulary": [
                            j_vocab("あい", "あい", "ai", "noun", "tình yêu", "あいが たいせつ です。", "Tình yêu thương rất quan trọng."),
                            j_vocab("いえ", "いえ", "ie", "noun", "ngôi nhà", "あそこは わたしの いえ です。", "Đằng kia là nhà của tôi."),
                            j_vocab("うえ", "うえ", "ue", "noun", "phía trên", "つくえの うえ に ほんが あります。", "Trên bàn có quyển sách."),
                            j_vocab("あおい", "あおい", "aoi", "adjective", "màu xanh dương", "きょうの そらは あおい です。", "Bầu trời hôm nay màu xanh."),
                            j_vocab("かさ", "かさ", "kasa", "noun", "cái ô (dù)", "あめの ひに かさを もちます。", "Ngày mưa tôi mang theo ô."),
                            j_vocab("すし", "すし", "sushi", "noun", "món sushi", "わたしは すしが すき です。", "Tôi thích món sushi."),
                            j_vocab("つき", "つき", "tsuki", "noun", "mặt trăng", "こんやの つきは きれい です。", "Mặt trăng tối nay rất đẹp."),
                            j_vocab("ねこ", "ねこ", "neko", "noun", "con mèo", "しろい ねこが います。", "Có một chú mèo trắng."),
                        ],
                        "grammar": [
                            j_grammar(
                                "5 nguyên âm chuẩn & 3 âm ngoại lệ hàng さ・た",
                                "あ(a) い(i) う(u) え(e) お(o) | し=shi · ち=chi · つ=tsu",
                                "Mỗi chữ Hiragana biểu thị đúng một nhịp mora có trường độ bằng nhau. Riêng hàng さ có し (shi), hàng た có ち (chi) và つ (tsu).",
                                [
                                    "いけ (ike — cái ao): 2 nhịp đều nhau い・け.",
                                    "くつ (kutsu — đôi giày): bật nhẹ đầu lưỡi ở âm つ.",
                                    "なつ (natsu — mùa hè): な・つ.",
                                ],
                                [
                                    "Lỗi thường gặp: đọc つ thành tu hoặc su → Đúng: đặt đầu lưỡi sau răng trên rồi bật hơi tsu.",
                                    "Lỗi thường gặp: đọc う quá tròn môi → Đúng: giữ hai môi thả lỏng, hơi kéo nhẹ về hai bên.",
                                ],
                            )
                        ],
                        "listening": j_listening(
                            ["あ、い、う、え、お。", "かさ、すし、つき、ねこ。", "あおい かさ です。"],
                            ["A, i, u, e, o.", "Cái ô, sushi, mặt trăng, con mèo.", "Là chiếc ô màu xanh."],
                            "Nghe chậm ở tốc độ 0.75x và vỗ tay theo từng chữ để cảm nhận nhịp mora đều nhau.",
                            ["あおい かさ (chiếc ô xanh)", "つき (mặt trăng)", "ねこ (con mèo)"],
                        ),
                        "summary": [
                            "25 chữ đầu tiên gồm 5 hàng あ・か・さ・た・な.",
                            "Phân biệt kỹ các cặp dễ nhầm nét: あ với お, き với さ, ち với さ, ぬ với ね.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc to từng hàng 3 lượt theo nhịp 1-2-3-4-5 đều nhau.",
                                "Che cột Romaji và đọc thẳng mặt chữ của 8 từ vựng mẫu.",
                            ],
                            "Mẫu ghép vần: つ (tsu) + き (ki) → つき (mặt trăng, 2 nhịp đều).",
                            "Tự viết tay mỗi chữ 5 lần trên giấy ô ly và đọc to 5 từ bất kỳ: いえ, かさ, くつ, すし, ねこ.",
                            ["Đọc đúng し=shi, ち=chi, つ=tsu không nhầm sang si/ti/tu.", "Không chu môi quá mạnh khi phát âm う."],
                            "Điểm khởi đầu của toàn bộ giáo trình Tiếng Nhật JLPT N5.",
                            "Bài 1.2 hoàn thiện 21 chữ Hiragana còn lại từ hàng は đến ん.",
                        ),
                    },
                    [
                        j_mcq("Chữ Hiragana 「し」 được đọc là gì?", ["shi", "chi", "tsu", "ki"], "shi", "「し」 thuộc hàng さ (さ・し・す・せ・そ) và đọc là shi."),
                        j_mcq("Từ 「つき」 có nghĩa là gì?", ["mặt trăng", "con mèo", "cái ô", "ngôi nhà"], "mặt trăng", "つき (tsuki) là mặt trăng; ねこ là mèo, かさ là ô, いえ là nhà."),
                        j_match("Nối chữ Hiragana với cách đọc tương ứng:", {"つ": "tsu", "ち": "chi", "ね": "ne", "け": "ke"}, "つ=tsu, ち=chi, ね=ne, け=ke."),
                        j_fill("Viết cách đọc Romaji của từ 「ねこ」 (con mèo):", ["neko"], "ね (ne) + こ (ko) = neko (con mèo).", hint="2 âm tiết từ hàng な và hàng か"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u1-l2-hiragana-basic-2",
                    "Bài 1.2: Hiragana cơ bản Phần 2 (は～ん · 21 chữ) & Âm mũi ん",
                    "vocabulary",
                    "Hoàn thành trọn bộ 46 chữ Hiragana cơ bản (hàng は, ま, や, ら, わ, ん), phân biệt trợ từ は・を và nắm chắc nhịp âm mũi ん.",
                    {
                        "introduction": (
                            "21 chữ còn lại hoàn thiện đủ 46 chữ Hiragana cơ bản. Chú ý 3 đặc điểm phát âm quan trọng: "
                            "ふ (fu) thổi hơi nhẹ qua khe hai môi, hàng ら (ra ri ru re ro) chạm nhẹ đầu lưỡi lên lợi trên như nửa r nửa l, "
                            "và ん (n) đứng cuối âm tiết nhưng chiếm trọn một nhịp mora riêng."
                        ),
                        "learning_objectives": [
                            "Nhận diện và đọc đúng 21 chữ từ は đến ん.",
                            "Phân biệt chữ は (đọc wa khi làm trợ từ chủ đề) và chữ を (đọc o khi làm trợ từ tân ngữ).",
                            "Giữ đủ 1 nhịp mora cho âm mũi ん trong từ ほん, せん, にほん.",
                        ],
                        "kana_table": [
                            {"row": "は (Hàng H)", "chars": ["は ha", "ひ hi", "ふ fu", "へ he", "ほ ho"]},
                            {"row": "ま (Hàng M)", "chars": ["ま ma", "み mi", "む mu", "め me", "も mo"]},
                            {"row": "や (Hàng Y)", "chars": ["や ya", "ゆ yu", "よ yo"]},
                            {"row": "ら (Hàng R)", "chars": ["ら ra", "り ri", "る ru", "れ re", "ろ ro"]},
                            {"row": "わ・ん", "chars": ["わ wa", "を o (wo)", "ん n"]},
                        ],
                        "vocabulary": [
                            j_vocab("はな", "はな", "hana", "noun", "bông hoa / cái mũi", "きれいな はなが あります。", "Có bông hoa rất đẹp."),
                            j_vocab("ふゆ", "ふゆ", "fuyu", "noun", "mùa đông", "ふゆは さむい です。", "Mùa đông thì lạnh."),
                            j_vocab("やま", "やま", "yama", "noun", "ngọn núi", "たかい やまが みえます。", "Có thể nhìn thấy ngọn núi cao."),
                            j_vocab("ゆめ", "ゆめ", "yume", "noun", "giấc mơ", "わたしの ゆめは せんせい です。", "Ước mơ của tôi là làm giáo viên."),
                            j_vocab("そら", "そら", "sora", "noun", "bầu trời", "あおい そらを みます。", "Tôi ngắm nhìn bầu trời xanh."),
                            j_vocab("わたし", "わたし", "watashi", "pronoun", "tôi", "わたしは がくせい です。", "Tôi là sinh viên."),
                            j_vocab("ほん", "ほん", "hon", "noun", "quyển sách", "まいにち ほんを よみます。", "Mỗi ngày tôi đọc sách."),
                            j_vocab("にほん", "にほん", "nihon", "noun", "Nhật Bản", "にほんは きれいな くに です。", "Nhật Bản là một đất nước đẹp."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Cách đọc đặc biệt của trợ từ は・へ・を & Âm mũi ん",
                                "は→wa (trợ từ) | へ→e (trợ từ) | を→o (trợ từ) | ん = 1 mora",
                                "Khi đứng trong từ thường, は đọc ha và へ đọc he. Khi làm trợ từ ngữ pháp, は đọc wa, へ đọc e, còn を luôn đọc o và chỉ dùng làm trợ từ chỉ tân ngữ trực tiếp.",
                                [
                                    "わたし は (watashi wa) がくせい です。",
                                    "ほん を (hon o) よみます。",
                                    "にほん (ni-ho-n): 3 nhịp mora rõ ràng, không nuốt chữ ん.",
                                ],
                                [
                                    "Lỗi thường gặp: đọc ほん nhanh thành 1 âm tiết như tiếng Việt → Đúng: tách đều 2 nhịp ほ・ん.",
                                    "Lỗi thường gặp: nhầm chữ わ・れ・ね hoặc る・ろ → Đúng: chú ý vòng tròn cuối nét ở る và đuôi móc của わ・れ・ね.",
                                ],
                            )
                        ],
                        "listening": j_listening(
                            ["はな、ふゆ、やま、ゆめ。", "わたしは ほんを よみます。", "にほんの やまは きれい です。"],
                            ["Hoa, mùa đông, núi, giấc mơ.", "Tôi đọc sách.", "Núi ở Nhật Bản rất đẹp."],
                            "Chú ý lắng nghe chữ は đọc thành wa và chữ を đọc thành o trong câu thứ hai.",
                            ["わたしは (tôi thì)", "ほんを よみます (đọc sách)", "にほん (Nhật Bản)"],
                        ),
                        "summary": [
                            "Bạn đã hoàn thành đủ 46 chữ Hiragana cơ bản của tiếng Nhật.",
                            "Ghi nhớ 3 chữ có cách đọc trợ từ đặc biệt: は (wa), へ (e), を (o).",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc nối liền 46 chữ Hiragana từ あ đến ん không dừng lâu hơn 1 giây mỗi chữ.",
                                "Phân biệt nhóm chữ giống nhau: わ・れ・ね, ぬ・め, は・ほ, る・ろ.",
                            ],
                            "Mẫu phân tích: にほん = に(1) + ほ(2) + ん(3) → tổng cộng 3 nhịp mora.",
                            "Tự đọc to 5 câu ngắn có chứa trợ từ は và を mà không ghi chú Romaji bên dưới.",
                            ["Phát âm ふ nhẹ bằng hai môi, không cắn môi.", "Đếm đúng 2 nhịp cho ほん và 3 nhịp cho にほん."],
                            "Tiếp nối 25 chữ Hiragana đầu tiên ở Bài 1.1.",
                            "Bài 1.3 mở rộng sang âm đục, bán đục, ảo âm, âm ngắt và trường âm.",
                        ),
                    },
                    [
                        j_mcq("Khi dùng làm trợ từ chỉ chủ đề, chữ 「は」 được đọc là gì?", ["wa", "ha", "o", "he"], "wa", "Trong từ thường は đọc ha (như はな), nhưng khi làm trợ từ chủ đề thì đọc là wa."),
                        j_mcq("Từ 「にほん」 (Nhật Bản) có bao nhiêu nhịp mora?", ["3 nhịp", "2 nhịp", "1 nhịp", "4 nhịp"], "3 nhịp", "に・ほ・ん có 3 nhịp mora đều nhau vì âm mũi ん chiếm trọn 1 nhịp."),
                        j_match("Nối chữ Hiragana với nghĩa tiếng Việt:", {"やま": "ngọn núi", "ふゆ": "mùa đông", "ほん": "quyển sách", "そら": "bầu trời"}, "やま=núi, ふゆ=mùa đông, ほん=sách, そら=bầu trời."),
                        j_fill("Viết cách đọc Romaji của từ 「はな」 (bông hoa):", ["hana"], "は (ha) + な (na) = hana.", hint="2 âm tiết bắt đầu bằng hàng は"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u1-l3-hiragana-dakuten-yoon",
                    "Bài 1.3: Âm đục (゛), Bán đục (゜), Ảo âm (ゃゅょ), Âm ngắt (っ) & Trường âm",
                    "grammar",
                    "Nắm vững toàn bộ quy tắc biến âm của Hiragana để đọc chính xác mọi từ tiếng Nhật hiện đại.",
                    {
                        "introduction": (
                            "Từ 46 chữ cơ bản, tiếng Nhật tạo ra hệ thống âm đầy đủ nhờ 4 cơ chế: "
                            "âm đục Dakuten (゛), âm bán đục Handakuten (゜), ảo âm Yōon (ghép cột い với ゃ・ゅ・ょ nhỏ), "
                            "âm ngắt Sokuon (っ nhỏ) và quy tắc trường âm (nguyên âm dài)."
                        ),
                        "learning_objectives": [
                            "Chuyển đổi đúng 4 hàng sang âm đục (か→が, さ→ざ, た→だ, は→ば) và hàng は sang bán đục (は→ぱ).",
                            "Đọc chuẩn ảo âm 1 nhịp như きゃ (kya), しゅ (shu), ちょ (cho), りょ (ryo).",
                            "Phân biệt rõ trường âm おう/ええ/ああ và âm ngắt っ nhỏ.",
                        ],
                        "kana_table": [
                            {"row": "Âm đục (゛)", "chars": ["が ga", "ざ za", "じ ji", "だ da", "ば ba"]},
                            {"row": "Bán đục (゜)", "chars": ["ぱ pa", "ぴ pi", "ぷ pu", "ぺ pe", "ぽ po"]},
                            {"row": "Ảo âm (Yōon)", "chars": ["きゃ kya", "しゅ shu", "ちょ cho", "にゅ nyu", "りょ ryo"]},
                            {"row": "Âm ngắt & Trường âm", "chars": ["きって kitte", "ざっし zasshi", "せんせい sensei", "がっこう gakkou"]},
                        ],
                        "vocabulary": [
                            j_vocab("かぞく", "かぞく", "kazoku", "noun", "gia đình", "かぞくは よにん です。", "Gia đình tôi có bốn người."),
                            j_vocab("えんぴつ", "えんぴつ", "enpitsu", "noun", "bút chì", "えんぴつで なまえを かきます。", "Tôi viết tên bằng bút chì."),
                            j_vocab("きょう", "きょう", "kyou", "noun", "hôm nay", "きょうは げつようび です。", "Hôm nay là thứ Hai."),
                            j_vocab("ぎゅうにゅう", "ぎゅうにゅう", "gyuunyuu", "noun", "sữa tươi", "あさ ぎゅうにゅうを のみます。", "Buổi sáng tôi uống sữa tươi."),
                            j_vocab("きって", "きって", "kitte", "noun", "con tem", "きってを さんまい かいます。", "Tôi mua ba con tem."),
                            j_vocab("ざっし", "ざっし", "zasshi", "noun", "tạp chí", "にほんの ざっしを よみます。", "Tôi đọc tạp chí Nhật Bản."),
                            j_vocab("がっこう", "がっこう", "gakkou", "noun", "trường học", "がっこうへ いきます。", "Tôi đi đến trường."),
                            j_vocab("せんせい", "せんせい", "sensei", "noun", "giáo viên", "たなか せんせいは やさしい です。", "Thầy/cô Tanaka rất hiền."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Quy tắc 4 biến thể Hiragana: Dakuten · Yōon · Sokuon · Chōon",
                                "゛(g/z/d/b) · ゜(p) | Cột い + ゃゅょ (1 nhịp) | っ + phụ âm (ngắt 1 nhịp) | おう→ō, えい→ē",
                                "Ảo âm như きょ chỉ tính 1 nhịp mora, khác hoàn toàn với きよ (2 nhịp). Âm ngắt っ nhỏ không đọc thành tsu mà giữ hơi dừng đúng 1 nhịp trước phụ âm k, s, t, p. Trường âm cột お thường viết bằng う (như がっこう), cột え thường viết bằng い (như せんせい).",
                                [
                                    "びょういん (bệnh viện: びょ・う・い・ん = 4 nhịp) khác với びよういん (tiệm làm tóc: び・よ・う・い・ん = 5 nhịp).",
                                    "きって (con tem: き・っ・て = 3 nhịp) khác với きて (hãy đến: き・て = 2 nhịp).",
                                    "おばさん (cô/dì) khác với おばあさん (bà).",
                                ],
                                [
                                    "Lỗi thường gặp: đọc せんせい tách rõ thành sen-se-i thay vì kéo dài âm e (sen-sē).",
                                    "Lỗi thường gặp: bỏ qua chữ っ nhỏ làm đổi nghĩa từ (きって vs きて, おっと vs おと).",
                                ],
                            )
                        ],
                        "listening": j_listening(
                            ["きょうは がっこうへ いきます。", "せんせいに きってと ざっしを わたします。", "おばさん と おばあさん。"],
                            ["Hôm nay tôi đi học.", "Tôi đưa con tem và tạp chí cho giáo viên.", "Cô/dì và bà."],
                            "Nghe đối chiếu cặp ngắn – dài ở câu cuối và chú ý nhịp dừng っ trong きって, ざっし, がっこう.",
                            ["がっこう (trường học)", "きって (con tem)", "おばあさん (bà)"],
                        ),
                        "summary": [
                            "Chỉ 4 hàng か・さ・た・は có âm đục (゛) và chỉ hàng は có bán đục (゜).",
                            "Ảo âm ゃ・ゅ・ょ nhỏ tính 1 nhịp; âm ngắt っ nhỏ và trường âm đều chiếm trọn 1 nhịp mora.",
                        ],
                        **j_pedagogy(
                            [
                                "So sánh kích thước chữ nhỏ (ゃゅょっ) với chữ thường (やゆよつ).",
                                "Đếm số nhịp mora của từng từ: きょう(2), きって(3), がっこう(4), せんせい(4).",
                            ],
                            "Mẫu phân tích: がっこう = が(1) + っ(2) + こ(3) + う(4) → 4 nhịp mora, âm こ kéo dài thành kō.",
                            "Đọc to 3 cặp tối thiểu: きて/きって, おばさん/おばあさん, びよういん/びょういん.",
                            ["Phân biệt rõ chữ っ nhỏ và つ lớn.", "Kéo dài đều âm おう và えい, không ngắt giọng đột ngột."],
                            "Dựa trên 46 chữ Hiragana cơ bản của Bài 1.1 và 1.2.",
                            "Bài 1.4 chuyên sâu luyện nghe và phát âm nhịp mora trên các cặp từ dễ nhầm.",
                        ),
                    },
                    [
                        j_mcq("Từ nào sau đây có nghĩa là 'con tem' (có âm ngắt っ)?", ["きって", "きて", "きく", "きょ"], "きって", "きって (kitte) là con tem (3 nhịp), còn きて (kite) là hãy đến (2 nhịp)."),
                        j_mcq("Trong từ 「せんせい」 (giáo viên), cặp chữ 「せい」 thường phát âm như thế nào?", ["Kéo dài âm e (sē)", "Đọc tách rõ se-i-i", "Đọc thành sa-i", "Bỏ âm s"], "Kéo dài âm e (sē)", "Trong tiếng Nhật chuẩn, trường âm cột え thường viết bằng い (えい → ē) nên せんせい đọc là sensē."),
                        j_tf("Đúng hay Sai: 「びょういん」 (bệnh viện) và 「びよういん」 (tiệm làm tóc) có cùng cách đọc.", False, "Sai. びょういん có ảo âm びょ (4 nhịp), còn びよういん có chữ よ lớn tách riêng (5 nhịp)."),
                        j_match("Nối từ Hiragana với nghĩa đúng:", {"かぞく": "gia đình", "えんぴつ": "bút chì", "ざっし": "tạp chí", "がっこう": "trường học"}, "かぞく=gia đình, えんぴつ=bút chì, ざっし=tạp chí, がっこう=trường học."),
                    ],
                ),
                j_lesson(
                    "ja-n5-u1-l4-hiragana-listening-mora",
                    "Bài 1.4: Luyện Nghe & Phát âm Nhịp Mora (Trường âm · Âm ngắt · Âm mũi ん)",
                    "listening",
                    "Phân biệt chính xác bằng tai và phát âm chuẩn các cặp tối thiểu về nguyên âm dài/ngắn, âm ngắt っ và âm mũi ん.",
                    {
                        "introduction": (
                            "Khác với tiếng Việt có 6 thanh điệu, tiếng Nhật dựa vào độ dài nhịp mora và cao độ (pitch accent). "
                            "Chỉ cần kéo dài hay rút ngắn 1 nhịp mora, nghĩa của từ sẽ thay đổi hoàn toàn. Bài học này rèn tai nghe "
                            "và khẩu hình phát âm tự nhiên cho người Việt."
                        ),
                        "learning_objectives": [
                            "Nghe phân biệt được cặp nguyên âm ngắn – dài (おばさん/おばあさん, おじさん/おじいさん, ゆき/ゆうき).",
                            "Nghe phân biệt được cặp có và không có âm ngắt っ (おと/おっと, きて/きって, さか/さっか).",
                            "Phát âm rõ 3 biến thể môi – lưỡi tự nhiên của âm mũi ん (m trước p/b/m, n trước t/d/n, ng cuối từ).",
                        ],
                        "vocabulary": [
                            j_vocab("おじさん", "おじさん", "ojisan", "noun", "chú / bác trai", "となりの おじさんは しんせつ です。", "Chú hàng xóm rất tốt bụng."),
                            j_vocab("おじいさん", "おじいさん", "ojiisan", "noun", "ông (người cao tuổi)", "おじいさんは こうえんを さんぽします。", "Ông đi dạo ở công viên."),
                            j_vocab("おと", "おと", "oto", "noun", "âm thanh", "おおきい おとが きこえます。", "Nghe thấy tiếng động lớn."),
                            j_vocab("おっと", "おっと", "otto", "noun", "chồng (của mình)", "おっとは かいしゃいん です。", "Chồng tôi là nhân viên công ty."),
                            j_vocab("ゆき", "ゆき", "yuki", "noun", "tuyết", "ふゆに ゆきが ふります。", "Mùa đông có tuyết rơi."),
                            j_vocab("ゆうき", "ゆうき", "yuuki", "noun", "lòng dũng cảm", "ゆうきを だして はなします。", "Tôi lấy dũng khí để nói chuyện."),
                        ],
                        "listening": j_listening(
                            [
                                "いちばん。おばさん と おばあさん。おばあさんは げんき です。",
                                "にばん。おと と おっと。おっとは いま いえに います。",
                                "さんばん。ゆき と ゆうき。きょうは ゆきが ふります。",
                                "よんばん。しんぶん と えんぴつ。つくえの うえに あります。",
                            ],
                            [
                                "Số 1: Cô/dì và bà. Bà vẫn rất khỏe.",
                                "Số 2: Âm thanh và chồng. Chồng tôi hiện đang ở nhà.",
                                "Số 3: Tuyết và dũng khí. Hôm nay có tuyết rơi.",
                                "Số 4: Báo và bút chì. Đang ở trên bàn.",
                            ],
                            "Lần 1 nghe ở 0.75x và đếm số nhịp của từ mục tiêu. Lần 2 nghe ở 1.0x và lặp lại (shadowing) ngay sau từng cụm.",
                            ["おばさん (4 nhịp) vs おばあさん (5 nhịp)", "おと (2 nhịp) vs おっと (3 nhịp)", "しんぶん (báo, có hai âm ん)"],
                        ),
                        "speaking": j_speaking(
                            "Đọc to 3 cặp từ tối thiểu sau và tự kiểm tra độ đều của nhịp mora: おじさん / おじいさん · おと / おっと · ゆき / ゆうき.",
                            "おじさん (o-ji-sa-n) — おじいさん (o-ji-i-sa-n)。おと (o-to) — おっと (o-t-to)。ゆき (yu-ki) — ゆうき (yu-u-ki)。",
                            [
                                "Đếm nhịp bằng ngón tay: mỗi chữ thường, っ nhỏ, ん, hay nguyên âm kéo dài đều là 1 nhịp bằng nhau.",
                                "Với âm mũi ん trước ぴ/ぶ (えんぴつ, しんぶん), khép nhẹ hai môi thành âm m tự nhiên.",
                            ],
                        ),
                        "summary": [
                            "Trường âm và âm ngắt làm thay đổi hoàn toàn nghĩa của từ trong tiếng Nhật.",
                            "Luyện nghe và shadowing theo nhịp mora giúp tránh lỗi nói gấp của người mới học.",
                        ],
                        **j_pedagogy(
                            [
                                "Nghe từng cặp từ tối thiểu ở tốc độ 0.75x, gạch chân từ dài hơn.",
                                "Đọc đuổi (shadowing) theo tốc độ 0.9x rồi 1.0x, giữ giọng phẳng không lên xuống dấu sắc/huyền tiếng Việt.",
                            ],
                            "Mẫu phân biệt: ゆき (yu-ki = 2 nhịp, tuyết) vs ゆうき (yu-u-ki = 3 nhịp, lòng dũng cảm).",
                            "Ghi âm 20 giây giọng đọc của bạn cho 4 câu trong phần Nghe rồi nghe lại đối chiếu số nhịp.",
                            ["Không rút ngắn おじいさん thành おじさん.", "Dừng hơi rõ 1 nhịp ở おっと và きって."],
                            "Áp dụng trực tiếp quy tắc biến âm và âm ngắt ở Bài 1.3.",
                            "Bài 1.5 chuyển sang đọc – viết thực hành Hiragana không dùng Romaji.",
                        ),
                    },
                    [
                        j_mcq("Trong bài nghe số 2, ai đang ở nhà hiện tại?", ["おっと (chồng)", "おじいさん (ông)", "おばあさん (bà)", "せんせい (giáo viên)"], "おっと (chồng)", "Bài nghe số 2 nói: 「おっとは いま いえに います」 (Chồng tôi hiện đang ở nhà).", ex_type="listening_comprehension"),
                        j_mcq("Cặp từ nào khác nghĩa nhau nhờ nguyên âm dài (trường âm)?", ["ゆき và ゆうき", "ねこ và いぬ", "かさ và ほん", "やま và そら"], "ゆき và ゆうき", "ゆき (tuyết, 2 nhịp) và ゆうき (lòng dũng cảm, 3 nhịp) chỉ khác nhau ở trường âm う."),
                        j_mcq("Trong từ 「えんぴつ」 (bút chì), âm 「ん」 đứng trước 「ぴ」 thường phát âm tự nhiên gần giống âm nào?", ["m (empitsu)", "ng (engpitsu)", "r (erpitsu)", "l (elpitsu)"], "m (empitsu)", "Trước các phụ âm môi p, b, m (như ぴ, ぶ, ま), âm mũi ん đồng hóa nhẹ sang âm môi 'm'."),
                        j_fill("Hoàn thành câu từ bài nghe số 3 (viết bằng Hiragana): きょうは ___ が ふります。(tuyết)", ["ゆき"], "Bài nghe số 3 nói: 「きょうは ゆきが ふります」 (Hôm nay tuyết rơi).", hint="2 chữ Hiragana, ngắn không có trường âm"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u1-l5-hiragana-reading-writing",
                    "Bài 1.5: Đọc & Viết Thực hành Hiragana (Giảm dần Romaji)",
                    "reading",
                    "Đọc hiểu đoạn giới thiệu ngắn viết hoàn toàn bằng Hiragana và viết được 3 câu cơ bản đúng chính tả Hiragana.",
                    {
                        "introduction": (
                            "Từ bài này trở đi, bạn bắt đầu đọc trực tiếp bằng Hiragana thay vì nhìn Romaji. "
                            "Trong tiếng Nhật thực tế không có khoảng trắng giữa các từ, nhưng ở giai đoạn N5 sơ cấp "
                            "BEARLINGO giữ khoảng cách tách cụm nhẹ để bạn nhận diện ranh giới trợ từ dễ hơn."
                        ),
                        "learning_objectives": [
                            "Đọc trôi chảy đoạn văn 4 câu hoàn toàn bằng Hiragana không có Romaji đi kèm.",
                            "Nhận diện đúng các trợ từ は, の, を, へ trong ngữ cảnh đọc hiểu.",
                            "Viết chính xác 3 câu ngắn bằng Hiragana chuẩn (dùng đúng は・を・っ・trường âm).",
                        ],
                        "vocabulary": [
                            j_vocab("あさ", "あさ", "asa", "noun", "buổi sáng", "あさ ろくじに おきます。", "Buổi sáng tôi dậy lúc 6 giờ."),
                            j_vocab("まいにち", "まいにち", "mainichi", "adverb", "mỗi ngày", "まいにち にほんごを べんきょうします。", "Mỗi ngày tôi học tiếng Nhật."),
                            j_vocab("ともだち", "ともだち", "tomodachi", "noun", "bạn bè", "ともだちと がっこうへ いきます。", "Tôi đi học cùng bạn."),
                            j_vocab("にほんご", "にほんご", "nihongo", "noun", "tiếng Nhật", "にほんごは たのしい です。", "Tiếng Nhật thật thú vị."),
                        ],
                        "reading": j_reading(
                            "はじめまして。わたしは みん です。べとなむの がくせい です。\n"
                            "まいにち あさ がっこうへ いきます。がっこうで ともだちと にほんごを べんきょうします。\n"
                            "せんせいは とても やさしい です。わたしは にほんごの ほんが すき です。",
                            "Rất vui được gặp bạn. Tôi là Minh, sinh viên Việt Nam. Mỗi sáng tôi đi đến trường. Ở trường tôi học tiếng Nhật cùng bạn bè. Giáo viên rất hiền. Tôi thích sách tiếng Nhật.",
                            title="Đoạn đọc Hiragana đầu tiên: わたしの まいにち (Mỗi ngày của tôi)",
                            reading_questions=[
                                "Gạch chân tất cả trợ từ は, の, へ, で, を trước khi dịch nghĩa.",
                                "Tìm các từ có âm đục (がくせい, ともだち, にほんご) và âm ngắt (がっこう).",
                            ],
                        ),
                        "writing": j_writing(
                            "Viết 3 câu giới thiệu ngắn hoàn toàn bằng Hiragana: tên bạn, bạn là học sinh/sinh viên, và bạn thích món ăn hoặc quyển sách nào.",
                            "はじめまして。わたしは らん です。がくせい です。わたしは すしと ほんが すき です。",
                            [
                                "Dùng đúng trợ từ は (viết は, không viết わ).",
                                "Không dùng Romaji thay cho chữ Hiragana.",
                                "Kết thúc câu lịch sự bằng です và dấu chấm tròn 「。」.",
                            ],
                            word_count_target="35-65 ký tự Hiragana",
                        ),
                        "summary": [
                            "Khi đọc đoạn văn Hiragana, tìm trợ từ は・が・を・に・で・へ trước để tách cụm nghĩa.",
                            "Dấu chấm câu tiếng Nhật là 「。」 và dấu phẩy là 「、」.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc thầm đoạn văn 1 lượt tìm trợ từ, sau đó đọc thành tiếng theo từng cụm.",
                                "Đặt câu theo khung: わたしは [Tên] です。わたしは [Danh từ] が すき です。",
                            ],
                            "Mẫu tách cụm: がっこうで / ともだちと / にほんごを / べんきょうします。",
                            "Tự viết 3 câu giới thiệu bản thân bằng bàn phím tiếng Nhật hoặc viết tay bằng Hiragana.",
                            ["Viết đúng trợ từ は (không viết わ).", "Viết đúng âm ngắt trong がっこう."],
                            "Tổng hợp toàn bộ Unit 1.1 Hiragana & Mora.",
                            "Unit 1.2 chuyển sang bảng chữ cứng Katakana và từ vay mượn thực tế.",
                        ),
                    },
                    [
                        j_mcq("Theo đoạn đọc, bạn Minh học tiếng Nhật cùng ai ở trường?", ["ともだち (bạn bè)", "かぞく (gia đình)", "おじいさん (ông)", "ねこ (con mèo)"], "ともだち (bạn bè)", "Đoạn đọc nêu rõ: 「がっこうで ともだちと にほんごを べんきょうします」.", ex_type="reading_comprehension"),
                        j_mcq("Trong đoạn đọc, bạn Minh mô tả giáo viên (せんせい) như thế nào?", ["とても やさしい (rất hiền)", "さむい (lạnh)", "あおい (màu xanh)", "たかい (cao)"], "とても やさしい (rất hiền)", "Câu 5 viết: 「せんせいは とても やさしい です」.", ex_type="reading_comprehension"),
                        j_order("Sắp xếp các cụm Hiragana thành câu đúng 'Tôi đọc sách tiếng Nhật':", ["わたしは", "にほんごの", "ほんを", "よみます。"], "Trật tự chuẩn SOV: Chủ ngữ (わたしは) + Tân ngữ (にほんごの ほんを) + Động từ (よみます。)."),
                        j_fill("Điền trợ từ đúng (viết 1 chữ Hiragana) vào câu: わたし ___ がくせい です。", ["は"], "Trợ từ chủ đề đọc là wa nhưng luôn viết bằng chữ Hiragana 「は」.", hint="Chữ thuộc hàng H nhưng đọc là wa"),
                    ],
                ),
            ],
            "unit_assessment": [
                j_mcq("[Đánh giá Unit 1.1] Chọn chữ Hiragana đọc là 'tsu':", ["つ", "ち", "し", "す"], "つ", "つ=tsu, ち=chi, し=shi, す=su."),
                j_mcq("[Đánh giá Unit 1.1] Từ 「がっこう」 (trường học) có bao nhiêu nhịp mora?", ["4 nhịp", "3 nhịp", "2 nhịp", "5 nhịp"], "4 nhịp", "が・っ・こ・う gồm đúng 4 nhịp mora (âm ngắt っ và trường âm う đều tính 1 nhịp)."),
                j_fill("[Đánh giá Unit 1.1] Điền trợ từ tân ngữ (1 chữ Hiragana) vào câu: まいにち ほん ___ よみます。", ["を"], "Trợ từ chỉ tân ngữ trực tiếp luôn viết là 「を」 và đọc là o.", hint="Chữ thuộc hàng わ dùng riêng làm trợ từ tân ngữ"),
            ],
        },
        # =====================================================================
        # UNIT 1.2: KATAKANA COMPLETE, LOANWORDS & KANA MASTERY (5 LESSONS)
        # =====================================================================
        {
            "title": "Unit 1.2: Bảng chữ cứng Katakana, Từ vay mượn & Kiểm định Kana",
            "description": "46 chữ Katakana, phân biệt các cặp dễ nhầm, dấu trường âm ー, tổ hợp ngoại lai và đánh giá năng lực đọc Kana thuần thục.",
            "lessons": [
                j_lesson(
                    "ja-n5-u2-l1-katakana-basic-1",
                    "Bài 1.6: Katakana cơ bản Phần 1 (ア～ノ · 25 chữ) & Cặp dễ nhầm シ・ツ",
                    "vocabulary",
                    "Đọc chính xác 25 chữ Katakana đầu tiên (hàng ア, カ, サ, タ, ナ) và phân biệt rõ cặp chữ hay nhầm nhất là シ và ツ.",
                    {
                        "introduction": (
                            "Katakana (カタカナ) là bảng chữ cứng có âm đọc giống hệt 46 chữ Hiragana nhưng nét thẳng, góc cạnh. "
                            "Katakana được dùng chủ yếu cho từ vay mượn ngoại lai (như コーヒー, タクシー), tên quốc gia, tên người nước ngoài "
                            "và nhấn mạnh từ trên biển hiệu."
                        ),
                        "learning_objectives": [
                            "Nhận diện nhanh 25 chữ Katakana từ hàng ア đến hàng ナ.",
                            "Phân biệt chuẩn xác hướng nét của cặp シ (shi) và ツ (tsu).",
                            "Đọc được các từ vay mượn quen thuộc ở nhà hàng, sân bay và cửa hàng tiện lợi.",
                        ],
                        "kana_table": [
                            {"row": "ア (Nguyên âm)", "chars": ["ア a", "イ i", "ウ u", "エ e", "オ o"]},
                            {"row": "カ (Hàng K)", "chars": ["カ ka", "キ ki", "ク ku", "ケ ke", "コ ko"]},
                            {"row": "サ (Hàng S)", "chars": ["サ sa", "シ shi", "ス su", "セ se", "ソ so"]},
                            {"row": "タ (Hàng T)", "chars": ["タ ta", "チ chi", "ツ tsu", "テ te", "ト to"]},
                            {"row": "ナ (Hàng N)", "chars": ["ナ na", "ニ ni", "ヌ nu", "ネ ne", "ノ no"]},
                        ],
                        "vocabulary": [
                            j_vocab("アイス", "アイス", "aisu", "noun", "kem / đá lạnh", "なつに アイスを たべます。", "Mùa hè tôi ăn kem."),
                            j_vocab("ケーキ", "ケーキ", "keeki", "noun", "bánh ngọt", "たんじょうびに ケーキを かいます。", "Tôi mua bánh ngọt vào sinh nhật."),
                            j_vocab("タクシー", "タクシー", "takushii", "noun", "xe taxi", "えきまで タクシーで いきます。", "Tôi đi taxi đến nhà ga."),
                            j_vocab("テスト", "テスト", "tesuto", "noun", "bài kiểm tra", "あした にほんごの テストが あります。", "Ngày mai có bài kiểm tra tiếng Nhật."),
                            j_vocab("ノート", "ノート", "nooto", "noun", "quyển vở", "ノートに かんじを かきます。", "Tôi viết chữ Kanji vào vở."),
                            j_vocab("シャツ", "シャツ", "shatsu", "noun", "áo sơ mi", "しろい シャツを きます。", "Tôi mặc áo sơ mi trắng."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Mẹo phân biệt cặp Katakana dễ nhầm nhất: シ (shi) vs ツ (tsu)",
                                "シ: 2 nét chấm xếp dọc, nét dài hất từ dưới lên | ツ: 2 nét chấm xếp ngang, nét dài kéo từ trên xuống",
                                "Để không bao giờ đọc nhầm シャツ (shatsu), hãy nhớ: nét của シ đi theo chiều ngang giống mặt cười nghiêng bên trái, còn nét của ツ rơi từ trên xuống giống giọt mưa.",
                                [
                                    "シ (shi): タクシー (takushii — taxi).",
                                    "ツ (tsu): シャツ (shatsu — áo sơ mi).",
                                    "So sánh trực tiếp trong cùng một từ: シーツ (shiitsu — ga trải giường).",
                                ],
                                [
                                    "Lỗi thường gặp: đọc nhầm シ thành ツ hoặc ngược lại → Đúng: luôn kiểm tra hướng của nét dài nhất.",
                                    "Lỗi thường gặp: nhầm カ (Katakana) với か (Hiragana) → Katakana không có nét chấm bên phải và nét sắc cạnh hơn.",
                                ],
                            )
                        ],
                        "listening": j_listening(
                            ["アイス、ケーキ、タクシー、テスト、ノート、シャツ。", "えきまで タクシーで いきます。"],
                            ["Kem, bánh ngọt, taxi, bài kiểm tra, vở, áo sơ mi.", "Tôi đi taxi đến nhà ga."],
                            "Nghe cách người Nhật chuyển âm tiếng Anh sang nhịp mora Katakana (ví dụ: test → te-su-to).",
                            ["タクシー (taxi)", "テスト (bài kiểm tra)", "シャツ (áo sơ mi)"],
                        ),
                        "summary": [
                            "25 chữ Katakana đầu tiên tương ứng 1-1 về âm đọc với 25 chữ Hiragana đầu tiên.",
                            "Phân biệt kỹ hướng nét của シ (hất lên) và ツ (kéo xuống).",
                        ],
                        **j_pedagogy(
                            [
                                "Đặt bảng Hiragana và Katakana song song từng hàng ア～ナ để ánh xạ nhanh.",
                                "Luyện nhận diện nhanh cặp シ/ツ trong các từ タクシー, シャツ, テスト.",
                            ],
                            "Mẫu chuyển âm: test → テ(te) + ス(su) + ト(to) = テスト (3 nhịp mora).",
                            "Tự đọc to 6 từ vựng Katakana trên biển hiệu quán cà phê và đồ dùng học tập.",
                            ["Không nhầm シ với ツ.", "Phát âm đủ từng nhịp mora cho từ vay mượn (không đọc kiểu tiếng Anh)."],
                            "Tiếp nối Unit 1.1 Hiragana trọn bộ.",
                            "Bài 1.7 hoàn thiện 21 chữ Katakana còn lại và dấu trường âm ー.",
                        ),
                    },
                    [
                        j_mcq("Chữ Katakana nào đọc là 'shi'?", ["シ", "ツ", "ソ", "ン"], "シ", "シ đọc là shi (2 nét chấm dọc, nét dài hất từ dưới lên)."),
                        j_mcq("Từ 「テスト」 có nghĩa là gì?", ["bài kiểm tra", "xe taxi", "quyển vở", "bánh ngọt"], "bài kiểm tra", "テスト (tesuto) vay mượn từ 'test' — bài kiểm tra."),
                        j_match("Nối chữ Katakana với chữ Hiragana tương ứng:", {"ケ": "け", "ツ": "つ", "ノ": "の", "セ": "せ"}, "ケ=け, ツ=つ, ノ=の, セ=せ."),
                        j_fill("Viết cách đọc Romaji của từ 「アイス」 (kem):", ["aisu"], "ア(a) + イ(i) + ス(su) = aisu.", hint="3 âm tiết từ hàng ア và hàng サ"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u2-l2-katakana-basic-2",
                    "Bài 1.7: Katakana cơ bản Phần 2 (ハ～ン · 21 chữ), Cặp ソ・ン & Dấu trường âm ー",
                    "vocabulary",
                    "Hoàn thành đủ 46 chữ Katakana, phân biệt cặp ソ/ン và sử dụng đúng dấu kéo dài trường âm 「ー」.",
                    {
                        "introduction": (
                            "21 chữ Katakana tiếp theo hoàn thiện toàn bộ 92 chữ Kana cơ bản (46 Hiragana + 46 Katakana). "
                            "Điểm tiện lợi lớn của Katakana là mọi trường âm đều được biểu thị thống nhất bằng một gạch ngang 「ー」 "
                            "(viết dọc khi văn bản trình bày theo cột)."
                        ),
                        "learning_objectives": [
                            "Nhận diện và đọc chuẩn 21 chữ từ ハ đến ン.",
                            "Phân biệt cặp dễ nhầm ソ (so — kéo từ trên xuống) và ン (n — hất từ dưới lên).",
                            "Đọc chính xác dấu trường âm 「ー」 để phân biệt cặp tối thiểu như ビル (tòa nhà) và ビール (bia).",
                        ],
                        "kana_table": [
                            {"row": "ハ (Hàng H)", "chars": ["ハ ha", "ヒ hi", "フ fu", "ヘ he", "ホ ho"]},
                            {"row": "マ (Hàng M)", "chars": ["マ ma", "ミ mi", "ム mu", "メ me", "モ mo"]},
                            {"row": "ヤ (Hàng Y)", "chars": ["ヤ ya", "ユ yu", "ヨ yo"]},
                            {"row": "ラ (Hàng R)", "chars": ["ラ ra", "リ ri", "ル ru", "レ re", "ロ ro"]},
                            {"row": "ワ・ン・ー", "chars": ["ワ wa", "ヲ o", "ン n", "ー (trường âm)"]},
                        ],
                        "vocabulary": [
                            j_vocab("コーヒー", "コーヒー", "koohii", "noun", "cà phê", "あさ コーヒーを のみます。", "Buổi sáng tôi uống cà phê."),
                            j_vocab("ホテル", "ホテル", "hoteru", "noun", "khách sạn", "えきの ちかくに ホテルが あります。", "Gần nhà ga có khách sạn."),
                            j_vocab("カメラ", "カメラ", "kamera", "noun", "máy ảnh", "あたらしい カメラを かいました。", "Tôi đã mua máy ảnh mới."),
                            j_vocab("レストラン", "レストラン", "resutoran", "noun", "nhà hàng", "ともだちと レストランへ いきます。", "Tôi đi nhà hàng cùng bạn."),
                            j_vocab("ラーメン", "ラーメン", "raamen", "noun", "mì ramen", "あつい ラーメンが すき です。", "Tôi thích mì ramen nóng."),
                            j_vocab("ビル", "ビル", "biru", "noun", "tòa nhà cao tầng", "あそこに たかい ビルが あります。", "Đằng kia có tòa nhà cao."),
                            j_vocab("ビール", "ビール", "biiru", "noun", "bia", "ビールを いっぱい ください。", "Cho tôi một cốc bia."),
                            j_vocab("ベトナム", "ベトナム", "betonamu", "noun", "Việt Nam", "わたしは ベトナムから きました。", "Tôi đến từ Việt Nam."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Dấu trường âm 「ー」 & Cặp chữ ソ (so) vs ン (n)",
                                "Nguyên âm trước + ー = kéo dài thêm đúng 1 nhịp mora | ソ (kéo xuống) ≠ ン (hất lên)",
                                "Trong Katakana không viết thêm あ/い/う để kéo dài mà dùng trực tiếp gạch ngang 「ー」. Ký hiệu 「ー」 chiếm đúng 1 nhịp mora giống hệt trường âm Hiragana.",
                                [
                                    "ビル (bi-ru = 2 nhịp: tòa nhà) ≠ ビール (bi-i-ru = 3 nhịp: bia).",
                                    "コーヒー (ko・o・hi・i = 4 nhịp: cà phê).",
                                    "レストラン (re-su-to-ra-n): kết thúc bằng ン (hất từ dưới lên).",
                                ],
                                [
                                    "Lỗi thường gặp: bỏ qua gạch ngang ー làm ビル và ビール giống nhau.",
                                    "Lỗi thường gặp: nhầm ソ (so) với ン (n) → Mẹo: シ đi cặp với ン (đều hất lên), ツ đi cặp với ソ (đều kéo xuống).",
                                ],
                            )
                        ],
                        "listening": j_listening(
                            ["コーヒー、ホテル、カメラ、レストラン。", "ビル と ビール。たかい ビル です。", "わたしは ベトナムから きました。"],
                            ["Cà phê, khách sạn, máy ảnh, nhà hàng.", "Tòa nhà và bia. Là tòa nhà cao.", "Tôi đến từ Việt Nam."],
                            "Nghe đối chiếu kỹ cặp ビル (2 nhịp) và ビール (3 nhịp), đồng thời luyện đọc tên đất nước ベトナム.",
                            ["ビル vs ビール", "コーヒー (cà phê)", "ベトナム (Việt Nam)"],
                        ),
                        "summary": [
                            "Bạn đã hoàn thành đủ cả 92 chữ Kana cơ bản (46 Hiragana + 46 Katakana).",
                            "Ghi nhớ quy tắc cặp đôi: シ & ン hất từ dưới lên; ツ & ソ kéo từ trên xuống.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc to bảng 21 chữ từ ハ đến ン và chỉ ra chữ giống với Hiragana (ヘ, リ).",
                                "Tập đếm nhịp cho các từ có dấu ー: コーヒー(4), ラーメン(4), ビール(3).",
                            ],
                            "Mẫu đối chiếu: ビル (tòa nhà, 2 nhịp) vs ビール (bia, 3 nhịp vì có dấu ー).",
                            "Đọc tên quốc gia và địa điểm quen thuộc bằng Katakana: ベトナム, ホテル, レストラン, カメラ.",
                            ["Phân biệt chính xác ソ và ン.", "Kéo dài đều âm ở mọi vị trí có dấu ー."],
                            "Nối tiếp 25 chữ Katakana đầu tiên ở Bài 1.6.",
                            "Bài 1.8 học biến âm Katakana và các tổ hợp ngoại lai mở rộng.",
                        ),
                    },
                    [
                        j_mcq("Trong hai từ 「ビル」 và 「ビール」, từ nào có nghĩa là 'tòa nhà'?", ["ビル", "ビール", "カメラ", "ホテル"], "ビル", "ビル (2 nhịp, từ building) là tòa nhà; ビール (3 nhịp, có trường âm ー) là bia."),
                        j_mcq("Chữ Katakana nào kết thúc từ 「レストラン」 (nhà hàng) và đọc là 'n'?", ["ン", "ソ", "シ", "ツ"], "ン", "ン (nét dài hất từ dưới lên) đọc là n; còn ソ (nét kéo từ trên xuống) đọc là so."),
                        j_tf("Đúng hay Sai: Từ 「コーヒー」 có tổng cộng 4 nhịp mora.", True, "Đúng. コ(1) + ー(2) + ヒ(3) + ー(4) = 4 nhịp mora."),
                        j_match("Nối từ Katakana Phần 2 với nghĩa tiếng Việt:", {"ホテル": "khách sạn", "カメラ": "máy ảnh", "ラーメン": "mì ramen", "ベトナム": "Việt Nam"}, "ホテル=khách sạn, カメラ=máy ảnh, ラーメン=mì ramen, ベトナム=Việt Nam."),
                    ],
                ),
                j_lesson(
                    "ja-n5-u2-l3-katakana-loanwords",
                    "Bài 1.8: Biến âm Katakana & Tổ hợp Ngoại lai (ティ・ディ・ファ・ウィ・チェ)",
                    "grammar",
                    "Đọc chính xác âm đục, bán đục, âm ngắt ッ và các tổ hợp Katakana mở rộng dùng cho từ ngoại lai hiện đại.",
                    {
                        "introduction": (
                            "Vì tiếng Nhật không có sẵn các âm như ti, di, fa, fi, fe, fo, wi, che trong bảng 46 chữ cơ bản, "
                            "Katakana ghép chữ lớn với các nguyên âm nhỏ ァ・ィ・ゥ・ェ・ォ để phiên âm sát âm gốc nước ngoài."
                        ),
                        "learning_objectives": [
                            "Đọc được âm đục, bán đục và âm ngắt ッ trong Katakana (như バッグ, コップ, ベッド).",
                            "Nhận diện các tổ hợp ngoại lai thông dụng: ティ (ti), ディ (di), ファ/フィ/フェ/フォ (fa/fi/fe/fo), ウィ (wi), チェ (che).",
                            "Đọc đúng các từ công nghệ, quán cà phê và du lịch xuất hiện hằng ngày tại Nhật.",
                        ],
                        "kana_table": [
                            {"row": "Âm ngắt ッ", "chars": ["バッグ baggu", "コップ koppu", "ベッド beddo", "チケット chiketto"]},
                            {"row": "Nhóm T/D mở rộng", "chars": ["ティ ti (パーティー)", "ディ di (ディナー)", "トゥ tu"]},
                            {"row": "Nhóm F mở rộng", "chars": ["ファ fa (ファイル)", "フィ fi (オフィス)", "フェ fe (カフェ)", "フォ fo (フォーク)"]},
                            {"row": "Nhóm khác", "chars": ["ウィ wi (ウィンドウ)", "チェ che (チェック)", "ジェ je (プロジェクト)"]},
                        ],
                        "vocabulary": [
                            j_vocab("カフェ", "カフェ", "kafe", "noun", "quán cà phê", "えきの まえに きれいな カフェが あります。", "Trước nhà ga có một quán cà phê đẹp."),
                            j_vocab("パーティー", "パーティー", "paatii", "noun", "bữa tiệc", "どようびに パーティーが あります。", "Thứ Bảy có bữa tiệc."),
                            j_vocab("オフィス", "オフィス", "ofisu", "noun", "văn phòng", "わたしの オフィスは にかい です。", "Văn phòng của tôi ở tầng hai."),
                            j_vocab("チェックイン", "チェックイン", "chekkuin", "noun", "làm thủ tục nhận phòng", "さんじに ホテルで チェックインします。", "Tôi nhận phòng khách sạn lúc 3 giờ."),
                            j_vocab("フォーク", "フォーク", "fooku", "noun", "cái nĩa", "フォークと スプーンを つかいます。", "Tôi dùng nĩa và thìa."),
                            j_vocab("バッグ", "バッグ", "baggu", "noun", "túi xách", "くろい バッグを もちます。", "Tôi mang túi xách màu đen."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Tổ hợp Katakana mở rộng cho âm ngoại lai",
                                "テ+ィ=ti · デ+ィ=di · フ+ァィェォ=fa/fi/fe/fo · チ+ェ=che · ッ=âm ngắt",
                                "Chữ nguyên âm nhỏ (ァ・ィ・ゥ・ェ・ォ) hòa với phụ âm đứng trước thành đúng 1 nhịp mora duy nhất (ví dụ フェ chỉ là 1 nhịp 'fe', không tách thành fu-e).",
                                [
                                    "カフェ (ka-fe = 2 nhịp: quán cà phê).",
                                    "パーティー (pa-a-ti-i = 4 nhịp: bữa tiệc).",
                                    "チェックイン (che-k-ku-i-n = 5 nhịp: nhận phòng).",
                                ],
                                [
                                    "Lỗi thường gặp: đọc カフェ thành ka-fu-e (3 nhịp) → Đúng: đọc gọn 2 nhịp ka-fe.",
                                    "Lỗi thường gặp: bỏ qua âm ngắt ッ trong バッグ, コップ, チェック.",
                                ],
                            )
                        ],
                        "listening": j_listening(
                            ["カフェ、パーティー、オフィス、チェックイン。", "ホテルで チェックインします。", "フォークと コップを ください。"],
                            ["Quán cà phê, bữa tiệc, văn phòng, nhận phòng.", "Tôi làm thủ tục nhận phòng ở khách sạn.", "Cho tôi cái nĩa và cái cốc."],
                            "Tập nghe và đọc lại các tổ hợp フェ, ティ, フィ, チェ theo nhịp mượt mà.",
                            ["カフェ (quán cà phê)", "オフィス (văn phòng)", "チェックイン (nhận phòng)"],
                        ),
                        "summary": [
                            "Chữ nhỏ ァィゥェォ ghép với phụ âm trước tạo thành đúng 1 nhịp mora.",
                            "Âm ngắt Katakana viết bằng 「ッ」 nhỏ, có cách dừng hơi giống hệt 「っ」 trong Hiragana.",
                        ],
                        **j_pedagogy(
                            [
                                "Gạch dưới các tổ hợp có chữ nhỏ trong bảng từ vựng: フェ, ティ, フィ, チェ, フォ.",
                                "Đọc to từng từ rồi đếm nhịp để chắc chắn không tách rời nguyên âm nhỏ.",
                            ],
                            "Mẫu phân tích: オフィス = オ(1) + フィ(2) + ス(3) → 3 nhịp mora.",
                            "Viết lại 5 từ ngoại lai quen thuộc bằng Katakana: カフェ, オフィス, バッグ, コップ, パーティー.",
                            ["Không tách フィ thành fu-i.", "Giữ nhịp dừng rõ ở ッ trong コップ và チェックイン."],
                            "Mở rộng trên nền 46 chữ Katakana ở Bài 1.6 và 1.7.",
                            "Bài 1.9 luyện nghe và đọc thực đơn, biển báo kết hợp cả Hiragana lẫn Katakana.",
                        ),
                    },
                    [
                        j_mcq("Tổ hợp Katakana 「フェ」 trong từ 「カフェ」 được đọc là gì?", ["fe", "fu-e", "pe", "he"], "fe", "フ ghép với ェ nhỏ tạo thành 1 nhịp đọc là fe (カフェ = kafe)."),
                        j_mcq("Từ nào sau đây có nghĩa là 'văn phòng'?", ["オフィス", "パーティー", "フォーク", "バッグ"], "オフィス", "オフィス (ofisu — office) là văn phòng."),
                        j_match("Nối từ Katakana ngoại lai với nghĩa tiếng Việt:", {"カフェ": "quán cà phê", "チェックイン": "nhận phòng", "フォーク": "cái nĩa", "バッグ": "túi xách"}, "カフェ=quán cà phê, チェックイン=nhận phòng, フォーク=cái nĩa, バッグ=túi xách."),
                        j_fill("Viết từ Katakana có nghĩa là 'quán cà phê' (2 nhịp, dùng tổ hợp フェ):", ["カフェ"], "カ(ka) + フェ(fe) = カフェ.", hint="Ghép chữ ka và tổ hợp fe bằng Katakana"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u2-l4-kana-mixed-listening",
                    "Bài 1.9: Nghe hiểu & Đọc Thực đơn – Biển báo Hỗn hợp Hiragana–Katakana",
                    "listening",
                    "Nghe và đọc hiểu các mẫu hội thoại, thực đơn quán ăn và biển báo thực tế kết hợp tự nhiên giữa Hiragana và Katakana.",
                    {
                        "introduction": (
                            "Trong đời sống tại Nhật, câu văn luôn kết hợp Hiragana (trợ từ, động từ, tính từ) và Katakana "
                            "(tên món ăn, đồ uống, địa điểm ngoại lai). Bài học này giúp mắt và tai bạn chuyển đổi mượt mà "
                            "giữa hai bảng chữ mà không cần Romaji."
                        ),
                        "learning_objectives": [
                            "Nghe hiểu đơn gọi món gồm tên đồ uống/món ăn Katakana kết hợp cụm lịch sự Hiragana.",
                            "Đọc nhanh thực đơn và phân biệt phần Hiragana với phần Katakana trong cùng một câu.",
                            "Phản xạ nói câu gọi món cơ bản với 「〜を ください」.",
                        ],
                        "vocabulary": [
                            j_vocab("メニュー", "メニュー", "", "noun", "thực đơn", "メニューを みせて ください。", "Xin vui lòng cho tôi xem thực đơn."),
                            j_vocab("オレンジジュース", "オレンジジュース", "", "noun", "nước ép cam", "オレンジジュースを ひとつ ください。", "Cho tôi một ly nước cam."),
                            j_vocab("サンドイッチ", "サンドイッチ", "", "noun", "bánh mì kẹp", "ひるごはんに サンドイッチを たべます。", "Bữa trưa tôi ăn bánh mì kẹp."),
                            j_vocab("ください", "ください", "", "expression", "xin cho tôi ...", "みずを ください。", "Xin cho tôi nước lọc."),
                            j_vocab("いくら", "いくら", "", "pronoun", "bao nhiêu tiền", "この ケーキは いくら です か。", "Chiếc bánh ngọt này bao nhiêu tiền?"),
                        ],
                        "listening": j_listening(
                            [
                                "てんいん：いらっしゃいませ。ごちゅうもんは？",
                                "きゃく：すみません。ホットコーヒーを ひとつ と チーズケーキを ひとつ ください。",
                                "てんいん：ホットコーヒーと チーズケーキ ですね。ぜんぶで はっぴゃくえん です。",
                                "きゃく：はい、おねがいします。",
                            ],
                            [
                                "Nhân viên: Kính chào quý khách. Quý khách gọi món gì ạ?",
                                "Khách: Xin lỗi, cho tôi một cà phê nóng và một bánh phô mai.",
                                "Nhân viên: Một cà phê nóng và một bánh phô mai ạ. Tổng cộng là 800 yên.",
                                "Khách: Vâng, nhờ anh/chị ạ.",
                            ],
                            "Nghe lần đầu để bắt 2 từ khóa món ăn bằng Katakana; nghe lần hai để kiểm tra số lượng và tổng tiền.",
                            ["ホットコーヒー (cà phê nóng)", "チーズケーキ (bánh phô mai)", "〜を ひとつ ください (cho tôi 1 cái ...)"],
                        ),
                        "speaking": j_speaking(
                            "Đóng vai khách hàng tại quán cà phê, gọi 1 đồ uống và 1 món bánh bằng mẫu: すみません。___ と ___ を ください。",
                            "すみません。オレンジジュース と サンドイッチ を ください。",
                            [
                                "Phát âm rõ cụm すみません (su-mi-ma-se-n) ở giọng lịch sự.",
                                "Giữ nhịp rõ dấu trường âm ở ジュース và コーヒー.",
                            ],
                        ),
                        "summary": [
                            "Từ bài này trở đi, phần từ vựng N5 chuyển sang hiển thị Kana là chính để loại bỏ thói quen lệ thuộc Romaji.",
                            "Mẫu gọi món thiết yếu: [Món ăn/Đồ uống] を ください。",
                        ],
                        **j_pedagogy(
                            [
                                "Nghe đoạn hội thoại quán cà phê 2 lần không nhìn bản dịch tiếng Việt.",
                                "Tập thay thế món gọi bằng các từ Katakana đã học: アイス, ラーメン, コーヒー, サンドイッチ.",
                            ],
                            "Mẫu gọi món: コーヒー を ひとつ ください。(Cho tôi 1 ly cà phê).",
                            "Tự đọc thành tiếng lời thoại của khách hàng 3 lần với tốc độ tự nhiên.",
                            ["Đọc mượt cả Hiragana lẫn Katakana trong cùng một câu.", "Dùng đúng trợ từ を trước ください."],
                            "Kết hợp Hiragana Unit 1.1 và Katakana Bài 1.6–1.8.",
                            "Bài 1.10 là bài tổng hợp và kiểm định thành thạo Kana trước khi vào Chương 2.",
                        ),
                    },
                    [
                        j_mcq("Trong đoạn hội thoại quán cà phê, khách hàng đã gọi những món nào?", ["ホットコーヒー và チーズケーキ", "オレンジジュース và サンドイッチ", "ラーメン và ビール", "アイス và ケーキ"], "ホットコーヒー và チーズケーキ", "Khách hàng nói rõ: 「ホットコーヒーを ひとつ と チーズケーキを ひとつ ください」.", ex_type="listening_comprehension"),
                        j_mcq("Tổng số tiền nhân viên báo là bao nhiêu?", ["はっぴゃくえん (800 yên)", "ごひゃくえん (500 yên)", "せんえん (1000 yên)", "さんびゃくえん (300 yên)"], "はっぴゃくえん (800 yên)", "Nhân viên báo: 「ぜんぶで はっぴゃくえん です」 (Tổng cộng là 800 yên).", ex_type="listening_comprehension"),
                        j_order("Sắp xếp thành câu gọi món lịch sự 'Cho tôi một ly nước cam':", ["オレンジジュースを", "ひとつ", "ください。"], "Trật tự chuẩn: Danh từ + を + Số lượng (ひとつ) + ください。."),
                        j_fill("Điền 1 từ Hiragana lịch sự để hoàn thành câu gọi món: コーヒーを ___ 。(xin cho tôi)", ["ください"], "Mẫu câu gọi món/nhờ đưa đồ vật là 「N を ください」.", hint="4 chữ Hiragana nghĩa là xin cho tôi"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u2-l5-kana-mastery-check",
                    "Bài 1.10: Tổng hợp Đọc – Viết Kana & Chấm dứt phụ thuộc Romaji",
                    "reading",
                    "Đọc hiểu thông báo ngắn hỗn hợp Hiragana–Katakana, viết câu đúng chính tả Kana và hoàn thiện bước chuyển sang Chương 2.",
                    {
                        "introduction": (
                            "Trước khi bước vào ngữ pháp giao tiếp và chữ Hán (Kanji) ở Chương 2, bài tổng hợp này kiểm tra toàn diện "
                            "khả năng nhận diện Hiragana, Katakana, biến âm, âm ngắt, trường âm và các cặp chữ hay nhầm nhất."
                        ),
                        "learning_objectives": [
                            "Đọc hiểu đoạn thông báo cửa hàng viết hoàn toàn bằng Hiragana và Katakana (không Romaji).",
                            "Phân biệt không nhầm lẫn 4 cặp kinh điển: シ/ツ, ソ/ン, わ/れ/ね, ぬ/め.",
                            "Viết được 3–4 câu ngắn kết hợp đúng Hiragana (ngữ pháp) và Katakana (từ vay mượn).",
                        ],
                        "vocabulary": [
                            j_vocab("スーパー", "スーパー", "", "noun", "siêu thị", "スーパーで パンと ぎゅうにゅうを かいます。", "Tôi mua bánh mì và sữa ở siêu thị."),
                            j_vocab("パン", "パン", "", "noun", "bánh mì", "あさ パンを たべます。", "Buổi sáng tôi ăn bánh mì."),
                            j_vocab("バナナ", "バナナ", "", "noun", "quả chuối", "バナナは やすい です。", "Chuối thì rẻ."),
                            j_vocab("コンビニ", "コンビニ", "", "noun", "cửa hàng tiện lợi", "いえの ちかくに コンビニが あります。", "Gần nhà có cửa hàng tiện lợi."),
                        ],
                        "reading": j_reading(
                            "さくら カフェ の おしらせ\n"
                            "まいにち あさ はちじ から よる くじ まで あいています。\n"
                            "あたらしい メニュー：ベトナム コーヒー、チーズケーキ、マンゴー ジュース。\n"
                            "えきの まえの しろい ビル の いっかい です。ぜひ きて ください。",
                            "Thông báo của Quán cà phê Sakura: Mở cửa mỗi ngày từ 8 giờ sáng đến 9 giờ tối. Thực đơn mới: Cà phê Việt Nam, bánh phô mai, nước ép xoài. Tầng 1 tòa nhà trắng trước nhà ga. Nhất định hãy ghé qua nhé.",
                            title="Thông báo thực tế: さくら カフェ の おしらせ",
                            reading_questions=[
                                "Xác định các từ Katakana chỉ địa điểm và đồ uống trong thông báo.",
                                "Tìm hai từ có âm ngắt っ trong thông báo (いっかい) và đối chiếu cách đọc.",
                            ],
                        ),
                        "writing": j_writing(
                            "Viết 3 câu ngắn bằng Kana (không dùng Romaji) kể sáng nay bạn đi đâu (như カフェ, コンビニ, スーパー) và mua hoặc ăn gì.",
                            "あさ コンビニへ いきます。パンと コーヒーを かいます。とても おいしい です。",
                            [
                                "Viết từ ngoại lai (コンビニ, パン, コーヒー...) bằng Katakana.",
                                "Viết trợ từ (は, へ, を, で) và động từ bằng Hiragana chuẩn.",
                                "Dùng dấu 「。」 kết thúc mỗi câu.",
                            ],
                            word_count_target="35-70 ký tự Kana",
                        ),
                        "summary": [
                            "Đã hoàn thiện toàn bộ nền tảng Kana: 46 Hiragana + 46 Katakana + biến âm + âm ngắt + trường âm.",
                            "Từ Chương 2 trở đi, bài học dùng Kana kết hợp dần với chữ Kanji N5 kèm cách đọc Kana.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc to toàn bộ thông báo さくら カフェ trong vòng dưới 25 giây không vấp chữ nào.",
                                "Tự kiểm tra lại bất kỳ chữ nào còn ngập ngừng bằng Flashcards từ vựng.",
                            ],
                            "Mẫu phân biệt bảng chữ: パン(Katakana) を(Hiragana) たべます(Hiragana)。",
                            "Viết danh sách 5 món đồ bạn muốn mua ở siêu thị/cửa hàng tiện lợi hoàn toàn bằng Kana.",
                            ["Không viết lẫn Katakana vào trợ từ ngữ pháp.", "Đọc đúng ビル (tòa nhà) không nhầm thành ビール (bia)."],
                            "Tổng kết toàn bộ Chương 1 Hệ chữ Kana & Phát âm.",
                            "Chương 2 mở đầu giao tiếp cơ bản N5, mẫu câu です và những chữ Kanji đầu tiên.",
                        ),
                    },
                    [
                        j_mcq("Theo thông báo さくら カフェ, quán nằm ở đâu?", ["Tầng 1 tòa nhà trắng trước ga", "Tầng 2 gần siêu thị", "Bên trong cửa hàng tiện lợi", "Đối diện trường học"], "Tầng 1 tòa nhà trắng trước ga", "Thông báo ghi: 「えきの まえの しろい ビル の いっかい です」 (Tầng 1 tòa nhà trắng trước nhà ga).", ex_type="reading_comprehension"),
                        j_mcq("Món nào KHÔNG có trong danh sách thực đơn mới (あたらしい メニュー)?", ["サンドイッチ", "ベトナム コーヒー", "チーズケーキ", "マンゴー ジュース"], "サンドイッチ", "Thực đơn mới ghi: ベトナム コーヒー, チーズケーキ, マンゴー ジュース.", ex_type="reading_comprehension"),
                        j_match("Phân loại cặp chữ Katakana dễ nhầm về đúng âm đọc:", {"シ": "shi", "ツ": "tsu", "ソ": "so", "ン": "n"}, "シ=shi, ツ=tsu, ソ=so, ン=n."),
                        j_tf("Đúng hay Sai: Trong tiếng Nhật hiện đại, trợ từ ngữ pháp như は, を, で được viết bằng Hiragana.", True, "Đúng. Trợ từ và đuôi biến đổi ngữ pháp luôn viết bằng Hiragana; Katakana dùng cho từ vay mượn và nhấn mạnh."),
                    ],
                ),
            ],
            "unit_assessment": [
                j_mcq("[Đánh giá Unit 1.2] Chọn cặp từ Katakana có nghĩa lần lượt là 'tòa nhà' và 'bia':", ["ビル và ビール", "ビール và ビル", "パン và ペン", "カフェ và カメラ"], "ビル và ビール", "ビル (ngắn) là tòa nhà; ビール (có trường âm ー) là bia."),
                j_mcq("[Đánh giá Unit 1.2] Tổ hợp 「ティ」 trong từ 「パーティー」 đọc là gì?", ["ti", "te-i", "chi", "tsu"], "ti", "テ ghép với ィ nhỏ tạo thành 1 nhịp đọc là ti."),
                j_fill("[Đánh giá Unit 1.2] Viết từ Katakana có nghĩa là 'bánh mì' (2 chữ Katakana):", ["パン"], "パン (pan) là bánh mì, viết bằng bán đục パ và âm mũi ン.", hint="Hàng ハ bán đục + âm mũi"),
            ],
        },
    ],
    "chapter_assessment": [
        j_mcq("[Kiểm tra Chương 1] Chọn cách đọc đúng của từ 「がっこう」:", ["gakkou (4 nhịp)", "gakou (3 nhịp)", "kakko (3 nhịp)", "gatsu kou (4 nhịp)"], "gakkou (4 nhịp)", "が・っ・こ・う gồm âm đục が, âm ngắt っ và trường âm こう (tổng 4 nhịp)."),
        j_mcq("[Kiểm tra Chương 1] Chữ nào trong câu 「わたしは ほんを よみます」 được đọc khác với bảng chữ cái cơ bản khi làm trợ từ?", ["は (đọc wa) và を (đọc o)", "わ (đọc ha) và の (đọc mo)", "ほ (đọc bo) và ん (đọc na)", "よ (đọc ro) và す (đọc tsu)"], "は (đọc wa) và を (đọc o)", "Trợ từ chủ đề は đọc là wa, trợ từ tân ngữ を đọc là o."),
        j_mcq("[Kiểm tra Chương 1] Chọn đáp án đúng cho cặp chữ Katakana 「シ」 và 「ン」:", ["Cả hai đều có nét dài hất từ dưới lên", "Cả hai đều kéo từ trên xuống", "シ đọc là tsu, ン đọc là so", "シ và ン là chữ Hiragana"], "Cả hai đều có nét dài hất từ dưới lên", "Mẹo nhận diện: シ (shi) và ン (n) đều hất nét dài từ dưới lên; ツ (tsu) và ソ (so) kéo từ trên xuống."),
        j_fill("[Kiểm tra Chương 1] Điền từ Hiragana nghĩa là 'con tem' (chú ý có âm ngắt っ nhỏ):", ["きって"], "きって (kitte — con tem) có âm ngắt っ nhỏ ở giữa, khác với きて (hãy đến).", hint="3 ký tự Hiragana bắt đầu bằng き"),
    ],
}
