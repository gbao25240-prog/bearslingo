"""JLPT N5 Master Curriculum — Module 2: Core Communication, Time & Spatial Foundations.

Structure: 2 Units × 5 Lessons = 10 Full Master Lessons + 2 Unit Assessments + Module 2 Assessment.
Preserves legacy slug in-place:
- `ja-n5-intro-desu` (Unit 2.1, Lesson 1)
Covers:
- Unit 2.1: Self-introduction, N1 は N2 です/じゃありません, Demonstratives (これ/それ/あれ, この/その/あの), の, Kanji Group 1 (Numbers & People).
- Unit 2.2: Time, Days/Dates, Counters, Existence (あります/います), Locations, Family & Room, Kanji Group 2 (Time & Space).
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

JA_N5_MODULE_2: dict = {
    "title": "Chương 2: Giao tiếp Cơ bản, Thời gian & Không gian (JLPT N5)",
    "description": (
        "Xây dựng nền tảng câu danh từ です, từ chỉ định, sở hữu の, thời gian – ngày tháng, số đếm, "
        "cấu trúc tồn tại あります・います cùng 30 chữ Kanji N5 đầu tiên."
    ),
    "objectives": [
        "Tự giới thiệu tên, quốc tịch, nghề nghiệp và đặt câu hỏi lịch sự với N1 は N2 です か.",
        "Sử dụng thành thạo これ・それ・あれ, この・その・あの và trợ từ の trong giao tiếp hằng ngày.",
        "Hỏi – đáp giờ giấc, ngày tháng, đếm đồ vật và mô tả vị trí người – vật bằng あります・います.",
    ],
    "units": [
        # =====================================================================
        # UNIT 2.1: SELF-INTRO, DEMONSTRATIVES & KANJI GROUP 1 (5 LESSONS)
        # =====================================================================
        {
            "title": "Unit 2.1: Chào hỏi, Tự giới thiệu, Từ chỉ định & Kanji Nhóm 1",
            "description": "Mẫu câu danh từ です/じゃありません, từ chỉ định これ・それ・あれ, trợ từ の và 16 chữ Kanji N5 về số đếm – con người.",
            "lessons": [
                j_lesson(
                    "ja-n5-intro-desu",  # PRESERVED LEGACY SLUG
                    "Bài 2.1: Tự giới thiệu & Mẫu câu N1 は N2 です / じゃありません",
                    "grammar",
                    "Chào hỏi đúng ngữ cảnh, giới thiệu bản thân và chia câu danh từ ở thể khẳng định, phủ định, nghi vấn lịch sự.",
                    {
                        "introduction": (
                            "Chào mừng bạn bước vào ngữ pháp giao tiếp JLPT N5. Trong tiếng Nhật, vị ngữ luôn đứng ở cuối câu. "
                            "Mẫu câu danh từ 「N1 は N2 です」 là nền tảng quan trọng nhất để giới thiệu tên, nghề nghiệp, quốc tịch và tuổi tác."
                        ),
                        "learning_objectives": [
                            "Nói lời chào theo thời điểm trong ngày và tự giới thiệu chuẩn phong cách lịch sự Nhật Bản.",
                            "Phân biệt câu khẳng định (です), phủ định (じゃありません / ではありません) và nghi vấn (ですか).",
                            "Dùng đúng trợ từ も (cũng) và hậu tố lịch sự 〜さん (không gắn さん vào tên mình).",
                        ],
                        "vocabulary": [
                            j_vocab("はじめまして", "はじめまして", "", "expression", "rất hân hạnh được làm quen", "はじめまして。みんです。", "Rất hân hạnh được làm quen. Tôi là Minh."),
                            j_vocab("よろしく おねがいします", "よろしく おねがいします", "", "expression", "rất mong được giúp đỡ", "どうぞ よろしく おねがいします。", "Rất mong được anh/chị giúp đỡ."),
                            j_vocab("学生", "がくせい", "", "noun", "học sinh / sinh viên", "わたしは だいがくの がくせい です。", "Tôi là sinh viên đại học."),
                            j_vocab("会社員", "かいしゃいん", "", "noun", "nhân viên công ty", "たなかさんは かいしゃいん です。", "Anh Tanaka là nhân viên công ty."),
                            j_vocab("先生", "せんせい", "", "noun", "giáo viên (gọi người khác)", "やまださんは にほんごの せんせい です。", "Cô Yamada là giáo viên tiếng Nhật."),
                            j_vocab("ベトナム人", "べとなむじん", "", "noun", "người Việt Nam", "わたしは べとなむじん です。", "Tôi là người Việt Nam."),
                            j_vocab("日本人", "にほんじん", "", "noun", "người Nhật Bản", "さとうさんは にほんじん です か。", "Anh Sato có phải là người Nhật không?"),
                            j_vocab("お名前", "おなまえ", "", "noun", "tên (lịch sự)", "おなまえは なん です か。", "Xin hỏi tên anh/chị là gì ạ?"),
                        ],
                        "grammar": [
                            j_grammar(
                                "Câu danh từ lịch sự: N1 は N2 です / じゃありません / です か",
                                "N1 は N2 です (là) | N1 は N2 じゃありません (không phải là) | N1 は N2 です か (phải không?)",
                                "Trợ từ は đánh dấu chủ đề của câu. Để tạo câu hỏi, chỉ cần thêm か ở cuối câu và lên giọng nhẹ (không cần đảo ngữ như tiếng Anh). Dùng trợ từ も thay cho は khi mang nghĩa 'cũng'.",
                                [
                                    "わたしは がくせい です。(Tôi là sinh viên.)",
                                    "わたしは かいしゃいん じゃありません。(Tôi không phải nhân viên công ty.)",
                                    "らんさんも がくせい です か。(Lan cũng là sinh viên phải không?)",
                                ],
                                [
                                    "Lỗi thường gặp: gắn 〜さん vào tên bản thân (わたしは みんさん です) → Đúng: không bao giờ gắn さん cho chính mình.",
                                    "Lỗi thường gặp: dùng cả は và も cùng lúc (らんさんはも) → Đúng: thay は bằng も (らんさんも).",
                                ],
                            )
                        ],
                        "speaking": j_speaking(
                            "Tự giới thiệu bản thân trong 3 câu: chào làm quen, tên + quốc tịch/nghề nghiệp, và câu kết lịch sự.",
                            "はじめまして。わたしは みん です。ベトナムじん の がくせい です。どうぞ よろしく おねがいします。",
                            [
                                "Đọc gọn đuôi です gần như 'des' (nguyên âm u bị vô thanh hóa nhẹ trong phát âm tự nhiên).",
                                "Lên giọng nhẹ ở chữ か khi đặt câu hỏi.",
                            ],
                        ),
                        "summary": [
                            "N1 は N2 です (là) · じゃありません (không phải) · です か (phải không?).",
                            "Không gắn 〜さん sau tên mình; thay は bằng も để diễn đạt nghĩa 'cũng'.",
                        ],
                        **j_pedagogy(
                            [
                                "Thay tên và nghề nghiệp của bạn vào khung 3 câu tự giới thiệu.",
                                "Chuyển 3 câu khẳng định sang câu phủ định じゃありません và câu hỏi です か.",
                            ],
                            "Mẫu chuyển đổi: やまださんは せんせい です → やまださんは せんせい じゃありません。",
                            "Đặt 2 câu hỏi lịch sự hỏi quốc tịch và nghề nghiệp của một người bạn mới gặp.",
                            ["Không gắn さん vào tên bản thân.", "Thay thế は bằng も khi nói 'cũng'."],
                            "Áp dụng khả năng đọc Kana từ Chương 1 vào câu giao tiếp thực tế đầu tiên.",
                            "Bài 2.2 học từ chỉ định これ・それ・あれ và trợ từ sở hữu の.",
                        ),
                    },
                    [
                        j_mcq("Chọn câu tự giới thiệu ĐÚNG chuẩn lịch sự tiếng Nhật:", ["はじめまして。わたしは みん です。", "はじめまして。わたしは みんさん です。", "はじめまして。わたしを みん です。", "はじめまして。わたしは みん です か。"], "はじめまして。わたしは みん です。", "Không gắn 〜さん vào tên bản thân và dùng trợ từ chủ đề は."),
                        j_mcq("Câu nào mang nghĩa 'Anh Tanaka cũng là nhân viên công ty'?", ["たなかさんも かいしゃいん です。", "たなかさんはも かいしゃいん です。", "たなかさんの かいしゃいん です。", "たなかさんを かいしゃいん です。"], "たなかさんも かいしゃいん です。", "Trợ từ も (cũng) thay thế hoàn toàn trợ từ は."),
                        j_order("Sắp xếp thành câu 'Tôi không phải là giáo viên':", ["わたしは", "せんせい", "じゃありません。"], "Cấu trúc phủ định câu danh từ: N1 は N2 じゃありません。."),
                        j_fill("Hoàn thành câu hỏi lịch sự: さとうさんは にほんじん です ___ 。", ["か"], "Thêm trợ từ nghi vấn 「か」 vào cuối câu để tạo câu hỏi.", hint="1 chữ Hiragana đặt cuối câu hỏi"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u3-l2-demonstratives-no",
                    "Bài 2.2: Từ chỉ định これ・それ・あれ / この・その・あの & Trợ từ sở hữu の",
                    "grammar",
                    "Phân biệt khoảng cách chỉ định 3 mức こ・そ・あ, dùng đúng đại từ và định ngữ chỉ định kết hợp trợ từ の.",
                    {
                        "introduction": (
                            "Tiếng Nhật chia khoảng cách không gian theo hệ thống 3 vùng こ・そ・あ: "
                            "こ (gần người nói), そ (gần người nghe), あ (xa cả hai người) và ど (nghi vấn). "
                            "Nắm quy tắc này sẽ giúp bạn suy ra hàng loạt từ chỉ đồ vật, địa điểm và phương hướng."
                        ),
                        "learning_objectives": [
                            "Phân biệt これ・それ・あれ (đứng độc lập) với この・その・あの (bắt buộc đi kèm danh từ).",
                            "Sử dụng trợ từ の cho 3 nghĩa cơ bản: sở hữu, thuộc về tổ chức và nội dung/chất liệu.",
                            "Hỏi đáp về chủ sở hữu và nội dung đồ vật: これは だれの かばん です か.",
                        ],
                        "vocabulary": [
                            j_vocab("これ", "これ", "", "pronoun", "cái này (gần người nói)", "これは わたしの じしょ です。", "Cái này là từ điển của tôi."),
                            j_vocab("それ", "それ", "", "pronoun", "cái đó (gần người nghe)", "それは にほんごの ほん です か。", "Cái đó là sách tiếng Nhật phải không?"),
                            j_vocab("あれ", "あれ", "", "pronoun", "cái kia (xa cả hai)", "あれは だれの かさ です か。", "Cái kia là ô của ai vậy?"),
                            j_vocab("辞書", "じしょ", "", "noun", "từ điển", "この じしょは とても べんり です。", "Quyển từ điển này rất tiện lợi."),
                            j_vocab("かばん", "かばん", "", "noun", "cặp sách / túi", "その かばんは たなかさんの です。", "Chiếc cặp đó là của anh Tanaka."),
                            j_vocab("鍵", "かぎ", "", "noun", "chìa khóa", "これは へやの かぎ です。", "Đây là chìa khóa phòng."),
                            j_vocab("時計", "とけい", "", "noun", "đồng hồ", "あの とけいは にほんの とけい です。", "Chiếc đồng hồ kia là đồng hồ Nhật."),
                            j_vocab("誰", "だれ", "", "pronoun", "ai", "この ノートは だれの です か。", "Quyển vở này là của ai?"),
                        ],
                        "grammar": [
                            j_grammar(
                                "これ/それ/あれ vs この/その/あの + N & Trợ từ の",
                                "これ/それ/あれ は N です | この/その/あの + N1 は N2 です | N1 の N2 (N2 của/về N1)",
                                "これ・それ・あれ là đại từ nên đứng một mình trước trợ từ は. Ngược lại, この・その・あの là định ngữ nên BẮT BUỘC có danh từ đứng ngay phía sau. Trong cụm N1 の N2, danh từ chính luôn đứng sau (ngược trật tự tiếng Việt).",
                                [
                                    "これは わたしの ほん です。(Đây là sách của tôi.)",
                                    "この ほんは わたしの です。(Quyển sách này là của tôi.)",
                                    "これは コンピューターの ざっし です。(Đây là tạp chí về máy tính.)",
                                ],
                                [
                                    "Lỗi thường gặp: nói 「これ ほんは」 → Đúng: 「この ほんは」 (có danh từ theo sau phải dùng この).",
                                    "Lỗi thường gặp: đảo ngược thứ tự の theo tiếng Việt (ほんの わたし) → Đúng: わたしの ほん.",
                                ],
                            )
                        ],
                        "summary": [
                            "こ = gần người nói, そ = gần người nghe, あ = xa cả hai.",
                            "これ đứng một mình; この luôn đi kèm danh từ ngay sau.",
                            "N1 の N2: danh từ chính đứng sau 「の」.",
                        ],
                        **j_pedagogy(
                            [
                                "Chỉ tay vào 3 đồ vật ở 3 khoảng cách quanh bàn học và đặt câu với これ, それ, あれ.",
                                "Chuyển mỗi câu sang dạng この/その/あの + Danh từ.",
                            ],
                            "Mẫu chuyển đổi: これは わたしの かばん です ⇔ この かばんは わたしの です。",
                            "Đặt 3 câu dùng trợ từ の diễn tả: đồ vật của bạn, trường học của bạn, và sách về tiếng Nhật.",
                            ["Không dùng これ đứng trực tiếp trước danh từ.", "Đặt chủ sở hữu đứng TRƯỚC trợ từ の."],
                            "Mở rộng câu danh từ です của Bài 2.1.",
                            "Bài 2.3 học 16 chữ Kanji N5 đầu tiên về số đếm và con người.",
                        ),
                    },
                    [
                        j_mcq("Chọn câu ĐÚNG ngữ pháp để nói 'Quyển từ điển này là của tôi':", ["この じしょは わたしの です。", "これ じしょは わたしの です。", "このは わたしの じしょ です。", "じしょの わたしは これ です。"], "この じしょは わたしの です。", "Trước danh từ 「じしょ」 phải dùng định ngữ 「この」, không dùng đại từ 「これ」."),
                        j_mcq("Khi món đồ nằm gần người nghe (cách xa bạn), bạn dùng từ nào để hỏi 'Cái đó là gì?'?", ["それは なん です か。", "これは なん です か。", "あれは なん です か。", "そのは なん です か。"], "それは なん です か。", "Hệ 「そ」 (それ) dùng cho vật ở gần người nghe."),
                        j_order("Sắp xếp thành câu 'Đây là chìa khóa phòng của tôi':", ["これは", "わたしの", "へやの", "かぎ です。"], "Trật tự bổ nghĩa ngược tiếng Việt: わたしの (của tôi) → へやの (của phòng) → かぎ (chìa khóa)."),
                        j_fill("Điền 1 chữ Hiragana thích hợp: あれは だれ ___ かさ です か。(của ai)", ["の"], "Trợ từ 「の」 nối hai danh từ diễn đạt sở hữu: だれの かさ (ô của ai).", hint="Trợ từ sở hữu 1 chữ hàng な"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u3-l3-kanji-people-numbers",
                    "Bài 2.3: Kanji N5 Nhóm 1 — Số đếm & Con người (一～十・人・日・本・語・学・生)",
                    "vocabulary",
                    "Nhận diện, phân biệt âm On – Kun và đọc được trong từ ghép 16 chữ Kanji cốt lõi đầu tiên của JLPT N5.",
                    {
                        "introduction": (
                            "Chữ Hán (Kanji — 漢字) giúp câu tiếng Nhật ngắn gọn và dễ phân tách nghĩa hơn hẳn khi viết toàn Kana. "
                            "Mỗi chữ Kanji thường có hai cách đọc: âm On (音読み — gốc Hán, hay dùng trong từ ghép 2 chữ Kanji) "
                            "và âm Kun (訓読み — gốc thuần Nhật, hay dùng khi đứng một mình hoặc đi với Hiragana)."
                        ),
                        "learning_objectives": [
                            "Đọc và nhớ nghĩa 10 chữ số Kanji 一・二・三・四・五・六・七・八・九・十.",
                            "Đọc và nhớ nghĩa 6 chữ Kanji con người – học tập: 人・日・本・語・学・生.",
                            "Nhận ra quy luật ghép từ thực tế: 日本語 (にほんご), 学生 (がくせい), 先生 (せんせい), 日本人 (にほんじん).",
                        ],
                        "kanji_list": [
                            j_kanji("一・二・三・四・五", "1, 2, 3, 4, 5", "イチ・ニ・サン・シ・ゴ", "ひと・ふた・みっ・よっ・いつ", ["一人 (ひとり: 1 người)", "三月 (さんがつ: tháng 3)", "五日 (いつか: mùng 5)"], "Nền tảng đọc ngày, tháng, giờ và số lượng."),
                            j_kanji("六・七・八・九・十", "6, 7, 8, 9, 10", "ロク・シチ・ハチ・キュウ・ジュウ", "むっ・なな・やっ・ここの・とお", ["六時 (ろくじ: 6 giờ)", "七月 (しちがつ: tháng 7)", "十日 (とおか: mùng 10)"], "Chú ý 4 (よん/し), 7 (なな/しち), 9 (きゅう/く) có hai cách đọc theo ngữ cảnh."),
                            j_kanji("人", "người (NHÂN)", "ジン・ニン", "ひと", ["日本人 (にほんじん)", "三人 (さんにん)", "あの人 (あのひと)"], "Quốc tịch đọc ジン; đếm từ 3 người trở lên đọc ニン."),
                            j_kanji("日", "ngày / mặt trời (NHẬT)", "ニチ・ジツ", "ひ・か", ["日本 (にほん)", "毎日 (まいにち)", "三日 (みっか)"], "Thay đổi cách đọc tùy vị trí từ ghép."),
                            j_kanji("本", "sách / gốc (BẢN)", "ホン", "もと", ["本 (ほん)", "日本 (にほん)", "日本語 (にほんご)"], "Hình gốc cây có gạch ngang đánh dấu phần rễ."),
                            j_kanji("語", "ngôn ngữ (NGỮ)", "ゴ", "かた(る)", ["日本語 (にほんご)", "英語 (えいご)", "ベトナム語 (べとなむご)"], "Gắn sau tên nước để tạo tên ngôn ngữ."),
                            j_kanji("学", "học (HỌC)", "ガク", "まな(ぶ)", ["学生 (がくせい)", "大学 (だいがく)", "学校 (がっこう)"], "Âm ガク biến thành がっ khi ghép với 校 (がっこう)."),
                            j_kanji("生", "sống / sinh (SINH)", "セイ・ショウ", "い(きる)・う(まれる)", ["学生 (がくせい)", "先生 (せんせい)", "生活 (せいかつ)"], "Xuất hiện liên tục trong trường học và đời sống."),
                        ],
                        "vocabulary": [
                            j_vocab("一人", "ひとり", "", "noun", "một người", "わたしは ひとりで べんきょうします。", "Tôi tự học một mình."),
                            j_vocab("二人", "ふたり", "", "noun", "hai người", "きょうだいは ふたり です。", "Anh chị em có hai người."),
                            j_vocab("三人", "さんにん", "", "noun", "ba người", "ともだちが さんにん きます。", "Có ba người bạn đến."),
                            j_vocab("大学", "だいがく", "", "noun", "trường đại học", "あそこは わたしの だいがく です。", "Đằng kia là trường đại học của tôi."),
                            j_vocab("毎日", "まいにち", "", "adverb", "mỗi ngày", "まいにち かんじを れんしゅうします。", "Mỗi ngày tôi luyện tập chữ Kanji."),
                            j_vocab("英語", "えいご", "", "noun", "tiếng Anh", "えいごの ほんを よみます。", "Tôi đọc sách tiếng Anh."),
                        ],
                        "summary": [
                            "16 chữ Kanji Nhóm 1 bao gồm 10 số cơ bản và 6 chữ nền tảng 人・日・本・語・学・生.",
                            "Học Kanji luôn gắn với từ ghép thực tế (ví dụ 学生 = がくせい) thay vì học thuộc lòng âm On/Kun rời rạc.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc to từng từ ghép Kanji 3 lượt và chú ý nghĩa Hán-Việt hỗ trợ ghi nhớ (Nhật Bản Ngữ → 日本語).",
                                "Phân biệt cách đọc đặc biệt của số người: 一人 (ひとり), 二人 (ふたり), 三人 (さんにん).",
                            ],
                            "Mẫu suy luận Hán-Việt: 学 (Học) + 生 (Sinh) → 学生 (がくせい: học sinh/sinh viên).",
                            "Che cột Kana và đọc to 6 từ ghép: 日本語, 日本人, 学生, 大学, 毎日, 二人.",
                            ["Không đọc 一人 thành いちにん (đúng là ひとり).", "Phân biệt 日本人 (にほんじん) với 日本語 (にほんご)."],
                            "Chuyển từ đọc thuần Kana sang kết hợp Kanji N5.",
                            "Bài 2.4 luyện nghe hội thoại làm quen có tên quốc gia, nghề nghiệp và đồ vật.",
                        ),
                    },
                    [
                        j_mcq("Cách đọc chính xác của từ 「二人」 (hai người) là gì?", ["ふたり", "ににん", "にじん", "ふたつ"], "ふたり", "一人 đọc là ひとり, 二人 đọc là ふたり (đặc biệt); từ 三人 trở đi mới đọc là 〜にん."),
                        j_mcq("Từ ghép 「大学」 đọc là gì và có nghĩa là gì?", ["だいがく — đại học", "がくせい — sinh viên", "がっこう — trường học", "せんせい — giáo viên"], "だいがく — đại học", "大 (đại) + 学 (học) = 大学 (だいがく — trường đại học)."),
                        j_match("Nối từ Kanji Nhóm 1 với cách đọc Kana chính xác:", {"日本語": "にほんご", "日本人": "にほんじん", "学生": "がくせい", "毎日": "まいにち"}, "日本語=にほんご, 日本人=にほんじん, 学生=がくせい, 毎日=まいにち."),
                        j_fill("Viết cách đọc Hiragana của từ 「一人」 (một người):", ["ひとり"], "一人 là cách đọc bất quy tắc quan trọng của N5: ひとり.", hint="3 chữ Hiragana bắt đầu bằng ひ"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u3-l4-intro-listening-dialogue",
                    "Bài 2.4: Nghe hiểu Hội thoại Làm quen, Nghề nghiệp & Đồ vật",
                    "listening",
                    "Nghe hiểu hội thoại chào hỏi lần đầu, nắm được tên, quốc tịch, nghề nghiệp và chủ sở hữu đồ vật.",
                    {
                        "introduction": (
                            "Khi gặp bạn mới hoặc đồng nghiệp người Nhật, những câu hỏi đầu tiên luôn xoay quanh tên, "
                            "quê quán, công việc và các món đồ xung quanh. Bài nghe này rèn kỹ năng bắt nhanh danh từ khóa "
                            "và nhận diện câu phủ định じゃありません."
                        ),
                        "learning_objectives": [
                            "Nghe nắm chính xác thông tin người nói: tên, quốc tịch, nghề nghiệp.",
                            "Phân biệt câu khẳng định です và câu phủ định じゃありません trong ngữ điệu tự nhiên.",
                            "Nghe xác định chủ sở hữu đồ vật qua cụm 「だれの〜」 và 「〜の です」.",
                        ],
                        "vocabulary": [
                            j_vocab("エンジニア", "エンジニア", "", "noun", "kỹ sư", "あには エンジニア です。", "Anh trai tôi là kỹ sư."),
                            j_vocab("医者", "いしゃ", "", "noun", "bác sĩ", "ちちは いしゃ です。", "Bố tôi là bác sĩ."),
                            j_vocab("どこ", "どこ", "", "pronoun", "ở đâu / nước nào", "おくには どこ です か。", "Quê hương/đất nước của bạn là ở đâu?"),
                            j_vocab("おいくつ", "おいくつ", "", "pronoun", "bao nhiêu tuổi (lịch sự)", "おいくつ です か。", "Anh/chị bao nhiêu tuổi ạ?"),
                            j_vocab("二十歳", "はたち", "", "noun", "20 tuổi", "わたしは はたち です。", "Tôi 20 tuổi."),
                        ],
                        "listening": j_listening(
                            [
                                "さとう：はじめまして。さとう です。にほんじん です。かいしゃいん です。",
                                "らん：はじめまして。らん です。ベトナムから きました。",
                                "さとう：らんさんも かいしゃいん です か。",
                                "らん：いいえ、かいしゃいん じゃありません。だいがくの がくせい です。",
                                "さとう：そうですか。あ、この じしょは らんさんの です か。",
                                "らん：はい、わたしの じしょ です。ありがとうございます。",
                            ],
                            [
                                "Sato: Rất vui được gặp bạn. Tôi là Sato, người Nhật, nhân viên công ty.",
                                "Lan: Rất vui được gặp anh. Tôi là Lan, tôi đến từ Việt Nam.",
                                "Sato: Lan cũng là nhân viên công ty phải không?",
                                "Lan: Không, tôi không phải nhân viên công ty. Tôi là sinh viên đại học.",
                                "Sato: Vậy à. À, quyển từ điển này là của Lan phải không?",
                                "Lan: Vâng, đó là từ điển của tôi. Cảm ơn anh.",
                            ],
                            "Chú ý bẫy quen thuộc trong bài nghe JLPT N5: người hỏi đoán một nghề nghiệp, người trả lời phủ định bằng いいえ rồi mới nêu thông tin thật.",
                            ["いいえ、〜じゃありません (Không, không phải là...)", "そうですか (Ra là vậy à)", "この じしょ (quyển từ điển này)"],
                        ),
                        "summary": [
                            "Luôn nghe trọn câu sau từ 「いいえ」 vì đáp án đúng thường xuất hiện ở vế đính chính.",
                            "Ghi nhớ cách đọc đặc biệt cho 20 tuổi: 二十歳 (はたち).",
                        ],
                        **j_pedagogy(
                            [
                                "Nghe lần 1 ở 0.75x và ghi nhanh bảng 2 cột: Sato (quốc tịch, nghề) — Lan (quốc tịch, nghề).",
                                "Nghe lần 2 ở 1.0x để kiểm tra chi tiết về quyển từ điển.",
                            ],
                            "Chiến thuật nghe: Khi nghe thấy いいえ、かいしゃいん じゃありません → loại ngay đáp án 'nhân viên công ty' cho Lan.",
                            "Nghe lại và đọc đuổi theo vai nhân vật Lan với ngữ điệu lịch sự.",
                            ["Không nhầm nghề nghiệp của Sato với Lan.", "Nhận ra được cụm わたしの じしょ です."],
                            "Ứng dụng ngữ pháp Bài 2.1, 2.2 và Kanji Bài 2.3 vào kỹ năng nghe.",
                            "Bài 2.5 tổng hợp Đọc – Viết hồ sơ tự giới thiệu để khép lại Unit 2.1.",
                        ),
                    },
                    [
                        j_mcq("Theo hội thoại, nghề nghiệp của bạn Lan là gì?", ["Sinh viên đại học", "Nhân viên công ty", "Bác sĩ", "Kỹ sư"], "Sinh viên đại học", "Lan đính chính: 「いいえ、かいしゃいん じゃありません。だいがくの がくせい です」.", ex_type="listening_comprehension"),
                        j_mcq("Quyển từ điển (じしょ) trong hội thoại là của ai?", ["Của Lan", "Của Sato", "Của giáo viên", "Không rõ chủ nhân"], "Của Lan", "Lan xác nhận: 「はい、わたしの じしょ です」.", ex_type="listening_comprehension"),
                        j_tf("Đúng hay Sai: Anh Sato là người Nhật Bản và làm nhân viên công ty.", True, "Đúng. Sato giới thiệu ngay đầu đoạn: 「さとう です。にほんじん です。かいしゃいん です」."),
                        j_fill("Viết cách đọc Hiragana đặc biệt của '20 tuổi' (二十歳):", ["はたち"], "20 tuổi trong tiếng Nhật đọc đặc biệt là はたち (hatachi), không đọc là にじゅっさい.", hint="3 chữ Hiragana bắt đầu bằng は"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u3-l5-intro-reading-speaking",
                    "Bài 2.5: Đọc Hồ sơ Học viên & Viết đoạn Tự giới thiệu (Unit 2.1 Tổng hợp)",
                    "reading",
                    "Đọc hiểu thẻ hồ sơ học viên có Kanji N5 Nhóm 1 và viết đoạn tự giới thiệu 4–5 câu chuẩn xác.",
                    {
                        "introduction": (
                            "Bài tổng hợp Unit 2.1 kết hợp Kanji vừa học với câu danh từ, từ chỉ định và trợ từ の. "
                            "Bạn sẽ đọc thẻ thông tin thành viên câu lạc bộ giao lưu tiếng Nhật và tự viết đoạn giới thiệu của mình."
                        ),
                        "learning_objectives": [
                            "Đọc hiểu hồ sơ cá nhân kết hợp Kana và Kanji Nhóm 1 (人, 日, 本, 語, 学, 生).",
                            "Trả lời chính xác câu hỏi đối chiếu thông tin từ văn bản ngắn.",
                            "Viết đoạn tự giới thiệu 4–5 câu hoàn chỉnh không sai trợ từ は・の・も.",
                        ],
                        "vocabulary": [
                            j_vocab("出身", "しゅっしん", "", "noun", "quê quán / xuất thân", "しゅっしんは ハノイ です。", "Quê quán của tôi là Hà Nội."),
                            j_vocab("趣味", "しゅみ", "", "noun", "sở thích", "わたしの しゅみは どくしょ です。", "Sở thích của tôi là đọc sách."),
                            j_vocab("読書", "どくしょ", "", "noun", "việc đọc sách", "しゅみは どくしょと おんがく です。", "Sở thích là đọc sách và âm nhạc."),
                            j_vocab("音楽", "おんがく", "", "noun", "âm nhạc", "にほんの おんがくが すき です。", "Tôi thích âm nhạc Nhật Bản."),
                        ],
                        "reading": j_reading(
                            "はじめまして。わたしは グエン・ナム です。ベトナム人 です。\n"
                            "しゅっしんは ホーチミン です。いま 東京 の 大学 の 学生 です。\n"
                            "専門（せんもん）は コンピューター です。しゅみは 音楽 と 読書 です。\n"
                            "この ノートは わたしの 日本語 の ノート です。どうぞ よろしく おねがいします。",
                            "Rất vui được làm quen. Tôi là Nguyễn Nam, người Việt Nam. Quê tôi ở TP. Hồ Chí Minh. Hiện nay tôi là sinh viên đại học ở Tokyo. Chuyên ngành là máy tính. Sở thích là âm nhạc và đọc sách. Quyển vở này là vở tiếng Nhật của tôi. Rất mong được giúp đỡ.",
                            title="Thẻ thành viên Câu lạc bộ: ナムさんの じこしょうかい",
                            reading_questions=[
                                "Xác định quê quán, nơi học hiện tại và chuyên ngành của Nam.",
                                "Tìm hai cụm danh từ sử dụng trợ từ の trong đoạn đọc.",
                            ],
                        ),
                        "writing": j_writing(
                            "Viết đoạn tự giới thiệu 4–5 câu bằng tiếng Nhật (Kana + Kanji N5 đã học) gồm: tên, quốc tịch/quê quán, nghề nghiệp và sở thích.",
                            "はじめまして。わたしは リン です。ベトナム人 です。しゅっしんは ダナン です。大学 の 学生 です。しゅみは 音楽 です。よろしく おねがいします。",
                            [
                                "Sử dụng đúng cấu trúc N1 は N2 です và trợ từ の.",
                                "Dùng đúng Katakana cho tên người và địa danh nước ngoài.",
                                "Không gắn 〜さん vào tên bản thân.",
                            ],
                            word_count_target="50-90 ký tự tiếng Nhật",
                        ),
                        "summary": [
                            "Bạn đã có thể đọc hiểu hồ sơ cá nhân thực tế kết hợp Kanji N5 Nhóm 1, Hiragana và Katakana.",
                            "Kết cấu giới thiệu chuẩn Nhật: はじめまして → Tên/Quốc tịch/Nghề/Sở thích → よろしく おねがいします.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc đoạn văn hai lần: lần 1 gạch chân từ Kanji đã học, lần 2 trả lời câu hỏi đọc hiểu.",
                                "Áp dụng khung viết mẫu để tạo hồ sơ cá nhân của chính bạn.",
                            ],
                            "Mẫu cụm の liên tiếp: 東京 の 大学 の 学生 (sinh viên của trường đại học ở Tokyo).",
                            "Hoàn thành đoạn tự giới thiệu 4–5 câu và đọc to lại 2 lần.",
                            ["Chữ Kanji 学生, 日本語, ベトナム人 đọc và hiểu chính xác.", "Câu kết thúc gọn gàng bằng です."],
                            "Khép lại Unit 2.1 (Bài 2.1–2.4).",
                            "Unit 2.2 mở rộng sang Thời gian, Ngày tháng, Số đếm và Cấu trúc tồn tại あります・います.",
                        ),
                    },
                    [
                        j_mcq("Theo hồ sơ, quê quán (しゅっしん) của bạn Nam ở đâu?", ["ホーチミン (TP. Hồ Chí Minh)", "東京 (Tokyo)", "ハノイ (Hà Nội)", "ダナン (Đà Nẵng)"], "ホーチミン (TP. Hồ Chí Minh)", "Đoạn đọc ghi: 「しゅっしんは ホーチミン です」; Tokyo là nơi bạn ấy đang học đại học.", ex_type="reading_comprehension"),
                        j_mcq("Sở thích (しゅみ) của bạn Nam là gì?", ["音楽 と 読書 (âm nhạc và đọc sách)", "スポーツ (thể thao)", "りょうり (nấu ăn)", "りょこう (du lịch)"], "音楽 と 読書 (âm nhạc và đọc sách)", "Đoạn đọc nêu: 「しゅみは 音楽 と 読書 です」.", ex_type="reading_comprehension"),
                        j_order("Sắp xếp thành câu 'Sở thích của tôi là âm nhạc Nhật Bản':", ["わたしの", "しゅみは", "にほんの", "おんがく です。"], "Chủ đề わたしの しゅみは + Vị ngữ にほんの おんがく です。."),
                        j_fill("Điền 1 từ chỉ định phù hợp trước danh từ: ___ ノートは わたしの 日本語の ノート です。(quyển vở này)", ["この"], "Trước danh từ 「ノート」 (ở gần người nói) dùng định ngữ 「この」.", hint="Định ngữ chỉ định gần người nói (2 chữ Hiragana)"),
                    ],
                ),
            ],
            "unit_assessment": [
                j_mcq("[Đánh giá Unit 2.1] Chọn câu phủ định đúng cho 「わたしは せんせい です」:", ["わたしは せんせい じゃありません。", "わたしは せんせい ありません。", "わたしは せんせい ないです か。", "わたしは せんせい でありません か。"], "わたしは せんせい じゃありません。", "Phủ định lịch sự của N です là N じゃありません (hoặc ではありません)."),
                j_mcq("[Đánh giá Unit 2.1] Chọn cách dùng đúng của từ chỉ định:", ["その かぎは だれの です か。", "それ かぎは だれの です か。", "そのは だれの かぎ です か。", "あれ かぎは わたしの です。"], "その かぎは だれの です か。", "Trước danh từ かぎ phải dùng định ngữ この/その/あの."),
                j_fill("[Đánh giá Unit 2.1] Viết cách đọc Hiragana của từ Kanji 「学生」:", ["がくせい"], "学(がく) + 生(せい) = がくせい (học sinh/sinh viên).", hint="4 chữ Hiragana bắt đầu bằng âm đục が"),
            ],
        },
        # =====================================================================
        # UNIT 2.2: TIME, DATES, COUNTERS, EXISTENCE & KANJI GROUP 2 (5 LESSONS)
        # =====================================================================
        {
            "title": "Unit 2.2: Thời gian, Ngày tháng, Vị trí & Tồn tại (あります・います)",
            "description": "Cách nói giờ giấc, thứ, ngày tháng, số đếm cơ bản, tồn tại あります・います, vị trí không gian và Kanji Nhóm 2.",
            "lessons": [
                j_lesson(
                    "ja-n5-u4-l1-time-dates-counters",
                    "Bài 2.6: Giờ giấc (〜時〜分), Thứ, Ngày tháng & Số đếm cơ bản",
                    "vocabulary",
                    "Hỏi – đáp chính xác giờ phút, thứ trong tuần, ngày tháng và sử dụng được số đếm phổ biến (〜つ, 〜人).",
                    {
                        "introduction": (
                            "Nói đúng thời gian là kỹ năng sinh tồn hằng ngày tại Nhật: giờ tàu chạy, giờ mở cửa hàng, lịch học và lịch hẹn. "
                            "Điểm quan trọng cần nhớ là một số con số bị biến âm khi ghép với 時 (じ), 分 (ふん/ぷん) và 日 (か)."
                        ),
                        "learning_objectives": [
                            "Nói đúng giờ (chú ý 4時 よじ, 7時 しちじ, 9時 くじ) và phút (いっぷん, じゅっぷん, はん).",
                            "Thuộc 7 thứ trong tuần (月・火・水・木・金・土・日曜日) và mốc ngày quan trọng (1–10).",
                            "Dùng mẫu 「〜から 〜まで」 (từ ... đến ...) để nói khung giờ làm việc.",
                        ],
                        "vocabulary": [
                            j_vocab("今", "いま", "", "noun", "bây giờ", "いま なんじ です か。", "Bây giờ là mấy giờ?"),
                            j_vocab("四時", "よじ", "", "noun", "4 giờ", "よじに ともだちと あいます。", "4 giờ tôi gặp bạn."),
                            j_vocab("九時半", "くじはん", "", "noun", "9 giờ rưỡi", "じゅぎょうは くじはん から です。", "Tiết học bắt đầu từ 9 giờ rưỡi."),
                            j_vocab("月曜日", "げつようび", "", "noun", "thứ Hai", "げつようびに テストが あります。", "Thứ Hai có bài kiểm tra."),
                            j_vocab("日曜日", "にちようび", "", "noun", "Chủ nhật", "にちようびは やすみ です。", "Chủ nhật là ngày nghỉ."),
                            j_vocab("一日", "ついたち", "", "noun", "ngày mùng 1", "しがつ ついたち に はじまります。", "Bắt đầu vào ngày mùng 1 tháng 4."),
                            j_vocab("三つ", "みっつ", "", "noun", "ba cái", "りんごを みっつ ください。", "Cho tôi ba quả táo."),
                            j_vocab("休み", "やすみ", "", "noun", "ngày nghỉ / kỳ nghỉ", "ぎんこうは どようびが やすみ です。", "Ngân hàng nghỉ vào thứ Bảy."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Khung thời gian 「〜から 〜まで」 & Biến âm giờ – phút",
                                "いま 〜時 〜分 です | [Mốc 1] から [Mốc 2] まで",
                                "Dùng から (từ) và まで (đến) để biểu thị khoảng thời gian hoặc khoảng cách. Đặc biệt ghi nhớ 3 giờ bất quy tắc: 4時=よじ, 7時=しちじ, 9時=くじ; các phút 1, 3, 4, 6, 8, 10 đọc ぷん (いっぷん, さんぷん, じゅっぷん).",
                                [
                                    "ぎんこうは くじ から さんじ まで です。(Ngân hàng mở từ 9 giờ đến 3 giờ.)",
                                    "ひるやすみは じゅうにじ から いちじはん まで です。(Nghỉ trưa từ 12 giờ đến 1 giờ rưỡi.)",
                                    "きょうは すいようび です。(Hôm nay là thứ Tư.)",
                                ],
                                [
                                    "Lỗi thường gặp: đọc 4時 thành よんじ hoặc 9時 thành きゅうじ → Đúng: よじ và くじ.",
                                    "Lỗi thường gặp: đọc ngày mùng 1 là いちにち (1 ngày) thay vì ついたち (mùng 1).",
                                ],
                            )
                        ],
                        "summary": [
                            "3 giờ bất quy tắc bắt buộc thuộc: 4時 (よじ), 7時 (しちじ), 9時 (くじ).",
                            "「〜から 〜まで」 dùng để nói khoảng thời gian từ lúc bắt đầu đến lúc kết thúc.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc to bảng 12 giờ từ 一時 đến 十二時, nhấn mạnh 4時・7時・9時.",
                                "Nói khung giờ học hoặc làm việc của bạn bằng 「〜から 〜まで」.",
                            ],
                            "Mẫu khung giờ: まいにち はちじ から ごじ まで はたらきます。",
                            "Đọc ngày và giờ hiện tại trên đồng hồ của bạn hoàn toàn bằng tiếng Nhật.",
                            ["Đọc đúng よじ, しちじ, くじ.", "Phân biệt ついたち (mùng 1) với いちにち (khoảng 1 ngày)."],
                            "Tiếp nối kiến thức số đếm Kanji từ Unit 2.1.",
                            "Bài 2.7 học cấu trúc tồn tại あります・います và mô tả vị trí không gian.",
                        ),
                    },
                    [
                        j_mcq("Cách đọc ĐÚNG của 「4時」 và 「9時」 lần lượt là gì?", ["よじ và くじ", "よんじ và きゅうじ", "しじ và くじ", "よじ và きゅうじ"], "よじ và くじ", "4 giờ đọc là よじ, 7 giờ là しちじ, 9 giờ là くじ."),
                        j_mcq("Câu 「としょかんは くじ から ごじ まで です」 có nghĩa là gì?", ["Thư viện mở từ 9 giờ đến 5 giờ.", "Thư viện nghỉ lúc 9 giờ 5 phút.", "Thư viện có 9 phòng và 5 tầng.", "Thư viện đóng cửa vào thứ Năm."], "Thư viện mở từ 9 giờ đến 5 giờ.", "「〜から 〜まで」 nghĩa là từ ... đến ...."),
                        j_match("Nối cách viết với cách đọc Kana chính xác:", {"月曜日": "げつようび", "日曜日": "にちようび", "一日 (mùng 1)": "ついたち", "三つ": "みっつ"}, "月曜日=げつようび, 日曜日=にちようび, 一日(mùng 1)=ついたち, 三つ=みっつ."),
                        j_fill("Viết cách đọc Hiragana của '9 giờ rưỡi' (九時半):", ["くじはん"], "九時 (くじ) + 半 (はん) = くじはん.", hint="4 chữ Hiragana gồm giờ 9 và chữ 半"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u4-l2-existence-locations",
                    "Bài 2.7: Tồn tại あります・います & Từ chỉ vị trí (上・下・前・後ろ・中・外)",
                    "grammar",
                    "Phân biệt chính xác あります (đồ vật/cây cối) và います (người/động vật), đồng thời mô tả vị trí bằng hai khung câu cơ bản.",
                    {
                        "introduction": (
                            "Để nói 'ở đâu có cái gì' hoặc 'ai/cái gì đang ở đâu', tiếng Nhật phân tách rạch ròi động từ "
                            "あります (dùng cho vật vô tri, thực vật, địa điểm) và います (dùng cho người và động vật biết di chuyển)."
                        ),
                        "learning_objectives": [
                            "Phân biệt hoàn toàn あります (vật) và います (người/động vật).",
                            "Sử dụng chính xác 2 trật tự câu: [Địa điểm] に [Vật/Người] が あります/います và [Vật/Người] は [Địa điểm] に あります/います.",
                            "Dùng 8 danh từ vị trí cơ bản kết hợp trợ từ の: 上, 下, 前, 後ろ, 中, 外, 隣, 近く.",
                        ],
                        "vocabulary": [
                            j_vocab("あります", "あります", "", "verb", "có / ở (đồ vật, thực vật)", "つくえの うえに ほんが あります。", "Trên bàn có quyển sách."),
                            j_vocab("います", "います", "", "verb", "có / ở (người, động vật)", "きょうしつに せんせいが います。", "Trong lớp học có giáo viên."),
                            j_vocab("上", "うえ", "", "noun", "phía trên", "たなの うえに カメラが あります。", "Trên kệ có máy ảnh."),
                            j_vocab("下", "した", "", "noun", "phía dưới", "いすの したに ねこが います。", "Dưới ghế có con mèo."),
                            j_vocab("前", "まえ", "", "noun", "phía trước", "えきの まえに バスていが あります。", "Trước nhà ga có trạm xe buýt."),
                            j_vocab("後ろ", "うしろ", "", "noun", "phía sau", "ぎんこうの うしろに こうえんが あります。", "Phía sau ngân hàng có công viên."),
                            j_vocab("中", "なか", "", "noun", "bên trong", "かばんの なかに かぎが あります。", "Trong cặp có chìa khóa."),
                            j_vocab("隣", "となり", "", "noun", "bên cạnh", "ゆうびんきょくの となりに カフェが あります。", "Bên cạnh bưu điện có quán cà phê."),
                        ],
                        "grammar": [
                            j_grammar(
                                "Hai cấu trúc tồn tại & Phân biệt あります vs います",
                                "① [Nơi] に [Vật/Người] が あります / います | ② [Vật/Người] は [Nơi] に あります / います",
                                "Mẫu ① giới thiệu thứ đang tồn tại tại một địa điểm (trợ từ が). Mẫu ② trả lời câu hỏi 'X đang ở đâu?' (X làm chủ đề với は). Luôn dùng trợ từ に cho nơi tồn tại (không dùng で).",
                                [
                                    "へやに つくえと ベッドが あります。(Trong phòng có bàn và giường.)",
                                    "ねこは いすの したに います。(Con mèo ở dưới ghế.)",
                                    "トイレは にかいに あります。(Nhà vệ sinh ở tầng hai.)",
                                ],
                                [
                                    "Lỗi thường gặp: dùng あります cho người/động vật (ねこが あります) → Đúng: ねこが います.",
                                    "Lỗi thường gặp: dùng trợ từ で chỉ nơi tồn tại (へやで テレビが あります) → Đúng: へやに テレビが あります.",
                                ],
                            )
                        ],
                        "summary": [
                            "あります = đồ vật, tòa nhà, cây cối; います = người, động vật.",
                            "Trợ từ chỉ nơi tồn tại đi với あります・います luôn là 「に」.",
                        ],
                        **j_pedagogy(
                            [
                                "Quan sát căn phòng quanh bạn và đặt 2 câu với あります, 1 câu với います.",
                                "Luyện đảo giữa Mẫu ① (Địa điểm に X が...) và Mẫu ② (X は Địa điểm に...).",
                            ],
                            "Mẫu chuyển đổi: つくえの うえに ほんが あります ⇔ ほんは つくえの うえに あります。",
                            "Mô tả vị trí của 3 đồ vật trên bàn học của bạn bằng 上, 下, 中, 隣.",
                            ["Dùng います cho người và thú cưng.", "Không dùng trợ từ で với あります/います."],
                            "Kết hợp thời gian Bài 2.6 với không gian Bài 2.7.",
                            "Bài 2.8 học 15 chữ Kanji N5 Nhóm 2 về Thời gian và Vị trí.",
                        ),
                    },
                    [
                        j_mcq("Chọn động từ ĐÚNG cho câu: 「いすの したに しろい ねこが ___ 。」", ["います", "あります", "です", "します"], "います", "ねこ (con mèo) là động vật nên bắt buộc dùng động từ tồn tại 「います」."),
                        j_mcq("Chọn trợ từ ĐÚNG cho nơi tồn tại: 「かばんの なか ___ かぎが あります。」", ["に", "で", "を", "へ"], "に", "Động từ tồn tại あります・います luôn đi với trợ từ chỉ địa điểm 「に」."),
                        j_order("Sắp xếp thành câu 'Quán cà phê ở phía trước nhà ga':", ["カフェは", "えきの", "まえに", "あります。"], "Mẫu ②: Chủ đề (カフェは) + Vị trí (えきの まえに) + あります。."),
                        j_tf("Đúng hay Sai: Dùng 「あります」 khi nói về con người hoặc thú cưng trong phòng.", False, "Sai. Người và động vật dùng 「います」; 「あります」 dùng cho đồ vật, tòa nhà và thực vật."),
                    ],
                ),
                j_lesson(
                    "ja-n5-u4-l3-kanji-time-place",
                    "Bài 2.8: Kanji N5 Nhóm 2 — Thời gian & Vị trí (年・月・火・水・木・金・土・時・分・上・下・中・外・前・後)",
                    "vocabulary",
                    "Nhận diện và đọc chuẩn 15 chữ Kanji N5 cốt lõi về lịch biểu, giờ giấc và phương hướng không gian.",
                    {
                        "introduction": (
                            "15 chữ Kanji trong bài này xuất hiện trên hầu hết biển chỉ dẫn nhà ga, lịch tàu, đồng hồ và thông báo "
                            "ở Nhật Bản. Biết trọn bộ 7 hành tinh (日・月・火・水・木・金・土) giúp bạn đọc ngay thứ trong tuần."
                        ),
                        "learning_objectives": [
                            "Đọc trọn bộ 7 chữ Kanji thứ trong tuần và Thời gian: 年・月・火・水・木・金・土・時・分.",
                            "Đọc đúng 6 chữ Kanji phương hướng vị trí: 上・下・中・外・前・後.",
                            "Nhận diện nhanh các từ ghép ứng dụng cao: 今年, 来月, 午前, 午後, 十分, 外出.",
                        ],
                        "kanji_list": [
                            j_kanji("年・月", "năm / tháng (NIÊN · NGUYỆT)", "ネン・ゲツ/ガツ", "とし・つき", ["今年 (ことし: năm nay)", "一月 (いちがつ: tháng 1)", "月曜日 (げつようび)"], "Tháng 1–12 dùng ガツ; thứ Hai dùng ゲツ."),
                            j_kanji("火・水・木", "lửa / nước / cây (HỎA · THỦY · MỘC)", "カ・スイ・モク", "ひ・みず・き", ["火曜日 (かようび)", "水曜日 (すいようび)", "木曜日 (もくようび)", "水 (みず: nước)"], "Tượng hình rất dễ nhớ: lửa, dòng nước, thân cây."),
                            j_kanji("金・土", "vàng-tiền / đất (KIM · THỔ)", "キン・ド", "かね・つち", ["金曜日 (きんようび)", "土曜日 (どようび)", "お金 (おかね: tiền)"], "金 vừa chỉ thứ Sáu vừa chỉ tiền bạc."),
                            j_kanji("時・分", "giờ / phút (THỜI · PHÂN)", "ジ・フン/プン", "とき・わ(ける)", ["三時 (さんじ)", "十分 (じゅっぷん)", "時間 (じかん: thời gian)"], "分 đọc フン hoặc プン tùy số đi trước."),
                            j_kanji("上・下", "trên / dưới (THƯỢNG · HẠ)", "ジョウ・カ", "うえ・した", ["机の上 (つくえのうえ)", "下 (した)", "上手 (じょうず: giỏi)"], "Hình mũi tên chỉ lên trên và xuống dưới."),
                            j_kanji("中・外", "trong / ngoài (TRUNG · NGOẠI)", "チュウ・ガイ", "なか・そと", ["部屋の中 (へやのなか)", "外 (そと)", "外国人 (がいこくじん)"], "Cặp đối nghĩa cơ bản trong không gian."),
                            j_kanji("前・後", "trước / sau (TIỀN · HẬU)", "ゼン・ゴ", "まえ・うし(ろ)/あと", ["駅前 (えきまえ: trước ga)", "午前 (ごぜん: sáng AM)", "午後 (ごご: chiều PM)"], "午前 (AM) và 午後 (PM) dùng rất nhiều trên bảng giờ tàu."),
                        ],
                        "vocabulary": [
                            j_vocab("午前", "ごぜん", "", "noun", "buổi sáng (AM)", "ごぜん くじに かいぎが あります。", "9 giờ sáng có cuộc họp."),
                            j_vocab("午後", "ごご", "", "noun", "buổi chiều (PM)", "ごご にじに ともだちと あいます。", "2 giờ chiều tôi gặp bạn."),
                            j_vocab("今年", "ことし", "", "noun", "năm nay", "ことし にほんへ いきます。", "Năm nay tôi sẽ đi Nhật."),
                            j_vocab("時間", "じかん", "", "noun", "thời gian", "いま じかんが あります か。", "Bây giờ bạn có thời gian không?"),
                            j_vocab("お金", "おかね", "", "noun", "tiền bạc", "さいふの なかに おかねが あります。", "Trong ví có tiền."),
                            j_vocab("外", "そと", "", "noun", "bên ngoài", "そとは あめ です。", "Bên ngoài đang mưa."),
                        ],
                        "summary": [
                            "Cộng dồn từ Nhóm 1 (16 chữ) + Nhóm 2 (15 chữ) = 31 chữ Kanji N5 cốt lõi.",
                            "Ghi nhớ bộ đôi 午前 (AM) – 午後 (PM) và 6 phương vị 上・下・中・外・前・後.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc to bảng 7 ngày từ 月曜日 đến 日曜日 chỉ nhìn chữ Kanji.",
                                "Ghép 3 cụm địa điểm có Kanji vị trí: 机の上, 部屋の中, 駅の前.",
                            ],
                            "Mẫu đọc lịch: 金曜日 の 午後 三時 (3 giờ chiều thứ Sáu).",
                            "Tự đọc giờ hiện tại kèm 午前 hoặc 午後 bằng Kanji và Kana.",
                            ["Phân biệt 月 trong 一月 (がつ) và 月曜日 (げつ).", "Đọc đúng 午前 (ごぜん) và 午後 (ごご)."],
                            "Tiếp nối 16 chữ Kanji Nhóm 1 ở Bài 2.3.",
                            "Bài 2.9 luyện nghe giờ mở cửa và vị trí đồ vật.",
                        ),
                    },
                    [
                        j_mcq("Cặp từ 「午前」 và 「午後」 có nghĩa lần lượt là gì?", ["buổi sáng (AM) và buổi chiều (PM)", "hôm qua và ngày mai", "phía trước và phía sau nhà", "tuần trước và tuần sau"], "buổi sáng (AM) và buổi chiều (PM)", "午前 (ごぜん) là trước 12 giờ trưa (AM); 午後 (ごご) là sau 12 giờ trưa (PM)."),
                        j_mcq("Chữ Kanji nào biểu thị 'thứ Tư'?", ["水曜日", "火曜日", "木曜日", "金曜日"], "水曜日", "月(T2), 火(T3), 水(T4), 木(T5), 金(T6), 土(T7), 日(CN)."),
                        j_match("Nối từ Kanji Thời gian – Vị trí với cách đọc Kana:", {"今年": "ことし", "お金": "おかね", "時間": "じかん", "後ろ": "うしろ"}, "今年=ことし, お金=おかね, 時間=じかん, 後ろ=うしろ."),
                        j_fill("Viết cách đọc Hiragana của từ 「午後」 (buổi chiều PM):", ["ごご"], "午(ご) + 後(ご) = ごご.", hint="2 chữ Hiragana âm đục giống nhau"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u4-l4-schedule-listening",
                    "Bài 2.9: Nghe hiểu Lịch sinh hoạt, Giờ mở cửa & Vị trí Đồ vật",
                    "listening",
                    "Nghe hiểu thông báo giờ mở cửa cơ sở công cộng và hội thoại hỏi tìm đồ vật, xác định đúng thời điểm và vị trí.",
                    {
                        "introduction": (
                            "Trong bài thi và giao tiếp N5, câu hỏi về giờ mở cửa (から〜まで), ngày nghỉ (やすみ) và tìm đồ thất lạc "
                            "thường đưa ra nhiều mốc thời gian hoặc nhiều vị trí để kiểm tra khả năng nghe chọn lọc của bạn."
                        ),
                        "learning_objectives": [
                            "Nghe xác định chính xác khung giờ mở cửa và ngày nghỉ của thư viện/bưu điện.",
                            "Nghe xác định vị trí cuối cùng của đồ vật sau khi loại trừ các vị trí phủ định.",
                            "Phản xạ trả lời câu hỏi về giờ giấc và vị trí bằng tiếng Nhật tự nhiên.",
                        ],
                        "vocabulary": [
                            j_vocab("図書館", "としょかん", "", "noun", "thư viện", "としょかんは くじ から はちじ まで です。", "Thư viện mở từ 9 giờ đến 8 giờ."),
                            j_vocab("郵便局", "ゆうびんきょく", "", "noun", "bưu điện", "ゆうびんきょくは ぎんこうの となり です。", "Bưu điện ở cạnh ngân hàng."),
                            j_vocab("財布", "さいふ", "", "noun", "ví tiền", "さいふは かばんの なかに あります。", "Ví tiền ở trong cặp."),
                            j_vocab("眼鏡", "めがね", "", "noun", "kính mắt", "めがねは つくえの うえに あります。", "Kính mắt ở trên bàn."),
                        ],
                        "listening": j_listening(
                            [
                                "あんな：すみません。としょかんは なんじ から なんじ まで です か。",
                                "スタッフ：ごぜん くじ から ごご ろくじ まで です。げつようびは やすみ です。",
                                "あんな：わかりました。あ、わたしの さいふが ありません。つくえの うえに あります か。",
                                "スタッフ：いいえ、つくえの うえには ありません。いすの したに あります よ。",
                                "あんな：ああ、よかった！ありがとうございます。",
                            ],
                            [
                                "Anna: Xin lỗi, thư viện mở cửa từ mấy giờ đến mấy giờ ạ?",
                                "Nhân viên: Từ 9 giờ sáng đến 6 giờ chiều ạ. Thứ Hai nghỉ.",
                                "Anna: Tôi hiểu rồi. À, tôi không thấy ví tiền của mình. Có ở trên bàn không ạ?",
                                "Nhân viên: Không, trên bàn không có. Nó ở dưới ghế đấy ạ.",
                                "Anna: Ôi, may quá! Cảm ơn anh/chị rất nhiều.",
                            ],
                            "Tập trung vào hai câu trả lời của nhân viên: (1) giờ mở cửa + ngày nghỉ; (2) loại trừ つくえの うえ để chốt vị trí thật いすの した.",
                            ["ごぜん くじ から ごご ろくじ まで", "げつようびは やすみ です", "いすの したに あります"],
                        ),
                        "speaking": j_speaking(
                            "Hỏi nhân viên giờ mở cửa của thư viện và hỏi xem chiếc ví của bạn có ở trên bàn không.",
                            "すみません。としょかんは なんじ から なんじ まで です か。わたしの さいふは つくえの うえに あります か。",
                            [
                                "Đọc liền mạch cụm なんじ から なんじ まで không ngắt rời giữa trợ từ.",
                                "Chú ý lên giọng cuối câu hỏi 「〜あります か」.",
                            ],
                        ),
                        "summary": [
                            "Khi nghe tìm đồ vật, luôn chú ý dạng phủ định 「ありません」 để loại phương án nhiễu.",
                            "Nắm vững 4 địa điểm công cộng phổ biến: 図書館, 郵便局, 銀行, 駅.",
                        ],
                        **j_pedagogy(
                            [
                                "Nghe lần 1 ghi khung giờ và ngày nghỉ thư viện; nghe lần 2 ghi vị trí chiếc ví.",
                                "Đọc lại hội thoại theo cặp vai Anna – Nhân viên.",
                            ],
                            "Mẹo loại trừ: つくえの うえには ありません (loại) → いすの したに あります (chọn).",
                            "Tự đặt một hội thoại 4 câu hỏi giờ mở cửa ngân hàng và vị trí chiếc kính mắt.",
                            ["Bắt đúng ngày nghỉ là thứ Hai (げつようび).", "Phân biệt ごご ろくじ (6 giờ chiều) với ろくじはん."],
                            "Áp dụng từ vựng giờ giấc Bài 2.6 và vị trí Bài 2.7.",
                            "Bài 2.10 tổng hợp đọc – viết đoạn văn mô tả gia đình và căn phòng.",
                        ),
                    },
                    [
                        j_mcq("Thư viện trong bài nghe nghỉ vào ngày nào trong tuần?", ["Thứ Hai (げつようび)", "Chủ nhật (にちようび)", "Thứ Bảy (どようび)", "Thứ Tư (すいようび)"], "Thứ Hai (げつようび)", "Nhân viên nói rõ: 「げつようびは やすみ です」.", ex_type="listening_comprehension"),
                        j_mcq("Chiếc ví tiền (さいふ) của Anna thực sự nằm ở đâu?", ["Dưới ghế (いすの した)", "Trên bàn (つくえの うえ)", "Trong cặp (かばんの なか)", "Trước cửa thư viện"], "Dưới ghế (いすの した)", "Nhân viên phủ định trên bàn và chỉ rõ: 「いすの したに あります よ」.", ex_type="listening_comprehension"),
                        j_tf("Đúng hay Sai: Thư viện mở cửa từ 9 giờ sáng đến 8 giờ tối.", False, "Sai. Thư viện mở từ 9 giờ sáng đến 6 giờ chiều (ごご ろくじ まで)."),
                        j_fill("Điền động từ phủ định phù hợp: つくえの うえには さいふが ___ 。(không có)", ["ありません"], "Phủ định lịch sự của あります là 「ありません」.", hint="5 chữ Hiragana phủ định của あります"),
                    ],
                ),
                j_lesson(
                    "ja-n5-u4-l5-family-room-reading-writing",
                    "Bài 2.10: Đọc & Viết Mô tả Gia đình và Căn phòng (Tổng kết Chương 2)",
                    "reading",
                    "Đọc hiểu đoạn văn mô tả gia đình và căn phòng dùng あります・います, viết được đoạn mô tả 5 câu chính xác.",
                    {
                        "introduction": (
                            "Bài cuối Chương 2 kết nối toàn bộ kiến thức đã học: câu danh từ, số đếm người, giờ giấc, "
                            "cấu trúc あります・います và Kanji Nhóm 1–2 vào một đoạn đọc và bài viết thực tế về ngôi nhà của bạn."
                        ),
                        "learning_objectives": [
                            "Phân biệt cách gọi thành viên gia đình mình (ちち・はは・あに・あね) với gia đình người khác (おとうさん・おかあさん).",
                            "Đọc hiểu đoạn văn mô tả vị trí đồ đạc trong phòng và các thành viên gia đình.",
                            "Viết đoạn văn 5 câu mô tả gia đình và góc học tập của chính mình.",
                        ],
                        "vocabulary": [
                            j_vocab("父", "ちち", "", "noun", "bố (của mình)", "ちちは ごじゅっさい です。", "Bố tôi 50 tuổi."),
                            j_vocab("母", "はは", "", "noun", "mẹ (của mình)", "ははは せんせい です。", "Mẹ tôi là giáo viên."),
                            j_vocab("兄", "あに", "", "noun", "anh trai (của mình)", "あには 東京 に います。", "Anh trai tôi đang ở Tokyo."),
                            j_vocab("妹", "いもうと", "", "noun", "em gái (của mình)", "いもうとは こうこうせい です。", "Em gái tôi là học sinh cấp ba."),
                            j_vocab("部屋", "へや", "", "noun", "căn phòng", "わたしの へやは にかい に あります。", "Phòng của tôi ở tầng hai."),
                        ],
                        "reading": j_reading(
                            "わたしの 家族（かぞく）は 四人 です。父 と 母 と 兄 と わたし です。\n"
                            "父 は 会社員 です。母 は 先生 です。兄 は いま 東京 に います。\n"
                            "わたしの 部屋 は 二階 に あります。部屋 の 中 に 机 と ベッド と 本棚（ほんだな）が あります。\n"
                            "机 の 上 に 日本語 の 本 と パソコン が あります。いす の 下 に 白い ねこ が います。",
                            "Gia đình tôi có 4 người: bố, mẹ, anh trai và tôi. Bố là nhân viên công ty, mẹ là giáo viên, anh trai hiện đang ở Tokyo. Phòng tôi ở tầng hai. Trong phòng có bàn, giường và giá sách. Trên bàn có sách tiếng Nhật và máy tính cá nhân. Dưới ghế có một chú mèo trắng.",
                            title="Bài đọc Chương 2: わたしの 家族 と 部屋",
                            reading_questions=[
                                "Kiểm tra lý do câu về anh trai và chú mèo dùng います, còn câu về bàn ghế dùng あります.",
                                "Liệt kê những món đồ nằm trên bàn (机の上).",
                            ],
                        ),
                        "writing": j_writing(
                            "Viết đoạn văn 4–5 câu mô tả gia đình (số người, nghề nghiệp) và 2–3 đồ vật trong phòng bạn có dùng vị trí (上・下・中・隣).",
                            "わたしの かぞくは さんにん です。ちちと ははと わたし です。わたしの へやに つくえと ベッドが あります。つくえの うえに パソコンと じしょが あります。",
                            [
                                "Dùng đúng từ xưng hô gia đình mình (ちち・はは・あに・あね・おとうと・いもうと).",
                                "Phân biệt đúng あります (đồ vật) và います (người/động vật).",
                                "Dùng đúng trợ từ に cho nơi tồn tại và の cho cụm vị trí.",
                            ],
                            word_count_target="60-110 ký tự tiếng Nhật",
                        ),
                        "summary": [
                            "Khi nói về gia đình mình với người ngoài, dùng ちち・はは・あに・あね (không dùng おとうさん・おかあさん).",
                            "Bạn đã hoàn thành Chương 2 với 31 chữ Kanji N5 và nền tảng giao tiếp thời gian – không gian vững chắc.",
                        ],
                        **j_pedagogy(
                            [
                                "Đọc bài わたしの 家族 と 部屋 và vẽ nhanh sơ đồ căn phòng theo chi tiết bài đọc.",
                                "Viết đoạn mô tả phòng học thực tế của chính bạn.",
                            ],
                            "Mẫu phân biệt người – vật trong cùng đoạn: つくえの うえに ほんが あります。いすの したに ねこが います。",
                            "Đọc to đoạn văn bạn vừa viết và tự kiểm tra tất cả trợ từ に・が・の.",
                            ["Không nhầm おとうさん khi giới thiệu bố mình với người ngoài.", "Mọi vị trí đồ vật đều dùng あります."],
                            "Khép lại Unit 2.2 và toàn bộ Chương 2.",
                            "Chương 3 bước sang hệ thống động từ Nhóm 1–3, trợ từ hành động を・に・で・へ và tính từ い・な.",
                        ),
                    },
                    [
                        j_mcq("Theo bài đọc, anh trai (兄) của tác giả hiện đang ở đâu?", ["Ở Tokyo", "Ở phòng tầng hai", "Ở thư viện", "Ở Việt Nam"], "Ở Tokyo", "Bài đọc viết rõ: 「兄 は いま 東京 に います」.", ex_type="reading_comprehension"),
                        j_mcq("Trên bàn (机の上) của tác giả có những gì?", ["Sách tiếng Nhật và máy tính cá nhân", "Chú mèo trắng và quyển từ điển", "Giường và giá sách", "Chiếc kính và ví tiền"], "Sách tiếng Nhật và máy tính cá nhân", "Bài đọc nêu: 「机 の 上 に 日本語 の 本 と パソコン が あります」.", ex_type="reading_comprehension"),
                        j_order("Sắp xếp thành câu 'Trong phòng có bàn và giường':", ["へやの", "なかに", "つくえと", "ベッドが", "あります。"], "Trật tự chuẩn Mẫu ①: Vị trí (へやの なかに) + Chủ thể (つくえと ベッドが) + あります。."),
                        j_fill("Điền từ gọi 'mẹ của mình' khi giới thiệu với người khác (2 chữ Hiragana):", ["はは"], "Nói về mẹ của bản thân với người ngoài dùng 「はは」 (母); còn おかあさん dùng khi gọi mẹ hoặc nói về mẹ người khác.", hint="2 chữ Hiragana giống nhau ở hàng H"),
                    ],
                ),
            ],
            "unit_assessment": [
                j_mcq("[Đánh giá Unit 2.2] Chọn câu mô tả ĐÚNG ngữ pháp:", ["こうえんに こどもが さんにん います。", "こうえんで こどもが さんにん います。", "こうえんに こどもが さんにん あります。", "こうえんを こどもが さんにん います。"], "こうえんに こどもが さんにん います。", "Nơi tồn tại dùng trợ từ 「に」 và người (こども) dùng 「います」."),
                j_mcq("[Đánh giá Unit 2.2] Cách đọc của 「四時」 (4 giờ) và 「七時」 (7 giờ) lần lượt là:", ["よじ và しちじ", "よんじ và ななじ", "しじ và ななじ", "よじ và ななじ"], "よじ và しちじ", "Giờ chuẩn: 4時=よじ, 7時=しちじ, 9時=くじ."),
                j_fill("[Đánh giá Unit 2.2] Điền trợ từ thích hợp để nói 'từ 9 giờ đến 5 giờ': くじ ___ ごじ まで です。", ["から"], "「〜から 〜まで」 diễn tả khoảng từ điểm bắt đầu đến điểm kết thúc.", hint="2 chữ Hiragana nghĩa là 'từ'"),
            ],
        },
    ],
    "chapter_assessment": [
        j_mcq("[Kiểm tra Chương 2] Chọn câu giới thiệu bản thân KHÔNG mắc lỗi văn hóa Nhật:", ["はじめまして。わたしは ナム です。ベトナム人 です。", "はじめまして。わたしは ナムさん です。", "はじめまして。わたしの おとうさんは かいしゃいん です。", "はじめまして。これ かばんは わたしの です。"], "はじめまして。わたしは ナム です。ベトナム人 です。", "Không gắn さん vào tên mình, không dùng おとうさん cho bố mình khi nói với người ngoài, và trước danh từ phải dùng この."),
        j_mcq("[Kiểm tra Chương 2] Trong câu 「机 の 上 に 本 が あります」, nghĩa của cụm 「机の上」 là gì?", ["trên bàn", "dưới bàn", "trong bàn", "phía sau bàn"], "trên bàn", "机 (つくえ) là cái bàn, 上 (うえ) là phía trên."),
        j_mcq("[Kiểm tra Chương 2] Chọn cách đọc đúng của 「三人」 và 「二人」:", ["さんにん và ふたり", "さんじん và ににん", "みっつ và ふたつ", "さんにん và にじん"], "さんにん và ふたり", "一人=ひとり, 二人=ふたり, 三人=さんにん."),
        j_fill("[Kiểm tra Chương 2] Điền động từ tồn tại thích hợp: きょうしつに がくせいが じゅうにん ___ 。", ["います"], "がくせい (sinh viên) là con người nên dùng 「います」.", hint="3 chữ Hiragana dùng cho người và động vật"),
    ],
}
