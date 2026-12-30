"""English B1 Master Curriculum — Part 3 (Module 5, Units 9-10, 10 full lessons + Final B1 Assessment).

Covers:
- Unit 9: Expressing Opinions, Persuasion & Negotiating Plans (preserves `en-b1-l03-first-conditional-plans`)
- Unit 10: Problem-Solving, Decision-Making & CEFR B1 Capstone (preserves `en-b1-l04-second-conditional-hypothetical`)
- EN_B1_FINAL_ASSESSMENT (12 varied capstone questions across all 10 Units & 4 skills)
"""

from __future__ import annotations

from app.services.curriculum_packs.part19_en_master.en_a1_part1 import (
    _fill,
    _match,
    _mcq,
    _order,
    _tf,
)
from app.services.curriculum_packs.part20_en_b1_b2.en_b1_part1 import _b1_listening

EN_B1_MODULE_5: list[dict] = [
    # =========================================================================
    # MODULE 5: OPINIONS, NEGOTIATION & PROBLEM-SOLVING (UNITS 9–10)
    # =========================================================================
    {
        "title": "Chương 5: Tranh luận Quan điểm, Thương lượng & Giải quyết Vấn đề (Tổng kết B1)",
        "description": "Phát triển năng lực lập luận, thương lượng điều kiện thực tế với First Conditional (unless / in case / as long as), tư duy giả định với Second Conditional (If + Past Simple, would + V) và hoàn tất chuẩn đầu ra CEFR B1.",
        "objectives": [
            "Trình bày quan điểm có dẫn chứng, sử dụng chuẩn xác các từ nối tương phản bậc B1 (despite, in spite of, whereas, however).",
            "Thương lượng kế hoạch thực tế bằng First Conditional kèm unless, as long as, in case và giải quyết tình huống giả định bằng Second Conditional & wish.",
            "Viết bài luận ý kiến ngắn chuẩn B1 (150–170 từ) và hoàn thành xuất sắc bài đánh giá tổng kết CEFR B1.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 9: EXPRESSING OPINIONS, PERSUASION & NEGOTIATING PLANS
            # -----------------------------------------------------------------
            {
                "title": "Unit 9: Expressing Opinions, Persuasion & Negotiating Plans",
                "description": "Từ vựng thuyết phục – thương lượng, Điều kiện loại 1 mở rộng (unless, as long as, in case) và liên từ tương phản (despite / whereas).",
                "lessons": [
                    {
                        "slug": "en-b1-u9-l1-opinions-negotiation-vocab",
                        "title": "Bài 9.1: Ngôn ngữ Thuyết phục, Dẫn chứng & Thương lượng Kế hoạch",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác từ vựng lập luận & thương lượng bậc B1 (convince, evidence, drawback, practical, negotiate).",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt 'convince / persuade someone to do something' với 'suggest + V-ing'.",
                                "Sử dụng cặp từ lập luận chuyên nghiệp thay cho 'good/bad side': benefit / advantage vs. drawback / downside, evidence, practical solution.",
                            ],
                            "introduction": "Ở A2 bạn biết nói 'In my opinion' và 'advantage/disadvantage'. Lên B1, bạn cần thuyết phục (convince) người nghe bằng dẫn chứng (evidence), thừa nhận điểm trừ (drawback) và thương lượng (negotiate) một giải pháp thực tế (practical).",
                            "vocabulary": [
                                {
                                    "word": "convince / persuade",
                                    "reading": "/kənˈvɪns/ — /pɚˈsweɪd/",
                                    "pos": "verb",
                                    "meaning": "thuyết phục ai đó tin hoặc làm điều gì",
                                    "example": "Clear cost numbers convinced the committee to approve our community project.",
                                    "example_vi": "Các con số chi phí rõ ràng đã thuyết phục ủy ban phê duyệt dự án cộng đồng của chúng tôi.",
                                    "collocations": ["convince someone to + V", "convince someone that...", "persuasive argument"],
                                    "context": "Dùng cấu trúc: convince/persuade + người + to V (hoặc that + mệnh đề).",
                                    "common_mistake": "Quên tân ngữ người sau convince: ✗ 'The data convinced to invest' -> ✓ 'The data convinced us to invest'.",
                                },
                                {
                                    "word": "drawback",
                                    "reading": "/ˈdrɔː.bæk/",
                                    "pos": "noun",
                                    "meaning": "nhược điểm, mặt hạn chế đáng cân nhắc",
                                    "example": "Working remotely saves commuting time, though one major drawback is feeling isolated.",
                                    "example_vi": "Làm việc từ xa tiết kiệm thời gian đi lại, dù một nhược điểm lớn là cảm giác bị tách biệt.",
                                    "collocations": ["a major drawback", "the main drawback of...", "outweigh the drawbacks"],
                                    "context": "Từ đồng nghĩa tự nhiên, súc tích của 'disadvantage' ở bậc B1–B2.",
                                    "common_mistake": "Tách thành hai từ 'draw back' (động từ lùi lại) khi cần danh từ 'drawback'.",
                                },
                                {
                                    "word": "evidence",
                                    "reading": "/ˈev.ɪ.dəns/",
                                    "pos": "noun (uncountable)",
                                    "meaning": "bằng chứng, dẫn chứng thực tế",
                                    "example": "There is strong evidence that shorter workweeks can maintain high productivity.",
                                    "example_vi": "Có bằng chứng mạnh mẽ cho thấy tuần làm việc ngắn hơn vẫn duy trì năng suất cao.",
                                    "collocations": ["strong evidence", "supporting evidence", "based on evidence"],
                                    "context": "LUÔN là danh từ KHÔNG đếm được — tuyệt đối không thêm -s hay dùng 'an evidence'!",
                                    "common_mistake": "Lỗi cực phổ biến: ✗ 'many evidences / an evidence' -> ✓ 'a lot of evidence / a piece of evidence'.",
                                },
                                {
                                    "word": "negotiate",
                                    "reading": "/nəˈɡoʊ.ʃi.eɪt/",
                                    "pos": "verb",
                                    "meaning": "đàm phán, thương lượng để đi đến thỏa thuận",
                                    "example": "Before signing the rental contract, we negotiated a lower monthly rate for a two-year lease.",
                                    "example_vi": "Trước khi ký hợp đồng thuê nhà, chúng tôi đã thương lượng mức giá tháng thấp hơn cho hợp đồng hai năm.",
                                    "collocations": ["negotiate a deal/price/deadline", "negotiation skills"],
                                    "context": "Ngoại động từ đi trực tiếp với tân ngữ ('negotiate a contract'), hoặc 'negotiate with [ai]'.",
                                    "common_mistake": "Thêm giới từ thừa 'negotiate about the price' -> gọn chuẩn là 'negotiate the price'.",
                                },
                                {
                                    "word": "practical / realistic",
                                    "reading": "/ˈpræk.tɪ.kəl/ — /ˌriː.əˈlɪs.tɪk/",
                                    "pos": "adjective",
                                    "meaning": "thiết thực, khả thi trong thực tế / thực tế, không viển vông",
                                    "example": "Offering hybrid schedules is a practical solution that satisfies both managers and staff.",
                                    "example_vi": "Áp dụng lịch làm việc kết hợp là một giải pháp thiết thực làm hài lòng cả quản lý lẫn nhân viên.",
                                    "collocations": ["a practical solution", "a realistic timeline", "impractical"],
                                    "context": "Cặp tính từ giúp đánh giá giải pháp sắc bén trong các bài thảo luận B1.",
                                    "common_mistake": "Dùng 'real' thay vì 'realistic' khi khen kế hoạch khả thi ('a realistic plan').",
                                },
                            ],
                            "guided_practice": {
                                "title": "Tránh 3 lỗi ngữ pháp – từ vựng kinh điển khi lập luận",
                                "steps": [
                                    "evidence KHÔNG đếm được -> 'There IS strong evidence' (KHÔNG phải 'evidences are').",
                                    "convince luôn cần người -> 'convince someone to V / that...'.",
                                    "drawback viết liền 1 từ; dùng 'outweigh the drawbacks' (vượt trội hơn các nhược điểm).",
                                ],
                                "worked_example": "Lợi ích vượt xa những nhược điểm -> The benefits outweigh the drawbacks.",
                            },
                            "independent_practice": {
                                "title": "Viết 2 câu lập luận có dẫn chứng",
                                "task": "Nêu quan điểm của bạn về làm việc/học tập kết hợp (hybrid), sử dụng 'drawback', 'evidence' và 'practical'.",
                                "self_check": ["Bạn đã chia động từ số ít với 'evidence' chưa?"],
                            },
                            "summary": [
                                "convince/persuade someone to V, drawback (nhược điểm), evidence (không đếm được!), negotiate (thương lượng), practical/realistic (khả thi/thực tế).",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp từ vựng nêu quan điểm A2 Unit 10 (advantage/agree) lên ngôn ngữ thuyết phục và thương lượng B1.",
                                "next": "Bài 9.2 học First Conditional mở rộng (unless, as long as, in case) và liên từ tương phản (despite / whereas).",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U9.1] Chọn câu sử dụng từ vựng lập luận ĐÚNG ngữ pháp hoàn toàn:",
                                [
                                    "There is strong evidence that a practical hybrid schedule outweighs its minor drawbacks.",
                                    "There are many strong evidences that a real schedule outweighs its draw backs.",
                                    "The report convinced to adopt the new policy without negotiate with staff.",
                                    "We found an evidence that negotiated about the price.",
                                ],
                                "There is strong evidence that a practical hybrid schedule outweighs its minor drawbacks.",
                                "'evidence' không đếm được (đi với 'There is'), 'practical' (thiết thực) và danh từ 'drawbacks' đều chính xác.",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U9.1] Điền 1 danh từ nghĩa là 'nhược điểm / điểm trừ' (viết liền 1 từ): 'The main ____ of studying late at night is feeling tired the next morning.'",
                                ["drawback"],
                                "'drawback' là từ đồng nghĩa sắc bén bậc B1 của 'disadvantage'.",
                                "8 chữ cái, bắt đầu bằng d",
                                10,
                            ),
                            _match(
                                "[B1 U9.1] Nối cụm từ thuyết phục – thương lượng với nghĩa chuẩn:",
                                {
                                    "convince someone to": "thuyết phục ai đó làm việc gì",
                                    "strong evidence": "bằng chứng/dẫn chứng thuyết phục",
                                    "negotiate a deal": "thương lượng một thỏa thuận",
                                    "outweigh the drawbacks": "lợi ích vượt trội hơn các mặt hạn chế",
                                },
                                "Sử dụng 4 cụm này giúp bài nói & bài luận B1 sắc nét và thuyết phục rõ rệt.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-l03-first-conditional-plans",
                        "title": "Bài 9.2: Ngữ pháp — First Conditional mở rộng (unless, as long as, in case) & Tương phản (despite vs. although)",
                        "skill_focus": "grammar",
                        "objective": "Sử dụng linh hoạt unless (= if not), as long as (= với điều kiện là), in case (= phòng khi) trong thương lượng kế hoạch, và phân biệt tuyệt đối despite/in spite of (+ N/V-ing) với although (+ S + V).",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Thay thế linh hoạt 'if' bằng 'unless' (= if... not, KHÔNG kèm phủ định kép!), 'as long as / provided that' (điều kiện thương lượng), và 'in case' (phòng hờ trước).",
                                "Phân biệt chuẩn xác 'Although / Even though + S + V' với 'Despite / In spite of + Noun / V-ing' (và 'whereas' để đối chiếu hai chủ thể).",
                            ],
                            "introduction": "Trong đàm phán kế hoạch, nói 'We'll approve the budget as long as the timeline is realistic' (chúng tôi sẽ duyệt ngân sách VỚI ĐIỀU KIỆN lịch trình thực tế) hay 'Unless we book today, prices will rise' (TRỪ KHI đặt hôm nay, giá sẽ tăng) chính xác hơn hẳn câu 'if' đơn điệu của A2!",
                            "grammar": [
                                {
                                    "title": "Extended First Conditional (unless / as long as / in case) & Concession (despite vs. although)",
                                    "formula": "Unless / As long as / In case + Present Simple  |  Although + S + V  ≠  Despite / In spite of + Noun / V-ing",
                                    "explanation": "1) UNLESS = 'if... not' (trừ khi): vì bản thân 'unless' đã mang nghĩa phủ định nên động từ sau nó ở thể KHẲNG ĐỊNH ('Unless you confirm by 5 p.m., we'll release the room'). 2) AS LONG AS = 'miễn là / với điều kiện là' — cực hay dùng khi thương lượng. 3) IN CASE = 'phòng khi' (làm trước để dự phòng: 'Bring a backup cable in case the projector fails'). 4) DESPITE / IN SPITE OF theo sau bởi danh từ, cụm danh từ hoặc V-ing (KHÔNG theo sau trực tiếp bởi S + V, trừ khi thêm 'the fact that').",
                                    "affirmative": "We can extend the deadline by two days as long as you send an outline tonight.",
                                    "negative": "Unless the team cuts unnecessary features, the app won't launch on time.",
                                    "question": "Should we download the slides offline in case the conference Wi-Fi drops?",
                                    "comparison": "Although it was expensive, they bought it (✓ + S + V) = Despite the high price / Despite being expensive, they bought it (✓ + N / V-ing). | ✗ 'Despite of the price' (KHÔNG bao giờ có 'of' sau Despite!).",
                                    "usage": "Thương lượng điều kiện hợp đồng/dự án, lập phương án dự phòng và viết câu tương phản chuẩn B1–B2.",
                                    "examples": [
                                        "I'll join the weekend trip as long as we get back before Sunday evening.",
                                        "Unless we address the main drawback now, customers will complain after launch.",
                                        "Save an extra copy on a USB drive in case the internet connection fails.",
                                        "Despite facing tight deadlines, the team delivered a high-quality prototype.",
                                    ],
                                    "common_mistakes": [
                                        "Phủ định kép với 'unless': ✗ 'Unless you don't hurry, you'll miss it' -> ✓ 'Unless you hurry, you'll miss it'.",
                                        "Thêm 'of' sau Despite: ✗ 'Despite of the rain...' -> ✓ 'Despite the rain...' (chỉ 'In spite of' mới có 'of'!).",
                                        "Đặt mệnh đề S + V trực tiếp sau Despite: ✗ 'Despite it rained...' -> ✓ 'Despite the rain...' hoặc 'Although it rained...'.",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "Kiểm tra nhanh 4 bẫy ngữ pháp B1 hay gặp nhất",
                                "steps": [
                                    "unless = if not -> phía sau để KHẲNG ĐỊNH ('Unless it rains...').",
                                    "in case = làm phòng hờ TRƯỚC ('Take an umbrella in case it rains'), khác 'if' ('Open it if it rains').",
                                    "Despite + N/V-ing (KHÔNG có 'of') | In spite of + N/V-ing | Although + S + V.",
                                ],
                                "worked_example": "Mặc dù ngân sách hạn hẹp -> Despite the limited budget, ... / Although the budget was limited, ...",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu thương lượng & tương phản B1",
                                "task": "Viết 1 câu dùng 'as long as', 1 câu dùng 'unless' và 1 câu dùng 'Despite + V-ing/Noun'.",
                                "self_check": ["Kiểm tra không có 'Despite of' và không có phủ định kép sau 'unless' chưa?"],
                            },
                            "summary": [
                                "unless (+ khẳng định) = if not; as long as = miễn là; in case = phòng khi (chuẩn bị trước).",
                                "Despite / In spite of + Noun / V-ing  ≠  Although / Even though + S + V.",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng First Conditional (A2 Unit 9) và Although (A2 Unit 10) lên sắc thái đàm phán & học thuật bậc B1.",
                                "next": "Bài 9.3 đọc bài tranh luận về tuần làm việc 4 ngày (Four-Day Workweek) vận dụng dày đặc các cấu trúc này.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U9.2] Chọn câu dùng 'unless' và 'as long as' ĐÚNG ngữ pháp hoàn toàn:",
                                [
                                    "We'll approve the flexible schedule as long as everyone meets their deadlines, unless an urgent client request comes up.",
                                    "We'll approve the flexible schedule as long as everyone will meet deadlines, unless an urgent request doesn't come up.",
                                    "Unless you don't send the draft tonight, we can't review it tomorrow.",
                                    "Download the file in case the Wi-Fi will drop during the demo.",
                                ],
                                "We'll approve the flexible schedule as long as everyone meets their deadlines, unless an urgent client request comes up.",
                                "Sau 'as long as' và 'unless' đều chia Hiện tại đơn (không 'will'), và sau 'unless' để thể khẳng định (không phủ định kép).",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "[B1 U9.2] Chọn câu diễn đạt nhượng bộ ĐÚNG ngữ pháp hoàn toàn:",
                                [
                                    "Despite having a smaller budget, the student team built a very practical app.",
                                    "Despite of having a smaller budget, the student team built a very practical app.",
                                    "Despite they had a smaller budget, the student team built a very practical app.",
                                    "Although having a smaller budget, but the student team built a practical app.",
                                ],
                                "Despite having a smaller budget, the student team built a very practical app.",
                                "'Despite' đi trực tiếp với V-ing ('having') hoặc danh từ và TUYỆT ĐỐI không có 'of'.",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U9.2] Điền 2 từ (cách nhau 1 dấu cách) mang nghĩa 'phòng khi': 'Save your presentation as a PDF ____ ____ the venue computer lacks your fonts.'",
                                ["in case"],
                                "Hành động chuẩn bị trước để phòng hờ sự cố dùng 'in case'.",
                                "Phòng khi...",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u9-l3-four-day-workweek-reading",
                        "title": "Bài 9.3: Đọc hiểu — Tranh luận: Tuần làm việc 4 ngày có thực sự khả thi?",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài luận tranh luận hai chiều bậc B1 (~220 từ), phân biệt dẫn chứng ủng hộ, phản biện thực tế và điều kiện để mô hình thành công.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Nhận diện bố cục bài tranh luận cân bằng (Arguments For -> Drawbacks/Counterarguments -> Balanced Conclusion).",
                                "Phân tích mối liên hệ giữa bằng chứng thử nghiệm và điều kiện áp dụng thực tế.",
                            ],
                            "introduction": "Tuần làm việc 4 ngày (4-day workweek) đang được hàng trăm công ty trên thế giới thử nghiệm. Nhưng liệu nó có phù hợp với MỌI ngành nghề? Hãy đọc bài phân tích hai chiều sau!",
                            "reading": {
                                "title": "The Four-Day Workweek: Breakthrough Idea or Impractical Dream?",
                                "text": "In recent years, pilot trials in the UK, Iceland, and Japan have tested a bold idea: paying employees their full salary while reducing the workweek from five days to four. Supporters point to impressive evidence. Across several large trials, participating companies reported lower burnout, fewer sick days, and steady—or even higher—revenue. Employees said they stopped wasting hours in pointless meetings and focused harder during their four workdays because they valued the extra day to recharge.\n\nHowever, critics argue that the model is far from universal. Whereas software and marketing firms can often trim meetings and deliver the same output in 32 hours, industries like hospitals, retail shops, and public transport require continuous coverage. Unless those employers hire additional staff, cutting shifts could leave customers waiting longer and increase costs dramatically. Another drawback is workplace pressure: some workers admit that squeezing five days of tasks into four feels stressful unless managers genuinely cut low-value work.\n\nDespite these challenges, most researchers agree that the debate is healthy. A four-day week may not fit every sector overnight, yet it can succeed in many organizations as long as leaders redesign workflows carefully rather than simply expecting the same workload in fewer hours.",
                                "translation": "Trong những năm gần đây, các thử nghiệm thí điểm tại Anh, Iceland và Nhật Bản đã kiểm chứng một ý tưởng táo bạo: trả đủ lương cho nhân viên đồng thời giảm tuần làm việc từ năm ngày xuống bốn ngày. Những người ủng hộ chỉ ra các bằng chứng ấn tượng. Qua nhiều thử nghiệm quy mô lớn, các công ty tham gia ghi nhận tỷ lệ kiệt sức thấp hơn, ít ngày nghỉ ốm hơn và doanh thu ổn định — thậm chí cao hơn. Nhân viên chia sẻ họ ngừng lãng phí hàng giờ trong các cuộc họp vô nghĩa và tập trung cao độ hơn trong bốn ngày làm việc vì trân trọng ngày nghỉ thêm để tái tạo năng lượng.\n\nTuy nhiên, những người phản biện cho rằng mô hình này còn lâu mới áp dụng được cho mọi nơi. Trong khi các công ty phần mềm và marketing thường có thể cắt giảm họp hành để tạo ra cùng sản lượng trong 32 giờ, các ngành như bệnh viện, cửa hàng bán lẻ và giao thông công cộng đòi hỏi hoạt động liên tục. Trừ khi chủ sử dụng tuyển thêm nhân sự, việc cắt giảm ca làm có thể khiến khách hàng chờ lâu hơn và đội chi phí đáng kể. Một nhược điểm khác là áp lực công việc: một số nhân viên thừa nhận việc dồn khối lượng năm ngày vào bốn ngày khá căng thẳng trừ khi quản lý thực sự cắt bỏ các công việc ít giá trị.\n\nDù tồn tại những thách thức này, hầu hết nhà nghiên cứu đồng ý rằng cuộc tranh luận này rất tích cực. Tuần làm việc bốn ngày có thể không phù hợp với mọi lĩnh vực ngay lập tức, nhưng nó có thể thành công ở nhiều tổ chức miễn là lãnh đạo thiết kế lại quy trình cẩn thận thay vì chỉ đòi hỏi cùng khối lượng việc trong ít giờ hơn.",
                                "key_vocabulary": [
                                    {"word": "pilot trial", "meaning": "chương trình thử nghiệm thí điểm quy mô nhỏ"},
                                    {"word": "continuous coverage", "meaning": "sự vận hành/trực ca liên tục không gián đoạn"},
                                    {"word": "workload", "meaning": "khối lượng công việc"},
                                    {"word": "workflow", "meaning": "quy trình làm việc"},
                                ],
                                "strategy_tips": [
                                    "Chú ý từ nối đối chiếu 'Whereas' ở đoạn 2 (phân biệt ngành công nghệ/marketing với bệnh viện/bán lẻ/giao thông) và điều kiện chốt ở câu cuối ('as long as...').",
                                ],
                                "comprehension_questions": [
                                    "Why is a four-day workweek harder to apply in hospitals and public transport than in software firms?",
                                    "Under what condition do researchers believe a four-day week can succeed?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Lập bảng Tranh luận (For vs. Against vs. Condition) từ bài đọc",
                                "steps": [
                                    "Ủng hộ: ít burnout, ít nghỉ ốm, doanh thu ổn định/tăng, bớt họp vô nghĩa.",
                                    "Phản biện: bệnh viện/bán lẻ/giao thông cần trực liên tục -> tốn chi phí thuê thêm người; dồn việc 5 ngày vào 4 ngày gây stress.",
                                    "Điều kiện thành công: lãnh đạo thiết kế lại quy trình & cắt việc ít giá trị ('as long as leaders redesign workflows').",
                                ],
                                "worked_example": "Quan điểm tác giả là CÂN BẰNG (phụ thuộc ngành nghề và cách thiết kế quy trình).",
                            },
                            "independent_practice": {
                                "title": "Viết 2 câu nêu quan điểm cá nhân về tuần làm việc 4 ngày",
                                "task": "Nêu rõ bạn ủng hộ hay thận trọng với mô hình này, sử dụng 'whereas' hoặc 'as long as'.",
                                "self_check": ["Bạn đã tránh nói cực đoan mà đưa ra lý do hoặc điều kiện cụ thể chưa?"],
                            },
                            "summary": [
                                "Bài đọc tranh luận B1 luôn trình bày đủ 3 lớp: Dẫn chứng ủng hộ -> Nhược điểm/phản biện -> Điều kiện dung hòa.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp từ vựng Unit 9.1 (evidence, drawback) và ngữ pháp Unit 9.2 (unless, whereas, despite, as long as) cùng kiến thức Unit 3 & Unit 8.",
                                "next": "Bài 9.4 luyện nghe cuộc thương lượng ngân sách & địa điểm sự kiện giữa hai điều phối viên.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U9.3] Theo đoạn 2, vì sao tuần làm việc 4 ngày khó áp dụng ở bệnh viện và giao thông công cộng hơn ở công ty phần mềm?",
                                [
                                    "Because those sectors require continuous coverage and would need extra staff to avoid delays.",
                                    "Because emergency nurses and hospital staff rarely experience stress or schedule-related burnout.",
                                    "Because technology startups refuse to cut unnecessary status meetings or modernize team workflows.",
                                    "Because municipal bus and rail networks automatically close their routes on Fridays and weekends.",
                                ],
                                "Because those sectors require continuous coverage and would need extra staff to avoid delays.",
                                "Đoạn 2 đối chiếu rõ bằng 'Whereas': bệnh viện, bán lẻ và giao thông cần 'continuous coverage' (vận hành liên tục).",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U9.3] Theo các nhà nghiên cứu ở đoạn cuối, tuần làm việc 4 ngày có thể thành công VỚI ĐIỀU KIỆN NÀO?",
                                [
                                    "As long as leaders redesign workflows carefully instead of just squeezing the same workload into fewer hours",
                                    "As long as employers reduce monthly staff salaries by 20 percent to match the shorter schedule",
                                    "Unless every department schedules two additional mandatory status meetings each weekday morning",
                                    "Only if every hospital, factory, and retail chain transitions simultaneously within a single month",
                                ],
                                "As long as leaders redesign workflows carefully instead of just squeezing the same workload into fewer hours",
                                "Câu cuối nêu trực tiếp: 'as long as leaders redesign workflows carefully rather than simply expecting the same workload in fewer hours.'",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U9.3] Trong các thử nghiệm tại Anh, Iceland và Nhật Bản, nhân viên tham gia tuần làm việc 4 ngày bị giảm lương 20%.",
                                False,
                                "Sai — đoạn 1 nêu rõ: 'paying employees their full salary while reducing the workweek from five days to four.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u9-l4-negotiating-event-listening",
                        "title": "Bài 9.4: Luyện nghe — Thương lượng Địa điểm & Ngân sách cho Hội thảo Sinh viên",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu cuộc thương lượng hai phương án sự kiện, phân tích ưu–nhược điểm từng địa điểm và chốt các điều kiện thỏa thuận cuối cùng.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Theo dõi lập luận thương lượng bằng 'as long as', 'unless', 'in case' và 'despite'.",
                                "Xác định lựa chọn cuối cùng được hai bên đồng thuận và 2 điều kiện đi kèm.",
                            ],
                            "introduction": "Trong phần nghe thương lượng (Negotiation), mỗi người thường ban đầu nghiêng về một phương án khác nhau rồi tìm điểm chung qua các điều kiện 'as long as...'. Hãy nghe cuộc trao đổi giữa Hà và Alex!",
                            "listening": _b1_listening(
                                "Hà và Alex — hai thành viên ban tổ chức Hội thảo Nghề nghiệp Sinh viên — thương lượng chọn giữa Hội trường Đại học và Trung tâm Hội nghị bên ngoài.",
                                "Ha: Alex, we need to book a venue for next month's Student Career Forum by Friday. Right now we have two options: the downtown conference center or our university auditorium.\nAlex: Honestly, the downtown center looks impressive and has faster Wi-Fi. Why not choose that one?\nHa: That's true, whereas our auditorium is older. However, there's one major drawback downtown: it takes up 70 percent of our total budget! Unless we find another sponsor this week, we won't have enough money left for refreshments or speaker travel.\nAlex: Good point—I hadn't realized it was that expensive. Despite being less modern, the university auditorium is free for student organizations, right?\nHa: Yes, completely free! And it's much easier for freshmen to reach by bus. I'm happy to upgrade the sound system with a small rental fee, as long as we keep total expenses under 15 million VND.\nAlex: You've convinced me! Let's book the university auditorium today, and let's also rent two backup microphones and bring a mobile Wi-Fi router in case the campus internet slows down during the Q&A session.",
                                "Hà: Alex ơi, chúng ta cần đặt địa điểm cho Diễn đàn Nghề nghiệp Sinh viên tháng tới trước thứ Sáu. Hiện ta có hai phương án: trung tâm hội nghị ở trung tâm thành phố hoặc hội trường đại học của trường mình.\nAlex: Thật lòng thì trung tâm hội nghị ngoài phố trông rất ấn tượng và có Wi-Fi nhanh hơn. Sao mình không chọn chỗ đó?\nHà: Đúng vậy, trong khi hội trường trường mình cũ hơn. Tuy nhiên trung tâm ngoài phố có một nhược điểm lớn: nó ngốn tới 70% tổng ngân sách của ta! Trừ khi tuần này tìm được thêm nhà tài trợ, ta sẽ không còn đủ tiền cho đồ ăn nhẹ hay chi phí đi lại của diễn giả.\nAlex: Ý hay đấy — mình không ngờ nó đắt đến thế. Dù kém hiện đại hơn, hội trường đại học được miễn phí cho các tổ chức sinh viên đúng không?\nHà: Đúng rồi, hoàn toàn miễn phí! Và sinh viên năm nhất đi xe buýt tới cũng dễ hơn nhiều. Mình sẵn sàng chi một khoản nhỏ nâng cấp dàn âm thanh, miễn là ta giữ tổng chi phí dưới 15 triệu đồng.\nAlex: Cậu thuyết phục được mình rồi! Đặt hội trường đại học hôm nay luôn đi, và thuê thêm hai micro dự phòng cùng bộ phát Wi-Fi di động phòng khi mạng trường chậm trong phần hỏi đáp nhé.",
                                [
                                    "takes up 70 percent of our total budget (ngốn tới 70% tổng ngân sách)",
                                    "Good point—I hadn't realized... (Ý rất hợp lý — mình không nhận ra...)",
                                    "You've convinced me! (Cậu đã thuyết phục được mình rồi!)",
                                    "backup microphones (micro dự phòng)",
                                ],
                                "Lắng nghe khoảnh khắc đảo chiều ('You've convinced me!') và 2 món thuê dự phòng đi sau 'in case'.",
                            ),
                            "guided_practice": {
                                "title": "Chốt bảng kết quả thương lượng giữa Hà và Alex",
                                "steps": [
                                    "Phương án bị loại: Downtown conference center (đẹp, Wi-Fi nhanh NHƯNG ngốn 70% ngân sách).",
                                    "Phương án chốt: University auditorium (miễn phí, sinh viên đi buýt tiện).",
                                    "Điều kiện & Dự phòng: tổng chi phí < 15 triệu VNĐ; thuê thêm 2 backup microphones + mobile Wi-Fi router phòng mạng chậm lúc Q&A.",
                                ],
                                "worked_example": "Tại sao Alex đổi ý? -> Vì trung tâm ngoài phố ngốn tới 70% ngân sách, không còn tiền cho đồ ăn nhẹ & diễn giả.",
                            },
                            "independent_practice": {
                                "title": "Đóng vai thương lượng 2 câu dùng 'as long as' và 'in case'",
                                "task": "Nói 2 câu đồng ý chọn một địa điểm với 1 điều kiện ngân sách ('as long as') và 1 phương án dự phòng ('in case').",
                                "self_check": ["Bạn đã chia Hiện tại đơn ngay sau 'as long as' và 'in case' chưa?"],
                            },
                            "summary": [
                                "Nghe thương lượng B1 chú ý: đề xuất ban đầu -> chỉ ra nhược điểm ngân sách/khả thi -> đồng thuận kèm điều kiện ('as long as') + dự phòng ('in case').",
                            ],
                            "knowledge_connection": {
                                "previous": "Luyện nghe trực tiếp toàn bộ từ vựng & ngữ pháp Unit 9 (drawback, convince, whereas, unless, despite, as long as, in case).",
                                "next": "Bài 9.5 thực hành Nói tranh luận thuyết phục & Viết bài luận ý kiến (Opinion Essay) 150 từ.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U9.4] Nhược điểm lớn nhất khiến Hà không chọn trung tâm hội nghị ngoài trung tâm thành phố là gì?",
                                [
                                    "It takes up 70 percent of their total budget, leaving no money for refreshments or speaker travel.",
                                    "Its projector and wireless connection are significantly slower than the university auditorium's setup.",
                                    "Its main hall is already completely reserved for corporate exhibitions until next autumn.",
                                    "Its venue rules forbid open Q&A sessions or networking breaks for first-year university students.",
                                ],
                                "It takes up 70 percent of their total budget, leaving no money for refreshments or speaker travel.",
                                "Hà chỉ rõ: 'it takes up 70 percent of our total budget! Unless we find another sponsor this week, we won't have enough money left for refreshments or speaker travel.'",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U9.4] Vì sao Alex đề nghị mang thêm một bộ phát Wi-Fi di động (mobile Wi-Fi router)?",
                                [
                                    "In case the campus internet slows down during the Q&A session",
                                    "Because the university auditorium charges extra for Wi-Fi",
                                    "Because they decided to book the downtown center instead",
                                    "Because sponsors asked them to spend over 15 million VND",
                                ],
                                "In case the campus internet slows down during the Q&A session",
                                "Alex nói rõ: 'bring a mobile Wi-Fi router in case the campus internet slows down during the Q&A session.'",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U9.4] Hà đồng ý nâng cấp âm thanh miễn là tổng chi phí sự kiện giữ ở mức dưới 15 triệu đồng.",
                                True,
                                "Đúng — Hà nêu điều kiện: 'as long as we keep total expenses under 15 million VND.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u9-l5-persuasion-opinion-essay",
                        "title": "Bài 9.5: Nói & Viết — Thuyết phục Đồng thuận & Viết Bài luận Quan điểm B1 (Opinion Essay)",
                        "skill_focus": "mixed",
                        "objective": "Thương lượng chọn giải pháp tối ưu trong thảo luận cặp và viết bài luận quan điểm hoàn chỉnh (140–170 từ) có đủ luận điểm, thừa nhận nhược điểm và điều kiện thực thi.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Thương lượng lịch sự trong bài thi Nói thảo luận (Collaborative Task): lắng nghe, chỉ ra drawback, đề xuất thỏa thuận 'as long as...'.",
                                "Viết Opinion Essay 4 đoạn chuẩn CEFR B1: Mở bài nêu lập trường -> Thân bài 1 (Lợi ích + dẫn chứng) -> Thân bài 2 (Thừa nhận drawback + giải pháp) -> Kết bài.",
                            ],
                            "introduction": "Bài luận ý kiến 4 đoạn là chuẩn mực viết học thuật đầu tiên của CEFR B1. Biết thừa nhận một nhược điểm của chính phía mình chọn ('Despite this drawback, ...') sẽ nâng điểm tư duy phản biện của bạn lên rõ rệt!",
                            "speaking": {
                                "topic": "Thảo luận cặp: 'Nên tổ chức khóa học ngoại ngữ hoàn toàn online hay theo mô hình kết hợp (hybrid)?'",
                                "scenario": "Bạn và đồng đội phải thống nhất một mô hình tổ chức câu lạc bộ tiếng Anh cho sinh viên năm tới.",
                                "useful_phrases": [
                                    "Whereas fully online sessions save commuting time, they can feel less personal.",
                                    "One major drawback of in-person classes is...",
                                    "I'd support a hybrid model as long as we keep the weekly schedule clear.",
                                    "Unless learners get regular speaking practice, they may lose motivation.",
                                ],
                                "prompts": [
                                    "Compare one strength and one drawback of each option.",
                                    "Respond directly to your partner's concern before making your recommendation.",
                                    "Reach a practical decision together with one clear condition.",
                                ],
                                "sample_dialogue": [
                                    "A: Should we run our English speaking club completely online next term or use a hybrid format?",
                                    "B: Online meetings are convenient because nobody gets stuck in traffic, whereas in-person sessions require booking a room every week.",
                                    "A: That's a fair point. However, one big drawback of going 100% online is that shy students often keep their cameras off and barely speak.",
                                    "B: True! So what if we meet online on weekday evenings for quick vocabulary drills, and hold one face-to-face café meetup every Saturday?",
                                    "A: You've convinced me—a hybrid plan works great as long as we announce the Saturday venue early!",
                                ],
                                "pronunciation_focus": "Nhấn trọng âm vào từ chuyển lập luận ('WHEREas', 'HOWever', 'deSPITE', 'unLESS') để cấu trúc tranh luận nghe sắc bén.",
                                "tips": "Trong thảo luận thương lượng, luôn công nhận ý đúng của bạn diễn ('That's a fair point') trước khi đưa phản biện.",
                            },
                            "writing": {
                                "task": "Viết một bài luận nêu quan điểm (140–170 từ) trả lời câu hỏi: 'Should university students have part-time jobs while studying?' — trình bày đủ lợi ích, thừa nhận 1 nhược điểm và nêu điều kiện cân bằng.",
                                "word_count_target": "140–170 từ",
                                "structure_guide": [
                                    "Đoạn 1 — Mở bài (2 câu): Nêu bối cảnh và lập trường rõ ràng (ủng hộ có điều kiện).",
                                    "Đoạn 2 — Luận điểm ủng hộ (3–4 câu): Nêu 2 lợi ích + dẫn chứng (hands-on experience, transferable skills, financial independence).",
                                    "Đoạn 3 — Thừa nhận nhược điểm & Điều kiện (3 câu): Nêu drawback (stress/lower grades) + dùng 'Unless / Despite / As long as'.",
                                    "Đoạn 4 — Kết bài (2 câu): Khẳng định lại quan điểm ngắn gọn.",
                                ],
                                "checklist": [
                                    "Có đủ 4 đoạn mạch lạc, độ dài 140–170 từ?",
                                    "Có sử dụng đúng ít nhất 2 cấu trúc Unit 9 (despite, whereas, unless, as long as, in case)?",
                                    "Không có lỗi 'Despite of', 'evidences', hay phủ định kép sau 'unless'?",
                                ],
                                "sample_answer": "Many university students wonder whether taking a part-time job will help their future or hurt their grades. In my opinion, working part-time during university is highly beneficial, as long as students manage their hours realistically.\n\nFirst, there is strong evidence that part-time roles build valuable transferable skills. Whereas lectures mainly teach theory, working in a café, office, or tutoring center gives young people hands-on experience in teamwork, communication, and time management. Earning a modest income also teaches financial responsibility and reduces pressure on families.\n\nAdmittedly, one major drawback is exhaustion. Unless students limit their shifts to around ten or twelve hours a week, they risk falling behind on assignments or experiencing burnout. Despite this risk, choosing flexible weekend roles or campus assistantships offers a practical compromise.\n\nOverall, the career benefits of part-time work outweigh its drawbacks, provided that academic studies remain the top priority.",
                                "sample_vi": "Nhiều sinh viên đại học băn khoăn liệu đi làm thêm có giúp ích cho tương lai hay ảnh hưởng xấu đến điểm số. Theo quan điểm của tôi, làm thêm trong thời gian đại học mang lại rất nhiều lợi ích, miễn là sinh viên quản lý thời gian một cách thực tế.\n\nThứ nhất, có bằng chứng mạnh mẽ rằng công việc bán thời gian xây dựng những kỹ năng chuyển đổi quý giá. Trong khi bài giảng chủ yếu dạy lý thuyết, làm việc tại quán cà phê, văn phòng hay trung tâm gia sư mang lại cho người trẻ kinh nghiệm thực hành về làm việc nhóm, giao tiếp và quản lý thời gian. Tự kiếm một khoản thu nhập khiêm tốn cũng rèn luyện trách nhiệm tài chính và giảm áp lực cho gia đình.\n\nPhải thừa nhận rằng một nhược điểm lớn là sự mệt mỏi. Trừ khi sinh viên giới hạn ca làm quanh mức mười đến mười hai giờ mỗi tuần, họ có nguy cơ tụt lại với bài tập hoặc rơi vào kiệt sức. Dù có rủi ro này, việc chọn công việc cuối tuần linh hoạt hoặc trợ giảng trong trường mang lại sự thỏa hiệp thiết thực.\n\nNhìn chung, lợi ích nghề nghiệp của việc làm thêm vượt trội hơn nhược điểm, miễn là việc học tập chính khóa vẫn là ưu tiên hàng đầu.",
                                "common_errors": [
                                    "Chỉ viết một chiều mà không thừa nhận nhược điểm (thiếu chiều sâu lập luận B1).",
                                    "Quên chia đoạn rõ ràng Mở – Thân 1 – Thân 2 – Kết.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra dấu hiệu một bài Opinion Essay đạt điểm cao B1",
                                "steps": [
                                    "Lập trường có điều kiện rõ ràng ngay cuối Mở bài ('...as long as...').",
                                    "Thân bài 1 dùng đối chiếu ('Whereas lectures..., working...').",
                                    "Thân bài 2 thừa nhận điểm trừ ('Admittedly, one major drawback...') rồi hóa giải bằng 'Despite this risk,...'.",
                                ],
                                "worked_example": "'Admittedly, one major drawback is...' là cụm chuyển đoạn phản biện cực kỳ tự nhiên!",
                            },
                            "independent_practice": {
                                "title": "Viết Opinion Essay 150 từ của riêng bạn",
                                "task": "Viết bài luận 4 đoạn về việc làm thêm của sinh viên HOẶC tuần làm việc 4 ngày theo đúng structure_guide.",
                                "self_check": ["Đoạn văn đã có đủ 4 đoạn, dùng đúng 'despite' và 'unless / as long as' chưa?"],
                            },
                            "summary": [
                                "Opinion Essay chuẩn B1: Mở bài nêu lập trường -> Thân 1 (lợi ích + dẫn chứng) -> Thân 2 (thừa nhận drawback + điều kiện cân bằng) -> Kết bài.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng kết toàn bộ Unit 9 về Thuyết phục, Thương lượng & First Conditional mở rộng.",
                                "next": "Hoàn thành Unit 9 Assessment rồi bước vào Unit 10 — Unit cuối cùng của English B1 (Giải quyết vấn đề, Second Conditional & Tổng kết CEFR B1)!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U9.5] Chọn câu chuyển ý thừa nhận nhược điểm và hóa giải ĐÚNG ngữ pháp nhất:",
                                [
                                    "Despite the initial cost, the benefits of hybrid learning clearly outweigh its drawbacks.",
                                    "Despite of the initial cost, the benefits clearly outweigh its draw backs.",
                                    "Despite it costs more initially, the benefits clearly outweigh its drawbacks.",
                                    "Although the initial cost, but the benefits clearly outweigh its drawbacks.",
                                ],
                                "Despite the initial cost, the benefits of hybrid learning clearly outweigh its drawbacks.",
                                "'Despite + cụm danh từ (the initial cost)' (không 'of', không 'but') và 'outweigh its drawbacks' chuẩn xác.",
                                "grammar_practice",
                                10,
                            ),
                            _order(
                                "[B1 U9.5] Sắp xếp thành câu nêu điều kiện cân bằng chuẩn B1:",
                                ["Part-time", "work", "is", "helpful", "as", "long", "as", "studies", "come", "first."],
                                "Cấu trúc 'Mệnh đề chính + as long as + Present Simple'.",
                                15,
                            ),
                            _fill(
                                "[B1 U9.5] Điền 1 từ nối đối chiếu 2 chủ thể: '____ lectures focus on theory, internships provide hands-on workplace skills.'",
                                ["Whereas", "While"],
                                "'Whereas' (hoặc 'While') đứng đầu câu để đối chiếu trực tiếp hai vế khác nhau.",
                                "Trong khi...",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B1 Unit 9 Assessment] Chọn câu dùng 'unless' ĐÚNG ngữ pháp hoàn toàn:",
                        [
                            "Unless we confirm the venue before Friday, we'll lose the free booking.",
                            "Unless we don't confirm the venue before Friday, we'll lose the free booking.",
                            "Unless we will confirm the venue before Friday, we'll lose the free booking.",
                            "Unless confirming the venue before Friday, we lost the booking.",
                        ],
                        "Unless we confirm the venue before Friday, we'll lose the free booking.",
                        "'Unless' mang nghĩa 'if... not' nên đi với Hiện tại đơn thể khẳng định ('we confirm').",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[B1 Unit 9 Assessment] Chọn câu dùng 'despite / in spite of / although' ĐÚNG:",
                        [
                            "In spite of working shorter hours, the company maintained strong revenue.",
                            "Despite of working shorter hours, the company maintained strong revenue.",
                            "Although working shorter hours, the company maintained strong revenue.",
                            "Despite the company worked shorter hours, revenue stayed strong.",
                        ],
                        "In spite of working shorter hours, the company maintained strong revenue.",
                        "'In spite of + V-ing' chuẩn xác; 'Despite' không đi với 'of' hay mệnh đề S + V trực tiếp.",
                        "grammar_practice",
                        15,
                    ),
                    _fill(
                        "[B1 Unit 9 Assessment] Điền 1 từ đúng (không thêm -s): 'There is convincing ____ that hybrid teams save commuting time.'",
                        ["evidence"],
                        "'evidence' là danh từ KHÔNG đếm được ('There is convincing evidence').",
                        "8 chữ cái, bắt đầu bằng e",
                        15,
                    ),
                    _tf(
                        "[B1 Unit 9 Assessment] Câu 'Bring a portable charger if the battery dies' và 'Bring a portable charger in case the battery dies' có cùng sắc thái chuẩn bị phòng hờ trước.",
                        False,
                        "Sai — 'in case' diễn đạt hành động chuẩn bị PHÒNG HỜ TRƯỚC khi sự cố xảy ra; 'if' nghĩa là chỉ mang theo KHI pin đã hết (phi logic).",
                        15,
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 10: PROBLEM-SOLVING, DECISION-MAKING & CEFR B1 CAPSTONE
            # -----------------------------------------------------------------
            {
                "title": "Unit 10: Problem-Solving, Decision-Making & CEFR B1 Capstone",
                "description": "Từ vựng phân tích & ra quyết định, Câu điều kiện loại 2 (Second Conditional) + cấu trúc ước muốn (wish + Past Simple) và tổng hợp toàn diện chuẩn đầu ra CEFR B1.",
                "lessons": [
                    {
                        "slug": "en-b1-u10-l1-problem-solving-vocab",
                        "title": "Bài 10.1: Phân tích Vấn đề, Cân nhắc Phương án & Ra Quyết định",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng thành thạo 5 cụm từ giải quyết vấn đề bậc B1 (weigh up the pros and cons, come up with, figure out, alternative, consequence).",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Mô tả trọn vẹn quy trình ra quyết định bằng cụm động từ tự nhiên: figure out the root cause, come up with alternatives, weigh up the pros and cons, consider the consequences.",
                                "Phân biệt 'alternative' (phương án thay thế) với 'option/choice' và dùng chính xác 'consequence' (hệ quả).",
                            ],
                            "introduction": "Khi đối mặt một quyết định lớn — đổi ngành, nhận lời mời làm việc xa nhà, hay giải quyết sự cố dự án — vốn từ giải quyết vấn đề của Unit 10 giúp bạn suy nghĩ và diễn đạt rõ ràng, có hệ thống chuẩn CEFR B1.",
                            "vocabulary": [
                                {
                                    "word": "come up with",
                                    "reading": "/kʌm ʌp wɪð/",
                                    "pos": "phrasal verb",
                                    "meaning": "nghĩ ra, đề xuất ra (một ý tưởng, giải pháp, kế hoạch)",
                                    "example": "Our team brainstormed for an hour and came up with a much simpler solution.",
                                    "example_vi": "Nhóm chúng tôi động não một tiếng và đã nghĩ ra một giải pháp đơn giản hơn nhiều.",
                                    "collocations": ["come up with an idea/solution/plan", "come up with an alternative"],
                                    "context": "Cụm động từ 3 từ cực kỳ phổ biến trong cả giao tiếp đời sống lẫn công sở.",
                                    "common_mistake": "Quên giới từ 'with' ('come up a solution' -> ✓ 'come up with a solution').",
                                },
                                {
                                    "word": "figure out",
                                    "reading": "/ˈfɪɡ.jɚ aʊt/",
                                    "pos": "phrasal verb",
                                    "meaning": "tìm ra câu trả lời, hiểu ra nguyên nhân hoặc cách giải quyết",
                                    "example": "It took us two days to figure out why the payment page was freezing on mobile.",
                                    "example_vi": "Chúng tôi mất hai ngày để tìm ra nguyên nhân trang thanh toán bị đơ trên điện thoại.",
                                    "collocations": ["figure out how to...", "figure out the problem", "figure it out"],
                                    "context": "Tự nhiên hơn 'understand/find out' khi nói về việc giải một bài toán hay sự cố hóc búa.",
                                    "common_mistake": "Đặt đại từ 'it' sai chỗ: ✗ 'figure out it' -> ✓ 'figure it out'.",
                                },
                                {
                                    "word": "weigh up the pros and cons",
                                    "reading": "/weɪ ʌp ðə proʊz ænd kɑːnz/",
                                    "pos": "verb phrase",
                                    "meaning": "cân nhắc kỹ các ưu điểm và nhược điểm trước khi quyết định",
                                    "example": "Before accepting the job offer abroad, she carefully weighed up the pros and cons.",
                                    "example_vi": "Trước khi nhận lời mời làm việc nước ngoài, cô ấy đã cân nhắc kỹ mặt lợi và mặt hại.",
                                    "collocations": ["weigh up options", "pros and cons"],
                                    "context": "Anh-Mỹ có thể nói gọn 'weigh the pros and cons'; cả hai đều chuẩn.",
                                    "common_mistake": "Viết sai chính tả động từ 'weigh' thành danh từ 'weight' ('weight the pros' -> ✓ 'weigh the pros').",
                                    "confusable_with": "weight (/weɪt/ — danh từ: cân nặng, trọng lượng)",
                                },
                                {
                                    "word": "alternative",
                                    "reading": "/ɑːlˈtɝː.nə.tɪv/",
                                    "pos": "noun / adjective",
                                    "meaning": "phương án thay thế / mang tính thay thế",
                                    "example": "If the outdoor festival gets rained out, we need a realistic indoor alternative.",
                                    "example_vi": "Nếu lễ hội ngoài trời bị mưa, chúng ta cần một phương án thay thế trong nhà thực tế.",
                                    "collocations": ["a practical alternative to...", "explore alternatives", "no alternative but to"],
                                    "context": "Khi là danh từ đi với giới từ 'to' ('an alternative to driving').",
                                    "common_mistake": "Dùng giới từ sai 'alternative of' -> ✓ 'an alternative to...'.",
                                },
                                {
                                    "word": "consequence",
                                    "reading": "/ˈkɑːn.sə.kwəns/",
                                    "pos": "noun",
                                    "meaning": "hệ quả, hậu quả (thường dùng cho tác động dài hạn hoặc ngoài ý muốn)",
                                    "example": "Rushing a product release without testing can have serious consequences for user trust.",
                                    "example_vi": "Vội vã ra mắt sản phẩm mà không kiểm thử có thể gây hậu quả nghiêm trọng đến niềm tin người dùng.",
                                    "collocations": ["serious consequences", "face the consequences", "long-term consequences"],
                                    "context": "Mạnh và chuyên nghiệp hơn 'bad result'.",
                                    "common_mistake": "Quên dạng số nhiều phổ biến 'consequences' khi nói về nhiều hệ quả.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Quy trình 4 bước giải quyết vấn đề bằng tiếng Anh",
                                "steps": [
                                    "1. Figure out the root cause (Tìm nguyên nhân gốc).",
                                    "2. Come up with practical alternatives (Nghĩ ra các phương án thay thế).",
                                    "3. Weigh up the pros and cons & long-term consequences (Cân nhắc lợi hại & hệ quả).",
                                    "4. Make an informed decision (Ra quyết định sáng suốt).",
                                ],
                                "worked_example": "Đừng lo, chúng ta sẽ cùng tìm ra cách -> Don't worry, we'll figure it out together.",
                            },
                            "independent_practice": {
                                "title": "Mô tả cách bạn đưa ra 1 quyết định quan trọng",
                                "task": "Nói 3 câu kể lần bạn phải cân nhắc 2 lựa chọn, sử dụng 'weigh up the pros and cons', 'alternative' và 'come up with'.",
                                "self_check": ["Bạn đã viết đúng động từ 'weigh' (KHÔNG phải 'weight') và 'alternative to' chưa?"],
                            },
                            "summary": [
                                "figure out (tìm ra cách giải quyết), come up with (nghĩ ra ý tưởng), weigh (up) the pros and cons (cân nhắc lợi–hại), alternative to (phương án thay thế), consequence (hệ quả).",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết nối kỹ năng thương lượng Unit 9 sang tư duy phân tích & ra quyết định độc lập Unit 10.",
                                "next": "Bài 10.2 học Second Conditional & 'wish + Past Simple' để suy luận giả định và cho lời khuyên sâu sắc.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U10.1] Chọn câu sử dụng từ vựng giải quyết vấn đề ĐÚNG hoàn toàn:",
                                [
                                    "Before deciding, we should weigh up the pros and cons and come up with a practical alternative to cutting staff.",
                                    "Before deciding, we should weight the pros and cons and come up an alternative of cutting staff.",
                                    "Don't worry—we will figure out it before facing serious consequence.",
                                    "She came up a brilliant idea without considering any consequences.",
                                ],
                                "Before deciding, we should weigh up the pros and cons and come up with a practical alternative to cutting staff.",
                                "Động từ 'weigh (up)', cụm 'come up with' và 'alternative to + V-ing' đều hoàn toàn chuẩn xác.",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U10.1] Điền 2 từ (cách nhau 1 dấu cách): 'Our study group brainstormed and came ____ ____ three creative fundraising ideas.'",
                                ["up with"],
                                "Cụm động từ 3 từ 'come up with' (quá khứ: 'came up with') = nghĩ ra/đề xuất ra.",
                                "2 từ",
                                10,
                            ),
                            _match(
                                "[B1 U10.1] Nối cụm từ giải quyết vấn đề với nghĩa tiếng Việt đúng:",
                                {
                                    "figure out": "tìm ra nguyên nhân hoặc cách giải quyết",
                                    "weigh up the pros and cons": "cân nhắc kỹ mặt lợi và mặt hại",
                                    "alternative to": "phương án thay thế cho",
                                    "long-term consequences": "những hệ quả lâu dài",
                                },
                                "4 cụm từ này là xương sống cho bài nói & viết giải quyết tình huống ở Unit 10.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-l04-second-conditional-hypothetical",
                        "title": "Bài 10.2: Ngữ pháp — Câu Điều kiện loại 2 (Second Conditional) & Cấu trúc Ước muốn (wish + Past Simple)",
                        "skill_focus": "grammar",
                        "objective": "Phân biệt chuẩn xác First Conditional (khả năng thực tế) với Second Conditional (giả định không có thật / ít khả năng ở hiện tại–tương lai) và sử dụng thành thạo 'If I were you, I would...' cùng 'I wish + Past Simple'.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Chia chuẩn Câu điều kiện loại 2: 'If + S + V2/ed (were), S + would / could / might + V(bare)' — tuyệt đối KHÔNG đặt 'would' trong mệnh đề If!",
                                "Phân biệt rõ sắc thái thực tế vs. giả định giữa First Conditional ('If I get the job, I'll move') và Second Conditional ('If I got a job on Mars, I'd be amazed').",
                                "Sử dụng 'wish + Past Simple / could + V' để diễn đạt mong muốn khác với thực tại hiện nay ('I wish I had more time to read').",
                            ],
                            "introduction": "Khi đưa lời khuyên tinh tế ('If I were you, I'd negotiate the deadline first') hoặc thảo luận các giải pháp giả định ('If our city invested in protected bike lanes, fewer people would drive'), bạn đang dùng chính xác Câu điều kiện loại 2 của bậc B1!",
                            "grammar": [
                                {
                                    "title": "Second Conditional (If + Past Simple, would/could + V) & I wish + Past Simple",
                                    "formula": "Second Conditional: If + S + V2/ed (were), S + would/could/might + V(bare)  |  Wish (hiện tại): S + wish + S + V2/ed / were / could + V",
                                    "explanation": "1) Dù mệnh đề If chia ở thì QUÁ KHỨ ĐƠN, Câu điều kiện loại 2 lại nói về HIỆN TẠI hoặc TƯƠNG LAI mang tính giả định (không có thật ngay lúc này hoặc rất khó xảy ra). 2) Với động từ 'to be', dạng chuẩn trang trọng và lời khuyên là 'were' cho mọi ngôi ('If I were you, I would...'; trong văn nói thân mật 'was' đôi khi xuất hiện nhưng 'If I were you' luôn là chuẩn mực!). 3) 'I wish + Past Simple / could V' diễn đạt điều ta ao ước khác đi so với thực tại bây giờ.",
                                    "affirmative": "If I had a larger budget, I would hire two part-time designers to speed up the launch.",
                                    "negative": "If people didn't rely so heavily on cars, city air would be much cleaner.",
                                    "question": "What would you change first if you were the principal of your school?",
                                    "comparison": "First Conditional: 'If I find a cheaper apartment this week, I will move.' (thực tế có thể xảy ra) vs. Second Conditional: 'If I won a million dollars, I would fund a free community library.' (giả định tưởng tượng).",
                                    "usage": "Đưa lời khuyên khéo léo ('If I were you...'), phân tích giả định 'What if...?' trong giải quyết vấn đề và diễn đạt mong muốn hiện tại.",
                                    "examples": [
                                        "If I were you, I would weigh up the pros and cons before turning down that offer.",
                                        "Could we finish earlier if we split the research into two smaller groups?",
                                        "I wish I lived closer to the metro station so my commute wouldn't take an hour.",
                                        "Many learners wish they could practice speaking with native tutors every day.",
                                    ],
                                    "common_mistakes": [
                                        "Đặt 'would' trong mệnh đề If: ✗ 'If I would have more time, I would learn Japanese' -> ✓ 'If I had more time, I would learn Japanese'.",
                                        "Dùng 'will' ở vế chính khi vế If đã là quá khứ: ✗ 'If I were you, I will accept' -> ✓ 'If I were you, I would accept'.",
                                        "Dùng Hiện tại đơn sau 'wish': ✗ 'I wish I have a car' -> ✓ 'I wish I had a car'.",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "Đối chiếu 1 giây: First vs. Second Conditional & Wish",
                                "steps": [
                                    "Khả năng thực tế (có thể xảy ra) -> If + Present Simple, will + V.",
                                    "Giả định / Lời khuyên ('Nếu tôi là bạn') -> If + Past Simple (were), would/could + V.",
                                    "Ao ước khác thực tại -> I wish + Past Simple ('I wish I knew / had / were / could...').",
                                ],
                                "worked_example": "Nếu tôi là bạn, tôi sẽ xin gia hạn thêm 2 ngày -> If I were you, I would ask for a two-day extension.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu giả định & mong muốn của bạn",
                                "task": "Viết 1 câu lời khuyên ('If I were you,...'), 1 câu giả định cải thiện thành phố bạn ('If our city...'), và 1 câu dùng 'I wish...'.",
                                "self_check": ["Mệnh đề sau 'If' có sạch bóng chữ 'would' và sau 'wish' đã lùi về Past Simple/could chưa?"],
                            },
                            "summary": [
                                "Second Conditional: If + Past Simple (were), S + would/could/might + V(bare) — nói về tình huống giả định ở hiện tại/tương lai.",
                                "Tuyệt đối KHÔNG dùng 'would' trong mệnh đề If.",
                                "I wish + Past Simple / could V diễn đạt mong muốn trái thực tại hiện nay.",
                            ],
                            "knowledge_connection": {
                                "previous": "Đối chiếu trực tiếp với First Conditional ở Unit 9, tạo nền vững chắc cho Third & Mixed Conditionals ở B2 Unit 5!",
                                "next": "Bài 10.3 đọc bài phân tích khoa học về tâm lý ra quyết định ('Analysis Paralysis').",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U10.2] Chọn câu Điều kiện loại 2 ĐÚNG ngữ pháp hoàn toàn:",
                                [
                                    "If I were you, I would negotiate the schedule before turning down the offer.",
                                    "If I would be you, I would negotiate the schedule before turning down the offer.",
                                    "If I were you, I will negotiate the schedule before turning down the offer.",
                                    "If I am you, I would negotiated the schedule right away.",
                                ],
                                "If I were you, I would negotiate the schedule before turning down the offer.",
                                "Second Conditional chuẩn: 'If I were you, I would + V(bare)' — không dùng 'would' trong vế If và không trộn 'will' vào vế chính.",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "[B1 U10.2] Chọn câu dùng 'wish' diễn đạt mong muốn hiện tại ĐÚNG ngữ pháp:",
                                [
                                    "I wish our neighborhood had more shaded parks where children could play safely.",
                                    "I wish our neighborhood has more shaded parks where children can play safely.",
                                    "I wish our neighborhood will have more shaded parks right now.",
                                    "I wish our neighborhood would having more shaded parks.",
                                ],
                                "I wish our neighborhood had more shaded parks where children could play safely.",
                                "Mong muốn khác thực tại hiện nay dùng 'wish + Past Simple' ('had') và 'could'.",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U10.2] Chia động từ trong ngoặc theo Second Conditional (2 từ): 'If public buses ____ (be) more reliable, more commuters ____ (leave) their cars at home.' — Điền phần sau dấu phẩy (2 từ):",
                                ["would leave"],
                                "Vế chính Second Conditional: would + V nguyên mẫu ('would leave').",
                                "would + V",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u10-l3-decision-making-reading",
                        "title": "Bài 10.3: Đọc hiểu Tổng hợp B1 — Vượt qua 'Tê liệt vì Quá nhiều Lựa chọn' (Analysis Paralysis)",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài tâm lý học ứng dụng chuẩn cuối B1 (~220 từ), nắm rõ khái niệm 'analysis paralysis', phân biệt 'maximizers' với 'satisficers' và rút ra 3 chiến lược ra quyết định.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Đọc hiểu trọn vẹn bài viết dài bậc B1 tích hợp toàn bộ ngữ pháp 10 Unit (Narrative Tenses, Relative Clauses, Passive Voice, Modals, Conditionals).",
                                "Phân biệt khái niệm mới trong văn bản dựa vào định nghĩa ngữ cảnh và ví dụ minh họa.",
                            ],
                            "introduction": "Bạn có bao giờ mất 45 phút chỉ để chọn một quán ăn hay một khóa học online rồi cuối cùng chẳng chọn được gì vì sợ chọn sai? Các nhà tâm lý học gọi đó là 'Analysis Paralysis' — hãy đọc cách khắc phục!",
                            "reading": {
                                "title": "Escaping Analysis Paralysis: How to Make Confident Decisions",
                                "text": "Have you ever spent hours comparing twenty laptop models or dozens of career options, only to feel more confused than when you started? Psychologists call this 'analysis paralysis'—a state where overthinking stops you from taking action. Although weighing up the pros and cons is smart, chasing a mythical '100 percent perfect choice' often leads to stress and missed opportunities.\n\nResearch shows that decision-makers tend to fall into two groups: 'maximizers,' who try to examine every possible alternative in case a slightly better one exists, and 'satisficers,' who define clear criteria first and choose the first solid option that meets them. Interestingly, even when maximizers find a slightly better outcome, they often report feeling less satisfied afterward because they keep wondering, 'What if I had chosen differently?'\n\nSo how can you figure out tough decisions more calmly? First, separate reversible choices from irreversible ones. If a decision can easily be changed later—like trying a new study app—set a ten-minute timer and decide quickly. Second, limit yourself to three realistic options instead of twenty. Finally, ask a trusted friend, 'What would you do if you were in my position?' A fresh perspective often cuts through overthinking and helps you move forward with confidence.",
                                "translation": "Bạn đã từng dành hàng giờ so sánh hai mươi mẫu laptop hay hàng tá lựa chọn nghề nghiệp, để rồi càng thêm rối hơn lúc đầu chưa? Các nhà tâm lý học gọi đây là 'tê liệt phân tích' — trạng thái suy nghĩ quá mức khiến bạn không thể hành động. Dù việc cân nhắc lợi – hại là thông minh, chạy theo một 'lựa chọn hoàn hảo 100%' không có thật thường dẫn đến căng thẳng và bỏ lỡ cơ hội.\n\nNghiên cứu cho thấy người ra quyết định thường rơi vào hai nhóm: 'người cầu toàn tối đa' (maximizers), những người cố kiểm tra mọi phương án thay thế phòng khi có phương án nhỉnh hơn chút xíu, và 'người hài lòng có tiêu chí' (satisficers), những người đặt tiêu chí rõ ràng trước rồi chọn phương án vững chắc đầu tiên đáp ứng đủ tiêu chí đó. Điều thú vị là ngay cả khi nhóm maximizers tìm được kết quả nhỉnh hơn một chút, họ thường báo cáo cảm thấy ít hài lòng hơn sau đó vì cứ tự hỏi 'Nhỡ mình chọn khác thì sao?'\n\nVậy làm sao bạn có thể giải quyết những quyết định khó một cách bình tĩnh hơn? Thứ nhất, tách biệt các quyết định có thể đảo ngược với quyết định không thể đảo ngược. Nếu một quyết định có thể dễ dàng thay đổi sau — như thử một ứng dụng học mới — hãy đặt hẹn giờ mười phút và chốt nhanh. Thứ hai, giới hạn bản thân chỉ trong ba phương án thực tế thay vì hai mươi. Cuối cùng, hãy hỏi một người bạn đáng tin cậy: 'Bạn sẽ làm gì nếu ở vị trí của mình?' Một góc nhìn mới mẻ thường cắt ngang sự suy nghĩ quá mức và giúp bạn tự tin bước tiếp.",
                                "key_vocabulary": [
                                    {"word": "analysis paralysis", "meaning": "trạng thái tê liệt vì phân tích/suy nghĩ quá mức"},
                                    {"word": "criteria", "meaning": "các tiêu chí đánh giá (số nhiều của criterion)"},
                                    {"word": "reversible / irreversible", "meaning": "có thể đảo ngược/thay đổi lại / không thể đảo ngược"},
                                    {"word": "cut through overthinking", "meaning": "cắt đứt vòng lặp suy nghĩ quá mức"},
                                ],
                                "strategy_tips": [
                                    "Đối chiếu trực tiếp định nghĩa của 'maximizers' vs. 'satisficers' ở đoạn 2 — rất dễ ra câu hỏi phân biệt chi tiết.",
                                ],
                                "comprehension_questions": [
                                    "How do 'satisficers' make decisions differently from 'maximizers'?",
                                    "Why does the author suggest setting a ten-minute timer for reversible decisions?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Tóm gọn 3 bước thoát khỏi Analysis Paralysis",
                                "steps": [
                                    "1) Phân loại: Reversible (dễ đổi lại -> đặt hẹn giờ 10 phút) vs. Irreversible (cần cân nhắc kỹ).",
                                    "2) Giới hạn còn tối đa 3 phương án thực tế thay vì 20.",
                                    "3) Xin góc nhìn khách quan từ người bạn đáng tin cậy.",
                                ],
                                "worked_example": "Nghịch lý của maximizers: kiểm tra hết mọi phương án nhưng lại hay thấy kém hài lòng hơn vì cứ tiếc nuối phương án khác.",
                            },
                            "independent_practice": {
                                "title": "Tự đánh giá phong cách ra quyết định của bạn",
                                "task": "Viết 2 câu tiếng Anh cho biết bạn nghiêng về 'maximizer' hay 'satisficer' và 1 chiến lược trong bài bạn muốn áp dụng.",
                                "self_check": ["Bạn đã sử dụng từ vựng Unit 10 (weigh up, criteria, reversible, alternative) chưa?"],
                            },
                            "summary": [
                                "Ra quyết định sáng suốt bậc B1: đặt tiêu chí rõ ràng, giới hạn 3 phương án, quyết nhanh với việc có thể đảo ngược và tham khảo góc nhìn khách quan.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp đọc hiểu toàn bộ vốn ngữ pháp 10 Unit B1 (Although, Relative Clauses, in case, Passive 'be changed', Second Conditional 'What would you do if...').",
                                "next": "Bài 10.4 luyện nghe cuộc trò chuyện tư vấn quyết định chuyển thành phố làm việc.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U10.3] Nhóm 'satisficers' đưa ra quyết định khác với 'maximizers' ở điểm nào theo đoạn 2?",
                                [
                                    "Satisficers set clear criteria first and pick the first solid option that meets them, rather than checking every possible alternative.",
                                    "Satisficers refuse to compare key product features and pick the very first item they see completely at random.",
                                    "Satisficers report lower long-term happiness because they constantly obsess over missed alternatives after buying.",
                                    "Satisficers spend several evenings testing at least twenty competing models before making any everyday purchase.",
                                ],
                                "Satisficers set clear criteria first and pick the first solid option that meets them, rather than checking every possible alternative.",
                                "Đoạn 2 định nghĩa trực tiếp: 'satisficers, who define clear criteria first and choose the first solid option that meets them.'",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U10.3] Đối với một quyết định có thể dễ dàng thay đổi sau (reversible choice), tác giả khuyên làm gì?",
                                [
                                    "Set a ten-minute timer and decide quickly",
                                    "Compare at least twenty alternatives over several weeks",
                                    "Avoid making any decision until a perfect choice appears",
                                    "Treat it with the same caution as an irreversible career move",
                                ],
                                "Set a ten-minute timer and decide quickly",
                                "Đoạn 3 nêu rõ: 'If a decision can easily be changed later—like trying a new study app—set a ten-minute timer and decide quickly.'",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U10.3] Theo nghiên cứu trong bài, nhóm 'maximizers' luôn cảm thấy hài lòng hơn sau khi ra quyết định so với nhóm 'satisficers'.",
                                False,
                                "Sai — bài nêu rõ ngay cả khi tìm được kết quả nhỉnh hơn, maximizers 'often report feeling less satisfied afterward'.",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u10-l4-dilemma-advice-listening",
                        "title": "Bài 10.4: Luyện nghe — Tư vấn Tình huống Khó xử: Nhận việc Xa nhà hay Ở lại Quê hương?",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu hội thoại giải quyết tình huống khó xử (dilemma) ở tốc độ chuẩn cuối B1, nắm rõ 2 phương án, lời khuyên dùng Second Conditional và quyết định tạm thời.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Nghe hiểu hội thoại tư vấn cá nhân sử dụng nhiều Second Conditional ('If I were you...', 'If you took...') và 'I wish...'.",
                                "Xác định bước hành động thông minh mà nhân vật quyết định thực hiện trước khi chốt câu trả lời cuối.",
                            ],
                            "introduction": "Khi bạn thân đứng giữa ngã rẽ sự nghiệp, lời khuyên hay không phải là quyết định thay họ, mà là giúp họ đặt câu hỏi đúng và nhìn ra phương án thứ ba! Hãy nghe cuộc trò chuyện giữa Chi và cố vấn Minh.",
                            "listening": _b1_listening(
                                "Chi vừa nhận lời mời làm việc lương cao ở một thành phố khác nhưng băn khoăn vì muốn ở gần gia đình; cô xin lời khuyên từ anh Minh.",
                                "Chi: Minh, I'm stuck in total analysis paralysis. A tech company in Ho Chi Minh City offered me a junior product manager role with a 40 percent raise, and I have until Friday to reply. I wish I knew what the right move is!\nMinh: Congratulations first of all—that's a huge achievement! What's making you hesitate?\nChi: Well, my current team in Da Nang is super supportive, and I'd miss my family if I moved away. At the same time, if I stayed here, I might not get a product management role for another two years.\nMinh: Let's weigh up the pros and cons calmly. First, remember this choice is reversible: if you tried living in Ho Chi Minh City for a year and realized it wasn't right for you, you could always move back with much stronger experience.\nChi: That's true—I hadn't thought of it as reversible!\nMinh: Also, if I were you, I would ask the hiring manager whether they allow working remotely one week per month so you could visit your family regularly. You might come up with a third alternative that gives you the best of both worlds.\nChi: Oh, that's brilliant! I'll email the recruiter this afternoon to ask about hybrid flexibility before I make my final decision on Thursday.",
                                "Chi: Anh Minh ơi, em đang rơi vào trạng thái tê liệt phân tích hoàn toàn rồi. Một công ty công nghệ ở TP.HCM vừa mời em vị trí quản lý sản phẩm tập sự với mức lương tăng 40%, và em có hạn đến thứ Sáu để trả lời. Em ước gì mình biết đâu là bước đi đúng!\nMinh: Trước hết chúc mừng em — đó là thành tựu cực lớn! Điều gì khiến em do dự?\nChi: À, nhóm hiện tại của em ở Đà Nẵng hỗ trợ nhau rất tốt, và em sẽ nhớ gia đình nếu chuyển đi xa. Đồng thời, nếu ở lại đây, có thể phải hai năm nữa em mới có cơ hội làm quản lý sản phẩm.\nMinh: Cùng cân nhắc ưu nhược điểm thật bình tĩnh nhé. Thứ nhất, hãy nhớ lựa chọn này có thể đảo ngược: nếu em thử sống ở TP.HCM một năm và nhận ra không hợp, em luôn có thể quay về với kinh nghiệm mạnh hơn nhiều.\nChi: Đúng thật — em chưa từng nghĩ nó là lựa chọn có thể đảo ngược!\nMinh: Ngoài ra, nếu là em, anh sẽ hỏi quản lý tuyển dụng xem họ có cho phép làm việc từ xa một tuần mỗi tháng để em có thể về thăm gia đình đều đặn không. Em có thể tìm ra phương án thứ ba giúp tận hưởng ưu điểm của cả hai bên.\nChi: Ồ, ý đó hay quá! Chiều nay em sẽ gửi email cho nhà tuyển dụng hỏi về chính sách linh hoạt kết hợp trước khi chốt quyết định cuối cùng vào thứ Năm.",
                                [
                                    "What's making you hesitate? (Điều gì khiến bạn do dự?)",
                                    "a 40 percent raise (mức tăng lương 40%)",
                                    "come up with a third alternative (tìm ra phương án thứ ba)",
                                    "hybrid flexibility (sự linh hoạt làm việc kết hợp)",
                                ],
                                "Lắng nghe 2 góc nhìn tháo gỡ của anh Minh: (1) Coi đây là lựa chọn có thể đảo ngược (1 năm); (2) Hỏi xin làm việc từ xa 1 tuần/tháng.",
                            ),
                            "guided_practice": {
                                "title": "Tổng hợp khung tư vấn từ bài nghe",
                                "steps": [
                                    "Tình huống: Lời mời Product Manager ở TP.HCM (+40% lương, hạn trả lời thứ Sáu) vs. ở lại Đà Nẵng gần gia đình & team thân thiện.",
                                    "Góc nhìn 1: Quyết định có thể đảo ngược sau 1 năm.",
                                    "Góc nhìn 2 (Phương án thứ 3): Hỏi nhà tuyển dụng cho làm từ xa 1 tuần/tháng.",
                                    "Hành động của Chi: Email hỏi recruiter chiều nay -> chốt quyết định vào thứ Năm.",
                                ],
                                "worked_example": "Chi có nhận lời ngay lập tức không? -> Không, chiều nay cô email hỏi chính sách làm việc linh hoạt rồi chốt vào thứ Năm.",
                            },
                            "independent_practice": {
                                "title": "Đưa 1 lời khuyên Second Conditional cho Chi",
                                "task": "Nói thành tiếng 2 câu khuyên Chi dùng 'If I were you, I would...' và nêu lý do rõ ràng.",
                                "self_check": ["Bạn đã tránh nói 'If I were you, I will...' mà dùng chuẩn 'would' chưa?"],
                            },
                            "summary": [
                                "Nghe tư vấn tình huống khó xử chú ý lắng nghe giải pháp dung hòa ('third alternative') và hành động tiếp theo của nhân vật trước hạn chót.",
                            ],
                            "knowledge_connection": {
                                "previous": "Luyện nghe trực tiếp Second Conditional, 'I wish I knew', 'weigh up the pros and cons', 'reversible' của Unit 10.",
                                "next": "Bài 10.5 — Bài Nói & Viết Capstone khép lại toàn bộ giáo trình English B1 Master!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U10.4] Phương án thứ ba ('third alternative') mà anh Minh gợi ý Chi hỏi nhà tuyển dụng là gì?",
                                [
                                    "Asking whether she could work remotely one week per month to visit her family in Da Nang",
                                    "Negotiating for an 80 percent higher base salary instead of accepting the initial 40 percent offer",
                                    "Asking the hiring manager to postpone her start date by two full years while she stays in Da Nang",
                                    "Turning down the job offer immediately by email without asking about flexible work arrangements",
                                ],
                                "Asking whether she could work remotely one week per month to visit her family in Da Nang",
                                "Minh gợi ý: 'ask the hiring manager whether they allow working remotely one week per month so you could visit your family regularly.'",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U10.4] Theo anh Minh, tại sao quyết định chuyển đến TP.HCM của Chi có thể coi là 'reversible' (có thể đảo ngược)?",
                                [
                                    "If she tries it for a year and doesn't like it, she can move back with stronger experience.",
                                    "Because the initial employment contract only covers a one-week trial shift in Ho Chi Minh City.",
                                    "Because the company promised to hold the position open for her until the end of next quarter.",
                                    "Because her family is already planning to move to Ho Chi Minh City.",
                                ],
                                "If she tries it for a year and doesn't like it, she can move back with stronger experience.",
                                "Minh giải thích rõ: 'if you tried living in Ho Chi Minh City for a year and realized it wasn't right for you, you could always move back with much stronger experience.'",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U10.4] Chi quyết định gửi email hỏi nhà tuyển dụng về tính linh hoạt làm việc kết hợp trước khi chốt quyết định vào thứ Năm.",
                                True,
                                "Đúng — Chi chốt: 'I'll email the recruiter this afternoon to ask about hybrid flexibility before I make my final decision on Thursday.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u10-l5-b1-capstone-speaking-writing",
                        "title": "Bài 10.5: Nói & Viết Tổng kết B1 — Giải quyết Tình huống & Thư Tư vấn / Bài luận 160 từ",
                        "skill_focus": "mixed",
                        "objective": "Hoàn thành bài nói xử lý tình huống độc lập (60–90 giây) và viết thư tư vấn hoặc bài luận giải quyết vấn đề chuẩn đầu ra CEFR B1 (150–180 từ) sẵn sàng bước lên B2.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Vận dụng linh hoạt toàn bộ công cụ ngôn ngữ CEFR B1 (Narrative Tenses, Present Perfect, Modals, Passive, Relative Clauses, Conditionals 1 & 2, Linking Words) trong nói và viết tự do.",
                                "Viết hoàn chỉnh văn bản 150–180 từ rõ bố cục, tự nhiên và giàu lập luận thực tế.",
                            ],
                            "introduction": "Chúc mừng bạn đã đi tới Bài 10.5 — bài học thứ 50 và là cột mốc tổng kết giáo trình English B1 Master! Hôm nay bạn sẽ tổng hợp toàn bộ kỹ năng đọc lập bậc Trung cấp (Independent User) trước khi chinh phục bài Kiểm tra Tổng kết B1 (12 câu).",
                            "speaking": {
                                "topic": "Trình bày giải pháp cho tình huống: 'Nếu bạn có thể thay đổi MỘT điều trong hệ thống giáo dục hoặc giao thông ở thành phố bạn, bạn sẽ chọn gì và vì sao?'",
                                "scenario": "Phần nói độc thoại + hỏi đáp mở rộng chuẩn CEFR B1 (90 giây).",
                                "useful_phrases": [
                                    "If I could change one thing in my city, I would focus on...",
                                    "Currently, many residents struggle with..., which leads to...",
                                    "Despite the initial cost, investing in... would have huge long-term benefits.",
                                    "As long as the project is planned carefully, commuters wouldn't have to...",
                                    "Overall, I wish more cities prioritized practical, sustainable solutions like this.",
                                ],
                                "prompts": [
                                    "State your hypothetical change clearly using Second Conditional.",
                                    "Describe the current problem and one real drawback of ignoring it.",
                                    "Explain two concrete benefits and anticipate one counterargument.",
                                ],
                                "sample_dialogue": [
                                    "Examiner: If you could improve one thing about daily life in your city, what would you choose?",
                                    "Candidate: If I had the budget to change one thing, I would build a connected network of shaded, protected bicycle lanes linking universities and residential districts.",
                                    "Examiner: Why do you think that would make a big difference?",
                                    "Candidate: Right now, many students wish they could cycle to class, yet they feel unsafe sharing busy roads with trucks. If safe bike lanes were built, more people would leave motorbikes at home, lowering both rush-hour stress and air pollution.",
                                    "Examiner: Some critics might say it's too hot to cycle here.",
                                    "Candidate: That's a fair point. However, planting green corridors alongside the lanes—as cities like Singapore have done—would lower street temperatures and make short 15-minute rides genuinely pleasant.",
                                ],
                                "pronunciation_focus": "Giữ ngữ điệu tự nhiên khi xử lý câu hỏi phản biện: hạ nhẹ khẳng định 'That's a fair point.' -> nâng nhẹ tự tin ở 'However,...'.",
                                "tips": "Tận dụng toàn bộ kho kiến thức 10 Unit (từ vựng môi trường, giao thông, mệnh đề quan hệ, bị động và Second Conditional) để bài nói sâu sắc vượt trội!",
                            },
                            "writing": {
                                "task": "Chọn 1 đề và viết bài hoàn chỉnh (150–180 từ): (Đề A) Thư tư vấn gửi một người bạn đang phân vân giữa hai lời mời học tập/công việc; HOẶC (Đề B) Bài luận ngắn trả lời: 'If your university or workplace had extra funding, how should it be spent to benefit everyone most?'",
                                "word_count_target": "150–180 từ",
                                "structure_guide": [
                                    "Mở bài (2–3 câu): Nêu bối cảnh và lập trường/lời khuyên chính.",
                                    "Thân bài 1 (4–5 câu): Phân tích phương án/lợi ích chính kèm ví dụ cụ thể (dùng Second Conditional / Relative Clause).",
                                    "Thân bài 2 (4–5 câu): Cân nhắc nhược điểm hoặc đưa phương án thay thế thứ ba (Despite / Unless / If I were you...).",
                                    "Kết bài (2 câu): Chốt lời khuyên/tầm nhìn dài hạn tự tin.",
                                ],
                                "checklist": [
                                    "Đạt 150–180 từ, chia 4 đoạn rõ ràng?",
                                    "Kết hợp tự nhiên ít nhất 3 điểm ngữ pháp cốt lõi B1 (Second Conditional, Passive, Relative Clause, Despite/Unless, Present Perfect)?",
                                    "Không mắc các lỗi kinh điển đã học suốt 10 Unit (If I would, Despite of, cope up with, evidences, I am agree)?",
                                ],
                                "sample_answer": "Dear Chi,\n\nCongratulations on your exciting job offer in Ho Chi Minh City! I completely understand why you feel torn—moving away from a supportive team and your family is never an easy decision, and it is normal to suffer from a little analysis paralysis.\n\nIf I were in your position, I would first treat this move as a reversible experiment rather than a permanent goodbye. Trying the product manager role for one year would give you hands-on leadership experience that might take two or three years to reach locally. If you eventually realized big-city life wasn't right for you, you could always return home with a much stronger CV.\n\nBefore making your final choice, why not negotiate a third alternative? Ask the recruiter whether hybrid flexibility—such as working remotely one week a month—is possible. Despite the longer distance, regular visits home would help you maintain a healthy work-life balance.\n\nWhatever you choose, trust the criteria you set and don't look back. I'm always here if you want to talk it through!\n\nWarmly,\nMinh",
                                "sample_vi": "Chi thân mến,\n\nChúc mừng em với lời mời làm việc đầy hào hứng ở TP.HCM! Anh hoàn toàn hiểu vì sao em thấy giằng co — rời xa một tập thể gắn bó và gia đình chưa bao giờ là quyết định dễ dàng, và việc hơi rơi vào trạng thái tê liệt phân tích cũng rất bình thường.\n\nNếu ở vị trí của em, trước hết anh sẽ xem bước chuyển này như một thử nghiệm có thể đảo ngược thay vì lời tạm biệt vĩnh viễn. Thử sức ở vị trí quản lý sản phẩm trong một năm sẽ mang lại kinh nghiệm lãnh đạo thực chiến mà ở địa phương có thể mất hai đến ba năm mới chạm tới. Nếu sau này em nhận ra nhịp sống thành phố lớn không hợp với mình, em luôn có thể trở về với một hồ sơ mạnh hơn nhiều.\n\nTrước khi chốt lựa chọn cuối cùng, sao không thử thương lượng một phương án thứ ba? Hãy hỏi nhà tuyển dụng xem mô hình linh hoạt kết hợp — như làm việc từ xa một tuần mỗi tháng — có khả thi không. Dù khoảng cách xa hơn, những chuyến về thăm nhà đều đặn sẽ giúp em giữ cân bằng cuộc sống lành mạnh.\n\nDù chọn thế nào, hãy tin vào những tiêu chí em đã đặt ra và đừng ngoái lại nuối tiếc. Anh luôn sẵn sàng nếu em muốn bàn kỹ thêm nhé!\n\nThân mến,\nMinh",
                                "common_errors": [
                                    "Lẫn lộn First và Second Conditional trong cùng một câu ('If I were you, I will ask...').",
                                ],
                            },
                            "guided_practice": {
                                "title": "Danh mục kiểm tra 5 lỗi B1 tuyệt đối không mắc trước bài thi cuối cấp",
                                "steps": [
                                    "1. Không dùng 'will / would' trong mệnh đề If / when / as soon as / unless.",
                                    "2. Không viết 'Despite of' hay 'Although..., but...'.",
                                    "3. Không chia bị động với 'happen', không dùng 'mustn't' để suy luận phủ định (dùng 'can't').",
                                    "4. Không dùng 'that' sau dấu phẩy trong mệnh đề quan hệ không xác định.",
                                    "5. Phân biệt rõ 'be/get used to + V-ing' vs. 'used to + V nguyên mẫu'.",
                                ],
                                "worked_example": "Vượt qua cả 5 bẫy này nghĩa là bạn đã sẵn sàng 100% cho chuẩn đầu ra CEFR B1 và bước sang B2!",
                            },
                            "independent_practice": {
                                "title": "Hoàn thành bài viết Capstone B1 (150–180 từ)",
                                "task": "Chọn Đề A hoặc Đề B ở mục Writing, viết bài hoàn chỉnh và rà soát 5 điểm ngữ pháp cốt lõi trên trước khi làm Final Assessment B1!",
                                "self_check": ["Bài viết đã thể hiện đầy đủ năng lực tự chủ ngôn ngữ bậc CEFR B1 chưa?"],
                            },
                            "summary": [
                                "Chúc mừng bạn đã hoàn tất 50 bài học của English B1 Master — hãy làm bài kiểm tra Unit 10, Chương 5 và Final Assessment B1 (12 câu) để chinh phục cấp độ Trung cấp!",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng kết toàn bộ 5 Chương, 10 Unit và 50 Bài học English B1.",
                                "next": "Hoàn thành Final Assessment B1 để mở đường tiến thẳng lên English B2 Master (Lập luận Học thuật & Chuyên nghiệp)!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U10.5] Chọn câu tư vấn giả định tổng hợp ĐÚNG ngữ pháp hoàn toàn:",
                                [
                                    "If you tried the role for a year and realized it wasn't right, you could always move back with stronger experience.",
                                    "If you would try the role for a year, you can always move back with stronger experiences.",
                                    "Despite of the distance from your family, I wish you have a much better work-life balance next year.",
                                    "If I was knowing the hiring recruiter personally, I will negotiate a remote alternative of moving.",
                                ],
                                "If you tried the role for a year and realized it wasn't right, you could always move back with stronger experience.",
                                "Second Conditional nhất quán ('tried ... realized ... could move back') và 'experience' không đếm được.",
                                "grammar_practice",
                                10,
                            ),
                            _order(
                                "[B1 U10.5] Sắp xếp thành câu lời khuyên giải quyết vấn đề chuẩn B1:",
                                ["If", "I", "were", "you,", "I", "would", "weigh", "up", "all", "alternatives."],
                                "Mẫu câu lời khuyên chuẩn: 'If I were you, I would + V(bare)'.",
                                15,
                            ),
                            _fill(
                                "[B1 U10.5] Điền 1 từ: 'Many commuters wish they ____ (can) cycle safely along shaded bike lanes.'",
                                ["could"],
                                "Sau 'wish' diễn đạt mong muốn khả năng ở hiện tại dùng 'could'.",
                                "Quá khứ của can",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B1 Unit 10 Assessment] Chọn câu ĐÚNG ngữ pháp hoàn toàn về Second Conditional và Wish:",
                        [
                            "I wish I lived nearer to work; if my commute were shorter, I would have more time to exercise.",
                            "I wish I live nearer to work; if my commute would be shorter, I will have more time.",
                            "If we figured out it faster, we wouldn't face any serious consequence yesterday.",
                            "She came up a great alternative of working overtime.",
                        ],
                        "I wish I lived nearer to work; if my commute were shorter, I would have more time to exercise.",
                        "'wish + Past Simple' ('lived') + Second Conditional ('if ... were ..., I would have ...') hoàn toàn chuẩn xác.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[B1 Unit 10 Assessment] Chọn câu sử dụng từ vựng ra quyết định ĐÚNG chuẩn:",
                        [
                            "Before committing to an irreversible decision, weigh up the pros and cons and consider the long-term consequences.",
                            "Before committing to an irreversible decision, weight the pros and cons carefully.",
                            "A reversible choice refers to a high-stakes commitment that can never be modified once signed.",
                            "Analysis paralysis is a structured framework that helps managers resolve dilemmas within ten minutes.",
                        ],
                        "Before committing to an irreversible decision, weigh up the pros and cons and consider the long-term consequences.",
                        "Động từ 'weigh up' (không phải 'weight') và nghĩa chuẩn của 'irreversible' & 'long-term consequences'.",
                        "vocabulary_practice",
                        15,
                    ),
                    _fill(
                        "[B1 Unit 10 Assessment] Điền 1 giới từ đúng: 'Electric buses offer a cleaner alternative ____ private cars in crowded cities.'",
                        ["to"],
                        "Danh từ 'alternative' luôn đi với giới từ 'to' ('an alternative to...').",
                        "2 chữ cái",
                        15,
                    ),
                    _tf(
                        "[B1 Unit 10 Assessment] Trong Câu điều kiện loại 2, mệnh đề If chia Quá khứ đơn nhưng diễn tả tình huống giả định ở hiện tại hoặc tương lai.",
                        True,
                        "Đúng — đó là đặc trưng cốt lõi của Second Conditional ('If I had time now/tomorrow, I would help you').",
                        15,
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[B1 Chương 5] Chọn câu đối chiếu ĐÚNG giữa Điều kiện loại 1 (thực tế) và Điều kiện loại 2 (giả định):",
                [
                    "If the rain stops soon, we'll walk to the forum; if I had a car today, I would drive everyone there.",
                    "If the rain will stop soon, we walk; if I would have a car today, I will drive everyone.",
                    "Unless the rain doesn't stop, we'll cancel; despite of that, we wish we have umbrellas.",
                    "If I were the organizer, I will book the downtown hall as long as it will be free.",
                ],
                "If the rain stops soon, we'll walk to the forum; if I had a car today, I would drive everyone there.",
                "Vế 1 là First Conditional (thực tế: Present Simple + will); vế 2 là Second Conditional (giả định hiện tại: Past Simple + would).",
                "grammar_practice",
                15,
            ),
            _mcq(
                "[B1 Chương 5] Chọn cặp từ hoàn chỉnh: '____ the tight budget, the team ____ a practical alternative.'",
                ["Despite / came up with", "Although / came up with", "Despite of / figured out", "Whereas / weighed"],
                "Despite / came up with",
                "'Despite + cụm danh từ (the tight budget)' và 'came up with + giải pháp'.",
                "grammar_practice",
                15,
            ),
            _fill(
                "[B1 Chương 5] Điền 1 từ duy nhất (khẳng định): 'Unless the client ____ (confirm) by noon, we'll reschedule the session.'",
                ["confirms"],
                "Sau 'Unless' dùng Hiện tại đơn khẳng định với chủ ngữ số ít 'the client' -> 'confirms'.",
                "1 từ",
                15,
            ),
            _order(
                "[B1 Chương 5] Sắp xếp thành câu hoàn chỉnh dùng 'in case':",
                ["Bring", "a", "backup", "adapter", "in", "case", "the", "projector", "fails."],
                "Hành động chuẩn bị phòng hờ trước + 'in case + Present Simple'.",
                15,
            ),
        ],
    },
]

# 12-question comprehensive CEFR B1 Final Assessment spanning all 10 Units & 4 skills
EN_B1_FINAL_ASSESSMENT: list[dict] = [
    _mcq(
        "[B1 Final · Unit 1] Chọn câu phối hợp Past Perfect & Past Simple ĐÚNG trình tự thời gian:",
        [
            "By the time Thao applied for the UX role, she had already built three portfolio case studies.",
            "By the time Thao had applied for the UX role, she already built three portfolio case studies.",
            "By the time Thao applied for the UX role, she has already built three portfolio case studies.",
            "By the time Thao applied for the UX role, she had already build three case studies.",
        ],
        "By the time Thao applied for the UX role, she had already built three portfolio case studies.",
        "Xây portfolio xong TRƯỚC lúc nộp đơn -> Past Perfect ('had already built'); nộp đơn là mốc quá khứ -> Past Simple ('applied').",
        "grammar_practice",
        20,
    ),
    _mcq(
        "[B1 Final · Unit 2] Chọn câu phân biệt ĐÚNG Present Perfect Continuous và Present Perfect Simple:",
        [
            "Bao has been preparing for interviews all month, and he has known his career advisor since 2023.",
            "Bao has been preparing for interviews all month, and he has been knowing his advisor since 2023.",
            "Bao has been sending six applications today, and he graduated since 2022.",
            "I look forward to hear from you after earning my bachelor's certificate.",
        ],
        "Bao has been preparing for interviews all month, and he has known his career advisor since 2023.",
        "Quá trình liên tục -> Continuous ('has been preparing'); động từ trạng thái 'know' -> Simple ('has known').",
        "grammar_practice",
        20,
    ),
    _mcq(
        "[B1 Final · Unit 3] Chọn câu ĐÚNG về mệnh đề thời gian tương lai trong công sở:",
        [
            "As soon as finance sends the updated figures, Minh will share the revised agenda.",
            "As soon as finance will send the updated figures, Minh shares the revised agenda.",
            "We won't launch the update until QA will approve the mobile test report.",
            "Could we cancel tomorrow's meeting to 3 p.m. and collaborate together?",
        ],
        "As soon as finance sends the updated figures, Minh will share the revised agenda.",
        "Mệnh đề thời gian 'As soon as' chia Hiện tại đơn ('sends'); mệnh đề chính dùng 'will share'.",
        "grammar_practice",
        20,
    ),
    _mcq(
        "[B1 Final · Unit 4] Chuyển đúng sang Reported Speech: 'Have you cleared up the misunderstanding?' -> Nam asked Vy...",
        [
            "whether she had cleared up the misunderstanding.",
            "whether had she cleared up the misunderstanding?",
            "that did she clear up the misunderstanding.",
            "if she has clear up the misunderstanding.",
        ],
        "whether she had cleared up the misunderstanding.",
        "Câu hỏi Yes/No tường thuật dùng 'if/whether' + trật tự S + V (không đảo ngữ) và lùi Present Perfect -> Past Perfect.",
        "grammar_practice",
        20,
    ),
    _mcq(
        "[B1 Final · Unit 5] Chọn câu dùng Mệnh đề quan hệ không xác định và 'whose' ĐÚNG:",
        [
            "Kyoto, which attracts slow travelers worldwide, has family teahouses whose recipes are centuries old.",
            "Kyoto, that attracts slow travelers worldwide, has family teahouses who's recipes are centuries old.",
            "Kyoto, where attracts slow travelers worldwide, has teahouses which recipes are old.",
            "Kyoto which attracts travelers has teahouses whose are centuries old.",
        ],
        "Kyoto, which attracts slow travelers worldwide, has family teahouses whose recipes are centuries old.",
        "Sau tên riêng có 2 dấu phẩy dùng 'which' (không 'that'), và sở hữu dùng 'whose recipes'.",
        "grammar_practice",
        20,
    ),
    _mcq(
        "[B1 Final · Unit 6] Chọn câu Bị động ĐÚNG hoàn toàn trong ngữ cảnh an toàn số:",
        [
            "Suspicious links must never be clicked, and thousands of fake accounts have been removed this week.",
            "Suspicious links must never clicked, and a major outage was happened this week.",
            "Every shocking social media headline should verifyed carefully before it is share across public groups.",
            "All employee passwords and private records have been encrypting automatically on the server since March.",
        ],
        "Suspicious links must never be clicked, and thousands of fake accounts have been removed this week.",
        "Modal Passive ('must never be clicked') + Present Perfect Passive ('have been removed') đều chuẩn xác.",
        "grammar_practice",
        20,
    ),
    _mcq(
        "[B1 Final · Unit 7] 'Every café on this street uses paper straws and solar lamps—this district ____ care deeply about sustainability, so plastic waste ____ be a problem here.'",
        ["must / can't", "must / mustn't", "can / mustn't", "might / don't have to"],
        "must / can't",
        "Suy luận khẳng định dựa trên bằng chứng dùng 'must'; suy luận phủ định dùng 'can't' (KHÔNG dùng 'mustn't').",
        "grammar_practice",
        20,
    ),
    _mcq(
        "[B1 Final · Unit 8] Chọn câu phân biệt ĐÚNG 'used to', 'be used to' và 'stop + V-ing':",
        [
            "I used to stay up past midnight, but after I stopped checking my phone in bed, I got used to sleeping by 10:30.",
            "I used to staying up past midnight, and after I stopped to check my phone in bed, I got used to sleep early.",
            "I didn't used to cope up with stress well until I tried to taking walks.",
            "She is used to drink three coffees to prevent burn out.",
        ],
        "I used to stay up past midnight, but after I stopped checking my phone in bed, I got used to sleeping by 10:30.",
        "'used to + V(bare)', 'stopped + V-ing' (bỏ hẳn thói quen) và 'got used to + V-ing' ('sleeping') đều hoàn toàn chính xác.",
        "grammar_practice",
        20,
    ),
    _fill(
        "[B1 Final · Unit 9] Điền 1 từ nối tương phản đúng trước cụm danh từ: '____ the tight budget, the student forum was a complete success.'",
        ["Despite"],
        "Trước cụm danh từ ('the tight budget') dùng 'Despite' (viết hoa đầu câu, không có 'of').",
        "7 chữ cái, bắt đầu bằng D",
        20,
    ),
    _order(
        "[B1 Final · Unit 10] Sắp xếp thành câu Điều kiện loại 2 chuẩn B1:",
        ["If", "cities", "built", "safe", "bike", "lanes,", "more", "people", "would", "cycle."],
        "Second Conditional: If + Past Simple ('built'), S + would + V ('would cycle').",
        20,
    ),
    _tf(
        "[B1 Final · Grammar Check] Câu 'Unless you don't confirm before Friday, we will release your reservation' là câu điều kiện đúng ngữ pháp.",
        False,
        "Sai — 'Unless' đã mang nghĩa 'if... not' nên không dùng phủ định kép; đúng là 'Unless you confirm before Friday, we will release your reservation.'",
        20,
    ),
    _mcq(
        "[B1 Final · Reading] Đọc đoạn ngắn: 'Although pilot trials showed that a four-day workweek reduced burnout, critics note that hospitals require continuous coverage. Researchers conclude it works best as long as leaders redesign workflows rather than squeezing five days of tasks into four.' — Kết luận nào ĐÚNG?",
        [
            "A four-day workweek can lower burnout, but it requires redesigned workflows and may not suit continuous-coverage sectors easily.",
            "Every public hospital has already switched smoothly to a four-day workweek without hiring additional nurses or doctors.",
            "The four-day workweek achieves the strongest productivity gains when managers compress five full days of tasks into four.",
            "Recent pilot trials proved that a shorter four-day workweek sharply increases burnout across software and service teams.",
        ],
        "A four-day workweek can lower burnout, but it requires redesigned workflows and may not suit continuous-coverage sectors easily.",
        "Đoạn văn tổng hợp đầy đủ 3 ý: giảm kiệt sức, khó cho ngành trực liên tục như bệnh viện, và thành công khi thiết kế lại quy trình.",
        "reading_comprehension",
        20,
    ),
]
