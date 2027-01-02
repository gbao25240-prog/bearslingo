"""JLPT N4 Master Curriculum — Module 5: Passive, Causative, Keigo Foundations, N4 Kanji Synthesis & Capstone.

Structure: 1 Unit × 5 Lessons = 5 Full Master Lessons + 1 Unit Assessment + Module 5 Assessment + JA_N4_FINAL_ASSESSMENT (12 Qs).
Covers:
- Lesson 5.1: Passive Form (受身形), Causative Form (使役形) & Causative-Passive Intro (させられる).
- Lesson 5.2: Keigo Foundations — Sonkeigo (尊敬語) & Kenjougo (謙譲語) essential workplace verbs & polite patterns.
- Lesson 5.3: N4 Kanji Core Synthesis (~110+ unique N4 Kanji across M1-M5; cumulative ~215+ Kanji with N5!).
- Lesson 5.4: Integrated N4 Medium Reading & Multi-Turn Listening Practice.
- Lesson 5.5: Cumulative JLPT N4 Readiness Capstone & Transition Guide to N3 (with explicit non-official-JLPT disclaimer).
"""

from __future__ import annotations

from app.services.curriculum_packs.part32_ja_master.helpers import (
    j_fill,
    j_grammar,
    j_kanji,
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

JA_N4_MODULE_5: dict = {
    "title": "Chương 5: Bị động, Sai khiến, Kính ngữ Cơ bản & Tổng kết JLPT N4",
    "description": (
        "Hoàn thiện 3 đỉnh cao ngữ pháp cuối cùng của JLPT N4: Thể Bị động (受身), Thể Sai khiến (使役), "
        "Kính ngữ nền tảng (尊敬語・謙譲語), tổng hợp Kanji N4, Đọc – Nghe tích hợp và Đánh giá Năng lực N4."
    ),
    "objectives": [
        "Chia và vận dụng đúng Thể Bị động (kể cả bị động phiền toái), Thể Sai khiến (cho phép/yêu cầu) và nhận diện Sai khiến – Bị động.",
        "Phân biệt rạch ròi Tôn kính ngữ (nâng đối phương) và Khiêm nhường ngữ (hạ mình) trên bộ động từ công sở cốt lõi.",
        "Đọc hiểu đoạn văn trung bình, nghe hội thoại N4 tích hợp và hoàn thành bài kiểm tra tổng kết JLPT N4.",
    ],
    "units": [
        {
            "title": "Unit 5.1: Bị động, Sai khiến, Kính ngữ Nền tảng, Kanji Tổng hợp & Sẵn sàng N4",
            "description": "Đỉnh cao ngữ pháp N4 (受身・使役・敬語), tổng hợp Kanji N4 và đánh giá năng lực tổng hợp.",
            "lessons": [
                j_lesson(
                    "ja-n4-u8-l1-passive-causative",
                    "Bài 5.1: Thể Bị động (受身形), Thể Sai khiến (使役形) & Giới thiệu Sai khiến – Bị động",
                    "grammar",
                    "Chia đúng Thể Bị động (kể cả bị động phiền toái) và Thể Sai khiến (cho phép/bắt làm), đồng thời nhận diện dạng Sai khiến – Bị động (させられる).",
                    {
                        "introduction": (
                            "Bị động (受身 — うけみ) và Sai khiến (使役 — しえき) là dấu mốc quan trọng nhất phân tách trình độ N4 "
                            "với sơ cấp N5. Đặc biệt, tiếng Nhật có dạng 'bị động phiền toái' (ví dụ: bị trời mưa làm ướt, bị giẫm chân trên tàu) "
                            "và dạng sai khiến xin phép cực lịch sự 「〜させて ください」."
                        ),
                        "learning_objectives": [
                            "Chia chuẩn Thể Bị động: Nhóm 1 (cột う→あ+れる, い→われる), Nhóm 2 (+られる), 来る→来られる (こられる), する→される.",
                            "Chia chuẩn Thể Sai khiến: Nhóm 1 (cột う→あ+せる, い→わせる), Nhóm 2 (+させる), 来る→来させる (こさせる), する→させる.",
                            "Phân biệt hai nghĩa của Thể Sai khiến (bắt làm vs cho phép làm) và mẫu xin phép 「〜させて ください」 cùng nhận diện Sai khiến – Bị động 「〜させられる」 (bị bắt phải làm).",
                        ],
                        "vocabulary": [
                            j_vocab("褒める", "ほめる", "", "verb", "khen ngợi (Bị động: 褒められる)", "せんせいに さくぶんを ほめられました。", "Tôi được thầy khen bài văn."),
                            j_vocab("叱る", "しかる", "", "verb", "mắng (Bị động: 叱られる)", "おくれて、ぶちょうに しかられました。", "Vì đến muộn nên tôi bị trưởng phòng mắng."),
                            j_vocab("踏む", "ふむ", "", "verb", "giẫm lên (Bị động: 踏まれる)", "でんしゃの なかで あしを ふまれました。", "Trên tàu điện tôi bị giẫm vào chân."),
                            j_vocab("雨に降られる", "あめにふられる", "", "expression", "bị dính mưa (bị động phiền toái)", "かえりに あめに ふられて こまりました。", "Lúc về bị dính mưa nên thật khổ sở."),
                            j_vocab("休ませる", "やすませる", "", "verb", "cho nghỉ / bắt nghỉ", "あした かいしゃを やすませて ください。", "Ngày mai xin hãy cho tôi nghỉ làm."),
                            j_vocab("待たされる", "またされる", "", "verb", "bị bắt phải chờ (sai khiến – bị động)", "びょういんで いちじかんも またされました。", "Ở bệnh viện tôi bị bắt phải chờ tận 1 tiếng."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Thể Bị động (受身) · Thể Sai khiến (使役) · Sai khiến – Bị động (使役受身)",
                                "Bị động: N(người bị) は N(tác nhân) に V(bị động) | Sai khiến: A は B に/を V(sai khiến) | Xin phép: V(sai khiến て) ください",
                                "Trong câu bị động, tác nhân gây ra hành động luôn đánh dấu bằng trợ từ 「に」 (せんせいに ほめられた). Ngoài bị động trực tiếp còn có bị động mô tả công trình/phát minh (この 建物は 100年前に 建てられました — dùng によって cho tác giả sáng tạo). Với Thể Sai khiến, lưu ý mẫu 「V(sai khiến て) ください」 dùng khi xin phép lịch sự để tự mình làm việc gì (như ちょっと 考えさせて ください — Xin cho tôi suy nghĩ một chút). Sai khiến – Bị động 「〜させられる」 diễn tả cảm giác bất đắc dĩ bị bắt phải làm gì (飲まされる, 待たされる).",
                                [
                                    "わたしは どろぼうに さいふを ぬすまれました。(Tôi bị tên trộm lấy mất ví.)",
                                    "ははは おとうとに やさいを たべさせました。(Mẹ bắt em trai ăn rau.)",
                                    "わたしの けいけんを はなさせて ください。(Xin hãy cho phép tôi kể về kinh nghiệm của mình.)",
                                ],
                                [
                                    "Lỗi thường gặp: nhầm trợ từ tác nhân trong câu bị động (せんせいを ほめられた) → Đúng: tác nhân luôn là 「に」 (せんせいに ほめられた).",
                                    "Lỗi thường gặp: chia Nhóm 1 đuôi い sai sang あれる (買あれる) → Đúng: đổi sang われる (買われる) / わせる (買わせる).",
                                ],
                            )
                        ],
                        "summary": [
                            "Bị động: Nhóm 1 + あれる, Nhóm 2 + られる, 来る→こられる, する→される (tác nhân dùng に).",
                            "Sai khiến: Nhóm 1 + あせる, Nhóm 2 + させる, 来る→こさせる, する→させる; xin phép lịch sự: 「〜させて ください」.",
                            "Sai khiến – Bị động (〜させられる / Nhóm 1 rút gọn 〜される): bị bắt buộc làm gì một cách bất đắc dĩ.",
                        ],
                        **j_pedagogy(
                            [
                                "Lập bảng chia Bị động và Sai khiến cho 5 động từ: 読む, 買う, 食べる, 来る, する.",
                                "Đặt 1 câu bị động phiền toái (dính mưa/giẫm chân) và 1 câu xin phép lịch sự với 〜させて ください.",
                            ],
                            "Bảng đối chiếu nhanh: 読む → 読まれる (bị động) · 読ませる (sai khiến) · 読まされる (bị bắt đọc).",
                            "Viết 3 câu thực tế: 1 việc bạn được khen/bị mắng (bị động), 1 câu xin phép nghỉ học (させてください), 1 lần bị bắt đợi lâu (待たされた).",
                            ["Luôn dùng trợ từ 「に」 cho người thực hiện hành động trong câu bị động.", "Chia đúng 来る → こられる (bị động) và こさせる (sai khiến)."],
                            "Mở đầu Chương 5 — chương cuối cùng của JLPT N4.",
                            "Bài 5.2 chinh phục Kính ngữ nền tảng (Tôn kính ngữ và Khiêm nhường ngữ).",
                        ),
                    },
                    [
                        j_mcq("Chọn câu bị động ĐÚNG ngữ pháp 'Tôi đã được thầy khen bài văn':", ["わたしは せんせいに さくぶんを ほめられました。", "わたしは せんせいを さくぶんに ほめられました。", "わたしは せんせいに さくぶんを ほめさせました。", "せんせいは わたしに さくぶんを ほめられました。"], "わたしは せんせいに さくぶんを ほめられました。", "Chủ ngữ là người nhận tác động (わたしは), tác nhân dùng 「に」 (せんせいに), 褒める (Nhóm 2) → 褒められる."),
                        j_mcq("Khi muốn xin phép lịch sự 'Xin hãy cho tôi suy nghĩ thêm một chút' (考える → 考えさせる), chọn câu đúng:", ["もう すこし かんがえさせて ください。", "もう すこし かんがえられて ください。", "もう すこし かんがえさせて あります。", "もう すこし かんがえさせられて ください。"], "もう すこし かんがえさせて ください。", "Mẫu xin phép để tự mình làm việc gì là 「V(sai khiến て) ください」: 考えさせて ください."),
                        j_mcq("Câu 「えきで ともだちに さんじゅっぷんも またされました」 mang sắc thái nào?", ["Tôi bị bạn bắt phải chờ đợi tận 30 phút", "Tôi chủ động mời bạn chờ thêm 30 phút", "Tôi đã hẹn gặp bạn trong đúng 30 phút", "Bạn tôi đang đợi tôi ở cửa ga 30 phút"], "Tôi bị bạn bắt phải chờ đợi tận 30 phút", "待たされる là dạng Sai khiến – Bị động rút gọn của 待つ, diễn tả sự bị buộc phải chờ rất khó chịu."),
                        j_fill("Chia động từ 「降る」 (rơi — mưa) sang thể bị động lịch sự (Hiragana, trước ました): あめに ___ ました。(bị dính mưa)", ["ふられ"], "降る (ふる — Nhóm 1 đuôi る → ら + れる) = ふられる → lịch sự ふられました.", hint="3 chữ Hiragana, gốc bị động của ふります"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u8-l2-keigo-foundations",
                    "Bài 5.2: Kính ngữ Nền tảng — Tôn kính ngữ (尊敬語) & Khiêm nhường ngữ (謙譲語)",
                    "grammar",
                    "Phân biệt rạch ròi nguyên tắc nâng đối phương (尊敬語) và hạ mình (謙譲語), thuộc bộ động từ kính ngữ đặc biệt quan trọng nhất ở công sở và JLPT N4.",
                    {
                        "introduction": (
                            "Kính ngữ (敬語 — けいご) là nền tảng của giao tiếp chuyên nghiệp tại Nhật. "
                            "Ở trình độ N4, bạn không cần nhớ toàn bộ kính ngữ cao cấp mà chỉ cần nắm thật chắc nguyên tắc phân biệt "
                            "2 nhánh (Tôn kính ngữ vs Khiêm nhường ngữ) cùng 8 cặp động từ đặc biệt tần suất cao nhất."
                        ),
                        "learning_objectives": [
                            "Hiểu đúng bản chất: Tôn kính ngữ (尊敬語) dùng cho HÀNH ĐỘNG CỦA ĐỐI PHƯƠNG (khách hàng, cấp trên, giáo viên); Khiêm nhường ngữ (謙譲語) dùng cho HÀNH ĐỘNG CỦA BẢN THÂN MÌNH hướng về họ.",
                            "Thuộc bộ động từ Tôn kính ngữ cốt lõi: いらっしゃる (đi/đến/ở), おっしゃる (nói), 召し上がる (ăn/uống), ご覧になる (xem), なさる (làm), ご存じです (biết) và công thức 「お Vます になります」.",
                            "Thuộc bộ động từ Khiêm nhường ngữ cốt lõi: 参る (đi/đến), 申す (nói/tên là), いただく (ăn/uống/nhận), 拝見する (xem), いたす (làm), 存じております (biết) và công thức 「お Vます します」.",
                        ],
                        "vocabulary": [
                            j_vocab("いらっしゃる", "いらっしゃる", "", "verb", "đi / đến / ở (Tôn kính ngữ)", "しゃちょうは いま かいぎしつに いらっしゃいます。", "Giám đốc hiện đang ở trong phòng họp."),
                            j_vocab("おっしゃる", "おっしゃる", "", "verb", "nói (Tôn kính ngữ)", "せんせいが おっしゃった とおり です。", "Đúng như những gì thầy đã nói."),
                            j_vocab("召し上がる", "めしあがる", "", "verb", "ăn / uống (Tôn kính ngữ)", "おちゃを めしあがって ください。", "Xin mời quý khách dùng trà."),
                            j_vocab("参る", "まいる", "", "verb", "đi / đến (Khiêm nhường ngữ)", "あした じゅうじに おうかがいして まいります (hoặc まいります)。", "Ngày mai lúc 10 giờ tôi xin phép đến."),
                            j_vocab("申す", "もうす", "", "verb", "nói / tên là (Khiêm nhường ngữ)", "ベトナムから まいりました みんと もうします。", "Tôi tên là Minh, đến từ Việt Nam."),
                            j_vocab("拝見する", "はいけんする", "", "verb", "xem / đọc (Khiêm nhường ngữ)", "メールを はいけんしました。", "Tôi đã xem email của anh/chị rồi ạ."),
                            j_vocab("いただく", "いただく", "", "verb", "nhận / ăn / uống (Khiêm nhường ngữ)", "すてきな おみやげを いただきました。", "Tôi xin phép nhận món quà lưu niệm tuyệt vời này."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Quy tắc Vàng Kính ngữ N4: Tôn kính ngữ (Đối phương) vs Khiêm nhường ngữ (Bản thân)",
                                "Tôn kính ngữ (người trên làm): いらっしゃる / おっしゃる / 召し上がる / お Vます になる | Khiêm nhường ngữ (mình làm): 参る / 申す / 拝見する / お Vます する",
                                "Sai lầm lớn nhất của người mới học là dùng Tôn kính ngữ cho hành động của chính mình (như nói 「わたしは かいぎしつに いらっしゃいます」 → CỰC SAI vì tự tôn mình lên!). Hãy luôn tự hỏi 1 câu trước khi chọn động từ: 'Ai là chủ ngữ của hành động này?' Nếu là thầy cô/sếp/khách hàng → Tôn kính ngữ. Nếu là bản thân mình → Khiêm nhường ngữ.",
                                [
                                    "Đối phương làm (Tôn kính): しゃちょう、この しりょうを ごらんに なりました か。(Giám đốc đã xem tài liệu này chưa ạ?)",
                                    "Bản thân làm (Khiêm nhường): はい、さきほど しりょうを はいけんしました。(Vâng, lúc nãy tôi đã xem tài liệu rồi ạ.)",
                                    "Hỗ trợ lịch sự (Khiêm nhường): おにもつを おもちしましょうか。(Để tôi xách giúp hành lý cho quý khách nhé?)",
                                ],
                                [
                                    "Lỗi thường gặp: dùng 「いらっしゃる / 召し上がる」 cho bản thân mình → Đúng: bản thân phải dùng 「参る / おります / いただく」.",
                                    "Lỗi thường gặp: quên mất dạng lịch sự của 「いらっしゃる」 là 「いらっしゃいます」 (bỏ る đổi thành い trước ます: いらっしゃる→いらっしゃいます, おっしゃる→おっしゃいます).",
                                ],
                            )
                        ],
                        "summary": [
                            "Tôn kính ngữ (hành động của đối phương): いらっしゃる, おっしゃる, 召し上がる, ご覧になる, お Vます になる.",
                            "Khiêm nhường ngữ (hành động của bản thân): 参る, 申す, いただく, 拝見する, お Vます する.",
                        ],
                        **j_pedagogy(
                            [
                                "Học thuộc bảng đối xứng 5 cặp động từ kinh điển: 行く/来る(いらっしゃる↔参る), 言う(おっしゃる↔申す), 食べる/飲む(召し上がる↔いただく), 見る(ご覧になる↔拝見する), する(なさる↔いたす).",
                                "Kiểm tra nhanh chủ ngữ của 4 câu công sở xem phải chọn Tôn kính hay Khiêm nhường.",
                            ],
                            "Mẹo nhớ 2 công thức tổng quát: お + Vます + になる (đối phương làm) ≠ お + Vます + する (mình làm cho đối phương).",
                            "Tự giới thiệu bản thân trong buổi phỏng vấn việc làm bằng Khiêm nhường ngữ (参りました, 申します, よろしくお願いいたします).",
                            ["Tuyệt đối không dùng いらっしゃる hay 召し上がる cho chính mình.", "Chia đúng いらっしゃいます và おっしゃいます (không viết いらっしゃります)."],
                            "Tiếp nối Thể Bị động – Sai khiến ở Bài 5.1.",
                            "Bài 5.3 tổng hợp loạt Kanji N4 quan trọng cuối cùng (đạt 100+ Kanji N4 riêng biệt).",
                        ),
                    },
                    [
                        j_mcq("Khi hỏi lễ tân 'Giám đốc Sato hiện có ở công ty không ạ?', chọn câu dùng Tôn kính ngữ ĐÚNG:", ["さとうしゃちょうは いま いらっしゃいます か。", "さとうしゃちょうは いま まいります か。", "さとうしゃちょうは いま おります か。", "さとうしゃちょうは いま もうします か。"], "さとうしゃちょうは いま いらっしゃいます か。", "Hành động của Giám đốc (đối phương tôn trọng) dùng Tôn kính ngữ 「いらっしゃる」 → 「いらっしゃいます」."),
                        j_mcq("Khi bạn trả lời khách hàng rằng 'Tôi đã xem email của anh rồi ạ', chọn câu Khiêm nhường ngữ ĐÚNG:", ["メールを はいけんしました。", "メールを ごらんに なりました。", "メールを おっしゃいました。", "メールを めしあがりました。"], "メールを はいけんしました。", "Hành động 'xem' của chính bản thân mình hướng tới khách hàng dùng Khiêm nhường ngữ 「拝見します (はいけんします)」."),
                        j_match("Ghép động từ thường với dạng Tôn kính ngữ (cho đối phương) tương ứng:", {"行く・来る・いる": "いらっしゃる", "言う": "おっしゃる", "食べる・飲む": "召し上がる", "見る": "ご覧になる"}, "行く/来る/いる=いらっしゃる, 言う=おっしゃる, 食べる/飲む=召し上がる, 見る=ご覧になる."),
                        j_fill("Điền động từ Khiêm nhường ngữ khi tự giới thiệu tên trong phỏng vấn (Hiragana, trước ます): みんと ___ ます。", ["もうし"], "申す (もうす) chia lịch sự là 「申します (もうします)」: ミンと 申します (Tôi tên là Minh).", hint="3 chữ Hiragana, gốc lịch sự của もうす"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u8-l3-kanji-n4-synthesis",
                    "Bài 5.3: Tổng hợp Kanji N4 Cốt lõi (文化・経験・説明・準備・連絡・必要・大切・特別・親切・安全・危険・自由・自然・世界)",
                    "vocabulary",
                    "Hoàn thiện ~105+ chữ Kanji N4 cốt lõi (cộng dồn trên ~210 chữ Kanji cùng N5) bằng 14 cặp từ ghép Hán-Nhật tần suất cao nhất trong đề đọc N4.",
                    {
                        "introduction": (
                            "Từ 71 chữ Kanji N4 ở Chương 1–3, bài tổng hợp này bổ sung 28 chữ Kanji trọng điểm (gắn thành 14 từ ghép đôi quen thuộc "
                            "với người Việt nhờ âm Hán-Việt gần gũi: Văn hóa, Kinh nghiệm, Giải thích, Chuẩn bị, Liên lạc, Cần thiết, An toàn, Nguy hiểm, Thế giới...)."
                        ),
                        "learning_objectives": [
                            "Đọc và hiểu nhanh 14 từ ghép Kanji 2 chữ tần suất cao nhất trong văn bản N4.",
                            "Tận dụng lợi thế âm Hán-Việt của người Việt để suy đoán nhanh nghĩa từ ghép nhưng luôn kiểm tra cách đọc tiếng Nhật chuẩn.",
                            "Phân biệt các cặp đối nghĩa quan trọng: 安全 (an toàn) vs 危険 (nguy hiểm), 必要 (cần thiết), 大切 (quan trọng).",
                        ],
                        "kanji_list": [
                            j_kanji("文・化・経・験", "văn hóa / kinh nghiệm", "ブン・カ・ケイ・ケン", "", ["文化 (ぶんか: văn hóa)", "経験 (けいけん: kinh nghiệm)", "作文 (さくぶん)"], "Âm Hán-Việt cực sát: Văn Hóa, Kinh Nghiệm."),
                            j_kanji("説・明・準・備", "giải thích / chuẩn bị", "セツ・メイ・ジュン・ビ", "あか(るい)", ["説明 (せつめい: giải thích)", "準備 (じゅんび: chuẩn bị)", "明るい (あかるい: sáng sủa)"], "Hai động từ する xuất hiện liên tục ở trường học và công ty."),
                            j_kanji("連・絡・必・要", "liên lạc / cần thiết", "レン・ラク・ヒツ・ヨウ", "かなら(ず)・い(る)", ["連絡 (れんらく: liên lạc)", "必要 (ひつよう: cần thiết)", "必ず (かならず: nhất định)"], "必要 là tính từ đuôi な (必要な もの)."),
                            j_kanji("切・特・別・親", "quan trọng / đặc biệt / thân thiện", "セツ・トク・ベツ・シン", "き(る)・おや・した(しい)", ["大切 (たいせつ: quý trọng)", "特別 (とくべつ: đặc biệt)", "親切 (しんせつ: tốt bụng)", "両親 (りょうしん: bố mẹ)"], "Chú ý 切 đọc せつ trong 大切/親切 và きる trong 切る (cắt)."),
                            j_kanji("危・険・自・由", "nguy hiểm / tự do", "キ・ケン・ジ・ユウ", "あぶ(ない)", ["危険 (きけん: nguy hiểm)", "安全 (あんぜん: an toàn)", "自由 (じゆう: tự do)", "自分 (じぶん: bản thân)"], "危 đứng một mình là 危ない (あぶない — nguy hiểm)."),
                            j_kanji("然・世・界・産", "thiên nhiên / thế giới / sản vật", "ゼン・セ・カイ・サン", "う(む)", ["自然 (しぜん: thiên nhiên)", "世界 (せかい: thế giới)", "お土産 (おみやげ: quà đặc sản)", "産業 (さんぎょう)"], "自然 (しぜん) và 世界 (せかい) là chủ đề rất hay gặp trong bài đọc N4."),
                            j_kanji("注・意・決・定・参・加", "chú ý / quyết định / tham gia", "チュウ・イ・ケツ・テイ・サン・カ", "そそ(ぐ)・き(める)", ["注意 (ちゅうい: chú ý)", "決定 (けってい: quyết định)", "参加 (さんか: tham gia)"], "Cụm từ ghép hay gặp trong thông báo trường học và công sở."),
                            j_kanji("正・確・便・利・特・別", "chính xác / tiện lợi / đặc biệt", "セイ・カク・ベン・リ", "ただ(しい)・たし(か)", ["正しい (ただしい: đúng)", "確かめる (たしかめる: kiểm tra)", "便利 (べんり: tiện lợi)", "利用 (りよう: sử dụng)"], "Bổ sung các tính từ và động từ công sở quan trọng bậc N4."),
                        ],
                        "vocabulary": [
                            j_vocab("文化", "ぶんか", "", "noun", "văn hóa", "にほんの ぶんかに きょうみが あります。", "Tôi có hứng thú với văn hóa Nhật Bản."),
                            j_vocab("経験", "けいけん", "", "noun", "kinh nghiệm", "にほんごを おしえた けいけんが あります。", "Tôi có kinh nghiệm dạy tiếng Nhật."),
                            j_vocab("説明", "せつめい", "", "noun", "sự giải thích", "てんいんが ていねいに せつめいして くれました。", "Nhân viên đã giải thích rất tận tình."),
                            j_vocab("必要（な）", "ひつよう", "", "na-adjective", "cần thiết", "りょこうに ひつような ものを じゅんびします。", "Tôi chuẩn bị những thứ cần thiết cho chuyến đi."),
                            j_vocab("安全（な）", "あんぜん", "", "na-adjective", "an toàn", "この まちは よるでも あんぜん です。", "Thành phố này ngay cả ban đêm cũng an toàn."),
                            j_vocab("危険（な）", "きけん", "", "na-adjective", "nguy hiểm", "たいふうの ときは そとへ でると きけん です。", "Khi có bão ra ngoài sẽ rất nguy hiểm."),
                            j_vocab("自然", "しぜん", "", "noun", "thiên nhiên", "ほっかいどうは しぜんが ゆたか です。", "Hokkaido có thiên nhiên trù phú."),
                            j_vocab("世界", "せかい", "", "noun", "thế giới", "せかいじゅうの ひとと ともだちに なりたい です。", "Tôi muốn kết bạn với người khắp thế giới."),
                        ],
                        "summary": [
                            "Tổng hợp toàn khóa N4 đạt 95+ chữ Kanji N4 chuyên biệt (cộng dồn với ~105 chữ N5 tạo nền tảng ~200+ chữ Kanji cốt lõi không trùng lặp).",
                            "Ghi nhớ: 必要, 大切, 特別, 親切, 安全, 危険 đều là tính từ đuôi な (thêm な trước danh từ).",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc to toàn bộ 14 từ ghép Kanji chỉ nhìn chữ Hán không nhìn phiên âm Kana.",
                                "Phân loại các từ ghép thành Danh từ vs Tính từ な để nối ngữ pháp chính xác.",
                            ],
                            "Lợi thế cho người Việt: 文化(Văn hóa), 経験(Kinh nghiệm), 説明(Thuyết minh/Giải thích), 連絡(Liên lạc), 安全(An toàn), 世界(Thế giới).",
                            "Đặt 3 câu sử dụng ít nhất 2 từ ghép trong bài mỗi câu (ví dụ: 文化 + 経験, 準備 + 必要, 安全 + 危険).",
                            ["Đọc đúng 自然 (しぜん — không đọc じぜん) và 自由 (じゆう).", "Thêm な sau 必要, 大切, 安全 khi đứng trước danh từ."],
                            "Tổng hợp Kanji toàn khóa N4 sau 5 chương.",
                            "Bài 5.4 luyện Đọc hiểu đoạn văn trung bình và Nghe hiểu đa lượt tích hợp N4.",
                        ),
                    },
                    [
                        j_mcq("Cách đọc chính xác của cặp từ 「自然」 (thiên nhiên) và 「自由」 (tự do) lần lượt là:", ["しぜん và じゆう", "じぜん và しゆう", "しねん và じゆ", "しぜん và じゆ"], "しぜん và じゆう", "Chú ý bẫy phát âm N4: 自然 đọc là しぜん (âm trong し), còn 自由 đọc là じゆう (âm đục じ + trường âm ゆう)."),
                        j_mcq("Cặp từ trái nghĩa 「安全」 và 「危険」 có nghĩa và cách đọc lần lượt là:", ["あんぜん (an toàn) và きけん (nguy hiểm)", "しんせつ (tốt bụng) và たいせつ (quan trọng)", "じゅんび (chuẩn bị) và れんらく (liên lạc)", "せつめい (giải thích) và けいけん (kinh nghiệm)"], "あんぜん (an toàn) và きけん (nguy hiểm)", "安全 (あんぜん) = an toàn; 危険 (きけん) = nguy hiểm."),
                        j_match("Nối từ ghép Kanji N4 Chương 5 với cách đọc Kana chính xác:", {"経験": "けいけん", "説明": "せつめい", "必要": "ひつよう", "世界": "せかい"}, "経験=けいけん, 説明=せつめい, 必要=ひつよう, 世界=せかい."),
                        j_fill("Viết cách đọc Hiragana của từ 「準備」 (chuẩn bị):", ["じゅんび"], "準(じゅん) + 備(び) = じゅんび.", hint="4 chữ Hiragana bắt đầu bằng じゅ"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u8-l4-n4-reading-listening-integrated",
                    "Bài 5.4: Đọc hiểu Đoạn văn Trung bình & Nghe hiểu Tích hợp JLPT N4",
                    "listening",
                    "Đọc hiểu đoạn văn trung bình ~280 ký tự và nghe hội thoại nhiều lượt tốc độ chuẩn N4 tích hợp đủ ngữ pháp Chương 1–5.",
                    {
                        "introduction": (
                            "Bài luyện tập tích hợp mô phỏng độ phức tạp thực tế của trình độ JLPT N4: "
                            "văn bản dài hơn kết hợp mệnh đề định ngữ, bị động, cho – nhận, nguyên nhân – tương phản, "
                            "cùng hội thoại công sở sử dụng kính ngữ cơ bản."
                        ),
                        "learning_objectives": [
                            "Đọc hiểu đoạn văn trung bình 280+ ký tự và xác định chính xác chi tiết, trình tự sự kiện và thông điệp chính.",
                            "Nghe hiểu hội thoại khách hàng – nhân viên lễ tân sử dụng Tôn kính ngữ và Khiêm nhường ngữ cơ bản.",
                            "Giữ tốc độ đọc – nghe ổn định mà không bị dừng lại khi gặp 1–2 từ lạ.",
                        ],
                        "vocabulary": [
                            j_vocab("ボランティア", "ボランティア", "", "noun", "tình nguyện viên", "ちいきの ボランティアに さんかしました。", "Tôi đã tham gia tình nguyện tại địa phương."),
                            j_vocab("地域", "ちいき", "", "noun", "khu vực / địa phương", "ちいきの ひとと こうりゅうできました。", "Tôi đã giao lưu được với người dân địa phương."),
                            j_vocab("受付", "うけつけ", "", "noun", "quầy lễ tân / tiếp tân", "いっかいの うけつけで なまえを いって ください。", "Xin hãy báo tên ở quầy lễ tân tầng 1."),
                            j_vocab("ご案内する", "ごあんないする", "", "verb", "hướng dẫn / dẫn đường (Khiêm nhường)", "かいぎしつへ ごあんないいたします。", "Tôi xin phép dẫn quý khách tới phòng họp."),
                        ],
                        "reading": j_reading(
                            "わたしは 先月、地域の 日本語 交流 ボランティア に 参加しました。\n"
                            "最初 は 日本語 で うまく 説明できる かどうか とても 心配でした が、先輩 に 準備 を 手伝って もらった ので、安心 して 当日（とうじつ）を 迎える（むかえる）ことが できました。\n"
                            "イベント では、ベトナム の 文化 や 料理 に ついて 紹介させて もらいました。\n"
                            "参加した 地域 の 人 たち から いろいろな 質問 を されました が、ゆっくり 丁寧に 答える と、みんな とても 喜んで くれました。\n"
                            "帰り に 少し 雨 に 降られて しまいました が、本当に 素晴らしい 経験 に なりました。\n"
                            "これからも こういう 活動 に 積極的に 参加して いきたい と 思っています。",
                            "Tháng trước tôi đã tham gia hoạt động tình nguyện giao lưu tiếng Nhật tại địa phương. Ban đầu tôi rất lo không biết mình có giải thích tốt bằng tiếng Nhật được hay không, nhưng vì được tiền bối giúp chuẩn bị nên tôi đã yên tâm bước vào ngày sự kiện. Tại sự kiện, tôi được phép giới thiệu về văn hóa và ẩm thực Việt Nam. Dù được người dân địa phương tham gia đặt rất nhiều câu hỏi, nhưng khi tôi trả lời chậm rãi và lịch sự thì mọi người đều rất vui. Lúc về tuy lỡ bị dính một chút mưa nhưng thực sự đã trở thành một trải nghiệm tuyệt vời. Từ nay về sau tôi cũng muốn tiếp tục tích cực tham gia những hoạt động như thế này.",
                            title="Bài đọc Tích hợp N4: 地域 ボランティア の 経験",
                            reading_questions=[
                                "Nhận diện 6 điểm ngữ pháp N4 đan xen trong cùng bài đọc: 説明できるかどうか, 手伝ってもらったので, 紹介させてもらいました, 質問をされました, 喜んでくれました, 雨に降られてしまいました.",
                                "Xác định yếu tố giúp tác giả bớt lo lắng trước ngày diễn ra sự kiện.",
                            ],
                        ),
                        "listening": j_listening(
                            [
                                "うけつけ：いらっしゃいませ。ごようけんを おうかがいいたします。",
                                "きゃく：ベトナム しょうじ の みんと もうします。じゅうじに やまだぶちょうと おやくそくが あります。",
                                "うけつけ：みんさま ですね。しょうしょう おまち ください。…おまたせいたしました。やまだは いま かいぎしつに おります ので、ごあんないいたします。こちらへ どうぞ。",
                                "きゃく：ありがとうございます。",
                                "うけつけ：あ、エレベーターは いま てんけんちゅう なので、おくの エレベーターを おつかい ください。おのみものは コーヒーと おちゃ、どちらを めしあがります か。",
                                "きゃく：おちゃを いただきます。",
                            ],
                            [
                                "Lễ tân: Kính chào quý khách. Xin hỏi quý khách cần liên hệ việc gì ạ?",
                                "Khách: Tôi tên là Minh của công ty Thương mại Việt Nam. Tôi có hẹn với Trưởng phòng Yamada lúc 10 giờ.",
                                "Lễ tân: Quý khách là anh Minh phải không ạ? Xin vui lòng chờ một chút... Xin lỗi đã để quý khách đợi lâu. Anh Yamada hiện đang ở phòng họp nên tôi xin phép dẫn quý khách đi ạ. Xin mời lối này.",
                                "Khách: Cảm ơn chị.",
                                "Lễ tân: À, thang máy phía này đang bảo trì nên xin mời quý khách dùng thang máy phía trong ạ. Đồ uống quý khách dùng cà phê hay trà ạ?",
                                "Khách: Tôi xin dùng trà ạ.",
                            ],
                            "Chú ý sự chuyển đổi kính ngữ cực chuẩn của lễ tân: nói về sếp công ty mình (Yamada) với khách ngoài phải dùng Khiêm nhường ngữ 「おります」 (KHÔNG dùng いらっしゃいます!), còn nói với khách dùng Tôn kính ngữ 「お使いください / 召し上がりますか」.",
                            ["〜と もうします", "やまだは いま おります (quy tắc trong–ngoài)", "どちらを めしあがります か — おちゃを いただきます"],
                        ),
                        "summary": [
                            "Quy tắc Trong – Ngoài (ウチ・ソト) của kính ngữ công sở: khi nói về sếp/đồng nghiệp công ty mình với khách hàng bên ngoài, phải bỏ chức danh và dùng Khiêm nhường ngữ (やまだは おります).",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc đoạn văn 地域 ボランティア の 経験 trong 90 giây và trả lời 2 câu hỏi đọc hiểu.",
                                "Nghe hội thoại quầy lễ tân 2 lần và phân biệt các động từ Khiêm nhường vs Tôn kính.",
                            ],
                            "Điểm sáng văn hóa Nhật: Nhân viên lễ tân gọi Trưởng phòng công ty mình trước mặt khách ngoài là 「やまだは おります」 (hạ phe mình để tôn khách hàng).",
                            "Tập đóng vai khách đến công ty Nhật (giới thiệu tên, báo lịch hẹn, chọn đồ uống bằng いただきます).",
                            ["Nhận ra người giúp tác giả bớt lo là tiền bối (先輩).", "Bắt đúng lý do lễ tân dẫn sang thang máy phía trong (đang bảo trì — てんけんちゅう)."],
                            "Tích hợp toàn bộ 5 chương N4 vào Đọc – Nghe thực chiến.",
                            "Bài 5.5 là bài Tổng kết Năng lực N4 & Lộ trình chuyển tiếp lên JLPT N3.",
                        ),
                    },
                    [
                        j_mcq("Trong bài đọc, nhờ điều gì mà tác giả cảm thấy yên tâm bước vào ngày sự kiện?", ["Được tiền bối giúp đỡ khâu chuẩn bị", "Vì đã từng làm tình nguyện 10 lần trước đó", "Vì sự kiện chỉ nói bằng tiếng Việt", "Vì trời nắng đẹp cả ngày"], "Được tiền bối giúp đỡ khâu chuẩn bị", "Bài đọc viết rõ: 「先輩 に 準備 を 手伝って もらった ので、安心 して 当日 を 迎える ことが できました」.", ex_type="reading_comprehension"),
                        j_mcq("Trong bài nghe tại quầy lễ tân, vì sao nhân viên mời khách sử dụng thang máy phía trong?", ["Vì thang máy phía trước đang được bảo trì (てんけんちゅう)", "Vì thang máy phía trước chỉ dành cho giám đốc", "Vì phòng họp nằm ở tầng một", "Vì thang máy phía trong chạy chậm hơn"], "Vì thang máy phía trước đang được bảo trì (てんけんちゅう)", "Lễ tân nói: 「エレベーターは いま てんけんちゅう なので、おくの エレベーターを おつかい ください」.", ex_type="listening_comprehension"),
                        j_mcq("Vì sao lễ tân nói 「やまだは おります」 thay vì 「やまだぶちょうは いらっしゃいます」 khi tiếp khách ngoài?", ["Nói về người cùng công ty với khách phải dùng Khiêm nhường ngữ", "Vì nhân viên lễ tân lỡ quên chức danh của trưởng phòng Yamada", "Vì anh Yamada vào công ty muộn hơn và ít tuổi hơn nhân viên lễ tân", "Vì trong hội thoại quầy lễ tân thường chuyển sang thể thông thường"], "Nói về người cùng công ty với khách phải dùng Khiêm nhường ngữ", "Trong văn hóa công sở Nhật, sếp thuộc phe mình (ウチ) so với khách ngoài (ソト) nên phải hạ khiêm nhường bằng 「おります」."),
                        j_fill("Điền động từ Khiêm nhường ngữ khách dùng để chọn đồ uống trong bài nghe (Hiragana): おちゃを ___ ます。", ["いただき"], "Đáp lại 「どちらを 召し上がりますか」 bằng Khiêm nhường ngữ 「〜を いただきます」.", hint="4 chữ Hiragana, gốc lịch sự của いただく"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u8-l5-n4-readiness-capstone",
                    "Bài 5.5: Tổng kết Năng lực JLPT N4 & Lộ trình Chuyển tiếp lên N3",
                    "reading",
                    "Tổng hợp toàn diện 5 chương N4 qua bài đọc – viết – nói tổng kết và định hướng rõ lộ trình chuyển lên trình độ trung cấp JLPT N3.",
                    {
                        "introduction": (
                            "Chúc mừng bạn đã hoàn thành trọn vẹn 40 bài học Giáo trình Tiếng Nhật JLPT N4 trên BEARLINGO! "
                            "Lưu ý minh bạch: toàn bộ bài kiểm tra và đánh giá trên BEARLINGO là tài liệu tự biên soạn định hướng chuẩn JLPT N4 "
                            "nhằm đo lường năng lực học tập thực chất, KHÔNG phải đề thi chính thức của Quỹ Giao lưu Quốc tế Nhật Bản (JF/JEES)."
                        ),
                        "learning_objectives": [
                            "Tổng kết mạch lạc hệ thống ngữ pháp cốt lõi N4: Thể thông thường, Mệnh đề định ngữ, 6 mẫu て, Khả năng, Tự/Tha động từ, 4 Điều kiện, Cho – Nhận, Ý chí, Bị động – Sai khiến và Kính ngữ cơ bản.",
                            "Viết bài luận ngắn 7–8 câu tổng hợp hành trình học từ N5 qua N4 và mục tiêu trung cấp N3.",
                            "Nắm vững lộ trình nâng cấp lên JLPT N3: mở rộng văn viết trung cấp, 650 Kanji tích lũy và đọc báo/tin tức ngắn.",
                        ],
                        "vocabulary": [
                            j_vocab("達成", "たっせい", "", "noun", "sự đạt được / hoàn thành mục tiêu", "もくひょうを たっせいできて うれしい です。", "Tôi rất vui vì đã đạt được mục tiêu."),
                            j_vocab("中級", "ちゅうきゅう", "", "noun", "trình độ trung cấp (từ N3)", "これから ちゅうきゅうの べんきょうを はじめます。", "Từ nay tôi sẽ bắt đầu học trình độ trung cấp."),
                            j_vocab("身につく", "みにつく", "", "verb", "thấm nhuần / nắm vững thành kỹ năng", "まいにち つかえば、しぜんに みに つきます。", "Nếu dùng mỗi ngày thì kiến thức sẽ tự nhiên ngấm vào mình."),
                            j_vocab("挑戦する", "ちょうせんする", "", "verb", "thử thách / chinh phục", "つぎは N3 に ちょうせんしよう と おもっています。", "Tiếp theo tôi dự định sẽ chinh phục N3."),
                        ],
                        "reading": j_reading(
                            "ひらがな から 始めた 日本語 の 勉強 も、ついに N4 レベル の 最後 の 課 に 到着しました。\n"
                            "ここ まで 振り返って みる と、最初は 長く 見えた 文 も、普通形 や 接続（せつぞく）の ルール が わかれば、自然 に 意味 が つかめる ように なった はず です。\n"
                            "もちろん、敬語 や 受身・使役 の ように、一度 読んだ だけ では すぐ に 使えない 表現 も あります。\n"
                            "でも、間違い を 恐れずに 声 に 出して 練習し、復習 センター（SRS）で 忘れそうな 単語 を 定期的 に 確認 すれば、必ず 身 に ついて いきます。\n"
                            "N4 を しっかり 固めた なら、次 の 中級 N3 の 世界 も ずっと 楽しく 感じられる でしょう。\n"
                            "自信 を 持って、次 の ステップ に 挑戦して ください！",
                            "Hành trình học tiếng Nhật bắt đầu từ bảng Hiragana cuối cùng cũng đã chạm đến bài học cuối cùng của trình độ N4. Khi ngoái nhìn lại chặng đường này, những câu văn ban đầu trông thật dài nhưng một khi hiểu quy tắc Thể thông thường và cách nối câu, chắc hẳn bạn đã có thể nắm bắt nghĩa một cách tự nhiên. Dĩ nhiên vẫn có những cách diễn đạt như Kính ngữ hay Bị động – Sai khiến mà chỉ đọc một lần chưa thể dùng ngay được. Nhưng nếu bạn không sợ sai mà luyện đọc thành tiếng, kết hợp ôn đều các từ sắp quên trong Trung tâm Ôn tập SRS, chúng chắc chắn sẽ ngấm thành kỹ năng thực sự. Một khi đã củng cố vững N4, thế giới trung cấp N3 tiếp theo chắc chắn sẽ còn thú vị hơn nữa. Hãy tự tin chinh phục bước tiếp theo nhé!",
                            title="Bài đọc Tổng kết JLPT N4: N4 から 中級 N3 へ",
                            reading_questions=[
                                "Xác định lời khuyên thực tế của bài đọc đối với những cấu trúc khó như Kính ngữ và Bị động – Sai khiến.",
                                "Liệt kê các cấu trúc N4 xuất hiện ngay trong bài tổng kết (振り返ってみる, わかれば, ようになったはず, 忘れそうな, 固めたなら, 感じられるでしょう).",
                            ],
                        ),
                        "speaking": j_speaking(
                            "Trình bày một đoạn nói 4–5 câu tổng kết thành quả N4 của bạn: điều gì bạn đã làm được hơn trước, phần nào cần ôn thêm và mục tiêu bước tiếp theo.",
                            "N4 まで べんきょうして、ながい ぶんも すこし ずつ よめる ように なりました。けいごと うけみは まだ むずかしい です が、わすれない ように まいにち ふくしゅうしよう と おもっています。つぎは ちゅうきゅうの N3 に ちょうせんする つもり です。",
                            [
                                "Nói rõ ràng, ngắt nhịp theo mệnh đề (〜して / 〜ですが / 〜ように) thay vì đọc đều đều không ngắt.",
                                "Tự tin sử dụng đa dạng cấu trúc N4 trong cùng một lượt nói liên hoàn.",
                            ],
                        ),
                        "writing": j_writing(
                            "Viết bài tổng kết 7–8 câu bằng tiếng Nhật nhìn lại hành trình từ N5 đến hết N4 của bạn (những tiến bộ đạt được, kỷ niệm hoặc khó khăn gặp phải, lời cảm ơn và kế hoạch chinh phục N3).",
                            "ひらがなから はじめた にほんごの べんきょうも、N4 の さいごまで きました。まえは ながい ぶんが よめませんでした が、まいにち れんしゅうした おかげで、いまでは ニュースや メールも だいたい わかる ように なりました。とちゅうで かんじが おおくて たいへんだった ときも ありました が、あきらめないで つづけて よかったです。これからは けいごや うけみを もっと つかえる ように れんしゅうして、つぎは N3 に ちょうせんしよう と おもっています。",
                            [
                                "Vận dụng tự nhiên ít nhất 4 điểm ngữ pháp đặc trưng N4 (ように なりました, おかげで, てよかった, ように, ようと思っています).",
                                "Mạch bài cân đối: Nhìn lại → Khó khăn & Vượt qua → Mục tiêu N3.",
                                "Chính xác trợ từ, chia thể và chữ Kanji đã học.",
                            ],
                            word_count_target="150-230 ký tự tiếng Nhật",
                        ),
                        "summary": [
                            "Bạn đã hoàn thành đầy đủ 5 Chương, 8 Unit, 40 bài học Giáo trình JLPT N4 trên BEARLINGO.",
                            "Hãy hoàn thành Bài kiểm tra cuối khóa N4 (12 câu tổng hợp, đạt >= 70%) và tiếp tục ôn SRS để giữ vững nền tảng vững chắc bước lên N3.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc bài tổng kết N4 から 中級 N3 へ và tự đánh giá 5 chương N4 theo mức độ tự tin (1–5).",
                                "Hoàn thành bài viết 7–8 câu rồi làm Bài kiểm tra cuối khóa JLPT N4.",
                            ],
                            "Bước chuyển lên N3: Tiếp tục mở rộng Kanji từ ~200+ lên ~650 chữ, nâng cấp ngữ pháp văn viết trung cấp và đọc tin tức thực tế.",
                            "Ôn lại mọi mục yếu trong Trung tâm Ôn tập (Review Center) trước khi thi cuối khóa N4.",
                            ["Phân biệt rõ bài kiểm tra học tập BEARLINGO với kỳ thi JLPT chính thức.", "Đạt tối thiểu 70% ở Bài kiểm tra cuối khóa N4."],
                            "Tổng kết toàn bộ Giáo trình JLPT N4 (Bài 1.1–5.4).",
                            "Sẵn sàng mở rộng sang lộ trình Trung cấp JLPT N3.",
                        ),
                    },
                    [
                        j_mcq("Theo bài đọc tổng kết, nên làm gì với những cấu trúc khó như Kính ngữ và Bị động – Sai khiến?", ["Không sợ sai mà luyện đọc thành tiếng và ôn định kỳ qua SRS", "Bỏ qua không cần học vì ít dùng trong thực tế", "Chỉ cần đọc lướt qua một lần là đủ nhớ mãi", "Đợi sang N1 rồi mới quay lại học"], "Không sợ sai mà luyện đọc thành tiếng và ôn định kỳ qua SRS", "Bài đọc khuyên: 「間違い を 恐れずに 声 に 出して 練習し、復習 センター で 忘れそうな 単語 を 定期的 に 確認 すれば、必ず 身 に ついて いきます」.", ex_type="reading_comprehension"),
                        j_mcq("Từ ghép 「中級」 (ちゅうきゅう) và 「挑戦する」 (ちょうせんする) có nghĩa lần lượt là gì?", ["trình độ trung cấp và thử thách / chinh phục", "trình độ sơ cấp và ôn tập lại", "người bản xứ và dịch thuật", "bài kiểm tra và tốt nghiệp"], "trình độ trung cấp và thử thách / chinh phục", "中級 (ちゅうきゅう) = trình độ trung cấp (N3); 挑戦する (ちょうせんする) = thử thách, chinh phục."),
                        j_order("Sắp xếp thành câu 'Tiếp theo tôi dự định sẽ chinh phục N3':", ["つぎは", "N3 に", "ちょうせんしよう", "と", "おもっています。"], "Mẫu dự định dùng Thể Ý chí + と おもっています: ちょうせんしよう と おもっています。."),
                        j_fill("Điền cụm động từ nghĩa là 'ngấm vào mình / thành kỹ năng vững' (Hiragana, trước つきます): まいにち つかえば、___ に つきます。", ["み"], "身につく (みにつく) là thành ngữ rất hay dùng trong học tập: thấm nhuần, nắm vững thành kỹ năng.", hint="1 chữ Hiragana, âm Kun của chữ 身 (thân)"),
                    ],
                ),
            ],
            "unit_assessment": [
                j_mcq("[Đánh giá Unit 5.1 N4] Chọn câu bị động và sai khiến ĐÚNG hoàn toàn:", ["あめに ふられて こまりました。／ ちょっと かんがえさせて ください。", "あめを ふられて こまりました。／ ちょっと かんがえられて ください。", "あめに ふらせて こまりました。／ ちょっと かんがえさせて あります。", "あめが ふられて こまりました。／ ちょっと かんがえるさせて ください。"], "あめに ふられて こまりました。／ ちょっと かんがえさせて ください。", "Bị động dính mưa dùng 「あめに ふられる」; xin phép làm gì dùng 「V(sai khiến て) ください」."),
                j_mcq("[Đánh giá Unit 5.1 N4] Chọn cặp câu Kính ngữ phân biệt ĐÚNG Tôn kính ngữ và Khiêm nhường ngữ:", ["せんせいは おちゃを めしあがりました。／ わたしは コーヒーを いただきました。", "せんせいは おちゃを いただきました。／ わたしは コーヒーを めしあがりました。", "せんせいは おちゃを めしあがりました。／ わたしは コーヒーを めしあがりました。", "せんせいは おちゃを おっしゃいました。／ わたしは コーヒーを はいけんしました。"], "せんせいは おちゃを めしあがりました。／ わたしは コーヒーを いただきました。", "Hành động ăn/uống của thầy dùng Tôn kính 「召し上がる」; của bản thân dùng Khiêm nhường 「いただく」."),
                j_fill("[Đánh giá Unit 5.1 N4] Viết cách đọc Hiragana của từ 「自然」 (thiên nhiên):", ["しぜん"], "自然 đọc là しぜん (âm trong し, không đọc じぜん).", hint="3 chữ Hiragana bắt đầu bằng し"),
            ],
        },
    ],
    "chapter_assessment": [
        j_mcq("[Kiểm tra Chương 5 N4] Chọn dạng Thể Bị động ĐÚNG của bộ 3 động từ 「書く・食べる・する」:", ["書かれる・食べられる・される", "書ける・食べれる・できる", "書かせる・食べさせる・させる", "書かれる・食べされる・しられる"], "書かれる・食べられる・される", "Bị động: Nhóm 1 (u→a+れる: 書かれる), Nhóm 2 (+られる: 食べられる), する→される."),
        j_mcq("[Kiểm tra Chương 5 N4] Chọn câu dùng Kính ngữ SAI quy tắc (tự tôn mình lên):", ["わたしは きのう 東京へ いらっしゃいました。", "わたしは きのう 東京へ まいりました。", "せんせいは きのう 東京へ いらっしゃいました。", "わたしは せんせいの ほんを はいけんしました。"], "わたしは きのう 東京へ いらっしゃいました。", "いらっしゃる là Tôn kính ngữ, tuyệt đối không dùng cho hành động của chính bản thân mình (phải dùng まいりました)."),
        j_mcq("[Kiểm tra Chương 5 N4] Chọn câu có dùng đúng Sai khiến – Bị động (bị bắt phải làm):", ["こどもの とき、ははに まいにち ピアノを れんしゅうさせられました。", "こどもの とき、ははを まいにち ピアノを れんしゅうさせられました。", "こどもの とき、ははに まいにち ピアノを れんしゅうしました。", "こどもの とき、ははに まいにち ピアノを れんしゅうして くれました。"], "こどもの とき、ははに まいにち ピアノを れんしゅうさせられました。", "Người bắt làm đi với trợ từ 「に」 (ははに) + 練習させられました (bị bắt phải luyện tập)."),
        j_fill("[Kiểm tra Chương 5 N4] Điền động từ Tôn kính ngữ của 「言う」 (nói — Hiragana, trước ます): せんせいが そう ___ ます。", ["おっしゃい"], "おっしゃる chia lịch sự đổi る thành い + ます = おっしゃいます.", hint="5 chữ Hiragana bắt đầu bằng おっ"),
    ],
}


JA_N4_FINAL_ASSESSMENT: list[dict] = [
    j_mcq(
        "[Tổng kết JLPT N4 · Câu 1] Chọn câu có mệnh đề định ngữ và Thể thông thường ĐÚNG hoàn toàn:",
        ["これは きょねん あにが きょうとで とった しゃしん です。", "これは きょねん あには きょうとで とりました の しゃしん です。", "これは きょねん あにが きょうとで とった の しゃしん です。", "これは きょねん あにが きょうとで とります しゃしん です。"],
        "これは きょねん あにが きょうとで とった しゃしん です。",
        "Chủ ngữ phụ dùng が, động từ chia Thể thông thường (とった) đặt trực tiếp trước danh từ しゃしん.",
        points=20,
    ),
    j_mcq(
        "[Tổng kết JLPT N4 · Câu 2] Chọn câu kết hợp ĐÚNG cặp 「〜ておく」 và 「〜てある」:",
        ["りょこうの まえに ホテルを よやくして おきました。つくえに ちずが おいて あります。", "りょこうの まえに ホテルを よやくして あります。つくえに ちずが おいて おきました。", "りょこうの まえに ホテルを よやくして しまいました。つくえを ちずが おいて あります。", "りょこうの まえに ホテルを よやくして みました。つくえに ちずを おいて あります。"],
        "りょこうの まえに ホテルを よやくして おきました。つくえに ちずが おいて あります。",
        "Chuẩn bị trước dùng ておく; miêu tả trạng thái có chủ đích đang tồn tại dùng Nが + Tha động từ てある.",
        points=20,
    ),
    j_mcq(
        "[Tổng kết JLPT N4 · Câu 3] Chọn câu ĐÚNG về Thể Khả năng và cặp 見える/見られる:",
        ["まどから きれいな うみが みえます。この へやでは Wi-Fi が つかえます。", "まどから きれいな うみを みられます。この へやでは Wi-Fi が つかいます。", "まどから きれいな うみが みられます。この へやでは Wi-Fi を つかれえます。", "まどから きれいな うみが みます。この へやでは Wi-Fi が つかわれる です。"],
        "まどから きれいな うみが みえます。この へやでは Wi-Fi が つかえます。",
        "Cảnh vật tự lọt vào tầm mắt dùng が + 見える; Thể Khả năng của 使う là が + 使える.",
        points=20,
    ),
    j_mcq(
        "[Tổng kết JLPT N4 · Câu 4] Chọn câu phân biệt ĐÚNG 「〜ようになる」 và 「〜ようにする」:",
        ["まいにち れんしゅうする ように して、かんじが よめる ように なりました。", "まいにち れんしゅうする ように なって、かんじが よめる ように しました。", "まいにち れんしゅうできる ように して、かんじを よむ ように なりました。", "まいにち れんしゅうする ために して、かんじが よめる ように なりました。"],
        "まいにち れんしゅうする ように して、かんじが よめる ように なりました。",
        "Nỗ lực duy trì thói quen dùng ようにする; kết quả biến đổi năng lực dùng ようになる.",
        points=20,
    ),
    j_mcq(
        "[Tổng kết JLPT N4 · Câu 5] Chọn câu dùng ĐÚNG hậu tố 「〜すぎる」 và 「〜にくい」:",
        ["この じしょは おもすぎて、もちあるきにくい です。", "この じしょは おもいすぎて、もちあるくにくい です。", "この じしょは おもすぎて、もちあるきやすい です。", "この じしょは おもいすぎて、もちあるきにくい です。"],
        "この じしょは おもすぎて、もちあるきにくい です。",
        "Tính từ い bỏ い + すぎる (おもすぎて); thân động từ Vます + にくい (もちあるきにくい).",
        points=20,
    ),
    j_mcq(
        "[Tổng kết JLPT N4 · Câu 6] Chọn câu điều kiện ĐÚNG hoàn toàn trong ngữ cảnh hẹn gặp và hướng dẫn:",
        ["えきに ついたら、でんわして ください。この みちを まっすぐ いくと、ひだりに あります。", "えきに つくと、でんわして ください。この みちを まっすぐ いったら、ひだりに あります。", "えきに つく なら、でんわして ください。この みちを まっすぐ いけば、ください。", "えきに つかれば、でんわして ください。この みちを まっすぐ いくと、いましょう。"],
        "えきに ついたら、でんわして ください。この みちを まっすぐ いくと、ひだりに あります。",
        "Trước ください dùng たら; chỉ đường mang tính kết quả tất yếu dùng と.",
        points=20,
    ),
    j_mcq(
        "[Tổng kết JLPT N4 · Câu 7] Chọn câu ĐÚNG hoàn toàn cho 「〜ので」, 「〜のに」 và 「〜ように」:",
        ["あめ な ので、ぬれない ように かさを もって いきます。せっかく やすみ な のに ざんねん です。", "あめ ので、ぬれない ために かさを もって いきます。せっかく やすみ のに ざんねん です。", "あめだ ので、ぬれない ように かさを もって いきます。せっかく やすみだ のに ざんねん です。", "あめ な ので、ぬれる ために かさを もって いきます。せっかく やすみ な ので ざんねん です。"],
        "あめ な ので、ぬれない ように かさを もって いきます。せっかく やすみ な のに ざんねん です。",
        "Danh từ + な + ので/のに; phủ định Vない + ように.",
        points=20,
    ),
    j_mcq(
        "[Tổng kết JLPT N4 · Câu 8] Chọn câu ĐÚNG cho lời khuyên và suy đoán có căn cứ:",
        ["ねつが ある なら、きょうは はやく ねた ほうが いいです。くすりを のめば、あしたは よく なる はず です。", "ねつが ある なら、きょうは はやく ねる ほうが いいです。くすりを のめば、あしたは よく なる の はず です。", "ねつが ある なら、きょうは はやく ねて ほうが いいです。くすりを のめば、あしたは よく な はず です。", "ねつが ある なら、きょうは はやく ねない ほうが いいです。くすりを のめば、あしたは よく なる わけ ありません。"],
        "ねつが ある なら、きょうは はやく ねた ほうが いいです。くすりを のめば、あしたは よく なる はず です。",
        "Khuyên nên làm dùng Vた ほうがいい; suy đoán logic sau động từ dùng Vる はずです.",
        points=20,
    ),
    j_mcq(
        "[Tổng kết JLPT N4 · Câu 9] Chọn câu ĐÚNG về Cho – Nhận và Quyết định khách quan:",
        ["せんぱいが わたしに しりょうを かして くれました。らいげつ 東京へ てんきんする ことに なりました。", "せんぱいが わたしに しりょうを かして あげました。らいげつ 東京へ てんきんする ことに なりました。", "わたしは せんぱいに しりょうを かして くれました。らいげつ 東京へ てんきんする ことに しました。", "せんぱいが わたしに しりょうを かして もらいました。らいげつ 東京へ てんきんしよう と なりました。"],
        "せんぱいが わたしに しりょうを かして くれました。らいげつ 東京へ てんきんする ことに なりました。",
        "Tiền bối cho tôi mượn dùng てくれました; quyết định điều chuyển từ công ty dùng ことに なりました.",
        points=20,
    ),
    j_mcq(
        "[Tổng kết JLPT N4 · Câu 10] Chọn cặp phân biệt ĐÚNG cho hai cấu trúc 「〜そうです」 và Kính ngữ:",
        ["そらが くらい です。あめが ふりそう です。／ せんせいは もう おかえりに なりました。", "そらが くらい です。あめが ふる そうです。／ わたしは もう おかえりに なりました。", "そらが くらい です。あめが ふりそう です。／ わたしは もう いらっしゃいました。", "そらが くらい です。あめが ふります そうです。／ せんせいは もう まいりました。"],
        "そらが くらい です。あめが ふりそう です。／ せんせいは もう おかえりに なりました。",
        "Nhìn trời tối đoán sắp mưa dùng ふりそうです; hành động về của thầy dùng Tôn kính おかえりに なりました.",
        points=20,
    ),
    j_order(
        "[Tổng kết JLPT N4 · Câu 11] Sắp xếp thành câu bị động 'Trên tàu điện tôi đã bị giẫm vào chân':",
        ["こんでいる", "でんしゃの", "なかで、", "あしを", "ふまれました。"],
        "Mệnh đề định ngữ こんでいる bổ nghĩa でんしゃ; động từ bị động ふまれました ở cuối câu.",
        points=20,
    ),
    j_fill(
        "[Tổng kết JLPT N4 · Câu 12] Hoàn thành câu Khiêm nhường ngữ lịch sự 'Tôi đã xem tài liệu của anh rồi ạ' (Hiragana, trước ました): しりょうを ___ ました。",
        ["はいけんし"],
        "拝見する (はいけんする) chia quá khứ lịch sự là 「はいけんしました」.",
        hint="5 chữ Hiragana, gốc lịch sự của 拝見する",
        points=20,
    ),
]
