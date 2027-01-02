"""JLPT N4 Master Curriculum — Module 1: Plain Form, Nominalization, Relative Clauses & Expanded て-Form.

Structure: 2 Units × 5 Lessons = 10 Full Master Lessons + 2 Unit Assessments + Module 1 Assessment.
Builds directly on JLPT N5 (no repetition of Kana or basic です/ます).
Covers:
- Unit 1.1: Plain Form (普通形), Casual speech, Nominalization (こと/の), Relative clauses, N4 Kanji Group 1 (Daily & Society).
- Unit 1.2: Expanded て-form (ておく/てみる/てしまう/てある/てくる/ていく), N4 Kanji Group 2 (Movement & Change).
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

JA_N4_MODULE_1: dict = {
    "title": "Chương 1: Thể Thông thường, Mệnh đề Định ngữ & Mở rộng Thể て (JLPT N4)",
    "description": (
        "Bước chuyển nền tảng từ N5 lên N4: làm chủ Thể thông thường (普通形), danh từ hóa hành động (〜こと/〜の), "
        "mệnh đề định ngữ bổ nghĩa danh từ và toàn bộ 6 mẫu Thể て mở rộng dùng hằng ngày tại Nhật."
    ),
    "objectives": [
        "Chuyển đổi chính xác giữa Thể lịch sự (です・ます) và Thể thông thường (普通形) cho động từ, tính từ và danh từ.",
        "Xây dựng câu phức dùng danh từ hóa (〜こと/〜の) và mệnh đề định ngữ (Relative Clauses) chuẩn xác.",
        "Phân biệt và vận dụng tự nhiên 6 mẫu Thể て mở rộng: ておく, てみる, てしまう, てある, てくる, ていく.",
    ],
    "units": [
        # =====================================================================
        # UNIT 1.1: PLAIN FORM, NOMINALIZATION & RELATIVE CLAUSES (5 LESSONS)
        # =====================================================================
        {
            "title": "Unit 1.1: Thể Thông thường (普通形), Danh từ hóa & Mệnh đề Định ngữ",
            "description": "Chuyển đổi lịch sự ↔ thân mật, danh từ hóa こと/の, mệnh đề bổ nghĩa danh từ và Kanji N4 Nhóm 1.",
            "lessons": [
                j_lesson(
                    "ja-n4-u1-l1-plain-form-casual",
                    "Bài 1.1: Thể Thông thường (普通形) & Hội thoại Thân mật (Lịch sự ↔ Thân mật)",
                    "grammar",
                    "Chuyển đổi chính xác động từ, tính từ い・な và danh từ sang Thể thông thường để giao tiếp với bạn bè và làm lõi cho câu phức N4.",
                    {
                        "introduction": (
                            "Thể thông thường (普通形 — ふつうけい) không chỉ dùng để nói chuyện tự nhiên với bạn bè, gia đình mà còn là "
                            "dạng bắt buộc đứng trước hầu hết cấu trúc ngữ pháp N4–N1 như 〜と思います, 〜と言っていました, 〜かもしれません và mệnh đề định ngữ."
                        ),
                        "learning_objectives": [
                            "Thuộc bảng chuyển đổi 4 dạng của Thể thông thường cho Động từ (る/ない/た/なかった), Tính từ い (bỏ です), Tính từ な và Danh từ (だ/じゃない/だった/じゃなかった).",
                            "Nhận diện các lược giản tự nhiên trong hội thoại thân mật (bỏ trợ từ か trong câu hỏi và lên giọng cuối câu, rút gọn 〜ている→〜てる).",
                            "Biết khi nào nên dùng Thể lịch sự (người mới quen, cấp trên, công sở) và khi nào dùng Thể thông thường.",
                        ],
                        "vocabulary": [
                            j_vocab("普通形", "ふつうけい", "", "noun", "thể thông thường", "ともだちとは ふつうけいで はなします。", "Với bạn bè tôi nói chuyện bằng thể thông thường."),
                            j_vocab("会話", "かいわ", "", "noun", "hội thoại", "にほんごの かいわが すこし じょうずに なりました。", "Hội thoại tiếng Nhật của tôi đã khá lên một chút."),
                            j_vocab("約束", "やくそく", "", "noun", "cuộc hẹn / lời hứa", "どようびに ともだちと やくそくが ある。", "Thứ Bảy tôi có hẹn với bạn."),
                            j_vocab("便利（な）", "べんり", "", "na-adjective", "tiện lợi", "この アプリは とても べんり だ。", "Ứng dụng này rất tiện lợi."),
                            j_vocab("大変（な）", "たいへん", "", "na-adjective", "vất vả / nghiêm trọng", "きのうの しごとは たいへん だった。", "Công việc hôm qua rất vất vả."),
                            j_vocab("うーん", "うーん", "", "expression", "ừm... (ngập ngừng)", "うーん、あしたは ちょっと いそがしい な。", "Ừm, ngày mai hơi bận nhỉ."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Hệ thống 4 dạng Thể Thông thường (Động từ · Tính từ い · Tính từ な · Danh từ)",
                                "Động từ: Vる / Vない / Vた / Vなかった | い-adj: 高い / 高くない / 高かった / 高くなかった | な-adj & N: だ / じゃない / だった / じゃなかった",
                                "Lưu ý hai khác biệt lớn khi nói thân mật: (1) Câu hỏi tính từ い và động từ chỉ cần lên giọng, bỏ 「か」 (行く？ — Cậu đi không?); (2) Với danh từ và tính từ な trong câu hỏi thân mật, bỏ 「だ」 (あした ひま？ — Mai rảnh không?).",
                                [
                                    "Lịch sự: あした テストが あります か。→ Thân mật: あした テスト ある？",
                                    "Lịch sự: きのうは ひま じゃありませんでした。→ Thân mật: きのうは ひま じゃなかった。",
                                    "Lịch sự: その ほんは おもしろかった です。→ Thân mật: その ほん、おもしろかった。",
                                ],
                                [
                                    "Lỗi thường gặp: thêm だ sau tính từ đuôi い (あつい だ) → Đúng: KHÔNG BAO GIỜ gắn だ sau tính từ い.",
                                    "Lỗi thường gặp: dùng thể thông thường với giáo viên, nhân viên cửa hàng hoặc người lớn tuổi mới gặp.",
                                ],
                            )
                        ],
                        "summary": [
                            "Thể thông thường là nền móng bắt buộc của toàn bộ câu phức N4.",
                            "Tuyệt đối không gắn 「だ」 ngay sau tính từ đuôi い (chỉ gắn sau Danh từ và Tính từ な).",
                        ],
                        **j_pedagogy(
                            [
                                "Chuyển 4 câu lịch sự sau sang Thể thông thường: 食べました / 行きませんでした / きれいでした / 寒くなかったです.",
                                "So sánh câu hỏi lịch sự với câu hỏi thân mật có lên giọng cuối câu.",
                            ],
                            "Mẫu chuyển đổi chuẩn: いそがしくありませんでした (lịch sự) → いそがしくなかった (thông thường).",
                            "Viết lại một đoạn tin nhắn 3 câu rủ bạn thân đi ăn tối bằng Thể thông thường.",
                            ["Không viết 「高いだ」 hay 「忙しいだ」.", "Biết bỏ 「だ」 khi hỏi thân mật với danh từ/tính từ な (あした やすみ？)."],
                            "Chuyển tiếp trực tiếp từ 4 thể động từ N5 (て・Từ điển・ない・た).",
                            "Bài 1.2 sử dụng Thể thông thường để danh từ hóa hành động và lập mệnh đề định ngữ.",
                        ),
                    },
                    [
                        j_mcq("Chọn dạng Thể thông thường (普通形) ĐÚNG cho câu 「きのうは しずか じゃありませんでした」:", ["きのうは しずか じゃなかった。", "きのうは しずか だ なかった。", "きのうは しずか じゃありません。", "きのうは しずか くなかった。"], "きのうは しずか じゃなかった。", "Tính từ な quá khứ phủ định ở thể thông thường là 「〜じゃなかった」."),
                        j_mcq("Câu nào sau đây SAI ngữ pháp ở Thể thông thường?", ["きょうの てんきは あつい だ。", "きょうは やすみ だ。", "きのうの えいがは おもしろかった。", "あした がっこうへ 行かない。"], "きょうの てんきは あつい だ。", "Tuyệt đối không gắn 「だ」 trực tiếp sau tính từ đuôi い (phải nói 「あつい」)."),
                        j_match("Nối câu Thể lịch sự với dạng Thể thông thường tương ứng:", {"読みました": "読んだ", "買いませんでした": "買わなかった", "有名でした": "有名だった", "高くないです": "高くない"}, "読みました=読んだ, 買いませんでした=買わなかった, 有名でした=有名だった, 高くないです=高くない."),
                        j_fill("Chuyển sang Thể thông thường (Hiragana): きのう コーヒーを のみませんでした → きのう コーヒーを ___ 。", ["のまなかった"], "Phủ định quá khứ thể thông thường của 飲みます là 体 ない bỏ い + かった = のまなかった.", hint="6 chữ Hiragana kết thúc bằng なかった"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u1-l2-nominalization-relative",
                    "Bài 1.2: Danh từ hóa (〜こと / 〜の) & Mệnh đề Định ngữ (Relative Clauses)",
                    "grammar",
                    "Biến động từ thành cụm danh từ với こと・の và dùng mệnh đề thể thông thường đặt trước danh từ để miêu tả chi tiết người và vật.",
                    {
                        "introduction": (
                            "Khác với tiếng Việt đặt mệnh đề quan hệ phía sau danh từ ('quyển sách mà tôi đã mua hôm qua'), "
                            "tiếng Nhật đặt TOÀN BỘ mệnh đề định ngữ (chia ở Thể thông thường) đứng NGAY PHÍA TRƯỚC danh từ chính: "
                            "「きのう わたしが かった ほん」."
                        ),
                        "learning_objectives": [
                            "Phân biệt khi nào dùng 「Vる こと」 (sở thích, khả năng, câu danh từ) và khi nào ưu tiên 「Vる の」 (cảm nhận, nghe/nhìn, quên, đợi, sở thích).",
                            "Xây dựng mệnh đề định ngữ đặt trước danh từ chính mà KHÔNG thêm trợ từ の giữa động từ và danh từ.",
                            "Dùng đúng trợ từ 「が」 (không dùng は) cho chủ ngữ nằm bên trong mệnh đề định ngữ.",
                        ],
                        "vocabulary": [
                            j_vocab("料理", "りょうり", "", "noun", "việc nấu ăn / món ăn", "りょうりを つくる のが すき です。", "Tôi thích việc nấu ăn."),
                            j_vocab("忘れます", "わすれます", "", "verb", "quên (làm gì: Vる のを 忘れる)", "かぎを かける のを わすれました。", "Tôi đã quên khóa cửa."),
                            j_vocab("眼鏡をかける", "めがねをかける", "", "verb", "đeo kính", "めがねを かけている ひとが たなかさん です。", "Người đang đeo kính là anh Tanaka."),
                            j_vocab("撮った写真", "とったしゃしん", "", "noun", "bức ảnh đã chụp", "これは きょうとで とった しゃしん です。", "Đây là bức ảnh tôi đã chụp ở Kyoto."),
                            j_vocab("住む場所", "すむばしょ", "", "noun", "nơi sinh sống", "えきに ちかい ばしょに すみたい です。", "Tôi muốn sống ở nơi gần nhà ga."),
                            j_vocab("手伝います", "てつだいます", "", "verb", "giúp đỡ", "ひっこしを てつだって くれて ありがとう。", "Cảm ơn bạn đã giúp chuyển nhà."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Danh từ hóa (Vる こと / の) & Mệnh đề Định ngữ ([Thể thông thường] + N)",
                                "Vる のが 好き/上手/早い | Vる のを 忘れる | [S が + V(thông thường)] + Danh từ chính",
                                "Với mẫu 「しゅみは Vる こと です」 (Sở thích là việc...) luôn dùng こと. Với động từ chỉ giác quan/quên/chờ (忘れる, 見る, 聞く, 待つ) dùng の. Trong mệnh đề định ngữ bổ nghĩa cho danh từ, chủ ngữ phụ đánh dấu bằng 「が」 (hoặc 「の」), tuyệt đối không dùng 「は」, và động từ kết thúc ở Thể thông thường nối thẳng vào danh từ (không chèn の).",
                                [
                                    "わたしの しゅみは しゃしんを とる こと です。(Sở thích của tôi là chụp ảnh.)",
                                    "あそこで ほんを よんでいる ひと は だれ です か。(Người đang đọc sách ở đằng kia là ai?)",
                                    "ははが つくった カレーは とても おいしい です。(Món cà ri mẹ tôi nấu rất ngon.)",
                                ],
                                [
                                    "Lỗi thường gặp: thêm trợ từ の giữa động từ và danh từ (かった の ほん) → Đúng: かった ほん.",
                                    "Lỗi thường gặp: dùng は cho chủ ngữ bên trong mệnh đề định ngữ (ははは つくった カレー) → Đúng: ははが つくった カレー.",
                                ],
                            )
                        ],
                        "summary": [
                            "Mệnh đề định ngữ đặt TRƯỚC danh từ chính, chia Thể thông thường, chủ ngữ phụ dùng 「が」.",
                            "KHÔNG chèn trợ từ 「の」 giữa động từ mệnh đề định ngữ và danh từ chính.",
                        ],
                        **j_pedagogy(
                            [
                                "Luyện dịch 3 cụm định ngữ ngược từ tiếng Việt sang tiếng Nhật: người mặc áo trắng, quán cà phê tôi hay đi, quyển sách bạn tặng.",
                                "Phân biệt 2 câu: しゅみは えを かく こと です vs てがみを だす のを わすれました.",
                            ],
                            "Mẫu lắp ráp: [母が 作った] + [料理] + は おいしい です。(Món ăn [mà mẹ nấu] rất ngon).",
                            "Viết 3 câu giới thiệu người quen hoặc món đồ trên bàn dùng mệnh đề định ngữ.",
                            ["Dùng 「が」 cho chủ ngữ trong mệnh đề định ngữ.", "Không dùng thể ます bên trong mệnh đề bổ nghĩa."],
                            "Ứng dụng trực tiếp Thể thông thường Bài 1.1 vào câu phức.",
                            "Bài 1.3 học 14 chữ Kanji N4 Nhóm 1 về Đời sống và Công việc.",
                        ),
                    },
                    [
                        j_mcq("Chọn cụm định ngữ ĐÚNG cho 'quyển sách mà tôi đã mua hôm qua':", ["きのう わたしが かった ほん", "きのう わたしは かいました の ほん", "きのう わたしが かった の ほん", "ほん は きのう わたしが かった"], "きのう わたしが かった ほん", "Mệnh đề định ngữ đứng trước danh từ ほん, dùng Thể thông thường (かった), chủ ngữ phụ dùng が và không thêm の."),
                        j_mcq("Chọn đáp án đúng hoàn thành câu: 「まどを しめる ___ を わすれました。」 (Tôi quên đóng cửa sổ.)", ["の", "こと は", "もの", "とき に"], "の", "Động từ 忘れる (quên làm gì) đi với danh từ hóa 「Vる のを 忘れる」."),
                        j_order("Sắp xếp thành câu 'Người đang đeo kính là anh Tanaka':", ["めがねを", "かけている", "ひとは", "たなかさん です。"], "Mệnh đề định ngữ めがねを かけている đứng ngay trước danh từ chính ひと."),
                        j_fill("Điền trợ từ đúng cho chủ ngữ trong mệnh đề định ngữ (1 chữ Hiragana): ちち ___ とった しゃしんは きれい です。", ["が"], "Chủ ngữ bên trong mệnh đề định ngữ luôn dùng 「が」 (hoặc の), không dùng は.", hint="1 chữ Hiragana âm đục của か"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u1-l3-kanji-daily-society",
                    "Bài 1.3: Kanji N4 Nhóm 1 — Đời sống & Công việc (会・社・員・仕・事・働・作・使・始・終・開・閉・住・所)",
                    "vocabulary",
                    "Nhận diện và đọc chính xác 14 chữ Kanji N4 tần suất cao trong môi trường làm việc, lịch trình và đời sống hằng ngày.",
                    {
                        "introduction": (
                            "Bước lên N4, văn bản thực tế sử dụng Kanji cho hầu hết động từ và danh từ ghép thông dụng. "
                            "14 chữ Kanji Nhóm 1 xoay quanh công việc, làm ra – sử dụng, bắt đầu – kết thúc, đóng – mở và nơi cư trú."
                        ),
                        "learning_objectives": [
                            "Đọc đúng bộ Kanji công việc: 会・社・員・仕・事・働 (会社員, 仕事, 働く, 会議).",
                            "Đọc đúng cặp động từ đối nghĩa: 始/終 (bắt đầu/kết thúc), 開/閉 (mở/đóng).",
                            "Đọc đúng bộ tạo dựng và địa chỉ: 作・使・住・所 (作る, 使う, 住所, 場所).",
                        ],
                        "kanji_list": [
                            j_kanji("会・社・員", "gặp-hội / công ty / nhân viên", "カイ・シャ・イン", "あ(う)", ["会社員 (かいしゃいん)", "会議 (かいぎ: cuộc họp)", "店員 (てんいん: nhân viên cửa hàng)"], "Hậu tố 員 chỉ thành viên, nhân viên một tổ chức."),
                            j_kanji("仕・事・働", "phục vụ / việc / làm việc", "シ・ジ・ドウ", "こと・はたら(く)", ["仕事 (しごと: công việc)", "食事 (しょくじ: bữa ăn)", "働く (はたらく: làm việc)"], "働 gồm 亻(người) + 動(chuyển động) → con người lao động."),
                            j_kanji("作・使", "làm ra / sử dụng", "サク・シ", "つく(る)・つか(う)", ["作る (つくる)", "使う (つかう)", "作文 (さくぶん: bài văn)"], "Cả hai đều có bộ Nhân đứng 亻 bên trái."),
                            j_kanji("始・終", "bắt đầu / kết thúc", "シ・シュウ", "はじ(まる)/はじ(める)・お(わる)", ["始まる (はじまる)", "終わる (おわる)", "始業 (しぎょう)"], "Cặp đối nghĩa xuất hiện thường xuyên trên lịch trình."),
                            j_kanji("開・閉", "mở / đóng", "カイ・ヘイ", "あ(く)/あ(ける)・し(まる)/し(める)", ["開ける (あける)", "閉める (しめる)", "閉店 (へいてん: đóng cửa tiệm)"], "Đều có bộ Môn 門 (cánh cổng) bao ngoài."),
                            j_kanji("住・所", "sinh sống / nơi chốn", "ジュウ・ショ", "す(む)・ところ", ["住所 (じゅうしょ: địa chỉ)", "場所 (ばしょ: địa điểm)", "台所 (だいどころ: nhà bếp)"], "Chú ý 所 đọc しょ (住所/場所) hoặc どころ (台所)."),
                        ],
                        "vocabulary": [
                            j_vocab("仕事", "しごと", "", "noun", "công việc", "あたらしい しごとを はじめました。", "Tôi đã bắt đầu công việc mới."),
                            j_vocab("会議", "かいぎ", "", "noun", "cuộc họp", "じゅうじに かいぎが はじまります。", "Cuộc họp bắt đầu lúc 10 giờ."),
                            j_vocab("住所", "じゅうしょ", "", "noun", "địa chỉ nhà", "ここに おなまえと じゅうしょを かいて ください。", "Xin hãy viết tên và địa chỉ vào đây."),
                            j_vocab("場所", "ばしょ", "", "noun", "địa điểm", "あつまる ばしょを れんらくします。", "Tôi sẽ báo địa điểm tập trung."),
                            j_vocab("作文", "さくぶん", "", "noun", "bài tập làm văn", "しゅうまつに にほんごの さくぶんを かきます。", "Cuối tuần tôi viết bài văn tiếng Nhật."),
                            j_vocab("店員", "てんいん", "", "noun", "nhân viên bán hàng", "みせの てんいんに きいて みます。", "Tôi thử hỏi nhân viên cửa hàng xem sao."),
                        ],
                        "summary": [
                            "14 chữ Kanji N4 Nhóm 1 bao phủ nhóm từ công sở và đời sống thiết yếu nhất.",
                            "Ghi nhớ 3 từ ghép có chữ 所: 住所 (địa chỉ), 場所 (địa điểm), 台所 (nhà bếp).",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc to từng cặp chữ theo bộ thủ chung: bộ 門 (開・閉), bộ 亻 (仕・働・作・使・住).",
                                "Tập đọc nhanh 6 từ ghép không nhìn Kana: 仕事, 会議, 住所, 場所, 作文, 店員.",
                            ],
                            "Mẹo nhớ hình ảnh: 門 (cổng) + 才/開 (mở cổng) vs 門 + 才 đóng kín (閉 — đóng cổng).",
                            "Điền nhanh 3 câu ví dụ sử dụng 仕事, 住所 và 場所 bằng bàn phím tiếng Nhật.",
                            ["Phân biệt 住所 (じゅうしょ — địa chỉ) với 場所 (ばしょ — địa điểm).", "Đọc đúng 店員 (てんいん) và 会議 (かいぎ)."],
                            "Tiếp nối ~105 Kanji N5 sang lớp Kanji N4.",
                            "Bài 1.4 luyện nghe hội thoại thân mật dùng Thể thông thường và mệnh đề định ngữ.",
                        ),
                    },
                    [
                        j_mcq("Cặp từ ghép Kanji 「住所」 và 「場所」 có nghĩa lần lượt là gì?", ["địa chỉ và địa điểm", "nhà bếp và phòng họp", "công việc và bữa ăn", "nhân viên và giám đốc"], "địa chỉ và địa điểm", "住所 (じゅうしょ) = địa chỉ cư trú; 場所 (ばしょ) = địa điểm, vị trí."),
                        j_mcq("Từ Kanji 「働く」 đọc là gì và có nghĩa là gì?", ["はたらく — làm việc", "うごく — chuyển động", "つくる — chế tạo", "つかう — sử dụng"], "はたらく — làm việc", "働 (亻 + 動) đọc là はたらく (làm việc)."),
                        j_match("Nối từ Kanji N4 Nhóm 1 với cách đọc Kana chính xác:", {"仕事": "しごと", "会議": "かいぎ", "作文": "さくぶん", "店員": "てんいん"}, "仕事=しごと, 会議=かいぎ, 作文=さくぶん, 店員=てんいん."),
                        j_fill("Viết cách đọc Hiragana của cặp đối nghĩa 'bắt đầu' (始まる):", ["はじまる"], "始(はじ) + まる = はじまる (bắt đầu — tự động từ).", hint="4 chữ Hiragana bắt đầu bằng は"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u1-l4-casual-conversation-listening",
                    "Bài 1.4: Nghe hiểu Hội thoại Thân mật & Mệnh đề Định ngữ Tự nhiên",
                    "listening",
                    "Nghe hiểu cuộc trò chuyện tốc độ tự nhiên giữa hai người bạn dùng Thể thông thường, rút gọn 〜てる và mệnh đề định ngữ.",
                    {
                        "introduction": (
                            "Trong phim ảnh và giao tiếp bạn bè tại Nhật, người bản xứ dùng Thể thông thường kèm dạng nói rút gọn "
                            "(〜ている → 〜てる, 〜ていない → 〜てない) và bỏ bớt trợ từ は・を. Bài nghe này giúp tai bạn làm quen ngay từ đầu N4."
                        ),
                        "learning_objectives": [
                            "Nghe hiểu hội thoại dùng hoàn toàn Thể thông thường giữa hai sinh viên cùng khóa.",
                            "Nhận diện dạng nói rút gọn 〜てる (= 〜ている) và câu hỏi lên giọng không có 「か」.",
                            "Xác định đúng người/vật được miêu tả qua mệnh đề định ngữ dài.",
                        ],
                        "vocabulary": [
                            j_vocab("この間", "このあいだ", "", "adverb", "dạo trước / hôm nọ", "このあいだ かった くつは はきやすい よ。", "Đôi giày mua hôm nọ đi rất êm đấy."),
                            j_vocab("貸します", "かします", "", "verb", "cho mượn", "その ほん、よみおわったら かして くれる？", "Đọc xong quyển sách đó cho tớ mượn nhé?"),
                            j_vocab("実は", "じつは", "", "adverb", "thật ra thì", "じつは、らいげつ ひっこす んだ。", "Thật ra tháng sau tớ chuyển nhà đấy."),
                            j_vocab("すごい", "すごい", "", "i-adjective", "tuyệt vời / ghê thật", "じぶんで つくった の？すごい ね！", "Cậu tự làm à? Giỏi thật đấy!"),
                        ],
                        "listening": j_listening(
                            [
                                "けんた：あ、みん！その カメラ、あたらしい の？",
                                "みん：うん、このあいだ バイトの おかねで かった カメラ なんだ。",
                                "けんた：へえ、すごい ね！あそこで しゃしんを とってる ひと、おなじ クラスの ひと？",
                                "みん：ううん、ちがう よ。しろい シャツを きてる のは あにの ともだち。",
                                "けんた：そうなんだ。こんど いっしょに こうえんへ しゃしんを とりに いかない？",
                                "みん：いいね！にちようびなら ひま だよ。",
                            ],
                            [
                                "Kenta: À Minh! Máy ảnh đó là cái mới à?",
                                "Minh: Ừ, là máy ảnh hôm nọ tớ mua bằng tiền làm thêm đấy.",
                                "Kenta: Ồ, xịn ghê! Người đang chụp ảnh đằng kia là bạn cùng lớp mình à?",
                                "Minh: Không, không phải đâu. Người mặc áo sơ mi trắng đó là bạn của anh trai tớ.",
                                "Kenta: Ra vậy. Lần tới cùng đi công viên chụp ảnh không?",
                                "Minh: Hay đấy! Nếu Chủ nhật thì tớ rảnh đấy.",
                            ],
                            "Chú ý hai dạng khẩu ngữ: うん (= はい), ううん (= いいえ), và とってる/きてる (= とっている/きている).",
                            ["うん / ううん (Ừ / Không)", "〜てる (= 〜ている)", "バイトの おかねで かった カメラ"],
                        ),
                        "speaking": j_speaking(
                            "Đóng vai Minh trả lời câu hỏi của bạn thân bằng Thể thông thường về một món đồ bạn mới mua và kế hoạch Chủ nhật.",
                            "うん、このあいだ かった バッグ なんだ。とても べんり だよ。にちようびなら ひま だから、いっしょに カフェへ いこう！",
                            [
                                "Phân biệt rõ độ dài nhịp giữa うん (2 nhịp — ừ) và ううん (3 nhịp, giọng hạ rồi lên — không).",
                                "Lên giọng nhẹ tự nhiên cuối câu hỏi thân mật いかない？.",
                            ],
                        ),
                        "summary": [
                            "Trong hội thoại thân mật: はい→うん, いいえ→ううん, 〜ている→〜てる, 〜ですか→lên giọng.",
                            "Biết nghe hiểu khẩu ngữ nhưng luôn giữ Thể lịch sự khi nói với người lớn tuổi hoặc ở công sở.",
                        ],
                        **j_pedagogy(
                            [
                                "Nghe đoạn thoại và chuyển 3 câu thân mật về lại dạng Thể lịch sự đầy đủ.",
                                "Luyện phân biệt うん (có) với ううん (không) ở tốc độ 0.9x và 1.0x.",
                            ],
                            "Quy đổi khẩu ngữ → chuẩn viết: しゃしんを とってる ひと → しゃしんを とっている ひと。",
                            "Tự đóng vai Kenta và Minh đọc to toàn bộ đoạn thoại 2 lần.",
                            ["Không nhầm bạn của anh trai Minh với bạn cùng lớp.", "Nhận ra Minh mua máy ảnh bằng tiền làm thêm (バイトのおかね)."],
                            "Luyện nghe trực tiếp Thể thông thường và Mệnh đề định ngữ Bài 1.1–1.2.",
                            "Bài 1.5 đọc và viết bài giới thiệu sở thích dùng mệnh đề định ngữ để kết thúc Unit 1.1.",
                        ),
                    },
                    [
                        j_mcq("Bạn Minh đã mua chiếc máy ảnh mới bằng nguồn tiền nào?", ["Tiền đi làm thêm (バイトのおかね)", "Tiền bố mẹ tặng sinh nhật", "Tiền học bổng đại học", "Mượn của anh trai"], "Tiền đi làm thêm (バイトのおかね)", "Minh nói: 「このあいだ バイトの おかねで かった カメラ なんだ」.", ex_type="listening_comprehension"),
                        j_mcq("Người mặc áo sơ mi trắng đang chụp ảnh là ai?", ["Bạn của anh trai Minh", "Bạn cùng lớp của Kenta", "Giáo viên câu lạc bộ ảnh", "Nhân viên công viên"], "Bạn của anh trai Minh", "Minh trả lời: 「ううん、ちがう よ。しろい シャツを きてる のは あにの ともだち」.", ex_type="listening_comprehension"),
                        j_tf("Đúng hay Sai: Trong hội thoại thân mật, từ 「ううん」 mang nghĩa đồng ý (vâng/ừ).", False, "Sai. 「うん」 (2 nhịp) = vâng/ừ; 「ううん」 (3 nhịp) = không/không phải."),
                        j_fill("Viết dạng chuẩn đầy đủ (Hiragana) của dạng nói rút gọn 「とってる」 (đang chụp):", ["とっている"], "Trong khẩu ngữ, 「〜ている」 thường rút gọn âm い thành 「〜てる」: とってる = とっている.", hint="5 chữ Hiragana đầy đủ của thể ている"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u1-l5-profile-reading-writing",
                    "Bài 1.5: Đọc & Viết Giới thiệu Sở thích bằng Mệnh đề Định ngữ (Unit 1.1 Tổng hợp)",
                    "reading",
                    "Đọc hiểu bài viết ngắn chứa nhiều mệnh đề định ngữ và viết đoạn văn 6 câu giới thiệu sở thích – thói quen học tập chuẩn N4.",
                    {
                        "introduction": (
                            "Khả năng ghép thông tin bằng mệnh đề định ngữ giúp câu văn tiếng Nhật của bạn mạch lạc, tự nhiên và giàu thông tin "
                            "hơn hẳn các câu đơn rời rạc ở trình độ N5."
                        ),
                        "learning_objectives": [
                            "Phân tích nhanh cấu trúc [Mệnh đề bổ nghĩa] + [Danh từ chính] trong văn bản N4.",
                            "Phân biệt chủ đề lớn của câu (は) với chủ ngữ phụ bên trong mệnh đề định ngữ (が).",
                            "Viết đoạn văn 6 câu giới thiệu sở thích, địa điểm hay lui tới và món đồ yêu thích có ít nhất 3 mệnh đề định ngữ.",
                        ],
                        "vocabulary": [
                            j_vocab("特技", "とくぎ", "", "noun", "sở trường / tài lẻ", "わたしの とくぎは ギターを ひく こと です。", "Sở trường của tôi là chơi đàn guitar."),
                            j_vocab("最近", "さいきん", "", "adverb", "gần đây", "さいきん にほんの しょうせつを よんでいます。", "Gần đây tôi đang đọc tiểu thuyết Nhật."),
                            j_vocab("小説", "しょうせつ", "", "noun", "tiểu thuyết", "これは ともだちが おすすめした しょうせつ です。", "Đây là quyển tiểu thuyết bạn tôi giới thiệu."),
                            j_vocab("落ち着く", "おちつく", "", "verb", "bình tĩnh / yên bình dễ chịu", "しずかで おちつく カフェが すき です。", "Tôi thích quán cà phê yên tĩnh dễ chịu."),
                        ],
                        "reading": j_reading(
                            "わたしの 趣味 は、週末 に 静か な カフェ で 本 を 読む こと です。\n"
                            "最近 よく 行く の は、大学 の 近く に ある「もり カフェ」という 店 です。\n"
                            "そこ で 働いている 店員さん は とても 親切 で、店 の 中 で 流れている（ながれている）音楽 も すてき です。\n"
                            "今 読んでいる 本 は、先月 友だち が 貸してくれた 日本 の 小説 です。\n"
                            "まだ 知らない 漢字 が 多い です が、毎日 少し ずつ 読む の が 楽しい です。",
                            "Sở thích của tôi là đọc sách ở quán cà phê yên tĩnh vào cuối tuần. Nơi gần đây tôi hay lui tới là quán tên 'Mori Cafe' nằm gần trường đại học. Nhân viên làm việc ở đó rất thân thiện, và âm nhạc phát trong quán cũng rất tuyệt. Quyển sách tôi đang đọc hiện tại là tiểu thuyết Nhật bạn tôi cho mượn tháng trước. Vẫn còn nhiều chữ Kanji tôi chưa biết, nhưng đọc mỗi ngày một chút rất thú vị.",
                            title="Bài đọc Unit 1.1: 週末 に 行く 場所",
                            reading_questions=[
                                "Gạch ngoặc vuông [...] quanh cả 4 mệnh đề định ngữ trong bài đọc.",
                                "Chú ý hai dạng danh từ hóa dùng trong cùng bài: 読む こと です (vị ngữ) vs 読む の が 楽しい (chủ ngữ đi với tính từ cảm xúc).",
                            ],
                        ),
                        "writing": j_writing(
                            "Viết đoạn văn 5–6 câu giới thiệu một nơi bạn hay lui tới hoặc một món đồ bạn đang dùng hằng ngày, trong đó sử dụng ít nhất 3 mệnh đề định ngữ và 1 câu danh từ hóa (こと/の).",
                            "わたしの しゅみは しゅうまつに としょかんで べんきょうする こと です。さいきん よく いく のは、えきの となりに ある あたらしい としょかん です。いま つかっている じしょは、せんげつ あにが くれた じしょ です。かんじを しらべる のが とても べんり です。",
                            [
                                "Sử dụng chính xác tối thiểu 3 mệnh đề định ngữ (Thể thông thường + Danh từ).",
                                "Dùng trợ từ 「が」 cho chủ ngữ phụ bên trong mệnh đề định ngữ.",
                                "Phối hợp đúng 「〜こと」 và 「〜の」 theo ngữ cảnh.",
                            ],
                            word_count_target="100-160 ký tự tiếng Nhật",
                        ),
                        "summary": [
                            "Mệnh đề định ngữ giúp câu N4 tự nhiên, súc tích và mang đậm sắc thái tiếng Nhật bản địa.",
                            "Bạn đã hoàn thành Unit 1.1 với Thể thông thường, Danh từ hóa, Mệnh đề định ngữ và 14 Kanji N4 Nhóm 1.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc bài 週末 に 行く 場所 và tách từng cụm [Mệnh đề] + Danh từ chính.",
                                "Hoàn thiện đoạn viết 5–6 câu rồi kiểm tra lại toàn bộ động từ trước danh từ xem đã ở Thể thông thường chưa.",
                            ],
                            "Cấu trúc cốt lõi: [先月 友だちが 貸してくれた] + [日本の 小説] (Tiểu thuyết Nhật [mà bạn cho mượn tháng trước]).",
                            "Đọc to đoạn văn bạn viết để rèn nhịp nối mượt giữa mệnh đề định ngữ và danh từ chính.",
                            ["Không dùng thể ます bên trong mệnh đề bổ nghĩa.", "Hiểu rõ vai trò của 貸してくれた (đã cho tôi mượn)."],
                            "Khép lại Unit 1.1 của JLPT N4.",
                            "Unit 1.2 mở rộng toàn bộ 6 cấu trúc Thể て trình độ N4.",
                        ),
                    },
                    [
                        j_mcq("Theo bài đọc, quyển tiểu thuyết tác giả đang đọc có nguồn gốc từ đâu?", ["Bạn của tác giả cho mượn tháng trước", "Mua ở hiệu sách trước ga", "Mượn tại thư viện đại học", "Nhân viên quán cà phê tặng"], "Bạn của tác giả cho mượn tháng trước", "Bài đọc viết rõ: 「今 読んでいる 本 は、先月 友だち が 貸してくれた 日本 の 小説 です」.", ex_type="reading_comprehension"),
                        j_mcq("Vì sao tác giả thích đến quán 「もり カフェ」?", ["Gần trường, nhân viên thân thiện và âm nhạc hay", "Mở cửa 24 giờ và có đồ ăn miễn phí", "Nằm ngay trong thư viện đại học", "Có nhiều sách tiểu thuyết cho mượn"], "Gần trường, nhân viên thân thiện và âm nhạc hay", "Bài đọc nêu: 大学の 近くに ある, 店員さんは とても 親切, 音楽も すてき です.", ex_type="reading_comprehension"),
                        j_order("Sắp xếp thành câu 'Chưa biết nhiều chữ Kanji nhưng đọc mỗi ngày rất vui':", ["まだ", "知らない", "漢字が", "多い です が、", "読む のが 楽しい です。"], "知らない bổ nghĩa trực tiếp cho 漢字; 読む のが 楽しい です là danh từ hóa làm chủ ngữ."),
                        j_fill("Điền danh từ hóa thích hợp (2 chữ Hiragana): わたしの しゅみは ほんを よむ ___ です。", ["こと"], "Mẫu câu nêu sở thích chuẩn là 「しゅみは Vる こと です」.", hint="2 chữ Hiragana nghĩa là 'việc'"),
                    ],
                ),
            ],
            "unit_assessment": [
                j_mcq("[Đánh giá Unit 1.1 N4] Chọn câu có mệnh đề định ngữ ĐÚNG hoàn toàn:", ["あそこで でんわを かけている ひとは わたしの せんせい です。", "あそこで でんわを かけています ひとは わたしの せんせい です。", "あそこで でんわを かけている の ひとは わたしの せんせい です。", "あそこで でんわは かけている ひとは わたしの せんせい です。"], "あそこで でんわを かけている ひとは わたしの せんせい です。", "Mệnh đề định ngữ dùng Thể thông thường (かけている) đặt thẳng trước danh từ ひと, không chèn の."),
                j_mcq("[Đánh giá Unit 1.1 N4] Chuyển 「きのうは あまり ひま じゃありませんでした」 sang Thể thông thường:", ["きのうは あまり ひま じゃなかった。", "きのうは あまり ひま だ なかった。", "きのうは あまり ひまくなかった。", "きのうは あまり ひま だった。"], "きのうは あまり ひま じゃなかった。", "Tính từ な quá khứ phủ định thể thông thường là じゃなかった."),
                j_fill("[Đánh giá Unit 1.1 N4] Viết cách đọc Hiragana của từ Kanji 「住所」 (địa chỉ):", ["じゅうしょ"], "住(じゅう) + 所(しょ) = じゅうしょ.", hint="5 chữ Hiragana bắt đầu bằng じゅ"),
            ],
        },
        # =====================================================================
        # UNIT 1.2: EXPANDED TE-FORM & MOVEMENT/CHANGE KANJI (5 LESSONS)
        # =====================================================================
        {
            "title": "Unit 1.2: Hệ thống Thể て Mở rộng & Kanji Di chuyển – Biến đổi",
            "description": "6 mẫu Thể て N4 (ておく・てみる・てしまう・てある・てくる・ていく) và 14 chữ Kanji N4 Nhóm 2.",
            "lessons": [
                j_lesson(
                    "ja-n4-u2-l1-te-oku-miru-shimau",
                    "Bài 1.6: Chuẩn bị (〜ておく), Thử làm (〜てみる) & Hoàn tất/Tiếc nuối (〜てしまう)",
                    "grammar",
                    "Sử dụng chính xác 3 cấu trúc Thể て tần suất cao nhất của N4 để diễn tả sự chuẩn bị trước, thử trải nghiệm và hành động lỡ/hoàn tất.",
                    {
                        "introduction": (
                            "Nếu ở N5 Thể て chỉ dùng cho yêu cầu và tiếp diễn, thì sang N4 Thể て kết hợp với các trợ động từ "
                            "(おく, みる, しまう) tạo ra sắc thái tinh tế đặc trưng của tiếng Nhật tự nhiên."
                        ),
                        "learning_objectives": [
                            "Dùng 「Vて おきます」 diễn tả làm sẵn trước cho mục đích sắp tới hoặc giữ nguyên trạng thái.",
                            "Dùng 「Vて みます」 diễn tả thử làm xem sao để biết kết quả.",
                            "Phân biệt 2 sắc thái của 「Vて しまいます」: (1) hoàn thành trọn vẹn 100% và (2) sự cố lỡ/tiếc nuối không mong muốn.",
                        ],
                        "vocabulary": [
                            j_vocab("準備します", "じゅんびします", "", "verb", "chuẩn bị", "りょこうの まえに きっぷを かって おきます。", "Trước chuyến đi tôi mua sẵn vé."),
                            j_vocab("予約します", "よやくします", "", "verb", "đặt trước (phòng/bàn)", "ホテルを よやくして おきました。", "Tôi đã đặt trước khách sạn rồi."),
                            j_vocab("着てみます", "きてみます", "", "verb", "mặc thử", "この ジャケットを きて みても いいですか。", "Tôi mặc thử chiếc áo khoác này được không?"),
                            j_vocab("なくします", "なくします", "", "verb", "làm mất", "でんしゃの なかで かさを なくして しまいました。", "Tôi lỡ làm mất chiếc ô trên tàu điện mất rồi."),
                            j_vocab("壊れます", "こわれます", "", "verb", "bị hỏng", "パソコンが こわれて しまいました。", "Máy tính bị hỏng mất rồi."),
                            j_vocab("全部", "ぜんぶ", "", "adverb", "toàn bộ / tất cả", "この ほんを ぜんぶ よんで しまいました。", "Tôi đã đọc hết sạch quyển sách này rồi."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Bộ ba Thể て N4: 〜ておく · 〜てみる · 〜てしまう",
                                "Vて おく (làm sẵn trước) | Vて みる (thử làm xem sao) | Vて しまう (làm hết sạch / lỡ ... mất rồi)",
                                "Trong giao tiếp thân mật, 「〜ておく」 thường rút gọn thành 「〜とく」 (買っとく), còn 「〜てしまう」 rút gọn thành 「〜ちゃう」 (忘れちゃった) và 「〜でしまう」 thành 「〜じゃう」 (飲んじゃった). Tuy nhiên trong bài viết và nói lịch sự luôn dùng dạng đầy đủ.",
                                [
                                    "かいぎの まえに しりょうを コピーして おきます。(Trước cuộc họp tôi photo sẵn tài liệu.)",
                                    "おいしい そうですから、たべて みましょう。(Trông có vẻ ngon nên mình ăn thử nhé!)",
                                    "あ、でんしゃに かばんを わすれて しまいました！(Ôi, tôi lỡ để quên cặp trên tàu điện mất rồi!)",
                                ],
                                [
                                    "Lỗi thường gặp: dùng 「〜てみます」 chỉ mang nghĩa 'nhìn thấy' → Đúng: khi đứng sau Vて, みます viết bằng Hiragana và mang nghĩa 'thử làm'.",
                                    "Lỗi thường gặp: tưởng 「〜てしまう」 lúc nào cũng mang nghĩa xấu → Đúng: còn mang nghĩa hoàn tất trọn vẹn (しゅくだいを ぜんぶ やって しまいました).",
                                ],
                            )
                        ],
                        "summary": [
                            "Vておく = chuẩn bị trước; Vてみる = thử làm; Vてしまう = hoàn tất trọn vẹn HOẶC lỡ xảy ra (tiếc nuối).",
                            "Khẩu ngữ thân mật: ておく→とく, てしまう→ちゃう, でしまう→じゃう.",
                        ],
                        **j_pedagogy(
                            [
                                "Đặt 1 câu chuẩn bị trước kỳ thi (〜ておきます), 1 câu thử món ăn mới (〜てみます) và 1 câu kể sự cố nhỏ (〜てしまいました).",
                                "Nhận diện hai nghĩa khác nhau của 〜てしまいました qua ngữ cảnh.",
                            ],
                            "So sánh sắc thái: かぎを わすれました (nêu sự thật: tôi quên chìa khóa) vs かぎを わすれて しまいました (nhấn mạnh sự tiếc nuối: tôi lỡ quên mất tiêu rồi!).",
                            "Viết 3 câu kế hoạch trước chuyến du lịch bằng 「〜ておきます」.",
                            ["Không nhầm てみる (thử làm) với 見る (nhìn).", "Chia đúng thể て trước おく/みる/しまう."],
                            "Mở rộng hệ thống Thể て trên nền N5 và Unit 1.1.",
                            "Bài 1.7 hoàn thiện 3 mẫu Thể て còn lại: 〜てある, 〜てくる và 〜ていく.",
                        ),
                    },
                    [
                        j_mcq("Trước khi bạn bè đến nhà chơi, bạn dọn sẵn phòng. Câu nào diễn đạt chính xác sắc thái 'làm sẵn trước'?", ["ともだちが くる まえに、へやを そうじして おきます。", "ともだちが くる まえに、へやを そうじして みます。", "ともだちが くる まえに、へやを そうじして しまいます。", "ともだちが くる まえに、へやを そうじして いきます。"], "ともだちが くる まえに、へやを そうじして おきます。", "「Vて おきます」 diễn tả hành động chuẩn bị sẵn trước cho một mục đích tiếp theo."),
                        j_mcq("Trong cửa hàng quần áo, bạn muốn xin phép mặc thử áo. Chọn câu tự nhiên nhất:", ["この シャツを きて みても いいですか。", "この シャツを きて おいても いいですか。", "この シャツを きて しまっても いいですか。", "この シャツを きる みても いいですか。"], "この シャツを きて みても いいですか。", "Kết hợp 「Vて みる」 (thử làm) + 「〜ても いいですか」 (xin phép) → きて みても いいですか."),
                        j_mcq("Câu 「パスポートを うちに わすれて しまいました」 mang sắc thái nào?", ["Tiếc nuối vì đã lỡ để quên hộ chiếu ở nhà", "Chuẩn bị cất sẵn hộ chiếu ở nhà", "Thử để hộ chiếu ở nhà xem sao", "Đang cầm hộ chiếu đi đến sân bay"], "Tiếc nuối vì đã lỡ để quên hộ chiếu ở nhà", "「Vて しまいました」 đi với 忘れる diễn tả sự cố không mong muốn kèm cảm giác tiếc nuối."),
                        j_fill("Điền trợ động từ 3 chữ Hiragana để nói 'đã đặt sẵn khách sạn': ホテルを よやくして ___ ました。", ["おき"], "よやくして おきます → quá khứ là よやくして おきました.", hint="3 chữ Hiragana, thể ます bỏ ます của おく"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u2-l2-te-aru-kuru-iku",
                    "Bài 1.7: Trạng thái có chủ đích (〜てある) & Hướng Biến đổi (〜てくる / 〜ていく)",
                    "grammar",
                    "Phân biệt rạch ròi 〜てある (trạng thái do ai đó cố ý làm) với 〜ている, và diễn tả xu hướng biến đổi theo thời gian – không gian bằng 〜てくる / 〜ていく.",
                    {
                        "introduction": (
                            "Đây là 3 cấu trúc phân loại rõ rệt người học N4 với N5. Hiểu sâu 「〜てある」 giúp bạn phân biệt "
                            "cánh cửa 'tự mở/đang mở' (開いている) với 'được ai đó cố ý mở sẵn' (開けてある)."
                        ),
                        "learning_objectives": [
                            "Dùng 「[Vật] が + Tha động từ て + あります」 để miêu tả trạng thái kết quả do ai đó có chủ đích tạo ra.",
                            "Phân biệt rạch ròi: Tự động từ て + いる vs Tha động từ て + ある.",
                            "Dùng 「〜てくる」 (biến đổi từ quá khứ đến nay / đi làm rồi quay lại) và 「〜ていく」 (biến đổi tiếp tục về tương lai / đi xa dần).",
                        ],
                        "vocabulary": [
                            j_vocab("並べる", "ならべる", "", "verb", "xếp ngay ngắn (tha động từ)", "テーブルに おさらが ならべて あります。", "Trên bàn có xếp sẵn đĩa ngay ngắn."),
                            j_vocab("貼る", "はる", "", "verb", "dán (lên tường) (tha động từ)", "かべに ポスターが はって あります。", "Trên tường có dán sẵn áp phích."),
                            j_vocab("慣れる", "なれる", "", "verb", "quen với (N に 慣れる)", "にほんの せいかつに なれて きました。", "Tôi đã dần quen với cuộc sống ở Nhật rồi."),
                            j_vocab("変わる", "かわる", "", "verb", "thay đổi (tự động từ)", "これから まちの ようすが かわって いく でしょう。", "Từ nay về sau diện mạo thành phố có lẽ sẽ tiếp tục thay đổi."),
                            j_vocab("買ってくる", "かってくる", "", "verb", "đi mua rồi quay lại", "コンビニで のみものを かって きます。", "Tôi chạy ra cửa hàng tiện lợi mua đồ uống rồi về ngay."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Trạng thái có chủ đích (Vてある) & Xu hướng không/thời gian (Vてくる / Vていく)",
                                "N が [Tha động từ]て ある | Vて くる (đến hiện tại / đi rồi quay lại) | Vて いく (từ nay về sau / đi xa)",
                                "Khi dùng 「〜てある」, tân ngữ của tha động từ chuyển trợ từ từ を sang が (ví dụ: 名前を 書く → 名前が 書いて ある: Có tên được viết sẵn). Với thời gian: 「〜てきた」 diễn tả thay đổi đã diễn ra cho đến hiện tại (dần trở nên...), còn 「〜ていく」 diễn tả sự tiếp diễn hướng tới tương lai.",
                                [
                                    "へやの でんきが つけて あります。(Đèn trong phòng được ai đó bật sẵn.)",
                                    "さいきん すずしく なって きました ね。(Gần đây trời đã trở nên mát mẻ dần rồi nhỉ.)",
                                    "これからも まいにち にほんごを べんきょうして いきます。(Từ nay trở đi tôi vẫn sẽ tiếp tục học tiếng Nhật mỗi ngày.)",
                                ],
                                [
                                    "Lỗi thường gặp: dùng tự động từ với 〜てある (まどが あいて あります) → Đúng: まどが あいています (tự động từ) hoặc まどが あけて あります (tha động từ).",
                                    "Lỗi thường gặp: nhầm 「かって きます」 (đi mua rồi quay về ngay) với 「かって いきます」 (mua sẵn mang đi theo trên đường).",
                                ],
                            )
                        ],
                        "summary": [
                            "Tự động từ + ている (trạng thái tự nhiên) ≠ Tha động từ + てある (trạng thái do ai đó làm sẵn).",
                            "てくる = hướng về hiện tại / đi rồi quay về; ていく = hướng về tương lai / đi xa dần.",
                        ],
                        **j_pedagogy(
                            [
                                "So sánh hai câu: まどが あいています (cửa sổ đang mở) vs まどが あけて あります (cửa sổ được ai đó mở sẵn).",
                                "Đặt 1 câu sự thay đổi cho đến nay (〜てきました) và 1 câu nỗ lực tương lai (〜ていきます).",
                            ],
                            "Mẫu chuyển đổi trợ từ: かべに ポスターを はりました → かべに ポスターが はって あります。",
                            "Viết 3 câu miêu tả phòng họp đã được chuẩn bị sẵn dùng 〜てあります (ghế xếp sẵn, tài liệu đặt sẵn, tên viết trên bảng).",
                            ["Đổi trợ từ を thành が khi miêu tả trạng thái bằng 〜てある.", "Chỉ ghép tha động từ (開ける, 貼る, 書く, 並べる) với 〜てある."],
                            "Nối tiếp 3 mẫu Thể て của Bài 1.6.",
                            "Bài 1.8 học 14 chữ Kanji N4 Nhóm 2 về Di chuyển và Biến đổi.",
                        ),
                    },
                    [
                        j_mcq("Chọn câu ĐÚNG ngữ pháp diễn tả 'Trên bảng có tên được ai đó viết sẵn':", ["こくばんに なまえが かいて あります。", "こくばんに なまえを かいて います。", "こくばんに なまえが かいて いります。", "こくばんに なまえを かけて あります。"], "こくばんに なまえが かいて あります。", "Trạng thái có chủ đích dùng [Danh từ] が + [Tha động từ て] + あります."),
                        j_mcq("Câu 「さいきん すずしく なって きました ね」 diễn tả điều gì?", ["Gần đây trời đang dần trở nên mát mẻ hơn", "Ngày mai trời sẽ bắt đầu trở nên nóng hơn", "Phòng mát mẻ vì ai đó đã mở cửa sổ sẵn", "Tôi chạy ra ngoài hóng mát rồi quay lại"], "Gần đây trời đang dần trở nên mát mẻ hơn", "「〜て きました」 diễn tả quá trình biến đổi dần dần từ quá khứ cho đến thời điểm hiện tại."),
                        j_mcq("Bạn đang ngồi cùng bạn bè và muốn nói 'Tớ chạy đi mua nước rồi quay lại ngay':", ["ちょっと のみものを かって きます。", "ちょっと のみものを かって いきます。", "ちょっと のみものを かって あります。", "ちょっと のみものを かって しまいます。"], "ちょっと のみものを かって きます。", "「Vて きます」 diễn tả đi ra ngoài thực hiện hành động rồi quay trở lại vị trí ban đầu."),
                        j_fill("Điền 3 chữ Hiragana hoàn thành câu quyết tâm tương lai: これからも がんばって ___ ます。(sẽ tiếp tục cố gắng)", ["いき"], "Diễn tả hành động tiếp diễn từ hiện tại về tương lai dùng 「Vて いきます」.", hint="2 chữ Hiragana, thể ます bỏ ます của いく"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u2-l3-kanji-movement-change",
                    "Bài 1.8: Kanji N4 Nhóm 2 — Di chuyển & Biến đổi (動・止・歩・走・起・寝・着・送・届・運・集・変・増・減)",
                    "vocabulary",
                    "Nhận diện và đọc đúng 14 chữ Kanji N4 về vận động, giao nhận, tập hợp và biến đổi tăng – giảm.",
                    {
                        "introduction": (
                            "14 chữ Kanji Nhóm 2 xuất hiện rất nhiều trong câu chuyện đời sống, giao thông, mua hàng trực tuyến "
                            "(送る gửi đi, 届く được giao tới, 運ぶ vận chuyển) và tin tức ngắn (変える thay đổi, 増える tăng, 減る giảm)."
                        ),
                        "learning_objectives": [
                            "Đọc đúng bộ Kanji vận động – sinh hoạt: 動・止・歩・走・起・寝.",
                            "Đọc đúng bộ Kanji giao nhận – tập trung: 着・送・届・運・集.",
                            "Đọc đúng bộ Kanji biến đổi: 変・増・減 và nhận diện trong các từ ghép phổ biến.",
                        ],
                        "kanji_list": [
                            j_kanji("動・止", "chuyển động / dừng lại", "ドウ・シ", "うご(く)・と(まる)/と(める)", ["動く (うごく)", "止まる (とまる)", "運動 (うんどう: thể thao)", "中止 (ちゅうし: hủy)"], "Cặp đối nghĩa xuất hiện nhiều trên biển báo giao thông."),
                            j_kanji("歩・走", "đi bộ / chạy", "ホ・ソウ", "ある(く)・はし(る)", ["歩く (あるく)", "走る (はしる)", "散歩 (さんぽ: đi dạo)"], "Chú ý 歩 đọc ぽ trong 散歩 (さんぽ)."),
                            j_kanji("起・寝・着", "thức dậy / ngủ / đến nơi-mặc", "キ・シン・チャク", "お(きる)・ね(る)・き(る)/つ(く)", ["起きる (おきる)", "寝る (ねる)", "着く (つく: đến nơi)", "着物 (きもの)"], "着 có 2 âm Kun quan trọng: 着る (mặc) và 着く (đến nơi)."),
                            j_kanji("送・届・運", "gửi / giao tới / vận chuyển", "ソウ・ウン", "おく(る)・とど(く)/とど(ける)・はこ(ぶ)", ["送る (おくる)", "届く (とどく)", "運ぶ (はこぶ)", "運転 (うんてん: lái xe)"], "Nhóm động từ giao nhận hàng và chuyển nhà."),
                            j_kanji("集・変", "tập hợp / thay đổi", "シュウ・ヘン", "あつ(まる)/あつ(める)・か(わる)/か(える)", ["集まる (あつまる)", "変わる (かわる)", "大変 (たいへん: vất vả)"], "変 trong 大変 (たいへん) và 変な (kỳ lạ)."),
                            j_kanji("増・減", "tăng lên / giảm đi", "ゾウ・ゲン", "ふ(える)/ふ(やす)・へ(る)/へ(らす)", ["増える (ふえる)", "減る (へる)", "増減 (ぞうげん)"], "Cặp đối nghĩa quan trọng dùng cùng 〜てくる / 〜ていく."),
                        ],
                        "vocabulary": [
                            j_vocab("運動", "うんどう", "", "noun", "tập thể dục / vận động", "けんこうの ために まいにち うんどうします。", "Vì sức khỏe tôi tập thể dục mỗi ngày."),
                            j_vocab("散歩", "さんぽ", "", "noun", "việc đi dạo", "あさ こうえんを さんぽします。", "Buổi sáng tôi đi dạo ở công viên."),
                            j_vocab("届く", "とどく", "", "verb", "được gửi tới / giao tới", "きのう ちゅうもんした ほんが とどきました。", "Quyển sách tôi đặt hôm qua đã giao tới rồi."),
                            j_vocab("運ぶ", "はこぶ", "", "verb", "mang vác / vận chuyển", "おもい にもつを はこびます。", "Tôi khuân hành lý nặng."),
                            j_vocab("集まる", "あつまる", "", "verb", "tập trung / tụ họp", "じゅうじに えきの まえに あつまります。", "10 giờ tập trung trước nhà ga."),
                            j_vocab("止まる", "とまる", "", "verb", "dừng lại (tự động từ)", "たいふうで でんしゃが とまって しまいました。", "Vì bão nên tàu điện bị dừng mất rồi."),
                        ],
                        "summary": [
                            "Cộng dồn Kanji N4 đến Bài 1.8: 14 + 14 = 28 chữ Kanji N4 cốt lõi.",
                            "Lưu ý đặc biệt: 着く (つく — đến nơi) và 着る (きる — mặc áo) viết cùng một chữ Kanji 「着」.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc to từng cặp trái nghĩa: 動く/止まる, 歩く/走る, 起きる/寝る, 増える/減る.",
                                "Phân biệt câu có 送る (tôi gửi đi) và 届く (bưu kiện được giao tới).",
                            ],
                            "Mẫu đối chiếu: 着く (えきに つく — đến ga) vs 着る (シャツを きる — mặc áo sơ mi).",
                            "Đọc nhanh 5 từ ghép không nhìn phiên âm: 運動, 散歩, 運転, 大変, 中止.",
                            ["Không đọc nhầm 運ぶ (はこぶ) thành 動く (うごく).", "Phân biệt 増える (ふえる — tăng) với 減る (へる — giảm)."],
                            "Tiếp nối 14 Kanji N4 Nhóm 1 ở Bài 1.3.",
                            "Bài 1.9 luyện nghe tình huống chuẩn bị sự kiện và sự cố dùng 6 mẫu Thể て.",
                        ),
                    },
                    [
                        j_mcq("Chữ Kanji 「着」 trong hai câu 「えきに 着く」 và 「シャツを 着る」 được đọc lần lượt là gì?", ["つく và きる", "きる và つく", "ちゃく và くる", "おく và きる"], "つく và きる", "着く (つく) = đến nơi; 着る (きる) = mặc (quần áo phần trên)."),
                        j_mcq("Cặp động từ trái nghĩa 「増える」 và 「減る」 có nghĩa và cách đọc lần lượt là gì?", ["ふえる (tăng) và へる (giảm)", "へる (tăng) và ふえる (giảm)", "うごく (chuyển động) và とまる (dừng)", "おくる (gửi) và とどく (nhận)"], "ふえる (tăng) và へる (giảm)", "増える (ふえる) = tăng lên; 減る (へる) = giảm xuống."),
                        j_match("Nối từ Kanji N4 Nhóm 2 với cách đọc Kana chính xác:", {"運動": "うんどう", "散歩": "さんぽ", "届く": "とどく", "運ぶ": "はこぶ"}, "運動=うんどう, 散歩=さんぽ, 届く=とどく, 運ぶ=はこぶ."),
                        j_fill("Viết cách đọc Hiragana của từ 「集まる」 (tập trung):", ["あつまる"], "集(あつ) + まる = あつまる.", hint="4 chữ Hiragana bắt đầu bằng あ"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u2-l4-preparation-listening",
                    "Bài 1.9: Nghe hiểu Chuẩn bị Sự kiện, Sự cố Nhỏ & Biến đổi Thói quen",
                    "listening",
                    "Nghe hiểu hội thoại chuẩn bị buổi tiệc chào đón bạn mới, phân biệt việc đã làm sẵn (〜てある/〜ておいた), việc cần làm và sự cố xảy ra (〜てしまった).",
                    {
                        "introduction": (
                            "Trong môi trường lớp học và công ty Nhật, phân công chuẩn bị sự kiện sử dụng dày đặc bộ 6 mẫu Thể て N4. "
                            "Bài nghe này rèn phản xạ nghe phân biệt rõ việc ĐÃ xong với việc CẦN làm ngay."
                        ),
                        "learning_objectives": [
                            "Nghe xác định chính xác hạng mục nào đã chuẩn bị sẵn (〜てある / 〜ておいた) và hạng mục nào bị thiếu hoặc gặp sự cố (〜てしまった).",
                            "Nhận biết nhanh ai sẽ đi mua bổ sung rồi quay lại (〜てきます).",
                            "Luyện nói phân công nhiệm vụ lịch sự dùng 〜ておきます và 〜てきます.",
                        ],
                        "vocabulary": [
                            j_vocab("会議室", "かいぎしつ", "", "noun", "phòng họp", "かいぎしつに いすが ならべて あります。", "Trong phòng họp có xếp sẵn ghế."),
                            j_vocab("紙コップ", "かみコップ", "", "noun", "cốc giấy", "かみコップを かって きます。", "Tôi đi mua cốc giấy rồi quay lại."),
                            j_vocab("足りる", "たりる", "", "verb", "đủ (số lượng)", "いすが たりません。", "Không đủ ghế."),
                            j_vocab("お皿", "おさら", "", "noun", "cái đĩa", "テーブルに おさらを ならべて おきます。", "Tôi xếp sẵn đĩa lên bàn."),
                        ],
                        "listening": j_listening(
                            [
                                "さとう：パーティーの じゅんび、どう です か。",
                                "らん：いすと テーブルは もう ならべて あります。のみものも れいぞうこに いれて おきました。",
                                "さとう：ありがとう！ケーキは もう とどきました か。",
                                "らん：はい、さっき とどきました。あ、でも すみません！かみコップを かう のを わすれて しまいました。",
                                "さとう：だいじょうぶ です よ。わたしは いまから コンビニで かって きます。",
                                "らん：すみません、おねがいします。その あいだに、おさらを ならべて おきます ね。",
                            ],
                            [
                                "Sato: Công tác chuẩn bị bữa tiệc thế nào rồi?",
                                "Lan: Bàn ghế đã được xếp sẵn rồi ạ. Đồ uống tôi cũng đã để sẵn vào tủ lạnh rồi.",
                                "Sato: Cảm ơn nhé! Bánh ngọt đã giao tới chưa?",
                                "Lan: Vâng, vừa mới giao tới lúc nãy. À nhưng xin lỗi anh! Tôi lỡ quên mua cốc giấy mất rồi.",
                                "Sato: Không sao đâu. Bây giờ tôi chạy ra cửa hàng tiện lợi mua rồi quay lại ngay.",
                                "Lan: Xin lỗi, nhờ anh nhé. Trong lúc đó tôi sẽ xếp sẵn đĩa ra bàn.",
                            ],
                            "Lập danh sách 4 món đồ trong lúc nghe: Bàn ghế (xong) · Đồ uống (xong) · Bánh (đã giao) · Cốc giấy (quên → Sato đi mua) · Đĩa (Lan xếp sẵn).",
                            ["ならべて あります", "いれて おきました", "わすれて しまいました", "かって きます"],
                        ),
                        "speaking": j_speaking(
                            "Đóng vai trưởng nhóm báo cáo tiến độ chuẩn bị phòng họp (ghế đã xếp sẵn, tài liệu đã in sẵn, nhưng quên bút nên bạn sẽ đi lấy rồi quay lại).",
                            "いすは もう ならべて あります。しりょうも コピーして おきました。あ、ペンを わすれて しまいました。いまから とって きます。",
                            [
                                "Chú ý phân biệt rõ nhịp âm giữa ならべて あります và いれて おきました.",
                                "Đọc mềm mại cụm すみません、わすれて しまいました để thể hiện sự chân thành.",
                            ],
                        ),
                        "summary": [
                            "Cả 4 mẫu てある, ておく, てしまう, てくる xuất hiện tự nhiên trong cùng một hội thoại chuẩn bị công việc.",
                            "Nghe kỹ chữ 「でも」 (nhưng) vì đây thường là tín hiệu chuyển sang sự cố hoặc việc còn thiếu.",
                        ],
                        **j_pedagogy(
                            [
                                "Nghe đoạn thoại 2 lần và tích dấu công việc đã xong so với công việc chưa xong.",
                                "Đọc đuổi vai Sato và Lan để rèn ngữ điệu xử lý tình huống tự nhiên.",
                            ],
                            "Tín hiệu nghe N4: 「あ、でも…」 + 「〜て しまいました」 → báo hiệu vấn đề cần giải quyết ngay sau đó.",
                            "Tự nghĩ 1 sự cố nhỏ khi tổ chức sinh nhật và nói 2 câu báo lỗi + giải pháp bằng てしまう và てくる.",
                            ["Phân biệt chính xác việc Sato làm (mua cốc giấy) và việc Lan làm tiếp (xếp đĩa).", "Nhận ra bánh ngọt đã giao tới rồi (さっき とどきました)."],
                            "Luyện nghe tổng hợp toàn bộ Unit 1.2.",
                            "Bài 1.10 đọc – viết nhật ký thử trải nghiệm mới để tổng kết Chương 1 N4.",
                        ),
                    },
                    [
                        j_mcq("Trong hội thoại, Lan đã lỡ quên chuẩn bị món đồ nào?", ["Cốc giấy (かみコップ)", "Đồ uống trong tủ lạnh", "Bánh ngọt đặt giao", "Bàn và ghế phòng tiệc"], "Cốc giấy (かみコップ)", "Lan xin lỗi: 「かみコップを かう のを わすれて しまいました」.", ex_type="listening_comprehension"),
                        j_mcq("Trong lúc anh Sato chạy ra cửa hàng tiện lợi, bạn Lan sẽ làm gì?", ["Xếp sẵn đĩa ra bàn", "Gọi điện giục tiệm bánh", "Dọn dẹp lại phòng họp", "Cho đồ uống vào tủ lạnh"], "Xếp sẵn đĩa ra bàn", "Lan nói ở câu cuối: 「その あいだに、おさらを ならべて おきます ね」.", ex_type="listening_comprehension"),
                        j_tf("Đúng hay Sai: Bánh ngọt đặt cho bữa tiệc vẫn chưa được giao tới.", False, "Sai. Lan xác nhận: 「はい、さっき とどきました」 (Vâng, vừa giao tới lúc nãy rồi)."),
                        j_fill("Điền động từ đúng dạng từ bài nghe (Hiragana): のみものも れいぞうこに いれて ___ ました。(để sẵn vào)", ["おき"], "いれて おく chia quá khứ là いれて おきました.", hint="2 chữ Hiragana, gốc lịch sự của おく"),
                    ],
                ),
                j_lesson(
                    "ja-n4-u2-l5-diary-reading-writing",
                    "Bài 1.10: Đọc & Viết Nhật ký Thử điều mới và Rút kinh nghiệm (Tổng kết Chương 1 N4)",
                    "reading",
                    "Đọc hiểu bài nhật ký N4 dài ~180 ký tự dùng đầy đủ 6 mẫu Thể て + mệnh đề định ngữ và viết bài nhật ký 6–7 câu của bản thân.",
                    {
                        "introduction": (
                            "Bài tổng kết Chương 1 N4 đưa toàn bộ cấu trúc từ Bài 1.1 đến Bài 1.9 vào một bài viết kể chuyện đời thường "
                            "chân thực: lần đầu tự nấu món ăn Nhật và những bài học rút ra."
                        ),
                        "learning_objectives": [
                            "Đọc hiểu trôi chảy đoạn văn N4 có kết hợp mệnh đề định ngữ, danh từ hóa và 5 mẫu Thể て mở rộng.",
                            "Nắm bắt mạch cảm xúc của tác giả: chuẩn bị (ておく) → thử làm (てみる) → sai sót nhỏ (てしまう) → tiến bộ (てきた / ていく).",
                            "Viết bài nhật ký 6–7 câu kể lại một lần bạn thử làm việc mới.",
                        ],
                        "vocabulary": [
                            j_vocab("初めて", "はじめて", "", "adverb", "lần đầu tiên", "はじめて すしを つくって みました。", "Lần đầu tiên tôi thử làm sushi."),
                            j_vocab("調べる", "しらべる", "", "verb", "tra cứu / tìm hiểu", "インターネットで つくりかたを しらべて おきました。", "Tôi đã tìm hiểu sẵn cách làm trên mạng."),
                            j_vocab("塩", "しお", "", "noun", "muối", "しおを すこし いれすぎて しまいました。", "Tôi lỡ cho hơi nhiều muối mất rồi."),
                            j_vocab("次", "つぎ", "", "noun", "lần tiếp theo", "つぎは もっと じょうずに つくりたい です。", "Lần tới tôi muốn làm khéo hơn nữa."),
                        ],
                        "reading": j_reading(
                            "きのう、初めて 自分 で 日本 の 肉じゃが（にくじゃが）を 作って みました。\n"
                            "作る 前に、インターネット で 作り方 を 調べて、スーパー で 必要な 野菜 を 買って おきました。\n"
                            "台所 に 調味料（ちょうみりょう）が 並べて あった ので、順調（じゅんちょう）に 始めました。\n"
                            "ところが、途中（とちゅう）で 友だち から 電話 が 来て、少し 火 を 止め忘れた ため、ちょっと 焦げて（こげて）しまいました。\n"
                            "でも、食べて みたら、味 は 思った より おいしかった です。\n"
                            "最近 少しずつ 料理 に 慣れて きました。これからも いろいろな 料理 を 作って いきたい です。",
                            "Hôm qua, lần đầu tiên tôi tự thử nấu món thịt hầm khoai tây Nikujaga của Nhật. Trước khi nấu, tôi đã tra sẵn cách làm trên mạng và mua sẵn rau củ cần thiết ở siêu thị. Vì gia vị đã được xếp sẵn trong bếp nên tôi bắt đầu rất suôn sẻ. Thế nhưng giữa chừng bạn gọi điện tới, tôi hơi quên tắt bếp nên món ăn bị cháy xém một chút mất rồi. Tuy vậy khi ăn thử thì vị lại ngon hơn tôi nghĩ. Gần đây tôi đã dần quen với việc nấu ăn từng chút một. Từ nay về sau tôi cũng muốn tiếp tục thử nấu thêm nhiều món khác nữa.",
                            title="Bài đọc Chương 1 N4: 初めて 作って みた 日本料理",
                            reading_questions=[
                                "Chỉ ra 5 mẫu Thể て N4 trong bài: 作って みました, 買って おきました, 並べて あった, 焦げて しまいました, 慣れて きました / 作って いきたい.",
                                "Tìm nguyên nhân khiến món ăn bị cháy xém nhẹ (ところが...).",
                            ],
                        ),
                        "writing": j_writing(
                            "Viết bài nhật ký 6–7 câu kể lại một lần đầu bạn thử làm điều mới (nấu món ăn, tự đi du lịch, thuyết trình tiếng Nhật...), dùng tối thiểu 3 mẫu Thể て N4 (ておく, てみる, てしまう, てくる/ていく).",
                            "せんしゅう、はじめて じぶんで おこのみやきを つくって みました。まえの ひに ざいりょうを かって おきました。とちゅうで しょうゆを いれすぎて しまいました が、たべて みたら とても おいしかった です。さいきん りょうりが すこし じょうずに なって きました。これからも いろいろな にほん りょうりを つくって いきたい です。",
                            [
                                "Sử dụng tự nhiên và chính xác tối thiểu 3 mẫu Thể て mở rộng của Chương 1.",
                                "Có ít nhất 1 mệnh đề định ngữ hoặc danh từ hóa chuẩn Thể thông thường.",
                                "Mạch chuyện rõ ràng: Chuẩn bị → Thực hiện → Kết quả/Cảm nhận → Hướng tới tương lai.",
                            ],
                            word_count_target="120-190 ký tự tiếng Nhật",
                        ),
                        "summary": [
                            "Chương 1 N4 hoàn thiện 2 trụ cột quan trọng nhất: Thể thông thường/Định ngữ và 6 mẫu Thể て mở rộng.",
                            "Bạn đã tích lũy 28 chữ Kanji N4 mới trên nền ~105 Kanji N5.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc bài 初めて 作って みた 日本料理 và tóm tắt theo 4 bước: Chuẩn bị → Sự cố → Cảm nhận → Dự định.",
                                "Viết bài nhật ký 6–7 câu rồi tự kiểm tra từng mẫu Thể て đã dùng đúng sắc thái chưa.",
                            ],
                            "Tín hiệu chuyển ngoặt trong văn đọc N4: 「ところが」 (Thế nhưng / Ấy vậy mà) luôn báo hiệu biến cố bất ngờ.",
                            "Đọc to toàn bộ bài nhật ký của bạn trong 1 phút không vấp.",
                            ["Phân biệt 並べて あった (đã xếp sẵn từ trước) với 買って おきました (tự mua sẵn).", "Hiểu rõ dù hơi cháy nhẹ nhưng mùi vị vẫn ngon hơn kỳ vọng."],
                            "Khép lại toàn bộ Chương 1 JLPT N4.",
                            "Chương 2 chuyển sang Thể Khả năng (可能形), Tự/Tha động từ và Tình huống Di chuyển – Đời sống thực tế.",
                        ),
                    },
                    [
                        j_mcq("Trong bài đọc, vì sao món Nikujaga lại bị cháy xém một chút?", ["Vì nghe điện thoại của bạn giữa chừng nên hơi quên tắt bếp", "Vì quên không tra cách làm trên mạng trước khi nấu", "Vì siêu thị hết rau củ cần thiết", "Vì trong bếp không có sẵn gia vị"], "Vì nghe điện thoại của bạn giữa chừng nên hơi quên tắt bếp", "Bài đọc viết: 「途中で 友だち から 電話 が 来て、少し 火 を 止め忘れた ため、ちょっと 焦げて しまいました」.", ex_type="reading_comprehension"),
                        j_mcq("Cảm nhận của tác giả khi ăn thử món ăn mình tự nấu như thế nào?", ["Vị ngon hơn so với suy nghĩ ban đầu", "Quá mặn nên không thể ăn được", "Nhạt và chưa chín khoai tây", "Giống hệt ngoài nhà hàng sang trọng"], "Vị ngon hơn so với suy nghĩ ban đầu", "Bài đọc nêu: 「食べて みたら、味 は 思った より おいしかった です」.", ex_type="reading_comprehension"),
                        j_order("Sắp xếp thành câu 'Gần đây tôi đã dần quen với việc nấu ăn':", ["さいきん", "すこし ずつ", "りょうりに", "なれて", "きました。"], "なれて きました diễn tả quá trình dần trở nên quen thuộc tính đến hiện tại."),
                        j_fill("Điền từ chuyển ngoặt nghĩa là 'Thế nhưng / Ấy vậy mà' (4 chữ Hiragana xuất hiện trong bài đọc):", ["ところが"], "「ところが」 là liên từ mở câu diễn tả tình huống bất ngờ trái với diễn biến suôn sẻ trước đó.", hint="4 chữ Hiragana bắt đầu bằng とこ"),
                    ],
                ),
            ],
            "unit_assessment": [
                j_mcq("[Đánh giá Unit 1.2 N4] Chọn câu đúng nghĩa 'Cửa sổ được ai đó mở sẵn rồi':", ["まどが あけて あります。", "まどが あいて あります。", "まどを あけて あります。", "まどが あけて おきます。"], "まどが あけて あります。", "Tha động từ 開ける kết hợp てあります và đánh dấu đối tượng bằng が."),
                j_mcq("[Đánh giá Unit 1.2 N4] Chọn câu đúng nghĩa 'Tôi lỡ làm vỡ cốc mất rồi':", ["コップを わって しまいました。", "コップを わって おきました。", "コップを わって みました。", "コップを わって あります。"], "コップを わって しまいました。", "Sự cố ngoài ý muốn kèm tiếc nuối luôn dùng 「〜て しまいました」."),
                j_fill("[Đánh giá Unit 1.2 N4] Điền 2 chữ Hiragana để nói 'thử đọc quyển sách này': この ほんを よんで ___ ます。", ["み"], "Thử làm gì dùng 「Vて みます」 (bỏ ます là み).", hint="1 chữ Hiragana gốc lịch sự của みる"),
            ],
        },
    ],
    "chapter_assessment": [
        j_mcq("[Kiểm tra Chương 1 N4] Chọn câu có mệnh đề định ngữ và Thể thông thường ĐÚNG hoàn toàn:", ["ははが つくった りょうりを たべて みました。", "ははは つくりました りょうりを たべて みました。", "ははが つくった の りょうりを たべて みました。", "ははが つくって りょうりを たべて みました。"], "ははが つくった りょうりを たべて みました。", "Chủ ngữ phụ dùng が, động từ chia Thể thông thường (つくった), đặt trực tiếp trước danh từ りょうり."),
        j_mcq("[Kiểm tra Chương 1 N4] Chọn cách dùng ĐÚNG cho cặp 「〜ておく」 và 「〜てある」:", ["テストの まえに ふくしゅうして おきます。つくえに ようしが おいて あります。", "テストの まえに ふくしゅうして あります。つくえに ようしが おいて おきます。", "テストの まえに ふくしゅうして しまいます。つくえに ようしが おきあります。", "テストの まえに ふくしゅうして みます。つくえを ようしが おいて あります。"], "テストの まえに ふくしゅうして おきます。つくえに ようしが おいて あります。", "Tự chuẩn bị trước dùng ておく; miêu tả tờ giấy đang nằm sẵn trên bàn dùng Nが + てあります."),
        j_mcq("[Kiểm tra Chương 1 N4] Câu 「にほんごが すこし ずつ わかって きました」 có nghĩa là gì?", ["Tôi đã dần dần hiểu tiếng Nhật hơn cho đến bây giờ.", "Tôi sẽ đi hỏi người khác về tiếng Nhật.", "Tôi lỡ quên hết tiếng Nhật mất rồi.", "Tôi đã chuẩn bị sẵn sách tiếng Nhật."], "Tôi đã dần dần hiểu tiếng Nhật hơn cho đến bây giờ.", "「〜て きました」 diễn tả quá trình biến đổi tích cực dần dần cho đến thời điểm hiện tại."),
        j_fill("[Kiểm tra Chương 1 N4] Viết dạng Thể thông thường phủ định quá khứ của 「行きます」 (Hiragana):", ["いかなかった"], "行きます → 行かない → いかなかった (6 chữ Hiragana).", hint="6 chữ Hiragana bắt đầu bằng い"),
    ],
}
