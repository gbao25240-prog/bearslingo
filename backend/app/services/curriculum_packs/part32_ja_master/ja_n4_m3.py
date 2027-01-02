"""JLPT N4 Master Curriculum — Module 3: Conditionals (と・ば・たら・なら), Reason/Contrast & Advice/Obligation.

Structure: 2 Units × 5 Lessons = 10 Full Master Lessons + 2 Unit Assessments + Module 3 Assessment.
Covers:
- Unit 3.1: All 4 Conditionals (～と, ～ば, ～たら, ～なら) with clear contrast rules + N4 Kanji Group 4 (Thinking & Study).
- Unit 3.2: Reason & Contrast (～ので, ～のに, ～ために, ～ように) + Advice/Obligation/Expectation (～ほうがいい, ～はずだ) + N4 Kanji Group 5 (Work & Public).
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

JA_N4_MODULE_3: dict = {
    "title": "Chương 3: Hệ thống 4 Câu điều kiện, Nguyên nhân – Tương phản & Lời khuyên (JLPT N4)",
    "description": (
        "Phân biệt rạch ròi 4 cấu trúc điều kiện trọng tâm N4 (と・ば・たら・なら), diễn đạt nguyên nhân khách quan (ので), "
        "tương phản bất ngờ (のに), mục đích (ために・ように), khuyên nhủ (ほうがいい), suy đoán logic (はずだ) và 28 Kanji N4."
    ),
    "objectives": [
        "Phân biệt chính xác sắc thái và giới hạn vế sau của 4 mẫu điều kiện: 〜と, 〜ば, 〜たら, 〜なら.",
        "Sử dụng chuẩn xác 〜ので (nguyên nhân lịch sự), 〜のに (dù... nhưng tiếc/bất ngờ) và 〜ために / 〜ように (mục đích).",
        "Đưa lời khuyên tự nhiên với 〜たほうがいい / 〜ないほうがいい và suy đoán có căn cứ với 〜はずだ.",
    ],
    "units": [
        # =====================================================================
        # UNIT 3.1: FOUR CONDITIONALS (TO / BA / TARA / NARA) & KANJI GROUP 4 (5 LESSONS)
        # =====================================================================
        {
            "title": "Unit 3.1: Hệ thống 4 Câu điều kiện (と・ば・たら・なら) & Kanji Tư duy – Học tập",
            "description": "Phân biệt chuẩn xác と, ば, たら, なら trong quy luật, hướng dẫn, giả định và tư vấn; Kanji N4 Nhóm 4.",
            "lessons": [
                j_lesson(
                    "ja-n4-u5-l1-conditionals-to-ba",
                    "Bài 3.1: Điều kiện Tất yếu (〜と) & Điều kiện Giả định Chuẩn (〜ば)",
                    "grammar",
                    "Phân biệt điều kiện kết quả tất yếu 「〜と」 (quy luật, máy móc, chỉ đường) với điều kiện giả định tổng quát 「〜ば」.",
                    {
                        "introduction": (
                            "Tiếng Nhật có 4 cách nói 'Nếu... thì...' nhưng mỗi cách mang sắc thái và ràng buộc ngữ pháp riêng. "
                            "Trước hết hãy nắm chắc cặp đầu tiên: 「〜と」 (hễ A là tất yếu ra B) và 「〜ば」 (chỉ cần có điều kiện A thì B đạt được)."
                        ),
                        "learning_objectives": [
                            "Dùng 「Vる/Vない と」 cho quy luật tự nhiên, thao tác máy móc, thói quen tất yếu và chỉ đường — nhớ quy tắc vế sau KHÔNG dùng ý chí/mệnh lệnh.",
                            "Chia chính xác Thể Điều kiện ば: Nhóm 1 (u→e+ば), Nhóm 2 (bỏ る+れば), 来る→来れば (くれば), する→すれば, い-adj (bỏ い+ければ).",
                            "Dùng 「〜ば」 trong điều kiện giả định tổng quát, tục ngữ và mẫu hỏi lời khuyên 「どう すれば いいですか」.",
                        ],
                        "vocabulary": [
                            j_vocab("押す", "おす", "", "verb", "ấn / bấm (nút)", "この ボタンを おすと、おつりが でます。", "Hễ bấm nút này thì tiền thừa sẽ ra."),
                            j_vocab("おつり", "おつり", "", "noun", "tiền thối / tiền thừa", "おつりを わすれないで ください。", "Xin đừng quên tiền thừa."),
                            j_vocab("回す", "まわす", "", "verb", "xoay / vặn", "みぎへ まわすと、おとが おおきく なります。", "Vặn sang phải thì âm thanh to lên."),
                            j_vocab("続ける", "つづける", "", "verb", "tiếp tục", "まいにち つづければ、かならず じょうずに なります。", "Nếu kiên trì mỗi ngày chắc chắn sẽ giỏi lên."),
                            j_vocab("確かめる", "たしかめる", "", "verb", "xác nhận lại / kiểm tra kỹ", "じしょで しらべれば、すぐ わかります。", "Nếu tra từ điển thì sẽ hiểu ngay."),
                            j_vocab("故障", "こしょう", "", "noun", "hỏng hóc (máy móc)", "おしても うごかない ときは こしょう です。", "Khi bấm mà không chạy là bị hỏng."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Điều kiện Tất yếu (Vる と) vs Điều kiện Giả định (〜ば)",
                                "Vる / Vない + と (kết quả tất yếu, vế sau KHÔNG có ください・ましょう・たい) | Nhóm 1: u→e+ば · Nhóm 2: +れば · い-adj: ければ",
                                "Với 「〜と」, vế sau diễn tả kết quả tự động xảy ra (như bấm nút thì vé ra, sang xuân thì hoa nở, rẽ phải là thấy ga). Vì mang tính tất yếu, TUYỆT ĐỐI không dùng câu mệnh lệnh, nhờ vả hoặc rủ rê ở vế sau của 「と」. Với 「〜ば」, đặc biệt hay dùng cho câu hỏi xin lời khuyên: 「どう すれば いいですか」 (Tôi nên làm thế nào?) và điều kiện đủ (安ければ 買います — Nếu rẻ thì tôi mua).",
                                [
                                    "はるに なると、さくらが さきます。(Hễ sang xuân là hoa anh đào nở.)",
                                    "みぎへ まがると、すぐ えきが あります。(Rẽ sang phải là thấy nhà ga ngay.)",
                                    "やすければ、かいます。たかければ、かいません。(Nếu rẻ thì tôi mua, đắt thì không mua.)",
                                ],
                                [
                                    "Lỗi thường gặp: dùng ください sau 〜と (えきに つくと、でんわして ください) → Đúng: phải đổi sang たら (えきに ついたら、でんわして ください).",
                                    "Lỗi thường gặp: chia いい sang thể ば thành いければ → Đúng: よければ.",
                                ],
                            )
                        ],
                        "summary": [
                            "〜と = kết quả tất yếu/máy móc/chỉ đường (cấm dùng mệnh lệnh, rủ rê, mong muốn ở vế sau).",
                            "〜ば = điều kiện giả định chung; mẫu cực hữu ích: 「どう すれば いいですか」 (Nên làm sao đây?).",
                        ],
                        **j_pedagogy(
                            [
                                "Chia 6 từ sau sang thể ば: 行く, 食べる, 来る, する, 安い, いい.",
                                "Kiểm tra lý do câu 「ひまになると、あそびましょう」 bị SAI và sửa lại.",
                            ],
                            "Bảng chia ば nhanh: 行く→行けば · 食べる→食べれば · 来る→来れば(くれば) · する→すれば · 安い→安ければ · いい→よければ.",
                            "Viết 2 câu hướng dẫn dùng máy bán nước tự động (〜と) và 2 câu điều kiện giả định (〜ば).",
                            ["Không bao giờ đặt 〜ください hay 〜ましょう ở vế sau của 〜と.", "Chia đúng いい → よければ và 来る → くれば."],
                            "Mở đầu Chương 3 Hệ thống Câu điều kiện N4.",
                            "Bài 3.2 học hai điều kiện còn lại (〜たら và 〜なら) cùng bảng phân biệt trọn bộ 4 loại.",
                        ),
                    },
                    [
                        j_mcq("Chọn câu dùng 「〜と」 ĐÚNG ngữ pháp (quy luật / máy móc / chỉ đường):", ["この ボタンを おすと、きっぷが でます。", "えきに つくと、でんわして ください。", "あした ひまに なると、えいがを みましょう。", "にほんへ いくと、すしを たべたい です。"], "この ボタンを おすと、きっぷが でます。", "Vế sau của 「〜と」 chỉ kết quả tự động/tất yếu; không đi với yêu cầu (ください), rủ rê (ましょう) hay ý muốn (たい)."),
                        j_mcq("Chọn dạng thể điều kiện 「〜ば」 ĐÚNG của bộ 3 「買う・見る・いい」:", ["買えば・見れば・よければ", "買れば・見えば・いければ", "買えば・見れば・いいば", "買けば・見れば・よければ"], "買えば・見れば・よければ", "Nhóm 1: 買う→買えば; Nhóm 2: 見る→見れば; Tính từ いい→よければ."),
                        j_order("Sắp xếp thành câu hỏi xin lời khuyên 'Tôi nên làm thế nào thì tốt?':", ["すみません、", "どう", "すれば", "いいですか。"], "「どう すれば いいですか」 là mẫu cố định hỏi cách xử lý tình huống cực kỳ phổ biến ở N4."),
                        j_fill("Chia tính từ 「安い」 (rẻ) sang thể ば (Hiragana): ___ 、かいます。(Nếu rẻ thì tôi mua)", ["やすければ"], "Tính từ đuôi い bỏ い thêm ければ: やすい → やすければ.", hint="5 chữ Hiragana kết thúc bằng ければ"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u5-l2-conditionals-tara-nara",
                    "Bài 3.2: Điều kiện Linh hoạt (〜たら), Điều kiện Ngữ cảnh (〜なら) & Bảng So sánh 4 Loại",
                    "grammar",
                    "Sử dụng thành thạo 〜たら (đa năng nhất: giả định, sau khi xảy ra, nhờ vả) và 〜なら (dựa trên thông tin người nghe vừa nói để khuyên/đề xuất).",
                    {
                        "introduction": (
                            "Hai điều kiện 「〜たら」 và 「〜なら」 xuất hiện dày đặc nhất trong hội thoại đời thường. "
                            "Biết cách phân biệt cả 4 dạng と・ば・たら・なら giúp bạn không còn đoán mò khi chọn đáp án JLPT N4."
                        ),
                        "learning_objectives": [
                            "Chia nhanh 「〜たら」 bằng cách lấy Thể た + ら (行った→行ったら, 安かった→安かったら, 暇だった→暇だったら).",
                            "Dùng 「〜たら」 cho cả điều kiện giả định, mốc thời điểm tương lai ('khi nào xong thì...') và đi thoải mái với ください・ましょう・たい ở vế sau.",
                            "Dùng 「[N / Thể thông thường] なら」 để tiếp nhận chủ đề người đối thoại vừa nhắc rồi đưa lời khuyên hoặc gợi ý sát ngữ cảnh.",
                        ],
                        "vocabulary": [
                            j_vocab("もし", "もし", "", "adverb", "giả sử / nếu như (hay đi với 〜たら)", "もし あめが ふったら、うちに います。", "Nếu trời mưa thì tôi sẽ ở nhà."),
                            j_vocab("着いたら", "ついたら", "", "expression", "khi nào đến nơi thì", "えきに ついたら、れんらくして ください。", "Khi nào đến ga thì hãy liên lạc nhé."),
                            j_vocab("温泉", "おんせん", "", "noun", "suối nước nóng", "おんせんへ いく なら、はこねが おすすめ です。", "Nếu đi suối nước nóng thì tôi gợi ý Hakone."),
                            j_vocab("おすすめ", "おすすめ", "", "noun", "gợi ý / đề xuất hay", "おすすめの レストランを おしえて ください。", "Hãy chỉ cho tôi nhà hàng ngon bạn gợi ý nhé."),
                            j_vocab("カメラ屋", "カメラや", "", "noun", "cửa hàng máy ảnh", "カメラを かう なら、えきの まえの みせが やすい です。", "Nếu định mua máy ảnh thì cửa hàng trước ga rẻ lắm."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Bảng Tổng hợp So sánh 4 Câu Điều kiện N4 (と · ば · たら · なら)",
                                "① と: tất yếu/máy móc (cấm ください) | ② ば: giả định chung | ③ たら: đa năng (sau khi/nếu + dùng được ください/ましょう) | ④ なら: tiếp lời chủ đề người nghe + tư vấn",
                                "Lưu ý thứ tự thời gian cực đắt giá giữa 「〜たら」 và 「〜なら」: 「日本へ 行ったら、カメラを 買います」 (Sang Nhật XONG RỒI mới mua máy ảnh tại Nhật), khác với 「日本へ 行く なら、行く 前に カメラを 買った ほうが いいです」 (Nếu định đi Nhật thì TRƯỚC KHI đi hãy mua máy ảnh).",
                                [
                                    "じゅうにじに なったら、ひるごはんを たべましょう。(Đến 12 giờ thì chúng ta cùng ăn trưa nhé.)",
                                    "A: すしを たべたい です。 B: すし なら、えきの ちかくに おいしい みせが あります よ。",
                                    "もし いちおくえん あったら、せかいを りょこうしたい です。(Nếu có 100 triệu yên tôi muốn đi du lịch vòng quanh thế giới.)",
                                ],
                                [
                                    "Lỗi thường gặp: dùng 「〜たら」 khi hành động ở vế sau diễn ra TRƯỚC hành động ở vế đầu → Đúng: phải dùng 「〜なら」.",
                                    "Lỗi thường gặp: thêm だ trước なら (ひまだ なら) → Đúng: danh từ và tính từ な nối trực tiếp với なら (ひま なら, にほん なら).",
                                ],
                            )
                        ],
                        "summary": [
                            "Khi phân vân trong giao tiếp đời thường (đặc biệt khi vế sau có ください, ましょう, たい), 「〜たら」 là lựa chọn an toàn nhất.",
                            "「〜なら」 dùng để bắt chủ đề từ người đối thoại và đưa ra lời khuyên/thông tin phù hợp.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc đối chiếu cặp thời gian: 日本へ 行ったら (sau khi tới Nhật) vs 日本へ 行く なら (nếu có dự định đi Nhật).",
                                "Luyện 3 lượt hội thoại tư vấn dùng 「〜なら、〜が おすすめ です」.",
                            ],
                            "Mẹo thi N4: Thấy vế sau có ください/ましょう + mốc sự kiện sắp xảy ra (đến ga, ăn xong) → chọn ngay 「〜たら」.",
                            "Viết 4 câu — mỗi câu dùng đúng một trong 4 dạng と, ば, たら, なら.",
                            ["Không viết 「ひまだ なら」 (đúng: ひま なら).", "Dùng たら (không dùng と) trước ください."],
                            "Hoàn thiện bộ tứ câu điều kiện sau と・ば ở Bài 3.1.",
                            "Bài 3.3 học 15 chữ Kanji N4 Nhóm 4 về Học tập và Tư duy.",
                        ),
                    },
                    [
                        j_mcq("Chọn câu ĐÚNG ngữ pháp: 'Khi nào đến nhà ga thì hãy gọi điện cho tôi nhé':", ["えきに ついたら、でんわして ください。", "えきに つくと、でんわして ください。", "えきに つく なら、でんわして ください。", "えきに つかれば、でんわして ください。"], "えきに ついたら、でんわして ください。", "Hành động vế sau là yêu cầu (ください) xảy ra sau mốc đến ga → dùng 「〜たら」."),
                        j_mcq("Bạn A nói: 「おいしい ラーメンを たべたい です」. Bạn B gợi ý quán ăn. Chọn câu mở đầu tự nhiên nhất của B:", ["ラーメン なら、えきの まえの みせが おいしい です よ。", "ラーメン と、えきの まえの みせが おいしい です よ。", "ラーメン だったら ば、えきの まえの みせが おいしい です よ。", "ラーメン だ なら、えきの まえの みせが おいしい です よ。"], "ラーメン なら、えきの まえの みせが おいしい です よ。", "Bắt lại chủ đề người nghe vừa nêu để gợi ý dùng 「[Danh từ] なら」 (không thêm だ)."),
                        j_mcq("Chọn đáp án ĐÚNG cho câu cần hành động chuẩn bị TRƯỚC khi đi: 「あした 京都へ ___ 、きょうの うちに きっぷを かって おいた ほうが いいです。」", ["いく なら", "いったら", "いくと", "いけば と"], "いく なら", "Vì hành động mua vé diễn ra HÔM NAY (trước khi đi ngày mai) nên phải dùng 「いく なら」 (nếu định đi)."),
                        j_fill("Chia động từ 「終わる」 (kết thúc — thể た: おわった) sang dạng 〜たら (Hiragana): しごとが ___ 、のみに いきましょう。", ["おわったら"], "Thể た (おわった) + ら = おわったら (sau khi kết thúc thì).", hint="5 chữ Hiragana kết thúc bằng たら"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u5-l3-kanji-thinking-study",
                    "Bài 3.3: Kanji N4 Nhóm 4 — Học tập & Tư duy (考・思・知・覚・忘・習・勉・強・試・験・質・問・答・意・味)",
                    "vocabulary",
                    "Nhận diện và đọc chính xác 15 chữ Kanji N4 cốt lõi về suy nghĩ, ghi nhớ, học tập, thi cử và hỏi đáp.",
                    {
                        "introduction": (
                            "15 chữ Kanji này là 'bộ công cụ học thuật' không thể thiếu khi đọc đề bài, hướng dẫn học tập "
                            "và chia sẻ suy nghĩ bằng tiếng Nhật: 考える, 思う, 覚える, 忘れる, 勉強, 試験, 質問, 答え, 意味."
                        ),
                        "learning_objectives": [
                            "Đọc chính xác nhóm tư duy – trí nhớ: 考・思・知・覚・忘 (考える, 思う, 知る, 覚える, 忘れる).",
                            "Đọc chính xác nhóm học tập – thi cử: 習・勉・強・試・験 (習う, 練習, 勉強, 試験).",
                            "Đọc chính xác nhóm hỏi đáp – ngữ nghĩa: 質・問・答・意・味 (質問, 問題, 答える, 意味).",
                        ],
                        "kanji_list": [
                            j_kanji("考・思・知", "suy nghĩ / nghĩ rằng / biết", "コウ・シ・チ", "かんが(える)・おも(う)・し(る)", ["考える (かんがえる)", "思う (おもう)", "知る (しる)", "知識 (ちしき)"], "Phân biệt: 思う (cảm nghĩ/cho rằng) vs 考える (suy tính/cân nhắc kỹ)."),
                            j_kanji("覚・忘", "ghi nhớ / quên", "カク・ボウ", "おぼ(える)・わす(れる)", ["覚える (おぼえる)", "忘れる (わすれる)", "忘れ物 (わすれもの: đồ bỏ quên)"], "忘 gồm 亡(mất) trên 心(tâm) → rơi khỏi tâm trí là quên."),
                            j_kanji("習・勉・強", "học-luyện / nỗ lực / mạnh mẽ", "シュウ・ベン・キョウ", "なら(う)・つよ(い)", ["習う (ならう)", "練習 (れんしゅう)", "勉強 (べんきょう)", "強い (つよい)"], "Chú ý 強 vừa dùng trong 勉強 vừa là tính từ 強い (mạnh)."),
                            j_kanji("試・験", "thử nghiệm / kiểm tra", "シ・ケン", "ため(す)", ["試験 (しけん: kỳ thi)", "試合 (しあい: trận đấu)", "経験 (けいけん: kinh nghiệm)"], "試験 (しけん) xuất hiện trong hầu hết văn bản trường học."),
                            j_kanji("質・問・答", "chất-hỏi / vấn / đáp", "シツ・モン・トウ", "と(う)・こた(える)", ["質問 (しつもん: câu hỏi)", "問題 (もんだい: vấn đề/câu hỏi đề thi)", "答え (こたえ: đáp án)"], "Bộ ba không thể thiếu trong lớp học và phòng thi."),
                            j_kanji("意・味", "ý nghĩ / mùi vị", "イ・ミ", "あじ", ["意味 (いみ: ý nghĩa)", "意見 (いけん: ý kiến)", "味 (あじ: hương vị)"], "意 + 味 = 意味 (いみ — ý nghĩa của từ/câu)."),
                        ],
                        "vocabulary": [
                            j_vocab("考える", "かんがえる", "", "verb", "suy nghĩ / cân nhắc", "しょうらいの ことを よく かんがえます。", "Tôi suy nghĩ kỹ về tương lai."),
                            j_vocab("覚える", "おぼえる", "", "verb", "nhớ / học thuộc", "まいにち かんじを ごこ おぼえます。", "Mỗi ngày tôi nhớ 5 chữ Kanji."),
                            j_vocab("試験", "しけん", "", "noun", "kỳ thi", "らいげつ にほんごの しけんが あります。", "Tháng sau có kỳ thi tiếng Nhật."),
                            j_vocab("質問", "しつもん", "", "noun", "câu hỏi (để hỏi người khác)", "わからない ことが あったら、しつもんして ください。", "Nếu có điều chưa hiểu xin hãy đặt câu hỏi."),
                            j_vocab("答え", "こたえ", "", "noun", "câu trả lời / đáp án", "ただしい こたえを えらんで ください。", "Xin hãy chọn đáp án đúng."),
                            j_vocab("意味", "いみ", "", "noun", "ý nghĩa", "この ことばの いみを おしえて ください。", "Xin hãy chỉ cho tôi nghĩa của từ này."),
                        ],
                        "summary": [
                            "Cộng dồn Kanji N4 đến Bài 3.3: 42 + 15 = 57 chữ Kanji N4 cốt lõi.",
                            "Phân biệt 質問 (đặt câu hỏi hỏi ai đó) với 問題 (câu hỏi trong đề thi / vấn đề cần giải quyết).",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc to cặp 覚える (おぼえる — nhớ) và 忘れる (わすれる — quên); 質問 (しつもん) và 答え (こたえ).",
                                "Tập đọc nhanh chỉ dẫn bài thi bằng Kanji: 問題を読んで、正しい答えを選んでください。",
                            ],
                            "Phân biệt sắc thái: 思う (nhận định/cảm giác cá nhân) vs 考える (suy luận/lập kế hoạch có cân nhắc).",
                            "Che cột Kana và đọc 6 từ ghép: 試験, 質問, 意味, 意見, 練習, 忘れ物.",
                            ["Không đọc nhầm 意味 thành いあじ (đúng: いみ).", "Phân biệt 習う (ならう — học từ ai đó) với 練習 (れんしゅう — luyện tập)."],
                            "Tiếp nối 42 chữ Kanji N4 Nhóm 1–3.",
                            "Bài 3.4 luyện nghe hướng dẫn sử dụng máy móc và tư vấn lộ trình dùng 4 điều kiện.",
                        ),
                    },
                    [
                        j_mcq("Cặp từ Kanji 「質問」 và 「意味」 có cách đọc và nghĩa lần lượt là:", ["しつもん (câu hỏi) và いみ (ý nghĩa)", "もんだい (vấn đề) và あじ (hương vị)", "しけん (kỳ thi) và いけん (ý kiến)", "こたえ (đáp án) và けいけん (kinh nghiệm)"], "しつもん (câu hỏi) và いみ (ý nghĩa)", "質問 = しつもん (câu hỏi đặt ra cho người khác); 意味 = いみ (ý nghĩa)."),
                        j_mcq("Cặp động từ trái nghĩa 「覚える」 và 「忘れる」 đọc lần lượt là gì?", ["おぼえる và わすれる", "かんがえる và おもう", "ならう và しる", "こたえる và ためす"], "おぼえる và わすれる", "覚える (おぼえる — ghi nhớ) đối nghĩa với 忘れる (わすれる — quên)."),
                        j_match("Nối từ Kanji N4 Nhóm 4 với cách đọc Kana chính xác:", {"試験": "しけん", "意見": "いけん", "答え": "こたえ", "強い": "つよい"}, "試験=しけん, 意見=いけん, 答え=こたえ, 強い=つよい."),
                        j_fill("Viết cách đọc Hiragana của từ 「忘れ物」 (đồ bỏ quên):", ["わすれもの"], "忘れる(わすれ) + 物(もの) = わすれもの.", hint="5 chữ Hiragana bắt đầu bằng わす"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u5-l4-directions-advice-listening",
                    "Bài 3.4: Nghe hiểu Hướng dẫn Thao tác Máy móc & Tư vấn Chọn Lộ trình",
                    "listening",
                    "Nghe hiểu hướng dẫn sử dụng máy bán vé/máy giặt tự động (〜と) và lời tư vấn chọn điểm du lịch (〜なら / 〜たら).",
                    {
                        "introduction": (
                            "Khi đến Nhật du lịch hay sinh sống, bạn sẽ thường xuyên nghe hướng dẫn thao tác máy tự động và "
                            "hỏi xin gợi ý địa điểm từ người bản địa. Bài nghe này kết hợp cả 4 loại điều kiện trong ngữ cảnh thực."
                        ),
                        "learning_objectives": [
                            "Nghe theo đúng trình tự thao tác trên máy tự động dùng 「〜と」 và 「〜たら」.",
                            "Nghe nắm bắt gợi ý phù hợp điều kiện cá nhân qua cấu trúc 「〜なら」 và 「〜ば」.",
                            "Nói được câu hướng dẫn 2 bước và câu tư vấn điểm đến bằng điều kiện chuẩn.",
                        ],
                        "vocabulary": [
                            j_vocab("券売機", "けんばいき", "", "noun", "máy bán vé tự động", "えきの けんばいきは とても つかいやすい です。", "Máy bán vé tự động ở nhà ga rất dễ dùng."),
                            j_vocab("画面", "がめん", "", "noun", "màn hình", "がめんを タッチすると、えいごに かわります。", "Chạm vào màn hình là đổi sang tiếng Anh."),
                            j_vocab("領収書", "りょうしゅうしょ", "", "noun", "hóa đơn / biên lai", "りょうしゅうしょが ひつようなら、この ボタンを おして ください。", "Nếu cần hóa đơn hãy bấm nút này."),
                            j_vocab("紅葉", "こうよう", "", "noun", "lá đỏ mùa thu (cách đọc khác もみじ)", "こうようを みる なら、じゅういちがつが いいです。", "Nếu ngắm lá đỏ thì tháng 11 là đẹp nhất."),
                        ],
                        "listening": j_listening(
                            [
                                "【かいわ 1：けんばいきの つかいかた】",
                                "えきいん：まず おかねを いれて、いきさきの ボタンを おして ください。おすと、きっぷと おつりが でて きます。もし りょうしゅうしょが ひつようなら、したの みどりの ボタンを おして ください。",
                                "【かいわ 2：りょこうの そうだん】",
                                "みん：あきに ともだちと りょこうしたい のですが、どこが いいですか。",
                                "さとう：しずかに おんせんに はいりたい なら、はこねが おすすめ です。でも、ふるい おてらや こうようを みたい なら、きょうとが いいですよ。しんかんせんで いけば、にじかんはん で つきます。",
                                "みん：きょうと いいですね！じゅういちがつに なったら、いって みます。",
                            ],
                            [
                                "[Hội thoại 1: Cách dùng máy bán vé] Nhân viên: Trước hết cho tiền vào rồi bấm nút điểm đến. Hễ bấm thì vé và tiền thừa sẽ ra. Nếu bạn cần hóa đơn thì hãy bấm nút màu xanh lá bên dưới.",
                                "[Hội thoại 2: Tư vấn du lịch] Minh: Mùa thu tôi muốn đi du lịch cùng bạn, đi đâu thì hay ạ? Sato: Nếu muốn tắm suối nước nóng yên tĩnh thì gợi ý Hakone. Nhưng nếu muốn ngắm chùa cổ và lá đỏ thì Kyoto rất tuyệt. Nếu đi bằng Shinkansen thì chỉ mất 2 tiếng rưỡi là tới. Minh: Kyoto nghe hay quá! Khi nào đến tháng 11 tôi sẽ thử đi.",
                            ],
                            "Chú ý sự phối hợp chuẩn mực: 押すと (kết quả máy tự ra vé) · 必要なら (tùy nhu cầu người dùng) · 行けば (điều kiện phương tiện) · なったら (mốc thời gian tương lai).",
                            ["おすと、きっぷが でて きます", "ひつようなら、みどりの ボタン", "しんかんせんで いけば"],
                        ),
                        "speaking": j_speaking(
                            "Tư vấn cho một người bạn muốn du lịch Việt Nam (nếu thích biển gợi ý Đà Nẵng, nếu thích ẩm thực truyền thống gợi ý Hà Nội) bằng 〜なら.",
                            "ベトナムへ りょこうする なら、うみが すき なら ダナンが おすすめ です。でも、ふるい まちや おいしい りょうりを たのしみたい なら、ハノイが いいですよ。",
                            [
                                "Đọc dứt khoát không thêm だ trước なら: すき なら (không đọc すきだ なら).",
                                "Giữ nhịp rõ trường âm trong りょうしゅうしょ và しんかんせん.",
                            ],
                        ),
                        "summary": [
                            "Chỉ trong 2 đoạn thoại ngắn đã hội tụ đủ cả 4 loại điều kiện と・ば・たら・なら đúng chức năng bản ngữ.",
                        ],
                        **j_pedagogy(
                            [
                                "Nghe Hội thoại 1 và ghi đúng chức năng của nút màu xanh lá bên dưới.",
                                "Nghe Hội thoại 2 và lập bảng so sánh 2 gợi ý của Sato (Hakone vs Kyoto).",
                            ],
                            "Tư duy chọn điều kiện nhanh: Cơ chế máy → と; Nhu cầu khách → なら; Phương tiện → ば; Mốc tháng 11 → たら.",
                            "Tập giải thích cách dùng máy bán nước hoặc ứng dụng đặt xe bằng 2 câu có 〜と và 〜たら.",
                            ["Bắt đúng nút xanh lá (みどりのボタン) dùng để lấy hóa đơn (領収書).", "Nhận ra Minh chọn Kyoto và dự định đi vào tháng 11."],
                            "Thực hành nghe toàn bộ 4 câu điều kiện Unit 3.1.",
                            "Bài 3.5 đọc cẩm nang hướng dẫn và viết lời khuyên theo tình huống giả định.",
                        ),
                    },
                    [
                        j_mcq("Trong Hội thoại 1, khi nào hành khách cần bấm nút màu xanh lá (みどりのボタン)?", ["Khi cần lấy hóa đơn (領収書)", "Khi muốn nhận lại tiền thừa", "Khi muốn đổi màn hình sang tiếng Anh", "Khi máy bị hỏng không ra vé"], "Khi cần lấy hóa đơn (領収書)", "Nhân viên nói rõ: 「もし りょうしゅうしょが ひつようなら、したの みどりの ボタンを おして ください」.", ex_type="listening_comprehension"),
                        j_mcq("Trong Hội thoại 2, vì sao anh Sato gợi ý Hakone và Kyoto cho hai nhu cầu khác nhau?", ["Hakone hợp tắm suối nước nóng yên tĩnh; Kyoto hợp ngắm chùa cổ và lá đỏ", "Hakone gần hơn nên đi bộ được; Kyoto chỉ đẹp vào mùa đông", "Hakone có nhiều chùa cổ; Kyoto nổi tiếng tắm biển", "Cả hai nơi đều mất 5 tiếng đi tàu thường"], "Hakone hợp tắm suối nước nóng yên tĩnh; Kyoto hợp ngắm chùa cổ và lá đỏ", "Sato phân tách rõ: 「おんせんに はいりたい なら、はこね… ふるい おてらや こうようを みたい なら、きょうと」.", ex_type="listening_comprehension"),
                        j_tf("Đúng hay Sai: Theo anh Sato, nếu đi Kyoto bằng tàu Shinkansen thì mất khoảng 2 tiếng rưỡi.", True, "Đúng. Sato nói: 「しんかんせんで いけば、にじかんはん で つきます」."),
                        j_fill("Điền từ chỉ 'tiền thừa / tiền thối' từ Hội thoại 1 (Hiragana):", ["おつり"], "おつり là tiền thừa trả lại khi mua hàng hoặc dùng máy bán tự động.", hint="3 chữ Hiragana bắt đầu bằng お"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u5-l5-guide-reading-writing",
                    "Bài 3.5: Đọc Cẩm nang Hướng dẫn & Viết Lời khuyên Giả định (Unit 3.1 Tổng hợp)",
                    "reading",
                    "Đọc hiểu cẩm nang hướng dẫn ứng phó tình huống khi mới sang Nhật và viết đoạn tư vấn 6 câu dùng đủ 4 mẫu điều kiện.",
                    {
                        "introduction": (
                            "Cẩm nang dành cho sinh viên quốc tế tại Nhật là dạng văn bản sử dụng nhiều cấu trúc điều kiện nhất "
                            "để chỉ dẫn rõ: 'Nếu gặp tình huống X thì nên làm Y'."
                        ),
                        "learning_objectives": [
                            "Đọc hiểu văn bản hướng dẫn dạng gạch đầu dòng dùng と, ば, たら, なら.",
                            "Trích xuất chính xác bước xử lý cho từng tình huống giả định (làm mất đồ, bị ốm, phân loại rác).",
                            "Viết đoạn cẩm nang 5–6 câu đưa lời khuyên cho người mới học tiếng Nhật hoặc mới đi du lịch.",
                        ],
                        "vocabulary": [
                            j_vocab("交番", "こうばん", "", "noun", "đồn cảnh sát khu vực", "さいふを おとしたら、ちかくの こうばんへ いって ください。", "Nếu làm rơi ví hãy đến đồn cảnh sát gần nhất."),
                            j_vocab("ゴミを分ける", "ごみをわける", "", "expression", "phân loại rác", "にほんでは ごみを こまかく わけなければ なりません。", "Ở Nhật phải phân loại rác chi tiết."),
                            j_vocab("困る", "こまる", "", "verb", "gặp khó khăn / lúng túng", "こまった ことが あったら、いつでも きいて ください。", "Nếu có chuyện gì khó khăn cứ hỏi bất cứ lúc nào."),
                            j_vocab("相談する", "そうだんする", "", "verb", "trao đổi / xin tư vấn", "せんせいに そうだんすれば、あんしん です。", "Nếu trao đổi với thầy cô thì sẽ yên tâm."),
                        ],
                        "reading": j_reading(
                            "【日本 生活 スタート ガイド】\n"
                            "① 忘れ物 を したら：電車 や バス に かばん を 忘れたら、すぐ 駅員さん に 伝えて ください。道 で さいふ を 落としたら、近く の 交番（こうばん）へ 行けば 大丈夫 です。\n"
                            "② ごみ の 出し方：ごみ は 決まった 曜日 の 朝 に 出します。正しく 分けない と、持って 行って くれません。\n"
                            "③ 病気 に なったら：熱 が 出たり、体 が 痛かったり したら、無理 を しないで 病院 へ 行って ください。安い 薬 を 買いたい なら、薬局 の 人 に 相談する と いいです。",
                            "[Cẩm nang bắt đầu cuộc sống ở Nhật] ① Nếu bỏ quên đồ: Quên cặp trên tàu/xe buýt hãy báo ngay nhân viên nhà ga. Rơi ví ngoài đường chỉ cần đến đồn cảnh sát khu vực gần nhất là ổn. ② Cách đổ rác: Đổ rác vào buổi sáng đúng thứ quy định. Nếu không phân loại đúng thì xe rác sẽ không thu gom giúp đâu. ③ Nếu bị ốm: Khi sốt hoặc đau người đừng cố quá sức mà hãy đi bệnh viện. Nếu muốn mua thuốc giá hợp lý thì nên hỏi tư vấn nhân viên hiệu thuốc.",
                            title="Cẩm nang Unit 3.1: 日本 生活 スタート ガイド",
                            reading_questions=[
                                "Chỉ ra cả 4 điều kiện (したら, 行けば, 分けないと, 買いたいなら) và giải thích vì sao mỗi câu dùng dạng đó.",
                                "Phân biệt nơi cần đến khi quên đồ trên tàu so với khi rơi ví ngoài đường.",
                            ],
                        ),
                        "writing": j_writing(
                            "Viết đoạn cẩm nang ngắn 5–6 câu tư vấn cho người bạn mới bắt đầu học tiếng Nhật (dùng ít nhất 3 trong 4 dạng điều kiện と・ば・たら・なら).",
                            "にほんごを はじめる なら、まず ひらがなと カタカナを おぼえて ください。まいにち すこし ずつ れんしゅうすれば、かならず よめる ように なります。わからない ことばが あったら、じしょで しらべたり せんせいに しつもんしたり して ください。こえに だして よむと、はつおんも じょうずに なります。",
                            [
                                "Sử dụng chính xác tối thiểu 3 dạng điều kiện (と, ば, たら, なら) đúng chức năng.",
                                "Không đặt câu mệnh lệnh ở vế sau của 「〜と」.",
                                "Mạch tư vấn rõ ràng, thực tế và tự nhiên.",
                            ],
                            word_count_target="120-180 ký tự tiếng Nhật",
                        ),
                        "summary": [
                            "Bạn đã hoàn thành Unit 3.1 với hệ thống 4 câu điều kiện (と・ば・たら・なら) và 57 Kanji N4.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc cẩm nang 日本 生活 スタート ガイド và đối chiếu 3 tình huống xử lý.",
                                "Hoàn thiện bài viết cẩm nang học tiếng Nhật 5–6 câu rồi kiểm tra lỗi ください sau と.",
                            ],
                            "Tóm tắt nhanh 3 tình huống: Quên trên tàu → 駅員さん; Rơi ngoài đường → 交番; Phân loại rác sai → không thu gom.",
                            "Đọc to đoạn cẩm nang bạn viết và tự kiểm tra các dạng chia thể điều kiện.",
                            ["Phân biệt đúng nơi báo mất trên tàu (駅員) và ngoài đường (交番).", "Hiểu chính xác hậu quả khi không phân loại rác đúng (持って行ってくれません)."],
                            "Khép lại Unit 3.1 Hệ thống 4 Câu điều kiện.",
                            "Unit 3.2 học Nguyên nhân (ので), Tương phản (のに), Mục đích (ために/ように) và Lời khuyên – Suy đoán.",
                        ),
                    },
                    [
                        j_mcq("Theo cẩm nang, nếu làm rơi ví tiền ở ngoài đường bạn nên làm gì?", ["Đến đồn cảnh sát khu vực (交番) gần nhất", "Chờ ở trạm xe buýt đến tối", "Gửi email cho nhân viên hiệu thuốc", "Báo cho nhân viên thu gom rác"], "Đến đồn cảnh sát khu vực (交番) gần nhất", "Mục ① nêu rõ: 「道 で さいふ を 落としたら、近く の 交番 へ 行けば 大丈夫 です」.", ex_type="reading_comprehension"),
                        j_mcq("Điều gì sẽ xảy ra nếu bạn không phân loại rác đúng quy định (正しく 分けないと)?", ["Xe rác sẽ không thu gom giúp", "Bạn sẽ được phát túi rác mới miễn phí", "Phải mang rác đến đồn cảnh sát", "Chỉ cần đổ lại vào buổi tối"], "Xe rác sẽ không thu gom giúp", "Mục ② viết: 「正しく 分けない と、持って 行って くれません」.", ex_type="reading_comprehension"),
                        j_order("Sắp xếp thành câu 'Nếu có điều gì khó khăn cứ hỏi tôi bất cứ lúc nào':", ["こまった", "ことが", "あったら、", "いつでも", "きいて ください。"], "Trật tự chuẩn: Mệnh đề điều kiện (こまった ことが あったら) + いつでも + Yêu cầu."),
                        j_fill("Điền từ nghĩa là 'đồn cảnh sát khu vực' xuất hiện trong cẩm nang (Hiragana):", ["こうばん"], "交番 (こうばん) là chốt/đồn cảnh sát khu dân cư rất phổ biến ở Nhật Bản.", hint="4 chữ Hiragana bắt đầu bằng こう"),
                    ],
                ),
            ],
            "unit_assessment": [
                j_mcq("[Đánh giá Unit 3.1 N4] Chọn câu ĐÚNG hoàn toàn về 4 dạng điều kiện:", ["はるに なると、あたたかく なります。あたたかく なったら、はなみに いきましょう。", "はるに なったら、あたたかく なります。あたたかく なると、はなみに いきましょう。", "はるに なる なら、あたたかく なります。あたたかく なると、はなみに いきましょう。", "はるに なると、はなみに いきましょう。あたたかく なれば、さくらが さきます。"], "はるに なると、あたたかく なります。あたたかく なったら、はなみに いきましょう。", "Quy luật mùa dùng 「と」; rủ rê (いきましょう) ở vế sau bắt buộc dùng 「たら」."),
                j_mcq("[Đánh giá Unit 3.1 N4] Chọn dạng chia 「〜ば」 ĐÚNG cho 「来る」 (đến) và 「する」 (làm):", ["くれば và すれば", "きれば và しれば", "これば và すれば", "くれば và しれば"], "くれば và すれば", "Nhóm 3 chia thể ば: 来る→くれば, する→すれば."),
                j_fill("[Đánh giá Unit 3.1 N4] Điền 2 chữ Hiragana hoàn thành lời gợi ý: にほんの ほんを かう ___ 、おおきい ほんやが いいです。", ["なら"], "Đưa gợi ý dựa trên ý định/chủ đề 'nếu định mua sách Nhật' dùng 「Vる なら」.", hint="2 chữ Hiragana bắt đầu bằng な"),
            ],
        },
        # =====================================================================
        # UNIT 3.2: REASON/CONTRAST, ADVICE/OBLIGATION & KANJI GROUP 5 (5 LESSONS)
        # =====================================================================
        {
            "title": "Unit 3.2: Nguyên nhân – Tương phản (ので・のに・ために), Lời khuyên & Kanji Công việc",
            "description": "Phân biệt ので/から, tương phản のに, mục đích ために/ように, khuyên ほうがいい, suy đoán はずだ và Kanji N4 Nhóm 5.",
            "lessons": [
                j_lesson(
                    "ja-n4-u6-l1-reason-contrast-node-noni",
                    "Bài 3.6: Nguyên nhân Khách quan (〜ので), Tương phản Bất ngờ (〜のに) & Mục đích (〜ために / 〜ように)",
                    "grammar",
                    "Diễn đạt lý do mềm mại lịch sự bằng 〜ので, thể hiện sự bất ngờ/tiếc nuối bằng 〜のに và phân biệt rạch ròi ために với ように.",
                    {
                        "introduction": (
                            "Từ N5 bạn đã quen với 「〜から」 (vì...) và 「〜が」 (nhưng...). Sang N4, bạn nâng cấp độ tinh tế trong diễn đạt "
                            "với 「〜ので」 (lý do khách quan, cực lịch sự khi xin phép/xin lỗi), 「〜のに」 (mặc dù... vậy mà lại — mang cảm xúc bất ngờ/tiếc nuối) "
                            "và cặp mục đích 「〜ために」 vs 「〜ように」."
                        ),
                        "learning_objectives": [
                            "Nối chuẩn Thể thông thường + 「ので」 và 「のに」 (đặc biệt nhớ: Danh từ và Tính từ な thêm 「な」 trước ので・のに: 雨なので, 静かなのに).",
                            "Phân biệt sắc thái 「〜のに」 (trái kỳ vọng, có cảm xúc tiếc/ngạc nhiên) với 「〜が / 〜けれど」 (đối lập trung tính).",
                            "Phân biệt cặp mục đích hay ra thi nhất ở N4: 「[Động từ ý chí] ために」 (để chủ động làm) vs 「[Động từ khả năng/phi ý chí/phủ định] ように」 (để đạt trạng thái).",
                        ],
                        "vocabulary": [
                            j_vocab("用事", "ようじ", "", "noun", "việc bận / công chuyện", "ようじが ある ので、さきに しつれいします。", "Vì có việc bận nên tôi xin phép về trước."),
                            j_vocab("渋滞", "じゅうたい", "", "noun", "tắc đường", "みちが じゅうたいしていた ので、おくれました。", "Vì đường bị tắc nên tôi đến muộn."),
                            j_vocab("せっかく", "せっかく", "", "adverb", "cất công / mất công (hay đi với のに)", "せっかく つくった のに、だれも たべませんでした。", "Mất công nấu vậy mà chẳng ai ăn."),
                            j_vocab("貯金する", "ちょきんする", "", "verb", "tiết kiệm tiền", "りゅうがくする ために、ちょきんしています。", "Để đi du học tôi đang tiết kiệm tiền."),
                            j_vocab("間に合う", "まにあう", "", "verb", "kịp giờ", "でんしゃに まにあう ように、はやく でました。", "Để kịp chuyến tàu tôi đã ra khỏi nhà sớm."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Nguyên nhân (〜ので) · Tương phản (〜のに) · Mục đích (〜ために vs 〜ように)",
                                "V/い-adj + ので/のに · な-adj/N + な + ので/のに | V(ý chí)る / Nの + ために ≠ V(khả năng/không ý chí/ない) + ように",
                                "Khi xin phép hay xin lỗi cấp trên, dùng 「〜ので」 mềm mỏng và lịch sự hơn 「〜から」 (vì nhấn vào nguyên nhân khách quan, không áp đặt). Với cặp mục đích: trước 「ために」 là động từ có ý chí chủ động (留学するために, 家を買うために) và hai vế cùng chủ ngữ; còn trước 「ように」 là động từ thể khả năng (話せるように), phủ định (忘れないように) hoặc không mang ý chí kiểm soát (間に合うように, 聞こえるように).",
                                [
                                    "きょうは あめ な ので、しあいは ちゅうし です。(Vì hôm nay trời mưa nên trận đấu bị hủy.)",
                                    "やくそくした のに、かれは きませんでした。(Đã hẹn rồi vậy mà anh ấy lại không đến.)",
                                    "わすれない ように、ノートに メモして おきます。(Để không quên, tôi ghi chú sẵn vào vở.)",
                                ],
                                [
                                    "Lỗi thường gặp: thiếu 「な」 sau danh từ/tính từ な trước ので・のに (あめ ので) → Đúng: あめ な ので / ひま な のに.",
                                    "Lỗi thường gặp: dùng 「ために」 với động từ phủ định/khả năng (わすれない ために) → Đúng: わすれない ように.",
                                ],
                            )
                        ],
                        "summary": [
                            "Danh từ & Tính từ な BẮT BUỘC thêm 「な」 trước ので và のに (病気なので, 便利なのに).",
                            "Mục đích có ý chí chủ động → ために (留学するために); Mục đích phủ định/khả năng/trạng thái → ように (忘れないように, 話せるように).",
                        ],
                        **j_pedagogy(
                            [
                                "Luyện biến đổi 4 cụm sau để gắn ので và のに: 雨だ, 静かだ, 忙しい, 遅れた.",
                                "Phân loại 4 cụm mục đích về đúng cột ために hay ように: 日本へ行く, 漢字が読める, 遅れない, 家族.",
                            ],
                            "So sánh trực diện: 買う ために 貯金する (ý chí mua → ために) vs 買える ように 貯金する (khả năng mua được → ように).",
                            "Viết 3 câu: 1 câu xin về sớm dùng ので, 1 câu tiếc nuối dùng のに, và 1 câu mục đích học tập dùng ように.",
                            ["Không quên 「な」 sau Danh từ/Tính từ な trước ので・のに.", "Không ghép Vない với ために (luôn dùng Vない ように)."],
                            "Chuyển từ Câu điều kiện Unit 3.1 sang Nguyên nhân – Tương phản – Mục đích Unit 3.2.",
                            "Bài 3.7 học Lời khuyên (ほうがいい), Nghĩa vụ và Suy đoán logic (はずだ).",
                        ),
                    },
                    [
                        j_mcq("Chọn câu ĐÚNG ngữ pháp dùng 「〜ので」 với danh từ 「病気 (bệnh)」:", ["びょうき なので、きょうは やすみます。", "びょうき ので、きょうは やすみます。", "びょうきだ ので、きょうは やすみます。", "びょうき の ので、きょうは やすみます。"], "びょうき なので、きょうは やすみます。", "Danh từ và tính từ な phải thêm 「な」 trước ので và のに (病気なので)."),
                        j_mcq("Chọn đáp án ĐÚNG cho cặp mục đích: 「わすれない ___ メモします。」 và 「にほんへ りゅうがくする ___ ちょきんしています。」", ["ように và ために", "ために và ように", "ので và のに", "ように và ように"], "ように và ために", "Phủ định 「わすれない」 dùng 「ように」; hành động ý chí chủ động 「りゅうがくする」 cùng chủ ngữ dùng 「ために」."),
                        j_mcq("Câu nào thể hiện đúng sắc thái bất ngờ / tiếc nuối trái với kỳ vọng?", ["たくさん べんきょうした のに、テストが できませんでした。", "たくさん べんきょうした ので、テストが できませんでした。", "たくさん べんきょうする ために、テストが できませんでした。", "たくさん べんきょうする ように、テストが できませんでした。"], "たくさん べんきょうした のに、テストが できませんでした。", "「〜のに」 diễn tả kết quả trái ngược hoàn toàn với kỳ vọng kèm cảm giác tiếc nuối/ngạc nhiên."),
                        j_fill("Điền 3 chữ Hiragana nối đúng cho câu mục đích: うしろの ひとにも きこえる ___ 、おおきい こえで はなします。", ["ように"], "聞こえる là động từ khả năng/phi ý chí nên diễn đạt mục đích bằng 「ように」.", hint="3 chữ Hiragana bắt đầu bằng よ"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u6-l2-advice-obligation",
                    "Bài 3.7: Lời khuyên (〜ほうがいい), Nghĩa vụ & Suy đoán Có căn cứ (〜はずだ)",
                    "grammar",
                    "Đưa ra lời khuyên tự nhiên đúng dạng động từ (Vた / Vない ほうがいい) và diễn đạt suy đoán chắc chắn dựa trên cơ sở logic bằng 〜はずだ.",
                    {
                        "introduction": (
                            "Hai cấu trúc 「〜ほうがいい」 và 「〜はずだ」 cực kỳ phổ biến trong cả giao tiếp hàng ngày lẫn bài đọc N4. "
                            "Chú ý bẫy kinh điển: khuyên NÊN làm gì dùng Thể た (行った ほうがいい), còn khuyên KHÔNG NÊN làm gì dùng Thể ない (行かない ほうがいい)!"
                        ),
                        "learning_objectives": [
                            "Dùng chuẩn 「Vた ほうがいい」 (nên làm) và 「Vない ほうがいい」 (không nên làm) cho lời khuyên thân thiện hoặc y tế.",
                            "Dùng 「[Thể thông thường] はずです」 (chắc hẳn là... — có cơ sở rõ ràng) và 「〜はずが ありません」 (không thể nào có chuyện...).",
                            "Phân biệt sắc thái nhẹ – mạnh giữa 〜ほうがいい (khuyên), 〜なければなりません (bắt buộc) và 〜べきだ (nên theo đạo lý/trách nhiệm — giới thiệu mở rộng).",
                        ],
                        "vocabulary": [
                            j_vocab("無理", "むり", "", "na-adjective", "quá sức / vô lý", "つかれている ときは むりを しない ほうが いいです。", "Khi mệt không nên cố quá sức."),
                            j_vocab("予約確認", "よやくかくにん", "", "noun", "xác nhận đặt chỗ", "きのう よやくした ので、へやは ある はず です。", "Vì hôm qua đã đặt rồi nên chắc chắn có phòng."),
                            j_vocab("届くはず", "とどくはず", "", "expression", "chắc hẳn sẽ giao tới", "あしたまでには とどく はず です。", "Chậm nhất ngày mai chắc hẳn sẽ giao tới."),
                            j_vocab("間違い", "まちがい", "", "noun", "lỗi sai / sự nhầm lẫn", "よく かくにんした ので、まちがいは ない はず です。", "Vì đã kiểm tra kỹ rồi nên chắc không có lỗi sai đâu."),
                            j_vocab("見直す", "みなおす", "", "verb", "xem lại / rà soát lại", "だす まえに もう いちど みなおした ほうが いいです。", "Trước khi nộp nên xem lại một lần nữa."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Lời khuyên (Vた/Vない ほうがいい) & Suy đoán logic (〜はずだ / 〜はずがない)",
                                "Vた ほうが いいです (nên) | Vない ほうが いいです (không nên) | V/い-adj + はずだ · な-adj + なはずだ · N + のはずだ",
                                "Với 「〜ほうがいい」, tuyệt đối lưu ý dùng Thể た cho lời khuyên khẳng định (はやく ねた ほうがいい — nên ngủ sớm) dù sự việc chưa xảy ra! Với 「〜はずだ」, người nói đưa ra kết luận hợp lý dựa trên bằng chứng/lịch trình đã biết (ví dụ: đã gửi thư chuyển phát nhanh 3 ngày trước → hôm nay chắc hẳn đã tới nơi). Phủ định mạnh 'không đời nào có chuyện...' là 「〜はずが ありません」.",
                                [
                                    "ねつが ある なら、はやく びょういんへ いった ほうが いいです よ。(Nếu bị sốt thì nên đi bệnh viện sớm nhé.)",
                                    "さとうさんは きょう やすみ の はず です。(Anh Sato hôm nay chắc chắn nghỉ làm — vì tôi xem lịch rồi.)",
                                    "かれは じゅうねん にほんに すんでいた から、にほんごが はなせない はずが ありません。(Anh ấy sống ở Nhật 10 năm rồi nên không thể nào không nói được tiếng Nhật.)",
                                ],
                                [
                                    "Lỗi thường gặp: khuyên khẳng định dùng Vる thay vì Vた (はやく ねる ほうが いい) → Đúng: はやく ねた ほうが いい (dùng Thể た tự nhiên nhất trong đề thi N4).",
                                    "Lỗi thường gặp: thiếu 「の」 sau danh từ trước はず (やすみ はず) → Đúng: やすみ の はず です.",
                                ],
                            )
                        ],
                        "summary": [
                            "Khuyên nên làm: Vた ほうがいい; Khuyên không nên làm: Vない ほうがいい.",
                            "Suy đoán có bằng chứng: V/い-adj + はずだ, な-adj + なはずだ, N + のはずだ; 'Không thể nào': 〜はずがない.",
                        ],
                        **j_pedagogy(
                            [
                                "Đặt 2 lời khuyên cho bạn bị mất ngủ (1 câu Vた ほうがいい, 1 câu Vない ほうがいい).",
                                "Nối đúng 3 loại từ với はずです: 来る, 静か, 休み.",
                            ],
                            "Bảng nối はずだ: 来る はずだ (động từ) · 近い はずだ (い-adj) · 静か な はずだ (な-adj) · 休み の はずだ (danh từ).",
                            "Viết 2 câu suy đoán hợp lý về lịch trình hôm nay bằng 「〜ので、〜はずです」.",
                            ["Dùng Thể た (không dùng Vる) cho lời khuyên khẳng định Vた ほうがいい.", "Nhớ thêm の sau danh từ và な sau tính từ な trước はずだ."],
                            "Mở rộng trên nền Nguyên nhân ので của Bài 3.6.",
                            "Bài 3.8 học 14 chữ Kanji N4 Nhóm 5 về Công việc và Công trình công cộng.",
                        ),
                    },
                    [
                        j_mcq("Chọn lời khuyên chuẩn xác nhất cho bạn bị đau bụng: 'Không nên ăn đồ lạnh, nên uống nước ấm':", ["つめたい ものを たべない ほうが いいです。あたたかい おちゃを のんだ ほうが いいです。", "つめたい ものを たべなかった ほうが いいです。あたたかい おちゃを のむ ほうが いいです。", "つめたい ものを たべない はず です。あたたかい おちゃを のんで ほうが いいです。", "つめたい ものを たべる ほうが いいです。あたたかい おちゃを のまない ほうが いいです。"], "つめたい ものを たべない ほうが いいです。あたたかい おちゃを のんだ ほうが いいです。", "Khuyên không nên: Vない ほうがいい; Khuyên nên làm: Vた ほうがいい (のんだ ほうがいい)."),
                        j_mcq("Chọn câu dùng 「〜はずだ」 ĐÚNG ngữ pháp với danh từ 「休み (ngày nghỉ)」:", ["きょうは どようび なので、ぎんこうは やすみ の はず です。", "きょうは どようび なので、ぎんこうは やすみ はず です。", "きょうは どようび なので、ぎんこうは やすみ な はず です。", "きょうは どようび なので、ぎんこうは やすみだ はず です。"], "きょうは どようび なので、ぎんこうは やすみ の はず です。", "Danh từ nối với はず bằng trợ từ 「の」: 休み の はず です."),
                        j_mcq("Câu 「かれは まいにち れんしゅうしている から、しけんに ごうかくできない はずが ありません」 mang nghĩa gì?", ["Không thể nào có chuyện anh ấy không đỗ kỳ thi", "Anh ấy không nên đăng ký dự thi kỳ này đâu", "Anh ấy chắc chắn sẽ bị trượt kỳ thi năm nay", "Anh ấy đã lỡ quên nộp hồ sơ dự thi mất rồi"], "Không thể nào có chuyện anh ấy không đỗ kỳ thi", "「〜はずが ありません」 nghĩa là 'không đời nào có chuyện...'; kết hợp với ごうかくできない tạo phủ định kép → chắc chắn đỗ."),
                        j_fill("Điền dạng đúng của động từ 「寝る」 (ngủ) vào lời khuyên (Hiragana): つかれている なら、はやく ___ ほうが いいです。", ["ねた"], "Lời khuyên khẳng định dùng Thể た + ほうがいい: 寝る → ねた.", hint="2 chữ Hiragana, thể た của 寝る"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u6-l3-kanji-work-public",
                    "Bài 3.8: Kanji N4 Nhóm 5 — Công việc & Đời sống Công cộng (銀・図・館・公・園・堂・建・屋・室・場・計・画・予・約)",
                    "vocabulary",
                    "Nhận diện và đọc đúng 14 chữ Kanji N4 chỉ địa điểm công cộng, kiến trúc, kế hoạch và đặt hẹn.",
                    {
                        "introduction": (
                            "14 chữ Kanji Nhóm 5 giúp bạn đọc trôi chảy tên hầu hết các tòa nhà công cộng tại Nhật (銀行, 図書館, 美術館, "
                            "公園, 食堂, 教室, 会議室) cũng như cụm từ lập kế hoạch cực phổ biến (計画, 予定, 予約)."
                        ),
                        "learning_objectives": [
                            "Đọc chính xác 10 chữ Kanji địa điểm – kiến trúc: 銀・図・館・公・園・堂・建・屋・室・場.",
                            "Đọc chính xác 4 chữ Kanji kế hoạch – đặt lịch: 計・画・予・約 (計画, 映画, 予定, 予約, 約束).",
                            "Nhận biết nhanh hậu tố cửa hàng 「〜屋 (や)」 (本屋, 花屋, パン屋) và hậu tố phòng 「〜室 (しつ)」.",
                        ],
                        "kanji_list": [
                            j_kanji("銀・図・館", "ngân hàng / bản vẽ-sách / tòa nhà lớn", "ギン・ト/ズ・カン", "はか(る)", ["銀行 (ぎんこう)", "図書館 (としょかん)", "地図 (ちず: bản đồ)", "美術館 (びじゅつかん)"], "Chú ý 図 đọc と trong 図書館 và ず trong 地図."),
                            j_kanji("公・園・堂", "công cộng / vườn / hội đường", "コウ・エン・ドウ", "おおやけ・その", ["公園 (こうえん)", "動物園 (どうぶつえん: sở thú)", "食堂 (しょくどう: nhà ăn)"], "Bộ ba địa điểm quen thuộc trong thành phố."),
                            j_kanji("建・屋・室・場", "xây dựng / tiệm-nhà / phòng / khu vực", "ケン・オク・シツ・ジョウ", "た(てる)・や・ば", ["建物 (たてもの: tòa nhà)", "本屋 (ほんや: hiệu sách)", "会議室 (かいぎしつ)", "駐車場 (ちゅうしゃじょう: bãi đỗ xe)"], "屋 đứng sau danh từ chỉ cửa tiệm (本屋, 花屋); 室 chỉ căn phòng."),
                            j_kanji("計・画", "tính toán / bức vẽ-kế hoạch", "ケイ・カク/ガ", "はか(る)", ["計画 (けいかく: kế hoạch)", "時計 (とけい: đồng hồ)", "映画 (えいが: phim ảnh)"], "画 đọc かく trong 計画 và が trong 映画."),
                            j_kanji("予・約", "dự trước / ước hẹn", "ヨ・ヤク", "", ["予定 (よてい: lịch trình dự kiến)", "予約 (よやく: đặt chỗ trước)", "約束 (やくそく: lời hứa)", "天気予報 (てんきよほう: dự báo thời tiết)"], "Nhóm từ ghép với 予・約 xuất hiện liên tục ở N4."),
                        ],
                        "vocabulary": [
                            j_vocab("地図", "ちず", "", "noun", "bản đồ", "ちずを みて、みちを かくにんします。", "Tôi xem bản đồ để xác nhận đường đi."),
                            j_vocab("建物", "たてもの", "", "noun", "tòa nhà / công trình", "えきの まえに あたらしい たてものが たちました。", "Trước nhà ga mới xây một tòa nhà mới."),
                            j_vocab("本屋", "ほんや", "", "noun", "hiệu sách", "ほんやで にほんごの じしょを かいました。", "Tôi đã mua từ điển tiếng Nhật ở hiệu sách."),
                            j_vocab("計画", "けいかく", "", "noun", "kế hoạch", "なつやすみの けいかくを たてています。", "Tôi đang lập kế hoạch kỳ nghỉ hè."),
                            j_vocab("予定", "よてい", "", "noun", "dự kiến / lịch trình", "らいしゅうの よていを おしえて ください。", "Hãy cho tôi biết lịch trình tuần sau nhé."),
                            j_vocab("天気予報", "てんきよほう", "", "noun", "dự báo thời tiết", "てんきよほうに よると、あしたは あめ です。", "Theo dự báo thời tiết thì ngày mai trời mưa."),
                        ],
                        "summary": [
                            "Cộng dồn Kanji N4 đến Bài 3.8: 57 + 14 = 71 chữ Kanji N4 cốt lõi.",
                            "Ghi nhớ 4 từ ghép cực phổ biến của 予・約: 予定 (lịch dự kiến), 予約 (đặt trước), 約束 (cuộc hẹn), 天気予報 (dự báo thời tiết).",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc phân biệt 2 âm đọc của chữ 図 (図書館 としょかん vs 地図 ちず) và chữ 画 (計画 けいかく vs 映画 えいが).",
                                "Tạo 4 tên cửa tiệm dùng hậu tố 〜屋 (や): 本屋, 花屋, パン屋, 肉屋.",
                            ],
                            "So sánh nhanh: 予定 (lịch dự kiến đã định) · 予約 (đặt chỗ nhà hàng/khách sạn) · 約束 (hẹn với bạn bè / lời hứa).",
                            "Che cột Kana và đọc 6 từ ghép: 建物, 地図, 計画, 予定, 予約, 天気予報.",
                            ["Không đọc nhầm 地図 thành ちと (đúng: ちず).", "Không đọc nhầm 計画 thành けいが (đúng: けいかく)."],
                            "Tiếp nối 57 chữ Kanji N4 Nhóm 1–4.",
                            "Bài 3.9 luyện nghe giải thích lý do đến muộn và xử lý sự cố công sở dùng ので・のに・はずだ.",
                        ),
                    },
                    [
                        j_mcq("Cách đọc ĐÚNG của hai cặp từ 「地図・図書館」 và 「計画・映画」 là gì?", ["ちず・としょかん và けいかく・えいが", "ちと・ずしょかん và けいが・えいかく", "ちず・ずしょかん và けいかく・えいかく", "ちと・としょかん và けいが・えいが"], "ちず・としょかん và けいかく・えいが", "図 đọc ず (地図) và と (図書館); 画 đọc かく (計画) và が (映画)."),
                        j_mcq("Cặp từ Kanji 「予定」 và 「予約」 có nghĩa lần lượt là gì?", ["lịch trình dự kiến và đặt chỗ trước", "dự báo thời tiết và cuộc hẹn bạn bè", "kế hoạch dài hạn và bản đồ", "hiệu sách và tòa nhà"], "lịch trình dự kiến và đặt chỗ trước", "予定 (よてい) = lịch dự kiến; 予約 (よやく) = đặt trước bàn/phòng/vé."),
                        j_match("Nối từ Kanji N4 Nhóm 5 với cách đọc Kana chính xác:", {"建物": "たてもの", "本屋": "ほんや", "天気予報": "てんきよほう", "駐車場": "ちゅうしゃじょう"}, "建物=たてもの, 本屋=ほんや, 天気予報=てんきよほう, 駐車場=ちゅうしゃじょう."),
                        j_fill("Viết cách đọc Hiragana của từ 「計画」 (kế hoạch):", ["けいかく"], "計(けい) + 画(かく) = けいかく.", hint="4 chữ Hiragana bắt đầu bằng けい"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u6-l4-workplace-reason-listening",
                    "Bài 3.9: Nghe hiểu Giải thích Lý do, Sự cố Công việc & Thống nhất Phương án",
                    "listening",
                    "Nghe hiểu hội thoại tại công ty/nhóm dự án khi xảy ra trục trặc lịch họp; phân biệt nguyên nhân (ので), sự trái kỳ vọng (のに) và kết luận (はずだ / ほうがいい).",
                    {
                        "introduction": (
                            "Trong môi trường làm việc Nhật Bản, khi có sự cố chậm tiến độ hoặc thay đổi lịch họp, "
                            "cách báo cáo lịch sự luôn dùng 「〜ので」 để trình bày nguyên nhân khách quan và 「〜ほうがいい」 để đề xuất phương án."
                        ),
                        "learning_objectives": [
                            "Nghe hiểu lý do khách quan khiến đồng nghiệp đến trễ hoặc tài liệu chưa tới.",
                            "Nhận diện sự bất ngờ qua 「〜のに」 và kiểm chứng giả định qua 「〜はずだ」.",
                            "Luyện phản xạ báo cáo sự cố ngắn gọn và đề xuất phương án thay thế lịch sự.",
                        ],
                        "vocabulary": [
                            j_vocab("資料", "しりょう", "", "noun", "tài liệu", "かいぎの しりょうを コピーします。", "Tôi photo tài liệu cuộc họp."),
                            j_vocab("始める", "はじめる", "", "verb", "bắt đầu (tha động từ)", "じゅうじはん から かいぎを はじめましょう。", "Chúng ta bắt đầu cuộc họp từ 10 giờ rưỡi nhé."),
                            j_vocab("間に合わせる", "まにあわせる", "", "verb", "làm kịp giờ", "なんとか かいぎに まにあわせます。", "Tôi sẽ cố gắng xoay xở cho kịp cuộc họp."),
                            j_vocab("メールを送る", "メールをおくる", "", "expression", "gửi email", "きのう メールを おくった はず です。", "Hôm qua tôi chắc chắn đã gửi email rồi."),
                        ],
                        "listening": j_listening(
                            [
                                "やまだ：あれ？たなかさんは まだ です か。もう じゅうじ な のに。",
                                "みん：さっき たなかさんから れんらくが ありました。じこで でんしゃが とまっている ので、にじゅっぷん ぐらい おくれる そうです。",
                                "やまだ：そうですか。しりょうは もう みんなに くばりました か。",
                                "みん：はい、きのう メールで おくった ので、みんな もっている はず です。でも、ねんの ため まいすうを かくにんした ほうが いいですか。",
                                "やまだ：そうですね。たなかさんが つく までに、コピーを じゅんびして おいた ほうが いいですね。かいぎは じゅうじはん から はじめましょう。",
                            ],
                            [
                                "Yamada: Ủa? Anh Tanaka vẫn chưa tới à? Đã 10 giờ rồi mà.",
                                "Minh: Lúc nãy anh Tanaka có liên lạc. Vì tàu điện bị dừng do sự cố nên nghe nói anh ấy sẽ muộn khoảng 20 phút.",
                                "Yamada: Vậy à. Tài liệu đã phát cho mọi người hết chưa?",
                                "Minh: Vâng, vì hôm qua tôi đã gửi qua email nên chắc hẳn mọi người đều có rồi. Nhưng để chắc ăn tôi có nên kiểm tra lại số bản không ạ?",
                                "Yamada: Đúng đấy. Trước khi anh Tanaka đến, mình nên chuẩn bị sẵn bản in thì hơn. Cuộc họp mình bắt đầu lúc 10 giờ rưỡi nhé.",
                            ],
                            "Tóm tắt 3 câu hỏi cốt lõi trong lúc nghe: (1) Vì sao Tanaka muộn? (2) Tài liệu đã gửi bằng cách nào? (3) Cuộc họp dời sang mấy giờ?",
                            ["もう じゅうじ な のに", "でんしゃが とまっている ので", "もっている はず です", "じゅんびして おいた ほうが いい"],
                        ),
                        "speaking": j_speaking(
                            "Đóng vai Minh báo cáo nhanh với chị Yamada lý do anh Tanaka đến muộn và đề xuất chuẩn bị sẵn bản photo tài liệu.",
                            "やまださん、たなかさんは でんしゃが とまっている ので、にじゅっぷん ぐらい おくれる そうです。たなかさんが つく までに、しりょうを コピーして おいた ほうが いいですか。",
                            [
                                "Chú ý nối 「な のに」 sau danh từ/giờ giấc: じゅうじ な のに.",
                                "Đọc mềm mại cụm 「ねんの ため」 (để cho chắc chắn / phòng hờ).",
                            ],
                        ),
                        "summary": [
                            "Cụm công sở cực hữu ích: 「念のため (ねんのため)」 = để cho chắc chắn / phòng hờ.",
                            "Khi báo tin nghe từ người khác, kết hợp 「〜そうです」 (nghe nói là...) mà bạn sẽ học sâu hơn ở Chương 4.",
                        ],
                        **j_pedagogy(
                            [
                                "Nghe đoạn thoại 2 lần và trả lời: Nguyên nhân Tanaka muộn, giờ họp mới, việc Minh cần làm trước khi Tanaka tới.",
                                "Luyện đọc đuổi vai Minh với ngữ điệu báo cáo rõ ràng, lịch sự.",
                            ],
                            "Phân tích sắc thái: 「もう じゅうじ な のに」 (Đã 10 giờ rồi thế mà vẫn chưa thấy đâu — biểu lộ ngạc nhiên/sốt ruột nhẹ).",
                            "Tự đặt 2 câu báo cáo sự cố giao hàng chậm bằng 「〜ので」 và đề xuất phương án bằng 「〜たほうがいい」.",
                            ["Bắt đúng giờ họp mới là 10 giờ rưỡi (じゅうじはん).", "Phân biệt lý do tàu dừng (じこ — sự cố) chứ không phải Tanaka ngủ quên."],
                            "Luyện nghe toàn bộ ngữ pháp Unit 3.2.",
                            "Bài 3.10 đọc – viết đoạn văn trình bày nguyên nhân, kết quả và quan điểm cá nhân để tổng kết Chương 3 N4.",
                        ),
                    },
                    [
                        j_mcq("Trong hội thoại, vì sao anh Tanaka đến muộn khoảng 20 phút?", ["Vì tàu điện bị dừng do sự cố", "Vì anh ấy quên mang tài liệu họp", "Vì anh ấy ghi nhầm giờ họp thành 10 giờ rưỡi", "Vì tắc đường khi đi ô tô"], "Vì tàu điện bị dừng do sự cố", "Minh báo cáo: 「じこで でんしゃが とまっている ので、にじゅっぷん ぐらい おくれる そうです」.", ex_type="listening_comprehension"),
                        j_mcq("Chị Yamada và Minh quyết định bắt đầu cuộc họp lúc mấy giờ?", ["10 giờ rưỡi (じゅうじはん)", "10 giờ đúng (じゅうじ)", "11 giờ (じゅういちじ)", "Hủy cuộc họp sang ngày mai"], "10 giờ rưỡi (じゅうじはん)", "Yamada chốt ở câu cuối: 「かいぎは じゅうじはん から はじめましょう」.", ex_type="listening_comprehension"),
                        j_tf("Đúng hay Sai: Minh chưa gửi tài liệu cuộc họp cho mọi người vào ngày hôm qua.", False, "Sai. Minh nói: 「きのう メールで おくった ので、みんな もっている はず です」."),
                        j_fill("Điền từ nghĩa là 'tài liệu' xuất hiện trong hội thoại (Hiragana):", ["しりょう"], "資料 (しりょう) là tài liệu dùng trong họp hành, học tập.", hint="4 chữ Hiragana bắt đầu bằng し"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u6-l5-opinion-reading-writing",
                    "Bài 3.10: Đọc & Viết Đoạn văn Nguyên nhân – Kết quả & Quan điểm (Tổng kết Chương 3 N4)",
                    "reading",
                    "Đọc hiểu bài viết nêu ý kiến ~220 ký tự về việc học ngoại ngữ hằng ngày và viết đoạn văn 6–7 câu trình bày quan điểm kèm lý do – lời khuyên.",
                    {
                        "introduction": (
                            "Khác với bài đọc kể chuyện đơn thuần, văn nghị luận ngắn trình độ N4 đòi hỏi bạn nhận diện rõ "
                            "luận điểm chính của tác giả, lý do (ので), tương phản (のに) và kết luận/lời khuyên (ほうがいい / はずだ)."
                        ),
                        "learning_objectives": [
                            "Đọc hiểu bài viết nêu quan điểm có cấu trúc 3 phần: Hiện tượng → Vấn đề tương phản (のに) → Giải pháp/Lời khuyên (ために・ように・ほうがいい).",
                            "Nhận diện đúng quan điểm của tác giả (không nhầm với ý kiến đối lập được nhắc mở đầu).",
                            "Viết đoạn văn 6–7 câu trình bày quan điểm của bạn về một thói quen học tập hoặc cuộc sống.",
                        ],
                        "vocabulary": [
                            j_vocab("意見", "いけん", "", "noun", "ý kiến / quan điểm", "わたしの いけんを せつめいします。", "Tôi xin giải thích ý kiến của mình."),
                            j_vocab("効果", "こうか", "", "noun", "hiệu quả", "まいにち みじかく べんきょうする ほうが こうかが あります。", "Học ngắn mỗi ngày sẽ có hiệu quả hơn."),
                            j_vocab("復習", "ふくしゅう", "", "noun", "ôn tập lại bài cũ", "わすれない ように、よる ふくしゅうします。", "Để không quên, buổi tối tôi ôn tập lại."),
                            j_vocab("結局", "けっきょく", "", "adverb", "rốt cuộc / cuối cùng thì", "けっきょく、まいにち つづける ことが いちばん です。", "Rốt cuộc thì kiên trì mỗi ngày vẫn là tốt nhất."),
                        ],
                        "reading": j_reading(
                            "日本語 の 試験 に 合格する ため に、週末 だけ 五時間 勉強する 人 が います。\n"
                            "でも、わたしは 週末 に まとめ て 勉強する より、毎日 二十分 ずつ 勉強した ほう が いい と 思います。\n"
                            "一週間 に 一回 だけ だ と、せっかく 覚えた 漢字 や 単語 な のに、次 の 週末 に は ほとんど 忘れて しまう から です。\n"
                            "忘れない よう に する ため に、朝 は 新しい 言葉 を 読んで、夜 は 少し 復習する と 効果 が 高い はず です。\n"
                            "忙しく て 時間 が ない とき でも、電車 に 乗って いる 十分間 で 確認 できます。\n"
                            "毎日 少し ずつ 続けれ ば、きっと 自信 が つく でしょう。",
                            "Để đỗ kỳ thi tiếng Nhật, có người chỉ học dồn 5 tiếng vào cuối tuần. Nhưng tôi nghĩ thay vì học dồn vào cuối tuần, mỗi ngày học 20 phút một sẽ tốt hơn. Lý do là nếu chỉ học một lần mỗi tuần, dù là Kanji và từ vựng đã cất công ghi nhớ nhưng đến cuối tuần sau hầu như sẽ quên mất hết. Để không bị quên, buổi sáng đọc từ mới và buổi tối ôn lại một chút thì chắc hẳn hiệu quả sẽ cao. Ngay cả khi bận không có thời gian, ta vẫn có thể xem lại trong 10 phút đi tàu điện. Nếu kiên trì mỗi ngày một chút, chắc chắn bạn sẽ có thêm tự tin.",
                            title="Bài đọc Chương 3 N4: 毎日 少し ずつ 勉強する 効果",
                            reading_questions=[
                                "Xác định quan điểm trung tâm của tác giả (tìm câu có 「でも、わたしは…と 思います」).",
                                "Tìm lý do tác giả không ủng hộ việc chỉ học dồn vào cuối tuần.",
                            ],
                        ),
                        "writing": j_writing(
                            "Viết đoạn văn 6–7 câu nêu quan điểm của bạn về một chủ đề quen thuộc (ví dụ: nên ngủ sớm thay vì thức khuya học, hoặc nên đọc to thay vì chỉ đọc thầm), dùng ít nhất 3 mẫu Chương 3 (ので, のに, ために/ように, ほうがいい, はずだ).",
                            "しけんの まえに、よる おそくまで べんきょうする ひとが おおい です。でも、わたしは はやく ねた ほうが いいと おもいます。ねむい まま べんきょうして も、せっかく よんだ のに ぜんぜん おぼえられない から です。あたまが すっきりする ように、しちじかん ぐらい ねる ほうが こうかが たかい はず です。ですから、けいかくを たてて まいにち すこし ずつ ふくしゅうした ほうが いいです。",
                            [
                                "Nêu rõ quan điểm bản thân và lý do thuyết phục.",
                                "Dùng chính xác tối thiểu 3 cấu trúc Chương 3 (ので/のに, ために/ように, ほうがいい, はずだ).",
                                "Đúng chính tả Kana và Kanji N4 đã tích lũy.",
                            ],
                            word_count_target="130-200 ký tự tiếng Nhật",
                        ),
                        "summary": [
                            "Bạn đã hoàn thành toàn bộ Chương 3 N4: 4 Câu điều kiện (と・ば・たら・なら), Nguyên nhân – Tương phản – Mục đích, Lời khuyên – Suy đoán và 71 Kanji N4.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc bài 毎日 少し ずつ 勉強する 効果 và gạch dưới từ nối lập luận: でも → からです → ように → すれば.",
                                "Viết đoạn nêu quan điểm 6–7 câu theo đúng khung 3 bước trên.",
                            ],
                            "Mẹo đọc hiểu N4: Câu đi sau từ chuyển ý 「でも / しかし」 kèm 「わたしは〜と思います」 thường chứa thẳng đáp án câu hỏi 'Tác giả muốn nói điều gì nhất?'.",
                            "Đọc to đoạn văn quan điểm của bạn và kiểm tra lại mọi điểm nối のに, ように, ほうがいい.",
                            ["Hiểu đúng tác giả khuyên học 20 phút mỗi ngày thay vì học dồn 5 tiếng cuối tuần.", "Nắm chính xác mẹo tận dụng 10 phút đi tàu điện (電車に乗っている十分間)."],
                            "Khép lại toàn bộ Chương 3 JLPT N4.",
                            "Chương 4 học Động từ Cho – Nhận (あげる・もらう・くれる), Thể Ý chí/Dự định và Tường thuật – Suy đoán.",
                        ),
                    },
                    [
                        j_mcq("Theo tác giả bài đọc, cách học nào hiệu quả hơn cho kỳ thi tiếng Nhật?", ["Mỗi ngày học đều đặn 20 phút kết hợp ôn tập ngắn", "Chỉ học dồn 5 tiếng một lần vào cuối tuần", "Chỉ đọc từ mới vào buổi tối trước khi thi", "Không cần ôn tập lại từ cũ sau khi học"], "Mỗi ngày học đều đặn 20 phút kết hợp ôn tập ngắn", "Tác giả viết rõ: 「週末 に まとめて 勉強する より、毎日 二十分 ずつ 勉強した ほうが いい と 思います」.", ex_type="reading_comprehension"),
                        j_mcq("Theo bài đọc, vì sao chỉ học một lần mỗi tuần lại kém hiệu quả?", ["Dù đã nhớ Kanji và từ vựng nhưng tuần sau dễ quên hết", "Cuối tuần thư viện thường đóng cửa và thiếu chỗ ngồi", "Học năm tiếng liên tục thường không đủ thời gian viết", "Đi tàu điện vào ngày cuối tuần rất đông và khó đọc"], "Dù đã nhớ Kanji và từ vựng nhưng tuần sau dễ quên hết", "Bài đọc giải thích: 「せっかく 覚えた 漢字 や 単語 な のに、次 の 週末 に は ほとんど 忘れて しまう から です」.", ex_type="reading_comprehension"),
                        j_order("Sắp xếp thành câu 'Để không bị quên, buổi tối tôi ôn tập một chút':", ["わすれない", "ように、", "よる", "すこし", "ふくしゅうします。"], "Phủ định わすれない đi với ように để chỉ mục đích phòng tránh."),
                        j_fill("Điền từ nghĩa là 'ôn tập bài cũ' xuất hiện trong bài đọc (Hiragana):", ["ふくしゅう"], "復習 (ふくしゅう) = ôn tập; 予習 (よしゅう) = chuẩn bị bài mới trước giờ học.", hint="5 chữ Hiragana bắt đầu bằng ふく"),
                    ],
                ),
            ],
            "unit_assessment": [
                j_mcq("[Đánh giá Unit 3.2 N4] Chọn câu ĐÚNG hoàn toàn về 「〜のに」 và 「〜ので」:", ["きょうは ひま な のに、あめ な ので そとへ でられません。", "きょうは ひま のに、あめ ので そとへ でられません。", "きょうは ひまだ のに、あめだ ので そとへ でられません。", "きょうは ひま の のに、あめ の ので そとへ でられません。"], "きょうは ひま な のに、あめ な ので そとへ でられません。", "Cả tính từ な (ひま) lẫn danh từ (あめ) đều thêm 「な」 trước のに và ので."),
                j_mcq("[Đánh giá Unit 3.2 N4] Chọn cặp mục đích ĐÚNG hoàn toàn:", ["にほんごが はなせる ように れんしゅうします。／ だいがくに はいる ために べんきょうします。", "にほんごが はなせる ために れんしゅうします。／ だいがくに はいる ように べんきょうします。", "にほんごを はなす ように れんしゅうします。／ だいがくに はいれる ために べんきょうします。", "にほんごが はなせる ので れんしゅうします。／ だいがくに はいる のに べんきょうします。"], "にほんごが はなせる ように れんしゅうします。／ だいがくに はいる ために べんきょうします。", "Thể Khả năng (はなせる) dùng 「ように」; động từ ý chí (はいる) dùng 「ために」."),
                j_fill("[Đánh giá Unit 3.2 N4] Điền 2 chữ Hiragana hoàn thành suy đoán có căn cứ: きのう おくった ので、きょう とどく ___ です。", ["はず"], "Suy đoán dựa trên cơ sở logic dùng 「Vる はず です」.", hint="2 chữ Hiragana bắt đầu bằng は"),
            ],
        },
    ],
    "chapter_assessment": [
        j_mcq("[Kiểm tra Chương 3 N4] Chọn câu điều kiện phù hợp nhất khi đưa lời khuyên trước chuyến đi:", ["ふゆに ほっかいどうへ いく なら、あたたかい コートを もって いった ほうが いいです。", "ふゆに ほっかいどうへ いったら、あたたかい コートを もって いくと いいです。", "ふゆに ほっかいどうへ いくと、あたたかい コートを もって いって ください。", "ふゆに ほっかいどうへ いけば、あたたかい コートを もって いく はず ください。"], "ふゆに ほっかいどうへ いく なら、あたたかい コートを もって いった ほうが いいです。", "Hành động mang áo khoác chuẩn bị trước chuyến đi dùng 「いく なら」 kết hợp lời khuyên 「Vた ほうが いいです」."),
        j_mcq("[Kiểm tra Chương 3 N4] Chọn câu phân biệt đúng 「〜ために」 và 「〜ように」:", ["かぜを ひかない ように、うがいを します。", "かぜを ひかない ために、うがいを します。", "かぜを ひく ように、うがいを します。", "かぜを ひいた ために、うがいを します。"], "かぜを ひかない ように、うがいを します。", "Mục đích phòng tránh dạng phủ định (Vない) bắt buộc dùng 「ように」."),
        j_mcq("[Kiểm tra Chương 3 N4] Chọn cách dùng ĐÚNG cho 「〜のに」:", ["やくそくの じかん な のに、だれも きません。", "やくそくの じかん のに、だれも きません。", "やくそくの じかんだ のに、だれも きません。", "やくそくの じかん ので、だれも きません。"], "やくそくの じかん な のに、だれも きません。", "Danh từ + な + のに diễn đạt sự bất ngờ/sốt ruột trái với kỳ vọng."),
        j_fill("[Kiểm tra Chương 3 N4] Chia tính từ 「いい」 sang thể điều kiện ば (Hiragana): ___ 、いっしょに ランチを たべませんか。(Nếu tiện/được thì)", ["よければ"], "いい đổi gốc sang よ- khi chia thể ば: よければ (nếu tiện/nếu bạn thấy ổn).", hint="4 chữ Hiragana bắt đầu bằng よ"),
    ],
}
