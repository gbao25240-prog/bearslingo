"""JLPT N4 Master Curriculum — Module 2: Potential Form, Transitivity, Daily Mobility & Practical Services.

Structure: 2 Units × 5 Lessons = 10 Full Master Lessons + 2 Unit Assessments + Module 2 Assessment.
Preserves ALL 3 legacy N4 slugs in-place:
- `ja-n4-te-mo-ii-koto` (Unit 2.1, Lesson 1)
- `ja-n4-l01-permission-potential-form` (Unit 2.1, Lesson 2)
- `ja-n4-p18-listening-station` (Unit 2.2, Lesson 1)
Covers:
- Unit 2.1: Rules/Exemptions (てもいい/なくてもいい/こと), Potential Form (可能形), Transitive/Intransitive pairs, ようになる/ようにする.
- Unit 2.2: Train station listening, Clinic/Post office & すぎる/やすい/にくい, N4 Kanji Group 3 (Travel & Health).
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

JA_N4_MODULE_2: dict = {
    "title": "Chương 2: Thể Khả năng, Tự/Tha động từ & Di chuyển – Đời sống Thực tế (JLPT N4)",
    "description": (
        "Làm chủ Thể Khả năng (可能形), phân biệt Tự động từ – Tha động từ, mẫu thay đổi thói quen/năng lực "
        "(〜ようになる / 〜ようにする), tình huống nhà ga – bệnh viện – bưu điện và Kanji N4 Nhóm 3."
    ),
    "objectives": [
        "Chia chính xác Thể Khả năng cho 3 nhóm động từ và phân biệt 見える・聞こえる với 見られる・聞ける.",
        "Phân biệt cặp Tự động từ – Tha động từ phổ biến và dùng chuẩn 〜ようになる / 〜ようにする.",
        "Xử lý thành thạo tình huống đi tàu điện, khám bệnh, gửi bưu kiện và mẫu 〜すぎる / 〜やすい / 〜にくい.",
    ],
    "units": [
        # =====================================================================
        # UNIT 2.1: RULES, POTENTIAL FORM, TRANSITIVITY & HABITS (5 LESSONS)
        # =====================================================================
        {
            "title": "Unit 2.1: Quy tắc – Miễn trừ, Thể Khả năng (可能形) & Tự/Tha động từ",
            "description": "Xin phép/miễn trừ nâng cao, Thể Khả năng, Tự/Tha động từ, 〜ようになる・〜ようにする và luyện nghe/đọc/viết.",
            "lessons": [
                j_lesson(
                    "ja-n4-te-mo-ii-koto",  # PRESERVED LEGACY SLUG
                    "Bài 2.1: Quy tắc, Miễn trừ (〜なくてもいい) & Chuyển ý Lịch sự với 〜こと",
                    "grammar",
                    "Phân biệt sắc thái bắt buộc, không cần thiết (〜なくてもいい) và được phép (〜てもいい), đồng thời dùng 〜こと để nêu nội quy trang trọng.",
                    {
                        "introduction": (
                            "Nếu ở N5 bạn đã biết xin phép 「〜てもいいですか」 và cấm đoán 「〜てはいけません」, thì lên N4 bạn cần bổ sung "
                            "mảnh ghép còn thiếu cực quan trọng: 「〜なくても いいです」 (không cần làm cũng được) và văn phong nội quy dùng 「〜こと」."
                        ),
                        "learning_objectives": [
                            "Phân biệt rõ bộ 3 quy tắc: 〜なければならない (bắt buộc) · 〜てはいけない (cấm) · 〜なくてもいい (không bắt buộc).",
                            "Trả lời chính xác khi ai đó hỏi 「〜なければ なりませんか」 (Có phải làm không?): 「いいえ、〜なくても いいです」.",
                            "Đọc hiểu bảng nội quy nơi công cộng viết theo văn phong danh từ hóa 「〜こと」 (như 静かに すること).",
                        ],
                        "vocabulary": [
                            j_vocab("脱ぐ", "ぬぐ", "", "verb", "cởi (giày/áo khoác)", "げんかんで くつを ぬがなければ なりません。", "Ở lối vào phải cởi giày."),
                            j_vocab("急ぐ", "いそぐ", "", "verb", "vội vàng", "まだ じかんが ありますから、いそがなくても いいです。", "Vẫn còn thời gian nên không cần vội đâu."),
                            j_vocab("提出する", "ていしゅつする", "", "verb", "nộp (bài/hồ sơ)", "レポートは きょう ていしゅつしなくても いいです。", "Báo cáo hôm nay chưa cần nộp cũng được."),
                            j_vocab("規則", "きそく", "", "noun", "quy tắc / nội quy", "りょうの きそくを まもります。", "Tuân thủ nội quy ký túc xá."),
                            j_vocab("守る", "まもる", "", "verb", "tuân thủ / bảo vệ", "やくそくの じかんを まもる こと。", "Phải tuân thủ đúng giờ hẹn."),
                            j_vocab("無理をする", "むりをする", "", "verb", "cố quá sức", "かぜの ときは むりを しない ほうが いいです。", "Khi cảm cúm không nên cố quá sức."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Miễn trừ (〜なくてもいい) & Văn phong Nội quy (Vる/Vない こと)",
                                "Vない(bỏ い) + くても いいです (không cần cũng được) | Vる こと (hãy...) / Vない こと (không được...)",
                                "Rất nhiều người học nhầm giữa 'không được phép' (てはいけません) và 'không cần thiết' (なくてもいいです). Ví dụ: Trả lời cho 'Ngày mai tôi có phải đến công ty không?' là 'Không, anh không cần đến cũng được' (こなくても いいです — KHÔNG dùng きてはいけません vì sẽ biến thành 'cấm anh đến'!). Trên bảng nội quy văn bản, người Nhật hay viết gọn bằng Vる こと / Vない こと.",
                                [
                                    "あしたは やすみ ですから、はやく おきなくても いいです。(Mai nghỉ nên không cần dậy sớm cũng được.)",
                                    "きっぷを みせなければ なりませんか。— いいえ、みせなくても いいです。",
                                    "【としょかんの きそく】ほんを かえす じかんを まもる こと。なかで たべない こと。",
                                ],
                                [
                                    "Lỗi thường gặp: trả lời 「あした 行かなければ なりませんか」 bằng 「いいえ、行っては いけません」 → Đúng: 「いいえ、行かなくても いいです」.",
                                    "Lỗi thường gặp: chia 「来ます」 sang なくてもいい thành きなくてもいい → Đúng: こなくても いい (từ こない).",
                                ],
                            )
                        ],
                        "summary": [
                            "Vてはいけない = bị cấm; Vなくてもいい = không bắt buộc (làm hay không đều được).",
                            "Trên biển nội quy, 「Vる こと / Vない こと」 tương đương quy định trang trọng 'phải / không được'.",
                        ],
                        **j_pedagogy(
                            [
                                "Đặt 3 câu song song cho cùng một động từ 行く: 行かなければならない / 行ってはいけない / 行かなくてもいい.",
                                "Đọc 2 dòng bảng nội quy viết bằng 〜こと và chuyển sang câu nói lịch sự.",
                            ],
                            "Đối chiếu câu trả lời: Q: くつを ぬがなければ なりませんか。 A: いいえ、ぬがなくても いいです (Không cần cởi cũng được).",
                            "Viết 3 quy tắc cho lớp học trực tuyến: 1 việc bắt buộc, 1 việc bị cấm và 1 việc không bắt buộc.",
                            ["Không dùng てはいけません khi muốn nói 'không cần thiết'.", "Chia đúng こなくてもいい cho 来ます."],
                            "Mở rộng trực tiếp mẫu xin phép/cấm đoán từ N5 Chương 4.",
                            "Bài 2.2 chinh phục Thể Khả năng (可能形) — trọng tâm ngữ pháp lớn của JLPT N4.",
                        ),
                    },
                    [
                        j_mcq("Khi bạn hỏi 「あした がっこうへ こなければ なりませんか」 (Mai có phải đến trường không?), câu trả lời 'Không, không cần đến cũng được' là:", ["いいえ、こなくても いいです。", "いいえ、きては いけません。", "いいえ、きなくても いいです。", "いいえ、こなければ なりません。"], "いいえ、こなくても いいです。", "Phủ định của nghĩa vụ (〜なければならない) là miễn trừ 「〜なくても いいです」, và thể ない của 来ます là こない → こなくてもいい."),
                        j_mcq("Dòng thông báo 「教室 の 中 で 食べない こと」 trên bảng nội quy trường học có nghĩa là gì?", ["Không được ăn uống trong phòng học", "Không cần mang đồ ăn vào lớp", "Có thể ăn nhẹ trong phòng học", "Thích ăn trưa ở phòng học"], "Không được ăn uống trong phòng học", "Trong văn bản nội quy, 「Vない こと」 là hình thức yêu cầu trang trọng mang nghĩa không được làm gì."),
                        j_order("Sắp xếp thành câu 'Vẫn còn thời gian nên không cần vội đâu':", ["まだ", "じかんが", "ありますから、", "いそがなくても", "いいです。"], "いそがない bỏ い + くても いいです = いそがなくても いいです."),
                        j_fill("Chia động từ 「出す」 (nộp — thể ない: ださない) sang dạng 'không cần nộp cũng được' (Hiragana, trước いいです):", ["ださなくても"], "ださない bỏ い + くても = ださなくても (いいです).", hint="6 chữ Hiragana kết thúc bằng くても"),
                    ],
                ),
                j_lesson(
                    "ja-n4-l01-permission-potential-form",  # PRESERVED LEGACY SLUG
                    "Bài 2.2: Thể Khả năng (可能形) & Phân biệt 見える・聞こえる vs 見られる・聞ける",
                    "grammar",
                    "Chia chuẩn xác Thể Khả năng của cả 3 nhóm động từ, đổi trợ từ を→が và phân biệt rõ giác quan tự nhiên với khả năng chủ động.",
                    {
                        "introduction": (
                            "Thay vì nói dài dòng 「漢字を 読む ことが できます」 như ở N5, tiếng Nhật thực tế dùng trực tiếp Thể Khả năng "
                            "(可能形): 「漢字が 読めます」. Đây là một trong những điểm ngữ pháp xuất hiện nhiều nhất ở JLPT N4."
                        ),
                        "learning_objectives": [
                            "Chia thành thạo Thể Khả năng cho 3 nhóm: Nhóm 1 (cột う→え+る: 書く→書ける), Nhóm 2 (bỏ る+られる: 食べる→食べられる), Nhóm 3 (来る→来られる こられる, する→できる).",
                            "Dùng đúng trợ từ 「が」 trước động từ thể khả năng (tiêu chuẩn N4: 漢字が 読めます).",
                            "Phân biệt rạch ròi 見える/聞こえる (tự lọt vào mắt/tai) với 見られる/聞ける (có điều kiện/cơ hội để xem/nghe).",
                        ],
                        "vocabulary": [
                            j_vocab("話せる", "はなせる", "", "verb", "có thể nói (từ 話す)", "日本語が すこし はなせます。", "Tôi có thể nói một chút tiếng Nhật."),
                            j_vocab("食べられる", "たべられる", "", "verb", "có thể ăn (từ 食べる)", "からい りょうりも たべられます。", "Món cay tôi cũng ăn được."),
                            j_vocab("見える", "みえる", "", "verb", "nhìn thấy (tự đập vào mắt)", "まどから ふじさんが みえます。", "Từ cửa sổ nhìn thấy núi Phú Sĩ."),
                            j_vocab("聞こえる", "きこえる", "", "verb", "nghe thấy (tự lọt vào tai)", "となりの へやから ピアノの おとが きこえます。", "Từ phòng bên cạnh nghe thấy tiếng đàn piano."),
                            j_vocab("見られる", "みられる", "", "verb", "có thể xem (có cơ hội/điều kiện)", "この 美術館 で 有名な えが みられます。", "Ở bảo tàng này có thể xem tranh nổi tiếng."),
                            j_vocab("使える", "つかえる", "", "verb", "có thể sử dụng (từ 使う)", "この みせでは カードが つかえます。", "Ở cửa hàng này có thể dùng thẻ."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Quy tắc chia Thể Khả năng (可能形) & 見える/聞こえる vs 見られる/聞ける",
                                "Nhóm 1: cột う→え+る | Nhóm 2: bỏ る+られる | 来る→来られる (こられる) | する→できる | N が V(khả năng)",
                                "Mọi động từ sau khi chia sang Thể Khả năng đều trở thành động từ Nhóm 2 (ví dụ: 読める → 読めます / 読めない / 読めた). Với giác quan tự nhiên không cần cố gắng (từ phòng nhìn thấy núi, nghe thấy tiếng chim hót) dùng 見える・聞こえる. Khi nói về cơ hội/điều kiện (có vé nên xem được phim, có mạng nên nghe được radio) dùng 見られる・聞ける.",
                                [
                                    "カードで はらえます か。(Có thể thanh toán bằng thẻ không?)",
                                    "はれた ひは ここから うみが みえます。(Ngày trời quang từ đây nhìn thấy biển.)",
                                    "インターネットが あれば、にほんの ラジオが きけます。(Nếu có mạng thì có thể nghe đài Nhật.)",
                                ],
                                [
                                    "Lỗi thường gặp: nói 「まどから 山が 見られます」 cho cảnh vật tự đập vào mắt → Đúng: 「まどから 山が 見えます」.",
                                    "Lỗi thường gặp: chia Nhóm 1 đuôi る như 帰る thành 帰られる → Đúng: 帰る thuộc Nhóm 1 nên đổi sang cột え: 帰れる (かえれる).",
                                ],
                            )
                        ],
                        "summary": [
                            "Nhóm 1: u→e+ru (書く→書ける); Nhóm 2: +られる (食べる→食べられる); Nhóm 3: こられる / できる.",
                            "Tự lọt vào mắt/tai: 見える・聞こえる; Có cơ hội/điều kiện để xem/nghe: 見られる・聞ける.",
                        ],
                        **j_pedagogy(
                            [
                                "Chia 6 động từ sang Thể Khả năng: 読む, 泳ぐ, 買う, 覚える, 来る, 運転する.",
                                "So sánh hai câu: とりの こえが きこえます vs この サイトで ポッドキャストが きけます.",
                            ],
                            "Mẫu đối chiếu: 話す (Nhóm 1: su→se+ru) → 話せる; 食べる (Nhóm 2) → 食べられる; する → できる.",
                            "Nói 3 câu về khả năng của bản thân (1 ngôn ngữ, 1 kỹ năng, 1 món ăn) dùng Thể Khả năng và trợ từ が.",
                            ["Chuyển trợ từ を sang が khi dùng Thể Khả năng.", "Không nhầm 見える với 見られる."],
                            "Tiếp nối Bài 2.1 về Quy tắc – Miễn trừ.",
                            "Bài 2.3 phân biệt Tự/Tha động từ và mẫu biến đổi khả năng 〜ようになる / 〜ようにする.",
                        ),
                    },
                    [
                        j_mcq("Chọn câu ĐÚNG ngữ pháp để nói 'Từ phòng tôi có thể nhìn thấy núi Phú Sĩ (tự nhiên trong tầm mắt)':", ["わたしの へやから ふじさんが みえます。", "わたしの へやから ふじさんが みられます。", "わたしの へやから ふじさんを みえます。", "わたしの へやから ふじさんが みます。"], "わたしの へやから ふじさんが みえます。", "Cảnh vật tự lọt vào tầm mắt không cần điều kiện đặc biệt dùng 「見える」 + trợ từ が."),
                        j_mcq("Chọn dạng Thể Khả năng ĐÚNG của bộ 3 động từ 「書く・食べる・来る」:", ["書ける・食べられる・来られる (こられる)", "書られる・食べれる・来れる (きれる)", "書ける・食べける・来ける (きける)", "書かれる・食べられる・来られる (きられる)"], "書ける・食べられる・来られる (こられる)", "Nhóm 1: 書く→書ける; Nhóm 2 chuẩn: 食べる→食べられる; Nhóm 3: 来る→来られる (こられる)."),
                        j_mcq("Chọn động từ ĐÚNG cho câu: 「この びじゅつかんで ゆうめいな えが ___ ます。」 (có cơ hội xem tranh)", ["みられ", "みえ", "きこえ", "み"], "みられ", "Diễn đạt điều kiện/cơ hội để thưởng thức tại một địa điểm dùng Thể Khả năng 「見られる」 (みられます)."),
                        j_fill("Chia động từ Nhóm 1 「泳ぐ」 (bơi) sang Thể Khả năng dạng từ điển (Hiragana):", ["およげる"], "泳ぐ (およぐ) thuộc Nhóm 1 đuôi ぐ → đổi sang cột え là げ + る = およげる.", hint="4 chữ Hiragana kết thúc bằng げる"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u3-l3-transitive-intransitive-youni",
                    "Bài 2.3: Tự động từ – Tha động từ Cốt lõi & Biến đổi Khả năng/Thói quen (〜ようになる / 〜ようにする)",
                    "grammar",
                    "Phân biệt cặp Tự/Tha động từ thiết yếu nhất N4 và dùng chính xác 〜ようになる (khả năng tự thay đổi) so với 〜ようにする (chủ động cố gắng).",
                    {
                        "introduction": (
                            "Tiếng Nhật phân tách rất rõ giữa hành động do con người tác động (Tha động từ — đi với を) "
                            "và trạng thái tự xảy ra ở sự vật (Tự động từ — đi với が). Tương tự, cặp 「〜ようになる」 và 「〜ようにする」 "
                            "cũng đối lập giữa kết quả biến đổi tự nhiên và nỗ lực có chủ đích."
                        ),
                        "learning_objectives": [
                            "Thuộc lòng 8 cặp Tự động từ (が) – Tha động từ (を) hay ra thi nhất ở N4: 開く/開ける, 閉まる/閉める, つく/つける, 消える/消す, 壊れる/壊す, 落ちる/落とす, 始まる/始める, 終わる/終える.",
                            "Dùng 「V(khả năng/thông thường) ように なる」 diễn tả từ không làm được thành làm được (biến đổi trạng thái/năng lực).",
                            "Dùng 「Vる/Vない ように する」 diễn tả sự cố gắng duy trì một thói quen tốt hằng ngày.",
                        ],
                        "vocabulary": [
                            j_vocab("開く / 開ける", "あく / あける", "", "verb", "tự mở / mở ra", "ドアが あきました。／ ドアを あけました。", "Cửa đã mở. / Tôi đã mở cửa."),
                            j_vocab("閉まる / 閉める", "しまる / しめる", "", "verb", "tự đóng / đóng lại", "まどが しまっています。／ まどを しめます。", "Cửa sổ đang đóng. / Tôi đóng cửa sổ."),
                            j_vocab("つく / つける", "つく / つける", "", "verb", "bật sáng / bật lên", "でんきが ついています。／ でんきを つけます。", "Đèn đang sáng. / Tôi bật đèn."),
                            j_vocab("消える / 消す", "きえる / けす", "", "verb", "tự tắt / tắt đi", "でんきが きえました。／ でんきを けしました。", "Đèn đã tắt. / Tôi đã tắt đèn."),
                            j_vocab("壊れる / 壊す", "こわれる / こわす", "", "verb", "bị hỏng / làm hỏng", "とけいが こわれました。", "Chiếc đồng hồ bị hỏng rồi."),
                            j_vocab("落とす / 落ちる", "おとす / おちる", "", "verb", "làm rơi / rơi xuống", "みちで さいふを おとしました。", "Tôi đã làm rơi ví trên đường."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Tự/Tha động từ & Cặp 〜ようになる vs 〜ようにする",
                                "Tự động từ (N が V) ≠ Tha động từ (N を V) | V(khả năng) ように なる (đã có thể...) | Vる/Vない ように する (cố gắng...)",
                                "Ghi nhớ mẹo nhanh: 「〜ように なりました」 thường đi sau Thể Khả năng để khoe tiến bộ (như 漢字が 読める ように なりました — đã đọc được Kanji rồi). Còn 「〜ように しています」 diễn tả kỷ luật cá nhân đang duy trì mỗi ngày (như 毎日 野菜を 食べる ように しています — tôi luôn cố gắng ăn rau mỗi ngày).",
                                [
                                    "まいにち れんしゅうして、にほんごが はなせる ように なりました。(Luyện tập mỗi ngày nên tôi đã nói được tiếng Nhật rồi.)",
                                    "けんこうの ために、まいにち 30ぷん あるく ように しています。(Vì sức khỏe tôi luôn cố gắng đi bộ 30 phút mỗi ngày.)",
                                    "おそく ねない ように して ください。(Xin hãy cố gắng đừng đi ngủ muộn.)",
                                ],
                                [
                                    "Lỗi thường gặp: dùng 「〜ように なる」 với nghĩa 'tôi cố gắng tập thói quen' → Đúng: nỗ lực chủ động phải dùng 「〜ように する」.",
                                    "Lỗi thường gặp: dùng trợ từ を với tự động từ (でんきを きえました) → Đúng: でんきが きえました.",
                                ],
                            )
                        ],
                        "summary": [
                            "Trợ từ 「が」 → Tự động từ (開く, 閉まる, つく, 消える, 壊れる); Trợ từ 「を」 → Tha động từ (開ける, 閉める, つける, 消す, 壊す).",
                            "〜ようになる = kết quả biến đổi năng lực/trạng thái; 〜ようにする = nỗ lực duy trì thói quen.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc đối chiếu từng cặp 8 Tự/Tha động từ và chú ý đuôi -す (消す, 壊す, 落とす) luôn là Tha động từ.",
                                "Đặt 1 câu tiến bộ học tập (〜ように なりました) và 1 câu thói quen sức khỏe (〜ように しています).",
                            ],
                            "Mẹo nhận diện nhanh: Động từ kết thúc bằng す (消す, 壊す, 落とす, 出す) hầu như luôn là Tha động từ (đi với を).",
                            "Viết 2 câu mô tả đồ vật trong phòng bằng Tự động từ + ている (cửa đang đóng, đèn đang tắt).",
                            ["Không dùng を với 消える, 壊れる, 閉まる.", "Phân biệt chuẩn ようになる (kết quả) và ようにする (nỗ lực)."],
                            "Kết nối Thể Khả năng Bài 2.2 vào mẫu 〜ようになる.",
                            "Bài 2.4 luyện nghe chia sẻ kinh nghiệm học ngoại ngữ và thói quen cải thiện bản thân.",
                        ),
                    },
                    [
                        j_mcq("Chọn câu ĐÚNG ngữ pháp về Tự động từ – Tha động từ:", ["かぜで まどが しまりました。", "かぜで まどを しまりました。", "かぜで まどが しめました。", "かぜで まどを あきました。"], "かぜで まどが しまりました。", "閉まる (しまる) là tự động từ nên đi với trợ từ 「が」; 閉める là tha động từ đi với 「を」."),
                        j_mcq("Chọn câu diễn tả ĐÚNG 'Vì sức khỏe tôi luôn cố gắng ăn nhiều rau mỗi ngày':", ["けんこうの ために、まいにち やさいを たべる ように しています。", "けんこうの ために、まいにち やさいを たべる ように なりました。", "けんこうの ために、まいにち やさいを たべられる ように なりました。", "けんこうの ために、まいにち やさいを たべて あります。"], "けんこうの ために、まいにち やさいを たべる ように しています。", "Cố gắng duy trì một thói quen có chủ đích luôn dùng 「Vる/Vない ように しています」."),
                        j_match("Ghép mỗi Tự động từ (trợ từ が) với Tha động từ (trợ từ を) tương ứng:", {"開く (あく)": "開ける (あける)", "消える (きえる)": "消す (けす)", "壊れる (こわれる)": "壊す (こわす)", "落ちる (おちる)": "落とす (おとす)"}, "開く/開ける, 消える/消す, 壊れる/壊す, 落ちる/落とす."),
                        j_fill("Điền 4 chữ Hiragana hoàn thành câu tiến bộ năng lực: にほんの ニュースが すこし わかる ___ なりました。", ["ように"], "Diễn tả năng lực biến đổi theo thời gian dùng 「V(khả năng) ように なりました」.", hint="3 chữ Hiragana nối trước なりました"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u3-l4-ability-listening",
                    "Bài 2.4: Nghe hiểu Chia sẻ Kinh nghiệm Học Ngoại ngữ & Thay đổi Thói quen",
                    "listening",
                    "Nghe hiểu cuộc phỏng vấn ngắn về cách học tiếng Nhật hiệu quả, bắt chính xác sự thay đổi trước/sau (〜ようになった) và bí quyết hằng ngày (〜ようにしている).",
                    {
                        "introduction": (
                            "Chủ đề 'Làm thế nào để giỏi ngoại ngữ hơn?' kết hợp tự nhiên toàn bộ kiến thức Unit 2.1: "
                            "Thể Khả năng, 〜ようになる và 〜ようにする. Hãy luyện nghe phân biệt giữa mục tiêu cá nhân và kết quả thực tế."
                        ),
                        "learning_objectives": [
                            "Nghe nắm bắt thói quen học tập nhân vật đang duy trì mỗi ngày (〜ようにしています).",
                            "Nghe phân biệt điều nhân vật TRƯỚC ĐÂY chưa làm được với điều BÂY GIỜ đã làm được (〜ようになりました).",
                            "Nói được 3 câu chia sẻ thói quen học tiếng Nhật của bản thân.",
                        ],
                        "vocabulary": [
                            j_vocab("声に出す", "こえにだす", "", "verb", "đọc thành tiếng", "まいあさ こえに だして よむ ように しています。", "Mỗi sáng tôi cố gắng đọc thành tiếng."),
                            j_vocab("日記", "にっき", "", "noun", "nhật ký", "にほんごで にっきを かく ように しています。", "Tôi cố gắng viết nhật ký bằng tiếng Nhật."),
                            j_vocab("最初は", "さいしょは", "", "adverb", "ban đầu thì", "さいしょは はやく はなせませんでした。", "Ban đầu tôi đã không thể nói nhanh được."),
                            j_vocab("自信", "じしん", "", "noun", "sự tự tin", "すこし ずつ じしんが ついて きました。", "Dần dần tôi đã có thêm sự tự tin."),
                        ],
                        "listening": j_listening(
                            [
                                "インタビュアー：みんさん、にほんごが とても じょうず ですね。どんな べんきょうを しています か。",
                                "みん：ありがとうございます。さいしょは かんじも あまり よめませんでした し、きく のも むずかしかった です。",
                                "インタビュアー：どうやって じょうずに なった のです か。",
                                "みん：まいばん ねる まえに、みじかい にっきを にほんごで かく ように しています。それから、あさ はやい じかんに こえに だして よむ ように しています。",
                                "インタビュアー：すばらしい ですね！いまは どう です か。",
                                "みん：ろっかげつ つづけて、にほんの ニュースが だいたい わかる ように なりました。",
                            ],
                            [
                                "Người phỏng vấn: Minh ơi, tiếng Nhật của bạn giỏi quá. Bạn đang học theo cách nào vậy?",
                                "Minh: Cảm ơn anh. Ban đầu tôi ngay cả Kanji cũng không đọc được mấy, mà nghe cũng khó nữa.",
                                "Người phỏng vấn: Làm thế nào bạn trở nên giỏi như vậy?",
                                "Minh: Mỗi tối trước khi ngủ tôi cố gắng viết một đoạn nhật ký ngắn bằng tiếng Nhật. Sau đó vào sáng sớm tôi cố gắng đọc thành tiếng.",
                                "Người phỏng vấn: Tuyệt vời quá! Thế hiện tại thì sao?",
                                "Minh: Kiên trì suốt 6 tháng, tôi đã bắt đầu hiểu được đại khái bản tin tiếng Nhật rồi.",
                            ],
                            "Tách lời kể của Minh thành 3 mốc rõ rệt: Ban đầu (さいしょは) → 2 thói quen duy trì (〜ようにしています) → Kết quả sau 6 tháng (〜ようになりました).",
                            ["かく ように しています", "こえに だして よむ", "だいたい わかる ように なりました"],
                        ),
                        "speaking": j_speaking(
                            "Chia sẻ 2 thói quen bạn đang cố gắng duy trì để học tiếng Nhật (〜ようにしています) và 1 tiến bộ bạn đã đạt được (〜ようになりました).",
                            "わたしは まいにち じゅっぷん たんごを ふくしゅうする ように しています。それから、まいあさ こえに だして よむ ように しています。さいきん かんじが すこし よめる ように なりました。",
                            [
                                "Đọc rõ sự khác biệt âm cuối giữa ように しています (đang cố gắng) và ように なりました (đã trở nên).",
                                "Giữ nhịp rõ âm ngắt trong ろっかげつ (6 tháng) và にっき (nhật ký).",
                            ],
                        ),
                        "summary": [
                            "Mạch kể chuyện tiến bộ chuẩn N4: 最初は〜できなかった → 毎日〜ようにしている → 今は〜ようになった.",
                            "Từ vựng hay dùng cho học tập: 日記 (nhật ký), 声に出す (đọc thành tiếng), 続ける (tiếp tục kiên trì).",
                        ],
                        **j_pedagogy(
                            [
                                "Nghe bài phỏng vấn 2 lần và ghi ra đúng 2 thói quen Minh làm vào buổi tối và buổi sáng.",
                                "Áp dụng khung 3 câu để nói về chính hành trình học tiếng Nhật của bạn.",
                            ],
                            "Phân biệt thời điểm: まいばん → にっきを かく; あさ はやい じかん → こえに だして よむ.",
                            "Ghi lại 2 thói quen bạn sẽ áp dụng trong 30 ngày tới bằng 「〜ようにします」.",
                            ["Bắt đúng thời gian kiên trì là 6 tháng (ろっかげつ).", "Phân biệt đúng hoạt động buổi tối vs buổi sáng."],
                            "Thực hành nghe toàn bộ kiến thức Unit 2.1.",
                            "Bài 2.5 đọc – viết mục tiêu rèn luyện kỹ năng để kết thúc Unit 2.1.",
                        ),
                    },
                    [
                        j_mcq("Trong bài nghe, mỗi tối trước khi đi ngủ Minh cố gắng làm gì?", ["Viết nhật ký ngắn bằng tiếng Nhật", "Xem tin tức truyền hình 2 tiếng", "Đọc to sách báo ngoài công viên", "Học thuộc 100 chữ Kanji"], "Viết nhật ký ngắn bằng tiếng Nhật", "Minh kể: 「まいばん ねる まえに、みじかい にっきを にほんごで かく ように しています」.", ex_type="listening_comprehension"),
                        j_mcq("Sau 6 tháng kiên trì luyện tập, Minh đã đạt được kết quả gì?", ["Đã hiểu được đại khái bản tin tiếng Nhật", "Đã viết được một quyển tiểu thuyết", "Đã trở thành giáo viên tiếng Nhật", "Đã không cần dùng từ điển nữa"], "Đã hiểu được đại khái bản tin tiếng Nhật", "Minh chia sẻ ở câu cuối: 「ろっかげつ つづけて、にほんの ニュースが だいたい わかる ように なりました」.", ex_type="listening_comprehension"),
                        j_tf("Đúng hay Sai: Minh luyện đọc thành tiếng vào buổi tối trước khi đi ngủ.", False, "Sai. Minh viết nhật ký vào buổi tối, còn đọc thành tiếng (こえに だして よむ) vào sáng sớm."),
                        j_fill("Điền từ nghĩa là 'nhật ký' từ bài nghe (Hiragana):", ["にっき"], "日記 (にっき) có âm ngắt っ giữa に và き.", hint="3 chữ Hiragana có âm ngắt っ"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u3-l5-habit-reading-writing",
                    "Bài 2.5: Đọc & Viết Chia sẻ Mục tiêu Rèn luyện Kỹ năng (Unit 2.1 Tổng hợp)",
                    "reading",
                    "Đọc hiểu bài blog chia sẻ cách cải thiện lối sống và viết đoạn văn 6 câu về mục tiêu học tập/sức khỏe dùng trọn bộ mẫu Unit 2.1.",
                    {
                        "introduction": (
                            "Bài tổng kết Unit 2.1 kết hợp quy tắc miễn trừ (〜なくてもいい), Thể Khả năng, Tự/Tha động từ và "
                            "〜ようになる / 〜ようにする trong một bài viết thực tế về thay đổi thói quen sinh hoạt."
                        ),
                        "learning_objectives": [
                            "Đọc hiểu bài blog ~200 ký tự về thay đổi thói quen sức khỏe và công việc.",
                            "Xác định đúng mối quan hệ nguyên nhân – kết quả giữa thói quen (ようにする) và tiến bộ (ようになる).",
                            "Viết đoạn văn 6 câu trình bày mục tiêu rèn luyện kỹ năng hoặc sức khỏe của cá nhân.",
                        ],
                        "vocabulary": [
                            j_vocab("健康", "けんこう", "", "noun", "sức khỏe", "けんこうの ために はやく ねます。", "Vì sức khỏe tôi đi ngủ sớm."),
                            j_vocab("エレベーター", "エレベーター", "", "noun", "thang máy", "エレベーターを つかわないで かいだんを つかいます。", "Tôi không dùng thang máy mà đi cầu thang bộ."),
                            j_vocab("階段", "かいだん", "", "noun", "cầu thang bộ", "かいだんで さんかいまで のぼります。", "Tôi leo cầu thang bộ lên tầng ba."),
                            j_vocab("体調", "たいちょう", "", "noun", "thể trạng / tình trạng sức khỏe", "さいきん たいちょうが よく なりました。", "Gần đây thể trạng của tôi đã tốt lên."),
                        ],
                        "reading": j_reading(
                            "去年の 春 まで、わたしは ぜんぜん 運動しませんでした。少し 階段 を 登った だけで、すぐ 疲れて しまいました。\n"
                            "でも、今年 から 生活 を 変えよう と 思って、いくつか 小さい ルール を 決めました。\n"
                            "まず、会社 で エレベーター を 使わないで、階段 で 歩く ように しています。\n"
                            "また、夜 十時 すぎ に 甘い もの を 食べない ように しています。\n"
                            "無理 を しなくても いい です が、毎日 続ける こと が 大切 です。\n"
                            "三か月 たって、前 より ずっと 早く 走れる ように なりました し、体調 も よく なりました。",
                            "Cho đến mùa xuân năm ngoái, tôi hoàn toàn không tập thể dục. Chỉ leo cầu thang một chút thôi là đã mệt nhoài. Nhưng từ năm nay tôi quyết định thay đổi lối sống và đặt ra vài quy tắc nhỏ. Trước hết ở công ty tôi cố gắng không dùng thang máy mà đi cầu thang bộ. Ngoài ra tôi cố gắng không ăn đồ ngọt sau 10 giờ tối. Không cần cố quá sức, nhưng duy trì mỗi ngày mới quan trọng. Sau 3 tháng, tôi đã có thể chạy nhanh hơn trước rất nhiều và thể trạng cũng tốt lên.",
                            title="Bài đọc Unit 2.1: 小さい ルール で 変わった 生活",
                            reading_questions=[
                                "Liệt kê 2 quy tắc nhỏ tác giả áp dụng bằng 「〜ように しています」.",
                                "Tìm câu thể hiện quan điểm cân bằng dùng 「〜なくても いい」 và kết quả sau 3 tháng dùng 「走れる ように なりました」.",
                            ],
                        ),
                        "writing": j_writing(
                            "Viết đoạn văn 6 câu kể về một mục tiêu cải thiện kỹ năng tiếng Nhật hoặc sức khỏe của bạn (nêu hiện trạng trước đây, 2 thói quen cố gắng duy trì bằng ようにする, và kết quả mong muốn bằng ようになる).",
                            "まえは まいあさ はやく おきられませんでした。でも、こんげつから よる じゅういちじに ねる ように しています。また、ねる まえに スマホを みない ように しています。むりを しなくても いいです が、まいにち つづける ことが たいせつ です。すこし ずつ あさ ろくじに おきられる ように なりました。",
                            [
                                "Dùng đúng ít nhất 1 dạng Thể Khả năng.",
                                "Phân biệt chuẩn xác 〜ようにしている (thói quen) và 〜ようになる (kết quả).",
                                "Không sai trợ từ が/を/に/で.",
                            ],
                            word_count_target="120-180 ký tự tiếng Nhật",
                        ),
                        "summary": [
                            "Bạn đã hoàn thành Unit 2.1 với Thể Khả năng, Tự/Tha động từ, 〜なくてもいい và 〜ようになる / 〜ようにする.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc bài 小さい ルール で 変わった 生活 và gạch dưới toàn bộ các động từ khả năng & thói quen.",
                                "Hoàn thành bài viết 6 câu theo đúng khung 3 phần: Trước đây → Quy tắc nhỏ → Kết quả.",
                            ],
                            "Mẫu kết hợp tự nhiên: むりを しなくても いいです が、まいにち つづける ことが たいせつ です。",
                            "Đọc to đoạn văn bạn viết và tự kiểm tra lại mọi dạng Thể Khả năng.",
                            ["Hiểu đúng tác giả kiên trì 3 tháng (三か月).", "Nắm chính xác 2 thói quen: đi cầu thang bộ & không ăn đồ ngọt sau 10 giờ tối."],
                            "Khép lại Unit 2.1 JLPT N4.",
                            "Unit 2.2 ứng dụng vào các tình huống sinh tồn thực tế tại Nhật: Nhà ga, Phòng khám, Bưu điện & Kanji Du lịch – Sức khỏe.",
                        ),
                    },
                    [
                        j_mcq("Trong bài đọc, tác giả đã đặt ra hai thói quen nhỏ nào?", ["Đi cầu thang bộ ở công ty và không ăn đồ ngọt sau 10 giờ tối", "Chạy bộ 2 tiếng mỗi sáng và ăn chay cả tuần", "Uống 3 cốc cà phê mỗi ngày và ngủ sau 12 giờ đêm", "Đến phòng gym mỗi ngày và không ăn cơm tối"], "Đi cầu thang bộ ở công ty và không ăn đồ ngọt sau 10 giờ tối", "Bài đọc nêu rõ: 「階段で 歩く ように しています」 và 「夜 十時 すぎに 甘い ものを 食べない ように しています」.", ex_type="reading_comprehension"),
                        j_mcq("Theo tác giả, điều gì là quan trọng nhất khi rèn luyện thói quen mới?", ["Không cần cố quá sức nhưng duy trì mỗi ngày", "Phải luyện tập thật nặng ngay từ ngày đầu", "Phải thuê huấn luyện viên riêng", "Chỉ cần tập vào cuối tuần"], "Không cần cố quá sức nhưng duy trì mỗi ngày", "Câu 5 nêu: 「無理 を しなくても いい です が、毎日 続ける こと が 大切 です」.", ex_type="reading_comprehension"),
                        j_order("Sắp xếp thành câu 'Đã có thể chạy nhanh hơn trước rất nhiều':", ["まえより", "ずっと", "はやく", "はしれる", "ように なりました。"], "Thể Khả năng はしれる + ように なりました diễn tả sự tiến bộ rõ rệt."),
                        j_fill("Điền từ Kanji đọc là 「かいだん」 (cầu thang bộ — viết bằng Hiragana):", ["かいだん"], "階段 (かいだん) = cầu thang bộ.", hint="4 chữ Hiragana bắt đầu bằng か"),
                    ],
                ),
            ],
            "unit_assessment": [
                j_mcq("[Đánh giá Unit 2.1 N4] Chọn câu dùng đúng Thể Khả năng và trợ từ:", ["はしで じょうずに たべられます。", "はしで じょうずに たべます られます。", "はしを じょうずに たべられます。", "はしで じょうずに たべれます か あります。"], "はしで じょうずに たべられます。", "Phương tiện/công cụ dùng 「で」, Thể Khả năng chuẩn của 食べる (Nhóm 2) là 食べられる."),
                j_mcq("[Đánh giá Unit 2.1 N4] Chọn cặp câu phân biệt ĐÚNG giữa 見える và 見られる:", ["まどから うみが みえます。／ この びじゅつかんで ゆうめいな えが みられます。", "まどから うみが みられます。／ この びじゅつかんで ゆうめいな えが みえます。", "まどから うみを みえます。／ この びじゅつかんで ゆうめいな えを みられます。", "まどから うみが みます。／ この びじゅつかんで ゆうめいな えが みえます。"], "まどから うみが みえます。／ この びじゅつかんで ゆうめいな えが みられます。", "Tự đập vào mắt dùng 見える; có điều kiện/cơ hội thưởng thức dùng 見られる."),
                j_fill("[Đánh giá Unit 2.1 N4] Điền 4 chữ Hiragana cho câu 'không cần cởi giày cũng được': くつを ぬが ___ も いいです。", ["なくて"], "ぬがない bỏ い + くても いいです = ぬがなくても いいです.", hint="3 chữ Hiragana nối giữa ぬが và も"),
            ],
        },
        # =====================================================================
        # UNIT 2.2: STATION LISTENING, CLINIC/POST OFFICE & KANJI GROUP 3 (5 LESSONS)
        # =====================================================================
        {
            "title": "Unit 2.2: Di chuyển Nhà ga, Phòng khám – Bưu điện & Kanji Giao thông – Sức khỏe",
            "description": "Nghe hiểu nhà ga, xử lý tình huống khám bệnh/bưu điện, mẫu 〜すぎる・〜やすい・〜にくい và Kanji N4 Nhóm 3.",
            "lessons": [
                j_lesson(
                    "ja-n4-p18-listening-station",  # PRESERVED LEGACY SLUG
                    "Bài 2.6: Nghe hiểu Thực tế tại Nhà ga — Chuyển tuyến, Trễ tàu & Hỏi Nhân viên",
                    "listening",
                    "Nghe hiểu thông báo loa nhà ga và hội thoại hỏi chuyển tàu (乗り換え), số sân ga (番線), tàu tốc hành/thường và thời gian di chuyển.",
                    {
                        "introduction": (
                            "Hệ thống tàu điện Nhật Bản cực kỳ tiện lợi nhưng nhiều tuyến, nhiều loại tàu (各駅停車 tàu thường, 快速 tàu nhanh, "
                            "急行 tàu tốc hành) và cửa đổi tàu. Bài học này rèn kỹ năng nghe sống còn tại nhà ga trình độ JLPT N4."
                        ),
                        "learning_objectives": [
                            "Nghe hiểu chính xác số sân ga (〜番線), ga chuyển tuyến (〜で 乗り換える) và loại tàu không dừng ở ga nhỏ.",
                            "Nghe hiểu thông báo tàu trễ (遅れる) và thay đổi sân ga đột xuất.",
                            "Phản xạ hỏi nhân viên nhà ga cách đi và ga chuyển tàu bằng tiếng Nhật lịch sự.",
                        ],
                        "vocabulary": [
                            j_vocab("乗り換える", "のりかえる", "", "verb", "chuyển tàu / đổi tuyến", "しんじゅくで ちゅうおうせんに のりかえて ください。", "Xin hãy chuyển sang tuyến Chuo ở ga Shinjuku."),
                            j_vocab("番線", "ばんせん", "", "noun", "sân ga số ...", "でんしゃは さんばんせん から でます。", "Tàu khởi hành từ sân ga số 3."),
                            j_vocab("急行", "きゅうこう", "", "noun", "tàu tốc hành", "きゅうこうは つぎの えきに とまりません。", "Tàu tốc hành không dừng ở ga tiếp theo."),
                            j_vocab("各駅停車", "かくえきていしゃ", "", "noun", "tàu thường (dừng mọi ga)", "かくえきていしゃに のって ください。", "Xin hãy đi tàu thường."),
                            j_vocab("遅れる", "おくれる", "", "verb", "bị trễ / chậm giờ", "あめの ため、でんしゃが じゅっぷん おくれています。", "Do mưa nên tàu bị trễ 10 phút."),
                            j_vocab("切符", "きっぷ", "", "noun", "vé tàu", "けんばいきで きっぷを かいます。", "Tôi mua vé ở máy bán vé tự động."),
                        ],
                        "listening": j_listening(
                            [
                                "【えきの アナウンス】まもなく、さんばんせん に きゅうこう でんしゃ が まいります。この でんしゃ は さくら えき には とまりません。さくら えき へ いかれる かた は、つぎ の よんばんせん の ふつう でんしゃ に おのり ください。",
                                "【えきいん との かいわ】",
                                "みん：すみません。さくら えき へ いきたい のです が、さんばんせん の でんしゃ に のっても いいですか。",
                                "えきいん：いいえ、さんばんせん は きゅうこう ですから、さくら えき に とまりません。よんばんせん の ふつう でんしゃ に のって ください。あと ごふん で きます よ。",
                                "みん：わかりました。ありがとうございます！",
                            ],
                            [
                                "[Thông báo nhà ga] Sắp có tàu tốc hành tiến vào sân ga số 3. Chuyến tàu này KHÔNG dừng ở ga Sakura. Quý khách đi ga Sakura vui lòng lên tàu thường ở sân ga số 4 tiếp theo.",
                                "[Hội thoại với nhân viên] Minh: Xin lỗi, tôi muốn đến ga Sakura, tôi đi tàu ở sân ga số 3 được không ạ? Nhân viên: Không, sân ga số 3 là tàu tốc hành nên không dừng ở ga Sakura. Bạn hãy đi tàu thường ở sân ga số 4 nhé. 5 phút nữa tàu sẽ đến đấy. Minh: Tôi hiểu rồi. Cảm ơn anh!",
                            ],
                            "Chú ý thông tin then chốt ở nhà ga: Loại tàu (きゅうこう vs ふつう) + Có dừng ở ga đích không (とまる/とまらない) + Số sân ga (ばんせん).",
                            ["さんばんせん (sân ga số 3)", "とまりません (không dừng lại)", "のりかえる (chuyển tuyến)"],
                        ),
                        "speaking": j_speaking(
                            "Hỏi nhân viên nhà ga cách đi đến ga Sakura (có phải chuyển tàu không, đi ở sân ga số mấy).",
                            "すみません。さくら えき へ いきたい のです が、どの ばんせん から のれば いいですか。のりかえが ひつよう です か。",
                            [
                                "Đọc rõ âm ngắt trong きっぷ (vé) và âm trường âm trong きゅうこう (tàu tốc hành).",
                                "Luyện cách mở đầu lịch sự 「〜へ いきたい のですが…」 khi nhờ nhân viên hỗ trợ.",
                            ],
                        ),
                        "summary": [
                            "Tại nhà ga Nhật, luôn kiểm tra hai điều: Số sân ga (番線) và loại tàu có dừng ở ga đích (止まる) không.",
                            "Mẫu mở đầu nhờ giúp đỡ tự nhiên bậc N4: 「〜たい のですが、…」 (Tôi muốn ..., không biết ...).",
                        ],
                        **j_pedagogy(
                            [
                                "Nghe thông báo loa nhà ga 2 lần và điền bảng: Sân ga 3 (loại tàu / dừng Sakura?) vs Sân ga 4 (loại tàu / mấy phút tới?).",
                                "Tập nói câu nhờ nhân viên nhà ga chỉ sân ga.",
                            ],
                            "Bẫy kinh điển nhà ga Nhật: Lên nhầm tàu tốc hành (急行) sẽ chạy thẳng qua các ga nhỏ (止まりません).",
                            "Tự tập nghe và nhắc lại lời chỉ dẫn của nhân viên nhà ga ở tốc độ 1.0x.",
                            ["Chốt đúng sân ga số 4 (よんばんせん) cho ga Sakura.", "Nhớ thời gian chờ tàu thường là 5 phút (あと ごふん)."],
                            "Chuyển sang kỹ năng giao tiếp sinh tồn thực tế tại Nhật ở Unit 2.2.",
                            "Bài 2.7 xử lý tình huống phòng khám, bưu điện và bộ 3 mẫu 〜すぎる / 〜やすい / 〜にくい.",
                        ),
                    },
                    [
                        j_mcq("Để đến ga Sakura, Minh cần lên chuyến tàu nào?", ["Tàu thường ở sân ga số 4", "Tàu tốc hành ở sân ga số 3", "Chuyển sang xe buýt ngoài cửa Đông", "Đi tàu tốc hành rồi quay ngược lại"], "Tàu thường ở sân ga số 4", "Nhân viên chỉ rõ: 「よんばんせん の ふつう でんしゃ に のって ください」 vì sân ga 3 là tàu tốc hành không dừng ở Sakura.", ex_type="listening_comprehension"),
                        j_mcq("Bao lâu nữa thì chuyến tàu thường ở sân ga số 4 sẽ tới?", ["5 phút nữa (あと ごふん)", "10 phút nữa (あと じゅっぷん)", "15 phút nữa (あと じゅうごふん)", "Đã chạy mất rồi"], "5 phút nữa (あと ごふん)", "Nhân viên nói: 「あと ごふん で きます よ」.", ex_type="listening_comprehension"),
                        j_order("Sắp xếp thành câu 'Xin hãy chuyển tàu ở ga Shinjuku':", ["しんじゅく", "えきで", "ちゅうおうせんに", "のりかえて ください。"], "Trật tự chuẩn: Nơi chuyển (しんじゅくえきで) + Tuyến đích (ちゅうおうせんに) + のりかえて ください。."),
                        j_fill("Điền động từ nghĩa là 'chuyển tàu / đổi tuyến' (Hiragana, dạng từ điển):", ["のりかえる"], "乗り換える (のりかえる) là động từ thiết yếu nhất khi đi tàu điện ở Nhật.", hint="5 chữ Hiragana bắt đầu bằng のり"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u4-l2-clinic-errands-grammar",
                    "Bài 2.7: Phòng khám, Bưu điện & Mẫu câu 〜すぎる / 〜やすい / 〜にくい",
                    "grammar",
                    "Mô tả triệu chứng sức khỏe, gửi bưu kiện và sử dụng chính xác 3 hậu tố nối thân động từ/tính từ: 〜すぎる (quá mức), 〜やすい (dễ), 〜にくい (khó).",
                    {
                        "introduction": (
                            "Ba hậu tố 「〜すぎる」, 「〜やすい」, 「〜にくい」 cực kỳ tiện lợi trong cả giao tiếp hàng ngày lẫn bài thi N4. "
                            "Chỉ cần nối trực tiếp sau thân động từ (Vます bỏ ます) hoặc thân tính từ, bạn có thể nói rõ lý do bị ốm "
                            "(ăn quá nhiều, làm việc quá sức) hoặc nhận xét đồ vật (dễ dùng, khó đọc)."
                        ),
                        "learning_objectives": [
                            "Dùng 「Vます(bỏ ます) / い-adj(bỏ い) / な-adj + すぎる」 diễn đạt mức độ vượt quá giới hạn (ăn quá no, áo quá to, phòng quá yên tĩnh).",
                            "Dùng 「Vます(bỏ ます) + やすい」 (dễ làm / dễ xảy ra) và 「Vます(bỏ ます) + にくい」 (khó làm / khó xảy ra).",
                            "Mô tả triệu chứng cơ bản khi đi khám bệnh (đau đầu, sốt, đau họng) và thủ tục gửi hàng bưu điện.",
                        ],
                        "vocabulary": [
                            j_vocab("熱がある", "ねつがある", "", "expression", "bị sốt", "きのうの よるから ねつが あります。", "Từ tối qua tôi bị sốt."),
                            j_vocab("喉が痛い", "のどがいたい", "", "expression", "đau họng", "かぜを ひいて、のどが いたい です。", "Bị cảm nên tôi bị đau họng."),
                            j_vocab("食べすぎる", "たべすぎる", "", "verb", "ăn quá nhiều", "きのう たべすぎて、おなかが いたい です。", "Hôm qua ăn quá nhiều nên hôm nay đau bụng."),
                            j_vocab("分かりやすい", "わかりやすい", "", "i-adjective", "dễ hiểu", "この せつめいは とても わかりやすい です。", "Lời giải thích này rất dễ hiểu."),
                            j_vocab("読みにくい", "よみにくい", "", "i-adjective", "khó đọc", "じが ちいさすぎて、よみにくい です。", "Chữ nhỏ quá nên khó đọc."),
                            j_vocab("小包", "こづつみ", "", "noun", "bưu kiện / gói hàng", "ベトナムへ こづつみを おくりたい です。", "Tôi muốn gửi bưu kiện về Việt Nam."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Bộ 3 hậu tố N4: 〜すぎる (quá...) · 〜やすい (dễ...) · 〜にくい (khó...)",
                                "Vます / い-adj(bỏ い) / な-adj + すぎる (Nhóm 2) | Vます + やすい / にくい (tính từ đuôi い)",
                                "Lưu ý ngoại lệ với すぎる: tính từ いい đổi gốc thành よすぎる (quá tốt), còn ない đổi thành なさすぎる (quá ít/không có). Bản thân 〜すぎる là động từ Nhóm 2 (すぎます/すぎた), còn 〜やすい và 〜にくい là tính từ đuôi い (やすかった, にくくない).",
                                [
                                    "この くつは あるきやすい です。(Đôi giày này rất dễ đi bộ.)",
                                    "この みちは くるまが おおくて、わたりにくい です。(Đường này nhiều ô tô nên khó băng qua.)",
                                    "しごとを しすぎて、つかれました。(Làm việc quá sức nên tôi bị mệt.)",
                                ],
                                [
                                    "Lỗi thường gặp: giữ nguyên đuôi い trước すぎる (たかいすぎる) → Đúng: bỏ い → たかすぎる.",
                                    "Lỗi thường gặp: dùng 「〜やすい」 với tính từ → Đúng: 〜やすい và 〜にくい CHỈ gắn sau thân động từ (Vます bỏ ます).",
                                ],
                            )
                        ],
                        "summary": [
                            "〜すぎる = quá mức (gắn sau Vます, い-adj bỏ い, な-adj); riêng いい → よすぎる.",
                            "〜やすい (dễ) / 〜にくい (khó) = chỉ gắn sau thân động từ Vます, chia như tính từ đuôi い.",
                        ],
                        **j_pedagogy(
                            [
                                "Ghép すぎる với 3 loại từ: 飲みます→飲みすぎる, 高い→高すぎる, 静か→静かすぎる.",
                                "Ghép やすい và にくい với 4 động từ: 使う, 読む, 書く, 歩く.",
                            ],
                            "Mẫu kết hợp cực tự nhiên: この じしょは じが おおきくて、みやすい です。(Quyển từ điển này chữ to nên dễ nhìn).",
                            "Viết 2 câu mô tả triệu chứng bị cảm (ví dụ thức khuya quá / uống đồ lạnh quá) dùng 〜すぎて.",
                            ["Luôn bỏ い của tính từ đuôi い trước すぎる.", "Không gắn やすい/にくい vào danh từ hay tính từ."],
                            "Mở rộng tình huống thực tế sau Bài 2.6 Nhà ga.",
                            "Bài 2.8 học 14 chữ Kanji N4 Nhóm 3 về Giao thông và Sức khỏe.",
                        ),
                    },
                    [
                        j_mcq("Chọn câu ĐÚNG ngữ pháp diễn đạt 'Đôi giày này quá nhỏ nên khó đi':", ["この くつは ちいさすぎて、あるきにくい です。", "この くつは ちいさいすぎて、あるくにくい です。", "この くつは ちいさすぎて、あるきやすい です。", "この くつは ちいさいすぎて、あるきにくい です。"], "この くつは ちいさすぎて、あるきにくい です。", "Tính từ い bỏ い + すぎる (ちいさすぎる); động từ bỏ ます + にくい (あるきにくい)."),
                        j_mcq("Chọn dạng đúng của tính từ 「いい」 (tốt) khi kết hợp với 「すぎる」:", ["よすぎる", "いいすぎる", "いすぎる", "よくすぎる"], "よすぎる", "Ngoại lệ của すぎる: いい → よすぎる (quá tốt), ない → なさすぎる."),
                        j_order("Sắp xếp thành câu 'Lời giải thích của thầy rất dễ hiểu':", ["せんせいの", "せつめいは", "とても", "わかりやすい です。"], "分かりやすい (dễ hiểu) = 分かります bỏ ます + やすい."),
                        j_fill("Điền dạng ghép すぎる đúng của 「飲みます」 (uống — Hiragana, trước ました): きのう コーヒーを ___ ました。", ["のみすぎ"], "飲みます bỏ ます là のみ + すぎ(ます) → quá khứ là のみすぎました.", hint="4 chữ Hiragana gồm のみ và すぎ"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u4-l3-kanji-travel-health",
                    "Bài 2.8: Kanji N4 Nhóm 3 — Giao thông & Sức khỏe (旅・乗・降・発・着・急・病・院・薬・痛・体・頭・心・元)",
                    "vocabulary",
                    "Nhận diện và đọc chuẩn 14 chữ Kanji N4 xuất hiện trên bảng tàu điện, vé du lịch, phòng khám và đơn thuốc.",
                    {
                        "introduction": (
                            "14 chữ Kanji Nhóm 3 chia thành hai cụm sống còn khi sống tại Nhật: Cụm 1 là Giao thông – Du lịch "
                            "(旅・乗・降・発・着・急) và Cụm 2 là Y tế – Cơ thể – Tinh thần (病・院・薬・痛・体・頭・心・元)."
                        ),
                        "learning_objectives": [
                            "Đọc thành thạo biển tàu điện: 乗車 (lên xe), 降りる (xuống xe), 出発 (khởi hành), 到着 (đến nơi), 急行 (tàu tốc hành).",
                            "Đọc đúng biển bệnh viện và đơn thuốc: 病院 (bệnh viện), 病気 (bệnh tật), 薬局 (hiệu thuốc), 痛い (đau).",
                            "Đọc đúng nhóm cơ thể – tâm trạng: 体 (cơ thể), 頭 (đầu), 心 (trái tim/tấm lòng), 心配 (lo lắng), 元気 (khỏe mạnh).",
                        ],
                        "kanji_list": [
                            j_kanji("旅・乗・降", "du lịch / lên xe / xuống xe", "リョ・ジョウ・コウ", "たび・の(る)・お(りる)", ["旅行 (りょこう)", "乗る (のる)", "降りる (おりる)", "乗り換え (のりかえ)"], "Nhớ cặp trợ từ: 電車に 乗る (lên) ≠ 電車を 降りる (xuống)."),
                            j_kanji("発・着・急", "khởi hành / đến nơi / gấp", "ハツ・チャク・キュウ", "いそ(ぐ)", ["出発 (しゅっぱつ: xuất phát)", "到着 (とうちゃく: đến nơi)", "急行 (きゅうこう: tàu tốc hành)", "急ぐ (いそぐ)"], "Xuất hiện trên mọi màn hình sân bay và nhà ga."),
                            j_kanji("病・院", "bệnh / viện", "ビョウ・イン", "や(む)", ["病院 (びょういん: bệnh viện)", "病気 (びょうき: bệnh tật)", "入院 (にゅういん: nhập viện)"], "Nhớ びょういん (4 nhịp) khác びよういん (tiệm tóc, 5 nhịp)."),
                            j_kanji("薬・痛", "thuốc / đau nhức", "ヤク・ツウ", "くすり・いた(い)", ["薬 (くすり)", "薬局 (やっきょく: hiệu thuốc)", "痛い (いたい)", "頭痛 (ずつう: đau đầu)"], "薬 có bộ Thảo 艹 (cỏ cây) ở trên."),
                            j_kanji("体・頭", "cơ thể / cái đầu", "タイ・トウ/ズ", "からだ・あたま", ["体 (からだ)", "頭 (あたま)", "体操 (たいそう: thể dục)"], "体 gồm 亻(người) + 本(gốc) → thân thể con người."),
                            j_kanji("心・元", "trái tim / nguyên khí", "シン・ゲン", "こころ・もと", ["心配 (しんぱい: lo lắng)", "安心 (あんしん: yên tâm)", "元気 (げんき: khỏe mạnh)"], "Cặp đối nghĩa cảm xúc cực phổ biến: 心配 vs 安心."),
                        ],
                        "vocabulary": [
                            j_vocab("出発", "しゅっぱつ", "", "noun", "khởi hành / xuất phát", "ひこうきは くじに しゅっぱつします。", "Máy bay khởi hành lúc 9 giờ."),
                            j_vocab("到着", "とうちゃく", "", "noun", "đến nơi / hạ cánh", "じゅういちじに とうきょうへ とうちゃくします。", "11 giờ sẽ đến Tokyo."),
                            j_vocab("降りる", "おりる", "", "verb", "xuống (tàu/xe)", "つぎの えきで でんしゃを おります。", "Tôi xuống tàu ở ga tiếp theo."),
                            j_vocab("薬局", "やっきょく", "", "noun", "hiệu thuốc", "やっきょくで かぜぐすりを かいます。", "Tôi mua thuốc cảm ở hiệu thuốc."),
                            j_vocab("心配（な）", "しんぱい", "", "na-adjective", "lo lắng", "しんぱい しないで ください。", "Xin đừng lo lắng."),
                            j_vocab("安心", "あんしん", "", "noun", "yên tâm", "でんわが きて、あんしんしました。", "Nhận được điện thoại nên tôi yên tâm rồi."),
                        ],
                        "summary": [
                            "Cộng dồn Kanji N4 đến Bài 2.8: 28 + 14 = 42 chữ Kanji N4 cốt lõi.",
                            "Ghi nhớ bẫy trợ từ: 電車 に 乗る (lên tàu → に) vs 電車 を 降りる (xuống tàu → を).",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc nhanh cặp bảng điện sân bay/nhà ga: 出発 (しゅっぱつ) — 到着 (とうちゃく); 乗る — 降りる.",
                                "Đọc cặp tâm trạng trái nghĩa: 心配 (しんぱい) — 安心 (あんしん).",
                            ],
                            "Mẹo nhớ trợ từ di chuyển: Lên phương tiện bám vào nó (に 乗る); rời khỏi phương tiện tách ra (を 降りる).",
                            "Che cột Kana và đọc 6 từ ghép: 出発, 到着, 病院, 薬局, 心配, 安心.",
                            ["Không dùng trợ từ に cho động từ 降りる (đúng: 電車を 降りる).", "Đọc đúng âm ngắt trong 出発 (しゅっぱつ) và 薬局 (やっきょく)."],
                            "Tiếp nối 28 chữ Kanji N4 Nhóm 1–2.",
                            "Bài 2.9 luyện nghe hội thoại khám bệnh và gửi bưu kiện thực tế.",
                        ),
                    },
                    [
                        j_mcq("Cặp từ Kanji 「出発」 và 「到着」 trên bảng điện nhà ga có nghĩa và cách đọc lần lượt là:", ["しゅっぱつ (khởi hành) và とうちゃく (đến nơi)", "とうちゃく (khởi hành) và しゅっぱつ (đến nơi)", "きゅうこう (tàu nhanh) và のりかえ (đổi tàu)", "しんぱい (lo lắng) và あんしん (yên tâm)"], "しゅっぱつ (khởi hành) và とうちゃく (đến nơi)", "出発 (しゅっぱつ) = xuất phát/khởi hành; 到着 (とうちゃく) = đến nơi."),
                        j_mcq("Chọn cặp trợ từ ĐÚNG cho 'lên tàu điện' và 'xuống tàu điện':", ["でんしゃ に のる / でんしゃ を おりる", "でんしゃ を のる / でんしゃ に おりる", "でんしゃ で のる / でんしゃ へ おりる", "でんしゃ へ のる / でんしゃ で おりる"], "でんしゃ に のる / でんしゃ を おりる", "Lên phương tiện dùng 「に 乗る」; xuống phương tiện dùng 「を 降りる」."),
                        j_match("Nối từ Kanji N4 Nhóm 3 với cách đọc Kana chính xác:", {"薬局": "やっきょく", "心配": "しんぱい", "安心": "あんしん", "体": "からだ"}, "薬局=やっきょく, 心配=しんぱい, 安心=あんしん, 体=からだ."),
                        j_fill("Viết cách đọc Hiragana của từ 「痛い」 (đau nhức):", ["いたい"], "痛(いた) + い = いたい.", hint="3 chữ Hiragana bắt đầu bằng い"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u4-l4-clinic-post-listening",
                    "Bài 2.9: Nghe hiểu Hội thoại Phòng khám & Gửi bưu kiện Bưu điện",
                    "listening",
                    "Nghe hiểu hai tình huống dịch vụ thiết yếu: lời dặn uống thuốc của bác sĩ tại phòng khám và tư vấn cước phí/thời gian gửi bưu kiện tại bưu điện.",
                    {
                        "introduction": (
                            "Hiểu chính xác hướng dẫn uống thuốc (sau bữa ăn, mấy lần/ngày, điều cần kiêng) và chọn phương thức gửi hàng "
                            "(đường hàng không 航空便 vs đường biển 船便) là những kỹ năng nghe ứng dụng cực cao ở trình độ N4."
                        ),
                        "learning_objectives": [
                            "Nghe nắm chính xác liều lượng thuốc (1 ngày mấy lần, trước hay sau ăn) và lưu ý nghỉ ngơi từ bác sĩ.",
                            "Nghe so sánh thời gian giao hàng và cước phí giữa gửi đường hàng không và gửi đường biển.",
                            "Luyện phản xạ nói yêu cầu tại phòng khám và bưu điện.",
                        ],
                        "vocabulary": [
                            j_vocab("食後", "しょくご", "", "noun", "sau bữa ăn", "この くすりは しょくごに のんで ください。", "Thuốc này xin hãy uống sau bữa ăn."),
                            j_vocab("航空便", "こうくうびん", "", "noun", "chuyển phát đường hàng không", "こうくうびんで おくると いつかで つきます。", "Gửi đường hàng không thì 5 ngày là tới."),
                            j_vocab("船便", "ふなびん", "", "noun", "chuyển phát đường biển", "ふなびんは やすい です が、じかんが かかります。", "Đường biển rẻ nhưng mất nhiều thời gian."),
                            j_vocab("お大事に", "おだいじに", "", "expression", "chúc bạn mau khỏe (nói với người ốm)", "きょうは ゆっくり やすんで ください。おだいじに。", "Hôm nay hãy nghỉ ngơi nhé. Chúc mau khỏe."),
                        ],
                        "listening": j_listening(
                            [
                                "【かいわ 1：びょういんで】",
                                "いしゃ：どう しました か。",
                                "みん：きのうから のどが いたくて、すこし ねつも あります。",
                                "いしゃ：かぜ ですね。くすりを だして おきます。いちにち さんかい、しょくごに のんで ください。きょうは おふろに はいらない ほうが いいです よ。おだいじに。",
                                "【かいわ 2：ゆうびんきょくで】",
                                "らん：すみません。この こづつみを ベトナムへ おくりたい のですが。",
                                "てんいん：こうくうびん ですと にせんえんで、いっしゅうかん ぐらい かかります。ふなびん は せんえん です が、いっかげつ かかります。",
                                "らん：いそぎます から、こうくうびん で おねがいします。",
                            ],
                            [
                                "[Hội thoại 1: Tại phòng khám] Bác sĩ: Bạn bị làm sao? Minh: Từ hôm qua tôi đau họng và hơi sốt. Bác sĩ: Bị cảm rồi. Tôi kê sẵn thuốc nhé. Hãy uống ngày 3 lần sau bữa ăn. Hôm nay không nên tắm bồn nhé. Chúc mau khỏe.",
                                "[Hội thoại 2: Tại bưu điện] Lan: Xin lỗi, tôi muốn gửi bưu kiện này về Việt Nam ạ. Nhân viên: Đường hàng không thì 2.000 yên, mất khoảng 1 tuần. Đường biển thì 1.000 yên nhưng mất 1 tháng. Lan: Vì tôi cần gấp nên nhờ anh gửi đường hàng không ạ.",
                            ],
                            "Ở Hội thoại 1 chú ý 3 con số/quy định của bác sĩ (ngày 3 lần, sau ăn, không tắm bồn). Ở Hội thoại 2 đối chiếu bảng Giá – Thời gian giữa 航空便 và 船便.",
                            ["いちにち さんかい、しょくごに", "おふろに はいらない ほうが いい", "こうくうびん vs ふなびん"],
                        ),
                        "speaking": j_speaking(
                            "Đóng vai bệnh nhân nói với bác sĩ triệu chứng của bạn (đau đầu, hơi sốt từ hôm qua) và hỏi cách uống thuốc.",
                            "せんせい、きのうから あたまが いたくて、すこし ねつも あります。この くすりは いつ のめば いいですか。",
                            [
                                "Đọc rõ liên kết い-adj bỏ い + くて: いたくて (đau và...).",
                                "Phát âm chính xác cụm 「おだいじに」 khi hỏi thăm người đang bị ốm.",
                            ],
                        ),
                        "summary": [
                            "Khi ai đó bị ốm, câu chúc chuẩn lịch sự là 「お大事に」 (おだいじに — Chúc mau khỏe).",
                            "Gửi hàng quốc tế: 航空便 (こうくうびん — đường bay, nhanh) ≠ 船便 (ふなびん — đường biển, rẻ).",
                        ],
                        **j_pedagogy(
                            [
                                "Nghe Hội thoại 1 và ghi đơn hướng dẫn thuốc gồm: Liều dùng, Thời điểm uống, Điều cần tránh.",
                                "Nghe Hội thoại 2 và so sánh bảng giá/thời gian hai gói gửi hàng.",
                            ],
                            "Cụm lịch sự tại quầy dịch vụ: 「〜ですと」 (nếu dùng gói ... thì — dạng lịch sự của 〜と).",
                            "Tự đóng vai khách hàng gửi 1 gói quà về Việt Nam và chọn hình thức gửi phù hợp.",
                            ["Bắt đúng thời điểm uống thuốc là sau bữa ăn (しょくごに), 3 lần/ngày.", "Nhận ra Lan chọn đường hàng không 2.000 yên vì cần gấp."],
                            "Áp dụng từ vựng và Kanji Bài 2.7–2.8 vào kỹ năng nghe thực chiến.",
                            "Bài 2.10 đọc hướng dẫn đi lại và viết tin nhắn xin nghỉ phép để khép lại Chương 2 N4.",
                        ),
                    },
                    [
                        j_mcq("Trong Hội thoại 1, bác sĩ dặn Minh uống thuốc như thế nào và kiêng gì hôm nay?", ["Uống ngày 3 lần sau bữa ăn, hôm nay không nên tắm bồn", "Uống ngày 2 lần trước bữa ăn, không nên ăn cơm", "Uống ngày 1 lần buổi tối, nên tập thể dục nhẹ", "Uống ngày 3 lần trước bữa ăn, nên đi tắm nước nóng"], "Uống ngày 3 lần sau bữa ăn, hôm nay không nên tắm bồn", "Bác sĩ dặn: 「いちにち さんかい、しょくごに のんで ください。きょうは おふろに はいらない ほうが いいです」.", ex_type="listening_comprehension"),
                        j_mcq("Trong Hội thoại 2, Lan quyết định chọn cách gửi nào và mất khoảng bao lâu?", ["Đường hàng không (こうくうびん) — khoảng 1 tuần", "Đường biển (ふなびん) — khoảng 1 tháng", "Đường hàng không — khoảng 1 tháng", "Đường biển — khoảng 1 tuần"], "Đường hàng không (こうくうびん) — khoảng 1 tuần", "Lan nói: 「いそぎます から、こうくうびん で おねがいします」 (2.000 yên, mất khoảng 1 tuần).", ex_type="listening_comprehension"),
                        j_tf("Đúng hay Sai: Câu 「お大事に (おだいじに)」 dùng để chúc mừng sinh nhật bạn bè.", False, "Sai. 「お大事に」 dùng để chúc người đang bị ốm/bị thương mau hồi phục sức khỏe."),
                        j_fill("Điền từ nghĩa là 'sau bữa ăn' xuất hiện trong lời dặn của bác sĩ (Hiragana):", ["しょくご"], "食後 (しょくご) = sau bữa ăn; 食前 (しょくぜん) = trước bữa ăn.", hint="4 chữ Hiragana bắt đầu bằng しょ"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u4-l5-travel-notice-reading-writing",
                    "Bài 2.10: Đọc Hướng dẫn Đi lại & Viết Tin nhắn Xin nghỉ phép (Tổng kết Chương 2 N4)",
                    "reading",
                    "Đọc hiểu email hướng dẫn đến địa điểm sự kiện bằng tàu điện và viết tin nhắn/email lịch sự xin nghỉ học do bị ốm.",
                    {
                        "introduction": (
                            "Viết email xin phép nghỉ học/nghỉ làm hoặc thay đổi lịch hẹn là kỹ năng thực tế cực kỳ cần thiết "
                            "khi học tập và làm việc trong môi trường Nhật Bản. Bài học tổng kết toàn bộ kiến thức Chương 2 N4."
                        ),
                        "learning_objectives": [
                            "Đọc hiểu email hướng dẫn lộ trình tàu điện có chuyển tuyến, lối ra và mốc nhận diện đường đi.",
                            "Nắm cấu trúc chuẩn một email/tin nhắn xin nghỉ phép lịch sự bằng tiếng Nhật.",
                            "Viết tin nhắn 5–6 câu báo ốm xin nghỉ buổi học hôm nay và hẹn nộp bài tập hôm sau.",
                        ],
                        "vocabulary": [
                            j_vocab("連絡する", "れんらくする", "", "verb", "liên lạc / thông báo", "おくれる ときは はやく れんらくして ください。", "Khi bị trễ xin hãy liên lạc sớm."),
                            j_vocab("欠席する", "けっせきする", "", "verb", "vắng mặt / nghỉ (học, họp)", "びょうきの ため、きょうの じゅぎょうを けっせきします。", "Vì bị ốm nên tôi xin nghỉ tiết học hôm nay."),
                            j_vocab("ご迷惑", "ごめいわく", "", "noun", "sự phiền hà", "ごめいわくを おかけして すみません。", "Xin lỗi vì đã gây phiền hà."),
                            j_vocab("案内", "あんない", "", "noun", "hướng dẫn / chỉ dẫn", "かいじょうまでの あんないを おくります。", "Tôi gửi hướng dẫn đường đến địa điểm."),
                        ],
                        "reading": j_reading(
                            "件名（けんめい）：あした の 交流会（こうりゅうかい）会場 への 案内\n"
                            "みなさん、こんにちは。\n"
                            "あした の 会場 は「みどり センター」の 三階 です。\n"
                            "最寄り（もより）の 駅 は さくら駅 です が、急行 電車 は 止まりません ので、普通 電車 に 乗って ください。\n"
                            "さくら駅 で 降りたら、東口 から 出て まっすぐ 五分 ほど 歩いて ください。\n"
                            "大きい 薬局 の 隣 に 白い ビル が 見えます。そこ が みどり センター です。\n"
                            "もし 遅れる とき や 欠席する とき は、午前 九時 まで に メール で 連絡して ください。",
                            "Tiêu đề: Hướng dẫn đường đến địa điểm buổi giao lưu ngày mai. Chào mọi người, Địa điểm ngày mai là tầng 3 Trung tâm Midori. Ga gần nhất là ga Sakura nhưng tàu tốc hành không dừng, vì vậy xin hãy đi tàu thường. Sau khi xuống ở ga Sakura, hãy đi ra từ Cửa Đông và đi bộ thẳng khoảng 5 phút. Bên cạnh hiệu thuốc lớn sẽ nhìn thấy một tòa nhà trắng — đó là Trung tâm Midori. Nếu đến muộn hoặc vắng mặt, xin hãy liên lạc qua email trước 9 giờ sáng.",
                            title="Email thực tế Chương 2 N4: 会場への 案内",
                            reading_questions=[
                                "Xác định các mốc đường đi từ ga Sakura đến tầng 3 Trung tâm Midori.",
                                "Tìm hạn chót và cách thức liên lạc nếu cần xin nghỉ hoặc báo muộn.",
                            ],
                        ),
                        "writing": j_writing(
                            "Viết một tin nhắn/email lịch sự (5–6 câu) gửi cô Yamada xin phép nghỉ lớp tiếng Nhật hôm nay vì bị sốt và đau họng từ tối qua, báo sẽ đi khám bệnh và nộp bài tập vào thứ Tư.",
                            "やまだ先生、おはようございます。みんです。きのうの よるから ねつが あって、のどが いたい です。びょういんへ いきます から、きょうの じゅぎょうを やすませて ください。レポートは すいようびに ていしゅつします。よろしく おねがいします。",
                            [
                                "Ghi rõ người nhận, người gửi và lời chào mở đầu.",
                                "Nêu rõ lý do sức khỏe (sốt/đau họng) và đề nghị xin nghỉ lịch sự.",
                                "Nêu phương án xử lý bài tập/công việc tiếp theo.",
                            ],
                            word_count_target="100-160 ký tự tiếng Nhật",
                        ),
                        "summary": [
                            "Bạn đã hoàn thành Chương 2 N4: Thể Khả năng, Tự/Tha động từ, 〜すぎる/〜やすい/〜にくい, Nhà ga, Phòng khám, Bưu điện và 42 Kanji N4.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc email hướng dẫn 会場への 案内 và vẽ sơ đồ chỉ đường trong 20 giây.",
                                "Viết email xin nghỉ học theo đúng 4 bước chuẩn văn hóa Nhật.",
                            ],
                            "Khung email xin nghỉ chuẩn Nhật: Chào + Tên mình → Lý do ngắn gọn → Xin nghỉ/muộn → Kế hoạch bù bài + Cảm ơn.",
                            "Tự rà soát email vừa viết xem đã đủ thông tin ngày nghỉ và cách nộp bài chưa.",
                            ["Phân biệt ga đích là Sakura và cần đi tàu thường.", "Bắt đúng hạn báo nghỉ là trước 9 giờ sáng (午前九時までに)."],
                            "Khép lại toàn bộ Chương 2 JLPT N4.",
                            "Chương 3 chinh phục hệ thống 4 Câu điều kiện (と・ば・たら・なら), Nguyên nhân – Tương phản và Lời khuyên – Nghĩa vụ.",
                        ),
                    },
                    [
                        j_mcq("Theo email hướng dẫn, sau khi xuống tàu ở ga Sakura cần đi lối nào?", ["Ra Cửa Đông, đi thẳng 5 phút, tòa nhà trắng cạnh hiệu thuốc lớn", "Ra Cửa Tây, bắt xe buýt 10 phút tới bệnh viện", "Đổi sang tàu tốc hành để đến Trung tâm Midori", "Đi thẳng vào tầng 1 hiệu thuốc lớn"], "Ra Cửa Đông, đi thẳng 5 phút, tòa nhà trắng cạnh hiệu thuốc lớn", "Email nêu rõ: 「東口 から 出て まっすぐ 五分 ほど 歩いて ください。大きい 薬局 の 隣 に 白い ビル が 見えます」.", ex_type="reading_comprehension"),
                        j_mcq("Nếu bị muộn hoặc vắng mặt, người tham dự cần làm gì?", ["Gửi email liên lạc trước 9 giờ sáng", "Gọi điện cho nhân viên nhà ga", "Nhờ bạn cùng lớp báo vào buổi chiều", "Không cần báo trước"], "Gửi email liên lạc trước 9 giờ sáng", "Câu cuối viết: 「午前 九時 まで に メール で 連絡して ください」.", ex_type="reading_comprehension"),
                        j_order("Sắp xếp thành câu 'Khi đến muộn xin hãy liên lạc sớm':", ["おくれる", "ときは", "はやく", "れんらくして ください。"], "Trật tự chuẩn: Mệnh đề thời điểm (おくれる ときは) + Trạng từ (はやく) + Yêu cầu."),
                        j_fill("Điền từ nghĩa là 'liên lạc / thông báo' xuất hiện trong email (Hiragana, trước する):", ["れんらく"], "連絡 (れんらく) + する = れんらくする (liên lạc).", hint="4 chữ Hiragana bắt đầu bằng れ"),
                    ],
                ),
            ],
            "unit_assessment": [
                j_mcq("[Đánh giá Unit 2.2 N4] Chọn câu ĐÚNG ngữ pháp diễn tả 'Quyển sách này chữ to nên dễ đọc':", ["この ほんは じが おおきくて、よみやすい です。", "この ほんは じが おおきすぎて、よみやすい です。", "この ほんは じが おおきくて、よむやすい です。", "この ほんは じが おおきくて、よみにくい です。"], "この ほんは じが おおきくて、よみやすい です。", "Thân động từ 読み(ます) + やすい = よみやすい (dễ đọc)."),
                j_mcq("[Đánh giá Unit 2.2 N4] Chọn câu đúng về nhà ga và tàu điện:", ["きゅうこうは 小さい えきに とまりません から、ふつう でんしゃに のって ください。", "きゅうこうは 小さい えきを とまりません から、ふつう でんしゃを のって ください。", "きゅうこうは 小さい えきで とまりません から、ふつう でんしゃで のって ください。", "きゅうこうは 小さい えきに おります から、ふつう でんしゃに のって ください。"], "きゅうこうは 小さい えきに とまりません から、ふつう でんしゃに のって ください。", "Dừng ở ga dùng 「えきに 止まる」; lên tàu dùng 「でんしゃに 乗る」."),
                j_fill("[Đánh giá Unit 2.2 N4] Viết cách đọc Hiragana của từ 「到着」 (đến nơi):", ["とうちゃく"], "到(とう) + 着(ちゃく) = とうちゃく.", hint="5 chữ Hiragana bắt đầu bằng とう"),
            ],
        },
    ],
    "chapter_assessment": [
        j_mcq("[Kiểm tra Chương 2 N4] Chọn câu ĐÚNG hoàn toàn về Thể Khả năng và Tự/Tha động từ:", ["あたらしい メガネを かけて、こくばんの じが よく みえる ように なりました。", "あたらしい メガネを かけて、こくばんの じを よく みられる ように なりました。", "あたらしい メガネを かけて、こくばんの じが よく みえる ように しました。", "あたらしい メガネを かけて、こくばんの じを よく みえます ように なりました。"], "あたらしい メガネを かけて、こくばんの じが よく みえる ように なりました。", "Nhìn rõ tự nhiên qua kính dùng が + 見える; kết quả biến đổi dùng ように なりました."),
        j_mcq("[Kiểm tra Chương 2 N4] Chọn câu ĐÚNG cho cặp 「〜なくてもいい」 và 「〜すぎる」:", ["まだ はやい ですから、いそがなくても いいです。はしりすぎると つかれます よ。", "まだ はやい ですから、いそいでは いけません。はしるすぎると つかれます よ。", "まだ はやい ですから、いそがない いいです。はしりすぎるて つかれます よ。", "まだ はやい ですから、いそがなくても なりません。はしりすぎると つかれます よ。"], "まだ はやい ですから、いそがなくても いいです。はしりすぎると つかれます よ。", "いそがなくてもいい (không cần vội) + はしりすぎる (chạy quá sức)."),
        j_mcq("[Kiểm tra Chương 2 N4] Chọn câu dùng đúng hậu tố 「〜にくい」 (khó...):", ["この ペンは ほそすぎて、すこし かきにくい です。", "この ペンは ほそいすぎて、すこし かくにくい です。", "この ペンは ほそすぎて、すこし かきやすい です。", "この ペンは ほそすぎて、すこし かきにくくて です。"], "この ペンは ほそすぎて、すこし かきにくい です。", "ほそい bỏ い + すぎる (ほそすぎて) + かき(ます) + にくい (かきにくい)."),
        j_fill("[Kiểm tra Chương 2 N4] Chia động từ 「使う」 (sử dụng) sang Thể Khả năng lịch sự (Hiragana, trước ます):", ["つかえ"], "使う (Nhóm 1 đuôi う → え) → つかえる → lịch sự つかえます (bỏ ます là つかえ).", hint="3 chữ Hiragana bắt đầu bằng つか"),
    ],
}
