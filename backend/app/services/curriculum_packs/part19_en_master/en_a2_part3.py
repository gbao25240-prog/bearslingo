"""English A2 Master Curriculum — Part 3 (Module 5, Units 9-10, 10 full lessons + Final A2 Assessment).

Covers:
- Unit 9: Future Plans, Arrangements, Predictions & First Conditional
- Unit 10: Expressing Opinions, Linking Ideas & Real-World A2 Synthesis
- EN_A2_FINAL_ASSESSMENT (10 capstone questions spanning all 10 Units & 4 skills)
"""

from __future__ import annotations

from app.services.curriculum_packs.part19_en_master.en_a1_part1 import (
    AUDIO_NOTE,
    _fill,
    _match,
    _mcq,
    _order,
    _tf,
)

EN_A2_MODULE_5: list[dict] = [
    # =========================================================================
    # MODULE 5: FUTURE PLANS, OPINIONS & CEFR A2 SYNTHESIS (UNITS 9–10)
    # =========================================================================
    {
        "title": "Chương 5: Kế hoạch Tương lai, Trình bày Quan điểm & Tổng kết A2",
        "description": "Phân biệt các cách diễn đạt tương lai (be going to, Present Continuous, will), sử dụng Câu điều kiện loại 1 (First Conditional), liên từ logic (although/however/because/so) và tổng hợp toàn diện năng lực CEFR A2.",
        "objectives": [
            "Phân biệt chính xác ý định (be going to), lịch hẹn cố định (Present Continuous) và dự đoán/quyết định tức thời (will).",
            "Sử dụng Câu điều kiện loại 1 (If + Present Simple, will + V) để thảo luận kế hoạch và phương án dự phòng.",
            "Diễn đạt quan điểm cá nhân, nối ý mạch lạc bằng because, so, although, however và vượt qua bài đánh giá tổng kết CEFR A2.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 9: FUTURE PLANS, ARRANGEMENTS & PREDICTIONS
            # -----------------------------------------------------------------
            {
                "title": "Unit 9: Future Plans, Arrangements & Predictions",
                "description": "Từ vựng mục tiêu – dự báo, phân biệt will / be going to / Present Continuous và Câu điều kiện loại 1 (First Conditional).",
                "lessons": [
                    {
                        "slug": "en-a2-u9-l1-future-goals-plans-vocab",
                        "title": "Bài 9.1: Mục tiêu tương lai, Lịch hẹn & Dự báo thời tiết – công việc",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác các từ vựng lập kế hoạch (goal, arrangement, schedule, weather forecast, probably, definitely) và cụm động từ tương lai.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt kế hoạch/ý định (plan, goal, intention) với lịch đã hẹn trước (arrangement, schedule).",
                                "Diễn đạt mức độ chắc chắn về tương lai bằng trạng từ tự nhiên: definitely, probably, maybe/perhaps.",
                            ],
                            "introduction": "Để nói về tương lai một cách chính xác ở trình độ A2, bạn không chỉ cần thì động từ mà còn cần diễn tả độ chắc chắn ('definitely' = chắc chắn vs. 'probably' = có lẽ) và kế hoạch dự phòng khi thời tiết hoặc lịch trình thay đổi.",
                            "vocabulary": [
                                {
                                    "word": "goal / achieve a goal",
                                    "reading": "/ɡoʊl/ — /əˈtʃiːv ə ɡoʊl/",
                                    "pos": "noun / verb phrase",
                                    "meaning": "mục tiêu / đạt được mục tiêu",
                                    "example": "My main goal this year is to reach CEFR A2 and speak confidently.",
                                    "example_vi": "Mục tiêu chính năm nay của tôi là đạt trình độ CEFR A2 và nói tự tin.",
                                    "collocations": ["set a goal", "achieve a goal", "long-term goal"],
                                    "context": "Dùng 'set a goal' (đặt mục tiêu) và 'achieve / reach a goal' (đạt mục tiêu).",
                                    "common_mistake": "Nói 'do a goal' -> ✓ 'set a goal' hoặc 'achieve a goal'.",
                                },
                                {
                                    "word": "arrangement / schedule",
                                    "reading": "/əˈreɪndʒ.mənt/ — /ˈskedʒ.uːl/",
                                    "pos": "noun",
                                    "meaning": "sự sắp xếp hẹn trước / lịch trình",
                                    "example": "I've made all the travel arrangements and checked our weekend schedule.",
                                    "example_vi": "Tôi đã sắp xếp xong toàn bộ lịch trình đi lại và kiểm tra kế hoạch cuối tuần.",
                                    "collocations": ["make arrangements", "busy schedule", "ahead of schedule"],
                                    "context": "'make arrangements' chỉ việc đã chốt ngày giờ/đặt vé với người khác.",
                                    "common_mistake": "Dùng 'do arrangements' -> ✓ 'make arrangements'.",
                                },
                                {
                                    "word": "weather forecast",
                                    "reading": "/ˈweð.ɚ ˈfɔːr.kæst/",
                                    "pos": "noun phrase",
                                    "meaning": "dự báo thời tiết",
                                    "example": "According to the weather forecast, it will rain heavily on Sunday afternoon.",
                                    "example_vi": "Theo dự báo thời tiết, chiều Chủ Nhật sẽ mưa to.",
                                    "collocations": ["check the weather forecast", "rain heavily", "clear skies"],
                                    "context": "Cụm mở đầu cực hay ở A2: 'According to the weather forecast, ...'.",
                                    "common_mistake": "Nhầm 'weather' (thời tiết) với 'whether' (liệu rằng).",
                                    "confusable_with": "whether (liệu có... hay không)",
                                },
                                {
                                    "word": "definitely / probably",
                                    "reading": "/ˈdef.ə.nət.li/ — /ˈprɑː.bə.bli/",
                                    "pos": "adverb",
                                    "meaning": "chắc chắn (100%) / có lẽ, nhiều khả năng (~70–80%)",
                                    "example": "I will definitely call you tonight, and I will probably visit you next weekend.",
                                    "example_vi": "Tối nay tôi chắc chắn sẽ gọi cho bạn, và cuối tuần sau nhiều khả năng tôi sẽ ghé thăm bạn.",
                                    "collocations": ["will definitely + V", "probably won't + V"],
                                    "context": "Vị trí cực quan trọng: đứng SAU 'will' ('will probably go') nhưng TRƯỚC 'won't' ('probably won't go')!",
                                    "common_mistake": "Đặt sai vị trí với 'won't': ✗ 'I won't probably go' -> ✓ 'I probably won't go'.",
                                },
                                {
                                    "word": "backup plan",
                                    "reading": "/ˈbæk.ʌp plæn/",
                                    "pos": "noun phrase",
                                    "meaning": "kế hoạch dự phòng",
                                    "example": "If it rains during our picnic, our backup plan is to visit the science museum.",
                                    "example_vi": "Nếu trời mưa trong buổi dã ngoại, kế hoạch dự phòng của chúng tôi là đi bảo tàng khoa học.",
                                    "collocations": ["have a backup plan", "in case of rain", "postpone an event"],
                                    "context": "Từ khóa tự nhiên dùng chung với Câu điều kiện loại 1 ('If..., we will...').",
                                    "common_mistake": "Quên khoảng trắng ở danh từ: 'backup plan' (danh từ ghép) vs. 'back up' (động từ).",
                                },
                            ],
                            "guided_practice": {
                                "title": "Vị trí chuẩn của definitely & probably với will / won't",
                                "steps": [
                                    "Câu khẳng định: S + will + definitely/probably + V ('It will probably rain.').",
                                    "Câu phủ định: S + definitely/probably + won't + V ('It probably won't rain.').",
                                ],
                                "worked_example": "Cô ấy có lẽ sẽ không đến trễ -> She probably won't be late.",
                            },
                            "independent_practice": {
                                "title": "Nêu 2 kế hoạch tuần tới của bạn",
                                "task": "Nói 2 câu: 1 việc bạn chắc chắn làm (will definitely) và 1 việc bạn nhiều khả năng không làm (probably won't).",
                                "self_check": ["Bạn đã đặt 'probably' đứng TRƯỚC 'won't' chưa?"],
                            },
                            "summary": [
                                "Collocations: set/achieve a goal, make arrangements, check the weather forecast, have a backup plan.",
                                "Vị trí trạng từ độ chắc chắn: will + probably + V | probably + won't + V.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết nối với kỹ năng hẹn lịch ở Unit 8 để mở rộng sang kế hoạch tương lai có điều kiện.",
                                "next": "Bài 9.2 hệ thống hóa cách chọn giữa be going to, Present Continuous, will và First Conditional.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu đặt vị trí 'probably' ĐÚNG chuẩn ngữ pháp:",
                                [
                                    "The train probably won't arrive on time because of the heavy rain.",
                                    "The train won't probably arrive on time because of the heavy rain.",
                                    "Probably the train won't to arrive on time.",
                                    "The train will not probably arrives on time.",
                                ],
                                "The train probably won't arrive on time because of the heavy rain.",
                                "Với 'won't', trạng từ 'probably / definitely' phải đứng TRƯỚC 'won't'.",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "Điền 1 động từ đúng collocation: 'Before traveling abroad, you should ____ all your hotel arrangements early.'",
                                ["make"],
                                "Cụm từ chuẩn là 'make arrangements' (không dùng 'do arrangements').",
                                "4 chữ cái",
                                10,
                            ),
                            _match(
                                "Nối cụm từ với nghĩa tiếng Việt chính xác:",
                                {
                                    "weather forecast": "dự báo thời tiết",
                                    "achieve a goal": "đạt được mục tiêu",
                                    "backup plan": "kế hoạch dự phòng",
                                    "definitely": "chắc chắn 100%",
                                },
                                "Ghi nhớ các cụm từ này cho toàn bộ Unit 9 về kế hoạch tương lai.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u9-l2-future-forms-first-conditional-grammar",
                        "title": "Bài 9.2: Ngữ pháp — So sánh 3 dạng Tương lai (going to / Present Continuous / will) & Điều kiện loại 1",
                        "skill_focus": "grammar",
                        "objective": "Chọn đúng dạng tương lai theo tình huống (ý định vs. lịch chốt vs. quyết định tức thời/dự đoán) và chia chuẩn First Conditional (If + Present Simple, will + V).",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt 3 thì tương lai A2: 'be going to' (ý định đã có sẵn), 'Present Continuous' (lịch hẹn đã chốt ngày giờ/người), 'will' (quyết định ngay lúc nói, lời hứa, dự đoán chung).",
                                "Chia chuẩn Câu điều kiện loại 1: 'If + S + V(Present Simple), S + will/won't + V(bare)' — tuyệt đối KHÔNG đặt 'will' trong mệnh đề 'If'!",
                            ],
                            "introduction": "Tại sao tiếng Anh có tới 3 cách nói 'sẽ'? Vì mỗi cách thể hiện mức độ chuẩn bị khác nhau! Và khi lên kế hoạch có điều kiện ('Nếu trời mưa, ta sẽ...'), quy tắc sắt của tiếng Anh là mệnh đề 'If' LUÔN chia Hiện tại đơn, KHÔNG BAO GIỜ dùng 'will'.",
                            "grammar": [
                                {
                                    "title": "Future Forms (be going to / Present Continuous / will) & First Conditional",
                                    "formula": "Ý định: S + am/is/are going to + V  |  Lịch chốt: S + am/is/are + V-ing  |  Tức thời/Dự đoán: S + will + V  |  Điều kiện 1: If + Present Simple, S + will + V",
                                    "explanation": "1) 'be going to': bạn đã có ý định trước lúc nói ('I'm going to save money for a laptop'). 2) Present Continuous: đã hẹn với người khác hoặc đặt vé/chỗ rồi ('I'm meeting Dr. Lee at 3 p.m. tomorrow'). 3) 'will': nảy ra ngay lúc nói ('Oh, it's cold—I'll close the window'), lời hứa ('I'll help you'), hoặc dự đoán ('I think it will rain'). 4) First Conditional nói về tình huống có thật, rất có thể xảy ra ở tương lai.",
                                    "affirmative": "If the weather is sunny tomorrow, we will have a picnic in the park.",
                                    "negative": "If you don't leave now, you won't catch the 8:00 train.",
                                    "question": "What will you do if your flight is delayed?",
                                    "comparison": "I'm going to study Spanish next year (ý định cá nhân) vs. I'm flying to Tokyo on Friday at 9 a.m. (vé và lịch đã chốt chắc chắn) vs. Hold on, I'll carry that bag for you (quyết định ngay tức khắc).",
                                    "usage": "Lập kế hoạch học tập, đặt lịch hẹn, đưa ra đề nghị giúp đỡ và xây dựng phương án dự phòng.",
                                    "examples": [
                                        "Look at those dark clouds! It's going to rain in a few minutes.",
                                        "We're having dinner with Minh's parents at 7 p.m. this Saturday.",
                                        "Don't worry about the boxes—I'll help you move them right now.",
                                        "If she practices 20 minutes every day, she will pass the A2 exam easily.",
                                    ],
                                    "common_mistakes": [
                                        "Đặt 'will' trong mệnh đề If: ✗ 'If it will rain, we will stay home' -> ✓ 'If it rains, we will stay home'.",
                                        "Quên chia -s ở Hiện tại đơn trong mệnh đề If: ✗ 'If he arrive late, we will start' -> ✓ 'If he arrives late, we will start'.",
                                        "Dùng 'will' cho lịch hẹn đã đặt trước từ lâu: nên dùng Present Continuous hoặc 'be going to'.",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "Kiểm tra nhanh 4 tình huống tương lai",
                                "steps": [
                                    "Quyết định ngay lúc nói / giúp ngay -> will ('The phone is ringing. I'll answer it!').",
                                    "Ý định cá nhân / có dấu hiệu thấy rõ -> be going to ('Look at the clouds! It's going to rain.').",
                                    "Đã chốt giờ & địa điểm với người khác -> Present Continuous ('I'm seeing the dentist at 4 p.m.').",
                                    "Câu có 'If...' -> Mệnh đề If chia Hiện tại đơn; mệnh đề chính chia will/won't + V.",
                                ],
                                "worked_example": "Nếu trời mưa, chúng tôi sẽ đi bảo tàng -> If it rains, we will go to the museum.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu tương lai về cuối tuần này",
                                "task": "Viết 1 câu bằng 'be going to' (ý định), 1 câu bằng Present Continuous (lịch đã chốt) và 1 câu First Conditional (kế hoạch dự phòng).",
                                "self_check": ["Mệnh đề sau 'If' có sạch bóng từ 'will' và chia đúng -s/-es với he/she/it chưa?"],
                            },
                            "summary": [
                                "will = quyết định ngay lúc nói, lời hứa, dự đoán; be going to = ý định sẵn có / dấu hiệu hiện tại; Present Continuous = lịch hẹn đã chốt.",
                                "First Conditional: If + Present Simple, S + will/won't + V(bare) (KHÔNG BAO GIỜ dùng 'will' ngay sau 'If').",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp Present Simple & Present Continuous từ A1 thành hệ thống tương lai hoàn chỉnh của A2.",
                                "next": "Bài 9.3 đọc kế hoạch chuyến dã ngoại cuối tuần với nhiều phương án điều kiện loại 1.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu Điều kiện loại 1 ĐÚNG ngữ pháp hoàn toàn:",
                                [
                                    "If it rains on Sunday morning, we will move the workshop indoors.",
                                    "If it will rain on Sunday morning, we will move the workshop indoors.",
                                    "If it rain on Sunday morning, we will move the workshop indoors.",
                                    "If it rained on Sunday morning, we will move the workshop indoors.",
                                ],
                                "If it rains on Sunday morning, we will move the workshop indoors.",
                                "Mệnh đề 'If' chia Hiện tại đơn ('it rains', không dùng 'will'); mệnh đề chính dùng 'will + V nguyên mẫu'.",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "Tình huống: Bạn thấy đồng nghiệp đang bê thùng sách rất nặng và đề nghị giúp NGAY LÚC ĐÓ. Chọn câu tự nhiên nhất:",
                                [
                                    "Wait a second—I'll help you carry those books!",
                                    "Wait a second—I'm helping you carry those books next month!",
                                    "Wait a second—I'm going to help you carry those books yesterday!",
                                    "Wait a second—I help you to carrying those books!",
                                ],
                                "Wait a second—I'll help you carry those books!",
                                "Quyết định tức thời ngay tại thời điểm nói luôn dùng 'will' ('I'll help you').",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "Chia dạng đúng của 'miss': 'If we don't leave in five minutes, we ____ the last bus.' (2 từ)",
                                ["will miss"],
                                "First Conditional: mệnh đề If đã ở Hiện tại đơn -> mệnh đề chính dùng 'will + V' ('will miss').",
                                "will + động từ",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u9-l3-weekend-trip-plan-reading",
                        "title": "Bài 9.3: Đọc hiểu — Email kế hoạch Chuyến dã ngoại & Phương án dự phòng",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu email tổ chức sự kiện A2 (160 từ), phân biệt lịch đã chốt, kế hoạch dự phòng điều kiện và nhiệm vụ từng thành viên.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Xác định nhanh các điều kiện 'If...' và hành động tương ứng trong email nhóm.",
                                "Phân biệt việc đã đặt xong (Present Continuous / Past Simple) với việc sẽ làm tùy thời tiết (First Conditional).",
                            ],
                            "introduction": "Email điều phối chuyến đi nhóm thường dày đặc lịch hẹn và câu điều kiện dự phòng. Hãy đọc kỹ từng câu 'If...' để không bỏ sót thay đổi khi thời tiết xấu!",
                            "reading": {
                                "title": "Email: Final Plan for Sunday's Eco-Park Trip",
                                "text": "Hi everyone,\n\nI'm writing to confirm our arrangements for this Sunday's club trip to Green Valley Eco-Park. We're meeting in front of the university main gate at 7:30 a.m., and our hired minibus is leaving sharply at 7:45 a.m. Please arrive on time—if anyone arrives late, we won't be able to wait because the driver has a strict schedule.\n\nAccording to the weather forecast, the morning will probably be sunny, so we're going to cycle around the lake and have a picnic lunch under the trees. However, if it starts raining in the afternoon, our backup plan is to visit the nearby ceramic village, where we can try making pottery indoors. Nam has already bought drinking water and fruit, and Linh is bringing first-aid supplies. Don't forget sunscreen, a hat, and a light raincoat just in case. If you have any questions, send me a message and I'll reply right away!\n\nSee you Sunday,\nKhoa",
                                "translation": "Chào mọi người,\n\nMình viết email này để xác nhận lịch trình chuyến đi của câu lạc bộ tới Công viên Sinh thái Green Valley vào Chủ Nhật này. Chúng ta gặp nhau trước cổng chính trường đại học lúc 7:30 sáng và xe minibus thuê riêng sẽ khởi hành đúng 7:45 sáng. Mọi người nhớ đến đúng giờ nhé — nếu ai đến muộn, chúng ta sẽ không thể đợi vì tài xế có lịch rất chặt.\n\nTheo dự báo thời tiết, buổi sáng nhiều khả năng sẽ nắng nên chúng ta sẽ đạp xe quanh hồ và ăn trưa dã ngoại dưới tán cây. Tuy nhiên, nếu buổi chiều trời bắt đầu mưa, kế hoạch dự phòng của chúng ta là thăm làng gốm gần đó, nơi mọi người có thể thử làm gốm trong nhà. Nam đã mua sẵn nước uống và trái cây, còn Linh mang theo hộp sơ cứu. Đừng quên kem chống nắng, mũ và áo mưa mỏng phòng hờ nhé. Nếu bạn có câu hỏi gì cứ nhắn mình, mình sẽ trả lời ngay!\n\nHẹn gặp Chủ Nhật,\nKhoa",
                                "key_vocabulary": [
                                    {"word": "sharply at 7:45", "meaning": "đúng boong 7:45 (không chậm phút nào)"},
                                    {"word": "first-aid supplies", "meaning": "đồ sơ cứu y tế"},
                                    {"word": "just in case", "meaning": "phòng hờ, đề phòng"},
                                    {"word": "pottery", "meaning": "đồ gốm / nghệ thuật làm gốm"},
                                ],
                                "strategy_tips": [
                                    "Gạch chân giờ GẶP (7:30) khác với giờ XE CHẠY (7:45), và đối chiếu phương án nắng vs. phương án mưa.",
                                ],
                                "comprehension_questions": [
                                    "Why can't the group wait for latecomers?",
                                    "What will the club do if it rains on Sunday afternoon?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Tách rõ lịch chính và kế hoạch dự phòng",
                                "steps": [
                                    "Lịch chốt: Meet 7:30 at main gate; Minibus leaves 7:45 sharply.",
                                    "Trời nắng: Cycle around the lake + picnic lunch.",
                                    "Nếu trời mưa chiều: Visit ceramic village & make pottery indoors.",
                                ],
                                "worked_example": "Ai mang đồ sơ cứu? -> Linh ('Linh is bringing first-aid supplies').",
                            },
                            "independent_practice": {
                                "title": "Viết 1 câu nhắc nhở kèm 'just in case'",
                                "task": "Viết 2 câu hướng dẫn chuẩn bị cho một chuyến đi của riêng bạn có dùng 'If...' và 'just in case'.",
                                "self_check": ["Bạn đã chia Hiện tại đơn ngay sau 'If' chưa?"],
                            },
                            "summary": [
                                "Email lập kế hoạch chuẩn A2 kết hợp mượt 3 thì tương lai: Present Continuous (lịch chốt), be going to (hoạt động dự kiến), will + First Conditional (phương án dự phòng & lời hứa).",
                            ],
                            "knowledge_connection": {
                                "previous": "Ứng dụng trực tiếp 3 thì tương lai và Câu điều kiện loại 1 từ Bài 9.2.",
                                "next": "Bài 9.4 luyện nghe cuộc trò chuyện về mục tiêu học tập & dự định năm tới.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chuyến xe minibus sẽ rời cổng chính đại học lúc mấy giờ?",
                                ["7:45 a.m.", "7:30 a.m.", "8:00 a.m.", "7:15 a.m."],
                                "7:45 a.m.",
                                "Email nêu: 'We're meeting ... at 7:30 a.m., and our hired minibus is leaving sharply at 7:45 a.m.'",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "Kế hoạch dự phòng nếu chiều Chủ Nhật trời mưa là gì?",
                                [
                                    "Visit a nearby ceramic village and try making pottery indoors",
                                    "Cancel the entire trip and go home early",
                                    "Cycle faster around the lake in raincoats",
                                    "Have a picnic inside the minibus",
                                ],
                                "Visit a nearby ceramic village and try making pottery indoors",
                                "Khoa viết: 'if it starts raining in the afternoon, our backup plan is to visit the nearby ceramic village, where we can try making pottery indoors.'",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "Nam là người phụ trách mang hộp đồ sơ cứu y tế cho chuyến đi.",
                                False,
                                "Nam mua nước uống & trái cây; LINH mới là người mang đồ sơ cứu ('Linh is bringing first-aid supplies').",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u9-l4-future-goals-listening",
                        "title": "Bài 9.4: Luyện nghe — Chia sẻ Dự định Học tập & Kế hoạch Năm tới",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu hội thoại giữa hai người bạn bàn về kế hoạch học tập và nghề nghiệp 6 tháng tới, phân biệt điều chắc chắn và điều còn phụ thuộc điều kiện.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt ý định chắc chắn ('I'm definitely going to...', 'I'm starting...') với dự đoán/điều kiện ('If I save enough money, I'll...').",
                                "Ghi nhận lý do và mốc thời gian cho từng mục tiêu của mỗi nhân vật.",
                            ],
                            "introduction": "Khi hai người bạn nói về dự định năm tới, hãy chú ý lắng nghe những câu có 'probably' và 'If...' — chúng tiết lộ điều gì còn chưa chắc chắn!",
                            "listening": {
                                "audio_status": "tts_only",
                                "audio_notice": AUDIO_NOTE,
                                "playback_speed_hint": "Nghe 0.9x lần 1 để chia 2 cột [Quynh / David], 1.0x lần 2 để kiểm tra chi tiết điều kiện.",
                                "scenario": "Quỳnh và David uống cà phê và kể cho nhau nghe kế hoạch 6 tháng tới.",
                                "transcript": "David: So Quynh, what are you going to do after you finish your A2 English course next month?\nQuynh: First, I'm taking a short break for one week to visit my grandparents in Hue—I've already bought the train ticket! After that, I'm going to start B1 classes because my goal is to apply for an exchange semester next year.\nDavid: That's awesome! Will you study abroad in Europe or Asia?\nQuynh: I'm not completely sure yet. If I get a scholarship, I'll probably choose the Netherlands. If not, I'll apply to a university in Singapore, which is closer to home. What about you, David?\nDavid: I'm starting a new job as a junior web developer on Monday! I'm a little nervous, so I'm going to spend this weekend reviewing my notes. If the first month goes well, I'll celebrate by taking a weekend trip to Da Lat.",
                                "transcript_vi": "David: Vậy Quỳnh ơi, bạn định làm gì sau khi học xong khóa tiếng Anh A2 vào tháng tới?\nQuỳnh: Đầu tiên mình nghỉ ngắn một tuần để về thăm ông bà ở Huế — mình đã mua vé tàu rồi! Sau đó mình sẽ bắt đầu học lớp B1 vì mục tiêu của mình là nộp hồ sơ chương trình trao đổi sinh viên vào năm sau.\nDavid: Tuyệt quá! Bạn sẽ du học ở châu Âu hay châu Á?\nQuỳnh: Mình chưa chắc hoàn toàn. Nếu nhận được học bổng, nhiều khả năng mình sẽ chọn Hà Lan. Nếu không, mình sẽ nộp vào một trường đại học ở Singapore vì gần nhà hơn. Còn bạn thì sao, David?\nDavid: Thứ Hai này mình bắt đầu công việc mới làm lập trình viên web mới ra trường! Mình hơi hồi hộp nên cuối tuần này mình sẽ ôn lại ghi chép. Nếu tháng đầu tiên suôn sẻ, mình sẽ ăn mừng bằng một chuyến đi Đà Lạt cuối tuần.",
                                "key_expressions": [
                                    "take a short break (nghỉ ngơi ngắn ngày)",
                                    "an exchange semester (học kỳ trao đổi sinh viên)",
                                    "If not, ... (Nếu không thì, ...)",
                                    "goes well (diễn ra suôn sẻ)",
                                ],
                                "listening_strategy": "Chú ý từ khóa 'I've already bought the train ticket' -> đây là lịch CHẮC CHẮN, còn 'If I get a scholarship' -> điều kiện cho lựa chọn Hà Lan.",
                            },
                            "guided_practice": {
                                "title": "So sánh kế hoạch Quỳnh vs. David",
                                "steps": [
                                    "Quỳnh (Chắc chắn): 1 week in Hue (already bought ticket) -> start B1 classes.",
                                    "Quỳnh (Điều kiện): Scholarship -> Netherlands | No scholarship -> Singapore.",
                                    "David: Starts junior web developer job on Monday; if month 1 goes well -> weekend trip to Da Lat.",
                                ],
                                "worked_example": "Khi nào Quỳnh chọn Hà Lan? -> If she gets a scholarship.",
                            },
                            "independent_practice": {
                                "title": "Kể 2 dự định sau khi xong khóa A2 của bạn",
                                "task": "Nói to kế hoạch của bạn dùng 'After I finish A2, I'm going to...' và 'If..., I'll...'.",
                                "self_check": ["Bạn có chia Hiện tại đơn sau 'After' và 'If' không?"],
                            },
                            "summary": [
                                "Phân biệt mạch lạc: việc đã đặt vé (Present Continuous) -> ý định tiếp theo (be going to) -> phương án tùy hoàn cảnh (First Conditional + probably).",
                            ],
                            "knowledge_connection": {
                                "previous": "Củng cố nghe hiểu cả 3 dạng tương lai + điều kiện loại 1 trong hội thoại đời thường.",
                                "next": "Bài 9.5 luyện Nói phỏng vấn về dự định tương lai & Viết kế hoạch học tập 6 tháng tới.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Trong điều kiện nào Quỳnh nhiều khả năng sẽ chọn học ở Hà Lan (the Netherlands)?",
                                [
                                    "If she gets a scholarship",
                                    "If she buys a train ticket to Hue",
                                    "If David gets a web developer job",
                                    "If she skips the B1 course",
                                ],
                                "If she gets a scholarship",
                                "Quỳnh nói: 'If I get a scholarship, I'll probably choose the Netherlands.'",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "David sẽ làm gì vào cuối tuần này trước khi bắt đầu công việc mới vào thứ Hai?",
                                [
                                    "Review his notes",
                                    "Take a weekend trip to Da Lat",
                                    "Visit his grandparents in Hue",
                                    "Apply to a university in Singapore",
                                ],
                                "Review his notes",
                                "David chia sẻ: 'I'm going to spend this weekend reviewing my notes.' (Đi Đà Lạt là sau khi tháng đầu suôn sẻ).",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "Quỳnh đã mua sẵn vé tàu để về Huế thăm ông bà.",
                                True,
                                "Quỳnh nói rõ: 'I've already bought the train ticket!'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u9-l5-future-plans-speaking-writing",
                        "title": "Bài 9.5: Nói & Viết — Trình bày Kế hoạch Cá nhân & Thư lên lịch cuối tuần",
                        "skill_focus": "mixed",
                        "objective": "Trò chuyện tự tin về mục tiêu tương lai gần và viết email kế hoạch cuối tuần (80–100 từ) có đủ lịch chốt, hoạt động dự kiến và phương án dự phòng.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Trả lời trôi chảy câu hỏi 'What are your plans for next weekend / next year?' mà không dùng lặp mãi một mẫu câu.",
                                "Viết email lên kế hoạch cuối tuần rõ giờ giấc và có ít nhất 1 câu Điều kiện loại 1.",
                            ],
                            "introduction": "Biết cách trình bày kế hoạch rõ ràng kèm phương án dự phòng giúp bạn vừa đạt điểm cao phần Nói/Viết A2, vừa cực kỳ hữu ích trong công việc thực tế.",
                            "speaking": {
                                "topic": "Chia sẻ kế hoạch cuối tuần và mục tiêu học tập 6 tháng tới",
                                "scenario": "Giáo viên hoặc bạn cùng lớp hỏi bạn về kế hoạch cuối tuần này và mục tiêu tiếng Anh sắp tới.",
                                "useful_phrases": [
                                    "On Saturday morning, I'm meeting my friends at...",
                                    "I'm going to spend more time practicing listening and speaking.",
                                    "My main goal is to finish A2 and move up to B1.",
                                    "If the weather is nice, we'll go cycling; if it rains, we'll visit a café instead.",
                                ],
                                "prompts": [
                                    "What are you doing this weekend? (Use Present Continuous for fixed arrangements.)",
                                    "What are you going to improve in your English over the next three months?",
                                    "What will you do if it rains during your weekend plans?",
                                ],
                                "sample_dialogue": [
                                    "A: What are your plans for this weekend, Hoang?",
                                    "B: On Saturday morning, I'm meeting my cousin for breakfast, and in the afternoon I'm going to tidy my room and review Unit 9.",
                                    "A: What about Sunday? Are you going anywhere?",
                                    "B: If the weather is sunny, my friends and I will ride our bikes to the botanical garden. If it rains, we'll probably watch a comedy at home instead.",
                                    "A: Sounds like a great backup plan!",
                                ],
                                "pronunciation_focus": "Rút gọn tự nhiên dạng nói: 'going to' thường đọc nhẹ là /ˈɡoʊ.ɪŋ tə/ (khi nói nhanh là /ˈɡʌn.ə/ trong hội thoại thân mật), 'I will' -> 'I'll' (/aɪl/).",
                                "tips": "Kết hợp ít nhất 2 thì tương lai khác nhau trong câu trả lời để thể hiện khả năng kiểm soát ngữ pháp A2.",
                            },
                            "writing": {
                                "task": "Viết một email (80–100 từ) gửi bạn thân để lên kế hoạch cho ngày Chủ Nhật sắp tới: nêu giờ gặp (Present Continuous), ý định hoạt động (be going to), phương án dự phòng thời tiết (If + Present Simple, will) và lời hẹn.",
                                "word_count_target": "80–100 từ",
                                "structure_guide": [
                                    "Mở đầu thân mật: Hi [Tên], I'm really excited about our Sunday plan!",
                                    "Lịch chốt: Giờ gặp & địa điểm (Present Continuous).",
                                    "Hoạt động chính: Ý định ăn uống/tham quan (be going to).",
                                    "Phương án dự phòng: Câu điều kiện loại 1 nếu trời mưa/đông.",
                                    "Kết thư: Hỏi xác nhận & hứa sẽ đặt vé/mang đồ (will).",
                                ],
                                "checklist": [
                                    "Đã dùng đủ cả Present Continuous, be going to và First Conditional (If..., will...)?",
                                    "Không có lỗi 'If it will rain'?",
                                    "Độ dài đạt 80–100 từ?",
                                ],
                                "sample_answer": "Hi Linh,\n\nI'm really excited about our plan for this Sunday! I'm meeting you at the central book street at 9:00 a.m., right? First, we're going to browse the new English novels and grab iced coffee at our favorite café. According to the weather forecast, it will probably be warm and sunny in the morning. However, if it starts raining after lunch, we'll go to the art museum nearby instead—that's our backup plan! Let me know if 9:00 a.m. still works for you, and I'll bring the travel photos I promised to show you.\n\nSee you soon,\nMai",
                                "sample_vi": "Chào Linh,\n\nMình rất hào hứng về kế hoạch Chủ Nhật này của tụi mình! Mình sẽ gặp cậu ở đường sách trung tâm lúc 9:00 sáng đúng không? Đầu tiên tụi mình sẽ dạo xem tiểu thuyết tiếng Anh mới và mua cà phê đá ở quán quen. Theo dự báo thời tiết, buổi sáng có lẽ sẽ ấm áp và có nắng. Tuy nhiên, nếu sau bữa trưa trời bắt đầu mưa, tụi mình sẽ sang bảo tàng mỹ thuật gần đó — đó là kế hoạch dự phòng! Nhắn mình xem 9:00 sáng vẫn ổn nhé, mình sẽ mang ảnh du lịch đã hứa cho cậu xem.\n\nHẹn sớm gặp cậu,\nMai",
                                "common_errors": [
                                    "Lạm dụng 'will' cho mọi câu trong bài thay vì phân biệt lịch chốt và ý định.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra nhanh 3 dạng tương lai trong bài viết",
                                "steps": [
                                    "Lịch hẹn 9:00 a.m. -> 'I'm meeting you...'",
                                    "Hoạt động dự định -> 'we're going to browse...'",
                                    "Điều kiện mưa & lời hứa mang ảnh -> 'if it starts raining..., we'll go...' & 'I'll bring...'",
                                ],
                                "worked_example": "Ba sắc thái tương lai khác nhau nằm gọn trong 1 email tự nhiên!",
                            },
                            "independent_practice": {
                                "title": "Soạn email kế hoạch cuối tuần 85 từ của bạn",
                                "task": "Viết email gửi một người bạn theo 5 bước trên và tự kiểm tra checklist.",
                                "self_check": ["Có câu nào vi phạm quy tắc 'không dùng will sau If' không?"],
                            },
                            "summary": [
                                "Phối hợp Present Continuous + be going to + will + First Conditional giúp bài nói và viết tương lai đạt chuẩn A2 xuất sắc.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng kết toàn bộ Unit 9.",
                                "next": "Hoàn thành Unit 9 Assessment rồi tiến vào Unit 10 — Unit cuối cùng của English A2 (Trình bày quan điểm & Tổng hợp 4 kỹ năng)!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu ghép kế hoạch & điều kiện ĐÚNG hoàn toàn:",
                                [
                                    "If the café is too crowded, we'll walk to the bakery across the street.",
                                    "If the café will be too crowded, we walk to the bakery across the street.",
                                    "If the café is too crowded, we walking to the bakery.",
                                    "If the café are crowded, we will going to the bakery.",
                                ],
                                "If the café is too crowded, we'll walk to the bakery across the street.",
                                "Mệnh đề If chia Hiện tại đơn ('the café is'), mệnh đề chính dùng 'will + V' ('we'll walk').",
                                "grammar_practice",
                                10,
                            ),
                            _order(
                                "Sắp xếp thành câu nêu mục tiêu học tập rõ ràng:",
                                ["My", "main", "goal", "is", "to", "reach", "CEFR", "A2", "this", "year."],
                                "Cấu trúc 'My main goal is to + V nguyên mẫu'.",
                                15,
                            ),
                            _fill(
                                "Điền dạng đúng của 'start': 'If it ____ raining, we will move indoors.'",
                                ["starts"],
                                "Chủ ngữ 'it' ở Hiện tại đơn trong mệnh đề If -> 'starts'.",
                                "1 từ",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[Unit 9 Review] Chọn câu phân biệt ĐÚNG 3 dạng tương lai:",
                        [
                            "I'm seeing my dentist at 3 p.m. tomorrow, and if I finish early, I'll call you.",
                            "I'm seeing my dentist at 3 p.m. tomorrow, and if I will finish early, I call you.",
                            "I see my dentist tomorrow, and I won't probably call you.",
                            "Look at those dark clouds! It probably won't going to rain.",
                        ],
                        "I'm seeing my dentist at 3 p.m. tomorrow, and if I finish early, I'll call you.",
                        "Lịch hẹn cố định -> Present Continuous ('I'm seeing'); điều kiện loại 1 -> 'if I finish..., I'll call'.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[Unit 9 Review] Chọn câu đặt 'definitely' đúng vị trí:",
                        [
                            "She definitely won't miss her best friend's graduation.",
                            "She won't definitely miss her best friend's graduation.",
                            "She will miss definitely her best friend's graduation.",
                            "Definitely she won't to miss her friend's graduation.",
                        ],
                        "She definitely won't miss her best friend's graduation.",
                        "'definitely / probably' luôn đứng TRƯỚC 'won't'.",
                        "grammar_practice",
                        15,
                    ),
                    _fill(
                        "[Unit 9 Review] Điền 1 từ: 'If he ____ (study) every evening, he will pass the final test.'",
                        ["studies"],
                        "Chủ ngữ ngôi 3 số ít 'he' ở Hiện tại đơn: study -> 'studies'.",
                        "1 từ",
                        15,
                    ),
                    _tf(
                        "[Unit 9 Review] Trong Câu điều kiện loại 1, ta có thể dùng 'will' ở cả hai vế ('If it will rain, we will stay home').",
                        False,
                        "TUYỆT ĐỐI không dùng 'will' trong mệnh đề chứa 'If' ở First Conditional.",
                        15,
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 10: EXPRESSING OPINIONS, REAL-WORLD COMMUNICATION & A2 REVIEW
            # -----------------------------------------------------------------
            {
                "title": "Unit 10: Expressing Opinions, Real-World Communication & A2 Review",
                "description": "Liên từ lập luận (because, so, although, however), bày tỏ – đồng tình – phản hồi quan điểm lịch sự và tổng hợp trọn vẹn kỹ năng CEFR A2 chuẩn bị lên B1.",
                "lessons": [
                    {
                        "slug": "en-a2-u10-l1-opinions-communication-vocab",
                        "title": "Bài 10.1: Bày tỏ Quan điểm, Đồng tình & Phản hồi Lịch sự",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng thành thạo các cụm từ trình bày ý kiến (In my opinion, I believe that, agree with, point of view, advantage/disadvantage) trong thảo luận đời sống.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Mở đầu quan điểm tự nhiên thay vì chỉ nói mãi 'I think': In my opinion, From my point of view, Personally, I believe that...",
                                "Đồng ý và không đồng ý một cách lịch sự, xây dựng ('I completely agree', 'That's a good point, but...').",
                            ],
                            "introduction": "Ở cuối chặng A2, bạn không chỉ kể sự việc mà đã có thể nêu suy nghĩ của riêng mình về việc học online, làm việc từ xa hay lối sống xanh — đồng thời lắng nghe và phản hồi quan điểm người khác thật lịch sự!",
                            "vocabulary": [
                                {
                                    "word": "in my opinion / personally",
                                    "reading": "/ɪn maɪ əˈpɪn.jən/ — /ˈpɝː.sən.əl.i/",
                                    "pos": "phrase / adverb",
                                    "meaning": "theo ý kiến của tôi / cá nhân tôi thấy",
                                    "example": "In my opinion, learning a second language opens many career opportunities.",
                                    "example_vi": "Theo ý kiến của tôi, học thêm một ngôn ngữ mở ra nhiều cơ hội nghề nghiệp.",
                                    "collocations": ["in my opinion,", "personally, I think...", "from my point of view"],
                                    "context": "KHÔNG kết hợp cả hai cùng lúc ('In my opinion, I think...' bị thừa ý — chỉ chọn 1 trong 2!).",
                                    "common_mistake": "Viết ✗ 'In my opinion, I think that...' -> ✓ 'In my opinion, ...' HOẶC 'I think that...'.",
                                },
                                {
                                    "word": "agree / disagree with",
                                    "reading": "/əˈɡriː/ — /ˌdɪs.əˈɡriː wɪð/",
                                    "pos": "verb",
                                    "meaning": "đồng ý / không đồng ý với (ai hoặc ý kiến nào)",
                                    "example": "I completely agree with you about practicing speaking every day.",
                                    "example_vi": "Tôi hoàn toàn đồng ý với bạn về việc luyện nói mỗi ngày.",
                                    "collocations": ["completely agree", "partly agree", "agree with someone"],
                                    "context": "'agree' là ĐỘNG TỪ THƯỜNG — tuyệt đối KHÔNG thêm 'am/is/are' phía trước!",
                                    "common_mistake": "Lỗi phổ biến nhất của người Việt: ✗ 'I am agree with you' -> ✓ 'I agree with you'.",
                                },
                                {
                                    "word": "advantage / disadvantage",
                                    "reading": "/ədˈvæn.tɪdʒ/ — /ˌdɪs.ədˈvæn.tɪdʒ/",
                                    "pos": "noun",
                                    "meaning": "ưu điểm, lợi thế / nhược điểm, bất lợi",
                                    "example": "One big advantage of online courses is that you can study anywhere.",
                                    "example_vi": "Một ưu điểm lớn của các khóa học trực tuyến là bạn có thể học ở bất kỳ đâu.",
                                    "collocations": ["a big advantage", "the main disadvantage", "advantages and disadvantages"],
                                    "context": "Cặp danh từ xương sống cho bài nói & viết nêu quan điểm từ A2 lên B1.",
                                    "common_mistake": "Quên giới từ 'of': 'an advantage of online learning' (không phải 'advantage in').",
                                },
                                {
                                    "word": "That's a good point, but...",
                                    "reading": "/ðæts ə ɡʊd pɔɪnt bʌt/",
                                    "pos": "phrase",
                                    "meaning": "Ý đó rất hay/hợp lý, nhưng...",
                                    "example": "That's a good point, but some learners still prefer face-to-face classes.",
                                    "example_vi": "Ý đó rất hợp lý, nhưng một số người học vẫn thích lớp học trực tiếp hơn.",
                                    "collocations": ["I see your point, but...", "I'm not sure I agree"],
                                    "context": "Cách phản biện cực kỳ lịch sự thay vì nói thẳng thừng 'You are wrong!'.",
                                    "common_mistake": "Phản đối quá gắt ('No, you're wrong!') gây mất tự nhiên trong giao tiếp tiếng Anh.",
                                },
                                {
                                    "word": "helpful / effective",
                                    "reading": "/ˈhelp.fəl/ — /ɪˈfek.tɪv/",
                                    "pos": "adjective",
                                    "meaning": "hữu ích / hiệu quả",
                                    "example": "Reviewing flashcards for ten minutes a day is a very effective method.",
                                    "example_vi": "Ôn thẻ từ vựng mười phút mỗi ngày là một phương pháp rất hiệu quả.",
                                    "collocations": ["an effective way to", "find something helpful", "useful tip"],
                                    "context": "Giúp nâng cấp vốn tính từ đánh giá vượt trội hơn 'good/nice' của A1.",
                                    "common_mistake": "Nhầm 'effective' (hiệu quả) với 'affect' (động từ: ảnh hưởng).",
                                },
                            ],
                            "guided_practice": {
                                "title": "Tránh 2 lỗi kinh điển khi nêu quan điểm",
                                "steps": [
                                    "Lỗi 1: ✗ 'I am agree' -> ✓ 'I agree' / 'I don't agree'.",
                                    "Lỗi 2: ✗ 'In my opinion, I think...' -> ✓ 'In my opinion, ...' (bỏ 'I think').",
                                ],
                                "worked_example": "Tôi hoàn toàn đồng ý với bạn -> I completely agree with you.",
                            },
                            "independent_practice": {
                                "title": "Nêu quan điểm về việc học ngoại ngữ online",
                                "task": "Nói 2 câu: 1 ưu điểm (advantage) và 1 nhược điểm (disadvantage) của học trực tuyến.",
                                "self_check": ["Bạn đã tránh lỗi 'I am agree' và 'In my opinion, I think' chưa?"],
                            },
                            "summary": [
                                "'agree' là động từ thường: 'I agree / I don't agree' (KHÔNG dùng 'I am agree').",
                                "Không gộp 'In my opinion' với 'I think' trong cùng một câu.",
                                "Phản biện lịch sự dùng 'That's a good point, but...' hoặc 'I see your point, however...'.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết nối kỹ năng cân bằng ưu/nhược điểm từ Unit 7 sang thảo luận ý kiến tổng quát.",
                                "next": "Bài 10.2 học nhóm liên từ lập luận cốt lõi: because, so, although và however.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu bày tỏ sự đồng tình ĐÚNG ngữ pháp hoàn toàn:",
                                [
                                    "I completely agree with you that daily practice is very effective.",
                                    "I am completely agree with you that daily practice is very effective.",
                                    "In my opinion, I think that I am agree with you.",
                                    "I agree to you completely about practice.",
                                ],
                                "I completely agree with you that daily practice is very effective.",
                                "'agree' là động từ thường (không dùng 'am agree') và đi với giới từ 'with' trước người.",
                                "vocabulary_practice",
                                10,
                            ),
                            _mcq(
                                "Câu nào thể hiện cách KHÔNG ĐỒNG Ý lịch sự nhất trong cuộc thảo luận?",
                                [
                                    "That's a good point, but I think face-to-face practice is also important.",
                                    "No, you are completely wrong about online study and nobody agrees with you!",
                                    "I am not agree with your opinion because face-to-face classes are always better.",
                                    "In my opinion, I think your point is completely bad and makes no sense today.",
                                ],
                                "That's a good point, but I think face-to-face practice is also important.",
                                "Ghi nhận ý đối phương ('That's a good point') rồi nối bằng 'but...' là chuẩn giao tiếp lịch sự.",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "Điền 1 giới từ đúng: 'One major advantage ____ studying online is flexible scheduling.'",
                                ["of"],
                                "Cụm danh từ chuẩn là 'advantage of + N/V-ing'.",
                                "2 chữ cái",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u10-l2-linking-words-grammar",
                        "title": "Bài 10.2: Ngữ pháp — Liên từ Lập luận (because, so, although, however)",
                        "skill_focus": "grammar",
                        "objective": "Phân biệt chuẩn xác quy tắc ngữ pháp & dấu câu của cặp nguyên nhân–kết quả (because vs. so) và cặp tương phản (although vs. however/but) — không bao giờ viết thừa cặp!",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt cấu trúc câu của because (nguyên nhân) vs. so (kết quả) — KHÔNG dùng cả 'because' và 'so' trong cùng 1 câu!",
                                "Phân biệt although (mệnh đề phụ, KHÔNG đi kèm 'but') với however (trạng từ nối sang câu mới, có dấu phẩy phía sau).",
                            ],
                            "introduction": "Trong tiếng Việt ta hay nói 'Vì... nên...' và 'Mặc dù... nhưng...'. Nhưng trong tiếng Anh, ghép cả hai ('Because..., so...' hoặc 'Although..., but...') là LỖI NGỮ PHÁP NẶNG! Nắm chắc 4 liên từ này sẽ giúp đoạn văn của bạn mạch lạc như trình độ B1 ngay lập tức.",
                            "grammar": [
                                {
                                    "title": "Linking Words: because / so & although / however",
                                    "formula": "BECAUSE + Nguyên nhân, Kết quả  |  Nguyên nhân, SO + Kết quả  |  ALTHOUGH + Mệnh đề 1, Mệnh đề 2  |  Câu 1. HOWEVER, + Câu 2.",
                                    "explanation": "1) Chỉ chọn MỘT trong hai: dùng 'because' HOẶC 'so', không bao giờ dùng cả hai trong một câu. 2) Chỉ chọn MỘT trong hai: dùng 'although' HOẶC 'but', không bao giờ viết 'Although..., but...'. 3) 'However' thường đứng đầu câu thứ hai (hoặc sau dấu chấm phẩy) và LUÔN có dấu phẩy ngay sau nó ('However, ...').",
                                    "affirmative": "Although English grammar looked difficult at first, I enjoy practicing it now.",
                                    "negative": "Online study is flexible. However, it doesn't suit everyone.",
                                    "question": "Why did you choose this course? — Because it covers all four skills clearly.",
                                    "comparison": "Because it rained, we stayed home = It rained, so we stayed home. | Although it was expensive, he bought it = It was expensive, but he bought it = It was expensive. However, he bought it.",
                                    "usage": "Nối nguyên nhân – kết quả và nêu ý tương phản trong nói, viết email và bài luận ngắn.",
                                    "examples": [
                                        "I practice listening every morning because I want to understand natural conversations.",
                                        "I want to understand natural conversations, so I practice listening every morning.",
                                        "Although she was busy with exams, she still studied English for 15 minutes a day.",
                                        "Studying alone saves time. However, practicing with a partner makes speaking much easier.",
                                    ],
                                    "common_mistakes": [
                                        "Dịch từ tiếng Việt 'Vì... nên...': ✗ 'Because I was tired, so I went to bed early' -> ✓ bỏ 'so' hoặc bỏ 'Because'.",
                                        "Dịch từ tiếng Việt 'Mặc dù... nhưng...': ✗ 'Although it rained, but we went out' -> ✓ 'Although it rained, we went out'.",
                                        "Quên dấu phẩy sau 'However': ✗ 'However I prefer buses' -> ✓ 'However, I prefer buses'.",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "Quy tắc 'Một cặp chỉ chọn MỘT'",
                                "steps": [
                                    "Cặp nguyên nhân – kết quả: chọn because HOẶC so (không dùng cả hai).",
                                    "Cặp tương phản: chọn although HOẶC but (không dùng cả hai).",
                                    "Chuyển sang câu mới tương phản: chấm câu -> However, + câu 2.",
                                ],
                                "worked_example": "Mặc dù bận, anh ấy vẫn học mỗi ngày -> Although he is busy, he still studies every day.",
                            },
                            "independent_practice": {
                                "title": "Viết lại 1 ý theo 3 cách khác nhau",
                                "task": "Nối 2 ý 'The course is challenging' và 'I have learned a lot' bằng (1) although, (2) but, và (3) However,.",
                                "self_check": ["Có câu nào bị ghép cả 'although' và 'but' chung một câu không?"],
                            },
                            "summary": [
                                "KHÔNG BAO GIỜ viết 'Because..., so...' hoặc 'Although..., but...'.",
                                "because + nguyên nhân; so + kết quả.",
                                "Although + S + V, S + V | Câu 1. However, Câu 2.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng kết hệ thống liên từ nối câu xuyên suốt A1–A2 (and, but, or, because, so, although, however).",
                                "next": "Bài 10.3 đọc bài viết tổng hợp về phương pháp học ngoại ngữ hiệu quả ở trình độ A2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu nối tương phản ĐÚNG ngữ pháp hoàn toàn:",
                                [
                                    "Although public transport can be crowded, it is much cheaper than driving.",
                                    "Although public transport can be crowded, but it is much cheaper than driving.",
                                    "Because public transport is cheaper, so I take the bus every day.",
                                    "Public transport is cheap however I take it every day.",
                                ],
                                "Although public transport can be crowded, it is much cheaper than driving.",
                                "Không dùng 'but' trong câu đã có 'Although', và không dùng 'so' trong câu đã có 'Because'.",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "Chọn từ nối điền vào chỗ trống: 'Learning vocabulary takes patience. ____, reviewing ten minutes a day brings great results.'",
                                ["However", "Although", "Because", "So"],
                                "However",
                                "Đứng đầu câu mới và có dấu phẩy phía sau để nối ý tương phản -> dùng 'However'.",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "Điền 'because' hoặc 'so': 'Linh practiced speaking every day, ____ she felt much more confident in the interview.'",
                                ["so"],
                                "Vế sau là KẾT QUẢ ('cô ấy thấy tự tin hơn nhiều') -> dùng 'so'.",
                                "2 chữ cái",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u10-l3-language-learning-article-reading",
                        "title": "Bài 10.3: Đọc hiểu Tổng hợp A2 — Làm thế nào để bứt phá từ A2 lên B1?",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài viết chuẩn cuối A2 (170 từ) tích hợp đa thì (Present Simple, Past Simple, Present Perfect, First Conditional) và trả lời câu hỏi ý chính + chi tiết.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Đọc hiểu trọn vẹn bài viết dài hơn có đủ các cấu trúc ngữ pháp của cả 10 Unit A2.",
                                "Xác định thông điệp chính của tác giả (main idea) chứ không chỉ tìm từng từ riêng lẻ.",
                            ],
                            "introduction": "Bài đọc này tích hợp hầu hết ngữ pháp bạn đã chinh phục suốt 10 Unit A2: Present Perfect, should, relative clauses, V-ing/to V, First Conditional và although/however. Hãy thử đọc một mạch xem bạn đã tiến bộ nhanh đến mức nào nhé!",
                            "reading": {
                                "title": "How to Move Confidently from A2 to B1",
                                "text": "Reaching CEFR A2 is an exciting milestone because you can already handle everyday situations like traveling, shopping, visiting a doctor, and sharing past stories. However, many learners feel stuck after A2 and wonder how to reach the intermediate B1 level. In my opinion, you don't have to study for three hours a day to keep improving. Consistency matters much more than perfection. First, try reading short articles or graded stories which interest you, and note useful phrases instead of single words. Second, practice listening every day—even while commuting on the bus or cooking dinner. Third, don't be afraid of making mistakes when you speak. Although you may pause to search for a word, native speakers usually appreciate your effort. Finally, set a realistic goal for the next three months. If you combine 20 minutes of active study with real communication every day, you will definitely notice stronger fluency and confidence before you know it.",
                                "translation": "Đạt được CEFR A2 là một cột mốc hào hứng vì bạn đã có thể xử lý các tình huống đời sống như du lịch, mua sắm, đi khám bác sĩ và kể lại câu chuyện quá khứ. Tuy nhiên, nhiều người học thấy chững lại sau A2 và băn khoăn làm sao lên trình độ trung cấp B1. Theo ý kiến của tôi, bạn không cần phải học ba tiếng mỗi ngày để tiếp tục tiến bộ. Sự đều đặn quan trọng hơn nhiều so với sự hoàn hảo. Thứ nhất, hãy thử đọc các bài báo ngắn hoặc truyện theo cấp độ mà bạn thấy thú vị, và ghi chép cả cụm từ hữu ích thay vì từ đơn lẻ. Thứ hai, luyện nghe mỗi ngày — ngay cả khi đi làm trên xe buýt hay đang nấu bữa tối. Thứ ba, đừng sợ mắc lỗi khi nói. Dù bạn có thể ngập ngừng tìm từ, người bản xứ thường rất trân trọng nỗ lực của bạn. Cuối cùng, hãy đặt một mục tiêu thực tế cho ba tháng tới. Nếu bạn kết hợp 20 phút học chủ động với giao tiếp thực tế mỗi ngày, bạn chắc chắn sẽ nhận thấy độ trôi chảy và sự tự tin tăng rõ rệt rất sớm thôi.",
                                "key_vocabulary": [
                                    {"word": "consistency", "meaning": "sự đều đặn, kiên trì"},
                                    {"word": "graded stories", "meaning": "truyện đọc chia theo cấp độ trình độ"},
                                    {"word": "appreciate", "meaning": "trân trọng, đánh giá cao"},
                                    {"word": "fluency", "meaning": "độ trôi chảy khi sử dụng ngôn ngữ"},
                                ],
                                "strategy_tips": [
                                    "Để tìm ý chính (main idea), đọc kỹ câu chủ đề ở đầu bài và câu chốt ở cuối bài.",
                                ],
                                "comprehension_questions": [
                                    "What does the writer think matters more than perfection?",
                                    "Why should learners note useful phrases instead of single words?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Nhận diện 5 điểm ngữ pháp A2 ẩn trong bài đọc",
                                "steps": [
                                    "Unit 5: 'you don't have to study for three hours'",
                                    "Unit 7: 'graded stories which interest you'",
                                    "Unit 8: 'afraid of making mistakes' (giới từ + V-ing)",
                                    "Unit 9: 'If you combine..., you will definitely notice...'",
                                    "Unit 10: 'However,', 'In my opinion,', 'Although...'",
                                ],
                                "worked_example": "Toàn bộ 10 Unit A2 giờ đây ghép thành một bài viết hoàn chỉnh bạn đọc hiểu dễ dàng!",
                            },
                            "independent_practice": {
                                "title": "Tóm tắt bài đọc bằng 2 câu tiếng Anh của riêng bạn",
                                "task": "Viết 2 câu tóm tắt lời khuyên quan trọng nhất từ bài đọc, dùng 'because' hoặc 'although'.",
                                "self_check": ["Bạn đã tóm tắt bằng lời của mình thay vì chép nguyên văn chưa?"],
                            },
                            "summary": [
                                "Chìa khóa lên B1 từ A2: học đều đặn (consistency), ghi chú theo cụm (collocations), nghe hằng ngày và đừng sợ sai khi nói.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp toàn bộ vốn ngữ pháp và từ vựng của 10 Unit A2.",
                                "next": "Bài 10.4 luyện nghe cuộc trò chuyện phản hồi & đánh giá lại chặng đường học A2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Thông điệp chính (main idea) của bài đọc là gì?",
                                [
                                    "Consistent daily practice with realistic habits helps A2 learners reach B1.",
                                    "You must study three hours every evening to become fluent in English.",
                                    "Learners should memorize single vocabulary words without reading stories.",
                                    "You should wait until you never make mistakes before speaking.",
                                ],
                                "Consistent daily practice with realistic habits helps A2 learners reach B1.",
                                "Tác giả nhấn mạnh: 'you don't have to study for three hours a day... Consistency matters much more than perfection.'",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "Theo bài đọc, bạn nên ghi chép thứ gì khi đọc truyện theo cấp độ?",
                                [
                                    "Useful phrases instead of single words",
                                    "Every grammar rule in the dictionary",
                                    "Only difficult words from C1 articles",
                                    "Nothing at all while reading",
                                ],
                                "Useful phrases instead of single words",
                                "Bài đọc nêu rõ: 'note useful phrases instead of single words.'",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "Theo tác giả, người bản xứ thường khó chịu nếu bạn ngập ngừng tìm từ khi nói.",
                                False,
                                "Bài viết nói ngược lại: 'Although you may pause to search for a word, native speakers usually appreciate your effort.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u10-l4-opinion-discussion-listening",
                        "title": "Bài 10.4: Luyện nghe — Thảo luận quan điểm: Học Online hay Học Trực tiếp?",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu cuộc thảo luận hai chiều ở tốc độ chuẩn A2, nhận diện quan điểm từng người, lý do đưa ra và điểm chung cuối cùng.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt ai ủng hộ phương án nào và ai giữ quan điểm kết hợp (blended learning).",
                                "Nhận diện các cụm dẫn ý kiến và phản hồi lịch sự trong lời nói tự nhiên.",
                            ],
                            "introduction": "Nghe thảo luận hai người có ý kiến khác nhau đòi hỏi bạn chú ý tới các từ chuyển hướng như 'However', 'That's a good point, but...' và 'Actually, I agree with you on that!'.",
                            "listening": {
                                "audio_status": "tts_only",
                                "audio_notice": AUDIO_NOTE,
                                "playback_speed_hint": "Nghe 1.0x ngay từ lần 1 để làm quen tốc độ chuẩn cuối A2!",
                                "scenario": "An và Ben thảo luận về ưu – nhược điểm của lớp học tiếng Anh trực tuyến so với lớp học trực tiếp.",
                                "transcript": "An: Ben, what do you think about online English classes? Do you prefer studying online or in a classroom?\nBen: Personally, I really like online classes because they save so much commuting time. I don't have to get stuck in rush-hour traffic after work, and I can review the recorded lessons whenever I want.\nAn: That's a good point, and I agree that online learning is very convenient. However, when I study alone at home, I sometimes get distracted by my phone. In a real classroom, it's easier for me to stay focused and practice speaking face-to-face with classmates.\nBen: I see your point. Actually, my favorite option is a mix of both—studying vocabulary and grammar online during busy weekdays, and joining a live speaking club on weekends.\nAn: Oh, I completely agree with that! If we combine both methods, we'll get the best of both worlds.",
                                "transcript_vi": "An: Ben ơi, cậu nghĩ sao về các lớp tiếng Anh trực tuyến? Cậu thích học online hay học trên lớp hơn?\nBen: Cá nhân tớ rất thích lớp online vì tiết kiệm được rất nhiều thời gian đi lại. Tớ không phải kẹt xe giờ cao điểm sau giờ làm, và tớ có thể xem lại bài giảng ghi hình bất cứ khi nào muốn.\nAn: Ý đó rất hợp lý, và tớ đồng ý là học online cực kỳ tiện lợi. Tuy nhiên, khi học một mình ở nhà, thi thoảng tớ hay bị điện thoại làm xao nhãng. Ở lớp học trực tiếp, tớ dễ tập trung hơn và luyện nói trực tiếp với bạn cùng lớp dễ hơn.\nBen: Tớ hiểu ý cậu. Thực ra lựa chọn tớ thích nhất là kết hợp cả hai — học từ vựng và ngữ pháp online vào các ngày trong tuần bận rộn, còn cuối tuần tham gia câu lạc bộ nói trực tiếp.\nAn: Ồ, tớ hoàn toàn đồng ý luôn! Nếu kết hợp cả hai cách, tụi mình sẽ tận dụng được ưu điểm của cả hai bên.",
                                "key_expressions": [
                                    "get distracted by (bị xao nhãng bởi)",
                                    "stay focused (giữ tập trung)",
                                    "a mix of both (sự kết hợp cả hai)",
                                    "the best of both worlds (tận dụng ưu điểm của cả hai)",
                                ],
                                "listening_strategy": "Đừng dừng ở câu đầu tiên của Ben! Cuối cuộc trò chuyện, cả Ben và An đều chốt đồng ý với phương án KẾT HỢP CẢ HAI.",
                            },
                            "guided_practice": {
                                "title": "Theo dõi sự thay đổi quan điểm trong cuộc thảo luận",
                                "steps": [
                                    "Lợi thế online (Ben): saves commuting time, avoids rush hour, recorded lessons.",
                                    "Lợi thế classroom (An): less distracted by phone, easier face-to-face speaking.",
                                    "Kết luận chung (Cả hai): Online on weekdays + live speaking club on weekends.",
                                ],
                                "worked_example": "Cả hai chốt phương án nào? -> A mix of online study and weekend live speaking.",
                            },
                            "independent_practice": {
                                "title": "Đưa ra ý kiến của chính bạn sau khi nghe",
                                "task": "Nói 3 câu nêu quan điểm cá nhân của bạn về học online vs. trực tiếp dùng 'In my opinion' và 'However'.",
                                "self_check": ["Bạn đã nêu ít nhất 1 lý do kèm từ nối 'because' hoặc 'so' chưa?"],
                            },
                            "summary": [
                                "Nghe thảo luận quan điểm luôn chú ý: lập trường ban đầu -> phản hồi lịch sự ('That's a good point, but...') -> điểm đồng thuận cuối cùng.",
                            ],
                            "knowledge_connection": {
                                "previous": "Luyện nghe trực tiếp cụm nêu quan điểm & liên từ Bài 10.1–10.2 cùng từ vựng giao thông Unit 7.",
                                "next": "Bài 10.5 — Bài học tổng kết cuối cùng của toàn bộ chương trình English A2!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Theo Ben, một lợi ích lớn của lớp học online là gì?",
                                [
                                    "He avoids rush-hour traffic and can review recorded lessons.",
                                    "He never gets distracted by his phone at home.",
                                    "It is always cheaper than buying books.",
                                    "There is no homework in online courses.",
                                ],
                                "He avoids rush-hour traffic and can review recorded lessons.",
                                "Ben giải thích: 'I don't have to get stuck in rush-hour traffic after work, and I can review the recorded lessons whenever I want.'",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "Khó khăn của An khi tự học online ở nhà là gì?",
                                [
                                    "She sometimes gets distracted by her phone.",
                                    "Her internet never works in the evening.",
                                    "She doesn't like speaking with classmates.",
                                    "She has to commute two hours every day.",
                                ],
                                "She sometimes gets distracted by her phone.",
                                "An nói: 'when I study alone at home, I sometimes get distracted by my phone.'",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "Cuối cuộc trò chuyện, cả An và Ben đều đồng ý rằng kết hợp học online trong tuần với câu lạc bộ nói cuối tuần là giải pháp hay nhất.",
                                True,
                                "Ben đề xuất 'a mix of both' và An đáp 'I completely agree with that!'.",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u10-l5-a2-capstone-speaking-writing",
                        "title": "Bài 10.5: Nói & Viết Tổng kết A2 — Trình bày Quan điểm & Bài viết Hoàn chỉnh 100 từ",
                        "skill_focus": "mixed",
                        "objective": "Hoàn thành bài nói trình bày quan điểm có lập luận (30–60 giây) và viết đoạn nghị luận ngắn chuẩn đầu ra CEFR A2 (90–110 từ) tổng hợp liên từ và đa thì.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Trình bày quan điểm cá nhân theo cấu trúc 4 bước O-R-E-C (Opinion -> Reason -> Example -> Conclusion).",
                                "Viết hoàn chỉnh một đoạn văn 90–110 từ rõ ràng, ít lỗi ngữ pháp, sẵn sàng bước lên CEFR B1.",
                            ],
                            "introduction": "Chúc mừng bạn đã đi tới Bài 10.5 — bài học thứ 50 và là trạm tổng kết của giáo trình English A2 Master! Hôm nay bạn sẽ vận dụng toàn bộ kỹ năng nói và viết để chứng minh năng lực giao tiếp độc lập bậc A2 của mình.",
                            "speaking": {
                                "topic": "Trình bày quan điểm: 'Đâu là cách hiệu quả nhất để cải thiện tiếng Anh hằng ngày?'",
                                "scenario": "Bạn chia sẻ góc nhìn và kinh nghiệm học tập của bản thân trong vòng 45–60 giây với nhóm học tiếng Anh.",
                                "useful_phrases": [
                                    "In my opinion, the most effective way to improve English is...",
                                    "First, because... / Second, although...",
                                    "For example, over the last three months, I have...",
                                    "Overall, if you practice a little every day, you'll definitely see progress.",
                                ],
                                "prompts": [
                                    "State your opinion clearly (Opinion).",
                                    "Give two reasons using because, so, or although (Reasons).",
                                    "Share one real example from your own learning experience using Present Perfect or Past Simple (Example).",
                                    "End with a short recommendation (Conclusion).",
                                ],
                                "sample_dialogue": [
                                    "A: What do you think is the best way for A2 learners to improve their English?",
                                    "B: In my opinion, combining short daily lessons with real speaking practice is the most effective method.",
                                    "A: Why do you think so?",
                                    "B: Because studying 20 minutes every day helps you remember vocabulary much better than studying only once a week. Although grammar rules are important, you also have to use them in real conversations.",
                                    "A: Has that worked well for you?",
                                    "B: Yes! I've kept a daily routine for two months, and last week I helped a foreign tourist find the train station in English. If I keep going, I'll be ready for B1 soon!",
                                ],
                                "pronunciation_focus": "Ngắt nghỉ rõ ràng (pause 0.5 giây) sau các từ dẫn ý: 'In my opinion, ... / However, ... / For example, ...' để bài nói nghe điềm tĩnh và chuyên nghiệp.",
                                "tips": "Áp dụng công thức O-R-E-C: Opinion (Quan điểm) -> Reason (Lý do) -> Example (Ví dụ thực tế) -> Conclusion (Kết luận).",
                            },
                            "writing": {
                                "task": "Viết một đoạn văn nêu quan điểm (90–110 từ) về chủ đề: 'Should young people learn more than one foreign language?' hoặc 'Is it better to live in a big city or a small town?' — sử dụng ít nhất 3 liên từ (because, so, although, however) và 2 thì động từ khác nhau.",
                                "word_count_target": "90–110 từ",
                                "structure_guide": [
                                    "Câu 1 (Opinion): Nêu rõ lập trường của bạn (In my opinion / Personally, I believe...).",
                                    "Câu 2–3 (Reason 1 + Example): Lý do đầu tiên và ví dụ cụ thể (because / For example).",
                                    "Câu 4 (Counter-point): Thừa nhận một mặt khác (Although... / However,...).",
                                    "Câu 5 (Conclusion): Chốt lại quan điểm hoặc điều kiện tương lai (Overall, / If...).",
                                ],
                                "checklist": [
                                    "Đạt 90–110 từ và bám sát cấu trúc O-R-E-C?",
                                    "Dùng chính xác because/so và although/however (không lỗi ghép đôi)?",
                                    "Không có lỗi 'I am agree' hay 'In my opinion, I think'?",
                                ],
                                "sample_answer": "In my opinion, living in a big city is a great choice for young people, although it also brings a few challenges. First, big cities offer more university programs and career opportunities, so young adults can gain valuable work experience faster. For example, since I moved to the city two years ago, I have taken two English courses and met colleagues from many different fields. However, the rent is quite high and rush-hour traffic can be stressful. Overall, if you manage your budget carefully and use public transport, city life will help you grow both personally and professionally.",
                                "sample_vi": "Theo ý kiến của tôi, sống ở một thành phố lớn là lựa chọn tuyệt vời cho người trẻ, mặc dù nó cũng mang lại một vài thử thách. Thứ nhất, các thành phố lớn có nhiều chương trình đại học và cơ hội nghề nghiệp hơn, nên người trẻ có thể tích lũy kinh nghiệm làm việc quý giá nhanh hơn. Ví dụ, kể từ khi chuyển lên thành phố hai năm trước, tôi đã học hai khóa tiếng Anh và gặp gỡ đồng nghiệp từ nhiều lĩnh vực khác nhau. Tuy nhiên, tiền thuê nhà khá cao và giao thông giờ cao điểm có thể gây căng thẳng. Nhìn chung, nếu bạn quản lý ngân sách cẩn thận và dùng giao thông công cộng, cuộc sống thành thị sẽ giúp bạn trưởng thành cả về cá nhân lẫn sự nghiệp.",
                                "common_errors": [
                                    "Viết bài toàn ý rời rạc không có câu chủ đề (Opinion) và câu kết (Overall).",
                                    "Lặp lỗi 'Although..., but...' hoặc 'Because..., so...'.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Rà soát 4 tiêu chí đạt chuẩn đầu ra CEFR A2",
                                "steps": [
                                    "1. Độ dài & Bố cục: 90–110 từ, có Mở (Opinion) – Thân (Reasons + Example) – Kết (Conclusion).",
                                    "2. Đa thì chính xác: Present Simple + Past Simple / Present Perfect + First Conditional.",
                                    "3. Liên kết mượt mà: because, so, although, however dùng chuẩn dấu câu.",
                                    "4. Tự nhiên: collocations đúng (gain work experience, manage your budget, rush-hour traffic).",
                                ],
                                "worked_example": "Đọc lại bài mẫu 104 từ ở trên — mỗi câu đều thực hiện đúng 1 nhiệm vụ trong khung O-R-E-C.",
                            },
                            "independent_practice": {
                                "title": "Hoàn thành bài viết Capstone A2 của bạn",
                                "task": "Chọn 1 trong 2 đề bài ở mục Writing, viết 90–110 từ rồi tự chấm điểm theo 3 mục checklist trước khi làm bài thi Tổng kết A2!",
                                "self_check": ["Bạn đã sẵn sàng chinh phục bài Kiểm tra Tổng kết cuối khóa English A2 (10 câu) chưa?"],
                            },
                            "summary": [
                                "Khung O-R-E-C (Opinion -> Reason -> Example -> Conclusion) áp dụng được cho cả Nói và Viết từ A2 lên B1.",
                                "Chúc mừng bạn đã hoàn tất trọn vẹn 50 bài học của giáo trình English A2 Master — hãy làm bài kiểm tra Unit 10 và Final Assessment A2!",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng kết toàn bộ 5 Chương, 10 Unit và 50 Bài học English A2.",
                                "next": "Hoàn thành bài kiểm tra Unit 10, Chương 5 và Final Assessment A2 để sẵn sàng chinh phục English B1!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu viết ĐÚNG ngữ pháp và tự nhiên nhất cho một bài luận ngắn A2:",
                                [
                                    "Although city rent is high, young people gain valuable work experience faster.",
                                    "Although city rent is high, but young people gain many experiences faster.",
                                    "In my opinion, I think I am agree that city life is good.",
                                    "Because city rent is high, so young people will moving away.",
                                ],
                                "Although city rent is high, young people gain valuable work experience faster.",
                                "Dùng chuẩn 'Although' (không kèm 'but') và danh từ không đếm được 'work experience'.",
                                "grammar_practice",
                                10,
                            ),
                            _order(
                                "Sắp xếp thành câu kết luận chuẩn cấu trúc O-R-E-C:",
                                ["Overall,", "if", "you", "practice", "daily,", "you", "will", "definitely", "improve."],
                                "Mở bằng 'Overall,' + Câu điều kiện loại 1 với 'will definitely + V'.",
                                15,
                            ),
                            _fill(
                                "Điền 1 từ nối đúng: 'Online courses are convenient. ____, some learners prefer classroom discussions.'",
                                ["However"],
                                "Đứng đầu câu thứ hai có dấu phẩy phía sau để nêu ý đối lập -> 'However'.",
                                "7 chữ cái, viết hoa chữ cái đầu",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[Unit 10 Review] Chọn câu ĐÚNG ngữ pháp hoàn toàn:",
                        [
                            "I agree with your opinion. However, I think we should also consider the cost.",
                            "I am agree with your opinion. However I think we should consider the cost.",
                            "Although the cost is high, but I agree with your opinion.",
                            "Because the cost is high, so we shouldn't buy it.",
                        ],
                        "I agree with your opinion. However, I think we should also consider the cost.",
                        "'I agree' (không dùng 'am agree') và 'However,' đứng đầu câu mới có dấu phẩy.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[Unit 10 Review] Chọn từ nối phù hợp nhất: '____ it was his first presentation in English, he spoke very calmly.'",
                        ["Although", "However", "Because", "So"],
                        "Although",
                        "Hai vế mang nghĩa tương phản trong cùng một câu, đứng đầu mệnh đề phụ -> 'Although'.",
                        "grammar_practice",
                        15,
                    ),
                    _fill(
                        "[Unit 10 Review] Sửa lỗi thừa bằng cách điền 1 từ duy nhất để nối câu: 'I study English every evening ____ I want to pass the A2 test.'",
                        ["because"],
                        "Vế sau chỉ nguyên nhân -> dùng 'because' (không thêm 'so').",
                        "7 chữ cái",
                        15,
                    ),
                    _tf(
                        "[Unit 10 Review] Viết 'In my opinion, I think that learning English is useful' là cách diễn đạt gọn và chuẩn nhất.",
                        False,
                        "'In my opinion' và 'I think' bị trùng nghĩa; chỉ nên dùng MỘT trong hai cụm.",
                        15,
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[Chương 5] Chọn câu ĐÚNG hoàn toàn kết hợp tương lai & liên từ:",
                [
                    "Although the forecast says it might rain, we're still meeting at 9 a.m., and if it rains, we'll go to the museum.",
                    "Although the forecast says it might rain, but if it will rain, we go to the museum.",
                    "Because the forecast says it will rain tomorrow morning, so we won't probably go to the museum.",
                    "I am agree with the weather forecast that we will definitely to visit the indoor museum tomorrow.",
                ],
                "Although the forecast says it might rain, we're still meeting at 9 a.m., and if it rains, we'll go to the museum.",
                "Kết hợp chuẩn xác: Although (không but) + Present Continuous (lịch chốt) + First Conditional (if it rains, we'll go).",
                "grammar_practice",
                15,
            ),
            _mcq(
                "[Chương 5] Chọn cặp từ điền đúng: 'He studied hard, ____ he passed the test; ____, he still wants to practice speaking more.'",
                ["so / however", "because / although", "although / so", "so / but"],
                "so / however",
                "Vế 1 -> kết quả dùng 'so'; vế 2 sau dấu chấm phẩy có dấu phẩy theo sau -> 'however'.",
                "grammar_practice",
                15,
            ),
            _fill(
                "[Chương 5] Điền 1 từ: 'I completely ____ with you that practicing a little every day is very effective.'",
                ["agree"],
                "'agree' là động từ thường, đi trực tiếp sau chủ ngữ + trạng từ ('I completely agree').",
                "5 chữ cái",
                15,
            ),
            _order(
                "[Chương 5] Sắp xếp thành câu điều kiện loại 1 chuẩn xác:",
                ["If", "she", "gets", "a", "scholarship,", "she", "will", "study", "abroad."],
                "Cấu trúc First Conditional: If + Present Simple ('she gets'), S + will + V ('she will study').",
                15,
            ),
        ],
    },
]

# 10-question comprehensive A2 Final Assessment spanning all 10 Units & 4 skills
EN_A2_FINAL_ASSESSMENT: list[dict] = [
    _mcq(
        "[Unit 1] Chọn câu kết hợp Past Continuous & Past Simple ĐÚNG ngữ pháp:",
        [
            "While I was walking to the station, I met my former university teacher.",
            "While I walked to the station, I was meeting my former university teacher.",
            "While I was walk to the station, I meet my former university teacher.",
            "I was exciting when I was meeting my teacher.",
        ],
        "While I was walking to the station, I met my former university teacher.",
        "Hành động đang diễn ra làm nền dùng Past Continuous ('was walking'), hành động bất ngờ cắt ngang dùng Past Simple ('met').",
        "grammar_practice",
        20,
    ),
    _mcq(
        "[Unit 2] Ở sân bay, câu nào mô tả ĐÚNG trải nghiệm chuyến đi quá khứ?",
        [
            "We checked in our luggage early, went through security, and boarded the plane on time.",
            "We checked in our luggages early, go through security, and boarded the plane.",
            "Did you stayed at a comfortable hotel near the beach?",
            "The flight didn't took off on time yesterday.",
        ],
        "We checked in our luggage early, went through security, and boarded the plane on time.",
        "'luggage' không đếm được (không thêm -s) và chuỗi hành động quá khứ chia đồng bộ Past Simple (checked in, went, boarded).",
        "vocabulary_practice",
        20,
    ),
    _mcq(
        "[Unit 3] Chọn câu sử dụng lượng từ (quantifiers) ĐÚNG hoàn toàn:",
        [
            "We have a few eggs and a little milk left, so we don't need much sugar.",
            "We have a little eggs and a few milk left, so we don't need many sugar.",
            "How many butter do we need for this recipe?",
            "There isn't many rice in the bowl.",
        ],
        "We have a few eggs and a little milk left, so we don't need much sugar.",
        "'a few' + danh từ đếm được số nhiều (eggs); 'a little / much' + danh từ không đếm được (milk, sugar).",
        "grammar_practice",
        20,
    ),
    _mcq(
        "[Unit 4] Chọn câu dùng so sánh hơn / nhất và too / enough ĐÚNG:",
        [
            "This jacket is cheaper than the wool coat, and it is warm enough for Hanoi winter.",
            "This jacket is more cheap than the wool coat, and it is enough warm for winter.",
            "That store has the most good customer service in town.",
            "These shoes are enough big for me to wear.",
        ],
        "This jacket is cheaper than the wool coat, and it is warm enough for Hanoi winter.",
        "Tính từ ngắn 'cheap -> cheaper'; 'enough' luôn đứng SAU tính từ ('warm enough').",
        "grammar_practice",
        20,
    ),
    _mcq(
        "[Unit 5] 'You look exhausted and have a fever. You ____ go to the office today—you ____ stay home and rest.'",
        ["shouldn't / should", "don't have to / shouldn't", "should / don't have to", "shouldn't / have"],
        "shouldn't / should",
        "Lời khuyên sức khỏe: không nên đi làm ('shouldn't go') và nên ở nhà nghỉ ngơi ('should stay').",
        "grammar_practice",
        20,
    ),
    _mcq(
        "[Unit 6] Chọn câu phân biệt ĐÚNG Present Perfect và Past Simple:",
        [
            "Minh has worked at this company for three years, and he led his first big project last year.",
            "Minh worked at this company since three years, and he has led his first big project last year.",
            "Minh has graduated from university in 2022, and he has joined this company last May.",
            "Minh hasn't finished his quarterly project report already, though he started it last Monday.",
        ],
        "Minh has worked at this company for three years, and he led his first big project last year.",
        "'for three years' (kéo dài tới nay) -> Present Perfect; 'last year' (mốc quá khứ đã đóng) -> Past Simple ('led').",
        "grammar_practice",
        20,
    ),
    _mcq(
        "[Unit 7] Chọn câu ghép mệnh đề quan hệ ĐÚNG ngữ pháp:",
        [
            "That is the quiet park where local residents go jogging every morning.",
            "That is the quiet park where local residents go jogging there.",
            "That is the bus driver which helped me with my suitcase.",
            "That is the metro line which it goes directly to downtown.",
        ],
        "That is the quiet park where local residents go jogging every morning.",
        "Nơi chốn + mệnh đề đầy đủ dùng 'where' và KHÔNG lặp đại từ 'there'.",
        "grammar_practice",
        20,
    ),
    _mcq(
        "[Unit 8] Chọn cặp động từ chia đúng (V-ing vs. to V): 'Lan suggested ____ tickets online, so we decided ____ them tonight.'",
        ["booking / to buy", "to book / buying", "booking / buying", "book / to buy"],
        "booking / to buy",
        "'suggest + V-ing' (booking) và 'decide + to V' (to buy).",
        "grammar_practice",
        20,
    ),
    _fill(
        "[Unit 9] Hoàn thành câu điều kiện loại 1 (điền động từ vế If và vế chính, cách nhau bằng dấu '/'): 'If the train ____ (be) late, we ____ (take) a taxi.'",
        ["is / will take", "is/will take"],
        "Mệnh đề If chia Hiện tại đơn ('the train is'); mệnh đề chính dùng 'will + V' ('will take').",
        "Định dạng: V(hiện tại đơn) / will + V",
        20,
    ),
    _mcq(
        "[Unit 10] Đọc đoạn ngắn: 'Although online courses save commuting time, some learners get distracted at home. However, combining weekday online study with a weekend speaking club works very well.' — Câu nào ĐÚNG?",
        [
            "Online courses save commuting time, and combining them with a weekend speaking club is effective.",
            "Online courses require more daily commuting time and travel costs than traditional classroom courses.",
            "No learners ever get distracted at home, so weekend speaking clubs are completely unnecessary.",
            "The writer recommends stopping weekday online courses completely and attending classes only on weekends.",
        ],
        "Online courses save commuting time, and combining them with a weekend speaking club is effective.",
        "Đoạn văn nêu rõ khóa online giúp tiết kiệm thời gian đi lại và kết hợp với câu lạc bộ nói cuối tuần mang lại hiệu quả rất tốt.",
        "reading_comprehension",
        20,
    ),
]
