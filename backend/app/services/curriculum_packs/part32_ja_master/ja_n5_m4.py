"""JLPT N5 Master Curriculum — Module 4: Core Verb Conjugations (て・ない・た・Dictionary Forms).

Structure: 1 Unit × 5 Lessons = 5 Full Master Lessons + 1 Unit Assessment + Module 4 Assessment.
Covers:
- Lesson 4.1: て-form rules (Groups 1–3 + 行って exception), ～てください, ～ています.
- Lesson 4.2: Permission (～てもいいですか), Prohibition (～てはいけません), Sequence (～てから / ～て、～).
- Lesson 4.3: Dictionary form (～たい / ことができる), ない-form (～ないでください / ～なければなりません), た-form (～たことがあります / ～たり～たり).
- Lesson 4.4: Time connectors (前に / あとで / とき), State change (～くなる / ～になる) & Rules Listening.
- Lesson 4.5: Experience, Classroom Rules & Plans (Reading + Writing + Speaking synthesis).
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

JA_N5_MODULE_4: dict = {
    "title": "Chương 4: Hệ thống Thể Động từ Cốt lõi N5 (て・Từ điển・ない・た)",
    "description": (
        "Chinh phục cột mốc quan trọng nhất của JLPT N5: chia chính xác 4 thể động từ nền tảng "
        "(て・Từ điển・ない・た) cùng các mẫu câu yêu cầu, xin phép, cấm đoán, trải nghiệm và nối mệnh đề."
    ),
    "objectives": [
        "Chia chính xác thể て của toàn bộ 3 nhóm động từ (kể cả ngoại lệ 行って) mà không cần tra bảng.",
        "Sử dụng thành thạo ～てください, ～ています, ～てもいいですか, ～てはいけません và ～てから.",
        "Nắm vững thể Từ điển, thể ない, thể た cùng các mẫu câu kinh nghiệm, nghĩa vụ và trạng thái biến đổi.",
    ],
    "units": [
        {
            "title": "Unit 4.1: Làm chủ Thể て, Thể Từ điển, Thể ない, Thể た & Nối mệnh đề N5",
            "description": "Trọn bộ phép chia động từ N5 và ứng dụng trong yêu cầu, nội quy, trải nghiệm và kế hoạch.",
            "lessons": [
                j_lesson(
                    "ja-n5-u7-l1-te-form-requests",
                    "Bài 4.1: Quy tắc chia Thể て (Nhóm 1–3), Yêu cầu (〜てください) & Tiếp diễn (〜ています)",
                    "grammar",
                    "Chia chuẩn xác thể て của cả 3 nhóm động từ (nhớ ngoại lệ 行って) và vận dụng hai mẫu câu quan trọng nhất: yêu cầu lịch sự và hành động đang diễn ra.",
                    {
                        "introduction": (
                            "Thể て (て形) là chiếc chìa khóa mở ra hơn 10 mẫu câu cốt lõi từ N5 đến N3. "
                            "Chỉ cần thuộc 5 nhóm đuôi nhỏ của Động từ Nhóm 1, còn Nhóm 2 và Nhóm 3 lại cực kỳ đơn giản."
                        ),
                        "learning_objectives": [
                            "Thuộc lòng 4 quy tắc chia thể て Nhóm 1: い・ち・り→って | み・び・に→んで | き→いて (trừ 行きます→行って) | ぎ→いで | し→して.",
                            "Chia nhanh Nhóm 2 (bỏ ます + て) và Nhóm 3 (来ます→来て, します→して).",
                            "Dùng đúng 「Vて ください」 (xin hãy...) và 「Vて います」 (đang làm / trạng thái hiện tại).",
                        ],
                        "vocabulary": [
                            j_vocab("待ちます", "まちます", "", "verb", "chờ đợi (→ 待って)", "ちょっと まって ください。", "Xin hãy chờ một chút."),
                            j_vocab("呼びます", "よびます", "", "verb", "gọi (→ 呼んで)", "タクシーを よんで ください。", "Xin hãy gọi taxi giúp tôi."),
                            j_vocab("急ぎます", "いそぎます", "", "verb", "vội vã (→ 急いで)", "いそいで ください。", "Xin hãy nhanh lên."),
                            j_vocab("開けます", "あけます", "", "verb", "mở (Nhóm 2 → 開けて)", "まどを あけて ください。", "Xin hãy mở cửa sổ."),
                            j_vocab("閉めます", "しめます", "", "verb", "đóng (Nhóm 2 → 閉めて)", "ドアを しめて ください。", "Xin hãy đóng cửa."),
                            j_vocab("住みます", "すみます", "", "verb", "sinh sống (→ 住んで)", "いま ハノイに すんでいます。", "Hiện tại tôi đang sống ở Hà Nội."),
                            j_vocab("知ります", "しります", "", "verb", "biết (→ 知って)", "その みせを しっています か。", "Bạn có biết cửa hàng đó không?"),
                        ],
                        "grammar": [
                            j_grammar(
                                "Quy tắc chia Thể て & Mẫu 〜てください / 〜ています",
                                "Nhóm 1: い・ち・り→って / み・び・に→んで / き→いて / ぎ→いで / し→して | Nhóm 2: bỏ ます+て | Nhóm 3: きて・して",
                                "Ngoại lệ duy nhất của Nhóm 1 là 行きます → 行って (KHÔNG phải 行いて). Mẫu 「Vて ください」 dùng nhờ vả, hướng dẫn lịch sự. Mẫu 「Vて います」 diễn tả (1) hành động đang diễn ra ngay lúc nói hoặc (2) trạng thái kéo dài (đang sống ở..., có biết..., đã kết hôn).",
                                [
                                    "ここに なまえを かいて ください。(Xin hãy viết tên vào đây.)",
                                    "いま あめが ふっています。(Bây giờ trời đang mưa.)",
                                    "たなかさんは おおさかに すんでいます。(Anh Tanaka đang sống ở Osaka.)",
                                ],
                                [
                                    "Lỗi thường gặp: chia 行きます thành いいて → Đúng: いって (行って).",
                                    "Lỗi thường gặp: trả lời phủ định của 「知っていますか」 thành 「知っていません」 → Đúng: luôn nói 「知りません」 (Tôi không biết).",
                                ],
                            )
                        ],
                        "summary": [
                            "Thuộc câu thần chú Nhóm 1: い・ち・り→って | み・び・に→んで | き→いて (trừ 行って) | ぎ→いで | し→して.",
                            "Phủ định của 知っています (biết) là 知りません (không biết), KHÔNG dùng 知っていません.",
                        ],
                        **j_pedagogy(
                            [
                                "Luyện chia thể て liên tiếp cho 10 động từ: 買います, 待ちます, 帰ります, 飲みます, 呼びます, 書きます, 行きます, 急ぎます, 話します, 食べます.",
                                "Đặt 2 câu nhờ vả trong lớp học với 〜てください và 2 câu mô tả việc đang làm với 〜ています.",
                            ],
                            "Mẫu kiểm tra nhanh: 読みます (trước ます là み) → 読んで; 泳ぎます (ぎ) → 泳いで; 行きます (ngoại lệ) → 行って.",
                            "Viết 3 câu miêu tả những gì đang diễn ra xung quanh bạn ngay lúc này bằng 〜ています.",
                            ["Không chia nhầm 行きます thành いいて.", "Nhớ phủ định của 知っています là 知りません."],
                            "Kế thừa kiến thức 3 nhóm động từ từ Unit 3.1.",
                            "Bài 4.2 mở rộng thể て sang xin phép, cấm đoán và trình tự hành động.",
                        ),
                    },
                    [
                        j_mcq("Thể て ĐÚNG của động từ ngoại lệ 「行きます」 (đi) là gì?", ["行って (いって)", "行いて (いいて)", "行んで (いんで)", "行して (いして)"], "行って (いって)", "行きます là ngoại lệ duy nhất của đuôi き trong Nhóm 1: 行きます → 行って."),
                        j_mcq("Chọn dạng thể て ĐÚNG cho cặp 「飲みます」 và 「急ぎます」:", ["飲んで và 急いで", "飲って và 急いて", "飲いて và 急んで", "飲して và 急いで"], "飲んで và 急いで", "Nhóm 1: み・び・に → んで (飲んで); ぎ → いで (急いで)."),
                        j_mcq("Khi ai đó hỏi 「たなかさんの でんわばんごうを しっています か」, cách trả lời phủ định ĐÚNG là:", ["いいえ、しりません。", "いいえ、しっていません。", "いいえ、しりませんでした。", "いいえ、しって ください。"], "いいえ、しりません。", "Phủ định tự nhiên của 知っています (biết) luôn là 「知りません」 (không biết)."),
                        j_fill("Chia động từ 「書きます」 (viết) sang thể て (Hiragana): ここに なまえを ___ ください。", ["かいて"], "書きます (かきます) thuộc Nhóm 1 đuôi き → いて: かいて.", hint="3 chữ Hiragana kết thúc bằng いて"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u7-l2-permission-sequence",
                    "Bài 4.2: Xin phép (〜てもいいですか), Cấm đoán (〜てはいけません) & Trình tự (〜てから)",
                    "grammar",
                    "Hỏi xin phép lịch sự, nêu quy định cấm đoán nơi công cộng và diễn đạt chuỗi hành động liên tiếp bằng thể て.",
                    {
                        "introduction": (
                            "Từ cùng một dạng thể て bạn vừa học, chỉ cần thay phần đuôi phía sau là diễn đạt được 3 chức năng "
                            "cực kỳ thiết yếu trong đời sống Nhật Bản: xin phép, cảnh báo cấm đoán và kể chuỗi việc làm theo thứ tự."
                        ),
                        "learning_objectives": [
                            "Hỏi xin phép lịch sự với 「Vても いいですか」 và đáp lại đồng ý hoặc từ chối khéo.",
                            "Diễn đạt nội quy cấm đoán với 「Vては いけません」 (không được phép...).",
                            "Phân biệt nối hành động liên tiếp 「V1て、V2」 với nhấn mạnh hoàn tất trước rồi mới làm 「V1てから、V2」.",
                        ],
                        "vocabulary": [
                            j_vocab("写真", "しゃしん", "", "noun", "bức ảnh", "ここで しゃしんを とっても いいですか。", "Tôi chụp ảnh ở đây được không?"),
                            j_vocab("撮ります", "とります", "", "verb", "chụp (ảnh) (→ 撮って)", "いっしょに しゃしんを とりましょう。", "Cùng chụp ảnh nhé."),
                            j_vocab("座ります", "すわります", "", "verb", "ngồi (→ 座って)", "ここに すわっても いいですか。", "Tôi ngồi ở đây được không?"),
                            j_vocab("入ります", "はいります", "", "verb", "vào (Nhóm 1 → 入って)", "へやに はいっても いいですか。", "Tôi vào phòng được không?"),
                            j_vocab("使います", "つかいます", "", "verb", "sử dụng (→ 使って)", "テストの とき、じしょを つかっては いけません。", "Khi làm bài kiểm tra không được dùng từ điển."),
                            j_vocab("洗います", "あらいます", "", "verb", "rửa (→ 洗って)", "てを あらってから、ごはんを たべます。", "Rửa tay xong rồi tôi mới ăn cơm."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Xin phép (〜てもいいですか) · Cấm đoán (〜てはいけません) · Trình tự (〜てから)",
                                "Vて + も いいですか (được không?) | Vて + は いけません (không được phép) | V1て から、V2 (sau khi V1 thì V2)",
                                "Khi từ chối lời xin phép của người khác, người Nhật thường nói mềm mỏng 「すみません、ちょっと…」 thay vì nói thẳng 「いけません」 (chỉ dùng いけません cho nội quy, biển báo hoặc giáo viên/bác sĩ dặn dò).",
                                [
                                    "ここに すわっても いいですか。— はい、どうぞ。(Tôi ngồi đây được không? — Vâng, xin mời.)",
                                    "びじゅつかんで しゃしんを とっては いけません。(Không được chụp ảnh trong bảo tàng.)",
                                    "しゅくだいを おわってから、ゲームを します。(Làm xong bài tập rồi mới chơi game.)",
                                ],
                                [
                                    "Lỗi thường gặp: dùng 「〜てから」 nối liên tiếp 3–4 lần trong một câu → Đúng: mỗi câu chỉ dùng 1 lần てから; chuỗi nhiều hành động dùng V1て、V2て、V3.",
                                    "Lỗi thường gặp: nhầm 入ります (はいります — Nhóm 1 → 入って) thành Nhóm 2 (はいりて).",
                                ],
                            )
                        ],
                        "summary": [
                            "Xin phép: Vても いいですか; Nội quy cấm: Vては いけません; Sau khi làm xong: V1てから、V2.",
                            "Ghi nhớ 帰ります (かえります) và 入ります (はいります) đều là động từ Nhóm 1 (→ 帰って, 入って).",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc to 3 biển báo cấm quen thuộc dùng 〜てはいけません (chụp ảnh, dùng điện thoại, ăn uống trong thư viện).",
                                "Viết 2 câu thói quen buổi sáng dùng 〜てから (ví dụ rửa mặt xong rồi ăn sáng).",
                            ],
                            "Mẫu chuyển đổi: 撮ります (Nhóm 1 đuôi り → って) → 撮っても いいですか / 撮っては いけません。",
                            "Đặt 2 câu xin phép trong lớp học (mở cửa sổ, dùng từ điển) và 1 câu chuỗi hành động bằng てから.",
                            ["Không chia nhầm 入ります thành はいりて (đúng: はいって).", "Chỉ dùng 〜てから tối đa một lần trong mỗi câu."],
                            "Xây trực tiếp trên nền chia thể て của Bài 4.1.",
                            "Bài 4.3 chinh phục 3 thể động từ còn lại của N5: Thể Từ điển, Thể ない và Thể た.",
                        ),
                    },
                    [
                        j_mcq("Chọn câu xin phép lịch sự ĐÚNG: 'Tôi chụp ảnh ở đây được không?'", ["ここで しゃしんを とっても いいですか。", "ここで しゃしんを とっては いいですか。", "ここで しゃしんを とってから いいですか。", "ここで しゃしんを とりても いいですか。"], "ここで しゃしんを とっても いいですか。", "撮ります (Nhóm 1 đuôi り → って) + も いいですか."),
                        j_mcq("Câu nào diễn tả đúng nội quy: 'Không được sử dụng điện thoại trong lớp học'?", ["きょうしつで スマホを つかっては いけません。", "きょうしつで スマホを つかっても いいですか。", "きょうしつで スマホを つかって ください。", "きょうしつで スマホを つかってから いけません。"], "きょうしつで スマホを つかっては いけません。", "Mẫu 「Vては いけません」 diễn tả điều bị cấm hoặc nội quy không được phép làm."),
                        j_order("Sắp xếp thành câu 'Sau khi rửa tay thì ăn cơm':", ["てを", "あらってから、", "ごはんを", "たべます。"], "Trật tự chuẩn: V1てから (sau khi làm V1) + V2 (làm V2)."),
                        j_fill("Chia động từ 「入ります」 (vào) sang thể て (Hiragana): ここに ___ は いけません。(Không được vào đây)", ["はいって"], "入ります (はいります) thuộc Nhóm 1 (không phải Nhóm 2) nên thể て là 「はいって」.", hint="4 chữ Hiragana có âm ngắt っ"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u7-l3-dict-nai-ta-forms",
                    "Bài 4.3: Thể Từ điển (〜たい・ことができる), Thể ない & Thể た (Trải nghiệm · Liệt kê)",
                    "grammar",
                    "Chia thành thạo 3 thể cốt lõi còn lại của N5 (Từ điển, ない, た) và ứng dụng vào mong muốn, khả năng, nghĩa vụ và kinh nghiệm.",
                    {
                        "introduction": (
                            "Hoàn thành bài này đồng nghĩa bạn đã nắm trọn 4 thể động từ nền tảng của toàn bộ JLPT N5: "
                            "Thể て, Thể Từ điển (辞書形), Thể ない (ない形) và Thể た (た形). Đặc biệt, thể た có quy tắc chia "
                            "giống hệt thể て — chỉ cần đổi て→た và で→だ!"
                        ),
                        "learning_objectives": [
                            "Chia đúng Thể Từ điển (Nhóm 1: cột い→う; Nhóm 2: +る; Nhóm 3: くる・する) và dùng 「Vる ことができます」.",
                            "Chia đúng Thể ない (Nhóm 1: cột い→あ+ない, riêng い→わない; Nhóm 2: +ない; Nhóm 3: こない・しない) và dùng 「〜ないでください / 〜なければなりません」.",
                            "Chia nhanh Thể た (giống thể て: て→た, で→だ) và dùng 「〜た ことがあります」 (đã từng) và 「〜たり 〜たり します」 (lúc thì... lúc thì...).",
                        ],
                        "vocabulary": [
                            j_vocab("泳ぎます", "およぎます", "", "verb", "bơi lội (泳ぐ / 泳がない / 泳いだ)", "わたしは およぐ ことが できます。", "Tôi có thể bơi."),
                            j_vocab("忘れます", "わすれます", "", "verb", "quên (忘れる / 忘れない / 忘れた)", "パスポートを わすれないで ください。", "Xin đừng quên hộ chiếu."),
                            j_vocab("登ります", "のぼります", "", "verb", "leo (núi) (登る / 登らない / 登った)", "ふじさんに のぼった ことが あります。", "Tôi đã từng leo núi Phú Sĩ."),
                            j_vocab("運転します", "うんてんします", "", "verb", "lái xe (運転する / 運転しない)", "くるまを うんてんする ことが できます。", "Tôi có thể lái ô tô."),
                            j_vocab("欲しい", "ほしい", "", "i-adjective", "muốn có (danh từ)", "あたらしい パソコンが ほしい です。", "Tôi muốn có một chiếc máy tính mới."),
                            j_vocab("食べたい", "たべたい", "", "i-adjective", "muốn ăn (Vます bỏ ます + たい)", "にほんの すしが たべたい です。", "Tôi muốn ăn sushi Nhật Bản."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Tổng hợp 3 Thể (Từ điển · ない · た) & 6 Mẫu câu N5 Trọng tâm",
                                "Vる ことができます (có thể) | Vないで ください (xin đừng) | Vなければ なりません (phải) | Vた ことがあります (đã từng) | Vたり Vたり します",
                                "Chú ý hai ngoại lệ cực quan trọng của Thể ない: (1) Động từ kết thúc bằng い như 買います đổi sang わ (買わない, KHÔNG phải 買あない); (2) 来ます đổi cách đọc sang こない (来ない); (3) あります đổi thành ない. Ngoài ra, Vたい chia giống hệt tính từ đuôi い (たべたくない, たべたかった).",
                                [
                                    "ここで しゃしんを とらないで ください。(Xin đừng chụp ảnh ở đây.)",
                                    "あした テストが ありますから、べんきょうしなければ なりません。(Mai có bài thi nên tôi phải học.)",
                                    "にちようびは そうじを したり、ほんを よんだり します。(Chủ nhật tôi dọn dẹp, đọc sách và làm mấy việc linh tinh.)",
                                ],
                                [
                                    "Lỗi thường gặp: chia 買います sang thể ない thành かあない → Đúng: かわない (買わない).",
                                    "Lỗi thường gặp: quên động từ します ở cuối mẫu 「Vたり Vたり します」.",
                                ],
                            )
                        ],
                        "summary": [
                            "Thể た chia y hệt Thể て (đổi て→た, で→だ): 行って→行った, 飲んで→飲んだ, 泳いで→泳いだ.",
                            "Phân biệt: muốn CÓ vật (N が ほしい) vs muốn LÀM hành động (Vます + たい).",
                            "Nhớ 2 bẫy Thể ない: い→わない (買わない) và 来ます→こない.",
                        ],
                        **j_pedagogy(
                            [
                                "Lập bảng 4 cột (Thể ます / Từ điển / ない / た) cho 5 động từ đại diện: 買います, 飲みます, 食べます, 来ます, します.",
                                "Đặt 1 câu kinh nghiệm (〜たことがあります), 1 câu nghĩa vụ (〜なければなりません) và 1 câu lịch cuối tuần (〜たり〜たりします).",
                            ],
                            "Mẫu đối chiếu cùng 1 động từ: 買います → 買う (từ điển) → 買わない (ない) → 買った (た).",
                            "Viết 3 câu về bản thân: 1 việc bạn có thể làm, 1 việc bạn đã từng làm, và 1 việc bạn muốn làm năm nay.",
                            ["Không quên đổi い→わ trong 買わない, 会わない, 使わない.", "Luôn đóng câu liệt kê bằng します ở cuối 〜たり〜たりします."],
                            "Hoàn thiện bộ tứ thể động từ sau Thể て ở Bài 4.1–4.2.",
                            "Bài 4.4 luyện nghe nội quy, nối câu thời gian (前に/あとで/とき) và biến đổi trạng thái (くなる/になる).",
                        ),
                    },
                    [
                        j_mcq("Chọn dạng thể ない ĐÚNG của cặp 「買います」 (mua) và 「来ます」 (đến):", ["買わない và 来ない (こない)", "買あない và 来ない (きない)", "買らない và 来ない (くない)", "買わない và 来ない (きない)"], "買わない và 来ない (こない)", "Nhóm 1 đuôi い đổi sang わ (買わない); Nhóm 3 来ます đổi cách đọc sang こない."),
                        j_mcq("Câu nào có nghĩa 'Tôi đã từng leo núi Phú Sĩ'?", ["ふじさんに のぼった ことが あります。", "ふじさんに のぼる ことが あります。", "ふじさんに のぼって ことが あります。", "ふじさんに のぼらない ことが あります。"], "ふじさんに のぼった ことが あります。", "Diễn tả trải nghiệm 'đã từng làm gì' luôn dùng Thể た + ことがあります."),
                        j_order("Sắp xếp thành câu 'Xin đừng quên hộ chiếu':", ["パスポートを", "わすれないで", "ください。"], "Cấu trúc yêu cầu đừng làm gì: Vない + で ください。."),
                        j_fill("Chia động từ 「読みます」 (đọc) sang thể た (Hiragana): この ほんを ___ ことが あります。", ["よんだ"], "読みます → thể て là よんで → đổi で thành だ được thể た 「よんだ」.", hint="3 chữ Hiragana kết thúc bằng だ"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u7-l4-connectors-listening",
                    "Bài 4.4: Nghe Hướng dẫn Nội quy, Nối thời gian (前に・あとで・とき) & Biến đổi (くなる・になる)",
                    "listening",
                    "Nghe hiểu hướng dẫn nội quy ký túc xá/thư viện; sử dụng chính xác 前に, あとで, とき và mẫu biến đổi trạng thái くなる/になる.",
                    {
                        "introduction": (
                            "Khi sống và học tập tại Nhật, bạn sẽ liên tục nghe hướng dẫn trình tự (trước khi làm A / sau khi làm B / khi C) "
                            "và các quy định nên làm – không được làm. Bài học kết hợp ngữ pháp nối mệnh đề N5 với bài nghe thực tế."
                        ),
                        "learning_objectives": [
                            "Phân biệt dạng động từ trước 前に (luôn là Thể Từ điển Vる) và trước あとで (luôn là Thể た Vた).",
                            "Dùng đúng 「〜とき」 (khi...) và biến đổi trạng thái 「い-adj くなる / な-adj・N になる」 (trở nên...).",
                            "Nghe nắm chính xác các quy định được phép, bị cấm và bắt buộc trong hướng dẫn bằng lời.",
                        ],
                        "vocabulary": [
                            j_vocab("前（に）", "まえに", "", "noun", "trước khi (Vる 前に)", "ねる まえに はを みがきます。", "Trước khi ngủ tôi đánh răng."),
                            j_vocab("後（で）", "あとで", "", "noun", "sau khi (Vた あとで)", "しごとが おわった あとで、のみに いきます。", "Sau khi xong việc tôi đi uống nước."),
                            j_vocab("時", "とき", "", "noun", "khi / lúc", "ひまな とき、おんがくを ききます。", "Khi rảnh rỗi tôi nghe nhạc."),
                            j_vocab("消します", "けします", "", "verb", "tắt (đèn/điện) (→ 消して)", "へやを でる まえに でんきを けして ください。", "Trước khi ra khỏi phòng xin hãy tắt đèn."),
                            j_vocab("暗くなります", "くらくなります", "", "verb", "trở nên tối đi", "ごじに なると くらくなります。", "Đến 5 giờ là trời tối dần."),
                            j_vocab("元気になります", "げんきになります", "", "verb", "trở nên khỏe lại", "くすりを のんで、げんきに なりました。", "Uống thuốc xong tôi đã khỏe lại."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Trước/Sau/Khi (前に・あとで・とき) & Biến đổi trạng thái (くなる / になる)",
                                "Vる / Nの + 前に | Vた / Nの + あとで | い-adj(bỏ い)+くなる | な-adj / N + になる",
                                "Luôn chú ý cặp quy tắc vàng: trước 「前に」 dùng Thể Từ điển (kể cả khi cả câu ở quá khứ!), còn trước 「あとで」 dùng Thể た (kể cả khi cả câu ở tương lai!). Diễn tả sự biến đổi trạng thái: tính từ い đổi い→く+なる (暖かくなる), tính từ な và danh từ thêm になる (静かになる, 先生になる).",
                                [
                                    "にほんへ くる まえに、にほんごを べんきょうしました。(Trước khi đến Nhật, tôi đã học tiếng Nhật.)",
                                    "ごはんを たべた あとで、くすりを のみます。(Sau khi ăn cơm, tôi sẽ uống thuốc.)",
                                    "はるに なって、あたたかく なりました。(Sang xuân rồi, trời đã trở nên ấm áp hơn.)",
                                ],
                                [
                                    "Lỗi thường gặp: dùng thể quá khứ trước 前に (きた まえに) → Đúng: luôn dùng Thể Từ điển (くる まえに).",
                                    "Lỗi thường gặp: dùng になる cho tính từ đuôi い (あつい になる) → Đúng: あつく なる.",
                                ],
                            )
                        ],
                        "listening": j_listening(
                            [
                                "かんりにん：りょうの ルールを せつめいします。よく きいて ください。",
                                "かんりにん：まず、へやを でる まえに、かならず でんきと エアコンを けして ください。",
                                "かんりにん：つぎに、よる じゅういちじ から しずかに してください。おおきい おとを だしては いけません。",
                                "かんりにん：キッチンは まいにち つかっても いいです が、つかった あとで きれいに そうじしなければ なりません。",
                                "みん：はい、わかりました。きを つけます。",
                            ],
                            [
                                "Quản lý: Tôi sẽ giải thích nội quy ký túc xá. Xin hãy lắng nghe kỹ.",
                                "Quản lý: Trước hết, trước khi ra khỏi phòng, nhất định hãy tắt đèn và điều hòa.",
                                "Quản lý: Tiếp theo, từ 11 giờ đêm hãy giữ yên tĩnh. Không được gây tiếng động lớn.",
                                "Quản lý: Nhà bếp mỗi ngày đều được phép sử dụng, nhưng sau khi dùng xong phải dọn sạch sẽ.",
                                "Minh: Vâng, tôi hiểu rồi. Tôi sẽ chú ý.",
                            ],
                            "Liệt kê thành 3 cột trong khi nghe: (1) Trước khi ra khỏi phòng, (2) Sau 11 giờ đêm, (3) Khi dùng nhà bếp.",
                            ["へやを でる まえに (trước khi ra khỏi phòng)", "おおきい おとを だしては いけません", "つかった あとで そうじしなければ なりません"],
                        ),
                        "summary": [
                            "Vる 前に (trước khi — luôn Thể Từ điển) ≠ Vた あとで (sau khi — luôn Thể た).",
                            "Biến đổi trạng thái: い-adj → くなる (暖かくなる); な-adj / N → になる (静かになる, 医者になる).",
                        ],
                        **j_pedagogy(
                            [
                                "Nghe đoạn nội quy ký túc xá 2 lượt và nhắc lại 3 quy định chính.",
                                "Tập đặt 2 câu với 前に/あとで và 2 câu với くなる/になる.",
                            ],
                            "Mẫu kiểm tra thì: ごはんを 食べる 前に 手を 洗いました (vẫn dùng 食べる, không dùng 食べた).",
                            "Nói 3 nội quy tại thư viện hoặc lớp học bằng 〜てください, 〜てはいけません và 〜なければなりません.",
                            ["Không dùng Vた trước 前に.", "Đổi đúng い→く trước なる (暖かくなる, 上手になる)."],
                            "Kết nối 4 thể động từ của Bài 4.1–4.3 vào câu phức thời gian.",
                            "Bài 4.5 tổng hợp đọc – viết – nói về trải nghiệm và kế hoạch để khép lại Chương 4.",
                        ),
                    },
                    [
                        j_mcq("Theo hướng dẫn của người quản lý, cần làm gì TRƯỚC KHI ra khỏi phòng?", ["Tắt đèn và điều hòa", "Dọn dẹp nhà bếp", "Mở hết cửa sổ", "Gọi điện cho quản lý"], "Tắt đèn và điều hòa", "Quản lý dặn: 「へやを でる まえに、かならず でんきと エアコンを けして ください」.", ex_type="listening_comprehension"),
                        j_mcq("Chọn câu ĐÚNG ngữ pháp cho 「前に」 và 「あとで」:", ["にほんへ いく まえに、にほんごを べんきょうしました。", "にほんへ いった まえに、にほんごを べんきょうしました。", "ごはんを たべる あとで、くすりを のみました。", "ねる あとで、はを みがきました。"], "にほんへ いく まえに、にほんごを べんきょうしました。", "Trước 「前に」 luôn dùng Thể Từ điển (いく), trước 「あとで」 luôn dùng Thể た (たべた)."),
                        j_mcq("Chọn cách chia đúng cho câu 'Trời đã trở nên ấm áp hơn' (あたたかい → なる):", ["あたたかく なりました", "あたたかいに なりました", "あたたか なりました", "あたたかくて なりました"], "あたたかく なりました", "Tính từ đuôi い kết hợp với なる: bỏ い thêm く (あたたかく なります)."),
                        j_fill("Điền dạng động từ đúng trước 「あとで」 (Hiragana): つかった ___ で きれいに そうじします。(sau khi)", ["あと"], "Cụm cố định diễn đạt 'sau khi làm gì' là 「Vた あとで」.", hint="2 chữ Hiragana nghĩa là 'sau'"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u7-l5-experience-reading-writing",
                    "Bài 4.5: Đọc & Viết về Trải nghiệm, Kế hoạch (つもり) & Tổng kết Chương 4",
                    "reading",
                    "Đọc hiểu đoạn văn kể trải nghiệm học tiếng Nhật và dự định tương lai (〜つもりです), viết đoạn 6 câu tổng hợp các thể động từ N5.",
                    {
                        "introduction": (
                            "Bài cuối Chương 4 giới thiệu thêm mẫu dự định 「Vる つもりです」 (dự định sẽ làm) và tổng hợp "
                            "toàn bộ 4 thể động từ (て・Từ điển・ない・た) cùng từ nối vào bài đọc – viết – nói hoàn chỉnh."
                        ),
                        "learning_objectives": [
                            "Đọc hiểu đoạn văn 6–7 câu chứa đầy đủ Vています, Vたことがあります, VたりVたりします, Vなければなりません và Vるつもりです.",
                            "Sử dụng mẫu dự định 「Vる つもりです」 (dự định sẽ) và 「Vない つもりです」 (dự định không).",
                            "Viết đoạn văn ngắn kể về trải nghiệm học tiếng Nhật và dự định trong năm nay.",
                        ],
                        "vocabulary": [
                            j_vocab("つもり", "つもり", "", "noun", "dự định (Vる つもりです)", "らいねん にほんへ いく つもり です。", "Năm sau tôi dự định đi Nhật."),
                            j_vocab("旅行", "りょこう", "", "noun", "chuyến du lịch", "なつやすみに りょこうを します。", "Kỳ nghỉ hè tôi đi du lịch."),
                            j_vocab("練習します", "れんしゅうします", "", "verb", "luyện tập", "まいにち はつおんを れんしゅうします。", "Mỗi ngày tôi luyện phát âm."),
                            j_vocab("もっと", "もっと", "", "adverb", "hơn nữa / nhiều hơn", "もっと じょうずに なりたい です。", "Tôi muốn trở nên giỏi hơn nữa."),
                        ],
                        "reading": j_reading(
                            "わたしは 去年の 十月から 日本語 を 勉強しています。最初は ひらがな も あまり わかりませんでした が、\n"
                            "毎日 練習して、今 は 少しずつ 読める ように なりました。まだ 日本 へ 行った ことが ありません。\n"
                            "ですから、今年の 夏休み に 友だち と 東京 へ 旅行する つもり です。\n"
                            "東京 で おいしい ラーメン を 食べたり、古い お寺 を 見たり したい です。\n"
                            "行く 前に、もっと 漢字 を おぼえなければ なりません。",
                            "Tôi đang học tiếng Nhật từ tháng 10 năm ngoái. Ban đầu ngay cả Hiragana tôi cũng không hiểu lắm, nhưng luyện tập mỗi ngày nên bây giờ đã dần đọc được từng chút một. Tôi vẫn chưa từng đi Nhật Bản. Vì thế kỳ nghỉ hè năm nay tôi dự định đi du lịch Tokyo cùng bạn. Ở Tokyo tôi muốn ăn mì ramen ngon, ngắm chùa cổ và làm nhiều việc khác. Trước khi đi tôi phải nhớ thêm nhiều chữ Kanji hơn nữa.",
                            title="Bài đọc Chương 4: わたしの 日本語 と なつやすみの けいかく",
                            reading_questions=[
                                "Xác định 4 mẫu ngữ pháp Chương 4 xuất hiện trong bài đọc: 勉強しています, 行ったことがありません, 旅行するつもりです, おぼえなければなりません.",
                                "Tìm mục tiêu tác giả tự đặt ra trước khi lên đường sang Nhật.",
                            ],
                        ),
                        "speaking": j_speaking(
                            "Chia sẻ trong 3–4 câu bằng tiếng Nhật: bạn đang học tiếng Nhật bao lâu rồi, bạn đã từng đến Nhật chưa và dự định sắp tới của bạn là gì.",
                            "わたしは にほんごを べんきょうしています。まだ にほんへ いった ことが ありません。らいねん 東京へ いく つもり です。いく まえに、もっと べんきょうしなければ なりません。",
                            [
                                "Đọc trôi chảy cụm おぼえなければ なりません ở nhịp đều, không dừng đột ngột giữa なければ.",
                                "Luyện nối âm mềm mại cho 食べたり、見たり したい です.",
                            ],
                        ),
                        "writing": j_writing(
                            "Viết đoạn văn 5–6 câu kể việc bạn đang học, 1 trải nghiệm đã từng (hoặc chưa từng) có, và kế hoạch kỳ nghỉ tới bằng 〜つもりです.",
                            "わたしは まいにち にほんごを べんきょうしています。まだ ふじさんに のぼった ことが ありません。らいねん にほんへ いく つもり です。にほんへ いったら、すしを たべたり、しゃしんを とったり したい です。その まえに、もっと かんじを れんしゅうしなければ なりません。",
                            [
                                "Dùng đúng ít nhất 3 mẫu câu Chương 4 (Vています, Vたことがあります, Vるつもりです, VたりVたり, Vなければなりません).",
                                "Chia chính xác thể Từ điển trước 前に và つもり.",
                                "Đúng chính tả Kana và Kanji N5.",
                            ],
                            word_count_target="90-150 ký tự tiếng Nhật",
                        ),
                        "summary": [
                            "Dự định cá nhân rõ ràng: 「Vる つもりです」 (dự định làm) / 「Vない つもりです」 (dự định không làm).",
                            "Bạn đã làm chủ toàn bộ 4 thể động từ nền tảng của JLPT N5.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc bài わたしの 日本語 と なつやすみの けいかく và dịch ngược 2 câu chính sang tiếng Việt.",
                                "Hoàn thành bài viết kế hoạch 5–6 câu và đọc thành tiếng.",
                            ],
                            "Mẫu kết hợp たり + たい: ラーメンを 食べたり、お寺を 見たり したい です。(Muốn vừa ăn ramen, vừa ngắm chùa...).",
                            "Soạn một danh sách 3 việc bạn phải làm trước kỳ kiểm tra N5 bằng 〜なければなりません.",
                            ["Không dùng Vます trực tiếp trước つもり (phải dùng Vる hoặc Vない).", "Phân biệt まだ 行ったことがありません (vẫn chưa từng đi)."],
                            "Khép lại toàn bộ Chương 4 Hệ thống Thể Động từ N5.",
                            "Chương 5 hoàn thiện 100 Kanji N5, luyện Đọc – Nghe thực chiến và Đánh giá Năng lực N5.",
                        ),
                    },
                    [
                        j_mcq("Theo bài đọc, tác giả đã từng đi Nhật Bản chưa?", ["Chưa từng đi (まだ 行ったことがありません)", "Đã đi năm ngoái", "Đang sống ở Tokyo", "Đã đi hai lần vào mùa thu"], "Chưa từng đi (まだ 行ったことがありません)", "Câu 3 nêu rõ: 「まだ 日本 へ 行った ことが ありません」.", ex_type="reading_comprehension"),
                        j_mcq("Tác giả dự định phải làm gì TRƯỚC KHI đi Nhật?", ["Nhớ thêm nhiều chữ Kanji hơn nữa", "Mua một chiếc máy ảnh mới", "Học lái xe ô tô", "Chuyển nhà đến Osaka"], "Nhớ thêm nhiều chữ Kanji hơn nữa", "Câu cuối viết: 「行く 前に、もっと 漢字 を おぼえなければ なりません」.", ex_type="reading_comprehension"),
                        j_order("Sắp xếp thành câu 'Năm sau tôi dự định đi Nhật Bản':", ["らいねん", "にほんへ", "いく", "つもり です。"], "Mẫu dự định: Thể Từ điển (いく) + つもり です。."),
                        j_fill("Điền dạng đúng của なる để nói 'Tôi muốn trở nên giỏi hơn': もっと じょうずに ___ たい です。(なり)", ["なり"], "Vます bỏ ます + たい: なります → なりたい (muốn trở nên).", hint="2 chữ Hiragana bỏ đuôi ます của なります"),
                    ],
                ),
            ],
            "unit_assessment": [
                j_mcq("[Đánh giá Unit 4.1] Chọn câu ĐÚNG hoàn toàn về chia thể động từ:", ["あした テストが ありますから、はやく ねなければ なりません。", "あした テストが ありますから、はやく ねない なりません。", "あした テストが ありますから、はやく ねる なりません。", "あした テストが ありますから、はやく ねって なりません。"], "あした テストが ありますから、はやく ねなければ なりません。", "Mẫu nghĩa vụ 'phải làm gì' là Thể ない bỏ い + ければ なりません (寝ない → 寝なければ なりません)."),
                j_mcq("[Đánh giá Unit 4.1] Chọn dạng đúng điền vào chỗ trống: 「あめが ふっていますから、かさを ___ ください。」 (đừng quên)", ["わすれないで", "わすれて", "わすれなくて", "わすれるで"], "わすれないで", "Mẫu 'xin đừng làm gì' là Vないで ください (忘れないで ください)."),
                j_fill("[Đánh giá Unit 4.1] Chia động từ 「食べます」 sang thể た để điền vào mẫu liệt kê: パンを ___ り、コーヒーを のんだり します。", ["たべた"], "食べます (Nhóm 2) bỏ ます + た = たべた (→ たべたり).", hint="3 chữ Hiragana, thể た của 食べます"),
            ],
        },
    ],
    "chapter_assessment": [
        j_mcq("[Kiểm tra Chương 4] Chọn bộ 4 thể ĐÚNG của động từ 「飲みます」 (uống — lần lượt て / Từ điển / ない / た):", ["飲んで・飲む・飲まない・飲んだ", "飲って・飲む・飲ない・飲った", "飲んで・飲る・飲まない・飲った", "飲いて・飲む・飲わない・飲いだ"], "飲んで・飲む・飲まない・飲んだ", "Nhóm 1 đuôi み: て→んで, Từ điển→む, ない→まない, た→んだ."),
        j_mcq("[Kiểm tra Chương 4] Chọn câu diễn đạt ĐÚNG 'Trước khi ăn cơm, xin hãy rửa tay':", ["ごはんを たべる まえに、てを あらって ください。", "ごはんを たべた まえに、てを あらって ください。", "ごはんを たべて まえに、てを あらって ください。", "ごはんを たべない まえに、てを あらって ください。"], "ごはんを たべる まえに、てを あらって ください。", "Trước 「前に」 luôn dùng Thể Từ điển (たべる)."),
        j_mcq("[Kiểm tra Chương 4] Chọn câu ĐÚNG nghĩa 'Trời trở nên lạnh dần':", ["さむく なりました。", "さむいに なりました。", "さむて なりました。", "さむな なりました。"], "さむく なりました。", "Tính từ đuôi い kết hợp với なる đổi い thành く: さむい → さむく なりました."),
        j_fill("[Kiểm tra Chương 4] Chia động từ ngoại lệ 「行きます」 sang thể た (Hiragana): にほんへ ___ ことが あります。", ["いった"], "行きます → thể て là いって → thể た là いった.", hint="3 chữ Hiragana có âm ngắt っ"),
    ],
}
