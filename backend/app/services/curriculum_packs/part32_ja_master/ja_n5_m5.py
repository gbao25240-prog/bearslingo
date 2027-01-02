"""JLPT N5 Master Curriculum — Module 5: N5 Kanji Synthesis, Real-World Reading/Listening & Capstone Readiness.

Structure: 1 Unit × 5 Lessons = 5 Full Master Lessons + 1 Unit Assessment + Module 5 Assessment + JA_N5_FINAL_ASSESSMENT (12 Qs).
Covers:
- Lesson 5.1: Completing ~100 N5 Kanji foundation (places, family, body, numbers 100-10000, country/name).
- Lesson 5.2: High-frequency N5 Grammar & Particle Traps Review (は vs が, に vs で, Verb/Adj conjugation traps).
- Lesson 5.3: Practical N5 Reading (school notices, short emails, chat messages).
- Lesson 5.4: Integrated N5 Listening (directions, appointments, shopping & quick responses).
- Lesson 5.5: Cumulative N5 Readiness Capstone & Transition Guide to N4 (with explicit non-official-JLPT disclaimer).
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

JA_N5_MODULE_5: dict = {
    "title": "Chương 5: Tổng hợp 100 Kanji N5, Đọc – Nghe Thực chiến & Đánh giá Cấp độ N5",
    "description": (
        "Hoàn thiện ~100 chữ Kanji nền tảng N5, xử lý dứt điểm các bẫy trợ từ – chia thể hay sai nhất, "
        "luyện đọc thông báo/tin nhắn, nghe tổng hợp và đánh giá mức độ sẵn sàng chuyển tiếp lên JLPT N4."
    ),
    "objectives": [
        "Đọc và nhận diện trọn bộ ~100 chữ Kanji nền tảng JLPT N5 trong từ ghép và văn bản thực tế.",
        "Phân biệt chuẩn xác các cặp bẫy kinh điển: は/が, に/で, あります/います, きれい/あたらしい, 行って/帰って.",
        "Đọc hiểu thông báo ngắn, nghe hiểu hội thoại đời sống và hoàn thành bài đánh giá tổng kết JLPT N5.",
    ],
    "units": [
        {
            "title": "Unit 5.1: Tổng hợp Kanji N5, Bẫy Ngữ pháp, Đọc – Nghe Thực chiến & Sẵn sàng N5",
            "description": "Tổng hợp toàn diện 4 kỹ năng + Kanji N5 và đánh giá năng lực trước khi lên JLPT N4.",
            "lessons": [
                j_lesson(
                    "ja-n5-u8-l1-kanji-master-review",
                    "Bài 5.1: Hoàn thiện ~100 Kanji N5 (Giao thông · Cơ thể · Gia đình · Tiền tệ & Quốc gia)",
                    "vocabulary",
                    "Bổ sung 36 chữ Kanji N5 thiết yếu còn lại (đạt mốc ~95–100 chữ Kanji cốt lõi) và đọc thông thạo trong biển báo, hóa đơn, hồ sơ.",
                    {
                        "introduction": (
                            "Từ 59 chữ Kanji đã học ở Chương 2–3, bài học này bổ sung nhóm chữ còn lại về nhà ga – đường phố, "
                            "cơ thể, gia đình, trường lớp và đơn vị tiền tệ (百・千・万・円) để hoàn thiện nền tảng ~100 Kanji JLPT N5."
                        ),
                        "learning_objectives": [
                            "Đọc chuẩn bộ Kanji giao thông & địa điểm: 駅・電・車・道・店・校・社・国・東・西・南・北.",
                            "Đọc chuẩn bộ Kanji cơ thể & đời sống: 手・足・目・口・耳・名・友・花・男・女・子.",
                            "Đọc chính xác giá tiền bằng Kanji đơn vị lớn: 百 (100), 千 (1.000), 万 (10.000), 円 (yên) cùng biến âm 300/600/800/3000/8000.",
                        ],
                        "kanji_list": [
                            j_kanji("駅・電・車・道", "nhà ga / điện / xe / con đường", "エキ・デン・シャ・ドウ", "くるま・みち", ["駅 (えき)", "電車 (でんしゃ)", "自転車 (じてんしゃ)", "道 (みち)"], "Xuất hiện trên mọi biển chỉ đường và bản đồ Nhật Bản."),
                            j_kanji("店・校・社・国", "cửa hàng / trường / công ty / đất nước", "テン・コウ・シャ・コク", "みせ・くに", ["お店 (おみせ)", "学校 (がっこう)", "会社 (かいしゃ)", "外国 (がいこく)"], "Nhóm địa điểm công cộng tần suất cực cao."),
                            j_kanji("東・西・南・北", "Đông / Tây / Nam / Bắc", "トウ・セイ・ナン・ホク", "ひがし・にし・みなみ・きた", ["東京 (とうきょう)", "東口 (ひがしぐち: cửa Đông)", "北口 (きたぐち)"], "Dùng hàng ngày để tìm đúng cổng ra tại nhà ga Nhật."),
                            j_kanji("手・足・目・口・耳", "tay / chân / mắt / miệng / tai", "シュ・ソク・モク・コウ・ジ", "て・あし・め・くち・みみ", ["手紙 (てがみ: thư)", "出口 (でぐち: lối ra)", "入口 (いりぐち: lối vào)"], "Nhóm bộ phận cơ thể và từ ghép lối ra/lối vào."),
                            j_kanji("男・女・子・友・名・花", "nam / nữ / trẻ con / bạn / tên / hoa", "ダン・ジョ・シ・ユウ・メイ・カ", "おとこ・おんな・こ・とも・な・はな", ["男の子 (おとこのこ)", "友だち (ともだち)", "名前 (なまえ)", "花見 (はなみ)"], "Gặp liên tục trong hồ sơ cá nhân và hội thoại."),
                            j_kanji("父・母・兄・姉・弟・妹", "bố / mẹ / anh / chị / em trai / em gái", "フ・ボ・ケイ・シ・テイ・マイ", "ちち・はは・あに・あね・おとうと・いもうと", ["父 (ちち)", "母 (はは)", "兄弟 (きょうだい: anh chị em)"], "Nhóm Kanji gia đình cốt lõi."),
                            j_kanji("今・毎・週・午・半・間", "nay / mỗi / tuần / trưa / rưỡi / khoảng", "コン・マイ・シュウ・ゴ・ハン・カン", "いま・あいだ", ["今週 (こんしゅう)", "毎日 (まいにち)", "九時半 (くじはん)", "時間 (じかん)"], "Nhóm Kanji thời gian lịch biểu."),
                            j_kanji("右・左・出・入・立・言・会", "phải / trái / ra / vào / đứng / nói / gặp", "ウ・サ・シュツ・ニュウ・リツ・ゲン・カイ", "みぎ・ひだり・で(る)・はい(る)・た(つ)・い(う)・あ(う)", ["右側 (みぎがわ)", "出口 (でぐち)", "入口 (いりぐち)", "会社 (かいしゃ)"], "Nhóm Kanji chỉ phương hướng và hoạt động cơ bản."),
                            j_kanji("百・千・万・円", "trăm / nghìn / vạn / đồng yên", "ヒャク・セン・マン・エン", "まる(い)", ["三百円 (さんびゃくえん)", "八百円 (はっぴゃくえん)", "三千円 (さんぜんえん)", "一万円 (いちまんえん)"], "Chú ý biến âm đục/ngắt ở 300, 600, 800, 3000, 8000."),
                        ],
                        "vocabulary": [
                            j_vocab("出口", "でぐち", "", "noun", "lối ra", "えきの ひがしぐち で あいましょう。", "Chúng ta gặp nhau ở cửa Đông nhà ga nhé."),
                            j_vocab("入口", "いりぐち", "", "noun", "lối vào", "いりぐちの まえで まっています。", "Tôi đang đợi trước lối vào."),
                            j_vocab("手紙", "てがみ", "", "noun", "bức thư", "ははに てがみを かきました。", "Tôi đã viết thư cho mẹ."),
                            j_vocab("三百円", "さんびゃくえん", "", "noun", "300 yên", "この コーヒーは さんびゃくえん です。", "Cốc cà phê này giá 300 yên."),
                            j_vocab("八百円", "はっぴゃくえん", "", "noun", "800 yên", "ぜんぶで はっぴゃくえん です。", "Tổng cộng là 800 yên."),
                            j_vocab("三千円", "さんぜんえん", "", "noun", "3.000 yên", "くつを さんぜんえんで かいました。", "Tôi đã mua đôi giày với giá 3.000 yên."),
                        ],
                        "summary": [
                            "Bạn đã tiếp cận ~95–100 chữ Kanji cốt lõi định hướng JLPT N5 xuyên suốt 5 chương.",
                            "Thuộc 5 biến âm giá tiền hay ra thi nhất: 300 (さんびゃく), 600 (ろっぴゃく), 800 (はっぴゃく), 3000 (さんぜん), 8000 (はっせん).",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc to bảng 4 hướng 東・西・南・北 ghép với 口 (ぐち): 東口, 西口, 南口, 北口.",
                                "Luyện đọc 5 mức giá có biến âm: 300円, 600円, 800円, 3000円, 8000円.",
                            ],
                            "Mẫu biến âm: 三百 = さんびゃく (biến đục); 六百 = ろっぴゃく (âm ngắt + bán đục); 八千 = はっせん (âm ngắt).",
                            "Nhìn nhanh 6 chữ ghép thực tế và đọc trong 10 giây: 出口, 入口, 東口, 手紙, 外国, 名前.",
                            ["Không đọc nhầm 300円 thành さんひゃくえん.", "Phân biệt 出口 (lối ra) với 入口 (lối vào)."],
                            "Tổng hợp tiếp nối 59 chữ Kanji Chương 2–3.",
                            "Bài 5.2 rà soát toàn bộ các bẫy ngữ pháp và trợ từ dễ mất điểm nhất ở N5.",
                        ),
                    },
                    [
                        j_mcq("Cách đọc ĐÚNG của hai mức giá 「300円」 và 「800円」 là gì?", ["さんびゃくえん và はっぴゃくえん", "さんひゃくえん và はちひゃくえん", "さんぴゃくえん và はびゃくえん", "みひゃくえん và やひゃくえん"], "さんびゃくえん và はっぴゃくえん", "300 đọc biến đục さんびゃく; 600 là ろっぴゃく; 800 là はっぴゃく."),
                        j_mcq("Từ ghép 「出口」 và 「入口」 có nghĩa lần lượt là gì?", ["lối ra và lối vào", "cửa Đông và cửa Tây", "nhà ga và cửa hàng", "bức thư và tên gọi"], "lối ra và lối vào", "出 (xuất — ra) + 口 (cửa) = 出口 (でぐち: lối ra); 入 (nhập — vào) + 口 = 入口 (いりぐち: lối vào)."),
                        j_match("Nối từ Kanji Chương 5 với cách đọc Kana chính xác:", {"手紙": "てがみ", "名前": "なまえ", "外国": "がいこく", "三千円": "さんぜんえん"}, "手紙=てがみ, 名前=なまえ, 外国=がいこく, 三千円=さんぜんえん."),
                        j_fill("Viết cách đọc Hiragana của 「六百」 (600):", ["ろっぴゃく"], "600 biến âm thành âm ngắt + bán đục: ろっぴゃく.", hint="5 chữ Hiragana có âm ngắt っ và bán đục ぴゃ"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u8-l2-grammar-traps-review",
                    "Bài 5.2: Hệ thống hóa Bẫy Trợ từ (は/が · に/で) & Bẫy Chia thể N5",
                    "grammar",
                    "Nhận diện và xử lý chính xác 6 nhóm lỗi kinh điển mà người Việt học JLPT N5 mắc nhiều nhất trước khi chuyển lên N4.",
                    {
                        "introduction": (
                            "Hầu hết điểm mất ở trình độ N5 không đến từ việc không biết từ vựng, mà từ 6 cái bẫy ngữ pháp "
                            "lặp đi lặp lại: nhầm は và が, nhầm に và で, dùng sai thì trước 前に/あとで, và chia nhầm nhóm động từ/tính từ ngoại lệ."
                        ),
                        "learning_objectives": [
                            "Phân biệt rõ chức năng của は (chủ đề / đối chiếu) và が (chủ ngữ mới / từ để hỏi / đối tượng của 好き・わかる・あります).",
                            "Phân biệt chắc chắn に (tồn tại, đích đến, mốc giờ) và で (nơi hành động, phương tiện, phạm vi so sánh).",
                            "Tránh sạch 4 bẫy chia từ: きれい/ゆうめい (tính từ な), いい (よかった), 入ります/帰ります (Nhóm 1), 行きます (行って).",
                        ],
                        "vocabulary": [
                            j_vocab("だれが", "だれが", "", "expression", "ai là người ... (từ để hỏi làm chủ ngữ)", "だれが この ケーキを つくりました か。", "Ai đã làm chiếc bánh ngọt này?"),
                            j_vocab("どちらが", "どちらが", "", "expression", "cái nào ... hơn", "バスと でんしゃと どちらが べんり です か。", "Giữa xe buýt và tàu điện cái nào tiện hơn?"),
                            j_vocab("もう", "もう", "", "adverb", "đã ... rồi (đi với quá khứ)", "もう ひるごはんを たべました か。", "Bạn đã ăn trưa chưa?"),
                            j_vocab("まだ", "まだ", "", "adverb", "vẫn chưa (đi với phủ định)", "いいえ、まだ です。", "Không, tôi vẫn chưa ăn."),
                        ],
                        "grammar": [
                            j_grammar(
                                "6 Quy tắc Vàng Tránh Bẫy Trợ từ & Chia thể JLPT N5",
                                "Từ để hỏi làm chủ ngữ → が | 好き・わかる・ある・いる → が | もう + Vました ↔ まだ + Vていません",
                                "Khi từ để hỏi (だれ, なに, どこ, どちら) đóng vai trò chủ ngữ câu hỏi, KHÔNG BAO GIỜ dùng は mà phải dùng が (ví dụ: だれが きましたか). Khi trả lời phủ định cho câu hỏi 「もう Vましたか」 (đã làm chưa?), câu chuẩn là 「いいえ、まだ です」 hoặc 「いいえ、まだ Vていません」 (KHÔNG dùng まだ Vませんでした!).",
                                [
                                    "だれが きょうしつに います か。— やまださんが います。(Ai đang ở trong lớp? — Có cô Yamada.)",
                                    "もう しゅくだいを しました か。— いいえ、まだ していません。(Bạn làm bài tập chưa? — Vẫn chưa làm.)",
                                    "へやに います (tồn tại → に) vs へやで べんきょうします (hành động → で).",
                                ],
                                [
                                    "Lỗi thường gặp: trả lời 「もう 食べましたか」 bằng 「いいえ、まだ 食べませんでした」 → Đúng: 「いいえ、まだ 食べていません」.",
                                    "Lỗi thường gặp: hỏi 「だれは きましたか」 → Đúng: 「だれが きましたか」.",
                                ],
                            )
                        ],
                        "summary": [
                            "Từ để hỏi làm chủ ngữ luôn đi với 「が」 (だれが, どれが, どちらが).",
                            "Trả lời phủ định cho 「もう Vましたか」 luôn dùng 「まだ Vていません」 (tuyệt đối không dùng まだ Vませんでした).",
                        ],
                        **j_pedagogy(
                            [
                                "Tự kiểm tra 6 cặp bẫy ngữ pháp và gạch chân các cặp bạn từng hay nhầm.",
                                "Luyện phản xạ hỏi – đáp 3 lượt với cặp 「もう Vましたか」 — 「いいえ、まだ Vていません」.",
                            ],
                            "Mẫu sửa lỗi kinh điển: もう 帰りましたか？ → Sai: まだ 帰りませんでした → Đúng: まだ 帰っていません。",
                            "Tìm và tự sửa lỗi sai trong 3 câu: ① だれは きましたか ② としょかんに ほんを よみます ③ きのうは いい でした.",
                            ["Sửa đúng ①→だれが, ②→としょかんで, ③→よかった です.", "Không nhầm まだ Vていません với まだ Vませんでした."],
                            "Rà soát toàn bộ ngữ pháp Chương 2–4.",
                            "Bài 5.3 thực hành đọc hiểu văn bản thực tế N5 (thông báo, tin nhắn, email ngắn).",
                        ),
                    },
                    [
                        j_mcq("Chọn câu trả lời phủ định ĐÚNG cho câu hỏi 「もう レポートを かきました か」 (Bạn đã viết báo cáo chưa?):", ["いいえ、まだ かいていません。", "いいえ、まだ かきませんでした。", "いいえ、もう かいていません。", "いいえ、まだ かきません。"], "いいえ、まだ かいていません。", "Phủ định của 「もう Vましたか」 luôn là 「いいえ、まだ Vていません」 (hoặc rút gọn 「いいえ、まだ です」)."),
                        j_mcq("Chọn trợ từ ĐÚNG khi từ để hỏi làm chủ ngữ: 「___ が いちばん やすい です か。」 (Cái nào rẻ nhất?)", ["どれ", "どの", "どこ", "だれ"], "どれ", "どれ (cái nào trong >=3 vật) đứng độc lập trước trợ từ が; どの phải đi kèm danh từ."),
                        j_mcq("Câu nào sau đây KHÔNG có lỗi ngữ pháp?", ["きのう としょかんで ともだちに あいました。", "きのうに としょかんに ともだちを あいました。", "きのう としょかんで ともだちを あいました。", "きのう としょかんに ともだちに あいました。"], "きのう としょかんで ともだちに あいました。", "きのう không có に; nơi hành động dùng で; gặp ai dùng に."),
                        j_fill("Điền trợ từ đúng (1 chữ Hiragana): ___ が その ケーキを つくりました か。(điền trợ từ sau だれ → chỉ điền 1 trợ từ)", ["が"], "Từ để hỏi làm chủ ngữ luôn đi với trợ từ 「が」: だれが.", hint="1 chữ Hiragana âm đục của か"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u8-l3-reading-notices-messages",
                    "Bài 5.3: Đọc hiểu Thực chiến N5 — Thông báo Trường học & Tin nhắn Ngắn",
                    "reading",
                    "Đọc hiểu nhanh thông báo sự kiện và tin nhắn đổi lịch hẹn có kết hợp ~100 Kanji N5, tìm chính xác ngày giờ, địa điểm và lưu ý quan trọng.",
                    {
                        "introduction": (
                            "Trong bài đọc thực tế và phần đọc hiểu JLPT N5, bạn thường gặp hai dạng văn bản ứng dụng cao nhất: "
                            "(1) Bảng thông báo trường học/cửa hàng và (2) Tin nhắn hoặc email ngắn từ bạn bè, thầy cô. "
                            "Kỹ năng cốt lõi là quét nhanh mốc thời gian, địa điểm và điều kiện ngoại lệ."
                        ),
                        "learning_objectives": [
                            "Quét nhanh thông tin 4W (Khi nào · Ở đâu · Mang gì · Lưu ý ngoại lệ) từ bảng thông báo tiếng Nhật.",
                            "Đọc hiểu tin nhắn báo thay đổi giờ hẹn và lý do ngắn dùng から.",
                            "Trả lời chính xác câu hỏi kiểm tra chi tiết không bị đánh lừa bởi phương án gây nhiễu.",
                        ],
                        "vocabulary": [
                            j_vocab("お知らせ", "おしらせ", "", "noun", "thông báo", "がっこうの おしらせを よみました。", "Tôi đã đọc thông báo của trường."),
                            j_vocab("持ち物", "もちもの", "", "noun", "đồ cần mang theo", "もちものは えんぴつと ノート です。", "Đồ mang theo là bút chì và vở."),
                            j_vocab("中止", "ちゅうし", "", "noun", "hủy bỏ / tạm ngưng", "あめの ときは ちゅうし です。", "Nếu trời mưa sẽ hủy bỏ."),
                            j_vocab("遅れます", "おくれます", "", "verb", "trễ / muộn", "でんしゃが おくれました。", "Tàu điện bị trễ."),
                        ],
                        "reading": j_reading(
                            "【日本語 クラス の お知らせ】\n"
                            "来週 の 土曜日（五月 十日）に 公園 で 花見（はなみ）パーティー を します。\n"
                            "時間：午前 十時半 から 午後 二時 まで\n"
                            "場所（ばしょ）：さくら 公園 の 北口 に 十時 十五分 に 集まって（あつまって）ください。\n"
                            "持ち物：飲み物 と おべんとう。カメラ を 持って きても いいです。\n"
                            "※ 雨 の とき は、学校 の 二階 の 教室 で します。中止 じゃありません。",
                            "[Thông báo lớp Tiếng Nhật] Thứ Bảy tuần sau (10/5) lớp sẽ tổ chức tiệc ngắm hoa ở công viên. Thời gian: 10:30 sáng đến 2:00 chiều. Địa điểm: Xin hãy tập trung lúc 10:15 tại Cửa Bắc Công viên Sakura. Đồ mang theo: Đồ uống và cơm hộp (được phép mang máy ảnh). Lưu ý: Nếu trời mưa sẽ tổ chức tại phòng học tầng 2 của trường, KHÔNG hủy.",
                            title="Thông báo thực tế N5: 日本語 クラス の お知らせ",
                            reading_questions=[
                                "Phân biệt giờ bắt đầu tiệc (10:30) và giờ tập trung (10:15) — đây là bẫy rất phổ biến ở N5.",
                                "Kiểm tra dòng lưu ý có dấu ※: trời mưa có hủy không hay đổi địa điểm?",
                            ],
                        ),
                        "writing": j_writing(
                            "Viết một tin nhắn ngắn (4 câu) gửi cho bạn Kenji báo rằng hôm nay bạn sẽ đến muộn 15 phút vì tàu điện đông, nhờ bạn ấy đợi trước cửa Đông nhà ga.",
                            "けんじさん、すみません。いま でんしゃが おくれています。じゅうごふん おくれます。えきの ひがしぐち の まえで まって ください。",
                            [
                                "Báo rõ tình huống/lý do và khoảng thời gian đến muộn.",
                                "Dùng đúng mẫu nhờ vả lịch sự 「〜て ください」.",
                                "Ngắn gọn, rõ địa điểm gặp mặt.",
                            ],
                            word_count_target="50-90 ký tự tiếng Nhật",
                        ),
                        "summary": [
                            "Khi đọc thông báo tiếng Nhật, LUÔN đọc kỹ dòng chú thích đánh dấu 「※」 ở cuối văn bản.",
                            "Phân biệt rạch ròi giờ tập trung (集まる時間) với giờ bắt đầu sự kiện.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc câu hỏi trước rồi mới quét thông báo để tìm mốc giờ, địa điểm và điều kiện trời mưa.",
                                "Viết tin nhắn báo đến muộn 4 câu theo tình huống thực tế.",
                            ],
                            "Kỹ thuật đọc thông báo: Thấy dấu 「※」 → 90% câu hỏi đọc hiểu sẽ kiểm tra đúng điều kiện ngoại lệ ở dòng đó!",
                            "Tóm tắt lại toàn bộ thông báo lớp Tiếng Nhật bằng 3 gạch đầu dòng tiếng Việt trong 30 giây.",
                            ["Không nhầm 10:15 (giờ tập trung) với 10:30 (giờ bắt đầu).", "Nhận ra trời mưa KHÔNG hủy mà chuyển vào lớp tầng 2."],
                            "Ứng dụng 100 Kanji và ngữ pháp N5 vào đọc văn bản thực tế.",
                            "Bài 5.4 luyện nghe tổng hợp đa tình huống N5.",
                        ),
                    },
                    [
                        j_mcq("Theo thông báo, học viên cần tập trung lúc mấy giờ tại Cửa Bắc công viên?", ["10 giờ 15 phút (十時十五分)", "10 giờ 30 phút (十時半)", "2 giờ chiều (午後二時)", "9 giờ 15 phút (九時十五分)"], "10 giờ 15 phút (十時十五分)", "10:30 là giờ bắt đầu tiệc, còn giờ tập trung ghi rõ là 「十時 十五分 に 集まって ください」.", ex_type="reading_comprehension"),
                        j_mcq("Nếu hôm đó trời mưa (雨のとき), buổi tiệc sẽ như thế nào?", ["Tổ chức tại phòng học tầng 2 của trường", "Hủy bỏ hoàn toàn", "Chuyển sang Chủ nhật tuần sau", "Vẫn tổ chức ngoài công viên"], "Tổ chức tại phòng học tầng 2 của trường", "Dòng ※ nêu rõ: 「雨 の とき は、学校 の 二階 の 教室 で します。中止 じゃありません」.", ex_type="reading_comprehension"),
                        j_tf("Đúng hay Sai: Theo thông báo, học viên không được phép mang máy ảnh đi theo.", False, "Sai. Thông báo ghi 「カメラ を 持って きても いいです」 (Được phép mang máy ảnh theo)."),
                        j_fill("Điền từ chỉ 'đồ mang theo' xuất hiện trong thông báo (Hiragana): ___ は のみものと おべんとう です。", ["もちもの"], "持ち物 (もちもの) nghĩa là vật dụng cần mang theo.", hint="4 chữ Hiragana bắt đầu bằng も"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u8-l4-listening-integrated-n5",
                    "Bài 5.4: Nghe hiểu Tổng hợp N5 — Hỏi đường, Mua sắm & Phản hồi Nhanh",
                    "listening",
                    "Nghe hiểu 3 tình huống giao tiếp thực tế liền mạch (hỏi đường, mua đồ ở cửa hàng, phản hồi giao tiếp nhanh) đúng tốc độ chuẩn N5.",
                    {
                        "introduction": (
                            "Bài nghe tổng hợp mô phỏng cấu trúc các tình huống nghe cốt lõi trình độ N5: "
                            "hiểu chỉ đường có rẽ trái/phải, nghe chọn món đồ theo yêu cầu của khách, và chọn câu đáp lại tự nhiên "
                            "trong giao tiếp hàng ngày."
                        ),
                        "learning_objectives": [
                            "Nghe theo dõi đúng trình tự chỉ đường: đi thẳng (まっすぐ), rẽ phải (みぎへ まがる), góc thứ hai.",
                            "Nghe lọc thông tin giá cả, màu sắc và kích cỡ trong hội thoại cửa hàng.",
                            "Phản xạ chọn câu hồi đáp lịch sự tự nhiên trong tình huống thực tế Nhật Bản.",
                        ],
                        "vocabulary": [
                            j_vocab("まっすぐ", "まっすぐ", "", "adverb", "đi thẳng", "この みちを まっすぐ いって ください。", "Xin hãy đi thẳng con đường này."),
                            j_vocab("右", "みぎ", "", "noun", "bên phải", "つぎの かどを みぎへ まがります。", "Rẽ phải ở góc đường tiếp theo."),
                            j_vocab("左", "ひだり", "", "noun", "bên trái", "ひだりがわに ぎんこうが あります。", "Bên trái có ngân hàng."),
                            j_vocab("曲がります", "まがります", "", "verb", "rẽ / quẹo (→ 曲がって)", "ひとつめの しんごうを ひだりへ まがって ください。", "Hãy rẽ trái ở đèn giao thông thứ nhất."),
                            j_vocab("信号", "しんごう", "", "noun", "đèn tín hiệu giao thông", "しんごうを わたります。", "Băng qua đèn giao thông."),
                        ],
                        "listening": j_listening(
                            [
                                "【かいわ 1：みちを きく】",
                                "おんな：すみません。ゆうびんきょくは どこ です か。",
                                "おとこ：この みちを まっすぐ いって、ひとつめの しんごうを ひだりへ まがって ください。みぎがわに あります よ。",
                                "【かいわ 2：みせで かいもの】",
                                "てんいん：いらっしゃいませ。どんな かばんを おさがし です か。",
                                "きゃく：かるくて、あたらしい かばんが ほしい です。くろい のは いくら です か。",
                                "てんいん：くろい かばんは さんぜんえん です。しろい のは にせんごひゃくえん です。",
                                "きゃく：じゃあ、くろい のを ください。",
                            ],
                            [
                                "[Hội thoại 1: Hỏi đường] Nữ: Xin lỗi, bưu điện ở đâu ạ? Nam: Đi thẳng đường này, đến đèn đỏ đầu tiên rẽ trái nhé. Nó ở phía bên phải đấy.",
                                "[Hội thoại 2: Mua sắm] Nhân viên: Kính chào quý khách. Quý khách tìm loại cặp nào ạ? Khách: Tôi muốn chiếc cặp nhẹ và mới. Cái màu đen bao nhiêu tiền ạ? Nhân viên: Cặp màu đen 3.000 yên, cái màu trắng 2.500 yên ạ. Khách: Vậy cho tôi lấy cái màu đen.",
                            ],
                            "Ở Hội thoại 1, vẽ mũi tên hướng đi trong đầu ngay khi nghe まっすぐ → ひだり → みぎがわ. Ở Hội thoại 2, đối chiếu màu sắc và mức giá tương ứng trước khi chốt lựa chọn cuối.",
                            ["まっすぐ いって (đi thẳng rồi)", "ひだりへ まがって (rẽ sang trái)", "くろい のを ください (cho tôi lấy cái màu đen)"],
                        ),
                        "speaking": j_speaking(
                            "Đóng vai người chỉ đường đến nhà ga: đi thẳng con đường này, rẽ phải ở đèn giao thông đầu tiên, nhà ga ở phía bên trái.",
                            "この みちを まっすぐ いって、ひとつめの しんごうを みぎへ まがって ください。えきは ひだりがわに あります よ。",
                            [
                                "Đọc rõ âm ngắt trong まっすぐ (ma-s-su-gu) và ひとつめ.",
                                "Phân biệt rõ 右 (みぎ) và 左 (ひだり) không ngập ngừng.",
                            ],
                        ),
                        "summary": [
                            "Chỉ đường cốt lõi: まっすぐ 行く (đi thẳng) · 右/左へ 曲がる (rẽ phải/trái) · 信号 (đèn giao thông).",
                            "Đại từ thay thế 「の」 giúp tránh lặp danh từ: くろい かばん → くろい の (cái màu đen).",
                        ],
                        **j_pedagogy(
                            [
                                "Nghe Hội thoại 1 và vẽ nhanh sơ đồ ngã tư + vị trí bưu điện.",
                                "Nghe Hội thoại 2 và ghi bảng 2 màu cặp + giá tiền + lựa chọn cuối của khách.",
                            ],
                            "Mẫu rút gọn tự nhiên: くろい かばん を ください → くろい の を ください (dùng の thay cho かばん đã nhắc trước đó).",
                            "Tự tập chỉ đường từ nhà bạn ra trạm xe buýt hoặc siêu thị gần nhất bằng 2 câu tiếng Nhật.",
                            ["Bắt đúng thứ tự: rẽ trái ở đèn đỏ đầu tiên → bưu điện ở bên phải.", "Không nhầm giá cặp đen (3.000 yên) với cặp trắng (2.500 yên)."],
                            "Tổng hợp kỹ năng nghe thực tế toàn khóa N5.",
                            "Bài 5.5 là bài Tổng kết Năng lực N5 & Định hướng chuyển tiếp lên JLPT N4.",
                        ),
                    },
                    [
                        j_mcq("Trong Hội thoại 1, để đến bưu điện cần làm theo trình tự nào?", ["Đi thẳng, rẽ trái ở đèn đỏ đầu tiên, bưu điện ở bên phải", "Đi thẳng, rẽ phải ở đèn đỏ đầu tiên, bưu điện ở bên trái", "Rẽ trái ngay lập tức rồi đi qua hai đèn đỏ", "Bưu điện nằm ngay đối diện nhà ga"], "Đi thẳng, rẽ trái ở đèn đỏ đầu tiên, bưu điện ở bên phải", "Người đàn ông chỉ rõ: 「まっすぐ いって、ひとつめの しんごうを ひだりへ まがって ください。みぎがわに あります」.", ex_type="listening_comprehension"),
                        j_mcq("Trong Hội thoại 2, khách hàng đã quyết định mua chiếc cặp nào với giá bao nhiêu?", ["Cặp màu đen giá 3.000 yên", "Cặp màu trắng giá 2.500 yên", "Cặp màu đen giá 2.500 yên", "Cặp màu trắng giá 3.000 yên"], "Cặp màu đen giá 3.000 yên", "Cặp đen giá さんぜんえん (3.000 yên) và khách chốt: 「じゃあ、くろい のを ください」.", ex_type="listening_comprehension"),
                        j_order("Sắp xếp thành câu chỉ đường 'Xin hãy rẽ phải ở góc đường tiếp theo':", ["つぎの", "かどを", "みぎへ", "まがって ください。"], "Trật tự chuẩn: Địa điểm rẽ (つぎの かどを) + Hướng (みぎへ) + まがって ください。."),
                        j_fill("Điền 1 chữ Hiragana thay thế cho danh từ 「かばん」 đã nhắc trước đó: くろい ___ を ください。", ["の"], "Dùng 「の」 sau tính từ để thay thế danh từ đã nêu trước đó (くろいの = cái màu đen).", hint="Trợ từ 1 chữ hàng な cũng dùng thay thế danh từ"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u8-l5-n5-readiness-capstone",
                    "Bài 5.5: Tổng kết Năng lực N5 & Lộ trình Chuyển tiếp lên JLPT N4",
                    "reading",
                    "Hệ thống hóa năng lực đầu ra N5 qua bài đọc – viết tổng hợp và chuẩn bị nền tảng chuyển tiếp trực tiếp sang giáo trình JLPT N4.",
                    {
                        "introduction": (
                            "Chúc mừng bạn đã đi trọn 40 bài học của Giáo trình Tiếng Nhật JLPT N5! "
                            "Lưu ý minh bạch: các bài kiểm tra trong BEARLINGO là bài đánh giá năng lực học tập định hướng chuẩn JLPT N5 "
                            "do BEARLINGO tự biên soạn, KHÔNG phải đề thi JLPT chính thức của Quỹ Giao lưu Quốc tế Nhật Bản (JF/JEES)."
                        ),
                        "learning_objectives": [
                            "Đọc hiểu bức thư cá nhân tổng hợp đủ kiến thức từ Chương 1 đến Chương 5.",
                            "Viết đoạn văn 6–7 câu tổng hợp: giới thiệu, sinh hoạt, trải nghiệm, so sánh và dự định lên N4.",
                            "Nắm rõ bước chuyển tiếp sang JLPT N4: từ Thể lịch sự (ます・です) sang Thể thông thường (普通形), mệnh đề định ngữ và thể khả năng.",
                        ],
                        "vocabulary": [
                            j_vocab("お元気ですか", "おげんきですか", "", "expression", "anh/chị có khỏe không?", "たなかさん、おげんきですか。", "Anh Tanaka, anh có khỏe không ạ?"),
                            j_vocab("おかげさまで", "おかげさまで", "", "expression", "trộm vía / nhờ ơn bạn (tôi khỏe)", "おかげさまで、げんき です。", "Cảm ơn bạn, tôi vẫn khỏe."),
                            j_vocab("これから", "これから", "", "adverb", "từ nay trở đi", "これから N4 を べんきょうします。", "Từ nay trở đi tôi sẽ học N4."),
                            j_vocab("頑張ります", "がんばります", "", "verb", "cố gắng / nỗ lực", "まいにち がんばります。", "Mỗi ngày tôi sẽ cố gắng."),
                        ],
                        "reading": j_reading(
                            "たなか先生 へ\n"
                            "お元気ですか。わたしは おかげさまで 元気 です。\n"
                            "日本 の 生活 に すこし なれました。毎日 電車 で 学校 へ 行って、友だち と 楽しく 勉強しています。\n"
                            "先週 の 日曜日、クラス の みんな と 鎌倉（かまくら）へ 行きました。天気 が よかった です。\n"
                            "古い お寺 を 見たり、おいしい おかし を 食べたり しました。海 も とても きれい でした。\n"
                            "まだ 漢字 が むずかしい です が、毎日 少し ずつ 練習しています。\n"
                            "これから もっと 勉強して、N4 の クラス で 頑張る つもり です。また 手紙 を 書きます ね。\n"
                            "みん より",
                            "Gửi cô Tanaka, Cô có khỏe không ạ? Nhờ ơn cô, em vẫn khỏe. Em đã quen dần một chút với cuộc sống ở Nhật. Mỗi ngày em đi tàu điện đến trường và học rất vui cùng bạn bè. Chủ nhật tuần trước, em cùng cả lớp đã đi Kamakura. Thời tiết rất đẹp. Chúng em vừa ngắm chùa cổ, vừa ăn bánh ngon. Biển cũng rất đẹp nữa. Kanji vẫn còn khó nhưng mỗi ngày em đều luyện tập từng chút một. Từ nay trở đi em dự định sẽ học chăm hơn nữa và cố gắng ở lớp N4. Em sẽ lại viết thư cho cô nhé. — Minh.",
                            title="Bài đọc Tổng kết N5: たなか先生への 手紙",
                            reading_questions=[
                                "Xác định cách mở đầu và kết thúc một bức thư lịch sự tiếng Nhật (〜へ ... 〜より).",
                                "Liệt kê toàn bộ các cấu trúc ngữ pháp N5 xuất hiện trong bức thư.",
                            ],
                        ),
                        "speaking": j_speaking(
                            "Tổng kết hành trình N5 của bạn trong 4 câu: bạn đã học được gì, phần nào bạn thấy thú vị nhất, và kế hoạch học N4 của bạn.",
                            "わたしは N5 の ひらがな、カタカナ、かんじ を べんきょうしました。にほんごの かいわが いちばん たのしい です。これから まいにち れんしゅうして、N4 を がんばる つもり です。",
                            [
                                "Đọc rõ âm mũi ん trước ば trong 頑張ります (đồng hóa nhẹ thành gam-ba-ri-ma-su).",
                                "Giữ nhịp đều và tự tin, không còn phụ thuộc vào Romaji.",
                            ],
                        ),
                        "writing": j_writing(
                            "Viết một bức thư ngắn 6 câu gửi giáo viên hoặc người bạn Nhật kể về việc học tiếng Nhật hiện tại, một chuyến đi hoặc kỷ niệm gần đây và mục tiêu học lên N4.",
                            "せんせい へ。おげんきですか。わたしは まいにち にほんごを べんきょうしています。せんしゅう ともだちと カフェへ いって、にほんごで はなしました。とても たのしかった です。これから もっと かんじを おぼえて、N4 を がんばる つもり です。",
                            [
                                "Mở thư bằng 「[Tên] へ」 và lời hỏi thăm 「お元気ですか」.",
                                "Kết hợp nhuần nhuyễn thì hiện tại tiếp diễn, quá khứ và dự định 「つもりです」.",
                                "Không sai trợ từ cơ bản は・が・を・に・で・へ.",
                            ],
                            word_count_target="100-160 ký tự tiếng Nhật",
                        ),
                        "summary": [
                            "Bạn đã hoàn thành đầy đủ 5 Chương, 8 Unit, 40 bài học của Giáo trình JLPT N5 BEARLINGO.",
                            "Bước tiếp theo: làm Bài kiểm tra cuối khóa N5 (đạt >= 70%) rồi mở Giáo trình JLPT N4 (bắt đầu ngay với Thể thông thường và Danh từ hóa).",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc trọn bức thư たなか先生への 手紙 không tra từ điển và tóm tắt nội dung chính.",
                                "Ôn lại các từ vựng yếu trong Trung tâm Ôn tập SRS trước khi làm Bài kiểm tra cuối khóa N5.",
                            ],
                            "Chuẩn bị cầu nối lên N4: 在 N5 bạn nói 食べます・食べました → bước sang Bài 1.1 của N4 bạn chuyển ngay sang Thể thông thường 食べる・食べた để nói chuyện thân mật và xây câu phức.",
                            "Hoàn thành bức thư 6 câu rồi thực hiện Bài kiểm tra cuối khóa N5 (12 câu tổng hợp).",
                            ["Hiểu rõ sự khác biệt giữa bài đánh giá học tập BEARLINGO và kỳ thi JLPT chính thức.", "Đạt tối thiểu 70% ở bài kiểm tra cuối khóa trước khi chuyển lên N4."],
                            "Tổng kết toàn bộ Giáo trình JLPT N5 (Bài 1.1–5.4).",
                            "Giáo trình JLPT N4 — Chương 1: Thể thông thường, Danh từ hóa & Mở rộng Thể て.",
                        ),
                    },
                    [
                        j_mcq("Trong bức thư gửi cô Tanaka, cuối tuần trước bạn Minh đã đi đâu cùng cả lớp?", ["Kamakura (鎌倉)", "Kyoto (京都)", "Osaka (大阪)", "Hokkaido (北海道)"], "Kamakura (鎌倉)", "Bức thư viết: 「先週 の 日曜日、クラス の みんな と 鎌倉 へ 行きました」.", ex_type="reading_comprehension"),
                        j_mcq("Trong thư, bạn Minh nhắc đến phần kiến thức nào vẫn còn khó nhưng đang luyện tập mỗi ngày?", ["Chữ Kanji (漢字)", "Bảng chữ Hiragana", "Cách xem giờ", "Cách hỏi đường"], "Chữ Kanji (漢字)", "Bức thư nêu: 「まだ 漢字 が むずかしい です が、毎日 少し ずつ 練習しています」.", ex_type="reading_comprehension"),
                        j_mcq("Trong tiếng Nhật, cách ghi 'Gửi cô Tanaka' ở đầu thư và 'Từ Minh' ở cuối thư lần lượt là gì?", ["たなか先生 へ và みん より", "たなか先生 より và みん へ", "たなか先生 は và みん を", "たなか先生 で và みん に"], "たなか先生 へ và みん より", "Người nhận dùng 「〜へ」 (gửi tới); người gửi ký tên cuối thư dùng 「〜より」 (từ)."),
                        j_fill("Điền câu đáp lịch sự khi được hỏi thăm 「お元気ですか」 (Hiragana): ___ 、げんき です。(nhờ ơn bạn)", ["おかげさまで"], "「おかげさまで」 là cụm lịch sự truyền thống đáp lại lời hỏi thăm sức khỏe.", hint="6 chữ Hiragana bắt đầu bằng おか"),
                    ],
                ),
            ],
            "unit_assessment": [
                j_mcq("[Đánh giá Unit 5.1] Chọn cách đọc ĐÚNG của 「800円」 và 「3000円」:", ["はっぴゃくえん và さんぜんえん", "はちひゃくえん và さんせんえん", "はっびゃくえん và さんっせんえん", "やひゃくえん và みせんえん"], "はっぴゃくえん và さんぜんえん", "800 = はっぴゃく; 3000 = さんぜん."),
                j_mcq("[Đánh giá Unit 5.1] Trả lời phủ định chuẩn xác cho 「もう ばんごはんを たべました か」:", ["いいえ、まだ たべていません。", "いいえ、まだ たべませんでした。", "いいえ、もう たべていません。", "いいえ、まだ たべません。"], "いいえ、まだ たべていません。", "Phủ định của 「もう Vましたか」 là 「いいえ、まだ Vていません」."),
                j_fill("[Đánh giá Unit 5.1] Điền hướng còn thiếu để nói 'rẽ phải' (Hiragana): つぎの しんごうを ___ へ まがって ください。", ["みぎ"], "右 (みぎ) = bên phải; 左 (ひだり) = bên trái.", hint="2 chữ Hiragana, âm Hán-Việt là Hữu"),
            ],
        },
    ],
    "chapter_assessment": [
        j_mcq("[Kiểm tra Chương 5] Chọn cặp từ Kanji và cách đọc ĐÚNG hoàn toàn:", ["出口 (でぐち) · 手紙 (てがみ) · 東口 (ひがしぐち)", "出口 (いりぐち) · 手紙 (てかみ) · 東口 (にしぐち)", "出口 (しゅつぐち) · 手紙 (しゅし) · 東口 (きたぐち)", "出口 (でくち) · 手紙 (てがみ) · 東口 (みなみぐち)"], "出口 (でぐち) · 手紙 (てがみ) · 東口 (ひがしぐち)", "出口 = でぐち (lối ra), 手紙 = てがみ (thư), 東口 = ひがしぐち (cửa Đông)."),
        j_mcq("[Kiểm tra Chương 5] Chọn câu có dùng đúng từ để hỏi làm chủ ngữ:", ["だれが あしたの パーティーに きます か。", "だれは あしたの パーティーに きます か。", "だれを あしたの パーティーに きます か。", "だれの あしたの パーティーに きます か。"], "だれが あしたの パーティーに きます か。", "Từ để hỏi (だれ, なに, どれ, どちら) làm chủ ngữ luôn đi với trợ từ 「が」."),
        j_mcq("[Kiểm tra Chương 5] Cụm từ nào dùng để báo 'vì trời mưa nên sự kiện sẽ không hủy mà tổ chức trong phòng học'?", ["雨 の とき は 教室 で します。中止 じゃありません。", "雨 の とき は 中止 です。", "雨 の とき も 公園 で します。", "雨 の とき は 休み でした。"], "雨 の とき は 教室 で します。中止 じゃありません。", "中止 (ちゅうし) là hủy bỏ; 中止 じゃありません nghĩa là không hủy."),
        j_fill("[Kiểm tra Chương 5] Viết từ Hiragana nghĩa là 'đi thẳng': この みちを ___ いって ください。", ["まっすぐ"], "まっすぐ (massugu) nghĩa là đi thẳng, có âm ngắt っ.", hint="4 chữ Hiragana có âm ngắt っ nhỏ"),
    ],
}


JA_N5_FINAL_ASSESSMENT: list[dict] = [
    j_mcq(
        "[Tổng kết JLPT N5 · Câu 1] Chọn cặp từ Kana khác nghĩa nhờ trường âm và âm ngắt:",
        ["おばさん/おばあさん và きて/きって", "ねこ/いぬ và やま/かわ", "かさ/ほん và つき/そら", "あさ/よる và はる/あき"],
        "おばさん/おばあさん và きて/きって",
        "おばさん(cô) vs おばあさん(bà) khác trường âm あ; きて(hãy đến) vs きって(con tem) khác âm ngắt っ.",
        points=20,
    ),
    j_mcq(
        "[Tổng kết JLPT N5 · Câu 2] Chọn cặp chữ Katakana tương ứng đúng với 'tòa nhà' và 'bia':",
        ["ビル và ビール", "ビール và ビル", "シーツ và シャツ", "パン và カフェ"],
        "ビル và ビール",
        "ビル (2 nhịp) là tòa nhà; ビール (3 nhịp, có trường âm ー) là bia.",
        points=20,
    ),
    j_mcq(
        "[Tổng kết JLPT N5 · Câu 3] Chọn câu giới thiệu và hỏi đồ vật ĐÚNG ngữ pháp:",
        ["この じしょは わたしの です。それは だれの です か。", "これ じしょは わたしの です。そのは だれの です か。", "このは わたしの じしょ です。あれ かばんは だれの です か。", "じしょの わたしは これ です。だれは それ です か。"],
        "この じしょは わたしの です。それは だれの です か。",
        "Trước danh từ dùng この/その/あの; đứng độc lập dùng これ/それ/あれ.",
        points=20,
    ),
    j_mcq(
        "[Tổng kết JLPT N5 · Câu 4] Chọn câu mô tả tồn tại và thời gian ĐÚNG hoàn toàn:",
        ["きょうしつに がくせいが 五人 います。じゅぎょうは 九時 から です。", "きょうしつで がくせいが 五人 あります。じゅぎょうは 九時 から です。", "きょうしつに がくせいが 五人 あります。じゅぎょうは 九時 で です。", "きょうしつを がくせいが 五人 います。じゅぎょうは 九時 に です。"],
        "きょうしつに がくせいが 五人 います。じゅぎょうは 九時 から です。",
        "Nơi tồn tại dùng に, người dùng います, bắt đầu từ mốc giờ dùng から.",
        points=20,
    ),
    j_mcq(
        "[Tổng kết JLPT N5 · Câu 5] Chọn cách đọc ĐÚNG của bộ 3 từ Kanji 「四人・四時・四月」:",
        ["よにん · よじ · しがつ", "よんにん · よんじ · よんがつ", "しにん · しじ · しがつ", "よにん · しじ · よがつ"],
        "よにん · よじ · しがつ",
        "4 người = よにん, 4 giờ = よじ, tháng 4 = しがつ.",
        points=20,
    ),
    j_mcq(
        "[Tổng kết JLPT N5 · Câu 6] Chọn câu ĐÚNG về trợ từ địa điểm hành động và phương tiện:",
        ["まいにち でんしゃで だいがくへ いって、としょかんで べんきょうします。", "まいにち でんしゃに だいがくへ いって、としょかんに べんきょうします。", "まいにちに でんしゃで だいがくを いって、としょかんで べんきょうします。", "まいにち あるいてで だいがくへ いって、としょかんで べんきょうします。"],
        "まいにち でんしゃで だいがくへ いって、としょかんで べんきょうします。",
        "まいにち không dùng に; phương tiện dùng で; nơi học tập dùng で.",
        points=20,
    ),
    j_mcq(
        "[Tổng kết JLPT N5 · Câu 7] Chọn câu chia tính từ quá khứ và phủ định ĐÚNG hoàn toàn:",
        ["きのうは てんきが よかった です が、きょうは あまり よくない です。", "きのうは てんきが いかった です が、きょうは あまり いい です。", "きのうは てんきが いいでした が、きょうは あまり いくない です。", "きのうは てんきが よくなかった です が、きょうは あまり いい です。"],
        "きのうは てんきが よかった です が、きょうは あまり よくない です。",
        "Tính từ いい đổi gốc sang よ- (よかった / よくない) và あまり luôn đi với phủ định.",
        points=20,
    ),
    j_mcq(
        "[Tổng kết JLPT N5 · Câu 8] Chọn câu so sánh ĐÚNG ngữ pháp:",
        ["いちねんの なかで あきが いちばん すずしくて すき です。", "いちねんの なかに あきを いちばん すずしくて すき です。", "いちねんの なかで あきより いちばん すずしい です。", "いちねんの なかを あきが いちばん すずしいで すき です。"],
        "いちねんの なかで あきが いちばん すずしくて すき です。",
        "Phạm vi so sánh nhất dùng で, đối tượng của 好き dùng が, nối い-adj dùng くて.",
        points=20,
    ),
    j_mcq(
        "[Tổng kết JLPT N5 · Câu 9] Chọn câu ĐÚNG cho cấu trúc xin phép, cấm đoán và trải nghiệm:",
        ["ここで しゃしんを とっても いいですか。— いいえ、とっては いけません。", "ここで しゃしんを とっては いいですか。— いいえ、とっても いけません。", "ここで しゃしんを とる ことが あります か。— はい、とる ことが あります。", "ここで しゃしんを とりても いいですか。— いいえ、とりては いけません。"],
        "ここで しゃしんを とっても いいですか。— いいえ、とっては いけません。",
        "Xin phép: Vても いいですか; Cấm đoán: Vては いけません (撮ります → 撮って).",
        points=20,
    ),
    j_mcq(
        "[Tổng kết JLPT N5 · Câu 10] Chọn câu dùng đúng 「前に」 và 「あとで」:",
        ["ごはんを たべる まえに てを あらいます。たべた あとで おちゃを のみます。", "ごはんを たべた まえに てを あらいます。たべる あとで おちゃを のみます。", "ごはんを たべて まえに てを あらいます。たべた あとで おちゃを のみます。", "ごはんを たべる まえに てを あらいます。たべて あとで おちゃを のみます。"],
        "ごはんを たべる まえに てを あらいます。たべた あとで おちゃを のみます。",
        "Trước 前に luôn dùng Thể Từ điển (たべる); trước あとで luôn dùng Thể た (たべた).",
        points=20,
    ),
    j_order(
        "[Tổng kết JLPT N5 · Câu 11] Sắp xếp thành câu 'Năm sau tôi dự định sẽ đi du lịch Nhật Bản cùng bạn':",
        ["らいねん", "ともだちと", "にほんへ", "りょこうする", "つもり です。"],
        "Trật tự chuẩn: Thời gian + Đồng hành (ともだちと) + Đích (にほんへ) + Vる つもり です。.",
        points=20,
    ),
    j_fill(
        "[Tổng kết JLPT N5 · Câu 12] Hoàn thành câu trả lời phủ định chuẩn cho 「もう しゅくだいを おわりました か」: いいえ、まだ おわって ___ 。(vẫn chưa xong)",
        ["いません"],
        "Phủ định của 「もう Vましたか」 luôn là 「いいえ、まだ Vていません」.",
        hint="4 chữ Hiragana phủ định của います",
        points=20,
    ),
]
