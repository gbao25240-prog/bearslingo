"""JLPT N5 Master Curriculum — Module 3: Core Verbs, Particles & Adjectives.

Structure: 2 Units × 5 Lessons = 10 Full Master Lessons + 2 Unit Assessments + Module 3 Assessment.
Preserves legacy slug in-place:
- `ja-n5-l01-particles-ni-de-o` (Unit 3.1, Lesson 1)
Covers:
- Unit 3.1: Core particles を・に・で・へ, ます-form tense (present/negative/past), 3 Verb groups, Invitations (ませんか/ましょう), Kanji Group 3 (Actions).
- Unit 3.2: い-adjectives & な-adjectives (all 4 forms + noun modification), Preferences/Skills (好き/上手/わかる), Comparisons (より/一番), Kanji Group 4 (Adjectives & Nature).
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

JA_N5_MODULE_3: dict = {
    "title": "Chương 3: Động từ Nhóm 1–3, Trợ từ Cốt lõi & Tính từ (JLPT N5)",
    "description": (
        "Làm chủ 4 trợ từ hành động cốt lõi を・に・で・へ, chia động từ thể ます theo 4 dạng thời – thể, "
        "mẫu rủ rê, hệ thống tính từ い・な, so sánh và 28 chữ Kanji N5 về hành động – thiên nhiên."
    ),
    "objectives": [
        "Sử dụng chính xác trợ từ を, に, で, へ, と trong các câu miêu tả hoạt động hằng ngày.",
        "Phân loại 3 nhóm động từ và rủ rê, đề xuất tự nhiên với 〜ませんか và 〜ましょう.",
        "Chia đúng tính từ đuôi い và な ở 4 dạng thời – thể và đặt câu so sánh với より・一番.",
    ],
    "units": [
        # =====================================================================
        # UNIT 3.1: CORE PARTICLES, VERB GROUPS & INVITATIONS (5 LESSONS)
        # =====================================================================
        {
            "title": "Unit 3.1: Trợ từ Hành động (を・に・で・へ), 3 Nhóm Động từ & Lời mời",
            "description": "Phân biệt chuẩn xác を・に・で・へ, chia thể ます, phân loại 3 nhóm động từ, lời mời ませんか・ましょう và Kanji Nhóm 3.",
            "lessons": [
                j_lesson(
                    "ja-n5-l01-particles-ni-de-o",  # PRESERVED LEGACY SLUG
                    "Bài 3.1: Trợ từ Cốt lõi (を・に・で・へ) & Động từ thể ます (Hiện tại – Quá khứ)",
                    "grammar",
                    "Sử dụng chính xác 4 trợ từ hành động を, に, で, へ và chia động từ thể ます ở 4 dạng: khẳng định, phủ định, quá khứ, phủ định quá khứ.",
                    {
                        "introduction": (
                            "Trợ từ quyết định vai trò ngữ pháp của từng danh từ trong câu tiếng Nhật. Chỉ cần nắm chắc bộ tứ "
                            "を (tân ngữ), に (thời điểm / đích đến), で (nơi diễn ra hành động / phương tiện), へ (hướng di chuyển), "
                            "bạn sẽ diễn đạt được hầu hết mọi sinh hoạt hằng ngày."
                        ),
                        "learning_objectives": [
                            "Phân biệt rạch ròi に (mốc thời gian cụ thể, đích đến) với で (địa điểm xảy ra hành động, phương tiện di chuyển).",
                            "Chia thành thạo 4 dạng lịch sự của động từ: 〜ます · 〜ません · 〜ました · 〜ませんでした.",
                            "Tránh lỗi đặt trợ từ に sau các từ thời gian tương đối như きょう, あした, まいにち.",
                        ],
                        "vocabulary": [
                            j_vocab("食べます", "たべます", "", "verb", "ăn", "まいあさ あたたかい ごはんを たべます。", "Mỗi sáng tôi ăn cơm nóng."),
                            j_vocab("飲みます", "のみます", "", "verb", "uống", "カフェで コーヒーを のみます。", "Tôi uống cà phê ở quán."),
                            j_vocab("行きます", "いきます", "", "verb", "đi", "でんしゃで がっこうへ いきます。", "Tôi đi đến trường bằng tàu điện."),
                            j_vocab("来ます", "きます", "", "verb", "đến", "ともだちが いえへ きました。", "Bạn tôi đã đến nhà."),
                            j_vocab("帰ります", "かえります", "", "verb", "về (nhà/nước)", "ろくじに うちへ かえります。", "6 giờ tôi về nhà."),
                            j_vocab("勉強します", "べんきょうします", "", "verb", "học tập", "としょかんで にほんごを べんきょうします。", "Tôi học tiếng Nhật ở thư viện."),
                            j_vocab("買います", "かいます", "", "verb", "mua", "スーパーで りんごを かいました。", "Tôi đã mua táo ở siêu thị."),
                            j_vocab("電車", "でんしゃ", "", "noun", "tàu điện", "まいにち でんしゃで かいしゃへ いきます。", "Mỗi ngày tôi đi làm bằng tàu điện."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Bộ 4 trợ từ hành động を・に・で・へ & 4 dạng thể ます",
                                "N(tân ngữ) を V | N(giờ/ngày) に V | N(nơi hành động/phương tiện) で V | N(đích) へ/に 行きます",
                                "Động từ thể ます biến đổi đều đặn: Hiện tại (ます), Phủ định (ません), Quá khứ (ました), Phủ định quá khứ (ませんでした). Với mốc thời gian có số cụ thể (ろくじに, げつようびに) dùng に; với từ thời gian tương đối (きょう, あした, きのう, まいにち) KHÔNG dùng に.",
                                [
                                    "きのう としょかんで ほんを よみました。(Hôm qua tôi đã đọc sách ở thư viện.)",
                                    "まいにち しちじに おきます。(Mỗi ngày tôi thức dậy lúc 7 giờ.)",
                                    "きのう コーヒーを のみませんでした。(Hôm qua tôi đã không uống cà phê.)",
                                ],
                                [
                                    "Lỗi thường gặp: nói 「としょかんに ほんを よみます」 → Đúng: nơi diễn ra hành động đọc sách phải dùng 「で」.",
                                    "Lỗi thường gặp: nói 「きょうに がっこうへ いきます」 → Đúng: bỏ に sau きょう, あした, きのう.",
                                ],
                            )
                        ],
                        "summary": [
                            "で = nơi diễn ra hành động & phương tiện/công cụ; に = mốc giờ cụ thể & đích tồn tại/di chuyển.",
                            "4 dạng thể ます: ます (hiện tại/tương lai) · ません (phủ định) · ました (quá khứ) · ませんでした (phủ định quá khứ).",
                        ],
                        **j_pedagogy(
                            [
                                "Đặt câu mô tả hôm qua bạn đi đâu bằng phương tiện gì, ăn gì và không làm gì.",
                                "Kiểm tra lại mọi trợ từ địa điểm: có hành động chọn で, chỉ sự tồn tại chọn に.",
                            ],
                            "Mẫu đối chiếu: カフェに います (ở quán — tồn tại → に) vs カフェで コーヒーを のみます (uống ở quán — hành động → で).",
                            "Chia 3 động từ 食べます, 行きます, 勉強します sang đủ 4 dạng ます/ません/ました/ませんでした.",
                            ["Không thêm に sau きのう, きょう, あした.", "Dùng で cho cả phương tiện (でんしゃで) và nơi hành động (カフェで)."],
                            "Chuyển từ câu danh từ Chương 2 sang câu hành động Chương 3.",
                            "Bài 3.2 học cách phân loại 3 nhóm động từ và mẫu rủ rê 〜ませんか / 〜ましょう.",
                        ),
                    },
                    [
                        j_mcq("Chọn trợ từ ĐÚNG cho nơi diễn ra hành động: 「きのう としょかん ___ にほんごを べんきょうしました。」", ["で", "に", "を", "へ"], "で", "べんきょうします là hành động diễn ra tại thư viện nên dùng trợ từ 「で」."),
                        j_mcq("Chọn dạng quá khứ phủ định ĐÚNG của 「飲みます」 (uống):", ["飲みませんでした", "飲みません", "飲みました", "飲まなかったです か"], "飲みませんでした", "4 dạng lịch sự: 飲みます → 飲みません → 飲みました → 飲みませんでした."),
                        j_order("Sắp xếp thành câu 'Mỗi ngày tôi đi đến trường bằng tàu điện':", ["まいにち", "でんしゃで", "がっこうへ", "いきます。"], "Trật tự chuẩn: Thời gian (まいにち) + Phương tiện (でんしゃで) + Đích (がっこうへ) + Động từ (いきます。)."),
                        j_fill("Điền trợ từ phương tiện (1 chữ Hiragana): はし ___ ごはんを たべます。(ăn cơm bằng đũa)", ["で"], "Trợ từ 「で」 chỉ phương tiện, công cụ thực hiện hành động.", hint="1 chữ Hiragana âm đục của て"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u5-l2-verb-groups-invitations",
                    "Bài 3.2: Phân loại 3 Nhóm Động từ & Mẫu Rủ rê (〜ませんか / 〜ましょう)",
                    "grammar",
                    "Nhận biết chính xác động từ Nhóm 1, Nhóm 2, Nhóm 3 để chuẩn bị chia mọi thể, đồng thời mời gọi và rủ rê lịch sự.",
                    {
                        "introduction": (
                            "Mọi phép chia động từ trong tiếng Nhật (thể て, thể ない, thể た, thể khả năng ở N4...) đều dựa trên "
                            "3 nhóm động từ. Phân loại chuẩn ngay từ N5 sẽ giúp bạn học ngữ pháp về sau nhanh gấp nhiều lần."
                        ),
                        "learning_objectives": [
                            "Phân loại chính xác động từ Nhóm 1 (cột い trước ます), Nhóm 2 (cột え trước ます + một số ngoại lệ đặc biệt) và Nhóm 3 (来ます・します).",
                            "Phân biệt sắc thái của 「〜ませんか」 (rủ rê lịch sự tôn trọng ý người nghe) và 「〜ましょう」 (cùng làm nhé / đề xuất hưởng ứng).",
                            "Sử dụng trợ từ と (cùng với ai) trong các lời mời thực tế.",
                        ],
                        "vocabulary": [
                            j_vocab("見ます", "みます", "", "verb", "xem / nhìn (Nhóm 2 đặc biệt)", "いっしょに えいがを みませんか。", "Chúng ta cùng đi xem phim nhé?"),
                            j_vocab("起きます", "おきます", "", "verb", "thức dậy (Nhóm 2 đặc biệt)", "まいあさ ろくじに おきます。", "Mỗi sáng tôi dậy lúc 6 giờ."),
                            j_vocab("借ります", "かります", "", "verb", "mượn (Nhóm 2 đặc biệt)", "としょかんで ほんを かります。", "Tôi mượn sách ở thư viện."),
                            j_vocab("寝ます", "ねます", "", "verb", "ngủ (Nhóm 2)", "じゅういちじに ねます。", "Tôi đi ngủ lúc 11 giờ."),
                            j_vocab("会います", "あいます", "", "verb", "gặp gỡ (Nhóm 1)", "えきで ともだちに あいます。", "Tôi gặp bạn ở nhà ga."),
                            j_vocab("一緒に", "いっしょに", "", "adverb", "cùng nhau", "いっしょに ひるごはんを たべましょう。", "Chúng ta cùng ăn trưa nhé!"),
                            j_vocab("映画", "えいが", "", "noun", "bộ phim", "しゅうまつに えいがを みました。", "Cuối tuần tôi đã xem phim."),
                            j_vocab("休みます", "やすみます", "", "verb", "nghỉ ngơi / nghỉ học (Nhóm 1)", "すこし やすみましょう。", "Chúng ta nghỉ một chút nhé."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Quy tắc 3 Nhóm Động từ (nhìn từ thể ます) & Lời mời 〜ませんか / 〜ましょう",
                                "Nhóm 1: cột い trước ます | Nhóm 2: cột え trước ます (+ 見ます・起きます・借ります・います) | Nhóm 3: 来ます・します",
                                "Khi rủ ai đó làm gì lần đầu một cách lịch sự, dùng 「いっしょに Vませんか」 (Bạn có muốn cùng... không?). Khi đồng ý lời mời hoặc chủ động đề xuất nhẹ nhàng, dùng 「ええ、Vましょう」 (Ừ, cùng ... nhé!).",
                                [
                                    "A: どようびに いっしょに えいがを みませんか。(Thứ Bảy cùng đi xem phim nhé?)",
                                    "B: ええ、いいですね。みましょう！(Vâng, hay quá. Cùng xem nhé!)",
                                    "すこし つかれましたね。カフェで やすみましょう。(Hơi mệt rồi nhỉ. Nghỉ ở quán cà phê chút nhé.)",
                                ],
                                [
                                    "Lỗi thường gặp: xếp nhầm 見ます, 起きます, 借ります vào Nhóm 1 vì thấy cột い → Đúng: đây là các động từ Nhóm 2 đặc biệt phải thuộc lòng.",
                                    "Lỗi thường gặp: dùng を với động từ 会います (ともだちを あいます) → Đúng: ともだちに あいます (hoặc ともだちと).",
                                ],
                            )
                        ],
                        "summary": [
                            "Nhóm 3 chỉ có 2 động từ gốc: 来ます (đến) và [N] します (làm).",
                            "Nhóm 2 đặc biệt N5 cần nhớ kỹ: 見ます, 起きます, 借ります, います, できます, 浴びます.",
                            "Rủ rê lịch sự: 〜ませんか; Hưởng ứng/đề xuất: 〜ましょう.",
                        ],
                        **j_pedagogy(
                            [
                                "Lập bảng phân nhóm cho 10 động từ đã học: 行きます, 食べます, 勉強します, 見ます, 来ます, 飲みます, 寝ます, 買います, 起きます, 帰ります.",
                                "Luyện hội thoại 2 lượt rủ bạn cuối tuần đi ăn trưa hoặc xem phim.",
                            ],
                            "Mẫu phân loại: 食べます (trước ます là べ — cột え) → Nhóm 2; 飲みます (trước ます là み — cột い) → Nhóm 1.",
                            "Viết 2 lời mời cuối tuần dùng 「いっしょに 〜ませんか」 và 2 câu đáp lại bằng 「ええ、〜ましょう」.",
                            ["Nhớ 4 động từ Nhóm 2 đặc biệt: 見ます, 起きます, 借ります, います.", "Phân biệt sắc thái ませんか (hỏi ý kiến) và ましょう (cùng làm)."],
                            "Tiếp nối 4 dạng thể ます ở Bài 3.1.",
                            "Bài 3.3 học 12 chữ Kanji N5 Nhóm 3 chuyên về các động từ hành động.",
                        ),
                    },
                    [
                        j_mcq("Động từ nào sau đây thuộc Nhóm 2 đặc biệt (dù trước ます là âm cột い)?", ["見ます (みます)", "飲みます (のみます)", "買います (かいます)", "行きます (いきます)"], "見ます (みます)", "見ます (xem), 起きます (dậy), 借ります (mượn), います (ở) là các động từ Nhóm 2 đặc biệt cần ghi nhớ."),
                        j_mcq("Chọn cách rủ rê lịch sự: 'Chiều nay chúng ta cùng uống cà phê nhé?'", ["ごご いっしょに コーヒーを のみませんか。", "ごご いっしょに コーヒーを のみましたか。", "ごご いっしょに コーヒーを のみません。", "ごご いっしょに コーヒーを のみませんでした。"], "ごご いっしょに コーヒーを のみませんか。", "Mẫu 「Vませんか」 dùng để mời gọi, rủ rê lịch sự tôn trọng ý kiến người nghe."),
                        j_match("Phân loại đúng 4 động từ vào đúng nhóm tương ứng:", {"行きます": "Nhóm 1 (cột い)", "食べます": "Nhóm 2 (cột え)", "見ます": "Nhóm 2 đặc biệt", "勉強します": "Nhóm 3 (N + します)"}, "行きます(Nhóm 1), 食べます(Nhóm 2 chuẩn), 見ます(Nhóm 2 đặc biệt), 勉強します(Nhóm 3)."),
                        j_fill("Hoàn thành câu đáp lại lời mời: ええ、いいですね。いっしょに たべ ___ 。(cùng ăn nhé)", ["ましょう"], "Đáp lại lời rủ rê bằng cách đổi đuôi ます sang 「ましょう」.", hint="4 chữ Hiragana diễn đạt nghĩa 'cùng làm nhé'"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u5-l3-kanji-actions-daily",
                    "Bài 3.3: Kanji N5 Nhóm 3 — Động từ Hành động (行・来・帰・食・飲・見・聞・読・書・話・買・休)",
                    "vocabulary",
                    "Nhận diện mặt chữ và đọc đúng 12 chữ Kanji động từ xuất hiện nhiều nhất trong giáo trình và đề đọc JLPT N5.",
                    {
                        "introduction": (
                            "12 chữ Kanji động từ này bao phủ hầu như toàn bộ sinh hoạt hằng ngày: đi – đến – về, ăn – uống, "
                            "nhìn – nghe – đọc – viết – nói, mua sắm và nghỉ ngơi. Học theo từng cặp đối lập giúp ghi nhớ cực nhanh."
                        ),
                        "learning_objectives": [
                            "Đọc chính xác 12 chữ Kanji động từ cùng phần đuôi Hiragana đi kèm (Okurigana).",
                            "Nhớ đúng các cặp hành động: 行/来/帰, 食/飲, 見/聞, 読/書/話.",
                            "Đọc trôi chảy câu hành động ngắn có Kanji mà không cần phiên âm Kana bên trên.",
                        ],
                        "kanji_list": [
                            j_kanji("行・来・帰", "đi / đến / về (HÀNH · LAI · QUY)", "コウ・ライ・キ", "い(く)・く(る)・かえ(る)", ["行きます (いきます)", "来ます (きます)", "帰ります (かえります)", "銀行 (ぎんこう)"], "Ba động từ di chuyển trụ cột của N5."),
                            j_kanji("食・飲", "ăn / uống (THỰC · ẨM)", "ショク・イン", "た(べる)・の(む)", ["食べます (たべます)", "飲みます (のみます)", "食堂 (しょくどう: nhà ăn)"], "Cùng chung bộ Thực (飠) bên trái."),
                            j_kanji("見・聞", "nhìn / nghe (KIẾN · VĂN)", "ケン・ブン", "み(る)・き(く)", ["見ます (みます)", "聞きます (ききます)", "新聞 (しんぶん: báo chí)"], "見 có chữ Mục (mắt); 聞 có chữ Nhĩ (tai) trong cổng."),
                            j_kanji("読・書・話", "đọc / viết / nói (ĐỘC · THƯ · THOẠI)", "ドク・ショ・ワ", "よ(む)・か(く)・はな(す)", ["読みます (よみます)", "書きます (かきます)", "話します (はなします)", "電話 (でんわ)"], "読 và 話 đều có bộ Ngôn (言 — lời nói) bên trái."),
                            j_kanji("買・休", "mua / nghỉ ngơi (MÃI · HƯU)", "バイ・キュウ", "か(う)・やす(む)", ["買います (かいます)", "休みます (やすみます)", "夏休み (なつやすみ)"], "休 gồm bộ Nhân (người) tựa gốc cây Mộc (木) để nghỉ."),
                        ],
                        "vocabulary": [
                            j_vocab("聞きます", "ききます", "", "verb", "nghe / hỏi", "まいばん おんがくを ききます。", "Mỗi tối tôi nghe nhạc."),
                            j_vocab("読みます", "よみます", "", "verb", "đọc", "あさ しんぶんを よみます。", "Buổi sáng tôi đọc báo."),
                            j_vocab("書きます", "かきます", "", "verb", "viết", "てがみを かきます。", "Tôi viết thư."),
                            j_vocab("話します", "はなします", "", "verb", "nói chuyện", "せんせいと にほんごで はなします。", "Tôi nói chuyện bằng tiếng Nhật với giáo viên."),
                            j_vocab("新聞", "しんぶん", "", "noun", "tờ báo", "ちちは まいあさ しんぶんを よみます。", "Bố tôi đọc báo mỗi sáng."),
                            j_vocab("電話", "でんわ", "", "noun", "điện thoại", "ははに でんわを かけます。", "Tôi gọi điện cho mẹ."),
                        ],
                        "summary": [
                            "Cộng dồn Kanji N5 đến Bài 3.3: 31 + 12 = 43 chữ Kanji cốt lõi.",
                            "Ghi nhớ quy tắc bộ thủ: 飠 (ăn uống) trong 食・飲; 言 (ngôn ngữ) trong 読・話・語.",
                        ],
                        **j_pedagogy(
                            [
                                "Nhóm 12 chữ theo 4 cụm nghĩa (Di chuyển, Ăn uống, 4 kỹ năng, Mua & Nghỉ) và đọc to từng cụm.",
                                "Quan sát phần đuôi Okurigana: 食べます (có べ), 帰ります (có り), 話します (có し).",
                            ],
                            "Mẹo nhớ hình ảnh: 休 = 亻(người) + 木(cây) → người tựa vào gốc cây để nghỉ ngơi (やすむ).",
                            "Che cột Kana và đọc to 6 từ: 新聞, 電話, 読みます, 書きます, 買います, 帰ります.",
                            ["Phân biệt 聞きます (nghe/hỏi) với 読みます (đọc).", "Không đọc nhầm 帰ります (かえります) thành 買います (かいます)."],
                            "Tiếp nối 31 chữ Kanji từ Chương 2.",
                            "Bài 3.4 luyện nghe hội thoại mua sắm, gọi món và di chuyển.",
                        ),
                    },
                    [
                        j_mcq("Từ ghép 「新聞」 đọc là gì và có nghĩa là gì?", ["しんぶん — tờ báo", "でんわ — điện thoại", "しょくどう — nhà ăn", "ぎんこう — ngân hàng"], "しんぶん — tờ báo", "新 (mới) + 聞 (nghe thấy) = 新聞 (しんぶん — tờ báo)."),
                        j_mcq("Cặp chữ Kanji 「買います」 và 「帰ります」 có nghĩa lần lượt là gì?", ["mua và về (nhà)", "đọc và viết", "ăn và uống", "đi và đến"], "mua và về (nhà)", "買います (かいます) = mua; 帰ります (かえります) = về nhà/về nước."),
                        j_match("Nối động từ Kanji với cách đọc Kana chính xác:", {"読みます": "よみます", "書きます": "かきます", "話します": "はなします", "聞きます": "ききます"}, "読みます=よみます, 書きます=かきます, 話します=はなします, 聞きます=ききます."),
                        j_fill("Viết cách đọc Hiragana của từ 「電話」 (điện thoại):", ["でんわ"], "電(でん) + 話(わ) = でんわ.", hint="3 chữ Hiragana bắt đầu bằng で"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u5-l4-shopping-cafe-listening",
                    "Bài 3.4: Nghe hiểu Hội thoại Đi siêu thị, Gọi món & Di chuyển",
                    "listening",
                    "Nghe hiểu hội thoại rủ rê, mua sắm và hẹn gặp thực tế; nắm chính xác địa điểm, phương tiện và hành động chốt cuối cùng.",
                    {
                        "introduction": (
                            "Hội thoại đời sống ở Nhật thường diễn ra nhanh quanh việc hẹn đi ăn, chọn phương tiện di chuyển "
                            "và mua đồ ở siêu thị. Bài nghe này rèn kỹ năng bắt trợ từ で (phương tiện/nơi chốn) và mẫu rủ rê 〜ませんか."
                        ),
                        "learning_objectives": [
                            "Nghe nắm đúng đề xuất hẹn gặp, giờ hẹn và phương tiện di chuyển của hai nhân vật.",
                            "Phân biệt hành động đã làm (〜ました) với dự định sắp làm (〜ます / 〜ましょう).",
                            "Luyện phản xạ nói câu hỏi đường/phương tiện và lời mời đi ăn trưa.",
                        ],
                        "vocabulary": [
                            j_vocab("地下鉄", "ちかてつ", "", "noun", "tàu điện ngầm", "ちかてつで えきへ いきます。", "Tôi đi đến ga bằng tàu điện ngầm."),
                            j_vocab("歩いて", "あるいて", "", "adverb", "đi bộ", "うちから あるいて じゅっぷん です。", "Từ nhà đi bộ mất 10 phút."),
                            j_vocab("昼ごはん", "ひるごはん", "", "noun", "bữa trưa", "しょくどうで ひるごはんを たべます。", "Tôi ăn trưa ở nhà ăn."),
                            j_vocab("食堂", "しょくどう", "", "noun", "nhà ăn / căng tin", "だいがくの しょくどうは やすい です。", "Căng tin đại học rất rẻ."),
                        ],
                        "listening": j_listening(
                            [
                                "けんじ：みんさん、あしたの ひる、いっしょに ひるごはんを たべませんか。",
                                "みん：ええ、いいですね。どこで たべます か。",
                                "けんじ：えきの まえの レストランで たべましょう。ちかてつで いきます か。",
                                "みん：いいえ、ちかい ですから、あるいて いきましょう。じゅうにじに ここで あいましょう。",
                                "けんじ：わかりました。あした じゅうにじ ですね。",
                            ],
                            [
                                "Kenji: Minh ơi, trưa mai chúng ta cùng đi ăn trưa nhé?",
                                "Minh: Vâng, hay quá. Mình ăn ở đâu vậy?",
                                "Kenji: Ăn ở nhà hàng trước nhà ga nhé. Mình đi bằng tàu điện ngầm không?",
                                "Minh: Không, vì gần nên mình đi bộ nhé. 12 giờ gặp nhau ở đây nhé.",
                                "Kenji: Hiểu rồi. 12 giờ ngày mai nhé.",
                            ],
                            "Chú ý khi nhân vật từ chối phương án đầu tiên (ちかてつで → いいえ) rồi chốt phương án thực sự (あるいて).",
                            ["いっしょに たべませんか", "ちかてつで いきます か", "あるいて いきましょう"],
                        ),
                        "speaking": j_speaking(
                            "Rủ người bạn đi ăn trưa vào ngày mai, đề xuất địa điểm và giờ gặp bằng 〜ませんか và 〜ましょう.",
                            "あした いっしょに ひるごはんを たべませんか。えきの まえの レストランで たべましょう。じゅうにじに あいましょう。",
                            [
                                "Giữ nhịp rõ cụm いっしょに (có âm ngắt っ giữa い và しょ).",
                                "Không dùng trợ từ で với あるいて (nói あるいて いきます, không nói あるいてで).",
                            ],
                        ),
                        "summary": [
                            "Đi bộ nói trực tiếp 「あるいて いきます」 (KHÔNG thêm trợ từ で như でんしゃで).",
                            "Khi nghe hẹn gặp, luôn kiểm tra đủ 4 yếu tố: Ai – Ở đâu – Khi nào – Bằng cách nào.",
                        ],
                        **j_pedagogy(
                            [
                                "Nghe đoạn thoại 2 lần và điền 4 thông tin: Món/Bữa ăn, Địa điểm, Phương tiện, Giờ hẹn.",
                                "Thực hành đọc đuổi vai Kenji và Minh ở tốc độ 0.9x.",
                            ],
                            "Điểm ngữ pháp đắt giá: でんしゃで いきます (dùng で) ≠ あるいて いきます (không dùng で).",
                            "Tự đổi địa điểm sang căng tin trường (だいがくの しょくどう) và đọc lại đoạn hẹn gặp.",
                            ["Không chọn nhầm 'tàu điện ngầm' vì Minh đã từ chối bằng いいえ.", "Bắt đúng giờ hẹn 12 giờ trưa."],
                            "Áp dụng trợ từ, lời mời và Kanji hành động Bài 3.1–3.3.",
                            "Bài 3.5 đọc nhật ký sinh hoạt và viết lịch trình cuối tuần.",
                        ),
                    },
                    [
                        j_mcq("Kenji và Minh quyết định đến nhà hàng bằng cách nào?", ["Đi bộ (あるいて)", "Tàu điện ngầm (ちかてつ)", "Xe taxi (タクシー)", "Xe buýt (バス)"], "Đi bộ (あるいて)", "Minh từ chối đi tàu điện ngầm vì gần và đề xuất: 「あるいて いきましょう」.", ex_type="listening_comprehension"),
                        j_mcq("Hai người hẹn gặp nhau lúc mấy giờ ngày mai?", ["12 giờ (じゅうにじ)", "1 giờ (いちじ)", "11 giờ (じゅういちじ)", "2 giờ (にじ)"], "12 giờ (じゅうにじ)", "Minh hẹn: 「じゅうにじに ここで あいましょう」 và Kenji xác nhận 「あした じゅうにじ ですね」.", ex_type="listening_comprehension"),
                        j_tf("Đúng hay Sai: Để nói 'đi bộ đến trường', ta nói 「あるいてで がっこうへ いきます」.", False, "Sai. 「あるいて」 bản thân đã là dạng trạng từ hành động (đi bộ), tuyệt đối không thêm trợ từ で."),
                        j_fill("Điền từ chỉ địa điểm trong bài nghe (bằng Hiragana): えきの まえの レストラン ___ たべましょう。", ["で"], "Nhà hàng là nơi diễn ra hành động ăn uống nên dùng trợ từ 「で」.", hint="Trợ từ nơi xảy ra hành động (1 chữ Hiragana)"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u5-l5-daily-routine-reading-writing",
                    "Bài 3.5: Đọc Nhật ký Sinh hoạt & Viết Lịch trình Cuối tuần (Unit 3.1 Tổng hợp)",
                    "reading",
                    "Đọc hiểu nhật ký một ngày cuối tuần sử dụng động từ quá khứ 〜ました và viết lại lịch trình một ngày của bản thân.",
                    {
                        "introduction": (
                            "Viết nhật ký ngắn là phương pháp tuyệt vời để làm chủ trợ từ を・に・で・へ và thì quá khứ 〜ました. "
                            "Bài đọc mẫu kết hợp tự nhiên 43 chữ Kanji N5 bạn đã tích lũy."
                        ),
                        "learning_objectives": [
                            "Đọc hiểu trình tự sự kiện trong ngày dùng từ nối それから (sau đó).",
                            "Nhận diện chính xác thời gian, địa điểm, người đồng hành và hành động trong bài đọc.",
                            "Viết đoạn nhật ký 5 câu kể lại ngày hôm qua hoặc cuối tuần trước bằng thì quá khứ 〜ました.",
                        ],
                        "vocabulary": [
                            j_vocab("それから", "それから", "", "conjunction", "sau đó / tiếp theo", "ひるごはんを たべました。それから かいものを しました。", "Tôi ăn trưa. Sau đó tôi đi mua sắm."),
                            j_vocab("買い物", "かいもの", "", "noun", "việc mua sắm", "スーパーで かいものを しました。", "Tôi đã đi mua sắm ở siêu thị."),
                            j_vocab("晩ごはん", "ばんごはん", "", "noun", "bữa tối", "うちで かぞくと ばんごはんを たべました。", "Tôi ăn tối ở nhà cùng gia đình."),
                            j_vocab("寝ました", "ねました", "", "verb", "đã đi ngủ", "きのうは じゅういちじはんに ねました。", "Hôm qua tôi đã đi ngủ lúc 11 giờ rưỡi."),
                        ],
                        "reading": j_reading(
                            "きのうは 日曜日 でした。朝 八時 に 起きました。\n"
                            "うちで パン と コーヒー を 食べました。それから、電車 で 図書館 へ 行きました。\n"
                            "図書館 で 友だち と 二時間 日本語 を 勉強しました。昼ごはん は 駅 の 前 の レストラン で ラーメン を 食べました。\n"
                            "午後 は スーパー で りんご と ぎゅうにゅう を 買いました。六時 に うち へ 帰りました。とても いい 一日 でした。",
                            "Hôm qua là Chủ nhật. Tôi dậy lúc 8 giờ sáng. Ở nhà tôi ăn bánh mì và uống cà phê. Sau đó tôi đi tàu điện đến thư viện. Ở thư viện tôi học tiếng Nhật 2 tiếng cùng bạn. Bữa trưa tôi ăn mì ramen ở nhà hàng trước ga. Buổi chiều tôi mua táo và sữa ở siêu thị. 6 giờ tôi về nhà. Thật là một ngày tuyệt vời.",
                            title="Nhật ký cuối tuần: わたしの 日曜日",
                            reading_questions=[
                                "Liệt kê theo thứ tự thời gian 4 địa điểm tác giả đã đi qua trong ngày Chủ nhật.",
                                "Chú ý khoảng thời gian 二時間 (2 tiếng) KHÔNG cần trợ từ に đi kèm.",
                            ],
                        ),
                        "writing": j_writing(
                            "Viết đoạn nhật ký 5 câu kể lại ngày Chủ nhật vừa rồi của bạn (thức dậy lúc mấy giờ, đi đâu bằng gì, làm gì, về lúc mấy giờ).",
                            "きのうは にちようび でした。はちじに おきました。ごぜん としょかんで にほんごを べんきょうしました。それから、ともだちと カフェで コーヒーを のみました。ごじに うちへ かえりました。",
                            [
                                "Chia nhất quán động từ sang quá khứ 「〜ました / 〜ませんでした」.",
                                "Dùng chính xác 4 trợ từ に (giờ), で (nơi hành động/phương tiện), へ (đích), を (tân ngữ).",
                                "Sử dụng ít nhất 1 từ nối trình tự như 「それから」.",
                            ],
                            word_count_target="70-130 ký tự tiếng Nhật",
                        ),
                        "summary": [
                            "Quá khứ của câu danh từ 「〜です」 là 「〜でした」 (きのうは 日曜日 でした).",
                            "Khoảng thời lượng (二時間 — 2 tiếng) đứng trực tiếp trước động từ, không gắn trợ từ に.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc bài わたしの 日曜日 và đánh dấu toàn bộ động từ quá khứ 〜ました.",
                                "Viết đoạn nhật ký 5 câu theo đúng trục thời gian Sáng → Trưa → Chiều → Tối.",
                            ],
                            "Mẫu phân biệt thời điểm vs thời lượng: 八時 に 起きました (mốc giờ → có に) vs 二時間 勉強しました (thời lượng → không có に).",
                            "Đọc to bài nhật ký của bạn và kiểm tra xem có câu nào bị quên chia quá khứ không.",
                            ["Dùng でした cho danh từ quá khứ.", "Không thêm に sau khoảng thời lượng 二時間."],
                            "Khép lại Unit 3.1 Động từ & Trợ từ cốt lõi.",
                            "Unit 3.2 chuyển sang hệ thống Tính từ い・な, sở thích và câu so sánh.",
                        ),
                    },
                    [
                        j_mcq("Theo bài nhật ký, tác giả đã học tiếng Nhật ở thư viện trong bao lâu?", ["2 tiếng (二時間)", "1 tiếng (一時間)", "3 tiếng (三時間)", "30 phút (三十分)"], "2 tiếng (二時間)", "Bài đọc nêu rõ: 「図書館 で 友だち と 二時間 日本語 を 勉強しました」.", ex_type="reading_comprehension"),
                        j_mcq("Tác giả đã mua gì ở siêu thị vào buổi chiều?", ["Táo và sữa tươi", "Bánh mì và cà phê", "Mì ramen và trà", "Sách và bút chì"], "Táo và sữa tươi", "Bài đọc viết: 「午後 は スーパー で りんご と ぎゅうにゅう を 買いました」.", ex_type="reading_comprehension"),
                        j_order("Sắp xếp thành câu 'Hôm qua tôi đã học tiếng Nhật ở thư viện':", ["きのう", "としょかんで", "にほんごを", "べんきょうしました。"], "Trật tự chuẩn: きのう (không dùng に) + としょかんで + にほんごを + べんきょうしました。."),
                        j_fill("Điền dạng quá khứ của 「です」: きのうは 日曜日 ___ 。(Hôm qua là Chủ nhật)", ["でした"], "Quá khứ lịch sự của câu danh từ です là 「でした」.", hint="3 chữ Hiragana, đổi す thành した"),
                    ],
                ),
            ],
            "unit_assessment": [
                j_mcq("[Đánh giá Unit 3.1] Chọn câu ĐÚNG hoàn toàn về trợ từ thời gian và địa điểm:", ["あした ろくじに おきて、えきで ともだちに あいます。", "あしたに ろくじ おきて、えきに ともだちに あいます。", "あした ろくじで おきて、えきを ともだちに あいます。", "あしたに ろくじに おきて、えきへ ともだちを あいます。"], "あした ろくじに おきて、えきで ともだちに あいます。", "あした không dùng に, mốc giờ ろくじ dùng に, nơi diễn ra cuộc gặp えき dùng で, gặp ai dùng に."),
                j_mcq("[Đánh giá Unit 3.1] Động từ nào thuộc Nhóm 3?", ["勉強します và 来ます", "食べます và 見ます", "行きます và 帰ります", "飲みます và 起きます"], "勉強します và 来ます", "Nhóm 3 gồm 来ます và động từ [Danh từ] + します."),
                j_fill("[Đánh giá Unit 3.1] Điền đuôi mời gọi lịch sự: どようびに いっしょに えいがを み ___ 。(cùng xem nhé?)", ["ませんか"], "Mẫu rủ rê lịch sự là V + ませんか.", hint="4 chữ Hiragana gồm dạng phủ định + か"),
            ],
        },
        # =====================================================================
        # UNIT 3.2: I/NA ADJECTIVES, PREFERENCES, COMPARISONS & KANJI GROUP 4 (5 LESSONS)
        # =====================================================================
        {
            "title": "Unit 3.2: Tính từ đuôi い・な, Sở thích, So sánh & Kanji Nhóm 4",
            "description": "4 dạng chia tính từ い và な, bổ nghĩa danh từ, diễn đạt sở thích/khả năng, so sánh より・一番 và Kanji Nhóm 4.",
            "lessons": [
                j_lesson(
                    "ja-n5-u6-l1-adjectives-i-na",
                    "Bài 3.6: Tính từ đuôi い và な — 4 Dạng Thời – Thể & Bổ nghĩa Danh từ",
                    "grammar",
                    "Phân biệt chính xác tính từ đuôi い và な (kể cả ngoại lệ きれい・ゆうめい), chia đủ 4 dạng thời – thể và đặt trước danh từ.",
                    {
                        "introduction": (
                            "Tiếng Nhật chia tính từ thành hai nhóm rõ rệt với quy tắc biến đổi khác nhau hoàn toàn: "
                            "Tính từ đuôi い (い形容詞 — tự biến đổi đuôi い) và Tính từ đuôi な (な形容詞 — chia giống hệt danh từ). "
                            "Đặc biệt cảnh giác 3 tính từ đuôi な kết thúc bằng âm い: きれい (đẹp/sạch), ゆうめい (nổi tiếng), きらい (ghét)."
                        ),
                        "learning_objectives": [
                            "Chia thành thạo 4 dạng của tính từ đuôi い: い です → くない です → かった です → くなかった です (và ngoại lệ いい → よくない / よかった).",
                            "Chia thành thạo 4 dạng của tính từ đuôi な: です → じゃありません → でした → じゃありませんでした.",
                            "Bổ nghĩa trước danh từ đúng chuẩn: [い-adj] + N và [な-adj] + な + N.",
                        ],
                        "vocabulary": [
                            j_vocab("大きい", "おおきい", "", "i-adjective", "to / lớn", "おおきい こうえんが あります。", "Có một công viên rộng lớn."),
                            j_vocab("小さい", "ちいさい", "", "i-adjective", "nhỏ / bé", "ちいさい カフェが すき です。", "Tôi thích quán cà phê nhỏ."),
                            j_vocab("新しい", "あたらしい", "", "i-adjective", "mới", "あたらしい じしょを かいました。", "Tôi đã mua từ điển mới."),
                            j_vocab("高い", "たかい", "", "i-adjective", "cao / đắt", "この カメラは あまり たかくない です。", "Chiếc máy ảnh này không đắt lắm."),
                            j_vocab("安い", "やすい", "", "i-adjective", "rẻ", "きのうの ラーメンは やすくて おいしかった です。", "Mì ramen hôm qua vừa rẻ vừa ngon."),
                            j_vocab("きれい（な）", "きれい", "", "na-adjective", "đẹp / sạch sẽ (ngoại lệ な)", "きょうとは きれいな まち です。", "Kyoto là một thành phố đẹp."),
                            j_vocab("静か（な）", "しずか", "", "na-adjective", "yên tĩnh", "よるの こうえんは しずか でした。", "Công viên buổi tối thật yên tĩnh."),
                            j_vocab("有名（な）", "ゆうめい", "", "na-adjective", "nổi tiếng (ngoại lệ な)", "ふじさんは ゆうめいな やま です。", "Núi Phú Sĩ là ngọn núi nổi tiếng."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Bảng chia 4 dạng Tính từ い vs Tính từ な & Quy tắc いい (tốt)",
                                "い-adj: 高いです / 高くないです / 高かったです / 高くなかったです | な-adj: 静かです / 静かじゃありません / 静かでした",
                                "Khi đứng trực tiếp trước danh từ, tính từ い giữ nguyên (新しい 本), còn tính từ な BẮT BUỘC thêm な (きれいな 花, 静かな 部屋). Tính từ いい (tốt) đổi gốc sang よ- khi chia: よくないです, よかったです, よくなかったです.",
                                [
                                    "きのうの テストは むずかしくなかった です。(Bài kiểm tra hôm qua không khó.)",
                                    "この まちは にぎやか じゃありません。(Thành phố này không nhộn nhịp.)",
                                    "きのうの てんきは よかった です。(Thời tiết hôm qua đã rất đẹp.)",
                                ],
                                [
                                    "Lỗi thường gặp: chia 「きれい」 thành 「きれくない」 → Đúng: きれい là tính từ な nên phủ định là 「きれい じゃありません」.",
                                    "Lỗi thường gặp: chia 「いい」 thành 「いくない / いかった」 → Đúng: 「よくない / よかった」.",
                                ],
                            )
                        ],
                        "summary": [
                            "Thuộc lòng 3 tính từ な giả dạng đuôi い: きれい (đẹp), ゆうめい (nổi tiếng), きらい (ghét).",
                            "Ngoại lệ duy nhất nhóm い: いい → よくない · よかった · よくなかった.",
                        ],
                        **j_pedagogy(
                            [
                                "Chia 4 tính từ mẫu sang đủ 4 dạng thời – thể: 高い, いい, きれい, 静か.",
                                "Đặt 3 cụm danh từ có tính từ bổ nghĩa: 2 cụm い-adj + N, 2 cụm な-adj + な + N.",
                            ],
                            "Mẫu chuyển đổi: きのうは あつい です (sai thì) → きのうは あつかった です (đúng quá khứ い-adj).",
                            "Viết 2 câu nhận xét về thời tiết hôm qua và món ăn gần đây dùng đúng thì quá khứ tính từ.",
                            ["Không chia きれい theo kiểu tính từ い.", "Luôn dùng よかった (không dùng いかった) cho quá khứ của いい."],
                            "Mở rộng vốn miêu tả sau hệ động từ Unit 3.1.",
                            "Bài 3.7 học diễn đạt sở thích, kỹ năng (好き・上手・わかる) và câu so sánh.",
                        ),
                    },
                    [
                        j_mcq("Chọn dạng phủ định ĐÚNG của tính từ 「きれい」 (đẹp/sạch):", ["きれい じゃありません", "きれくない です", "きれい ないです", "きれなかった です"], "きれい じゃありません", "きれい là tính từ đuôi な (ngoại lệ), nên chia phủ định giống danh từ: きれい じゃありません."),
                        j_mcq("Chọn dạng quá khứ khẳng định ĐÚNG của 「いい」 (tốt):", ["よかった です", "いかった です", "いいでした", "よくなかった です"], "よかった です", "Tính từ 「いい」 đổi gốc thành 「よ-」 khi chia: よかった です (đã tốt)."),
                        j_mcq("Chọn cụm danh từ ĐÚNG ngữ pháp 'một thành phố nổi tiếng':", ["ゆうめいな まち", "ゆうめい まち", "ゆうめいの まち", "ゆうめいく まち"], "ゆうめいな まち", "ゆうめい là tính từ đuôi な nên khi bổ nghĩa trước danh từ phải thêm 「な」."),
                        j_fill("Chia tính từ trong ngoặc sang quá khứ khẳng định (Hiragana): きのうは とても ___ です。(あつい — nóng)", ["あつかった"], "Tính từ đuôi い bỏ い thêm かった: あつい → あつかった.", hint="5 chữ Hiragana kết thúc bằng かった"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u6-l2-likes-skills-comparisons",
                    "Bài 3.7: Sở thích – Năng lực (好き・上手・わかる) & So sánh (より・一番)",
                    "grammar",
                    "Diễn đạt sở thích, năng lực bằng trợ từ が, sử dụng trạng từ mức độ và đặt câu so sánh hơn – so sánh nhất chuẩn tự nhiên.",
                    {
                        "introduction": (
                            "Khác với tiếng Việt dùng động từ 'thích/biết' đi với tân ngữ trực tiếp, trong tiếng Nhật "
                            "好き (thích), 上手 (giỏi), わかります (hiểu), あります (có) đều đánh dấu đối tượng bằng trợ từ 「が」. "
                            "Đồng thời bài học trang bị cấu trúc so sánh 2 đối tượng và chọn số 1 trong tập hợp."
                        ),
                        "learning_objectives": [
                            "Dùng đúng trợ từ 「が」 với 好き, 嫌い, 上手, 下手, わかります.",
                            "Phối hợp đúng trạng từ khẳng định (よく・とても・すこし) và trạng từ đi với phủ định (あまり・ぜんぜん).",
                            "Thành thạo 3 mẫu so sánh N5: A は B より [Adj], A と B と どちらが [Adj], và [Nhóm] で N が 一番 [Adj].",
                        ],
                        "vocabulary": [
                            j_vocab("好き（な）", "すき", "", "na-adjective", "thích", "わたしは にほんの りょうりが すき です。", "Tôi thích ẩm thực Nhật Bản."),
                            j_vocab("上手（な）", "じょうず", "", "na-adjective", "giỏi / khéo (khen người khác)", "たなかさんは りょうりが じょうず です。", "Chị Tanaka nấu ăn rất giỏi."),
                            j_vocab("わかります", "わかります", "", "verb", "hiểu / nắm được", "ひらがなが よく わかります。", "Tôi hiểu rõ chữ Hiragana."),
                            j_vocab("あまり", "あまり", "", "adverb", "không ... lắm (đi với phủ định)", "からい りょうりは あまり すきじゃありません。", "Tôi không thích món cay lắm."),
                            j_vocab("ぜんぜん", "ぜんぜん", "", "adverb", "hoàn toàn không (đi với phủ định)", "かんじが ぜんぜん わかりません。", "Tôi hoàn toàn không hiểu chữ Hán."),
                            j_vocab("一番", "いちばん", "", "adverb", "nhất / số một", "くだものの なかで マンゴーが いちばん すき です。", "Trong các loại trái cây tôi thích xoài nhất."),
                            j_vocab("季節", "きせつ", "", "noun", "mùa (trong năm)", "どの きせつが いちばん すき です か。", "Bạn thích mùa nào nhất?"),
                        ],
                        "grammar": [
                            j_grammar(
                                "Đối tượng của cảm xúc/năng lực (が) & Câu so sánh (より / どちらが / 一番)",
                                "N1 は N2 が 好き/わかります | A は B より Adj です | [Phạm vi] で A が 一番 Adj です",
                                "Lưu ý cặp đôi trạng từ: あまり và ぜんぜん BẮT BUỘC đi với động từ/tính từ PHỦ ĐỊNH ở cuối câu. Trong so sánh 2 vật, dùng どちら (cái nào hơn) và trả lời 「A の ほうが Adj です」 (A thì ... hơn).",
                                [
                                    "東京 は ハノイ より さむい です。(Tokyo lạnh hơn Hà Nội.)",
                                    "コーヒー と おちゃ と どちらが すき です か。— コーヒー の ほうが すき です。",
                                    "いちねんで あきが いちばん すずしい です。(Trong một năm, mùa thu mát nhất.)",
                                ],
                                [
                                    "Lỗi thường gặp: dùng trợ từ を với 好き hoặc わかります (にほんごを わかります) → Đúng: にほんごが わかります.",
                                    "Lỗi thường gặp: dùng あまり với câu khẳng định (あまり おいしい です) → Đúng: あまり おいしくない です.",
                                ],
                            )
                        ],
                        "summary": [
                            "好き・嫌い・上手・下手・わかります luôn đánh dấu đối tượng bằng trợ từ 「が」.",
                            "あまり và ぜんぜん luôn đòi hỏi vị ngữ dạng phủ định ở cuối câu.",
                            "So sánh hơn: A は B より Adj; So sánh nhất: [Nhóm] で A が 一番 Adj.",
                        ],
                        **j_pedagogy(
                            [
                                "Đặt 2 câu về món ăn/ngôn ngữ bạn thích hoặc hiểu rõ, 1 câu có あまり + phủ định.",
                                "So sánh hai thành phố hoặc hai mùa trong năm bằng 「A は B より」 và 「一番」.",
                            ],
                            "Mẫu đối thoại so sánh: A: バスと でんしゃと どちらが はやい です か。 B: でんしゃの ほうが はやい です。",
                            "Trả lời câu hỏi 「どの きせつが いちばん すき です か」 bằng 2 câu có nêu lý do ngắn.",
                            ["Dùng が (không dùng を) trước 好き và わかります.", "Dùng で (không dùng に) sau phạm vi so sánh nhất (いちねんで)."],
                            "Ứng dụng hệ tính từ Bài 3.6 vào nhận xét và so sánh thực tế.",
                            "Bài 3.8 học 16 chữ Kanji N5 Nhóm 4 về Tính chất và Thiên nhiên.",
                        ),
                    },
                    [
                        j_mcq("Chọn trợ từ ĐÚNG cho câu: 「わたしは にほんの うた ___ とても すき です。」", ["が", "を", "で", "へ"], "が", "Tính từ cảm xúc 好き (thích) luôn đánh dấu đối tượng bằng trợ từ 「が」."),
                        j_mcq("Chọn câu dùng trạng từ 「あまり」 ĐÚNG ngữ pháp:", ["この コーヒーは あまり あまくない です。", "この コーヒーは あまり あまい です。", "この コーヒーは あまり とても あまい です。", "この コーヒーは あまり おいしかった です。"], "この コーヒーは あまり あまくない です。", "Trạng từ 「あまり」 (không ... lắm) bắt buộc đi kèm vị ngữ phủ định."),
                        j_order("Sắp xếp thành câu 'Tàu điện nhanh hơn xe buýt':", ["でんしゃは", "バスより", "はやい", "です。"], "Cấu trúc so sánh hơn: A は B より [Tính từ] です。."),
                        j_fill("Điền từ chỉ 'nhất / số một' (Hiragana): くだもので りんごが ___ すき です。", ["いちばん"], "So sánh nhất dùng 「いちばん」 (一番) đứng ngay trước tính từ.", hint="4 chữ Hiragana, âm Hán-Việt là Nhất Phiên"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u6-l3-kanji-adjectives-nature",
                    "Bài 3.8: Kanji N5 Nhóm 4 — Tính chất & Thiên nhiên (大・小・新・古・高・安・長・多・少・白・黒・山・川・雨・天・気)",
                    "vocabulary",
                    "Nhận diện và đọc chuẩn 16 chữ Kanji tính từ đối nghĩa và thiên nhiên – thời tiết thiết yếu của JLPT N5.",
                    {
                        "introduction": (
                            "Học Kanji tính từ theo cặp trái nghĩa (大/小, 新/古, 高/安, 多/少, 白/黒) giúp não bộ liên kết đôi "
                            "và giảm một nửa thời gian ghi nhớ. Nhóm thiên nhiên (山・川・雨・天気) xuất hiện dày đặc trong dự báo thời tiết và du lịch."
                        ),
                        "learning_objectives": [
                            "Đọc đúng 11 chữ Kanji tính từ thông dụng cùng phần đuôi い của chúng.",
                            "Đọc đúng 5 chữ Kanji thiên nhiên – thời tiết: 山, 川, 雨, 天, 気.",
                            "Đọc được các từ ghép phổ biến: 天気 (てんき), 元気 (げんき), 有名 (ゆうめい), 大切 (たいせつ).",
                        ],
                        "kanji_list": [
                            j_kanji("大・小", "to / nhỏ (ĐẠI · TIỂU)", "ダイ・ショウ", "おお(きい)・ちい(さい)", ["大きい (おおきい)", "小さい (ちいさい)", "大学 (だいがく)"], "大 như người dang tay chân; 小 thu gọn lại."),
                            j_kanji("新・古", "mới / cũ (TÂN · CỔ)", "シン・コ", "あたら(しい)・ふる(い)", ["新しい (あたらしい)", "古い (ふるい)", "新聞 (しんぶん)"], "Cặp đối nghĩa quen thuộc khi mô tả đồ vật và phố xá."),
                            j_kanji("高・安", "cao-đắt / rẻ-an toàn (CAO · AN)", "コウ・アン", "たか(い)・やす(い)", ["高い (たかい)", "安い (やすい)", "高校 (こうこう: THPT)"], "高 vừa là cao (núi) vừa là đắt (giá cả)."),
                            j_kanji("長・多・少", "dài / nhiều / ít (TRƯỜNG · ĐA · THIỂU)", "チョウ・タ・ショウ", "なが(い)・おお(い)・すく(ない)/すこ(し)", ["長い (ながい)", "多い (おおい)", "少し (すこし: một chút)"], "Chú ý 少 có hai âm Kun: 少ない (ít) và 少し (một chút)."),
                            j_kanji("白・黒", "trắng / đen (BẠCH · HẮC)", "ハク・コク", "しろ(い)・くろ(い)", ["白い (しろい)", "黒い (くろい)", "白黒 (しろくろ)"], "Hai màu cơ bản xuất hiện nhiều trong mô tả đồ vật."),
                            j_kanji("山・川・雨", "núi / sông / mưa (SƠN · XUYÊN · VŨ)", "サン・セン・ウ", "やま・かわ・あめ", ["富士山 (ふじさん)", "川 (かわ)", "雨 (あめ)"], "Ba chữ tượng hình kinh điển: 3 đỉnh núi, 3 dòng nước, giọt mưa."),
                            j_kanji("天・気", "trời / khí-tinh thần (THIÊN · KHÍ)", "テン・キ", "あめ・いき", ["天気 (てんき: thời tiết)", "元気 (げんき: khỏe mạnh)", "電気 (でんき: điện)"], "Từ ghép với 気 cực kỳ giàu tần suất trong N5–N4."),
                        ],
                        "vocabulary": [
                            j_vocab("天気", "てんき", "", "noun", "thời tiết", "きょうは いい てんき です ね。", "Hôm nay thời tiết đẹp quá nhỉ."),
                            j_vocab("元気（な）", "げんき", "", "na-adjective", "khỏe mạnh / năng động", "おじいさんは いつも げんき です。", "Ông lúc nào cũng khỏe mạnh."),
                            j_vocab("古い", "ふるい", "", "i-adjective", "cũ / cổ kính", "きょうとに ふるい おてらが おおい です。", "Ở Kyoto có nhiều ngôi chùa cổ."),
                            j_vocab("長い", "ながい", "", "i-adjective", "dài", "この かわは とても ながい です。", "Con sông này rất dài."),
                            j_vocab("多い", "おおい", "", "i-adjective", "nhiều", "とうきょうは ひとが おおい です。", "Tokyo có rất đông người."),
                            j_vocab("雨", "あめ", "", "noun", "mưa", "あしたは あめが ふります。", "Ngày mai trời sẽ mưa."),
                        ],
                        "summary": [
                            "Cộng dồn Kanji N5 đến Bài 3.8: 43 + 16 = 59 chữ Kanji cốt lõi.",
                            "Ghi nhớ 3 từ ghép chữ 気: 天気 (thời tiết), 元気 (khỏe mạnh), 電気 (điện/đèn).",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc đối chiếu từng cặp trái nghĩa Kanji: 大きい/小さい, 新しい/古い, 高い/安い, 多い/少ない, 白い/黒い.",
                                "Tìm các chữ Kanji cũ tái xuất hiện trong từ ghép mới: 大学, 新聞, 富士山.",
                            ],
                            "Mẫu phân biệt: 少ない (すくない — ít, tính từ) vs 少し (すこし — một chút, trạng từ).",
                            "Đọc thành tiếng 3 câu ví dụ chỉ dùng Kanji: きょうは いい 天気 です。あの 山は 高い です。古い 本が 多い です。",
                            ["Không nhầm 古い (cũ) với 右 (phải).", "Phân biệt 天気 (thời tiết) với 電気 (điện)."],
                            "Tiếp nối 43 chữ Kanji từ Nhóm 1–3.",
                            "Bài 3.9 luyện nghe dự báo thời tiết và nhận xét về thành phố – món ăn.",
                        ),
                    },
                    [
                        j_mcq("Cặp từ Kanji 「天気」 và 「電気」 có nghĩa lần lượt là gì?", ["thời tiết và điện (đèn)", "khỏe mạnh và thời tiết", "mưa và tuyết", "núi cao và sông dài"], "thời tiết và điện (đèn)", "天気 (てんき) = thời tiết; 電気 (でんき) = điện/đèn; 元気 (げんき) = khỏe mạnh."),
                        j_mcq("Cách đọc chính xác của hai tính từ trái nghĩa 「新しい」 và 「古い」 là:", ["あたらしい và ふるい", "たかい và やすい", "おおきい và ちいさい", "しろい và くろい"], "あたらしい và ふるい", "新しい (あたらしい) = mới; 古い (ふるい) = cũ."),
                        j_match("Nối từ Kanji với nghĩa tiếng Việt:", {"多い": "nhiều", "長い": "dài", "雨": "mưa", "元気": "khỏe mạnh"}, "多い=nhiều, 長い=dài, 雨=mưa, 元気=khỏe mạnh."),
                        j_fill("Viết cách đọc Hiragana của từ 「天気」 (thời tiết):", ["てんき"], "天(てん) + 気(き) = てんき.", hint="3 chữ Hiragana kết thúc bằng き"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u6-l4-weather-city-listening",
                    "Bài 3.9: Nghe hiểu Dự báo Thời tiết & Nhận xét về Thành phố – Món ăn",
                    "listening",
                    "Nghe hiểu hội thoại so sánh hai thành phố và dự báo thời tiết ngắn; nắm bắt thái độ khen – chê qua tính từ và trạng từ.",
                    {
                        "introduction": (
                            "Trong giao tiếp hàng ngày tại Nhật, chủ đề mở đầu tự nhiên nhất là thời tiết và nhận xét về nơi sống. "
                            "Bài nghe giúp bạn phân biệt nhanh tính từ hiện tại/quá khứ và sắc thái phủ định nhẹ nhàng với あまり."
                        ),
                        "learning_objectives": [
                            "Nghe nắm bắt nhận xét tích cực và tiêu cực về thời tiết, giá cả, độ đông đúc của hai thành phố.",
                            "Nghe hiểu câu so sánh dùng より và 一番 trong lời thoại tự nhiên.",
                            "Luyện nói câu nhận xét lịch sự về quê hương hoặc thành phố bạn yêu thích.",
                        ],
                        "vocabulary": [
                            j_vocab("晴れ", "はれ", "", "noun", "trời nắng / quang đãng", "あしたは はれ です。", "Ngày mai trời nắng."),
                            j_vocab("曇り", "くもり", "", "noun", "trời nhiều mây", "きょうは くもり でした。", "Hôm nay trời nhiều mây."),
                            j_vocab("涼しい", "すずしい", "", "i-adjective", "mát mẻ", "あきの かぜは すずしい です。", "Gió mùa thu thật mát mẻ."),
                            j_vocab("にぎやか（な）", "にぎやか", "", "na-adjective", "nhộn nhịp / đông vui", "えきの まわりは にぎやか です。", "Xung quanh nhà ga rất nhộn nhịp."),
                        ],
                        "listening": j_listening(
                            [
                                "ゆい：ダナンは どんな まち です か。",
                                "みん：うみが とても きれいな まち です。たべものも やすくて おいしい です。",
                                "ゆい：へえ、いいですね。いまの てんきは どう です か。あつい です か。",
                                "みん：いいえ、いまは あまり あつくない です。ハノイ より すずしい です よ。",
                                "ゆい：そうですか。わたしは ふゆ より あきが いちばん すき です。",
                            ],
                            [
                                "Yui: Đà Nẵng là thành phố như thế nào?",
                                "Minh: Là thành phố có biển rất đẹp. Đồ ăn cũng rẻ và ngon nữa.",
                                "Yui: Ồ, thích nhỉ. Thời tiết hiện giờ thế nào? Có nóng không?",
                                "Minh: Không, bây giờ không nóng lắm. Còn mát hơn cả Hà Nội đấy.",
                                "Yui: Vậy à. Trong các mùa tôi thích mùa thu nhất hơn cả mùa đông.",
                            ],
                            "Chú ý cấu trúc nối 2 tính từ い (やすくて おいしい: rẻ và ngon) và câu trả lời so sánh với より.",
                            ["どんな まち です か (là thành phố như thế nào?)", "あまり あつくない です", "ハノイ より すずしい です"],
                        ),
                        "speaking": j_speaking(
                            "Trả lời câu hỏi 「あなたの まちは どんな まち です か」 trong 3 câu (tính chất thành phố, đồ ăn, so sánh thời tiết).",
                            "わたしの まちは にぎやかな まち です。たべものは やすくて おいしい です。いまは あまり あつくない です。",
                            [
                                "Chú ý nhấn rõ chữ て khi nối hai tính từ い: やすくて おいしい (rẻ và ngon).",
                                "Không quên đuôi phủ định ない sau あまり.",
                            ],
                        ),
                        "summary": [
                            "Câu hỏi miêu tả tính chất: 「N は どんな N です か」 (là ... như thế nào?).",
                            "Nối 2 tính từ đồng chiều: い-adj bỏ い + くて (やすくて おいしい); な-adj + で (きれいで しずか).",
                        ],
                        **j_pedagogy(
                            [
                                "Nghe đoạn thoại và ghi lại 3 tính từ Minh dùng để miêu tả Đà Nẵng.",
                                "Luyện nối tính từ bằng くて (い-adj) và で (な-adj) trên 3 cặp từ mới.",
                            ],
                            "Mẫu nối tính từ: やすい + おいしい → やすくて おいしい; きれい + しずか → きれいで しずか。",
                            "Nói 3 câu giới thiệu thành phố quê bạn cho một người bạn Nhật.",
                            ["Bắt đúng thời tiết Đà Nẵng hiện tại là 'không nóng lắm, mát hơn Hà Nội'.", "Nhận ra mùa Yui thích nhất là mùa thu (あき)."],
                            "Thực hành nghe toàn bộ kiến thức tính từ và so sánh Bài 3.6–3.8.",
                            "Bài 3.10 đọc bài giới thiệu thành phố Kyoto và viết nhận xét ngắn.",
                        ),
                    },
                    [
                        j_mcq("Theo Minh, thời tiết ở Đà Nẵng hiện tại như thế nào?", ["Không nóng lắm và mát hơn Hà Nội", "Rất nóng và có mưa to", "Lạnh hơn Hà Nội rất nhiều", "Có tuyết rơi suốt cả tuần"], "Không nóng lắm và mát hơn Hà Nội", "Minh trả lời: 「いまは あまり あつくない です。ハノイ より すずしい です よ」.", ex_type="listening_comprehension"),
                        j_mcq("Bạn Yui thích mùa nào nhất trong năm?", ["Mùa thu (あき)", "Mùa đông (ふゆ)", "Mùa hè (なつ)", "Mùa xuân (はる)"], "Mùa thu (あき)", "Yui nói ở câu cuối: 「あきが いちばん すき です」.", ex_type="listening_comprehension"),
                        j_tf("Đúng hay Sai: Minh nhận xét đồ ăn ở Đà Nẵng vừa đắt vừa khó ăn.", False, "Sai. Minh nói: 「たべものも やすくて おいしい です」 (đồ ăn vừa rẻ vừa ngon)."),
                        j_fill("Điền dạng nối tính từ thích hợp (Hiragana): この みせの ラーメンは ___ おいしい です。(やすい → rẻ và ngon)", ["やすくて"], "Nối hai tính từ đuôi い: bỏ い thêm くて (やすい → やすくて).", hint="4 chữ Hiragana, bỏ い thêm くて"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u6-l5-city-review-reading-writing",
                    "Bài 3.10: Đọc Giới thiệu Quê hương & Viết Nhận xét Ngắn (Tổng kết Chương 3)",
                    "reading",
                    "Đọc hiểu bài giới thiệu du lịch về thành phố Kyoto và viết đoạn văn 5 câu giới thiệu thành phố bạn yêu thích.",
                    {
                        "introduction": (
                            "Bài cuối Chương 3 tổng hòa động từ, trợ từ, tính từ い/な, liên từ が (nhưng) và câu so sánh "
                            "vào một bài đọc văn hóa ngắn về cố đô Kyoto — kết hợp 59 chữ Kanji N5 đã học."
                        ),
                        "learning_objectives": [
                            "Đọc hiểu bài giới thiệu địa điểm có dùng liên từ tương phản 「が」 (nhưng) và so sánh 「より・一番」.",
                            "Phân biệt hai vế trái chiều nhau trong câu dùng 「〜が、〜」.",
                            "Viết đoạn văn 5 câu giới thiệu một thành phố hoặc món ăn yêu thích dùng đủ tính từ い・な và câu so sánh.",
                        ],
                        "vocabulary": [
                            j_vocab("お寺", "おてら", "", "noun", "ngôi chùa", "きょうとに ふるい おてらが たくさん あります。", "Ở Kyoto có rất nhiều ngôi chùa cổ."),
                            j_vocab("たくさん", "たくさん", "", "adverb", "nhiều / rất nhiều", "しゃしんを たくさん とりました。", "Tôi đã chụp rất nhiều ảnh."),
                            j_vocab("紅葉", "もみじ", "", "noun", "lá đỏ mùa thu", "あきの もみじは ほんとうに きれい です。", "Lá đỏ mùa thu thực sự rất đẹp."),
                            j_vocab("しかし", "しかし", "", "conjunction", "tuy nhiên", "とても きれい です。しかし、ひとが おおい です。", "Rất đẹp. Tuy nhiên, người lại đông."),
                        ],
                        "reading": j_reading(
                            "京都（きょうと）は 日本 の 古い まち です。有名 な お寺 が たくさん あります。\n"
                            "春 の さくら も きれい です が、秋 の もみじ が 一番 きれい です。\n"
                            "京都 は 東京 より 静か です が、週末（しゅうまつ）は 人 が 多い です。\n"
                            "去年（きょねん）の 秋、友だち と 電車 で 京都 へ 行きました。天気 は よかった です。\n"
                            "おいしい お茶 を 飲んで、写真 を たくさん とりました。とても 楽しい 旅行 でした。",
                            "Kyoto là một thành phố cổ của Nhật Bản. Có rất nhiều ngôi chùa nổi tiếng. Hoa anh đào mùa xuân cũng đẹp nhưng lá đỏ mùa thu là đẹp nhất. Kyoto yên tĩnh hơn Tokyo nhưng cuối tuần rất đông người. Mùa thu năm ngoái tôi đã đi tàu điện đến Kyoto cùng bạn. Thời tiết rất đẹp. Chúng tôi uống trà ngon và chụp rất nhiều ảnh. Đó là một chuyến đi rất vui.",
                            title="Bài đọc Chương 3: 古い まち、京都",
                            reading_questions=[
                                "Xác định hai điểm so sánh giữa Kyoto và Tokyo hoặc giữa mùa xuân và mùa thu.",
                                "Tìm hai câu dùng thì quá khứ của tính từ trong đoạn đọc.",
                            ],
                        ),
                        "writing": j_writing(
                            "Viết đoạn văn 5 câu giới thiệu thành phố bạn sống hoặc yêu thích (tính chất, so sánh với nơi khác, mùa đẹp nhất và kỷ niệm ngắn).",
                            "わたしの まちは ハノイ です。ふるくて にぎやかな まち です。たべものが やすくて とても おいしい です。なつは あつい です が、あきは すずしくて いちばん すき です。ぜひ あそびに きて ください。",
                            [
                                "Sử dụng ít nhất 2 tính từ い và 1 tính từ な bổ nghĩa đúng cách.",
                                "Có ít nhất 1 câu tương phản 「〜が、〜」 hoặc so sánh 「より / 一番」.",
                                "Đúng chính tả Kana và Kanji N5 đã học.",
                            ],
                            word_count_target="80-140 ký tự tiếng Nhật",
                        ),
                        "summary": [
                            "Liên từ 「〜が、〜」 nối hai mệnh đề có sắc thái đối lập nhẹ (nhưng) hoặc dẫn nhập tự nhiên.",
                            "Bạn đã hoàn thành Chương 3 với hệ thống Động từ, Trợ từ, Tính từ và 59 chữ Kanji N5.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc bài 古い まち、京都 và đối chiếu các cặp đối lập: 古い vs 新しい, 静か vs 人が多い.",
                                "Viết đoạn giới thiệu quê hương 5 câu theo cấu trúc mẫu.",
                            ],
                            "Mẫu đối lập: 東京 より 静か です が、週末 は 人 が 多い です。(Yên tĩnh hơn Tokyo, nhưng cuối tuần đông người).",
                            "Đọc lại bài viết của mình và rà lỗi 3 điểm: trợ từ が/を/で, đuôi な trước danh từ, và dạng nối tính từ.",
                            ["Hiểu đúng mùa đẹp nhất ở Kyoto theo tác giả là mùa thu (秋).", "Chia đúng quá khứ của いい là よかった."],
                            "Khép lại toàn bộ Chương 3.",
                            "Chương 4 mở khóa hệ thống chia Thể Động từ N5: Thể て, Thể từ điển, Thể ない và Thể た.",
                        ),
                    },
                    [
                        j_mcq("Theo bài đọc, tác giả thấy Kyoto đẹp nhất vào mùa nào?", ["Mùa thu (秋)", "Mùa xuân (春)", "Mùa hè (夏)", "Mùa đông (冬)"], "Mùa thu (秋)", "Bài đọc nêu rõ: 「春 の さくら も きれい です が、秋 の もみじ が 一番 きれい です」.", ex_type="reading_comprehension"),
                        j_mcq("Điểm nào sau đây ĐÚNG khi so sánh Kyoto với Tokyo trong bài đọc?", ["Kyoto yên tĩnh hơn Tokyo nhưng cuối tuần đông người", "Kyoto ồn ào hơn Tokyo tất cả các ngày", "Kyoto không có ngôi chùa cổ nào", "Tác giả đi máy bay đến Kyoto vào mùa đông"], "Kyoto yên tĩnh hơn Tokyo nhưng cuối tuần đông người", "Câu 3 viết: 「京都 は 東京 より 静か です が、週末は 人 が 多い です」.", ex_type="reading_comprehension"),
                        j_order("Sắp xếp thành câu 'Kyoto yên tĩnh hơn Tokyo':", ["京都は", "東京より", "静か", "です。"], "Cấu trúc so sánh hơn với tính từ な: A は B より [な-adj] です。."),
                        j_fill("Điền liên từ tương phản 1 chữ Hiragana: この へやは せまい です ___ 、きれい です。(chật nhưng sạch)", ["が"], "Liên từ 「が」 nối hai mệnh đề có nghĩa tương phản 'nhưng'.", hint="1 chữ Hiragana âm đục của か"),
                    ],
                ),
            ],
            "unit_assessment": [
                j_mcq("[Đánh giá Unit 3.2] Chọn câu ĐÚNG hoàn toàn về ngữ pháp tính từ:", ["きのうの えいがは あまり おもしろくなかった です。", "きのうの えいがは あまり おもしろかった です。", "きのうの えいがは きれいじゃなかった い です。", "きのうの えいがは あまり いい でした。"], "きのうの えいがは あまり おもしろくなかった です。", "あまり đi với phủ định, và quá khứ phủ định của い-adj là bỏ い + くなかった."),
                j_mcq("[Đánh giá Unit 3.2] Chọn câu so sánh nhất ĐÚNG ngữ pháp:", ["にほん りょうりで すしが いちばん すき です。", "にほん りょうりに すしを いちばん すき です。", "にほん りょうりで すしより いちばん すき です。", "にほん りょうりを すしが いちばん すき です。"], "にほん りょうりで すしが いちばん すき です。", "Phạm vi so sánh nhất dùng 「で」, đối tượng của 好き dùng 「が」."),
                j_fill("[Đánh giá Unit 3.2] Viết dạng quá khứ khẳng định của tính từ 「いい」 (tốt, chỉ ghi phần trước です):", ["よかった"], "いい đổi gốc thành よ- nên quá khứ là 「よかった」.", hint="4 chữ Hiragana bắt đầu bằng よ"),
            ],
        },
    ],
    "chapter_assessment": [
        j_mcq("[Kiểm tra Chương 3] Chọn câu có cả 3 trợ từ ĐÚNG: 'Hôm qua tôi đã uống trà ở quán cà phê cùng bạn.'", ["きのう ともだちと カフェで おちゃを のみました。", "きのうに ともだちと カフェに おちゃを のみました。", "きのう ともだちを カフェで おちゃが のみました。", "きのう ともだちと カフェへ おちゃで のみました。"], "きのう ともだちと カフェで おちゃを のみました。", "きのう không dùng に; cùng bạn dùng と; nơi uống trà dùng で; tân ngữ trà dùng を."),
        j_mcq("[Kiểm tra Chương 3] Chọn câu dùng đúng tính từ ngoại lệ 「ゆうめい」 và 「きれい」:", ["あれは ゆうめいな びじゅつかんで、とても きれい です。", "あれは ゆうめい びじゅつかんで、とても きれくない です。", "あれは ゆうめいの びじゅつかんで、とても きれい です。", "あれは ゆうめいな びじゅつかんで、とても きれかった です。"], "あれは ゆうめいな びじゅつかんで、とても きれい です。", "ゆうめい và きれい đều là tính từ な: thêm な trước danh từ và không chia kiểu い-adj."),
        j_mcq("[Kiểm tra Chương 3] Chọn động từ KHÔNG thuộc Nhóm 1:", ["起きます (おきます)", "行きます (いきます)", "飲みます (のみます)", "書きます (かきます)"], "起きます (おきます)", "起きます là động từ Nhóm 2 đặc biệt; ba động từ còn lại đều thuộc Nhóm 1."),
        j_fill("[Kiểm tra Chương 3] Điền trợ từ đúng cho câu năng lực: わたしは ひらがな ___ わかります。", ["が"], "Động từ năng lực わかります luôn đi với trợ từ 「が」.", hint="1 chữ Hiragana âm đục của か"),
    ],
}
