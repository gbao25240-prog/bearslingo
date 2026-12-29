"""Group 4: Chinese HSK 2.0 (Levels 1-6) Core Curriculum Expansion. Strictly HSK 2.0 — never mixed with HSK 3.0."""

from __future__ import annotations

from app.services.curriculum_packs.part16_groups.helpers import (
    fill,
    grammar,
    lesson,
    match_ex,
    mcq,
    order_ex,
    tf,
    vocab,
)

GROUP4_ZH_HSK: dict[str, dict] = {
    "zh-hsk1-starter": {
        "modules": [
            {
                "title": "Chương 2: Gia đình, Số đếm & Thời gian hằng ngày (HSK 1)",
                "description": "Học số đếm 1–99, hỏi tuổi, nói ngày giờ và giới thiệu gia đình bằng câu chữ 有 và lượng từ 个.",
                "objectives": ["Đếm số 1–99 và dùng lượng từ cơ bản 个, 口", "Hỏi giờ, thứ, ngày tháng theo trật tự Lớn → Nhỏ của tiếng Trung"],
                "units": [
                    {
                        "title": "Unit 2.1: Câu chữ 有, Lượng từ & Thời gian",
                        "description": "Cấu trúc sở hữu và diễn đạt mốc thời gian chuẩn HSK 1.",
                        "lessons": [
                            lesson(
                                "zh-hsk1-l01-you-measure-words",
                                "Động từ 有 (yǒu) & Lượng từ cơ bản 个 (gè), 口 (kǒu)",
                                "grammar",
                                "Dùng 有 / 没有 để nói sở hữu và đặt đúng trật tự Số từ + Lượng từ + Danh từ.",
                                {
                                    "vocabulary": [
                                        vocab("有 / 没有", "yǒu / méiyǒu", "verb", "có / không có", "我家有四口人。", "Nhà tôi có bốn người."),
                                        vocab("个", "gè", "measure word", "cái, người (lượng từ phổ biến nhất)", "我有一个哥哥。", "Tôi có một anh trai."),
                                        vocab("口", "kǒu", "measure word", "nhân khẩu (dùng cho thành viên gia đình)", "你家有几口人？", "Nhà bạn có mấy người?"),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Phủ định của 有 & Lượng từ",
                                            "Khẳng định: S + 有 + Số + Lượng từ + N | Phủ định: S + 没有 + N (KHÔNG dùng 不有)",
                                            "Trong tiếng Trung, giữa số từ và danh từ bắt buộc có lượng từ; riêng phủ định của 有 chỉ dùng 没.",
                                            ["我有两个中国朋友。", "我没有哥哥，我有一个妹妹。"],
                                            ["Sai: 我不有书 → Đúng: 我没有书。", "Sai: 我有二个苹果 → Đúng: 我有两个苹果 (dùng 两 trước lượng từ)."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn câu phủ định đúng của 有 ('Tôi không có tiền mặt'):", ["我不有现金。", "我没有现金。", "我没是有现金。", "我不是有现金。"], "我没有现金。", "Phủ định của động từ 有 luôn dùng 没 (没有), tuyệt đối không dùng 不有.", "grammar_practice"),
                                    mcq("Điền số từ '2' đúng trước lượng từ 个: '我有___个姐姐。'", ["二", "两", "双", "第二"], "两", "Khi đứng trước lượng từ để đếm số lượng (2 người/2 cái), tiếng Trung dùng 两 (liǎng), không dùng 二.", "grammar_practice"),
                                    fill("你家有几______人？(lượng từ cho thành viên gia đình)", ["口"], "Dùng lượng từ 口 (kǒu) khi hỏi/nói số nhân khẩu trong gia đình.", "kǒu"),
                                ],
                            ),
                            lesson(
                                "zh-hsk1-l02-time-date-order",
                                "Hỏi Giờ, Ngày Tháng & Trật tự Thời gian (年-月-日)",
                                "vocabulary",
                                "Nói giờ (点/分/半) và ngày tháng theo trật tự Lớn trước – Nhỏ sau của tiếng Trung.",
                                {
                                    "vocabulary": [
                                        vocab("现在", "xiànzài", "noun", "bây giờ", "现在几点？", "Bây giờ là mấy giờ?"),
                                        vocab("点 / 半", "diǎn / bàn", "noun", "giờ / rưỡi (30 phút)", "现在八点半。", "Bây giờ là 8 giờ rưỡi."),
                                        vocab("星期", "xīngqī", "noun", "thứ, tuần", "今天星期三。", "Hôm nay là thứ Tư."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Trật tự thời gian Lớn → Nhỏ",
                                            "Năm (年) → Tháng (月) → Ngày (号/日) → Buổi → Giờ (点)",
                                            "Ngược với tiếng Việt! Trạng ngữ thời gian đứng trước động từ (trước hoặc sau chủ ngữ).",
                                            ["今天是2026年5月10号。", "我明天上午九点去学校。"],
                                            ["Sai: 我去学校明天 → Đúng: 我明天去学校。"],
                                        )
                                    ],
                                },
                                [
                                    order_ex("Sắp xếp câu đúng trật tự tiếng Trung ('Ngày mai tôi đi học lúc 8 giờ'):", ["去学校", "明天", "我", "八点"], ["我", "明天", "八点", "去学校"], "Trật tự chuẩn: Chủ ngữ + Thời gian (Lớn → Nhỏ) + Động từ."),
                                    mcq("'Bây giờ là 7 giờ rưỡi' nói thế nào bằng tiếng Trung?", ["现在七点半。", "现在半七点。", "现在七半点。", "七点半是现在。"], "现在七点半。", "Số giờ + 点 + 半 (rưỡi): 七点半.", "vocabulary_practice"),
                                    tf("Đúng hay Sai: Trong tiếng Trung, Chủ Nhật nói là 星期天 hoặc 星期日, không nói 星期七.", "星期天 / 星期日", True, "Đúng — từ Thứ Hai đến Thứ Bảy là 星期一 đến 星期六, còn Chủ Nhật là 星期天 / 星期日."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 HSK 1] Chọn câu đúng hoàn toàn:", ["我不有时间。", "我明天下午三点去医院。", "我有二个汉语老师。", "我去北京明天。"], "我明天下午三点去医院。", "Đúng trật tự Chủ ngữ + Thời gian (Lớn→Nhỏ) + Động từ."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final HSK 1] Chọn câu trả lời phù hợp cho '现在几点？':", ["今天星期二。", "现在九点十五分。", "我二十岁。", "我住在河内。"], "现在九点十五分。", "Câu hỏi '几点' hỏi mấy giờ."),
        ],
    },
    "zh-hsk2-daily-comparison": {
        "modules": [
            {
                "title": "Chương 2: Trợ từ động thái 过/着 & Bổ ngữ Kết quả (HSK 2)",
                "description": "Diễn tả trải nghiệm quá khứ (过), trạng thái tiếp diễn (着) và kết quả hành động (看见, 听懂, 做完).",
                "objectives": ["Dùng 过 nói trải nghiệm từng làm và phủ định bằng 没 + V + 过", "Sử dụng bổ ngữ kết quả thông dụng HSK 2"],
                "units": [
                    {
                        "title": "Unit 2.1: Trải nghiệm với 过 & Bổ ngữ kết quả",
                        "description": "Phân biệt 了 và 过, luyện cụm động từ kết quả thực tế.",
                        "lessons": [
                            lesson(
                                "zh-hsk2-l01-guo-experience",
                                "Trợ từ 过 (guò) diễn tả trải nghiệm từng làm",
                                "grammar",
                                "Nói và hỏi về trải nghiệm quá khứ với V + 过 và phủ định 没(有) + V + 过.",
                                {
                                    "vocabulary": [
                                        vocab("去过", "qù guo", "verb phrase", "đã từng đi", "我去过北京两次。", "Tôi đã từng đi Bắc Kinh hai lần."),
                                        vocab("次", "cì", "measure word", "lần", "这本书我读过三次。", "Cuốn sách này tôi đã đọc qua ba lần."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Trợ từ trải nghiệm 过",
                                            "S + V + 过 + O | Phủ định: S + 没(有) + V + 过 + O (GIỮ NGUYÊN 过)",
                                            "Khác với 了 (phủ định 没 phải bỏ 了), phủ định của 过 VẪN GIỮ 过.",
                                            ["你吃过北京烤鸭吗？", "我没去过上海。"],
                                            ["Sai: 我不吃过 → Đúng: 我没吃过。"],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn câu phủ định đúng cho 'Tôi chưa từng đến Thượng Hải':", ["我不去过上海。", "我没去上海过。", "我没去过上海。", "我没去了上海。"], "我没去过上海。", "Phủ định của V + 过 là 没 + V + 过 (giữ nguyên 过 ngay sau động từ).", "grammar_practice"),
                                    fill("你吃______越南河粉吗？(từng ăn chưa)", ["过"], "Trợ từ 过 đặt ngay sau động từ 吃 để hỏi trải nghiệm.", "guò"),
                                    tf("Đúng hay Sai: Câu so sánh '今天比昨天冷得多' nghĩa là 'Hôm nay lạnh hơn hôm qua rất nhiều'.", "今天比昨天冷得多", True, "Đúng — A 比 B + Adj + 得多 nhấn mạnh mức độ hơn rất nhiều."),
                                ],
                            ),
                            lesson(
                                "zh-hsk2-l02-resultative-complements",
                                "Bổ ngữ kết quả cơ bản (听懂, 看见, 做完)",
                                "vocabulary",
                                "Kết hợp động từ hành động với bổ ngữ kết quả 完, 懂, 见, 对 để diễn đạt chuẩn tự nhiên.",
                                {
                                    "vocabulary": [
                                        vocab("听懂", "tīngdǒng", "verb", "nghe hiểu", "老师说得很慢，我都听懂了。", "Thầy nói rất chậm, tôi đều nghe hiểu rồi."),
                                        vocab("做完", "zuòwán", "verb", "làm xong", "我还没做完作业。", "Tôi vẫn chưa làm xong bài tập."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Bổ ngữ kết quả (V + 完/懂/见/好)",
                                            "Khẳng định: V + Kết quả + 了 | Phủ định: 没 + V + Kết quả",
                                            "Tiếng Trung phân biệt hành động (听 nghe) và kết quả (听懂 nghe hiểu).",
                                            ["我看见王老师了。", "今天的作业你做完了吗？"],
                                            ["Sai: 我没做作业完 → Đúng: 我没做完作业 (bổ ngữ gắn liền sau động từ)."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn câu đúng nghĩa 'Tôi chưa làm xong bài tập':", ["我没做作业完。", "我没做完作业。", "我不做完作业。", "我作业没完做。"], "我没做完作业。", "Bổ ngữ kết quả 完 gắn chặt ngay sau động từ 做, trước tân ngữ 作业.", "grammar_practice"),
                                    mcq("Bạn nghe đoạn ghi âm nhưng không hiểu nội dung. Câu tự nhiên nhất là:", ["我没听。", "我没听懂。", "我不听懂了。", "我听没懂。"], "我没听懂。", "'没听懂' = đã nghe nhưng chưa hiểu.", "vocabulary_practice"),
                                    match_ex("Nối cụm bổ ngữ kết quả với nghĩa tiếng Việt:", {"听懂": "nghe hiểu", "看见": "nhìn thấy", "做完": "làm xong", "写错": "viết sai"}, "Ghi nhớ 4 bổ ngữ kết quả cốt lõi HSK 2."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 HSK 2] 这部电影我___，非常有意思。", ["看过", "看完了没", "不看过", "没看了"], "看过", "Diễn tả trải nghiệm đã từng xem phim này: 看过."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final HSK 2] 河内的冬天比胡志明市___。", ["冷得多", "很冷", "非常冷", "最冷"], "冷得多", "Trong câu so sánh chữ 比, KHÔNG dùng 很/非常 trực tiếp trước tính từ; dùng 得多 / 一点儿."),
        ],
    },
    "zh-hsk3-ba-connectors": {
        "modules": [
            {
                "title": "Chương 2: Câu chữ 被 (Bị động) & Liên từ Phức hợp (HSK 3)",
                "description": "Làm chủ câu bị động chữ 被 và các cặp liên từ HSK 3 (虽然…但是…, 如果…就…, 越来越…).",
                "objectives": ["Đặt đúng trật tự câu chữ 被 có thành phần xử lý phía sau động từ", "Dùng mạch lạc cặp liên từ song hành tiếng Trung"],
                "units": [
                    {
                        "title": "Unit 2.1: Câu chữ 被 & Cặp liên từ cốt lõi",
                        "description": "Phân biệt câu chữ 把 (chủ động xử lý) và câu chữ 被 (bị động).",
                        "lessons": [
                            lesson(
                                "zh-hsk3-l01-bei-passive-connectors",
                                "Câu bị động chữ 被 & Cặp liên từ 虽然…但是…",
                                "grammar",
                                "Vận dụng đúng câu chữ 被 và lưu ý tiếng Trung cho phép (và thường dùng) cả 虽然 lẫn 但是 trong cùng một câu.",
                                {
                                    "vocabulary": [
                                        vocab("被", "bèi", "preposition", "bị, được (câu bị động)", "我的伞被风吹走了。", "Chiếc ô của tôi bị gió thổi bay mất rồi."),
                                        vocab("越来越", "yuèláiyuè", "adverb", "càng ngày càng", "他的汉语说得越来越流利了。", "Tiếng Trung của anh ấy nói càng ngày càng trôi chảy."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Câu chữ 被 & Cặp liên từ HSK 3",
                                            "Bị động: Đối tượng + 被 (+ Chủ thể) + V + Thành phần khác (了/bổ ngữ) | 虽然…，但是…",
                                            "Khác tiếng Anh (không gộp Although...but), tiếng Trung THƯỜNG DÙNG ĐỦ CẶP 虽然…但是… và 因为…所以….",
                                            ["杯子被弟弟打碎了。", "虽然今天很忙，但是我还是坚持学习中文。"],
                                            ["Sai: 书被我看 → Đúng: 书被我看完了 (cần thành phần kết quả sau động từ)."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn câu chữ 被 đúng ngữ pháp:", ["蛋糕被妹妹吃。", "蛋糕被妹妹吃完了。", "妹妹被蛋糕吃完了。", "蛋糕妹妹被吃完了。"], "蛋糕被妹妹吃完了。", "Câu chữ 被 đặt đối tượng chịu tác động (蛋糕) lên đầu và cần kết quả sau động từ (吃完 + 了).", "grammar_practice"),
                                    fill("天气______冷了，你多穿点儿衣服。(càng ngày càng)", ["越来越"], "'越来越 + Adj + 了' diễn tả sự thay đổi tăng dần theo thời gian.", "yuèláiyuè"),
                                    tf("Đúng hay Sai: Trong tiếng Trung, dùng cả cặp '因为下雨，所以我们没去公园' là hoàn toàn chuẩn ngữ pháp.", "因为…所以…", True, "Đúng — tiếng Trung chuẩn dùng đủ cặp 因为…所以… và 虽然…但是…."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 HSK 3] ___下雨了，___比赛还是按时开始了。", ["因为 / 所以", "虽然 / 但是", "如果 / 就", "不但 / 而且"], "虽然 / 但是", "Hai vế tương phản (trời mưa ↔ vẫn bắt đầu đúng giờ) dùng 虽然…但是…."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final HSK 3] 请你把桌上的文件___给我。", ["拿", "拿过来", "没拿", "在拿"], "拿过来", "Câu chữ 把 yêu cầu động từ có bổ ngữ/thành phần đi kèm (拿过来), không để động từ đơn độc 拿."),
        ],
    },
    "zh-hsk4-work-passive": {
        "modules": [
            {
                "title": "Chương 2: Lập luận Công việc & Cấu trúc Phức hợp HSK 4",
                "description": "Sử dụng thành thạo 不但…而且…, 即使…也…, 既然…就… và từ vựng môi trường làm việc HSK 4.",
                "objectives": ["Phân biệt điều kiện giả định 即使…也… với nhượng bộ thực tế 虽然…但是…", "Đọc hiểu thông báo công sở và viết đoạn giải thích 100 chữ Hán"],
                "units": [
                    {
                        "title": "Unit 2.1: Cặp liên từ Lập luận HSK 4",
                        "description": "Diễn đạt quan điểm có tầng bậc trong công việc và xã hội.",
                        "lessons": [
                            lesson(
                                "zh-hsk4-l01-jishi-jiran-clauses",
                                "Phân biệt 即使…也… (Cho dù) và 既然…就… (Đã… thì…)",
                                "reading",
                                "Áp dụng chính xác hai cặp liên từ tần suất cao nhất đề đọc hiểu HSK 4.",
                                {
                                    "vocabulary": [
                                        vocab("即使…也…", "jíshǐ… yě…", "conjunction", "cho dù… cũng… (giả định)", "即使遇到困难，我们也不要轻易放弃。", "Cho dù gặp khó khăn, chúng ta cũng đừng dễ dàng bỏ cuộc."),
                                        vocab("既然…就…", "jìrán… jiù…", "conjunction", "đã (là sự thật)… thì…", "既然你已经决定了，就认真去做吧。", "Đã quyết định rồi thì hãy nghiêm túc làm đi."),
                                    ],
                                    "reading": {
                                        "passage": "在工作中，有效的沟通往往比个人能力更重要。既然大家是一个团队，遇到问题就应该及时交流，而不是互相埋怨。即使意见不同，只要耐心倾听，也能找到合理的解决办法。",
                                        "translation_hint": "Trong công việc, giao tiếp hiệu quả thường quan trọng hơn năng lực cá nhân; đã là một nhóm thì gặp vấn đề nên trao đổi kịp thời; cho dù ý kiến khác nhau, chỉ cần kiên nhẫn lắng nghe cũng sẽ tìm ra giải pháp hợp lý.",
                                    },
                                },
                                [
                                    mcq("Điền cặp liên từ đúng: '___你答应了客户，___一定要按时完成任务。'", ["即使 / 也", "既然 / 就", "虽然 / 但是", "无论 / 都"], "既然 / 就", "Vế đầu nêu sự thật đã xảy ra ('đã hứa với khách hàng'), vế sau rút ra kết luận tất yếu → 既然…就….", "grammar_practice"),
                                    mcq("Theo đoạn đọc hiểu HSK 4 trên, khi trong nhóm có ý kiến khác nhau nên làm gì?", ["各自单独完成", "互相埋怨", "耐心倾听并寻找解决办法", "立刻放弃项目"], "耐心倾听并寻找解决办法", "Đoạn văn nêu rõ: '只要耐心倾听，也能找到合理的解决办法。'", "reading_comprehension"),
                                    fill("______工作很忙，他每天______坚持锻炼半小时。(Cho dù... cũng...)", ["即使", "虽然"], "Có thể dùng 即使 (giả định) hoặc 虽然 (thực tế) tùy ngữ cảnh; với 也 ở vế sau chuẩn nhất là 即使.", "jíshǐ"),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 HSK 4] ___明天下大雨，我___会准时参加面试。", ["既然 / 就", "即使 / 也", "因为 / 所以", "只有 / 才"], "即使 / 也", "Giả định tình huống chưa xảy ra ('cho dù ngày mai mưa to') dùng 即使…也…."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final HSK 4] 只有不断总结经验，___能提高工作效率。", ["就", "才", "也", "都"], "才", "Cặp cố định điều kiện duy nhất HSK 4: 只有…才…."),
        ],
    },
    "zh-hsk5-media-analysis": {
        "modules": [
            {
                "title": "Chương 2: Phân tích Truyền thông & Phân biệt Từ cận nghĩa HSK 5",
                "description": "Phân biệt chính xác các cặp từ cận nghĩa hay thi trong HSK 5 (从而 vs 因而, 居然 vs 竟然, 避免 vs 防止) và cấu trúc văn viết.",
                "objectives": ["Chọn đúng từ vựng cận nghĩa theo ngữ cảnh báo chí", "Đọc hiểu bài bình luận xã hội HSK 5"],
                "units": [
                    {
                        "title": "Unit 2.1: Cận nghĩa & Văn phong Báo chí HSK 5",
                        "description": "Kiểm soát sắc thái chính xác trong văn viết trung cao cấp.",
                        "lessons": [
                            lesson(
                                "zh-hsk5-l01-synonyms-media-register",
                                "Liên kết lập luận 从而 (cóng'ér) & Phân biệt 避免 / 防止",
                                "reading",
                                "Sử dụng chuẩn xác 从而 (từ đó dẫn tới bước/kết quả tiếp theo) và chọn đúng động từ văn viết.",
                                {
                                    "vocabulary": [
                                        vocab("从而", "cóng'ér", "conjunction", "từ đó, qua đó (kết quả/mục đích tiếp nối)", "公司优化了流程，从而大幅降低了成本。", "Công ty tối ưu quy trình, từ đó giảm mạnh chi phí."),
                                        vocab("避免", "bìmiǎn", "verb", "tránh (sự việc không mong muốn)", "提前核对数据可以避免不必要的失误。", "Đối chiếu dữ liệu trước có thể tránh sai sót không đáng có."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "从而 trong văn viết HSK 5",
                                            "[Biện pháp/Nguyên nhân]，从而 + [Kết quả/Mục đích đạt được]",
                                            "Thường đi với kết quả tích cực hoặc bước tiến tự nhiên của hành động trước đó; thuộc văn phong trang trọng.",
                                            ["阅读原版文章能拓宽视野，从而提升语言表达能力。"],
                                            ["Sai: 因为下雨，从而我没去 → Đúng: 因为下雨，所以我没去 (从而 không dùng cho quan hệ đời thường đơn giản)."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn từ nối văn viết phù hợp nhất: '新系统减少了人工录入步骤，___显著提高了准确率。'", ["从而", "虽然", "否则", "尽管"], "从而", "Vế trước nêu giải pháp, vế sau nêu kết quả tích cực đạt được → 从而.", "vocabulary_practice"),
                                    mcq("Chọn động từ thích hợp: '为了___类似问题再次发生，团队制定了严格的审核清单。'", ["避免", "拒绝", "取消", "放弃"], "避免", "'避免 + sự việc xấu xảy ra' = phòng tránh.", "vocabulary_practice"),
                                    tf("Đúng hay Sai: Từ '从而' thường xuất hiện trong báo cáo, bài báo và văn nghị luận hơn là hội thoại suồng sã.", "从而 thuộc văn viết trang trọng.", True, "Đúng — đây là liên từ đặc trưng văn viết HSK 5."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 HSK 5] 这种设计不仅美观，___非常实用。", ["而且", "从而", "否则", "既然"], "而且", "Cặp cố định tăng tiến: 不仅…而且…."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final HSK 5] 面对突发变化，企业必须及时调整策略，___在竞争中失去优势。", ["以免", "从而", "于是", "可见"], "以免", "'以免' (= để tránh không bị) rất hay xuất hiện trong phần đọc hiểu HSK 5."),
        ],
    },
    "zh-hsk6-academic-rhetoric": {
        "modules": [
            {
                "title": "Chương 2: Thành ngữ 4 chữ (成语) & Sửa câu bệnh (病句) HSK 6",
                "description": "Nhận diện lỗi câu bệnh kinh điển của đề HSK 6 (thiếu chủ ngữ, phối hợp sai, lặp nghĩa) và vận dụng thành ngữ chuẩn ngữ cảnh.",
                "objectives": ["Phát hiện lỗi 病句 (搭配不当, 成分残缺)", "Sử dụng đúng sắc thái khen/chê của thành ngữ HSK 6"],
                "units": [
                    {
                        "title": "Unit 2.1: Phân tích 病句 & Thành ngữ Học thuật",
                        "description": "Kỹ năng lõi giúp vượt qua Phần 1 Đọc hiểu HSK 6.",
                        "lessons": [
                            lesson(
                                "zh-hsk6-l01-bingju-chengyu-precision",
                                "Kỹ thuật nhận diện Câu bệnh (病句) & Thành ngữ HSK 6",
                                "reading",
                                "Phân tích cấu trúc chủ–vị–tân để loại trừ câu lỗi ngữ pháp và dùng chuẩn thành ngữ 4 chữ.",
                                {
                                    "vocabulary": [
                                        vocab("循序渐进", "xún xù jiàn jìn", "idiom", "tuần tự tiến bước, học từ dễ đến khó", "语言学习必须循序渐进，切忌急于求成。", "Học ngôn ngữ phải tuần tự từng bước, tránh nóng vội."),
                                        vocab("相得益彰", "xiāng dé yì zhāng", "idiom", "bổ trợ nhau càng thêm nổi bật", "理论讲解与情景演练相得益彰。", "Giảng lý thuyết và thực hành tình huống bổ trợ nhau rất tốt."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Lỗi câu bệnh phổ biến HSK 6 (成分残缺)",
                                            "Tránh ghép '通过…使…' hoặc '由于…让…' làm mất chủ ngữ chính của câu",
                                            "Khi có giới từ 通过/由于 đứng đầu và động từ 使/让 ở vế sau, cả hai vế đều mất chủ ngữ; phải bỏ 1 trong 2.",
                                            ["Đúng: 通过这次培训，大家提高了效率。(Hoặc: 这次培训使大家提高了效率。)"],
                                            ["Sai (病句): 通过这次培训，使大家提高了效率。"],
                                        )
                                    ],
                                },
                                [
                                    mcq("Câu nào dưới đây KHÔNG mắc lỗi câu bệnh (病句)?", ["通过这次调研，使我们发现了核心问题。", "由于天气原因，让航班被迫取消了。", "这次调研使我们发现了核心问题。", "经过努力学习，使他的成绩明显提升。"], "这次调研使我们发现了核心问题。", "Ba câu kia đều mắc lỗi kinh điển '通过/由于/经过... 使/让...' gây khuyết chủ ngữ.", "grammar_practice"),
                                    mcq("Điền thành ngữ phù hợp nhất: '外语能力的积累需要___，不可能一蹴而就。'", ["循序渐进", "半途而废", "画蛇添足", "南辕北辙"], "循序渐进", "Ngữ cảnh tích lũy ngoại ngữ từng bước đối lập với '一蹴而就' (làm một phát xong ngay) → 循序渐进.", "vocabulary_practice"),
                                    tf("Đúng hay Sai: Thành ngữ '相得益彰' mang sắc thái tích cực, chỉ hai yếu tố kết hợp hỗ trợ nhau cùng tốt hơn.", "相得益彰 mang nghĩa tích cực.", True, "Đúng — dùng để khen sự kết hợp hài hòa bổ trợ."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 HSK 6] Chọn câu KHÔNG mắc lỗi phối hợp động–tân (搭配不当):", ["我们要大力提高产品质量。", "我们要大力提高人民的生活水平和质量问题。", "他克服了工作中的良好习惯。", "这篇报道改善了读者的视线。"], "我们要大力提高产品质量。", "'提高 + 质量' là kết hợp động–tân chuẩn xác."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final HSK 6] 下列句子中，没有语病的一项是：", ["通过阅读经典，使他开阔了眼界。", "阅读经典使他开阔了眼界。", "由于阅读经典，让他开阔了眼界。", "在阅读经典中，使他开阔了眼界。"], "阅读经典使他开阔了眼界。", "Câu đầy đủ chủ ngữ '阅读经典' + vị ngữ '使他开阔了眼界'."),
        ],
    },
}
