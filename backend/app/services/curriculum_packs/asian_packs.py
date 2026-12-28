"""Authentic Part 16 curriculum packs for Chinese (HSK 2.0 2-6), Japanese (JLPT N4-N1), and Korean (TOPIK 2-6)."""

from __future__ import annotations


def _pack(
    *,
    slug: str,
    lang: str,
    level: str,
    title: str,
    desc: str,
    hours: int,
    prereq: str,
    goals: list[str],
    mod_title: str,
    unit_title: str,
    lesson_slug: str,
    lesson_title: str,
    objective: str,
    vocab: list[dict],
    grammar: list[dict],
    reading: dict,
    listening: dict,
    speaking: dict,
    writing: dict,
    exercises: list[dict],
    unit_assessment: list[dict],
    final_assessment: list[dict],
) -> dict:
    return {
        "slug": slug,
        "language_code": lang,
        "level_code": level,
        "title": title,
        "description": desc,
        "learning_goals": goals,
        "estimated_hours": hours,
        "prerequisites": prereq,
        "modules": [
            {
                "title": mod_title,
                "description": desc,
                "objectives": goals[:2],
                "units": [
                    {
                        "title": unit_title,
                        "description": objective,
                        "unit_assessment": unit_assessment,
                        "lessons": [
                            {
                                "slug": lesson_slug,
                                "title": lesson_title,
                                "skill_focus": "mixed",
                                "objective": objective,
                                "estimated_minutes": 20,
                                "content": {
                                    "vocabulary": vocab,
                                    "grammar": grammar,
                                    "reading": reading,
                                    "listening": listening,
                                    "speaking": speaking,
                                    "writing": writing,
                                },
                                "exercises": exercises,
                            }
                        ],
                    }
                ],
            }
        ],
        "final_assessment": final_assessment,
    }


ASIAN_CURRICULA_SEED: list[dict] = [
    # ── CHINESE HSK 2.0 (Levels 2 -> 6) ───────────────────────────────────────
    _pack(
        slug="zh-hsk2-daily-comparison",
        lang="zh",
        level="HSK 2",
        title="Tiếng Trung HSK 2 (HSK 2.0): So sánh 比 & Trải nghiệm 过",
        desc="Giao tiếp sơ cấp HSK 2.0 về mua sắm, thời tiết và so sánh sự vật.",
        hours=20,
        prereq="Hoàn thành HSK 1 (HSK 2.0).",
        goals=["Dùng chuẩn câu so sánh A 比 B + Tính từ", "Diễn tả trải nghiệm từng làm với 过"],
        mod_title="Chương 1: So sánh & Mua sắm hằng ngày",
        unit_title="Unit 1.1: Câu so sánh 比 & Trợ từ 过",
        lesson_slug="zh-hsk2-bi-guo",
        lesson_title="So sánh hơn với 比 (bǐ) và trải nghiệm với 过 (guò)",
        objective="So sánh giá cả, thời tiết bằng 比 và kể lại trải nghiệm đã từng làm bằng 过.",
        vocab=[
            {"word": "比", "reading": "bǐ", "pos": "preposition", "meaning": "so với", "example": "今天比昨天冷。", "example_vi": "Hôm nay lạnh hơn hôm qua."},
            {"word": "便宜", "reading": "piányi", "pos": "adjective", "meaning": "rẻ", "example": "这家店的苹果很便宜。", "example_vi": "Táo ở tiệm này rất rẻ."},
            {"word": "去过", "reading": "qù guò", "pos": "verb phrase", "meaning": "đã từng đi", "example": "我去过北京。", "example_vi": "Tôi đã từng đi Bắc Kinh."},
        ],
        grammar=[
            {
                "title": "Câu so sánh A 比 B + Tính từ",
                "formula": "A + 比 + B + Tính từ (+ 一点儿 / 得多)",
                "usage": "So sánh mức độ giữa hai đối tượng; không đặt 很 trước tính từ trong câu 比.",
                "examples": ["西瓜比苹果贵一点儿。", "他比我高。"],
                "common_mistakes": ["Sai: 今天比昨天很热 → Đúng: 今天比昨天热得多。"],
            }
        ],
        reading={"passage": "上周末我去了一家新超市。那里的水果比我家旁边的商店便宜一点儿，而且非常新鲜。我还买了一些绿茶送给朋友。", "translation_hint": "Cuối tuần trước tôi đi siêu thị mới; trái cây ở đó rẻ hơn tiệm gần nhà một chút và rất tươi."},
        listening={"audio_text": "请问，这件衣服多少钱？两百块。那件比这件便宜吗？是的，那件只要一百五十块。", "script": ["A: 请问，这件衣服多少钱？", "B: 两百块。", "A: 那件比这件便宜吗？", "B: 是的，那件只要一百五十块。"], "speaker_notes": "Nghe hội thoại hỏi giá và so sánh hai chiếc áo."},
        speaking={"topic": "So sánh hai địa điểm mua sắm", "prompts": ["你觉得超市还是市场便宜？", "你去过哪个城市？"], "sample_dialogue": ["A: 你去过河内吗？", "B: 去过，河内的冬天比胡志明市冷。"], "tips": "Nhấn rõ thanh 3 ở 比 (bǐ) và phát âm nhẹ thanh 0 ở 过 (guo)."},
        writing={"prompt": "Viết 3–4 câu so sánh thời tiết hai thành phố bạn biết.", "instructions": "Dùng ít nhất 2 câu 比 và 1 câu 过.", "sample_answer": "我去过岘港和河内。河内的冬天比岘港冷得多，但是夏天的风景都很美。", "rubric": ["Đúng cấu trúc A 比 B + Adj", "Không dùng 很 sai chỗ", "Dùng đúng 过 cho trải nghiệm"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn câu so sánh đúng chuẩn HSK 2:", "payload": {"options": ["今天比昨天很冷。", "今天比昨天冷。", "今天很比昨天冷。", "今天冷比昨天。"]}, "correct_answer": {"value": "今天比昨天冷。"}, "explanation": "Câu so sánh 比 không đi kèm 很 trước tính từ."},
            {"exercise_type": "fill_blank", "prompt": "Điền 1 chữ Hán chỉ trải nghiệm đã từng: 我去___上海。", "payload": {"hint": "guo"}, "correct_answer": {"value": "过"}, "explanation": "Động từ + 过 diễn tả trải nghiệm từng xảy ra trong quá khứ."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: Trong câu 比, có thể nói '苹果比香蕉便宜一点儿'.", "payload": {"statement": "苹果比香蕉便宜一点儿"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — '一点儿' đứng sau tính từ để chỉ mức độ chênh lệch nhỏ."},
        ],
        final_assessment=[
            {"exercise_type": "multiple_choice", "prompt": "[Final HSK 2] Chọn câu diễn đạt 'Áo này rẻ hơn áo kia':", "payload": {"options": ["这件比那件便宜。", "这件比那件很便宜。", "这件便宜比那件。", "那件比这件便宜过。"]}, "correct_answer": {"value": "这件比那件便宜。"}, "explanation": "Cấu trúc chuẩn: A 比 B + 便宜."},
        ],
    ),
    _pack(
        slug="zh-hsk3-ba-connectors",
        lang="zh",
        level="HSK 3",
        title="Tiếng Trung HSK 3 (HSK 2.0): Câu chữ 把 & Quan hệ Nhân quả",
        desc="Xây dựng câu phức trung cấp sơ khai với câu chữ 把 và liên từ 因为…所以…",
        hours=24,
        prereq="Hoàn thành HSK 2 (HSK 2.0).",
        goals=["Sử dụng câu chữ 把 diễn đạt sự tác động làm thay đổi vị trí/trạng thái", "Nối câu bằng 因为…所以… và 虽然…但是…"],
        mod_title="Chương 1: Xử lý sự vật & Lập luận đơn giản",
        unit_title="Unit 1.1: Câu chữ 把 & 因为…所以…",
        lesson_slug="zh-hsk3-ba-yinwei",
        lesson_title="Câu chữ 把 (bǎ) và liên từ nhân quả 因为…所以…",
        objective="Diễn đạt hành động tác động trực tiếp lên tân ngữ xác định bằng 把 và giải thích nguyên nhân.",
        vocab=[
            {"word": "把", "reading": "bǎ", "pos": "preposition", "meaning": "đem, lấy (trợ giới từ)", "example": "请把作业放在桌子上。", "example_vi": "Xin hãy đặt bài tập lên bàn."},
            {"word": "因为", "reading": "yīnwèi", "pos": "conjunction", "meaning": "bởi vì", "example": "因为下雨，所以我们没去公园。", "example_vi": "Vì trời mưa nên chúng tôi không đi công viên."},
            {"word": "打算", "reading": "dǎsuan", "pos": "verb/noun", "meaning": "dự định", "example": "我打算明年考HSK三级。", "example_vi": "Tôi dự định năm sau thi HSK 3."},
        ],
        grammar=[
            {
                "title": "Câu chữ 把 (bǎ)",
                "formula": "Chủ ngữ + 把 + Tân ngữ xác định + Động từ + Thành phần khác (了/完/在…)",
                "usage": "Nhấn mạnh kết quả hoặc sự thay đổi vị trí của tân ngữ sau hành động.",
                "examples": ["我已经把书看完了。", "他把手机忘在家里了。"],
                "common_mistakes": ["Không dùng động từ đứng trơ một mình sau 把: Sai 我把书看 → Đúng 我把书看完了。"],
            }
        ],
        reading={"passage": "因为明天有汉语考试，所以我今晚早点儿回家复习。我把生词卡片都整理好了，还做了两套练习题。", "translation_hint": "Vì ngày mai có kỳ thi tiếng Trung nên tối nay tôi về sớm ôn bài, đã sắp xếp xong thẻ từ mới và làm 2 bộ bài tập."},
        listening={"audio_text": "你把护照带上了吗？放心吧，因为怕忘记，所以我昨晚就把护照放进包里了。", "script": ["A: 你把护照带上了吗？", "B: 放心吧，因为怕忘记，所以我昨晚就把护照放进包里了。"], "speaker_notes": "Chú ý vị trí của 把 và kết quả 放进包里了."},
        speaking={"topic": "Kể về kế hoạch chuẩn bị cho chuyến đi hoặc kỳ thi", "prompts": ["你把行李准备好了吗？", "为什么你选择学习汉语？"], "sample_dialogue": ["A: 你为什么学中文？", "B: 因为我喜欢中国文化，所以每天坚持练习。"], "tips": "Phát âm rõ cụm 'yīnwèi... suǒyǐ...' để câu có mạch lạc."},
        writing={"prompt": "Viết đoạn văn 50–70 chữ Hán kể việc bạn chuẩn bị trước giờ học.", "instructions": "Sử dụng ít nhất 1 câu 把 và 1 cặp 因为…所以…", "sample_answer": "因为今天要上课，所以我七点就起床了。我把课本和笔记本放进书包里，然后坐公交车去学校。", "rubric": ["Đúng thành phần bổ ngữ sau động từ trong câu 把", "Dùng đúng cặp liên từ"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn câu chữ 把 đúng ngữ pháp HSK 3:", "payload": {"options": ["我把作业写。", "我把作业写完了。", "我写完把作业了。", "把作业我写完了。"]}, "correct_answer": {"value": "我把作业写完了。"}, "explanation": "Động từ trong câu 把 cần có thành phần kết quả/trạng thái đi kèm ('完了')."},
            {"exercise_type": "fill_blank", "prompt": "Điền liên từ còn thiếu: 因为天气太热，___我们在家学习。", "payload": {"hint": "suǒyǐ (cho nên)"}, "correct_answer": {"value": "所以"}, "explanation": "Cặp liên từ nhân quả chuẩn là 因为…所以…"},
        ],
        unit_assessment=[
            {"exercise_type": "sentence_ordering", "prompt": "Sắp xếp thành câu chữ 把 đúng:", "payload": {"words": ["放在", "请", "桌子上", "把书"]}, "correct_answer": {"order": ["请", "把书", "放在", "桌子上"]}, "explanation": "Trật tự chuẩn: 请 + 把书 + 放在 + 桌子上."},
        ],
        final_assessment=[
            {"exercise_type": "multiple_choice", "prompt": "[Final HSK 3] Câu nào diễn đạt đúng 'Anh ấy đã uống hết cốc trà rồi'?", "payload": {"options": ["他把那杯茶喝完了。", "他把那杯茶喝。", "他喝完把那杯茶。", "他那杯茶把喝了。"]}, "correct_answer": {"value": "他把那杯茶喝完了。"}, "explanation": "Cấu trúc S + 把 + O + V + 完了."},
        ],
    ),
    _pack(
        slug="zh-hsk4-work-passive",
        lang="zh",
        level="HSK 4",
        title="Tiếng Trung HSK 4 (HSK 2.0): Câu bị động 被 & Thảo luận Công việc",
        desc="Trình bày quan điểm về công việc, xã hội bằng câu bị động 被 và cấu trúc 不仅…而且…",
        hours=28,
        prereq="Hoàn thành HSK 3 (HSK 2.0).",
        goals=["Sử dụng câu bị động 被 chính xác", "Mở rộng lập luận với 不仅…而且…"],
        mod_title="Chương 1: Môi trường làm việc & Lập luận HSK 4",
        unit_title="Unit 1.1: Câu bị động 被 & 不仅…而且…",
        lesson_slug="zh-hsk4-bei-bujin",
        lesson_title="Câu bị động 被 (bèi) và liên từ tăng tiến 不仅…而且…",
        objective="Diễn đạt tình huống bị động và trình bày lập luận hai tầng ý trong công việc.",
        vocab=[
            {"word": "被", "reading": "bèi", "pos": "preposition", "meaning": "bị, được", "example": "我的建议被经理接受了。", "example_vi": "Đề xuất của tôi đã được giám đốc chấp nhận."},
            {"word": "不仅", "reading": "bùjǐn", "pos": "conjunction", "meaning": "không những", "example": "这个方法不仅省时间，而且效率很高。", "example_vi": "Cách này không những tiết kiệm thời gian mà còn rất hiệu quả."},
            {"word": "效率", "reading": "xiàolǜ", "pos": "noun", "meaning": "hiệu suất", "example": "我们要提高工作效率。", "example_vi": "Chúng ta cần nâng cao hiệu suất công việc."},
        ],
        grammar=[
            {
                "title": "Câu bị động 被 & Liên từ 不仅…而且…",
                "formula": "Đối tượng chịu tác động + 被 (+ Tác nhân) + Động từ + Kết quả",
                "usage": "Dùng 被 khi nhấn mạnh kết quả tác động lên chủ ngữ; tác nhân có thể lược bỏ.",
                "examples": ["会议时间被推迟了。", "他不仅会说英语，而且会说汉语。"],
                "common_mistakes": ["Phó từ phủ định 没/不 đặt TRƯỚC 被: Sai 书被没拿走 → Đúng 书没被拿走。"],
            }
        ],
        reading={"passage": "随着远程办公的普及，越来越多公司采用在线协作工具。这些工具不仅降低了沟通成本，而且让项目进度更加透明。", "translation_hint": "Cùng với sự phổ biến của làm việc từ xa, nhiều công ty dùng công cụ cộng tác trực tuyến, không những giảm chi phí giao tiếp mà còn làm tiến độ minh bạch hơn."},
        listening={"audio_text": "小李，你提交的方案已经被通过了吗？是的，不仅通过了，而且下周就要开始实施。", "script": ["A: 小李，你提交的方案已经被通过了吗？", "B: 是的，不仅通过了，而且下周就要开始实施。"], "speaker_notes": "Chú ý từ vựng công sở 方案 (phương án), 实施 (triển khai)."},
        speaking={"topic": "Thảo luận về hiệu quả làm việc nhóm", "prompts": ["如何提高团队的工作效率？", "远程办公有什么优点？"], "sample_dialogue": ["A: 你觉得在线学习怎么样？", "B: 它不仅方便，而且可以随时复习。"], "tips": "Dùng 不仅…而且… để câu trả lời có chiều sâu."},
        writing={"prompt": "Viết đoạn 80–100 chữ Hán nêu 2 lợi ích của việc học ngoại ngữ trực tuyến.", "instructions": "Dùng 不仅…而且… và ít nhất 1 câu bị động 被.", "sample_answer": "在线学习平台不仅打破了时间限制，而且提供了丰富的练习资源。许多传统学习难题都被技术很好地解决了。", "rubric": ["Đúng vị trí chủ ngữ khi dùng 不仅…而且…", "Dùng 被 tự nhiên"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn câu phủ định đúng với 被:", "payload": {"options": ["计划被没取消。", "计划没被取消。", "没计划被取消。", "计划被取消没。"]}, "correct_answer": {"value": "计划没被取消。"}, "explanation": "Phó từ phủ định 没 luôn đứng trước 被."},
            {"exercise_type": "fill_blank", "prompt": "Điền liên từ tăng tiến: 这本书不仅内容丰富，___语言很自然。", "payload": {"hint": "érqiě (mà còn)"}, "correct_answer": {"value": "而且"}, "explanation": "Cặp liên từ tăng tiến chuẩn: 不仅…而且…"},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: Trong câu 被, có thể lược bỏ tác nhân gây hành động (ví dụ: 会议被推迟了).", "payload": {"statement": "会议被推迟了"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — trong tiếng Trung hiện đại, tác nhân sau 被 có thể lược bỏ nếu không cần nêu rõ."},
        ],
        final_assessment=[
            {"exercise_type": "multiple_choice", "prompt": "[Final HSK 4] Chọn câu đúng nghĩa 'Đề xuất của cô ấy đã được nhóm chấp nhận':", "payload": {"options": ["她的建议被团队接受了。", "她的建议把团队接受了。", "团队被她的建议接受了。", "她的建议没被接受吗了。"]}, "correct_answer": {"value": "她的建议被团队接受了。"}, "explanation": "Chủ ngữ chịu tác động '她的建议' + 被 + tác nhân '团队' + 接受了."},
        ],
    ),
    _pack(
        slug="zh-hsk5-media-analysis",
        lang="zh",
        level="HSK 5",
        title="Tiếng Trung HSK 5 (HSK 2.0): Đọc báo chí & Phân tích Xã hội",
        desc="Đọc hiểu văn bản dài, sử dụng cấu trúc 既然…就… và thành ngữ thông dụng bậc HSK 5.",
        hours=32,
        prereq="Hoàn thành HSK 4 (HSK 2.0).",
        goals=["Vận dụng 既然…就… trong lập luận suy diễn", "Đọc hiểu và tóm tắt bài bình luận xã hội"],
        mod_title="Chương 1: Truyền thông & Tư duy phản biện",
        unit_title="Unit 1.1: Cấu trúc suy luận 既然…就…",
        lesson_slug="zh-hsk5-jiran-jiu",
        lesson_title="Lập luận tiền đề 既然…就… (jìrán…jiù…) và từ vựng báo chí",
        objective="Đưa ra kết luận logic dựa trên sự thật đã biết và phân tích xu hướng xã hội.",
        vocab=[
            {"word": "既然", "reading": "jìrán", "pos": "conjunction", "meaning": "đã… thì… (tiền đề có thật)", "example": "既然决定了，就不要轻易放弃。", "example_vi": "Đã quyết định rồi thì đừng dễ dàng bỏ cuộc."},
            {"word": "趋势", "reading": "qūshì", "pos": "noun", "meaning": "xu hướng", "example": "数字化教育已成为全球趋势。", "example_vi": "Giáo dục số đã trở thành xu hướng toàn cầu."},
            {"word": "客观", "reading": "kèguān", "pos": "adjective", "meaning": "khách quan", "example": "分析问题时要保持客观。", "example_vi": "Khi phân tích vấn đề cần giữ thái độ khách quan."},
        ],
        grammar=[
            {
                "title": "既然…就… (Suy luận từ tiền đề thực tế)",
                "formula": "既然 + Tiền đề đã xác thực，就 + Kết luận / Khuyến nghị",
                "usage": "Khác với 因为 (giải thích nguyên nhân thuần túy), 既然 nhấn mạnh từ sự thật đó suy ra hành động hợp lý.",
                "examples": ["既然大家都同意，我们就开始吧。", "既然信息来源不明，就不应该随意转发。"],
                "common_mistakes": ["Không dùng 既然 cho giả thiết chưa xảy ra (giả thiết dùng 如果)."],
            }
        ],
        reading={"passage": "在信息爆炸的时代，培养独立思考能力尤为重要。既然网络信息真假难辨，读者就应当多方核实来源，避免盲目轻信。", "translation_hint": "Trong thời đại bùng nổ thông tin, tư duy độc lập đặc biệt quan trọng; đã biết tin mạng thật giả khó phân thì độc giả nên kiểm chứng nhiều nguồn."},
        listening={"audio_text": "既然这个调研样本太小，我们就不能据此得出普遍结论，还需要补充更多数据。", "script": ["演讲者: 既然这个调研样本太小，我们就不能据此得出普遍结论，还需要补充更多数据。"], "speaker_notes": "Nghe phân tích học thuật với 样本 (mẫu khảo sát), 普遍结论 (kết luận phổ quát)."},
        speaking={"topic": "Trình bày quan điểm về tin tức trên mạng xã hội", "prompts": ["如何客观评价网络热点？", "你认为媒体素养重要吗？"], "sample_dialogue": ["A: 面对争议新闻你怎么做？", "B: 既然观点各异，我就先查权威数据再判断。"], "tips": "Kết hợp 客观, 趋势 và 既然…就… để tăng sắc thái HSK 5."},
        writing={"prompt": "Viết đoạn bình luận 120 chữ Hán về thói quen đọc tin tức có chọn lọc.", "instructions": "Dùng 既然…就… và ít nhất 2 từ vựng học thuật.", "sample_answer": "随着自媒体迅速发展，信息传播速度前所未有。既然我们无法阻止虚假信息出现，就必须提高自身的辨别能力，以客观理性的态度看待每一则报道。", "rubric": ["Lập luận sắc bén", "Dùng đúng 既然…就…", "Văn phong báo chí chuẩn"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn liên từ phù hợp cho tiền đề đã xác thực: ___你已经答应了，就应该按时完成。", "payload": {"options": ["既然", "如果", "即使", "除非"]}, "correct_answer": {"value": "既然"}, "explanation": "'你已经答应了' là sự thật đã xảy ra nên dùng 既然…就…"},
            {"exercise_type": "vocabulary_practice", "prompt": "Từ nào có nghĩa là 'khách quan'?", "payload": {"options": ["客观", "主观", "趋势", "现象"]}, "correct_answer": {"value": "客观"}, "explanation": "客观 (kèguān) = khách quan; đối nghĩa là 主观 (chủ quan)."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: 既然 được dùng cho giả thiết chưa xảy ra trong tương lai.", "payload": {"statement": "既然 dùng cho giả thiết chưa xảy ra"}, "correct_answer": {"value": "false"}, "explanation": "Sai — 既然 chỉ dùng cho sự thật/tiền đề đã được xác lập; giả thiết dùng 如果."},
        ],
        final_assessment=[
            {"exercise_type": "reading_comprehension", "prompt": "[Final HSK 5] Theo đoạn đọc, độc giả nên làm gì khi tin tức khó phân biệt thật giả?", "payload": {"options": ["Chia sẻ ngay", "Kiểm chứng từ nhiều nguồn (多方核实来源)", "Không đọc tin nữa", "Chỉ tin tiêu đề"]}, "correct_answer": {"value": "Kiểm chứng từ nhiều nguồn (多方核实来源)"}, "explanation": "Đoạn văn nêu rõ: '读者就应当多方核实来源，避免盲目轻信。'"},
        ],
    ),
    _pack(
        slug="zh-hsk6-academic-rhetoric",
        lang="zh",
        level="HSK 6",
        title="Tiếng Trung HSK 6 (HSK 2.0): Văn phong Học thuật & Tổng hợp",
        desc="Đạt trình độ cao cấp HSK 6 với cấu trúc 宁可…也不…, văn viết trang trọng và kỹ năng tóm tắt.",
        hours=36,
        prereq="Hoàn thành HSK 5 (HSK 2.0).",
        goals=["Làm chủ cấu trúc lựa chọn 宁可…也不… và 尚且…何况…", "Tóm tắt văn bản dài chính xác sắc thái"],
        mod_title="Chương 1: Diễn ngôn Cao cấp & Thành ngữ HSK 6",
        unit_title="Unit 1.1: 宁可…也不… & Văn viết trang trọng",
        lesson_slug="zh-hsk6-ningke-formal",
        lesson_title="Cấu trúc 宁可…也不… và từ vựng học thuật bậc HSK 6",
        objective="Diễn đạt lập trường kiên định và phân biệt sắc thái tinh tế trong văn viết HSK 6.",
        vocab=[
            {"word": "宁可", "reading": "nìngkě", "pos": "conjunction", "meaning": "thà… chứ không…", "example": "我们宁可慢一点，也不愿牺牲质量。", "example_vi": "Chúng tôi thà chậm một chút chứ không đánh đổi chất lượng."},
            {"word": "相辅相成", "reading": "xiāngfǔ-xiāngchéng", "pos": "idiom", "meaning": "bổ trợ lẫn nhau", "example": "理论与实践相辅相成。", "example_vi": "Lý thuyết và thực tiễn bổ trợ lẫn nhau."},
            {"word": "迥然不同", "reading": "jiǒngrán-bùtóng", "pos": "idiom", "meaning": "khác biệt hoàn toàn", "example": "两种方案的思路迥然不同。", "example_vi": "Tư duy của hai phương án khác biệt hoàn toàn."},
        ],
        grammar=[
            {
                "title": "宁可 A，也不 B (Thà chấp nhận A còn hơn B)",
                "formula": "Chủ ngữ + 宁可 + Lựa chọn chấp nhận，也不 + Lựa chọn từ chối",
                "usage": "Thể hiện thái độ quyết đoán sau khi cân nhắc thiệt hơn trong văn viết và tranh luận cao cấp.",
                "examples": ["她宁可从头重做，也不提交有漏洞的报告。"],
                "common_mistakes": ["Đừng đảo ngược vị trí vế chấp nhận và vế từ chối."],
            }
        ],
        reading={"passage": "在学术研究中，严谨与创新相辅相成。真正成熟的学者宁可花数年验证一项假设，也不急于发表未经充分检验的结论。", "translation_hint": "Trong nghiên cứu học thuật, sự chặt chẽ và đổi mới bổ trợ lẫn nhau; học giả chín chắn thà mất nhiều năm kiểm chứng giả thuyết chứ không vội công bố kết luận thiếu kiểm định."},
        listening={"audio_text": "这两种教学理念看似迥然不同，实则相辅相成，关键在于如何因材施教。", "script": ["教授: 这两种教学理念看似迥然不同，实则相辅相成，关键在于如何因材施教。"], "speaker_notes": "Chú ý hai thành ngữ 迥然不同 và 相辅相成."},
        speaking={"topic": "Tranh luận: Tốc độ hay Chất lượng trong giáo dục?", "prompts": ["为什么说理论与实践相辅相成？", "面对压力时如何守住质量底线？"], "sample_dialogue": ["A: 课程上线时间很紧怎么办？", "B: 我们宁可缩小首期范围，也不上线低质量内容。"], "tips": "Sử dụng thành ngữ 4 chữ đúng ngữ cảnh, tránh lạm dụng."},
        writing={"prompt": "Viết đoạn tóm tắt và bình luận (~150 chữ Hán) về mối quan hệ giữa chất lượng và tốc độ.", "instructions": "Dùng 宁可…也不… và 1 thành ngữ HSK 6.", "sample_answer": "在产品研发中，质量与口碑相辅相成。优秀的团队宁可推迟发布以完善细节，也不愿因仓促上线而损害用户信任。", "rubric": ["Diễn đạt súc tích, chuẩn văn viết", "Dùng chính xác thành ngữ và cấu trúc 宁可…也不…"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Thành ngữ nào có nghĩa là 'bổ trợ lẫn nhau, cùng làm nên thành công'?", "payload": {"options": ["相辅相成", "迥然不同", "半途而废", "画蛇添足"]}, "correct_answer": {"value": "相辅相成"}, "explanation": "相辅相成 (xiāngfǔ-xiāngchéng) = bổ trợ lẫn nhau."},
            {"exercise_type": "fill_blank", "prompt": "Hoàn thành câu: 我们___多花时间验证，也不发布错误数据。", "payload": {"hint": "nìngkě (thà)"}, "correct_answer": {"value": "宁可"}, "explanation": "Cấu trúc chuẩn: 宁可…也不…"},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: '迥然不同' diễn tả hai sự vật rất giống nhau.", "payload": {"statement": "迥然不同 nghĩa là rất giống nhau"}, "correct_answer": {"value": "false"}, "explanation": "Sai — 迥然不同 nghĩa là khác biệt hoàn toàn."},
        ],
        final_assessment=[
            {"exercise_type": "reading_comprehension", "prompt": "[Final HSK 6] Theo đoạn văn, học giả chín chắn lựa chọn điều gì?", "payload": {"options": ["Công bố càng nhanh càng tốt", "Thà dành nhiều năm kiểm chứng còn hơn vội công bố kết luận chưa kiểm định", "Chỉ làm lý thuyết không cần thực nghiệm", "Bỏ qua giả thuyết khó"]}, "correct_answer": {"value": "Thà dành nhiều năm kiểm chứng còn hơn vội công bố kết luận chưa kiểm định"}, "explanation": "Đoạn văn viết: '宁可花数年验证一项假设，也不急于发表未经充分检验的结论。'"},
        ],
    ),

    # ── JAPANESE JLPT (N4 -> N1) ──────────────────────────────────────────────
    _pack(
        slug="ja-n4-te-form-daily",
        lang="ja",
        level="N4",
        title="Tiếng Nhật JLPT N4: Thể て, Khả năng & Xin phép",
        desc="Phát triển giao tiếp JLPT N4 với thể て (～てもいいです / ～てはいけません) và thể khả năng.",
        hours=22,
        prereq="Hoàn thành JLPT N5.",
        goals=["Xin phép và nêu quy định bằng ～てもいい / ～てはいけません", "Diễn đạt khả năng bằng ことができます"],
        mod_title="Chương 1: Quy định & Năng lực cá nhân (JLPT N4)",
        unit_title="Unit 1.1: Thể て trong giao tiếp hằng ngày",
        lesson_slug="ja-n4-te-mo-ii-koto",
        lesson_title="Xin phép ～てもいいですか và diễn đạt khả năng ことができます",
        objective="Đặt câu xin phép lịch sự, nêu điều cấm và nói những việc bản thân có thể làm.",
        vocab=[
            {"word": "しゃしんをとる", "reading": "shashin o toru", "pos": "verb phrase", "meaning": "chụp ảnh", "example": "ここでしゃしんをとってもいいですか。", "example_vi": "Tôi chụp ảnh ở đây được không?"},
            {"word": "ひく", "reading": "hiku", "pos": "verb", "meaning": "chơi (nhạc cụ dây/piano)", "example": "ピアノをひくことができます。", "example_vi": "Tôi có thể chơi đàn piano."},
            {"word": "ちゅうい", "reading": "chuui", "pos": "noun", "meaning": "chú ý", "example": "ルールにちゅういしてください。", "example_vi": "Xin hãy chú ý quy định."},
        ],
        grammar=[
            {
                "title": "～てもいいです / ～てはいけません / V(る)ことができます",
                "formula": "V-て + もいいです (được phép) | V-て + はいけません (không được phép) | V-る + ことができます (có thể)",
                "usage": "Dùng trong giao tiếp lịch sự nơi công cộng và khi giới thiệu năng lực cá nhân.",
                "examples": ["ここにすわってもいいですか。", "としょかんでたべてはいけません。", "かんじをよむことができます。"],
                "common_mistakes": ["Trước ことができます phải dùng động từ thể từ điển (V-る), không dùng thể ます."],
            }
        ],
        reading={"passage": "このびじゅつかんでは、ろびーでしゃしんをとってもいいですが、てんじしつではとってはいけません。おんせいガイドをかりることができます。", "translation_hint": "Tại bảo tàng này, được chụp ảnh ở sảnh nhưng không được chụp trong phòng trưng bày; có thể mượn thiết bị hướng dẫn âm thanh."},
        listening={"audio_text": "すみません、ここででんわをかけてもいいですか。すみませんが、なかではかけてはいけません。そとでおねがいします。", "script": ["A: すみません、ここででんわをかけてもいいですか。", "B: すみませんが、なかではかけてはいけません。そとでおねがいします。"], "speaker_notes": "Chú ý cách từ chối lịch sự すみませんが…"},
        speaking={"topic": "Hỏi quy định khi vào thư viện hoặc bảo tàng", "prompts": ["ここでしゃしんをとってもいいですか。", "どんなことができますか。"], "sample_dialogue": ["A: ペンをかりてもいいですか。", "B: はい、どうぞ。"], "tips": "Luôn mở đầu bằng すみません khi xin phép người lạ."},
        writing={"prompt": "Viết 3 câu giới thiệu khả năng của bạn và 1 quy định ở lớp học.", "instructions": "Dùng ことができます và てはいけません.", "sample_answer": "わたしはにほんごをすこしはなすことができます。クラスではけいたいをつかってはいけません。", "rubric": ["Chia đúng thể từ điển trước ことができます", "Chia đúng thể て"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn mẫu câu đúng nghĩa 'Tôi có thể đọc chữ Kanji':", "payload": {"options": ["かんじをよみますことができます。", "かんじをよむことができます。", "かんじをよんでことができます。", "かんじをよみことができます。"]}, "correct_answer": {"value": "かんじをよむことができます。"}, "explanation": "Trước ことができます luôn dùng thể từ điển (よむ)."},
            {"exercise_type": "fill_blank", "prompt": "Hoàn thành câu xin phép: ここにすわって___いいですか。", "payload": {"hint": "mo"}, "correct_answer": {"value": "も"}, "explanation": "Mẫu câu xin phép: V-てもいいですか."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: 'ここでたべてはいけません' nghĩa là 'Không được ăn ở đây'.", "payload": {"statement": "ここでたべてはいけません"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — V-てはいけません biểu thị sự cấm đoán."},
        ],
        final_assessment=[
            {"exercise_type": "reading_comprehension", "prompt": "[Final JLPT N4] Trong đoạn văn bảo tàng, du khách ĐƯỢC chụp ảnh ở đâu?", "payload": {"options": ["Ở phòng trưng bày", "Ở sảnh (ろびー)", "Ở mọi nơi", "Không nơi nào"]}, "correct_answer": {"value": "Ở sảnh (ろびー)"}, "explanation": "Đoạn văn nêu: 'ろびーでしゃしんをとってもいいです'."},
        ],
    ),
    _pack(
        slug="ja-n3-passive-habits",
        lang="ja",
        level="N3",
        title="Tiếng Nhật JLPT N3: Bị động & Thói quen ようにする",
        desc="Ngữ pháp trung cấp JLPT N3 diễn tả nỗ lực tạo thói quen, bị động và nêu lý do tự nhiên.",
        hours=28,
        prereq="Hoàn thành JLPT N4.",
        goals=["Diễn tả nỗ lực duy trì thói quen với ようにする", "Hiểu và dùng thể bị động (受身形) trong đời sống"],
        mod_title="Chương 1: Lối sống & Giao tiếp Trung cấp N3",
        unit_title="Unit 1.1: ようにする & Thể bị động",
        lesson_slug="ja-n3-younisuru-ukemi",
        lesson_title="Rèn thói quen ～ようにする và Thể bị động (受身形)",
        objective="Nói về thói quen lành mạnh đang cố gắng duy trì và diễn đạt trải nghiệm bị động.",
        vocab=[
            {"word": "しゅうかん", "reading": "shuukan", "pos": "noun", "meaning": "thói quen", "example": "毎日歩くしゅうかんをつけています。", "example_vi": "Tôi đang tạo thói quen đi bộ mỗi ngày."},
            {"word": "ほめる", "reading": "homeru", "pos": "verb", "meaning": "khen ngợi", "example": "先生にほめられました。", "example_vi": "Tôi được thầy cô khen ngợi."},
            {"word": "けんこう", "reading": "kenkou", "pos": "noun", "meaning": "sức khỏe", "example": "けんこうのために野菜を食べます。", "example_vi": "Tôi ăn rau vì sức khỏe."},
        ],
        grammar=[
            {
                "title": "V(る/ない) + ようにする (Cố gắng làm / không làm)",
                "formula": "V-る / V-ない + ようにしています",
                "usage": "Diễn tả ý thức nỗ lực duy trì một thói quen đều đặn.",
                "examples": ["毎日30分日本語を聞くようにしています。", "夜おそく食べないようにしています。"],
                "common_mistakes": ["Phân biệt với ようになる (biến đổi trạng thái/khả năng tự nhiên)."],
            }
        ],
        reading={"passage": "最近、けんこうのために毎日一駅分歩くようにしています。最初は大変でしたが、一か月続けて体が軽くなりました。", "translation_hint": "Gần đây vì sức khỏe tôi cố gắng đi bộ một ga mỗi ngày; ban đầu vất vả nhưng duy trì 1 tháng thấy người nhẹ nhàng hơn."},
        listening={"audio_text": "日本語が上手になりましたね。ありがとうございます。毎日ニュースを聞くようにしています。", "script": ["A: 日本語が上手になりましたね。", "B: ありがとうございます。毎日ニュースを聞くようにしています。"], "speaker_notes": "Chú ý sự khác nhau giữa 上手になりました (biến đổi) và 聞くようにしています (nỗ lực duy trì)."},
        speaking={"topic": "Chia sẻ thói quen học tập hoặc giữ gìn sức khỏe", "prompts": ["日本語の勉強で毎日していることは？", "けんこうのために気をつけていることは？"], "sample_dialogue": ["A: 毎日何を心がけていますか。", "B: 寝る前に単語を10個復習するようにしています。"], "tips": "Dùng ようにしています khi nói về thói quen đang duy trì hiện tại."},
        writing={"prompt": "Viết 3–4 câu về thói quen học tiếng Nhật bạn đang duy trì.", "instructions": "Dùng cả V-るようにしています và V-ないようにしています.", "sample_answer": "毎日少しでも日本語のニュースを読むようにしています。また、分からない言葉をそのままにしないようにしています。", "rubric": ["Đúng thể từ điển / thể ない trước ようにする", "Mạch lạc, tự nhiên"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn dạng đúng: けんこうのために、甘いものを食べ___ようにしています。", "payload": {"options": ["ない", "なく", "ません", "なかった"]}, "correct_answer": {"value": "ない"}, "explanation": "Trước ようにする dùng thể ngắn khẳng định (V-る) hoặc phủ định (V-ない)."},
            {"exercise_type": "grammar_practice", "prompt": "Câu bị động đúng nghĩa 'Tôi được thầy khen': 先生に___。", "payload": {"options": ["ほめました", "ほめられました", "ほめさせました", "ほめるでした"]}, "correct_answer": {"value": "ほめられました"}, "explanation": "Động từ nhóm II ほめる chuyển sang bị động là ほめられる → ほめられました."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: 'ようにしています' diễn tả thói quen người nói chủ động cố gắng duy trì.", "payload": {"statement": "ようにしています = chủ động cố gắng duy trì"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — ようにする gắn với ý chí chủ động của người nói."},
        ],
        final_assessment=[
            {"exercise_type": "multiple_choice", "prompt": "[Final JLPT N3] Chọn câu đúng nghĩa 'Tôi cố gắng ngủ sớm mỗi tối':", "payload": {"options": ["毎晩早く寝るようにしています。", "毎晩早く寝てようにしています。", "毎晩早く寝ますようにしています。", "毎晩早く寝られるようにしています。"]}, "correct_answer": {"value": "毎晩早く寝るようにしています。"}, "explanation": "V-る (寝る) + ようにしています."},
        ],
    ),
    _pack(
        slug="ja-n2-keigo-business",
        lang="ja",
        level="N2",
        title="Tiếng Nhật JLPT N2: Kính ngữ Công sở & Ngữ pháp Văn viết",
        desc="Sử dụng thành thạo Tôn kính ngữ / Khiêm nhường ngữ và mẫu câu N2 ～にあたって trong công việc.",
        hours=32,
        prereq="Hoàn thành JLPT N3.",
        goals=["Phân biệt 尊敬語 (Tôn kính ngữ) và 謙譲語 (Khiêm nhường ngữ)", "Dùng đúng mẫu câu trang trọng ～にあたって"],
        mod_title="Chương 1: Giao tiếp Doanh nghiệp & Báo cáo N2",
        unit_title="Unit 1.1: Kính ngữ & ～にあたって",
        lesson_slug="ja-n2-keigo-niatatte",
        lesson_title="Kính ngữ công sở (いらっしゃる / 伺う) & Mẫu câu ～にあたって",
        objective="Dùng đúng kính ngữ khi tiếp khách và viết thông báo trang trọng bằng ～にあたって.",
        vocab=[
            {"word": "うかがう", "reading": "ukagau", "pos": "verb (humble)", "meaning": "hỏi / đến thăm (khiêm nhường)", "example": "明日、御社へうかがいます。", "example_vi": "Ngày mai tôi xin phép đến thăm quý công ty."},
            {"word": "いらっしゃる", "reading": "irassharu", "pos": "verb (respectful)", "meaning": "đi / đến / ở (tôn kính)", "example": "社長は会議室にいらっしゃいます。", "example_vi": "Giám đốc đang ở trong phòng họp."},
            {"word": "にあたって", "reading": "ni atatte", "pos": "grammar", "meaning": "nhân dịp / khi bắt đầu (sự kiện quan trọng)", "example": "新規事業の開始にあたってご挨拶申し上げます。", "example_vi": "Nhân dịp khởi động dự án mới, tôi xin gửi lời chào."},
        ],
        grammar=[
            {
                "title": "Phân biệt 尊敬語 và 謙譲語 + ～にあたって",
                "formula": "Danh từ / V-る + にあたって (khi tiến hành việc trọng đại)",
                "usage": "Dùng 尊敬語 nâng hành động đối phương, 謙譲語 hạ hành động bản thân/công ty mình.",
                "examples": ["資料をご覧になりましたか。", "私からご説明いたします。", "開会にあたって一言申し上げます。"],
                "common_mistakes": ["Không dùng 尊敬語 cho hành động của chính mình (Sai: 私がいらっしゃいます)."],
            }
        ],
        reading={"passage": "新サービスの公開にあたって、関係者の皆様に心より御礼申し上げます。ご質問がございましたら、担当窓口までお申し付けください。", "translation_hint": "Nhân dịp ra mắt dịch vụ mới, chúng tôi xin chân thành cảm ơn các bên liên quan; nếu có câu hỏi xin vui lòng liên hệ bộ phận phụ trách."},
        listening={"audio_text": "恐れ入りますが、山田様はいらっしゃいますでしょうか。ただいま席を外しておりますので、戻り次第ご連絡いたします。", "script": ["A: 恐れ入りますが、山田様はいらっしゃいますでしょうか。", "B: ただいま席を外しておりますので、戻り次第ご連絡いたします。"], "speaker_notes": "Mẫu câu chuẩn khi nghe điện thoại công sở tại Nhật."},
        speaking={"topic": "Đón tiếp khách hàng và hẹn lịch họp", "prompts": ["来週お時間をいただけますか。", "資料をご確認いただけますか。"], "sample_dialogue": ["A: 明日10時にうかがってもよろしいでしょうか。", "B: はい、お待ちしております。"], "tips": "Hạ giọng nhẹ cuối câu kính ngữ để tạo cảm giác điềm tĩnh, chuyên nghiệp."},
        writing={"prompt": "Viết đoạn mở đầu email thông báo khởi động dự án mới (3–4 câu).", "instructions": "Sử dụng ～にあたって và kính ngữ いたします/申し上げます.", "sample_answer": "平素は大変お世話になっております。新プロジェクトの開始にあたって、今後の予定をご連絡いたします。", "rubric": ["Đúng phân biệt tôn kính/khiêm nhường", "Dùng ～にあたって đúng ngữ cảnh trang trọng"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Khi nói 'Tôi sẽ đến thăm công ty anh vào ngày mai', chọn động từ khiêm nhường đúng:", "payload": {"options": ["いらっしゃいます", "うかがいます", "おっしゃいます", "ご覧になります"]}, "correct_answer": {"value": "うかがいます"}, "explanation": "うかがう là khiêm nhường ngữ của 行く/訪問する dùng cho hành động của bản thân."},
            {"exercise_type": "grammar_practice", "prompt": "Chọn mẫu câu trang trọng N2: 新しい店舗を開く___、多くの準備をした。", "payload": {"options": ["にあたって", "おかげで", "せいで", "ばかりに"]}, "correct_answer": {"value": "にあたって"}, "explanation": "～にあたって dùng trước một sự kiện/khởi đầu quan trọng."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: Có thể dùng 'いらっしゃいます' cho hành động của chính bản thân mình.", "payload": {"statement": "私がいらっしゃいます"}, "correct_answer": {"value": "false"}, "explanation": "Sai — いらっしゃる là tôn kính ngữ chỉ dùng cho đối phương/cấp trên."},
        ],
        final_assessment=[
            {"exercise_type": "multiple_choice", "prompt": "[Final JLPT N2] Câu nào chuẩn kính ngữ khi hỏi Giám đốc đã xem tài liệu chưa?", "payload": {"options": ["社長、資料をご覧になりましたか。", "社長、資料を拝見しましたか。", "社長、資料をうかがいましたか。", "社長、資料をいたしましたが。"]}, "correct_answer": {"value": "社長、資料をご覧になりましたか。"}, "explanation": "ご覧になる là tôn kính ngữ của 見る."},
        ],
    ),
    _pack(
        slug="ja-n1-academic-discourse",
        lang="ja",
        level="N1",
        title="Tiếng Nhật JLPT N1: Diễn ngôn Học thuật & Cấu trúc N1",
        desc="Đọc hiểu và lập luận trình độ cao nhất JLPT N1 với ～にほかならない và ～ざるを得ない.",
        hours=38,
        prereq="Hoàn thành JLPT N2.",
        goals=["Vận dụng ～にほかならない khẳng định bản chất nguyên nhân", "Diễn đạt sự bất khả kháng trang trọng bằng ～ざるを得ない"],
        mod_title="Chương 1: Phân tích Học thuật & Phản biện N1",
        unit_title="Unit 1.1: ～にほかならない & ～ざるを得ない",
        lesson_slug="ja-n1-nihokanaranai-zaruwoenai",
        lesson_title="Khẳng định bản chất ～にほかならない & Bất khả kháng ～ざるを得ない",
        objective="Đọc hiểu bài bình luận chuyên sâu và viết câu khẳng định/phân tích mang sắc thái học thuật N1.",
        vocab=[
            {"word": "にほかならない", "reading": "ni hoka naranai", "pos": "grammar", "meaning": "chính là / không gì khác ngoài", "example": "成功の要因は継続的な努力にほかならない。", "example_vi": "Yếu tố thành công không gì khác ngoài nỗ lực bền bỉ."},
            {"word": "ざるを得ない", "reading": "zaru o enai", "pos": "grammar", "meaning": "đành phải / không thể không", "example": "予算不足のため、計画を見直さざるを得ない。", "example_vi": "Vì thiếu ngân sách nên đành phải xem xét lại kế hoạch."},
            {"word": "不可欠", "reading": "fukaketsu", "pos": "na-adj", "meaning": "không thể thiếu", "example": "多角的な視点が不可欠である。", "example_vi": "Góc nhìn đa chiều là không thể thiếu."},
        ],
        grammar=[
            {
                "title": "～ざるを得ない (Đành phải — văn phong trang trọng)",
                "formula": "V-ない (bỏ ない) + ざるを得ない (chú ý: する → せざるを得ない)",
                "usage": "Dùng trong báo cáo, nghị luận khi buộc phải làm điều gì dù không mong muốn.",
                "examples": ["中止せざるを得ない状況になった。", "現状を認めざるを得ない。"],
                "common_mistakes": ["Chú ý biến đổi đặc biệt của する: せざるを得ない (không phải しざるを得ない)."],
            }
        ],
        reading={"passage": "近年の語学教育の変化は、学習者の自律性を重視する潮流の表れにほかならない。教育機関も従来の画一的な指導法を見直さざるを得なくなっている。", "translation_hint": "Sự thay đổi trong giáo dục ngoại ngữ gần đây chính là biểu hiện của xu thế đề cao tính tự chủ người học; các cơ sở giáo dục buộc phải xem lại phương pháp rập khuôn cũ."},
        listening={"audio_text": "データの信頼性が確保できない以上、今回の仮説は撤回せざるを得ません。", "script": ["研究者: データの信頼性が確保できない以上、今回の仮説は撤回せざるを得ません。"], "speaker_notes": "Chú ý kết hợp ～以上 (một khi đã) và 撤回せざるを得ません (đành phải rút lại)."},
        speaking={"topic": "Trình bày quan điểm về đổi mới giáo dục đại học", "prompts": ["AI時代の教育において何が不可欠ですか。", "従来の制度を見直さざるを得ない理由は何ですか。"], "sample_dialogue": ["A: 改革の本質は何でしょうか。", "B: 学習者中心の設計への転換にほかなりません。"], "tips": "Giữ nhịp chậm, ngắt rõ trước にほかならない để tạo trọng lượng lập luận."},
        writing={"prompt": "Viết đoạn nghị luận ngắn (100–120 chữ Nhật) về lý do cần cải tiến phương pháp tự học.", "instructions": "Sử dụng cả ～にほかならない và ～ざるを得ない.", "sample_answer": "語学習得の停滞は、実践機会の不足にほかならない。したがって、学習環境を根本から再設計せざるを得ない。", "rubric": ["Chia chính xác せざるを得ない", "Văn phong văn viết nhất quán である/だ"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn cách chia đúng của する với ～ざるを得ない:", "payload": {"options": ["しざるを得ない", "せざるを得ない", "するざるを得ない", "すざるを得ない"]}, "correct_answer": {"value": "せざるを得ない"}, "explanation": "Động từ する có dạng bất quy tắc đặc biệt: せざるを得ない."},
            {"exercise_type": "grammar_practice", "prompt": "Chọn mẫu N1 nghĩa 'chính là / không gì khác ngoài': この結果はチーム全体の努力___。", "payload": {"options": ["にほかならない", "ざるを得ない", "どころではない", "わけにはいかない"]}, "correct_answer": {"value": "にほかならない"}, "explanation": "～にほかならない dùng để nhấn mạnh nguyên nhân/bản chất cốt lõi."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: '見直さざるを得ない' mang nghĩa 'buộc phải xem xét lại dù không muốn'.", "payload": {"statement": "見直さざるを得ない"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — V(bỏ ない) + ざるを得ない diễn tả sự bất khả kháng."},
        ],
        final_assessment=[
            {"exercise_type": "reading_comprehension", "prompt": "[Final JLPT N1] Theo đoạn đọc, các cơ sở giáo dục buộc phải làm gì?", "payload": {"options": ["Giữ nguyên cách dạy cũ", "Xem xét lại phương pháp giảng dạy rập khuôn cũ", "Ngừng dạy ngoại ngữ", "Tăng học phí"]}, "correct_answer": {"value": "Xem xét lại phương pháp giảng dạy rập khuôn cũ"}, "explanation": "Đoạn văn nêu: '従来の画一的な指導法を見直さざるを得なくなっている。'"},
        ],
    ),

    # ── KOREAN TOPIK (Levels 2 -> 6) ──────────────────────────────────────────
    _pack(
        slug="ko-topik2-past-reasons",
        lang="ko",
        level="TOPIK 2",
        title="Tiếng Hàn TOPIK I – Level 2: Thì Quá khứ & Nguyên nhân -(으)니까",
        desc="Mở rộng giao tiếp TOPIK I Cấp 2 với thì quá khứ -았/었어요 và cấu trúc nguyên nhân đề nghị -(으)니까.",
        hours=20,
        prereq="Hoàn thành TOPIK I – Level 1.",
        goals=["Chia thành thạo thì quá khứ -았/었어요", "Phân biệt -아/어서 và -(으)니까 khi đưa ra lời khuyên/đề nghị"],
        mod_title="Chương 1: Kể chuyện Quá khứ & Đưa lời đề nghị",
        unit_title="Unit 1.1: Quá khứ -았/었어요 & -(으)니까",
        lesson_slug="ko-topik2-past-nikka",
        lesson_title="Thì quá khứ -았/었어요 và cấu trúc lý do -(으)니까",
        objective="Kể lại hoạt động cuối tuần và đưa lời đề nghị dựa trên lý do bằng -(으)니까.",
        vocab=[
            {"word": "주말", "reading": "jumal", "pos": "noun", "meaning": "cuối tuần", "example": "주말에 친구를 만났어요.", "example_vi": "Cuối tuần tôi đã gặp bạn."},
            {"word": "날씨", "reading": "nalssi", "pos": "noun", "meaning": "thời tiết", "example": "날씨가 추우니까 코트를 입으세요.", "example_vi": "Vì trời lạnh nên hãy mặc áo khoác nhé."},
            {"word": "준비하다", "reading": "junbihada", "pos": "verb", "meaning": "chuẩn bị", "example": "시험을 열심히 준비했어요.", "example_vi": "Tôi đã chuẩn bị kỹ cho kỳ thi."},
        ],
        grammar=[
            {
                "title": "-(으)니까 (Vì… nên hãy… / cùng…)",
                "formula": "Có patchim + 으니까 | Không patchim + 니까 (kết hợp được với câu mệnh lệnh -(으)세요 / rủ rê -(으)ㅂ시다)",
                "usage": "Khi vế sau là lời khuyên, mệnh lệnh hoặc rủ rê, BẮT BUỘC dùng -(으)니까 (không dùng -아/어서).",
                "examples": ["비가 오니까 우산을 가져가세요.", "시간이 없으니까 빨리 갑시다."],
                "common_mistakes": ["Sai: 비가 와서 우산을 가져가세요 → Đúng: 비가 오니까 우산을 가져가세요."],
            }
        ],
        reading={"passage": "어제 날씨가 아주 좋았어요. 그래서 친구하고 공원에서 산책했어요. 내일은 비가 오니까 집에서 한국어를 공부할 거예요.", "translation_hint": "Hôm qua thời tiết rất đẹp nên tôi đi dạo công viên với bạn; ngày mai trời mưa nên tôi sẽ học tiếng Hàn ở nhà."},
        listening={"audio_text": "민수 씨, 주말에 뭐 했어요? 가족하고 부산에 갔어요. 바다가 예쁘니까 다음에 같이 가요!", "script": ["A: 민수 씨, 주말에 뭐 했어요?", "B: 가족하고 부산에 갔어요. 바다가 예쁘니까 다음에 같이 가요!"], "speaker_notes": "Chú ý nối âm ở 갔어요 và câu rủ rê với -(으)니까."},
        speaking={"topic": "Kể chuyện cuối tuần và rủ bạn đi chơi", "prompts": ["주말에 무엇을 했어요?", "오늘 날씨가 어때요?"], "sample_dialogue": ["A: 지금 배고프니까 점심 먹을까요?", "B: 좋아요! 비빔밥 먹어요."], "tips": "Luyện phân biệt rõ khi nào dùng -아/어서 vs -(으)니까."},
        writing={"prompt": "Viết 3–4 câu kể việc hôm qua bạn làm và 1 lời khuyên cho bạn bè.", "instructions": "Dùng thì quá khứ -았/었어요 và -(으)니까.", "sample_answer": "어제 도서관에서 한국어 책을 읽었어요. 내일은 날씨가 추우니까 따뜻하게 입으세요.", "rubric": ["Chia đúng quá khứ", "Dùng -(으)니까 trước mệnh lệnh -(으)세요"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn liên từ đúng trước câu mệnh lệnh: 비가 오___ 우산을 쓰세요.", "payload": {"options": ["니까", "아서", "어서", "고서"]}, "correct_answer": {"value": "니까"}, "explanation": "Trước câu mệnh lệnh -(으)세요 phải dùng -(으)니까 (오 không patchim → 오니까)."},
            {"exercise_type": "fill_blank", "prompt": "Chia thì quá khứ lịch sự của 먹다 (ăn): 어제 김치를 ___.", "payload": {"hint": "먹 + 었어요"}, "correct_answer": {"value": "먹었어요"}, "explanation": "Nguyên âm gốc ㅓ (không phải ㅏ/ㅗ) nên cộng -었어요 → 먹었어요."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: Có thể dùng '-아/어서' trước câu mệnh lệnh '-(으)세요'.", "payload": {"statement": "-아/어서 đi với mệnh lệnh -(으)세요"}, "correct_answer": {"value": "false"}, "explanation": "Sai — trước mệnh lệnh/rủ rê phải dùng -(으)니까."},
        ],
        final_assessment=[
            {"exercise_type": "multiple_choice", "prompt": "[Final TOPIK 2] Chọn câu đúng hoàn toàn:", "payload": {"options": ["시간이 없으니까 택시를 탑시다.", "시간이 없어서 택시를 탑시다.", "어제 친구를 만나요.", "날씨가 춥아서 코트를 입으세요."]}, "correct_answer": {"value": "시간이 없으니까 택시를 탑시다."}, "explanation": "없 (có patchim) + 으니까 + câu rủ rê -(으)ㅂ시다 hoàn toàn chính xác."},
        ],
    ),
    _pack(
        slug="ko-topik3-indirect-speech",
        lang="ko",
        level="TOPIK 3",
        title="Tiếng Hàn TOPIK II – Level 3: Câu Gián tiếp & Điều kiện",
        desc="Bước vào trình độ trung cấp TOPIK II với câu gián tiếp -다고 하다 và cấu trúc giả định -(으)면.",
        hours=26,
        prereq="Hoàn thành TOPIK I – Level 2.",
        goals=["Truyền đạt lại lời người khác bằng câu trần thuật gián tiếp -(느)ㄴ다고 하다", "Sử dụng cấu trúc kinh nghiệm -(으)ㄴ 적이 있다"],
        mod_title="Chương 1: Truyền đạt Thông tin & Trải nghiệm Xã hội",
        unit_title="Unit 1.1: Câu gián tiếp -다고 하다",
        lesson_slug="ko-topik3-indirect-dago",
        lesson_title="Câu tường thuật gián tiếp -ㄴ/는다고 하다 (động từ & tính từ)",
        objective="Phân biệt cách chia động từ và tính từ trong câu tường thuật gián tiếp tiếng Hàn.",
        vocab=[
            {"word": "전하다", "reading": "jeonhada", "pos": "verb", "meaning": "truyền đạt", "example": "회의가 연기되었다고 전해 주세요.", "example_vi": "Hãy truyền đạt giúp là cuộc họp đã hoãn."},
            {"word": "연기되다", "reading": "yeongidoeda", "pos": "verb", "meaning": "bị hoãn", "example": "행사가 다음 주로 연기되었어요.", "example_vi": "Sự kiện bị hoãn sang tuần sau."},
            {"word": "경험", "reading": "gyeongheom", "pos": "noun", "meaning": "kinh nghiệm", "example": "한국에서 일한 경험이 있어요.", "example_vi": "Tôi có kinh nghiệm làm việc ở Hàn Quốc."},
        ],
        grammar=[
            {
                "title": "Câu gián tiếp trần thuật (Hiện tại)",
                "formula": "Động từ: V-ㄴ/는다고 하다 | Tính từ: A-다고 하다 | Danh từ: N(이)라고 하다",
                "usage": "Tường thuật lại thông tin nghe được từ người khác hoặc tin tức.",
                "examples": ["친구가 내일 온다고 했어요.", "뉴스에서 내일 춥다고 했어요."],
                "common_mistakes": ["Không thêm -ㄴ/는 vào tính từ: Sai 춥는다고 해요 → Đúng 춥다고 해요."],
            }
        ],
        reading={"passage": "일기 예보에서 내일 오후부터 눈이 많이 온다고 했습니다. 길이 미끄러울 수 있으니까 외출할 때 조심해야 합니다.", "translation_hint": "Dự báo thời tiết nói từ chiều mai tuyết rơi nhiều; đường có thể trơn nên cần cẩn thận khi ra ngoài."},
        listening={"audio_text": "팀장님이 오후 회의는 3시에 시작한다고 하셨어요. 네, 알겠습니다. 자료를 미리 준비할게요.", "script": ["A: 팀장님이 오후 회의는 3시에 시작한다고 하셨어요.", "B: 네, 알겠습니다. 자료를 미리 준비할게요."], "speaker_notes": "Chú ý 시작하다 (động từ không patchim) → 시작한다고."},
        speaking={"topic": "Truyền đạt tin nhắn công việc hoặc thời tiết", "prompts": ["일기 예보에서 내일 날씨가 어떻다고 했어요?", "친구가 뭐라고 했어요?"], "sample_dialogue": ["A: 민지 씨가 오늘 못 온다고 했어요.", "B: 그래요? 무슨 일이 있대요?"], "tips": "Trong văn nói tự nhiên có thể rút gọn -ㄴ다고 해요 thành -ㄴ대요."},
        writing={"prompt": "Viết 3 câu tường thuật lại thông báo từ thầy cô hoặc đồng nghiệp.", "instructions": "Dùng 1 câu động từ -ㄴ/는다고 하다 và 1 câu tính từ -다고 하다.", "sample_answer": "선생님이 다음 주에 시험을 본다고 하셨어요. 그리고 이번 시험은 조금 어렵다고 하셨어요.", "rubric": ["Phân biệt đúng động từ vs tính từ", "Kính ngữ 하셨어요 chuẩn"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn dạng gián tiếp đúng cho tính từ 춥다 (lạnh): 뉴스에서 내일 ___ 했어요.", "payload": {"options": ["춥는다고", "춥다고", "추운다고", "춥이라고"]}, "correct_answer": {"value": "춥다고"}, "explanation": "Tính từ cộng trực tiếp -다고 (không thêm -ㄴ/는)."},
            {"exercise_type": "fill_blank", "prompt": "Chia gián tiếp cho động từ 가다 (đi): 민수가 서울에 ___ 했어요.", "payload": {"hint": "간다고"}, "correct_answer": {"value": "간다고"}, "explanation": "Động từ không patchim 가 + ㄴ다고 → 간다고."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: Động từ có patchim như 먹다 chia gián tiếp hiện tại thành '먹는다고 하다'.", "payload": {"statement": "먹다 -> 먹는다고 하다"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — động từ có patchim cộng -는다고 하다."},
        ],
        final_assessment=[
            {"exercise_type": "reading_comprehension", "prompt": "[Final TOPIK 3] Theo bản tin dự báo thời tiết, từ chiều mai trời sẽ thế nào?", "payload": {"options": ["Nắng gắt", "Tuyết rơi nhiều (눈이 많이 온다)", "Gió bão", "Trời quang"]}, "correct_answer": {"value": "Tuyết rơi nhiều (눈이 많이 온다)"}, "explanation": "Đoạn văn nêu: '내일 오후부터 눈이 많이 온다고 했습니다.'"},
        ],
    ),
    _pack(
        slug="ko-topik4-cause-contrast",
        lang="ko",
        level="TOPIK 4",
        title="Tiếng Hàn TOPIK II – Level 4: Nguyên nhân Tiêu cực & Văn báo chí",
        desc="Phân tích vấn đề xã hội bậc TOPIK 4 với -(으)ㄴ/는 탓에 và -기 마련이다.",
        hours=30,
        prereq="Hoàn thành TOPIK II – Level 3.",
        goals=["Phân biệt -덕분에 (nhờ vào tích cực) và -탓에 (do lỗi/tiêu cực)", "Viết đoạn phân tích nguyên nhân chuẩn bài thi viết TOPIK II"],
        mod_title="Chương 1: Phân tích Nguyên nhân – Kết quả (TOPIK 4)",
        unit_title="Unit 1.1: 덕분에 vs 탓에",
        lesson_slug="ko-topik4-deokbune-tase",
        lesson_title="Phân biệt sắc thái -덕분에 (nhờ có) và -(으)ㄴ/는 탓에 (do bởi)",
        objective="Chọn đúng cấu trúc nguyên nhân tích cực/tiêu cực trong văn nói và viết báo cáo TOPIK 4.",
        vocab=[
            {"word": "덕분에", "reading": "deokbune", "pos": "noun phrase", "meaning": "nhờ có (kết quả tích cực)", "example": "선생님 덕분에 합격했어요.", "example_vi": "Nhờ có thầy cô mà tôi đã đỗ."},
            {"word": "탓에", "reading": "tase", "pos": "noun phrase", "meaning": "tại vì / do (kết quả tiêu cực)", "example": "교통 체증 탓에 회의에 늦었다.", "example_vi": "Do tắc đường nên tôi đã muộn họp."},
            {"word": "증가하다", "reading": "jeunggahada", "pos": "verb", "meaning": "gia tăng", "example": "온라인 학습자가 크게 증가했다.", "example_vi": "Số người học trực tuyến tăng mạnh."},
        ],
        grammar=[
            {
                "title": "N 덕분에 vs N / V-(으)ㄴ/는 탓에",
                "formula": "Nguyên nhân tốt + 덕분에 | Nguyên nhân xấu + 탓에",
                "usage": "Thể hiện rõ thái độ đánh giá của người viết trong bài nghị luận TOPIK II.",
                "examples": ["꾸준히 연습한 덕분에 실력이 늘었다.", "수면 부족 탓에 집중력이 떨어졌다."],
                "common_mistakes": ["Không dùng 덕분에 cho kết quả tiêu cực (trừ khi châm biếm)."],
            }
        ],
        reading={"passage": "최근 스마트폰 사용 시간이 지나치게 늘어난 탓에 청소년의 수면 부족 문제가 심각해지고 있다. 반면 디지털 학습 도구 덕분에 자기 주도 학습 기회는 확대되었다.", "translation_hint": "Do thời gian dùng điện thoại tăng quá mức, thiếu ngủ ở thanh thiếu niên nghiêm trọng hơn; ngược lại nhờ công cụ học số, cơ hội tự học mở rộng."},
        listening={"audio_text": "이번 프로젝트가 성공한 것은 팀원들이 끝까지 협력한 덕분입니다.", "script": ["발표자: 이번 프로젝트가 성공한 것은 팀원들이 끝까지 협력한 덕분입니다."], "speaker_notes": "Chú ý văn phong trang trọng -ㅂ니다 kết hợp -한 덕분입니다."},
        speaking={"topic": "Phân tích hai mặt của công nghệ trong học tập", "prompts": ["기술 덕분에 좋아진 점은 무엇입니까?", "스마트폰 과다 사용 탓에 생기는 문제는?"], "sample_dialogue": ["A: 온라인 강의의 장점은요?", "B: 시간 제약이 줄어든 덕분에 직장인도 공부할 수 있어요."], "tips": "Sử dụng cặp tương phản 반면 (ngược lại) để nâng điểm lập luận."},
        writing={"prompt": "Viết đoạn văn 100 chữ Hàn phân tích 1 mặt tích cực và 1 mặt tiêu cực của việc dùng điện thoại.", "instructions": "Dùng đúng cả 덕분에 và 탓에 theo đuôi văn viết -다.", "sample_answer": "스마트폰 덕분에 필요한 정보를 즉시 찾을 수 있다. 그러나 과도한 사용 탓에 집중력이 저하되는 문제도 발생한다.", "rubric": ["Đuôi văn viết -다 nhất quán", "Phân biệt chuẩn 덕분에 / 탓에"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn cấu trúc đúng cho kết quả TIÊU CỰC: 잠을 못 잔 ___ 머리가 아프다.", "payload": {"options": ["덕분에", "탓에", "위해서", "대신에"]}, "correct_answer": {"value": "탓에"}, "explanation": "Đau đầu là kết quả tiêu cực nên dùng -(으)ㄴ 탓에."},
            {"exercise_type": "vocabulary_practice", "prompt": "Từ nào nghĩa là 'gia tăng'?", "payload": {"options": ["증가하다", "감소하다", "유지하다", "포기하다"]}, "correct_answer": {"value": "증가하다"}, "explanation": "증가하다 = tăng lên; đối nghĩa là 감소하다 (giảm xuống)."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: '선생님 덕분에 합격했다' dùng đúng sắc thái tích cực.", "payload": {"statement": "선생님 덕분에 합격했다"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — thi đỗ là kết quả tích cực đi với 덕분에."},
        ],
        final_assessment=[
            {"exercise_type": "reading_comprehension", "prompt": "[Final TOPIK 4] Theo đoạn văn, đâu là nguyên nhân gây thiếu ngủ ở thanh thiếu niên?", "payload": {"options": ["Thiếu sách giáo khoa", "Thời gian dùng smartphone tăng quá mức", "Học trực tuyến ít", "Đi bộ quá nhiều"]}, "correct_answer": {"value": "Thời gian dùng smartphone tăng quá mức"}, "explanation": "Đoạn văn nêu: '스마트폰 사용 시간이 지나치게 늘어난 탓에 청소년의 수면 부족 문제가 심각해지고 있다.'"},
        ],
    ),
    _pack(
        slug="ko-topik5-academic-writing",
        lang="ko",
        level="TOPIK 5",
        title="Tiếng Hàn TOPIK II – Level 5: Nghị luận Học thuật & -(으)ㄴ/는 반면",
        desc="Rèn kỹ năng đọc báo cáo và viết bài nghị luận TOPIK 5 với -(으)ㄴ/는 반면 và -는 데에 있다.",
        hours=34,
        prereq="Hoàn thành TOPIK II – Level 4.",
        goals=["So sánh đối lập hai chiều bằng -(으)ㄴ/는 반면(에)", "Xác định mục đích/trọng tâm vấn đề bằng -는 데에 있다"],
        mod_title="Chương 1: Nghị luận Xã hội & Báo cáo Học thuật",
        unit_title="Unit 1.1: -(으)ㄴ/는 반면 & -는 데에 있다",
        lesson_slug="ko-topik5-banmyeon-de",
        lesson_title="Đối lập hai chiều -(으)ㄴ/는 반면 và Trọng tâm -는 데에 있다",
        objective="Viết câu nghị luận cân bằng hai mặt và chỉ ra bản chất mục tiêu của một chính sách.",
        vocab=[
            {"word": "반면", "reading": "banmyeon", "pos": "noun", "meaning": "mặt khác / ngược lại", "example": "도시 인구는 늘어난 반면 농촌 인구는 줄었다.", "example_vi": "Dân số đô thị tăng trong khi dân số nông thôn giảm."},
            {"word": "핵심", "reading": "haeksim", "pos": "noun", "meaning": "cốt lõi", "example": "교육 개혁의 핵심은 사고력 배양에 있다.", "example_vi": "Cốt lõi cải cách giáo dục nằm ở bồi dưỡng tư duy."},
            {"word": "배양하다", "reading": "baeyanghada", "pos": "verb", "meaning": "bồi dưỡng, nuôi dưỡng", "example": "비판적 사고력을 배양해야 한다.", "example_vi": "Cần bồi dưỡng tư duy phản biện."},
        ],
        grammar=[
            {
                "title": "-(으)ㄴ/는 반면(에) & -는 데에 있다",
                "formula": "Mệnh đề 1 + -(으)ㄴ/는 반면에 + Mệnh đề 2 | Chủ ngữ + -는 데에 있다",
                "usage": "Cấu trúc kinh điển trong câu viết 54 của kỳ thi TOPIK II.",
                "examples": ["AI는 업무 효율을 높이는 반면 일자리 변화를 촉발한다.", "이 제도의 의의는 기회의 평등을 보장하는 데에 있다."],
                "common_mistakes": ["Chú ý chia đúng định ngữ: động từ hiện tại -는, quá khứ/tính từ -(으)ㄴ."],
            }
        ],
        reading={"passage": "인공지능 기술은 단순 반복 업무를 자동화하는 반면에 인간의 창의적 판단력을 더욱 중요하게 만든다. 따라서 미래 교육의 핵심은 암기가 아니라 문제 해결 능력을 배양하는 데에 있다.", "translation_hint": "AI tự động hóa việc lặp lại nhưng mặt khác làm năng lực phán đoán sáng tạo quan trọng hơn; cốt lõi giáo dục tương lai nằm ở bồi dưỡng giải quyết vấn đề."},
        listening={"audio_text": "이번 정책의 본질은 단기적 성과가 아니라 지속 가능한 성장 기반을 마련하는 데에 있습니다.", "script": ["강연자: 이번 정책의 본질은 단기적 성과가 아니라 지속 가능한 성장 기반을 마련하는 데에 있습니다."], "speaker_notes": "Chú ý cấu trúc A가 아니라 B하는 데에 있습니다."},
        speaking={"topic": "Thuyết trình về giáo dục trong kỷ nguyên AI", "prompts": ["미래 교육의 핵심은 어디에 있다고 생각합니까?"], "sample_dialogue": ["A: 암기 위주 교육의 한계는 무엇입니까?", "B: 단기 점수에는 유리한 반면 창의적 응용력을 기르기 어렵습니다."], "tips": "Trình bày theo cấu trúc 3 phần: Thực trạng → Đối lập (반면) → Giải pháp (데에 있다)."},
        writing={"prompt": "Viết đoạn nghị luận 130 chữ Hàn về vai trò của tự học trong kỷ nguyên số.", "instructions": "Sử dụng -(으)ㄴ/는 반면 và -는 데에 있다.", "sample_answer": "디지털 환경은 방대한 지식을 손쉽게 제공하는 반면에 학습자의 산만함을 유발하기도 한다. 결국 성공적인 학습의 관건은 스스로 목표를 설정하고 점검하는 데에 있다.", "rubric": ["Chuẩn văn viết học thuật -다", "Đúng định ngữ trước 반면"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn cấu trúc chỉ trọng tâm/mục đích chuẩn TOPIK 5: 이 연구의 목적은 학습 격차를 줄이___.", "payload": {"options": ["는 데에 있다", "기 때문에", "고 나서", "려고 하면"]}, "correct_answer": {"value": "는 데에 있다"}, "explanation": "목적은 ~는 데에 있다 = Mục đích nằm ở việc..."},
            {"exercise_type": "fill_blank", "prompt": "Điền danh từ đối lập: 온라인 수업은 편리한 ___ 집중 관리가 어렵다.", "payload": {"hint": "banmyeon"}, "correct_answer": {"value": "반면"}, "explanation": "-(으)ㄴ/는 반면 nối hai vế tương phản rõ nét."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: '핵심' có nghĩa là 'cốt lõi, trọng tâm'.", "payload": {"statement": "핵심 = cốt lõi"}, "correct_answer": {"value": "true"}, "explanation": "Đúng — 핵심 (核心) nghĩa là cốt lõi."},
        ],
        final_assessment=[
            {"exercise_type": "reading_comprehension", "prompt": "[Final TOPIK 5] Theo đoạn văn, cốt lõi của giáo dục tương lai nằm ở đâu?", "payload": {"options": ["Học thuộc lòng nhiều hơn", "Bồi dưỡng năng lực giải quyết vấn đề", "Cấm dùng công nghệ", "Giảm giờ thực hành"]}, "correct_answer": {"value": "Bồi dưỡng năng lực giải quyết vấn đề"}, "explanation": "Đoạn văn nêu: '미래 교육의 핵심은 암기가 아니라 문제 해결 능력을 배양하는 데에 있다.'"},
        ],
    ),
    _pack(
        slug="ko-topik6-mastery-rhetoric",
        lang="ko",
        level="TOPIK 6",
        title="Tiếng Hàn TOPIK II – Level 6: Lập luận Chuyên sâu & Thành ngữ",
        desc="Đạt trình độ cao nhất TOPIK 6 với -기 마련이다, -(으)ㄹ 따름이다 và tư duy phản biện sắc sảo.",
        hours=38,
        prereq="Hoàn thành TOPIK II – Level 5.",
        goals=["Vận dụng -기 마련이다 diễn tả quy luật tất yếu", "Sử dụng -(으)ㄹ 따름이다 và từ Hán-Hàn cao cấp"],
        mod_title="Chương 1: Nghị luận Tinh thông (TOPIK 6)",
        unit_title="Unit 1.1: -기 마련이다 & -(으)ㄹ 따름이다",
        lesson_slug="ko-topik6-maryeon-ttareum",
        lesson_title="Quy luật tất yếu -기 마련이다 và Giới hạn -(으)ㄹ 따름이다",
        objective="Phân tích quy luật xã hội bằng -기 마련이다 và thể hiện thái độ khiêm tốn/khách quan bậc TOPIK 6.",
        vocab=[
            {"word": "마련이다", "reading": "maryeonida", "pos": "grammar", "meaning": "tất yếu / đương nhiên sẽ", "example": "기초가 부실하면 응용도 흔들리기 마련이다.", "example_vi": "Nền tảng yếu thì phần ứng dụng tất yếu sẽ lung lay."},
            {"word": "따름이다", "reading": "ttareumida", "pos": "grammar", "meaning": "chỉ là… mà thôi", "example": "저는 맡은 바 책임을 다했을 따름입니다.", "example_vi": "Tôi chỉ hoàn thành trách nhiệm được giao mà thôi."},
            {"word": "필연적", "reading": "piryeonjeok", "pos": "noun/adj", "meaning": "tất yếu", "example": "제도 개선은 필연적인 과제이다.", "example_vi": "Cải thiện thể chế là nhiệm vụ tất yếu."},
        ],
        grammar=[
            {
                "title": "V/A + -기 마련이다 & V + -(으)ㄹ 따름이다",
                "formula": "V/A-기 마련이다 (lẽ dĩ nhiên) | V-(으)ㄹ 따름이다 (chỉ làm/chỉ là)",
                "usage": "Thường gặp trong xã luận báo chí, diễn văn và bài luận điểm cao TOPIK 6.",
                "examples": ["지나친 경쟁은 부작용을 낳기 마련이다.", "우리는 객관적 근거를 제시할 따름이다."],
                "common_mistakes": ["Không dùng -기 마련이다 cho mệnh lệnh hay ý định chủ quan."],
            }
        ],
        reading={"passage": "사회적 신뢰가 무너지면 어떠한 혁신 정책도 현장에 안착하기 어렵기 마련이다. 제도는 토대를 제공할 따름이며, 진정한 변화는 구성원의 자발적 참여에서 비롯된다.", "translation_hint": "Khi niềm tin xã hội sụp đổ, chính sách đổi mới nào cũng tất yếu khó bén rễ; thể chế chỉ cung cấp nền móng, còn thay đổi thật sự bắt nguồn từ sự tham gia tự nguyện."},
        listening={"audio_text": "장기적인 안목 없이 단기 성과에만 매달리면 결국 한계에 부딪히기 마련입니다.", "script": ["전문가: 장기적인 안목 없이 단기 성과에만 매달리면 결국 한계에 부딪히기 마련입니다."], "speaker_notes": "Chú ý cụm thành ngữ 한계에 부딪히다 (chạm giới hạn)."},
        speaking={"topic": "Phản biện chính sách giáo dục dài hạn", "prompts": ["단기 성과 중심 평가의 한계는 무엇입니까?"], "sample_dialogue": ["A: 왜 기초 역량이 중요합니까?", "B: 기초가 탄탄해야 고차원적 사고로 확장되기 마련이기 때문입니다."], "tips": "Kết hợp từ Hán-Hàn chính xác (필연적, 안착하다) để thể hiện trình độ TOPIK 6."},
        writing={"prompt": "Viết đoạn nghị luận 150 chữ Hàn về vai trò của nền tảng cơ bản trong học ngôn ngữ.", "instructions": "Dùng -기 마련이다 và -(으)ㄹ 따름이다.", "sample_answer": "어휘와 문법의 기초를 소홀히 하면 고급 표현으로 나아갈 때 한계에 직면하기 마련이다. 도구는 학습을 보조할 따름이며, 꾸준한 내면화만이 진정한 유창함을 만든다.", "rubric": ["Lập luận sâu sắc, chuẩn TOPIK 6", "Dùng chính xác 2 cấu trúc mục tiêu"]},
        exercises=[
            {"exercise_type": "multiple_choice", "prompt": "Chọn mẫu câu diễn tả quy luật tất yếu: 노력 없이 얻은 성과는 오래가지 못하___.", "payload": {"options": ["기 마련이다", "ㄹ 따름이다", "는 바람에", "곤 하다"]}, "correct_answer": {"value": "기 마련이다"}, "explanation": "-기 마련이다 diễn tả kết quả tất yếu theo quy luật tự nhiên."},
            {"exercise_type": "fill_blank", "prompt": "Hoàn thành câu văn viết TOPIK 6: 제도는 기본 틀을 제공할 ___이다.", "payload": {"hint": "ttareum"}, "correct_answer": {"value": "따름"}, "explanation": "-(으)ㄹ 따름이다 nghĩa là 'chỉ là… mà thôi'."},
        ],
        unit_assessment=[
            {"exercise_type": "true_false", "prompt": "Đúng hay Sai: '필연적' mang nghĩa 'ngẫu nhiên, tình cờ'.", "payload": {"statement": "필연적 = ngẫu nhiên"}, "correct_answer": {"value": "false"}, "explanation": "Sai — 필연적 (必然的) nghĩa là 'tất yếu'."},
        ],
        final_assessment=[
            {"exercise_type": "reading_comprehension", "prompt": "[Final TOPIK 6] Theo đoạn văn, sự thay đổi thực sự bắt nguồn từ đâu?", "payload": {"options": ["Chỉ từ quy định hành chính", "Từ sự tham gia tự nguyện của các thành viên", "Từ cạnh tranh ngắn hạn", "Từ việc loại bỏ thể chế"]}, "correct_answer": {"value": "Từ sự tham gia tự nguyện của các thành viên"}, "explanation": "Đoạn văn nêu: '진정한 변화는 구성원의 자발적 참여에서 비롯된다.'"},
        ],
    ),
]
