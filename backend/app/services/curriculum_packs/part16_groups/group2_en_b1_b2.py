"""Group 2: English CEFR B1 & B2 Core Curriculum Expansion."""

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

GROUP2_EN_B1_B2: dict[str, dict] = {
    "en-b1-work-opinions": {
        "modules": [
            {
                "title": "Chương 2: Công việc, Phỏng vấn & Quá khứ – Hiện tại hoàn thành",
                "description": "Phân biệt chuẩn xác Past Simple và Present Perfect khi trình bày kinh nghiệm làm việc và thành tựu.",
                "objectives": [
                    "Phân biệt Past Simple (mốc thời gian đã chấm dứt) với Present Perfect (kinh nghiệm/kết quả còn liên quan hiện tại)",
                    "Dùng since, for, already, yet, just trong ngữ cảnh công việc",
                ],
                "units": [
                    {
                        "title": "Unit 2.1: Kinh nghiệm nghề nghiệp & Thành tựu",
                        "description": "Trình bày hồ sơ năng lực và cập nhật tiến độ dự án.",
                        "lessons": [
                            lesson(
                                "en-b1-l01-present-perfect-vs-past",
                                "Past Simple vs Present Perfect trong CV & Phỏng vấn",
                                "grammar",
                                "Phân biệt chính xác khi nào dùng Past Simple và Present Perfect để kể kinh nghiệm làm việc.",
                                {
                                    "vocabulary": [
                                        vocab("achievement", "/əˈtʃiːvmənt/", "noun", "thành tựu", "Launching the app was our biggest achievement.", "Ra mắt ứng dụng là thành tựu lớn nhất của chúng tôi."),
                                        vocab("deadline", "/ˈdedlaɪn/", "noun", "hạn chót", "We have already met the client deadline.", "Chúng tôi đã hoàn thành kịp hạn chót của khách hàng."),
                                        vocab("manage", "/ˈmænɪdʒ/", "verb", "quản lý, xoay xở", "She managed a five-person team in 2024.", "Cô ấy đã quản lý một nhóm 5 người năm 2024."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Past Simple vs Present Perfect",
                                            "Past Simple: S + V2/ed (mốc cụ thể) | Present Perfect: S + have/has + V3 (chưa rõ lúc nào / còn kéo dài)",
                                            "Dùng Present Perfect khi nhấn mạnh trải nghiệm đến hiện tại; chuyển sang Past Simple ngay khi có năm/tháng/ngày đã kết thúc.",
                                            ["I have worked in marketing for four years.", "I joined this company in 2022."],
                                            ["Sai: I have joined the team in 2022 → Đúng: I joined the team in 2022."],
                                        )
                                    ],
                                    "speaking": {
                                        "topic": "Trả lời câu hỏi phỏng vấn về kinh nghiệm",
                                        "prompts": ["How long have you worked in your current field?", "What project did you complete last year?"],
                                        "sample_dialogue": [
                                            "Interviewer: Have you ever led a small project?",
                                            "Candidate: Yes, I have. Last year, I led a redesign project that improved user speed by 20%.",
                                        ],
                                    },
                                },
                                [
                                    mcq("Chọn câu đúng ngữ pháp:", ["I have graduated from university in 2023.", "I graduated from university in 2023.", "I am graduated in 2023.", "I graduate in 2023."], "I graduated from university in 2023.", "Có mốc quá khứ đã chấm dứt 'in 2023' nên bắt buộc dùng Past Simple.", "grammar_practice"),
                                    fill("She has ______ (already / finish) the quarterly sales report.", ["already finished"], "Trạng từ 'already' đứng giữa 'has' và phân từ 2 'finished'.", "already + V3"),
                                    mcq("Have you sent the invoice ___?", ["already", "yet", "since", "ago"], "yet", "'yet' dùng ở cuối câu hỏi và câu phủ định trong Present Perfect.", "grammar_practice"),
                                ],
                            ),
                            lesson(
                                "en-b1-l02-workplace-emails-updates",
                                "Viết Email cập nhật tiến độ & Phản hồi chuyên nghiệp",
                                "writing",
                                "Viết email công việc ngắn 90–120 từ có cấu trúc rõ ràng, lịch sự và đúng văn phong bán trang trọng.",
                                {
                                    "vocabulary": [
                                        vocab("attached", "/əˈtætʃt/", "adjective", "đính kèm", "Please find the updated budget attached.", "Vui lòng xem ngân sách cập nhật đính kèm."),
                                        vocab("clarify", "/ˈklærəfaɪ/", "verb", "làm rõ", "Could you clarify the delivery date?", "Bạn có thể làm rõ ngày giao hàng không?"),
                                        vocab("follow up", "/ˈfɒləʊ ʌp/", "phrasal verb", "theo sát, nhắc lại", "I am writing to follow up on my previous email.", "Tôi viết thư để theo sát email trước của tôi."),
                                    ],
                                    "writing": {
                                        "prompt": "Viết email 90–110 từ cập nhật tiến độ báo cáo tuần cho quản lý và đề nghị lùi hạn 1 ngày do chờ số liệu.",
                                        "instructions": "Gồm: Tiêu đề rõ ràng, lý do viết thư, tiến độ đã xong, đề nghị lịch mới, lời kết lịch sự.",
                                        "sample_answer": "Subject: Progress Update – Weekly Report\nDear Ms. Linh,\nI am writing to update you on the weekly sales report. I have already completed the customer feedback section. However, we are still waiting for the northern branch figures. Could we move the deadline to Thursday at noon? Thank you for your understanding.\nBest regards,\nNam",
                                        "rubric": ["Tiêu đề cụ thể", "Dùng đúng Present Perfect / Present Continuous", "Giọng điệu lịch sự, súc tích"],
                                    },
                                },
                                [
                                    mcq("Câu mở đầu email công việc lịch sự nhất là:", ["Hey, check this file.", "I am writing to follow up on our meeting yesterday.", "Why didn't you reply?", "Here is stuff."], "I am writing to follow up on our meeting yesterday.", "Mẫu câu mở đầu chuẩn mực, lịch sự bậc B1.", "vocabulary_practice"),
                                    tf("Đúng hay Sai: Trong email công việc, 'Please find the document attached' mang nghĩa 'Vui lòng xem tài liệu đính kèm'.", "Please find the document attached.", True, "Đúng — đây là cụm cố định rất phổ biến trong email công sở."),
                                    fill("Could you ______ the schedule before Friday? (làm rõ)", ["clarify"], "'clarify' nghĩa là làm rõ thông tin.", "c..."),
                                ],
                            ),
                        ],
                    },
                    {
                        "title": "Unit 2.2: Điều kiện loại 1 & 2 trong ra quyết định",
                        "description": "Đặt giả thiết có thật ở tương lai và tình huống giả định.",
                        "lessons": [
                            lesson(
                                "en-b1-l03-first-conditional-plans",
                                "Câu điều kiện loại 1 (First Conditional) & Thương lượng",
                                "grammar",
                                "Dùng If + Present Simple, S + will/might/can + V để thương lượng và lập phương án dự phòng.",
                                {
                                    "vocabulary": [
                                        vocab("unless", "/ənˈles/", "conjunction", "trừ khi (= if not)", "We will miss the train unless we leave now.", "Chúng ta sẽ lỡ tàu trừ khi rời đi ngay."),
                                        vocab("backup plan", "/ˈbækʌp plæn/", "noun", "phương án dự phòng", "If it rains, we will use our backup plan.", "Nếu trời mưa, chúng tôi sẽ dùng phương án dự phòng."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "First Conditional & Unless",
                                            "If + S + V(present simple), S + will/can/might + V(bare)",
                                            "Diễn tả điều kiện có khả năng xảy ra ở hiện tại/tương lai. Không dùng 'will' ngay sau 'If'.",
                                            ["If we finish early, we will review the slides.", "Unless you confirm today, the booking will expire."],
                                            ["Sai: If it will rain tomorrow... → Đúng: If it rains tomorrow..."],
                                        )
                                    ],
                                },
                                [
                                    mcq("If the client ___ the proposal today, we ___ production on Monday.", ["approves / will start", "will approve / start", "approved / will start", "approves / started"], "approves / will start", "Mệnh đề If dùng Hiện tại đơn (approves), mệnh đề chính dùng will + V (will start).", "grammar_practice"),
                                    mcq("Chọn câu đồng nghĩa với 'If you don't hurry, you will miss the bus':", ["Unless you hurry, you will miss the bus.", "Unless you don't hurry, you will miss the bus.", "If you hurry, you will miss the bus.", "Unless you will hurry, you miss the bus."], "Unless you hurry, you will miss the bus.", "'Unless' đã mang nghĩa phủ định (= if not) nên không dùng 'don't' theo sau.", "grammar_practice"),
                                    fill("If she ______ (have) enough time, she might join the workshop.", ["has"], "Chủ ngữ số ít 'she' ở hiện tại đơn chia là 'has'.", "h..."),
                                ],
                            ),
                            lesson(
                                "en-b1-l04-second-conditional-hypothetical",
                                "Câu điều kiện loại 2 (Second Conditional) & Đưa lời khuyên",
                                "grammar",
                                "Dùng If + Past Simple, S + would/could + V để nói tình huống giả định trái hiện tại và khuyên bằng 'If I were you'.",
                                {
                                    "vocabulary": [
                                        vocab("remote work", "/rɪˈməʊt wɜːk/", "noun", "làm việc từ xa", "If I worked remotely, I would save two hours daily.", "Nếu tôi làm từ xa, tôi sẽ tiết kiệm 2 giờ mỗi ngày."),
                                        vocab("commute", "/kəˈmjuːt/", "verb/noun", "đi lại giữa nhà và nơi làm", "A shorter commute would reduce my stress.", "Quãng đường đi làm ngắn hơn sẽ giảm căng thẳng."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Second Conditional",
                                            "If + S + V2/ed (were), S + would/could/might + V(bare)",
                                            "Diễn tả điều giả định không có thật ở hiện tại hoặc ít khả năng xảy ra.",
                                            ["If I were you, I would negotiate the salary.", "If we had a bigger budget, we could hire two designers."],
                                            ["Sai: If I would have money, I bought a car → Đúng: If I had money, I would buy a car."],
                                        )
                                    ],
                                },
                                [
                                    mcq("If I ___ you, I ___ accept that internship offer.", ["am / will", "were / would", "was / will", "were / will"], "were / would", "Cấu trúc lời khuyên chuẩn bậc B1: 'If I were you, I would + V'.", "grammar_practice"),
                                    mcq("If he ___ closer to the office, he wouldn't need a motorbike.", ["lives", "lived", "would live", "has lived"], "lived", "Mệnh đề If loại 2 dùng Past Simple ('lived').", "grammar_practice"),
                                    order_ex("Sắp xếp câu điều kiện loại 2:", ["more time", "If", "had", "I", ",", "I would", "learn Japanese", "."], ["If", "I", "had", "more time", ",", "I would", "learn Japanese", "."], "Trật tự chuẩn: If + S + V2, S + would + V."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 B1] I ___ for this company since 2022, and I ___ my first promotion last year.", ["worked / got", "have worked / got", "have worked / have got", "work / got"], "have worked / got", "'since 2022' dùng Present Perfect; 'last year' dùng Past Simple."),
                    mcq("[Kiểm tra Chương 2 B1] Unless the supplier ___ by 5 p.m., we will switch to another vendor.", ["replies", "will reply", "doesn't reply", "replied"], "replies", "Sau 'Unless' dùng Hiện tại đơn khẳng định."),
                ],
            },
            {
                "title": "Chương 3: Câu bị động, Mệnh đề quan hệ & Đọc hiểu Tin tức",
                "description": "Làm chủ Passive Voice và Relative Clauses để đọc hiểu báo chí phổ thông và mô tả quy trình.",
                "objectives": ["Chuyển đổi câu chủ động sang bị động ở Hiện tại & Quá khứ", "Dùng who, which, that, where nối câu mạch lạc"],
                "units": [
                    {
                        "title": "Unit 3.1: Câu bị động (Passive Voice) trong Quy trình & Tin tức",
                        "description": "Nhấn mạnh kết quả hoặc quy trình thay vì người thực hiện.",
                        "lessons": [
                            lesson(
                                "en-b1-l05-passive-present-past",
                                "Bị động Hiện tại đơn & Quá khứ đơn (is/are & was/were + V3)",
                                "grammar",
                                "Sử dụng câu bị động chính xác khi mô tả sản phẩm, quy trình sản xuất và bản tin ngắn.",
                                {
                                    "vocabulary": [
                                        vocab("manufacture", "/ˌmænjuˈfæktʃə/", "verb", "sản xuất công nghiệp", "These solar panels are manufactured in Vietnam.", "Các tấm pin mặt trời này được sản xuất tại Việt Nam."),
                                        vocab("announce", "/əˈnaʊns/", "verb", "thông báo", "The new policy was announced yesterday.", "Chính sách mới đã được thông báo hôm qua."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Passive Voice (Present & Past Simple)",
                                            "Present: S + am/is/are + V3 | Past: S + was/were + V3 (+ by agent)",
                                            "Dùng khi không cần biết hoặc không muốn nhấn mạnh chủ thể gây ra hành động.",
                                            ["Coffee beans are roasted at high temperatures.", "The bridge was built in 1998."],
                                            ["Sai: The phone was invent in 2007 → Đúng: The phone was invented in 2007."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Millions of emails ___ every second around the world.", ["send", "are sent", "sent", "are sending"], "are sent", "Chủ ngữ 'Millions of emails' chịu tác động (bị động hiện tại đơn số nhiều) → 'are sent'.", "grammar_practice"),
                                    fill("The old theater ______ (build) in 1925.", ["was built"], "Bị động quá khứ đơn số ít: was + V3 ('built').", "was + V3"),
                                    tf("Đúng hay Sai: Câu 'This software is used by thousands of students' là câu bị động đúng ngữ pháp.", "This software is used by thousands of students.", True, "Đúng — is + V3 (used) + by agent."),
                                ],
                            ),
                            lesson(
                                "en-b1-l06-relative-clauses-defining",
                                "Mệnh đề quan hệ xác định (who, which, that, where)",
                                "reading",
                                "Nối hai câu đơn thành câu phức gọn gàng bằng đại từ quan hệ và đọc hiểu bài báo ngắn.",
                                {
                                    "vocabulary": [
                                        vocab("sustainable", "/səˈsteɪnəbl/", "adjective", "bền vững", "Cities need transport systems that are sustainable.", "Các thành phố cần hệ thống giao thông bền vững."),
                                        vocab("resident", "/ˈrezɪdənt/", "noun", "cư dân", "Residents who live near the metro save travel time.", "Cư dân sống gần tuyến metro tiết kiệm thời gian đi lại."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Defining Relative Clauses",
                                            "Person: who / that | Thing: which / that | Place: where",
                                            "Cung cấp thông tin cần thiết giúp xác định rõ danh từ đứng trước.",
                                            ["The engineer who designed the bridge won an award.", "That is the studio where we record our podcasts."],
                                            ["Sai: The city where I visited was clean → Đúng: The city which/that I visited was clean."],
                                        )
                                    ],
                                    "reading": {
                                        "passage": "Many urban planners are redesigning streets that were built only for cars. In neighborhoods where wide sidewalks and bike lanes are added, local shops often see more customers. Residents who walk or cycle to work also report lower stress levels.",
                                        "translation_hint": "Nhiều nhà quy hoạch đang thiết kế lại đường phố vốn chỉ dành cho ô tô; thêm vỉa hè rộng và làn xe đạp giúp cửa hàng đông khách hơn và cư dân giảm căng thẳng.",
                                    },
                                },
                                [
                                    mcq("Chọn đại từ quan hệ đúng: 'This is the café ___ we held our first study meetup.'", ["which", "who", "where", "what"], "where", "Chỉ địa điểm nơi hành động diễn ra (in the café) dùng 'where'.", "grammar_practice"),
                                    mcq("Theo đoạn đọc hiểu trên, việc thêm vỉa hè rộng và làn xe đạp mang lại lợi ích gì cho cửa hàng địa phương?", ["Lower rent", "More customers", "Faster deliveries", "Longer opening hours"], "More customers", "Bài đọc: 'local shops often see more customers.'", "reading_comprehension"),
                                    fill("The colleague ______ helped me with Excel works in Finance.", ["who", "that"], "Thay thế cho chủ ngữ chỉ người ('The colleague') dùng 'who' hoặc 'that'.", "who/that"),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 3 B1] The new library ___ by the mayor last month.", ["opened", "was opened", "is opened", "has opened"], "was opened", "Có 'by the mayor' và 'last month' → bị động quá khứ đơn 'was opened'."),
                    mcq("[Kiểm tra Chương 3 B1] I'm looking for a dictionary ___ gives clear Vietnamese examples.", ["who", "where", "which", "whose"], "which", "Thay thế cho vật ('a dictionary') dùng 'which'."),
                ],
            },
            {
                "title": "Chương 4: Câu tường thuật, Động từ khuyết thiếu & Thảo luận Xã hội",
                "description": "Thuật lại lời nói, suy luận mức độ chắc chắn và trình bày quan điểm cá nhân có dẫn chứng.",
                "objectives": ["Tường thuật câu kể và câu hỏi cơ bản", "Dùng must/might/can't để suy đoán hiện tại"],
                "units": [
                    {
                        "title": "Unit 4.1: Câu tường thuật (Reported Speech) & Suy luận",
                        "description": "Truyền đạt lại thông tin cuộc họp và suy luận hợp lý.",
                        "lessons": [
                            lesson(
                                "en-b1-l07-reported-speech-basics",
                                "Câu tường thuật cơ bản (say / tell + lùi thì)",
                                "grammar",
                                "Tường thuật chính xác lời nói của người khác với quy tắc lùi thì và phân biệt say vs tell.",
                                {
                                    "vocabulary": [
                                        vocab("postpone", "/pəʊstˈpəʊn/", "verb", "hoãn lại", "He said that they had to postpone the launch.", "Anh ấy nói họ phải hoãn buổi ra mắt."),
                                        vocab("confirm", "/kənˈfɜːm/", "verb", "xác nhận", "She told me she would confirm by noon.", "Cô ấy bảo tôi sẽ xác nhận trước trưa."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Reported Speech (Statements)",
                                            "S + said (that) + S + V(lùi thì) | S + told + O + (that) + S + V(lùi thì)",
                                            "Present Simple → Past Simple; will → would; can → could. 'tell' luôn cần tân ngữ chỉ người (told me); 'say' thì không.",
                                            ["'I am busy.' → She said she was busy.", "'I will call you.' → He told me he would call me."],
                                            ["Sai: She said me she was tired → Đúng: She told me she was tired."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn câu tường thuật đúng cho 'I will send the file tomorrow':", ["He said me he will send the file.", "He told me that he would send the file the next day.", "He told that he would send the file.", "He said that he sends the file."], "He told me that he would send the file the next day.", "'tell' đi với tân ngữ 'me'; 'will' lùi thành 'would'; 'tomorrow' đổi thành 'the next day'.", "grammar_practice"),
                                    fill("Lan ______ me that she couldn't attend the seminar. (said / told)", ["told"], "Có tân ngữ 'me' ngay sau động từ tường thuật nên dùng 'told'.", "t..."),
                                    tf("Đúng hay Sai: Sau 'say' không đặt trực tiếp đại từ tân ngữ 'me' (không viết 'say me').", "Do not write 'say me'.", True, "Đúng — viết 'say to me' hoặc 'tell me'."),
                                ],
                            ),
                            lesson(
                                "en-b1-l08-modals-deduction-present",
                                "Suy luận hiện tại với must / might / can't",
                                "listening",
                                "Dùng must (chắc hẳn), might/could (có thể) và can't (chắc chắn không thể) để đưa ra suy luận hợp lý.",
                                {
                                    "vocabulary": [
                                        vocab("exhausted", "/ɪɡˈzɔːstɪd/", "adjective", "kiệt sức", "You've worked 12 hours — you must be exhausted.", "Bạn làm 12 tiếng rồi — chắc hẳn bạn kiệt sức lắm."),
                                        vocab("mistake", "/mɪˈsteɪk/", "noun", "sai sót", "That total can't be right; there must be a mistake.", "Tổng đó không thể đúng được; chắc hẳn có sai sót."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Modals of Present Deduction",
                                            "must + V (~95% chắc đúng) | might/may/could + V (~50%) | can't + V (~95% chắc sai)",
                                            "Lưu ý: Phủ định suy luận của 'must' là 'can't', KHÔNG dùng 'mustn't'.",
                                            ["The lights are off; nobody must be... → everyone must be asleep.", "He just ate a huge lunch — he can't be hungry already!"],
                                            ["Sai: That mustn't be Minh (ý suy luận) → Đúng: That can't be Minh."],
                                        )
                                    ],
                                    "listening": {
                                        "audio_text": "Anna: Where is David? He is usually early. Ben: His train might be delayed because of the storm. Anna: Let's call him — wait, his laptop is on his desk, so he can't be far away. He must be in the cafeteria!",
                                        "script": ["Anna: Where is David? He is usually early.", "Ben: His train might be delayed because of the storm.", "Anna: His laptop is on his desk, so he can't be far away. He must be in the cafeteria!"],
                                    },
                                },
                                [
                                    mcq("She has lived in Paris for ten years, so she ___ speak French fluently.", ["can't", "must", "mustn't", "shouldn't"], "must", "Suy luận logic độ chắc chắn cao dựa trên bằng chứng dùng 'must'.", "grammar_practice"),
                                    mcq("That ___ be Khoa at the door — he flew to Tokyo this morning!", ["mustn't", "can't", "might", "must"], "can't", "Suy luận chắc chắn điều gì đó KHÔNG thể đúng dùng 'can't', không dùng 'mustn't'.", "grammar_practice"),
                                    mcq("Theo Listening Script, vì sao Anna suy luận David không ở xa?", ["He texted her", "His laptop is on his desk", "The cafeteria is closed", "The storm stopped"], "His laptop is on his desk", "Anna nói: 'his laptop is on his desk, so he can't be far away.'", "listening_comprehension"),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 4 B1] The manager ___ us that the new feature ___ ready by Friday.", ["said / will be", "told / would be", "told / will be", "said / would be"], "told / would be", "Có tân ngữ 'us' dùng 'told', và lùi 'will be' → 'would be'."),
                    mcq("[Kiểm tra Chương 4 B1] Look at all the umbrellas outside — it ___ be raining.", ["can't", "must", "mustn't", "won't"], "must", "Bằng chứng rõ ràng → suy luận chắc chắn dùng 'must'."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final English B1] I ___ in Da Nang for three years before I ___ to Ho Chi Minh City in 2024.", ["have lived / moved", "lived / moved", "live / have moved", "have lived / have moved"], "lived / moved", "Cả hai sự việc đều đã kết thúc trong quá khứ (trước mốc 2024) nên dùng Past Simple."),
            mcq("[Final English B1] If I ___ more free time, I ___ volunteer at the local library.", ["have / would", "had / would", "would have / will", "had / will"], "had / would", "Câu điều kiện loại 2 giả định trái hiện tại: If + V2, S + would + V."),
            mcq("[Final English B1] The annual conference ___ in Singapore every October.", ["holds", "is held", "was holding", "held"], "is held", "Bị động hiện tại đơn cho sự kiện định kỳ: 'is held'."),
        ],
    },
    "en-b2-argumentation": {
        "modules": [
            {
                "title": "Chương 2: Lập luận Tương phản, Điều kiện Hỗn hợp & Suy luận Quá khứ",
                "description": "Nâng cấp khả năng tranh luận học thuật với mệnh đề nhượng bộ, Mixed Conditionals và Modals of Past Deduction.",
                "objectives": ["Dùng chính xác Although/Even though vs Despite/In spite of", "Vận dụng Mixed Conditionals và must have / can't have + V3"],
                "units": [
                    {
                        "title": "Unit 2.1: Nhượng bộ & Điều kiện hỗn hợp",
                        "description": "Trình bày quan điểm cân bằng hai chiều và phân tích hệ quả dài hạn.",
                        "lessons": [
                            lesson(
                                "en-b2-l01-mixed-conditionals",
                                "Câu điều kiện hỗn hợp (Mixed Conditionals)",
                                "grammar",
                                "Kết nối nguyên nhân quá khứ với kết quả hiện tại (If + Past Perfect, S + would + V).",
                                {
                                    "vocabulary": [
                                        vocab("consequence", "/ˈkɒnsɪkwəns/", "noun", "hệ quả", "Short-term cuts can have long-term consequences.", "Cắt giảm ngắn hạn có thể gây hệ quả dài hạn."),
                                        vocab("regret", "/rɪˈɡret/", "verb/noun", "hối tiếc", "If I had backed up the files, I wouldn't regret it now.", "Nếu tôi đã sao lưu tệp, giờ tôi đã không hối tiếc."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Mixed Conditional (Past Cause → Present Result)",
                                            "If + S + had + V3, S + would/could + V(bare) (now / today)",
                                            "Diễn tả một quyết định/sự việc trong quá khứ nếu khác đi thì hiện tại đã khác.",
                                            ["If she had taken the scholarship in 2021, she would be living in Berlin now.", "If we had invested earlier, we wouldn't face this shortage today."],
                                            ["Sai: If I studied harder last year, I would pass now → Đúng: If I had studied harder last year, I would be in the program now."],
                                        )
                                    ],
                                },
                                [
                                    mcq("If they ___ the contract carefully last month, they ___ in legal trouble today.", ["read / wouldn't be", "had read / wouldn't be", "had read / wouldn't have been", "would read / aren't"], "had read / wouldn't be", "Nguyên nhân quá khứ ('last month' → had + V3) dẫn đến kết quả hiện tại ('today' → wouldn't be).", "grammar_practice"),
                                    fill("If I ______ (save) more money in my twenties, I would own an apartment now.", ["had saved"], "Mệnh đề If loại 3 (quá khứ trái sự thật): had + V3.", "had + V3"),
                                    tf("Đúng hay Sai: 'If he hadn't missed the flight, he would be in Tokyo right now' là Mixed Conditional đúng ngữ pháp.", "Mixed Conditional with right now.", True, "Đúng — quá khứ (hadn't missed) nối với hiện tại (would be ... right now)."),
                                ],
                            ),
                            lesson(
                                "en-b2-l02-past-modals-deduction",
                                "Suy luận & Phê bình Quá khứ (must have / can't have / should have + V3)",
                                "grammar",
                                "Phân tích nguyên nhân sự cố quá khứ và đưa ra nhận xét mang tính xây dựng ở bậc B2.",
                                {
                                    "vocabulary": [
                                        vocab("oversight", "/ˈəʊvəsaɪt/", "noun", "sự sơ suất, bỏ sót", "The delay must have been caused by an oversight.", "Sự chậm trễ chắc hẳn do một sơ suất gây ra."),
                                        vocab("precaution", "/prɪˈkɔːʃn/", "noun", "biện pháp phòng ngừa", "We should have taken extra precautions before launch.", "Lẽ ra chúng ta nên thực hiện thêm biện pháp phòng ngừa trước khi ra mắt."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Past Modals (Deduction & Regret)",
                                            "must have + V3 (chắc hẳn đã) | can't have + V3 (chắc chắn đã không) | should have + V3 (lẽ ra nên làm nhưng không làm)",
                                            "Dùng để suy đoán sự việc đã xảy ra trong quá khứ hoặc bày tỏ sự tiếc nuối/góp ý.",
                                            ["The server crashed at midnight; someone must have deployed an untested patch.", "You should have checked the numbers before sending the deck."],
                                            ["Sai: He mustn't have seen the email → Đúng: He can't have seen the email."],
                                        )
                                    ],
                                },
                                [
                                    mcq("The streets are completely flooded this morning. It ___ heavily overnight.", ["can't have rained", "must have rained", "should have rained", "must rain"], "must have rained", "Bằng chứng rõ ràng ở hiện tại về một việc đã xảy ra đêm qua → 'must have + V3'.", "grammar_practice"),
                                    mcq("We ran out of handouts at the seminar. We ___ more copies.", ["must have printed", "should have printed", "can't have printed", "would print"], "should have printed", "'should have + V3' diễn tả việc lẽ ra nên làm trong quá khứ nhưng đã không làm.", "grammar_practice"),
                                    fill("She ______ (can't / forget) the meeting — she reminded everyone ten minutes ago!", ["can't have forgotten", "cannot have forgotten"], "Suy luận quá khứ chắc chắn không thể xảy ra: can't have + V3.", "can't have + V3"),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 B2] If I ___ that language course three years ago, I ___ fluent today.", ["took / would be", "had taken / would be", "had taken / will be", "take / would be"], "had taken / would be", "Mixed Conditional: quá khứ (had taken) → hiện tại (would be)."),
                    mcq("[Kiểm tra Chương 2 B2] You ___ told me earlier; now it's too late to change the booking.", ["must have", "should have", "can't have", "might"], "should have", "Phê bình/tiếc nuối việc lẽ ra nên làm: 'should have + V3'."),
                ],
            },
            {
                "title": "Chương 3: Văn phong Học thuật, Cụm động từ & Bài luận Phản biện",
                "description": "Phân biệt sắc thái từ vựng học thuật, phrasal verbs công sở và viết đoạn luận B2 chặt chẽ.",
                "objectives": ["Vận dụng phrasal verbs học thuật/công sở", "Viết bài luận phản biện có luận điểm, dẫn chứng và phản đề"],
                "units": [
                    {
                        "title": "Unit 3.1: Phrasal Verbs & Bị động Tường thuật (Reporting Passive)",
                        "description": "Nâng cấp cấu trúc câu khách quan trong báo cáo và báo chí.",
                        "lessons": [
                            lesson(
                                "en-b2-l03-reporting-passive-structures",
                                "Bị động tường thuật (It is widely believed that / S is expected to)",
                                "reading",
                                "Sử dụng cấu trúc bị động khách quan để trình bày số liệu, xu hướng và báo cáo nghiên cứu.",
                                {
                                    "vocabulary": [
                                        vocab("estimate", "/ˈestɪmeɪt/", "verb", "ước tính", "Renewable capacity is estimated to double by 2030.", "Công suất năng lượng tái tạo được ước tính tăng gấp đôi vào năm 2030."),
                                        vocab("consensus", "/kənˈsensəs/", "noun", "sự đồng thuận", "There is growing consensus among economists.", "Có sự đồng thuận ngày càng tăng giữa các nhà kinh tế."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Impersonal Reporting Passive",
                                            "It is believed/reported/estimated that + Clause | S + is/are believed/expected + to V / to have V3",
                                            "Giúp văn bản báo cáo và học thuật mang tính khách quan, không lặp lại 'People say...'.",
                                            ["It is widely believed that early exposure aids pronunciation.", "The new rail line is expected to cut travel time by 40%."],
                                            ["Sai: The project is expected that it will finish → Đúng: The project is expected to finish."],
                                        )
                                    ],
                                    "reading": {
                                        "passage": "Hybrid work is widely expected to remain a permanent feature of modern knowledge industries. Although critics argue that remote schedules weaken spontaneous mentorship, recent surveys suggest that structured hybrid policies improve employee retention without reducing measurable output.",
                                        "translation_hint": "Làm việc kết hợp được kỳ vọng sẽ trở thành đặc điểm lâu dài; dù có lo ngại giảm cố vấn tự phát, khảo sát cho thấy chính sách hybrid bài bản giúp giữ chân nhân sự mà không giảm hiệu suất.",
                                    },
                                },
                                [
                                    mcq("Chọn câu bị động tường thuật đúng:", ["The policy is expected that it reduces costs.", "The policy is expected to reduce costs.", "It is expected the policy to reduce costs.", "The policy expected to reduce costs."], "The policy is expected to reduce costs.", "Cấu trúc chuẩn: S + is/are expected + to V.", "grammar_practice"),
                                    mcq("Theo đoạn đọc hiểu trên, các nhà phê bình lo ngại điều gì về lịch làm việc từ xa?", ["Higher office rent", "Weaker spontaneous mentorship", "Lower employee retention", "Longer commutes"], "Weaker spontaneous mentorship", "Bài đọc: 'critics argue that remote schedules weaken spontaneous mentorship.'", "reading_comprehension"),
                                    fill("It is widely ______ (believe) that balanced feedback accelerates learning.", ["believed"], "Bị động khách quan: It is widely + V3 ('believed').", "b..."),
                                ],
                            ),
                            lesson(
                                "en-b2-l04-counterargument-essay-writing",
                                "Viết đoạn luận Phản biện & Từ nối Học thuật B2",
                                "writing",
                                "Viết đoạn lập luận 120–150 từ có câu chủ đề, dẫn chứng, phản đề (counterargument) và phản biện lại.",
                                {
                                    "vocabulary": [
                                        vocab("nevertheless", "/ˌnevəðəˈles/", "adverb", "tuy nhiên, dẫu vậy", "Automation removes routine tasks; nevertheless, it creates new roles.", "Tự động hóa xóa bỏ việc lặp lại; tuy nhiên nó tạo ra vai trò mới."),
                                        vocab("outweigh", "/ˌaʊtˈweɪ/", "verb", "lớn hơn, vượt trội hơn", "The long-term benefits clearly outweigh the initial cost.", "Lợi ích dài hạn rõ ràng vượt trội chi phí ban đầu."),
                                    ],
                                    "writing": {
                                        "prompt": "Viết đoạn luận 120–140 từ bàn về việc có nên bắt buộc học một ngoại ngữ thứ hai ở bậc đại học không.",
                                        "instructions": "Nêu rõ quan điểm, thừa nhận 1 ý kiến trái chiều bằng 'Admittedly / While critics contend...', sau đó phản biện bằng 'Nevertheless / However'.",
                                        "sample_answer": "Making a second foreign language mandatory at university offers substantial cognitive and career benefits. Admittedly, some students contend that compulsory language credits add pressure to already demanding technical degrees. Nevertheless, global collaboration increasingly requires cross-cultural competence rather than purely technical expertise. Furthermore, structured university courses provide consistent feedback that self-study rarely matches. Therefore, the long-term professional advantages clearly outweigh the short-term workload.",
                                        "rubric": ["Có luận điểm rõ ràng ngay câu mở đầu", "Có thừa nhận phản đề + phản biện lại", "Dùng từ nối học thuật chính xác"],
                                    },
                                },
                                [
                                    mcq("Từ nối nào phù hợp nhất để thừa nhận một phần ý kiến trái chiều trước khi phản biện?", ["Therefore", "Admittedly", "Consequently", "In addition"], "Admittedly", "'Admittedly' (= phải thừa nhận rằng) mở đầu câu nhượng bộ/phản đề rất tự nhiên ở bậc B2.", "vocabulary_practice"),
                                    mcq("Chọn động từ phù hợp: 'The long-term health benefits far ___ the temporary inconvenience.'", ["outweigh", "postpone", "clarify", "reschedule"], "outweigh", "'outweigh' = có trọng lượng/giá trị lớn hơn nhiều so với.", "vocabulary_practice"),
                                    match_ex("Nối từ nối học thuật với chức năng:", {"Nevertheless": "Tương phản", "Consequently": "Kết quả", "Furthermore": "Bổ sung ý", "Admittedly": "Nhượng bộ"}, "Phân biệt rõ 4 nhóm liên kết mạch lạc trong bài luận B2."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 3 B2] Renewable energy investment is ___ to surpass fossil fuels in this region.", ["expecting", "expected", "expect", "being expect"], "expected", "Bị động tường thuật: is expected to + V."),
                    mcq("[Kiểm tra Chương 3 B2] ___ the strict deadline, the research team delivered a thorough audit.", ["Although", "Even though", "Despite", "However"], "Despite", "Theo sau là cụm danh từ 'the strict deadline' nên dùng 'Despite'."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final English B2] If we ___ the warning signs earlier, the platform ___ facing downtime right now.", ["noticed / wouldn't be", "had noticed / wouldn't be", "had noticed / won't be", "notice / wouldn't be"], "had noticed / wouldn't be", "Mixed Conditional nối quá khứ (had noticed) với kết quả hiện tại (wouldn't be ... right now)."),
            mcq("[Final English B2] He ___ have left the office already — his car is still parked outside.", ["must", "can't", "should", "mustn't"], "can't", "Suy luận quá khứ chắc chắn không thể xảy ra dùng 'can't have + V3'."),
            mcq("[Final English B2] The new curriculum is widely ___ to improve learner engagement.", ["believe", "believed", "believing", "believes"], "believed", "Bị động tường thuật: is widely believed to + V."),
        ],
    },
}
