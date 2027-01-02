"""JLPT N4 Master Curriculum — Module 4: Giving & Receiving, Volitional/Plans & Reported Speech/Uncertainty.

Structure: 1 Unit × 5 Lessons = 5 Full Master Lessons + 1 Unit Assessment + Module 4 Assessment.
Covers:
- Lesson 4.1: Giving & Receiving (あげる/もらう/くれる) & Favor expressions (～てあげる/～てもらう/～てくれる).
- Lesson 4.2: Volitional Form (意向形), Plans (～ようと思う / ～つもり / ～予定) & Decisions (～ことにする / ～ことになる).
- Lesson 4.3: Reported Speech (～と言っていました / ～と思います), Embedded Questions (～かどうか) & Uncertainty (～かもしれない / ～でしょう / ～そうです).
- Lesson 4.4: Plans, Requests & Message Relay Listening.
- Lesson 4.5: Polite Thank-You & Message Relay Email (Reading + Writing + Speaking synthesis).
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

JA_N4_MODULE_4: dict = {
    "title": "Chương 4: Cho – Nhận, Thể Ý chí – Kế hoạch & Tường thuật – Suy đoán (JLPT N4)",
    "description": (
        "Chinh phục điểm ngữ pháp đặc trưng nhất của văn hóa Nhật: hệ thống Cho – Nhận (あげる・もらう・くれる), "
        "Thể Ý chí (意向形), quyết định cá nhân/khách quan (ことにする・ことになる), tường thuật và các mức độ phỏng đoán."
    ),
    "objectives": [
        "Phân biệt rạch ròi hướng trao – nhận của あげる, もらう, くれる và các mẫu ơn huệ てあげる, てもらう, てくれる.",
        "Chia chuẩn Thể Ý chí (意向形) và phân biệt 〜ようと思う, 〜つもり, 〜予定, 〜ことにする, 〜ことになる.",
        "Tường thuật lời người khác (〜と言っていました), đặt câu hỏi lồng (〜かどうか) và phân biệt かもしれない / でしょう / そうです.",
    ],
    "units": [
        {
            "title": "Unit 4.1: Cho – Nhận (あげる・もらう・くれる), Thể Ý chí & Tường thuật – Suy đoán",
            "description": "Trọn bộ động từ trao – nhận, ý chí – quyết định, tường thuật và phỏng đoán N4.",
            "lessons": [
                j_lesson(
                    "ja-n4-u7-l1-giving-receiving",
                    "Bài 4.1: Động từ Cho – Nhận (あげる・もらう・くれる) & Ơn huệ (〜てあげる・〜てもらう・〜てくれる)",
                    "grammar",
                    "Xác định đúng chủ ngữ và hướng trao – nhận của 3 động từ あげる, もらう, くれる để diễn đạt sự giúp đỡ và lòng biết ơn chuẩn văn hóa Nhật.",
                    {
                        "introduction": (
                            "Hệ thống Cho – Nhận là 'linh hồn' của giao tiếp tiếng Nhật vì nó phản ánh góc nhìn trong – ngoài (ウチ・ソト) "
                            "và thái độ biết ơn của người nói. Chỉ cần nắm đúng quy tắc 'Ai là chủ ngữ, ai là người nhận?', bạn sẽ không bao giờ nhầm."
                        ),
                        "learning_objectives": [
                            "Phân biệt hướng di chuyển: A が B に あげる (A cho B — B không phải tôi), A が わたしに くれる (A cho tôi/gia đình tôi), わたしが A に/から もらう (Tôi nhận từ A).",
                            "Vận dụng 3 mẫu làm giúp mang ơn: 〜てあげる (làm giúp người khác — cẩn thận khi nói với cấp trên), 〜てくれる (ai đó làm giúp tôi), 〜てもらう (tôi nhờ/được ai đó làm giúp).",
                            "Nhờ vả lịch sự tự nhiên bậc N4: 「〜て くれます か」 / 「〜て もらえます か」.",
                        ],
                        "vocabulary": [
                            j_vocab("あげる", "あげる", "", "verb", "cho / tặng (người khác)", "ははの たんじょうびに はなを あげました。", "Sinh nhật mẹ tôi đã tặng hoa cho mẹ."),
                            j_vocab("もらう", "もらう", "", "verb", "nhận (từ ai: N に/から もらう)", "ともだちから すてきな プレゼントを もらいました。", "Tôi nhận được món quà tuyệt vời từ bạn."),
                            j_vocab("くれる", "くれる", "", "verb", "cho / tặng (cho tôi / người nhà tôi)", "さとうさんが にほんの おかしを くれました。", "Anh Sato đã cho tôi bánh kẹo Nhật."),
                            j_vocab("案内する", "あんないする", "", "verb", "dẫn đường / hướng dẫn tham quan", "ともだちが きょうとを あんないして くれました。", "Bạn tôi đã dẫn tôi đi tham quan Kyoto."),
                            j_vocab("直す", "なおす", "", "verb", "sửa chữa / chữa (bài văn)", "せんせいに さくぶんを なおして もらいました。", "Tôi đã được thầy chữa bài văn giúp."),
                            j_vocab("送る", "おくる", "", "verb", "tiễn / đưa (ai đó về)", "あめが ふっていた ので、えきまで くるまで おくって くれました。", "Vì trời mưa nên anh ấy đã chở tôi ra tận ga."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Quy tắc Hướng Trao – Nhận: あげる · くれる · もらう",
                                "① Tôi/Người khác → Người khác: あげる | ② Người khác → Tôi/Người nhà tôi: くれる | ③ Tôi ← Người khác: もらう (trợ từ に/から)",
                                "Quy tắc tối quan trọng của người Nhật: TUYỆT ĐỐI không dùng 「あげる」 khi người nhận là 'tôi' (Sai: ともだちが わたしに あげた → Đúng: ともだちが わたしに くれた). Tương tự, hạn chế nói thẳng 「〜てあげます」 với cấp trên hay giáo viên vì dễ tạo cảm giác bề trên; hãy đổi sang 「〜ましょうか」 (Để em làm giúp anh/cô nhé?).",
                                [
                                    "たなかさんが わたしに にほんごを おしえて くれました。(Anh Tanaka đã dạy tiếng Nhật cho tôi.)",
                                    "わたしは たなかさんに にほんごを おしえて もらいました。(Tôi đã được anh Tanaka dạy tiếng Nhật cho.)",
                                    "すみません、しゃしんを とって もらえます か。(Xin lỗi, anh/chị chụp giúp tôi bức ảnh được không ạ?)",
                                ],
                                [
                                    "Lỗi thường gặp: dùng 「あげる」 khi người khác tặng quà cho mình (あにが わたしに あげました) → Đúng: 「あにが わたしに くれました」.",
                                    "Lỗi thường gặp: nói 「せんせい、にもつを もって あげましょうか」 với giáo viên → Đúng: 「せんせい、にもつを もちましょうか」.",
                                ],
                            )
                        ],
                        "summary": [
                            "Người khác làm cho TÔI (chủ ngữ là người khác): 「〜て くれる」.",
                            "TÔI được người khác làm cho (chủ ngữ là tôi, đối tác đi với に): 「〜て もらう」.",
                            "TÔI làm cho người khác: 「〜て あげる」 (tránh dùng với cấp trên/thầy cô).",
                        ],
                        **j_pedagogy(
                            [
                                "Chuyển đổi cùng một tình huống giữa くれる và もらう: 友だちが 教えてくれた ⇔ わたしは 友だちに 教えてもらった.",
                                "Luyện 2 câu nhờ vả lịch sự bậc N4: 〜て もらえます か (Nhờ bạn... được không?).",
                            ],
                            "So sánh trực quan: [Người giúp] が [Tôi] に 〜てくれる ⇔ [Tôi] は [Người giúp] に 〜てもらう。",
                            "Viết 3 câu kể về 3 sự giúp đỡ gần đây của gia đình, bạn bè và thầy cô dùng đủ くれる và もらう.",
                            ["Không bao giờ viết 「〜が わたしに あげました」.", "Dùng trợ từ に (không dùng が) sau người giúp khi dùng もらう."],
                            "Mở đầu Chương 4 N4 — trọng tâm văn hóa ứng xử Nhật Bản.",
                            "Bài 4.2 học Thể Ý chí (意向形), dự định và quyết định (ことにする / ことになる).",
                        ),
                    },
                    [
                        j_mcq("Chọn câu ĐÚNG ngữ pháp để nói 'Anh Sato đã chỉ đường đến nhà ga cho tôi':", ["さとうさんが わたしに えきへの みちを おしえて くれました。", "さとうさんが わたしに えきへの みちを おしえて あげました。", "さとうさんが わたしに えきへの みちを おしえて もらいました。", "わたしは さとうさんに えきへの みちを おしえて くれました。"], "さとうさんが わたしに えきへの みちを おしえて くれました。", "Chủ ngữ là anh Sato (người khác), người nhận ơn là tôi → bắt buộc dùng 「〜て くれました」."),
                        j_mcq("Chuyển câu 「せんせいが わたしの さくぶんを なおして くれました」 sang chủ ngữ 「わたしは」:", ["わたしは せんせいに さくぶんを なおして もらいました。", "わたしは せんせいが さくぶんを なおして もらいました。", "わたしは せんせいに さくぶんを なおして くれました。", "わたしは せんせいに さくぶんを なおして あげました。"], "わたしは せんせいに さくぶんを なおして もらいました。", "Khi chủ ngữ là 「わたしは」, người giúp đi với trợ từ 「に」 và động từ là 「〜て もらいました」."),
                        j_mcq("Bạn muốn đề nghị xách đồ giúp giáo viên. Cách nói lịch sự phù hợp văn hóa Nhật nhất là:", ["せんせい、にもつを おもちしましょうか (hoặc もちましょうか)。", "せんせい、にもつを もって あげます。", "せんせい、にもつを もって くれます。", "せんせい、にもつを もって もらいます。"], "せんせい、にもつを おもちしましょうか (hoặc もちましょうか)。", "Không dùng 「〜てあげます」 với cấp trên hoặc giáo viên vì mang sắc thái ban ơn; dùng 「〜ましょうか」."),
                        j_fill("Điền động từ Cho – Nhận thích hợp (Hiragana, dạng quá khứ lịch sự): ともだちが たんじょうびに ほんを ___ 。(bạn tặng cho tôi)", ["くれました"], "Người khác tặng cho tôi dùng 「くれる」 → quá khứ lịch sự là 「くれました」.", hint="5 chữ Hiragana, quá khứ lịch sự của くれる"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u7-l2-volitional-plans",
                    "Bài 4.2: Thể Ý chí (意向形), Dự định (〜ようと思う・〜予定) & Quyết định (〜ことにする・〜ことになる)",
                    "grammar",
                    "Chia thành thạo Thể Ý chí và phân biệt chính xác 4 mức độ dự định/quyết định: ý nghĩ cá nhân, dự định chắc chắn, tự quyết định và quyết định khách quan.",
                    {
                        "introduction": (
                            "Tiếng Nhật phân tách rất rõ giữa việc 'tôi mới đang tính...' (〜ようと思う), 'tôi tự quyết định...' "
                            "(〜ことにする) và 'tình hình/công ty đã quyết định rằng...' (〜ことになる). "
                            "Đây là nhóm cấu trúc xuất hiện gần như trong mọi kỳ kiểm tra N4."
                        ),
                        "learning_objectives": [
                            "Chia chuẩn Thể Ý chí (意向形): Nhóm 1 (cột う→お+う: 行く→行こう), Nhóm 2 (bỏ る+よう: 食べる→食べよう), 来る→来よう (こよう), する→しよう.",
                            "Phân biệt 「V(ý chí) と 思っています」 (đang có dự định thực hiện) với 「Vる つもり」 và 「Vる / Nの 予定 (よてい) です」 (lịch trình đã lên kế hoạch).",
                            "Phân biệt rạch ròi 「Vる/Vない ことに する」 (tự mình quyết định) và 「Vる/Vない ことに なる」 (quyết định khách quan từ bên ngoài / kết cục).",
                        ],
                        "vocabulary": [
                            j_vocab("留学する", "りゅうがくする", "", "verb", "đi du học", "らいねん にほんへ りゅうがくしよう と おもっています。", "Năm sau tôi đang dự định đi du học Nhật."),
                            j_vocab("引っ越す", "ひっこす", "", "verb", "chuyển nhà", "らいげつ えきの ちかくへ ひっこす ことに なりました。", "Tháng sau tôi được/sẽ chuyển nhà đến gần ga rồi."),
                            j_vocab("出張", "しゅっちょう", "", "noun", "chuyến công tác", "らいしゅう おおさかへ しゅっちょうする よてい です。", "Tuần sau tôi có lịch đi công tác Osaka."),
                            j_vocab("決める", "きめる", "", "verb", "quyết định (tha động từ)", "まいあさ ろくじに おきる ことに しました。", "Tôi đã tự quyết định mỗi sáng dậy lúc 6 giờ."),
                            j_vocab("辞める", "やめる", "", "verb", "nghỉ việc / bỏ (thói quen)", "けんこうの ために たばこを やめる ことに しました。", "Vì sức khỏe tôi đã quyết định bỏ thuốc lá."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Thể Ý chí (意向形) & Cặp 〜ことにする (tự quyết) vs 〜ことになる (quyết định khách quan)",
                                "Nhóm 1: u→o+う · Nhóm 2: +よう · 来る→こよう · する→しよう | Vる/Vない ことにする ≠ Vる/Vない ことになる",
                                "Thể Ý chí dùng một mình là dạng thân mật của 「〜ましょう」 (行こう！ — Đi thôi!). Khi kết hợp 「V(ý chí) と 思っています」 diễn tả ý định mình đã ấp ủ từ trước. Cặp đối lập quan trọng: 「〜ことに しました」 = chính bản thân mình quyết định; 「〜ことに なりました」 = công ty, trường học, gia đình hoặc hoàn cảnh đã định ra như vậy (người Nhật cũng hay dùng ことになる để nói giảm độ trực tiếp khi báo tin vui như kết hôn hay được điều chuyển công tác).",
                                [
                                    "なつやすみに ほっかいどうへ いこう と おもっています。(Kỳ nghỉ hè tôi đang tính đi Hokkaido.)",
                                    "まいにち かんじを じゅっこ おぼえる ことに しています。(Tôi đặt quy tắc cho mình mỗi ngày học thuộc 10 chữ Kanji.)",
                                    "らいげつから 東京の ほんしゃで はたらく ことに なりました。(Từ tháng sau tôi sẽ chuyển sang làm ở trụ sở chính Tokyo theo quyết định của công ty.)",
                                ],
                                [
                                    "Lỗi thường gặp: chia Nhóm 1 đuôi む/く sai nguyên âm dài (行こ → thiếu う) → Đúng: 行こう, 飲もう, 買おう.",
                                    "Lỗi thường gặp: dùng 「〜ことに しました」 cho quy định chung của trường/công ty → Đúng: phải dùng 「〜ことに なりました」.",
                                ],
                            )
                        ],
                        "summary": [
                            "Thể Ý chí: 行く→行こう, 食べる→食べよう, 来る→こよう, する→しよう.",
                            "Tự mình quyết định: 〜ことにする; Quy định từ tổ chức/hoàn cảnh: 〜ことになる.",
                        ],
                        **j_pedagogy(
                            [
                                "Chia 6 động từ sang Thể Ý chí: 買う, 読む, 泳ぐ, 覚える, 来る, 勉強する.",
                                "Phân biệt hai câu: 日本へ 行く ことに しました (tôi tự quyết định) vs 日本へ 行く ことに なりました (được công ty cử đi / đã chốt xong).",
                            ],
                            "Bảng chia Thể Ý chí: 買う→買おう · 読む→読もう · 泳ぐ→泳ごう · 覚える→覚えよう · 来る→こよう · 勉強する→勉強しよう.",
                            "Viết 3 câu kế hoạch năm tới dùng 1 câu 〜ようと思っています, 1 câu 〜ことにしています và 1 câu 〜予定です.",
                            ["Không quên chữ う kéo dài ở Thể Ý chí Nhóm 1 (行こう, 買おう).", "Phân biệt rõ chủ thể quyết định giữa ことにする và ことになる."],
                            "Tiếp nối hệ thống Cho – Nhận Bài 4.1.",
                            "Bài 4.3 học Tường thuật lời nói, Câu hỏi lồng và các mức độ suy đoán N4.",
                        ),
                    },
                    [
                        j_mcq("Chọn dạng Thể Ý chí (意向形) ĐÚNG của bộ 3 động từ 「飲む・食べる・来る」:", ["飲もう・食べよう・来よう (こよう)", "飲よう・食べおう・来よう (きよう)", "飲もう・食べよう・来よう (きよう)", "飲まう・食べよう・来よう (こよう)"], "飲もう・食べよう・来よう (こよう)", "Nhóm 1: 飲む→飲もう; Nhóm 2: 食べる→食べよう; Nhóm 3: 来る→こよう."),
                        j_mcq("Trường đại học thông báo: 'Từ tuần sau giờ học sẽ bắt đầu lúc 9 giờ'. Câu nào dùng đúng sắc thái quyết định khách quan?", ["らいしゅうから じゅぎょうは くじに はじまる ことに なりました。", "らいしゅうから じゅぎょうは くじに はじまる ことに しました。", "らいしゅうから じゅぎょうは くじに はじめよう と おもいます。", "らいしゅうから じゅぎょうは くじに はじまって しまいました。"], "らいしゅうから じゅぎょうは くじに はじまる ことに なりました。", "Quyết định từ nhà trường/tổ chức (không phải cá nhân tự ý) dùng 「〜ことに なりました」."),
                        j_order("Sắp xếp thành câu 'Tôi đã tự quyết định mỗi ngày chạy bộ 20 phút':", ["まいにち", "にじゅっぷん", "はしる", "ことに", "しました。"], "Tự đặt quyết định cho bản thân dùng 「Vる ことに しました」."),
                        j_fill("Chia động từ 「行く」 sang Thể Ý chí (Hiragana): なつやすみに うみへ ___ と おもっています。", ["いこう"], "行く (Nhóm 1 đuôi く → こ + う) = いこう.", hint="3 chữ Hiragana kết thúc bằng こう"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u7-l3-reported-uncertainty",
                    "Bài 4.3: Tường thuật (〜と言っていました), Câu hỏi Lồng (〜かどうか) & Suy đoán (かもしれない・でしょう・そうです)",
                    "grammar",
                    "Trích dẫn/tường thuật lại lời người khác, lồng câu hỏi Yes/No vào câu phức và phân biệt 4 sắc thái phỏng đoán – nghe nói cốt lõi của N4.",
                    {
                        "introduction": (
                            "Người Nhật hiếm khi khẳng định tuyệt đối những việc mình không trực tiếp chứng kiến. "
                            "Làm chủ 「〜と言っていました」, 「〜かどうか」, 「〜かもしれない」, 「〜でしょう」 và hai nghĩa của 「〜そうです」 "
                            "giúp câu nói của bạn tự nhiên và chính xác sắc thái bậc N4."
                        ),
                        "learning_objectives": [
                            "Tường thuật lại lời người khác bằng 「[Thể thông thường] と 言っていました」 và nêu ý kiến bằng 「[Thể thông thường] と 思います」.",
                            "Tạo câu hỏi lồng Yes/No bằng 「[Thể thông thường] か どうか」 (có ... hay không) và câu hỏi có từ để hỏi bằng 「[Từ để hỏi + Thể thông thường] か」.",
                            "Phân biệt 2 cấu trúc 「〜そうです」 cực hay nhầm ở N4: ① Truyền đạt nghe nói ([Thể thông thường] そうです) vs ② Trông có vẻ ([Thân động từ/tính từ] そうです); cùng かもしれない (có lẽ 30–50%) và でしょう (chắc là 70–80%).",
                        ],
                        "vocabulary": [
                            j_vocab("〜かどうか", "かどうか", "", "grammar", "có ... hay không", "あした あめが ふる かどうか わかりません。", "Tôi không biết ngày mai trời có mưa hay không."),
                            j_vocab("〜かもしれない", "かもしれない", "", "grammar", "có lẽ / biết đâu (xác suất thấp–vừa)", "みちが こんでいる ので、おくれる かもしれません。", "Vì đường đông nên có lẽ tôi sẽ đến muộn."),
                            j_vocab("〜でしょう", "でしょう", "", "grammar", "chắc là / có lẽ (xác suất khá cao)", "あしたは はれる でしょう。", "Ngày mai chắc là trời sẽ nắng."),
                            j_vocab("おいしそう", "おいしそう", "", "na-adjective", "trông có vẻ ngon", "その ケーキは とても おいしそう です ね。", "Chiếc bánh ngọt đó trông ngon quá nhỉ."),
                            j_vocab("雨が降りそう", "あめがふりそう", "", "expression", "trông sắp mưa", "くろい くもが でて きました。あめが ふりそう です。", "Mây đen kéo đến rồi. Trông trời sắp mưa đấy."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Tường thuật (〜と言っていました) · Câu hỏi lồng (〜かどうか) · Hai nghĩa của 〜そうです",
                                "① Nghe nói: [Thể thông thường] + そうです (あめが ふる そうです) ≠ ② Trông có vẻ: [Vます / い-adj(bỏ い) / な-adj] + そうです (あめが ふりそう です)",
                                "Phân biệt thật kỹ hai dạng 「〜そうです」 bằng CÁCH CHIA từ đứng trước: (1) Nếu đứng sau Thể thông thường (降る そうです / おいしい そうです) → 'Nghe nói trời sẽ mưa / Nghe nói ngon lắm' (truyền đạt thông tin nghe được); (2) Nếu đứng sau thân từ bỏ đuôi (降り そうです / おいし そうです) → 'Trông sắp mưa / Trông có vẻ ngon' (nhìn trực tiếp bằng mắt!). Riêng いい→よさそう, ない→なさそう. Ngoài ra, trước 「かどうか」 và 「かもしれない」, danh từ và tính từ な BỎ 「だ」 (あめ かどうか, ひま かもしれない).",
                                [
                                    "たなかさんは あした やすむ と いっていました。(Anh Tanaka có nói là ngày mai anh ấy nghỉ.)",
                                    "かれが くる かどうか、まだ わかりません。(Tôi vẫn chưa biết anh ấy có đến hay không.)",
                                    "てんきよほうに よると、あしたは さむく なる そうです。(Theo dự báo thời tiết, nghe nói ngày mai trời sẽ trở lạnh.)",
                                ],
                                [
                                    "Lỗi thường gặp: nhầm 「おいしい そうです」 (nghe nói ngon) với 「おいしそう です」 (nhìn trông có vẻ ngon).",
                                    "Lỗi thường gặp: giữ 「だ」 trước かどうか hoặc かもしれない (ひまだ かどうか) → Đúng: ひま かどうか / ひま かもしれない.",
                                ],
                            )
                        ],
                        "summary": [
                            "Nghe nói: Thể thông thường + そうです (降る そうです); Trông có vẻ/Sắp: Thân từ + そうです (降りそうです, おいしそうです).",
                            "Không dùng 「だ」 sau danh từ/tính từ な trước かどうか, かもしれない và でしょう.",
                        ],
                        **j_pedagogy(
                            [
                                "So sánh 2 cặp dễ nhầm nhất đề N4: おいしいそうです (nghe kể) vs おいしそうです (nhìn thấy); 降るそうです vs 降りそうです.",
                                "Đặt 2 câu hỏi lồng: 1 câu Yes/No (〜かどうか) và 1 câu có từ để hỏi (いつ来るか).",
                            ],
                            "Mẹo phân biệt 1 giây: Có nguyên chữ い (おいしい) hoặc nguyên động từ (降る) trước そうです → 'Nghe nói'; bị cắt đuôi (おいし / 降り) → 'Trông có vẻ / Sắp xảy ra'.",
                            "Viết 3 câu: 1 câu chuyển lời nhắn (と言っていました), 1 câu không chắc chắn (かどうか), 1 câu nhận xét món ăn bằng mắt (おいしそう).",
                            ["Chia đúng ngoại lệ いい → よさそう và ない → なさそう.", "Bỏ だ sau danh từ/tính từ な trước かどうか và かもしれない."],
                            "Tiếp nối Thể Ý chí & Dự định ở Bài 4.2.",
                            "Bài 4.4 luyện nghe trao đổi kế hoạch, nhờ giúp đỡ và chuyển lời nhắn.",
                        ),
                    },
                    [
                        j_mcq("Phân biệt nghĩa của hai câu: ①「この ラーメンは おいしい そうです」 và ②「この ラーメンは おいしそう です」:", ["① Nghe nói mì này ngon · ② Nhìn mì này trông có vẻ ngon", "① Nhìn mì này trông có vẻ ngon · ② Nghe nói mì này ngon", "Cả hai đều có nghĩa là 'Tôi đã ăn mì này rồi'", "① Mì này đắt · ② Mì này rẻ"], "① Nghe nói mì này ngon · ② Nhìn mì này trông có vẻ ngon", "おいしい そうです (giữ nguyên い — Thể thông thường) = nghe nói ngon; おいしそう です (bỏ い) = nhìn trông có vẻ ngon."),
                        j_mcq("Chọn câu hỏi lồng ĐÚNG ngữ pháp 'Tôi không biết ngày mai anh ấy có rảnh không':", ["あした かれが ひま かどうか わかりません。", "あした かれが ひまだ かどうか わかりません。", "あした かれが ひまです かどうか わかりません。", "あした かれが ひまな かどうか わかりません。"], "あした かれが ひま かどうか わかりません。", "Trước 「かどうか」, tính từ な và danh từ nối trực tiếp (bỏ だ): ひま かどうか."),
                        j_mcq("Chọn dạng 'trông có vẻ tốt / ngon lành' ĐÚNG của ngoại lệ 「いい」:", ["よさそう です", "いそう です", "いいそう です", "よくそう です"], "よさそう です", "Hai ngoại lệ bắt buộc thuộc của 〜そう (trông có vẻ): いい → よさそう; ない → なさそう."),
                        j_fill("Điền 4 chữ Hiragana hoàn thành câu hỏi lồng Yes/No: テストが むずかしい ___ わかりません。", ["かどうか"], "Câu hỏi lồng dạng Có/Không dùng 「かどうか」 sau Thể thông thường.", hint="4 chữ Hiragana gồm か và どうか"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u7-l4-plans-rumors-listening",
                    "Bài 4.4: Nghe hiểu Kế hoạch Du lịch, Nhờ Giúp đỡ & Chuyển Lời nhắn",
                    "listening",
                    "Nghe hiểu hội thoại chuyển lời nhắn qua điện thoại và bàn kế hoạch nhóm, bắt đúng thông tin người thứ ba nói (〜と言っていました) và mức độ chắc chắn.",
                    {
                        "introduction": (
                            "Chuyển lời nhắn cho đồng nghiệp hoặc bạn cùng lớp là tình huống nghe kinh điển ở N4. "
                            "Bạn cần phân biệt rõ đâu là thông tin chắc chắn, đâu là điều mới chỉ phỏng đoán (かもしれない) và ai nhờ ai làm gì (てくれる/てもらう)."
                        ),
                        "learning_objectives": [
                            "Nghe nắm chính xác nội dung lời nhắn từ người thứ ba (〜と言っていました).",
                            "Phân biệt kế hoạch đã chốt (〜ことになった / 〜予定) với khả năng chưa chắc chắn (〜かもしれない / 〜かどうか).",
                            "Thực hành nói chuyển lời nhắn rõ ràng, đủ 3 ý: Ai nhắn – Nội dung gì – Việc cần làm lại.",
                        ],
                        "vocabulary": [
                            j_vocab("伝言", "でんごん", "", "noun", "lời nhắn", "たなかさんから でんごんが あります。", "Có lời nhắn từ anh Tanaka."),
                            j_vocab("出席する", "しゅっせきする", "", "verb", "tham dự / có mặt", "パーティーに しゅっせきできる かどうか まだ わかりません。", "Vẫn chưa biết có tham dự được bữa tiệc không."),
                            j_vocab("歓迎会", "かんげいかい", "", "noun", "tiệc chào đón", "しんじんの かんげいかいを ひらく ことに なりました。", "Đã quyết định tổ chức tiệc chào đón thành viên mới."),
                            j_vocab("伝えておく", "つたえておく", "", "verb", "nhắn lại sẵn giúp", "もどったら つたえて おきます。", "Khi anh ấy quay lại tôi sẽ nhắn lại sẵn giúp."),
                        ],
                        "listening": j_listening(
                            [
                                "らん：みんさん、さっき やまださんから でんわが ありました よ。",
                                "みん：あ、そうですか。なんと いっていました か。",
                                "らん：こんしゅうの きんようびに あたらしい メンバーの かんげいかいを ひらく ことに なった そうです。えきの ちかくの レストランを よやくして くれた そうです よ。",
                                "みん：ありがたい ですね！でも、きんようびは アルバイトが ある ので、さんかできる かどうか まだ わかりません。すこし おくれる かもしれません。",
                                "らん：わかりました。じゃあ、やまださんに『すこし おくれる かもしれない』と つたえて おきます ね。",
                                "みん：すみません、てつだって くれて ありがとう！",
                            ],
                            [
                                "Lan: Minh ơi, lúc nãy chị Yamada có gọi điện đấy.",
                                "Minh: À thế à. Chị ấy nói gì vậy?",
                                "Lan: Nghe nói thứ Sáu tuần này đã quyết định tổ chức tiệc chào đón thành viên mới rồi. Chị ấy còn đặt sẵn nhà hàng gần ga giúp chúng mình nữa đấy.",
                                "Minh: Quý hóa quá! Nhưng thứ Sáu tớ có ca làm thêm nên vẫn chưa biết có tham gia được không. Có lẽ sẽ đến muộn một chút.",
                                "Lan: Hiểu rồi. Vậy để tớ nhắn lại sẵn với chị Yamada là 'có lẽ sẽ đến muộn một chút' nhé.",
                                "Minh: Cảm ơn cậu đã giúp tớ nhé!",
                            ],
                            "Tách lời thoại thành 2 nửa: Tin từ Yamada (tiệc thứ Sáu + đã đặt nhà hàng giúp) và Tình trạng của Minh (có việc làm thêm → chưa chắc tham gia / có thể đến muộn).",
                            ["なんと いっていました か (chị ấy nói gì vậy?)", "よやくして くれた", "さんかできる かどうか", "つたえて おきます"],
                        ),
                        "speaking": j_speaking(
                            "Chuyển lại lời nhắn cho chị Yamada rằng Minh có ca làm thêm vào thứ Sáu nên chưa biết có tham gia được từ đầu không và có lẽ sẽ đến muộn một chút.",
                            "やまださん、みんさんから でんごんが あります。きんようびは アルバイトが ある ので、さいしょから さんかできる かどうか わからなくて、すこし おくれる かもしれない と いっていました。",
                            [
                                "Đọc rõ liên kết Thể thông thường trước と いっていました: かもしれない と いっていました.",
                                "Giữ ngữ điệu rõ ràng, tránh nói quá nhanh ở cụm アルバイトが ある ので.",
                            ],
                        ),
                        "summary": [
                            "Mẫu hỏi lại lời nhắn cực hữu ích: 「なんと 言っていました か」 (Người đó đã nói gì vậy?).",
                            "Cụm 「伝えて おきます (つたえて おきます)」 = tôi sẽ nhắn lại sẵn cho (khi họ quay về).",
                        ],
                        **j_pedagogy(
                            [
                                "Nghe đoạn thoại 2 lần và trả lời: Sự kiện diễn ra thứ mấy? Ai đã đặt nhà hàng? Vì sao Minh có thể đến muộn?",
                                "Tập nói lại toàn bộ lời nhắn của Minh cho chị Yamada.",
                            ],
                            "Phối hợp 2 cấu trúc Chương 4 trong cùng 1 câu: 「レストランを よやくして くれた そうです」 (Nghe nói chị ấy đã đặt sẵn nhà hàng giúp mình).",
                            "Viết một tin nhắn 3 câu chuyển lời cho bạn cùng lớp báo giờ họp bị lùi sang 3 giờ chiều.",
                            ["Phân biệt đúng thứ Sáu (きんようび) là ngày tổ chức tiệc.", "Nhận ra Lan chủ động giúp nhắn lại cho chị Yamada."],
                            "Luyện nghe tổng hợp toàn bộ kiến thức Bài 4.1–4.3.",
                            "Bài 4.5 đọc – viết email cảm ơn và chuyển lời nhắn lịch sự để khép lại Chương 4 N4.",
                        ),
                    },
                    [
                        j_mcq("Trong hội thoại, chị Yamada đã giúp nhóm chuẩn bị việc gì cho buổi tiệc thứ Sáu?", ["Đặt sẵn nhà hàng gần nhà ga", "Nấu sẵn món ăn ở nhà", "Mua bánh ngọt ở cửa hàng tiện lợi", "In sẵn tài liệu phát cho mọi người"], "Đặt sẵn nhà hàng gần nhà ga", "Lan kể: 「えきの ちかくの レストランを よやくして くれた そうです よ」.", ex_type="listening_comprehension"),
                        j_mcq("Vì sao Minh chưa chắc chắn có thể tham gia đúng giờ vào thứ Sáu?", ["Vì có ca làm thêm (アルバイト)", "Vì phải đi khám bệnh", "Vì có lịch công tác Osaka", "Vì tàu điện bị dừng do sự cố"], "Vì có ca làm thêm (アルバイト)", "Minh giải thích: 「きんようびは アルバイトが ある ので、さんかできる かどうか まだ わかりません」.", ex_type="listening_comprehension"),
                        j_tf("Đúng hay Sai: Bạn Lan sẽ giúp Minh nhắn lại cho chị Yamada là Minh có lẽ sẽ đến muộn một chút.", True, "Đúng. Lan nói: 「やまださんに『すこし おくれる かもしれない』と つたえて おきます ね」."),
                        j_fill("Điền từ nghĩa là 'lời nhắn' (Hiragana):", ["でんごん"], "伝言 (でんごん) nghĩa là lời nhắn gửi qua người trung gian.", hint="4 chữ Hiragana bắt đầu bằng でん"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u7-l5-message-reading-writing",
                    "Bài 4.5: Đọc & Viết Email Cảm ơn và Chuyển Lời nhắn Lịch sự (Tổng kết Chương 4 N4)",
                    "reading",
                    "Đọc hiểu email cảm ơn sau buổi hỗ trợ có dùng đầy đủ Cho – Nhận, Kế hoạch và Suy đoán; viết email cảm ơn 6 câu chuẩn văn hóa Nhật.",
                    {
                        "introduction": (
                            "Sau khi được bạn bè, tiền bối hoặc đồng nghiệp giúp đỡ (dẫn đường, sửa bài, mời ăn), gửi một email cảm ơn ngắn "
                            "dùng đúng 「〜てくれて ありがとう」 hoặc 「〜ていただいて ありがとうございます」 là nét văn hóa cực kỳ được trân trọng tại Nhật."
                        ),
                        "learning_objectives": [
                            "Đọc hiểu email cảm ơn dài ~200 ký tự chứa đủ てくれる, てもらう, ことにした, かもしれない và そうです.",
                            "Phân biệt cách cảm ơn bạn bè thân mật với cách cảm ơn thầy cô/tiền bối.",
                            "Viết email 6 câu cảm ơn một người đã giúp bạn chuẩn bị kỳ thi hoặc dẫn đi tham quan.",
                        ],
                        "vocabulary": [
                            j_vocab("おかげで", "おかげで", "", "grammar", "nhờ có ...", "せんせいの おかげで、しけんに ごうかくできました。", "Nhờ có thầy mà em đã đỗ kỳ thi."),
                            j_vocab("お礼", "おれい", "", "noun", "lời cảm ơn / quà cảm tạ", "きょうは おれいを いいたくて メールしました。", "Hôm nay tôi viết mail vì muốn gửi lời cảm ơn."),
                            j_vocab("楽しみ", "たのしみ", "", "na-adjective", "háo hức / mong chờ", "また おあいできる のを たのしみに しています。", "Tôi rất mong chờ ngày được gặp lại."),
                            j_vocab("ぜひ", "ぜひ", "", "adverb", "nhất định (mời gọi chân thành)", "こんど ぜひ わたしの くににも あそびに きて ください。", "Lần tới nhất định hãy đến đất nước tôi chơi nhé."),
                        ],
                        "reading": j_reading(
                            "さとうさん\n"
                            "きのうは いそがしい なか、東京 を 案内して くれて 本当 に ありがとうございました。\n"
                            "おいしい そば の 店 も 教えて もらって、とても 楽しい 一日 に なりました。\n"
                            "さとうさん の おかげ で、日本 の 文化 に もっと 興味（きょうみ）が わきました。\n"
                            "来月 から 日本語 の クラス を もう 一つ ふやす ことに しました。少し 大変 かもしれません が、毎日 頑張ろう と 思っています。\n"
                            "来週 の 土曜日、もし 時間 が あれ ば、お礼 に ベトナム コーヒー を ごちそうしたい です。\n"
                            "ご都合（つごう）が いい かどうか、教えて いただけ ます か。また 会える の を 楽しみ に しています。\n"
                            "みん より",
                            "Anh Sato thân mến, Hôm qua dù rất bận mà anh vẫn dẫn tôi đi tham quan Tokyo, thực sự cảm ơn anh rất nhiều. Còn được anh chỉ cho quán mì soba ngon nên đã trở thành một ngày rất vui. Nhờ có anh mà tôi càng thêm hứng thú với văn hóa Nhật Bản. Từ tháng sau tôi đã quyết định đăng ký thêm một lớp tiếng Nhật nữa. Có lẽ sẽ hơi vất vả một chút nhưng tôi dự định sẽ cố gắng mỗi ngày. Thứ Bảy tuần sau, nếu anh có thời gian, tôi muốn mời anh cà phê Việt Nam để cảm tạ. Anh có thể cho tôi biết liệu hôm đó anh có tiện không ạ? Rất mong được gặp lại anh. — Minh.",
                            title="Email Chương 4 N4: お礼 の メール",
                            reading_questions=[
                                "Chỉ ra 5 mẫu ngữ pháp Chương 4 trong bức thư: 案内してくれて, 教えてもらって, ふやすことにしました, 大変かもしれません, 頑張ろうと思っています, いいかどうか.",
                                "Tìm lời đề nghị cảm tạ của Minh dành cho anh Sato vào thứ Bảy tuần sau.",
                            ],
                        ),
                        "writing": j_writing(
                            "Viết một email cảm ơn 6 câu gửi người bạn hoặc tiền bối vừa giúp bạn ôn bài/sửa bài văn (dùng ít nhất 3 mẫu: てくれる/てもらう, おかげで, ようと思っています, かどうか).",
                            "たなかさん、きのうは にほんごの さくぶんを なおして くれて ほんとうに ありがとうございました。たなかさんの おかげで、ぶんぽうの まちがいが よく わかりました。これから まいにち すこし ずつ にっきを かこう と おもっています。らいしゅうの にちようび、もし ひま なら おれいに ランチを いっしょに たべませんか。つごうが いい かどうか、おしえて ください。",
                            [
                                "Bày tỏ lời cảm ơn chân thành đúng hướng 「〜てくれて ありがとう」 hoặc 「〜てもらって…」.",
                                "Chia sẻ kết quả tích cực (おかげで) và dự định tiếp theo (〜ようと思っています).",
                                "Lịch sự, tự nhiên, không sai trợ từ và chính tả Kana/Kanji.",
                            ],
                            word_count_target="130-200 ký tự tiếng Nhật",
                        ),
                        "summary": [
                            "Bạn đã hoàn thành toàn bộ Chương 4 JLPT N4: Cho – Nhận, Thể Ý chí – Kế hoạch, Tường thuật và Suy đoán.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc bức thư お礼 の メール và ghi chú lại các cụm mở/kết email chuẩn Nhật.",
                                "Hoàn thành bài viết email cảm ơn 6 câu và đọc lại thành tiếng.",
                            ],
                            "Cụm lịch sự rất hay gặp trong email Nhật: 「ご都合 (つごう) が いい かどうか」 (liệu lịch của anh/chị có thuận tiện không).",
                            "Tự kiểm tra trong email của mình: có dùng nhầm 「てあげてありがとう」 thay cho 「てくれてありがとう」 không?",
                            ["Hiểu đúng Minh quyết định tăng thêm 1 lớp tiếng Nhật từ tháng sau.", "Nhận ra Minh muốn mời Sato cà phê Việt Nam vào thứ Bảy tuần sau."],
                            "Khép lại toàn bộ Chương 4 JLPT N4.",
                            "Chương 5 (chương cuối N4) chinh phục Thể Bị động, Sai khiến, Kính ngữ nền tảng và Đánh giá Tổng kết JLPT N4.",
                        ),
                    },
                    [
                        j_mcq("Trong bức thư cảm ơn, anh Sato đã giúp Minh những việc gì hôm qua?", ["Dẫn đi tham quan Tokyo và chỉ quán mì soba ngon", "Dạy Minh cách pha cà phê Việt Nam", "Chuyển nhà giúp Minh đến gần ga", "Đăng ký giúp Minh lớp tiếng Nhật mới"], "Dẫn đi tham quan Tokyo và chỉ quán mì soba ngon", "Thư nêu rõ: 「東京 を 案内して くれて… おいしい そば の 店 も 教えて もらって」.", ex_type="reading_comprehension"),
                        j_mcq("Từ tháng sau Minh đã tự quyết định làm gì?", ["Đăng ký thêm một lớp tiếng Nhật nữa", "Bắt đầu đi làm thêm ở quán cà phê", "Chuyển về Việt Nam làm việc", "Bỏ lớp tiếng Nhật để tự học"], "Đăng ký thêm một lớp tiếng Nhật nữa", "Thư viết: 「来月 から 日本語 の クラス を もう 一つ ふやす ことに しました」.", ex_type="reading_comprehension"),
                        j_order("Sắp xếp thành câu 'Nhờ có anh Tanaka mà tôi đã hiểu rõ ngữ pháp':", ["たなかさんの", "おかげで、", "ぶんぽうが", "よく", "わかりました。"], "「N の おかげで」 diễn tả kết quả tốt đẹp nhờ ai/điều gì đó."),
                        j_fill("Điền cụm mang nghĩa 'nhờ có...' (Hiragana): せんせいの ___ で ごうかくできました。", ["おかげ"], "おかげで (nhờ có...) dùng cho kết quả tích cực; đối lập với せいで (tại vì... gây kết quả xấu).", hint="3 chữ Hiragana bắt đầu bằng おか"),
                    ],
                ),
            ],
            "unit_assessment": [
                j_mcq("[Đánh giá Unit 4.1 N4] Chọn câu ĐÚNG hoàn toàn về hệ thống Cho – Nhận:", ["あにが わたしに あたらしい じしょを くれました。", "あにが わたしに あたらしい じしょを あげました。", "わたしは あにが あたらしい じしょを もらいました。", "あには わたしに あたらしい じしょを もらいました。"], "あにが わたしに あたらしい じしょを くれました。", "Anh trai cho TÔI → dùng 「くれる」 (あにが わたしに くれました)."),
                j_mcq("[Đánh giá Unit 4.1 N4] Phân biệt đúng hai câu ①「雨が 降る そうです」 và ②「雨が 降りそう です」:", ["① Nghe nói trời sẽ mưa · ② Nhìn trời trông sắp mưa", "① Nhìn trời trông sắp mưa · ② Nghe nói trời sẽ mưa", "① Trời đã tạnh mưa · ② Trời đang mưa to", "① Tôi muốn trời mưa · ② Tôi ghét trời mưa"], "① Nghe nói trời sẽ mưa · ② Nhìn trời trông sắp mưa", "Thể thông thường + そうです = nghe nói; Vます bỏ ます + そうです = trông có vẻ / sắp xảy ra."),
                j_fill("[Đánh giá Unit 4.1 N4] Điền 2 chữ Hiragana hoàn thành câu quyết định cá nhân: まいにち 30ぷん あるく ___ に しました。", ["こと"], "Tự quyết định việc gì dùng 「Vる ことに しました」.", hint="2 chữ Hiragana nghĩa là 'việc'"),
            ],
        },
    ],
    "chapter_assessment": [
        j_mcq("[Kiểm tra Chương 4 N4] Chọn câu diễn tả ĐÚNG 'Tôi được chị Yamada hướng dẫn công việc mới':", ["わたしは やまださんに あたらしい しごとを おしえて もらいました。", "わたしは やまださんに あたらしい しごとを おしえて くれました。", "わたしは やまださんに あたらしい しごとを おしえて あげました。", "やまださんは わたしに あたらしい しごとを おしえて もらいました。"], "わたしは やまださんに あたらしい しごとを おしえて もらいました。", "Chủ ngữ là 「わたしは」, người giúp đi với 「に」 → dùng 「〜て もらいました」."),
        j_mcq("[Kiểm tra Chương 4 N4] Chọn câu ĐÚNG cho quyết định từ công ty/tổ chức:", ["らいげつから おおさかで はたらく ことに なりました。", "らいげつから おおさかで はたらく ことに しました。", "らいげつから おおさかで はたらこう と なりました。", "らいげつから おおさかで はたらく つもり なりました。"], "らいげつから おおさかで はたらく ことに なりました。", "Quyết định do công ty/tổ chức đưa ra dùng 「〜ことに なりました」."),
        j_mcq("[Kiểm tra Chương 4 N4] Chọn câu ĐÚNG ngữ pháp dùng 「〜かどうか」 và 「〜かもしれない」:", ["あした はれる かどうか わかりません。あめ かもしれません。", "あした はれる かどうか わかりません。あめだ かもしれません。", "あした はれます かどうか わかりません。あめ かもしれません。", "あした はれる かどうか わかりません。あめな かもしれません。"], "あした はれる かどうか わかりません。あめ かもしれません。", "Trước かどうか dùng Thể thông thường (はれる); trước かもしれない danh từ bỏ だ (あめ かもしれません)."),
        j_fill("[Kiểm tra Chương 4 N4] Chia động từ 「する」 sang Thể Ý chí (Hiragana): らいしゅうから まいにち べんきょう ___ と おもっています。", ["しよう"], "する → Thể Ý chí là 「しよう」.", hint="3 chữ Hiragana bắt đầu bằng し"),
    ],
}
