"""English A2 Master Curriculum — Part 1 (Modules 1-2, Units 1-4, 20 full lessons).

Shows clear CEFR progression from A1 -> A2 (narrative past, travel logistics,
quantifiers & cooking, comparisons & consumer choices). Preserves legacy slug
`en-a2-past-simple-travel` inside Unit 2.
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

EN_A2_MODULES_1_2: list[dict] = [
    # =========================================================================
    # MODULE 1: PAST EXPERIENCES & TRAVEL STORIES (UNITS 1–2)
    # =========================================================================
    {
        "title": "Chương 1: Trải nghiệm cá nhân & Hành trình du lịch",
        "description": "Chuyển từ diễn đạt hiện tại (A1) sang kể chuyện quá khứ có bối cảnh rõ ràng bằng Past Simple, Past Continuous và giao tiếp tình huống du lịch thực tế.",
        "objectives": [
            "Kể lại sự kiện và trải nghiệm cá nhân bằng Past Simple (quy tắc & bất quy tắc) và Past Continuous.",
            "Xử lý các tình huống du lịch thực tế: đặt phòng khách sạn, check-in sân bay và hỏi thông tin chuyến đi.",
            "Viết nhật ký hành trình và phản hồi đánh giá chuyến đi mạch lạc ở trình độ CEFR A2.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 1: PERSONAL EXPERIENCES & LIFE MILESTONES
            # -----------------------------------------------------------------
            {
                "title": "Unit 1: Personal Experiences & Life Milestones",
                "description": "Kể lại kỷ niệm, cột mốc cuộc đời và sự cố bất ngờ bằng Past Simple kết hợp Past Continuous.",
                "lessons": [
                    {
                        "slug": "en-a2-u1-l1-life-events-vocab",
                        "title": "Bài 1.1: Cột mốc cuộc đời & Tính từ diễn tả cảm xúc trải nghiệm",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng cụm động từ về cột mốc cá nhân (graduate, move to, get a job) và phân biệt tính từ -ed/-ing (excited vs. exciting).",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Gọi tên các sự kiện cuộc đời quen thuộc ở trình độ A2 (graduate from, move to a new city, start a new job, learn a skill).",
                                "Phân biệt chuẩn xác cặp tính từ -ed (cảm xúc của người) và -ing (tính chất của sự việc): excited/exciting, tired/tiring, surprised/surprising.",
                            ],
                            "introduction": "Lên trình độ A2, bạn không chỉ giới thiệu hiện tại mà còn kể về quá trình trưởng thành và kỷ niệm đáng nhớ. Một điểm nâng cấp cực quan trọng của A2 là phân biệt 'I was excited' (tôi cảm thấy hào hứng) với 'The trip was exciting' (chuyến đi thật thú vị).",
                            "vocabulary": [
                                {
                                    "word": "graduate from",
                                    "reading": "/ˈɡrædʒ.u.eɪt frʌm/",
                                    "pos": "verb phrase",
                                    "meaning": "tốt nghiệp (từ trường nào đó)",
                                    "example": "My older sister graduated from university last June.",
                                    "example_vi": "Chị gái tôi đã tốt nghiệp đại học vào tháng Sáu năm ngoái.",
                                    "collocations": ["graduate from college", "graduate with honors"],
                                    "context": "Luôn dùng giới từ 'from' trước tên trường/bậc học.",
                                    "common_mistake": "Bỏ quên 'from': ✗ 'graduated university' -> ✓ 'graduated from university'.",
                                },
                                {
                                    "word": "move to",
                                    "reading": "/muːv tuː/",
                                    "pos": "verb phrase",
                                    "meaning": "chuyển đến sinh sống ở nơi khác",
                                    "example": "We moved to Da Nang two years ago for my father's job.",
                                    "example_vi": "Gia đình tôi chuyển đến Đà Nẵng 2 năm trước vì công việc của bố.",
                                    "collocations": ["move to a new city", "move into a new apartment"],
                                    "context": "'move to + thành phố/quốc gia' vs. 'move into + căn nhà/căn hộ'.",
                                    "common_mistake": "Dùng 'change to Da Nang' thay vì 'move to Da Nang'.",
                                },
                                {
                                    "word": "excited / exciting",
                                    "reading": "/ɪkˈsaɪ.tɪd/ — /ɪkˈsaɪ.tɪŋ/",
                                    "pos": "adjective",
                                    "meaning": "cảm thấy hào hứng (người) / gây hào hứng, thú vị (sự việc)",
                                    "example": "I was very excited about my first job because the project was exciting.",
                                    "example_vi": "Tôi rất hào hứng với công việc đầu tiên vì dự án đó thật sự thú vị.",
                                    "collocations": ["be excited about", "an exciting experience"],
                                    "context": "Đuôi -ed chỉ cảm giác bên trong con người; đuôi -ing mô tả thứ tạo ra cảm giác đó.",
                                    "common_mistake": "Nói 'I am exciting' (nghĩa thành 'tôi là người thú vị') khi muốn nói 'I am excited' (tôi hào hứng).",
                                    "confusable_with": "tired/tiring, bored/boring, surprised/surprising.",
                                },
                                {
                                    "word": "unforgettable",
                                    "reading": "/ˌʌn.fɚˈɡet.ə.bəl/",
                                    "pos": "adjective",
                                    "meaning": "không thể nào quên",
                                    "example": "My first solo trip was an unforgettable memory.",
                                    "example_vi": "Chuyến đi một mình đầu tiên của tôi là một kỷ niệm khó quên.",
                                    "collocations": ["an unforgettable experience", "unforgettable moment"],
                                    "context": "Từ khóa tuyệt vời giúp câu chuyện quá khứ ở A2 có chiều sâu hơn từ 'good/nice' của A1.",
                                    "common_mistake": "Quên mạo từ 'an' trước 'unforgettable' (bắt đầu bằng nguyên âm /ʌ/).",
                                },
                                {
                                    "word": "challenge",
                                    "reading": "/ˈtʃæl.ɪndʒ/",
                                    "pos": "noun",
                                    "meaning": "thử thách, khó khăn đáng vượt qua",
                                    "example": "Living away from home was a big challenge at first.",
                                    "example_vi": "Sống xa nhà lúc đầu là một thử thách lớn.",
                                    "collocations": ["a big challenge", "face a challenge"],
                                    "context": "Dùng khi kể về khó khăn bạn đã vượt qua trong học tập hoặc công việc.",
                                    "common_mistake": "Nhầm với 'change' (sự thay đổi).",
                                },
                            ],
                            "guided_practice": {
                                "title": "Quy tắc vàng chọn -ed hay -ing",
                                "steps": [
                                    "Hỏi: Từ này mô tả CẢM XÚC của người? -> Chọn -ed (excited, tired, bored, surprised).",
                                    "Hỏi: Từ này mô tả TÍNH CHẤT của chuyến đi/bộ phim/công việc? -> Chọn -ing (exciting, tiring, boring, surprising).",
                                ],
                                "worked_example": "The long flight was tiring, so I felt very tired.",
                            },
                            "independent_practice": {
                                "title": "Kể 2 cột mốc của bản thân",
                                "task": "Nói thành tiếng 2 câu về một trải nghiệm đáng nhớ của bạn dùng 1 tính từ -ed và 1 tính từ -ing.",
                                "self_check": ["Bạn đã phân biệt đúng 'I was excited' và 'It was exciting' chưa?"],
                            },
                            "summary": [
                                "Cụm cột mốc A2: graduate from, move to, get my first job, face a challenge.",
                                "-ed = cảm xúc con người (excited, tired) | -ing = tính chất sự việc (exciting, tiring).",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp từ mô tả hiện tại (English A1) sang kể về trải nghiệm và cảm xúc cá nhân.",
                                "next": "Bài 1.2 hệ thống hóa Past Simple vs. Past Continuous để kể chuyện có chiều sâu.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn cặp tính từ -ed / -ing ĐÚNG trong câu: 'The hike was very ____, so we were really ____ at the end.'",
                                ["tiring / tired", "tired / tiring", "tiring / tiring", "tired / tired"],
                                "tiring / tired",
                                "Chuyến leo núi (sự việc) gây mệt -> 'tiring'; chúng tôi (người cảm nhận) thấy mệt -> 'tired'.",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "Điền 1 giới từ: 'My brother graduated ____ university two years ago.'",
                                ["from"],
                                "Cụm cố định: 'graduate from + tên trường/bậc học'.",
                                "4 chữ cái, bắt đầu bằng f",
                            ),
                            _match(
                                "Nối mỗi cụm từ với nghĩa tiếng Việt phù hợp:",
                                {
                                    "move to a new city": "chuyển đến thành phố mới",
                                    "face a challenge": "đối mặt thử thách",
                                    "unforgettable memory": "kỷ niệm khó quên",
                                    "excited about": "hào hứng về",
                                },
                                "Các cụm từ này giúp bạn kể trải nghiệm quá khứ tự nhiên ở trình độ A2.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u1-l2-past-simple-vs-continuous",
                        "title": "Bài 1.2: Past Simple & Past Continuous — Kể chuyện có bối cảnh",
                        "skill_focus": "grammar",
                        "objective": "Kết hợp Past Continuous (hành động đang diễn ra làm nền) với Past Simple (sự việc bất ngờ cắt ngang) dùng when / while.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Chia thành thạo Past Simple (V-ed / cột 2, didn't + V, Did + S + V?) và Past Continuous (was/were + V-ing).",
                                "Kết hợp 2 thì bằng 'when' (trước hành động ngắn cắt ngang) và 'while' (trước hành động dài đang diễn ra).",
                            ],
                            "introduction": "Nếu chỉ dùng Past Simple, câu chuyện của bạn chỉ là chuỗi sự việc rời rạc. Ở trình độ A2, bạn dùng Past Continuous (was/were + V-ing) để vẽ bối cảnh ('Tôi đang đi bộ về nhà...') và Past Simple để nêu sự kiện bất ngờ xen vào ('...thì trời bất ngờ đổ mưa!').",
                            "grammar": [
                                {
                                    "title": "Past Simple kết hợp Past Continuous với When / While",
                                    "explanation": "Past Continuous (was/were + V-ing) mô tả hành động đang diễn ra tại một thời điểm trong quá khứ hoặc làm nền cho câu chuyện. Past Simple (V2/V-ed) mô tả hành động ngắn xảy ra và kết thúc hoặc cắt ngang hành động nền.",
                                    "formula": "S + was/were + V-ing + WHEN + S + V2/ed  |  WHILE + S + was/were + V-ing, S + V2/ed",
                                    "usage": "I/He/She/It -> was (wasn't) + V-ing | You/We/They -> were (weren't) + V-ing.",
                                    "conditions": "Dấu hiệu quá khứ: yesterday, last week/year, two years ago, at 8 p.m. yesterday, when, while.",
                                    "affirmative": ["I was walking home when it suddenly started to rain.", "While we were having dinner, my friend called from Japan."],
                                    "negative": ["He didn't see the sign because he wasn't looking.", "They weren't sleeping at midnight."],
                                    "question": ["What were you doing when the power went out?", "Did you meet anyone interesting at the conference?"],
                                    "examples": [
                                        "At 7:00 p.m. yesterday, I was studying English.",
                                        "I met my best friend while I was waiting for the bus.",
                                    ],
                                    "common_mistakes": [
                                        "✗ I didn't went to school. -> ✓ I didn't go to school. (Sau didn't dùng V nguyên mẫu)",
                                        "✗ When I walked home, I was seeing an accident. -> ✓ While I was walking home, I saw an accident. (Hành động dài làm nền dùng Past Continuous; sự kiện ngắn dùng Past Simple)",
                                        "✗ We was waiting. -> ✓ We were waiting. (You/We/They luôn dùng were)",
                                    ],
                                    "comparison": "Past Simple ('At 8 p.m., I ate dinner' = 8 giờ mới bắt đầu ăn) vs. Past Continuous ('At 8 p.m., I was eating dinner' = lúc 8 giờ đang ăn dở).",
                                }
                            ],
                            "guided_practice": {
                                "title": "Phân biệt hành động NỀN (dài) vs. CẮT NGANG (ngắn)",
                                "steps": [
                                    "Hành động dài, đang diễn ra (walk, cook, wait, sleep) -> was/were + V-ing.",
                                    "Sự kiện ngắn, đột ngột (ring, drop, meet, start to rain) -> V2/V-ed.",
                                ],
                                "worked_example": "While Lan ___ (cook) dinner, the phone ___ (ring). -> was cooking / rang.",
                            },
                            "independent_practice": {
                                "title": "Viết 2 câu kể tình huống bất ngờ",
                                "task": "Tự viết 1 câu dùng 'when' và 1 câu dùng 'while' kể về một lần gặp bạn cũ hoặc trời mưa bất chợt.",
                                "self_check": ["Sau 'didn't' hoặc 'Did' đã giữ động từ nguyên mẫu chưa?"],
                            },
                            "summary": [
                                "Hành động nền đang diễn ra: was/were + V-ing | Hành động ngắn xen vào: V2/V-ed.",
                                "WHEN + Past Simple (hành động ngắn) | WHILE + Past Continuous (hành động dài).",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp từ vựng trải nghiệm (1.1) vào cấu trúc kể chuyện quá khứ chuẩn A2.",
                                "next": "Bài 1.3 đọc câu chuyện thật về một kỷ niệm đáng nhớ sử dụng nhuần nhuyễn 2 thì quá khứ.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn cặp động từ đúng: 'While I ____ for the bus, I ____ my old English teacher.'",
                                ["was waiting / met", "waited / was meeting", "was waiting / meet", "were waiting / met"],
                                "was waiting / met",
                                "'wait for the bus' là hành động nền dài -> 'was waiting'; 'meet' là sự việc bất ngờ xảy ra -> 'met'.",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp thành câu hỏi về thời điểm trong quá khứ:",
                                ["What", "were", "you", "doing", "at", "8", "p.m.", "yesterday?"],
                                "Câu hỏi Past Continuous: Wh-word + were + S + V-ing + mốc thời gian cụ thể trong quá khứ.",
                            ),
                            _fill(
                                "Chia động từ trong ngoặc: 'She ____ (not / go) to the party because she was feeling tired.'",
                                ["didn't go", "did not go"],
                                "Phủ định Past Simple dùng 'didn't + V nguyên mẫu' ('didn't go').",
                                "didn't + nguyên mẫu",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u1-l3-reading-first-job-story",
                        "title": "Bài 1.3: Đọc hiểu — Ngày đầu đi làm khó quên của Tuấn",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài kể chuyện A2 (130+ từ), phân tích trình tự sự kiện và nguyên nhân – kết quả.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Hiểu mạch câu chuyện quá khứ gồm: mở đầu bối cảnh -> sự cố bất ngờ -> cách xử lý -> bài học rút ra.",
                                "Đoán nghĩa từ mới qua ngữ cảnh (nervous, umbrella, relieved).",
                            ],
                            "introduction": "Ở trình độ A2, bài đọc dài hơn và mang tính kể chuyện cao hơn. Hãy đọc trải nghiệm ngày đầu đi làm của Tuấn để xem cách tác giả kết hợp Past Simple, Past Continuous và cảm xúc.",
                            "reading": {
                                "objective": "Xác định sự cố xảy ra trên đường đi làm, ai đã giúp Tuấn và cảm xúc của Tuấn cuối ngày.",
                                "context": "Chuyên mục 'Unforgettable First Days' trên tạp chí sinh viên.",
                                "passage": "Two years ago, I graduated from university and got my first job at a small design studio in Hanoi. I was really excited, but also a little nervous. On my first Monday morning, I woke up early, wore my best white shirt, and left home at 7:15. While I was walking to the bus stop, dark clouds suddenly covered the sky and it started to rain heavily! Worse still, I didn't have an umbrella in my bag. Just when I was trying to run under a shop roof, a kind woman offered to share her umbrella with me. Surprisingly, she was also going to the same building — she was my new team manager! Thanks to her, I arrived on time and had a wonderful first day. It was an unforgettable lesson: always check the weather before you leave!",
                                "vocabulary_highlights": [
                                    "nervous (/ˈnɝː.vəs/) — hồi hộp, lo lắng",
                                    "worse still — tệ hơn nữa là",
                                    "offer to V — đề nghị/ngỏ ý làm gì",
                                    "thanks to — nhờ có",
                                ],
                                "translation_hint": "Hai năm trước Tuấn tốt nghiệp và nhận việc đầu tiên tại studio thiết kế ở Hà Nội. Sáng thứ Hai đầu tiên, đang đi bộ ra trạm xe buýt thì trời bất ngờ mưa to mà Tuấn quên mang ô. Một người phụ nữ tốt bụng che ô chung — bất ngờ đó chính là trưởng nhóm mới của Tuấn. Nhờ chị, Tuấn đến đúng giờ và có ngày đầu tuyệt vời.",
                            },
                            "guided_practice": {
                                "title": "Nhận diện cấu trúc 4 bước của một câu chuyện A2",
                                "steps": [
                                    "1. Bối cảnh (Two years ago, I graduated...)",
                                    "2. Sự cố bất ngờ (While I was walking..., it started to rain heavily!)",
                                    "3. Giải quyết (a kind woman offered to share her umbrella...)",
                                    "4. Kết quả & bài học (Thanks to her, I arrived on time...)",
                                ],
                                "worked_example": "Câu chuyện hay ở A2 luôn có 1 bước ngoặt ('Surprisingly, she was my new team manager!').",
                            },
                            "independent_practice": {
                                "title": "Tóm tắt câu chuyện bằng 3 câu tiếng Anh",
                                "task": "Tự viết nháp 3 câu quá khứ tóm tắt: Bối cảnh -> Sự cố -> Kết cục của ngày đầu đi làm của Tuấn.",
                                "self_check": ["Cả 3 câu tóm tắt đều chia ở thì quá khứ chưa?"],
                            },
                            "summary": [
                                "Từ nối kể chuyện đắt giá ở A2: suddenly (bất ngờ), worse still (tệ hơn nữa), surprisingly (thật bất ngờ), thanks to (nhờ có).",
                                "Past Continuous + Past Simple tạo nhịp kể chuyện tự nhiên, sinh động.",
                            ],
                            "knowledge_connection": {
                                "previous": "Áp dụng từ vựng (1.1) và 2 thì quá khứ (1.2) vào bài đọc kể chuyện dài.",
                                "next": "Bài 1.4 luyện nghe – nói kể lại một sự cố nhỏ đáng nhớ.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Sự cố gì xảy ra khi Tuấn đang đi bộ ra trạm xe buýt?",
                                [
                                    "Trời bất ngờ mưa lớn trong khi Tuấn không mang theo ô",
                                    "Tuấn đến trạm muộn nên bị lỡ chuyến xe buýt cuối cùng",
                                    "Tuấn phát hiện mình quên bộ hồ sơ phỏng vấn ở nhà",
                                    "Chiếc xe máy của Tuấn đột ngột bị hỏng giữa đường",
                                ],
                                "Trời bất ngờ mưa lớn trong khi Tuấn không mang theo ô",
                                "Đoạn văn nêu: 'While I was walking to the bus stop... it started to rain heavily! Worse still, I didn't have an umbrella.'",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "Điều bất ngờ về người phụ nữ đã che ô giúp Tuấn là gì?",
                                [
                                    "Chị ấy chính là trưởng nhóm mới của Tuấn",
                                    "Chị ấy là bạn học cũ thời đại học của Tuấn",
                                    "Chị ấy là chủ tiệm cà phê gần đó",
                                    "Chị ấy đang đi phỏng vấn xin việc cùng Tuấn",
                                ],
                                "Chị ấy chính là trưởng nhóm mới của Tuấn",
                                "Bài đọc nêu: 'Surprisingly, she was also going to the same building — she was my new team manager!'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Tuấn bị đi làm muộn trong ngày đầu tiên vì trời mưa.",
                                False,
                                "Sai. Nhờ người phụ nữ che ô giúp, Tuấn đã đến đúng giờ ('Thanks to her, I arrived on time').",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u1-l4-listening-speaking-sharing-experience",
                        "title": "Bài 1.4: Nghe & Nói — Kể lại một kỷ niệm & Phản hồi khi nghe chuyện",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu câu chuyện quá khứ trong hội thoại và dùng các câu phản hồi tự nhiên (Really? What happened next? That sounds amazing!).",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Nghe hiểu chuỗi sự kiện quá khứ và cảm xúc của người kể.",
                                "Sử dụng các câu phản hồi lắng nghe tích cực (active listening): 'Really?', 'No way!', 'What happened next?', 'How lucky!'.",
                            ],
                            "introduction": "Trong giao tiếp A2, kỹ năng nghe – nói không chỉ là tự kể chuyện mà còn là biết phản hồi khi bạn bè kể chuyện. Các câu đệm như 'Oh no! What happened next?' giúp cuộc hội thoại cực kỳ tự nhiên.",
                            "listening": {
                                "objective": "Nghe hiểu chuyện gì xảy ra với chiếc điện thoại của Lan và cách chị ấy tìm lại nó.",
                                "audio_status": "tts_only",
                                "audio_note": AUDIO_NOTE,
                                "audio_text": "Hey Lan, how was your weekend? It was quite dramatic! On Saturday afternoon, I was taking photos near the river when I dropped my phone on the grass and didn't notice. Oh no! What happened next? When I got to the café ten minutes later, I checked my bag and panicked! I ran back to the river right away. Did you find it? Yes! A young student was sitting on the bench holding my phone, waiting for me to come back. How lucky! That's really kind of him!",
                                "script": [
                                    "Ben: Hey Lan, how was your weekend?",
                                    "Lan: It was quite dramatic! On Saturday afternoon, I was taking photos near the river when I dropped my phone on the grass and didn't notice.",
                                    "Ben: Oh no! What happened next?",
                                    "Lan: When I got to the café ten minutes later, I checked my bag and panicked! I ran back to the river right away.",
                                    "Ben: Did you find it?",
                                    "Lan: Yes! A young student was sitting on the bench holding my phone, waiting for me to come back.",
                                    "Ben: How lucky! That's really kind of him!",
                                ],
                                "key_phrases": [
                                    "What happened next? — Sau đó chuyện gì xảy ra?",
                                    "right away — ngay lập tức",
                                    "How lucky! — Thật may mắn!",
                                    "That's really kind of him! — Cậu ấy thật tốt bụng!",
                                ],
                                "speaker_notes": "Chú ý câu cảm thán 'How lucky!' và câu hỏi nối chuyện 'What happened next?'.",
                            },
                            "speaking": {
                                "topic": "Kể lại một trải nghiệm hoặc sự cố nhỏ đáng nhớ",
                                "situation": "Bạn kể cho một người bạn nghe về một lần bị lạc đường, quên đồ hoặc gặp chuyện bất ngờ.",
                                "objective": "Kể câu chuyện 5–6 câu dùng đúng Past Simple + Past Continuous và phản hồi tự nhiên.",
                                "useful_expressions": [
                                    "Last month / Last weekend, something funny/surprising happened to me.",
                                    "I was [V-ing] when [Past Simple]...",
                                    "At first I felt nervous/worried, but then...",
                                    "Really? What happened next? / How lucky!",
                                ],
                                "sample_dialogue": [
                                    "A: How was your weekend?",
                                    "B: Pretty exciting! While I was cycling in the park, I met my old high school friend.",
                                    "A: Really? What did you do?",
                                    "B: We talked for two hours at a café!",
                                ],
                                "guided_task": "Kể lại câu chuyện của Lan bằng ngôi thứ 3 (3–4 câu): 'Last Saturday, Lan was taking photos when...'",
                                "independent_task": "Kể một kỷ niệm có thật của bạn trong 45 giây theo 4 bước: Khi nào -> Đang làm gì -> Chuyện gì xảy ra -> Cảm xúc.",
                                "prompts": [
                                    "Set the scene with Past Continuous.",
                                    "Describe the main event with Past Simple.",
                                    "Share how you felt using an -ed or -ing adjective.",
                                ],
                                "evaluation_criteria": [
                                    "Kết hợp được ít nhất 1 câu Past Continuous + Past Simple.",
                                    "Dùng đúng quá khứ bất quy tắc (dropped, got, ran, found, met).",
                                ],
                                "tips": "Đừng đọc đều đều — nhấn giọng nhẹ vào từ 'suddenly', 'surprisingly', 'luckily' để câu chuyện cuốn hút.",
                            },
                            "guided_practice": {
                                "title": "Chọn câu phản hồi đúng cảm xúc",
                                "steps": [
                                    "Tin xấu/sự cố -> 'Oh no! What happened next?'",
                                    "Tin tốt/may mắn -> 'How lucky!' / 'That's wonderful!'",
                                    "Tin bất ngờ -> 'Really?' / 'No way!'",
                                ],
                                "worked_example": "A: I lost my wallet, but a taxi driver returned it! -> B: Oh no... wait, how lucky!",
                            },
                            "independent_practice": {
                                "title": "Thực hành phản xạ 3 tình huống",
                                "task": "Nói to câu phản hồi phù hợp nếu bạn nghe: (1) I graduated last week! (2) I missed my flight! (3) I found my lost keys!",
                                "self_check": ["Bạn đã chọn đúng cảm xúc cho cả 3 câu phản hồi chưa?"],
                            },
                            "summary": [
                                "Phản hồi tích cực khi nghe kể chuyện: 'Oh no! What happened next?', 'How lucky!', 'Really?'.",
                                "'right away' = ngay lập tức (tự nhiên hơn 'immediately' trong văn nói A2).",
                            ],
                            "knowledge_connection": {
                                "previous": "Ứng dụng kể chuyện quá khứ từ bài đọc 1.3 vào giao tiếp nói tương tác.",
                                "next": "Bài 1.5 viết bài kể lại một trải nghiệm đáng nhớ trọn vẹn 8–10 câu.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Lan đang làm gì khi làm rơi điện thoại xuống bãi cỏ?",
                                ["Đang chụp ảnh gần bờ sông", "Đang ngồi uống cà phê", "Đang chạy bộ buổi sáng", "Đang đạp xe về nhà"],
                                "Đang chụp ảnh gần bờ sông",
                                "Lan kể: 'I was taking photos near the river when I dropped my phone on the grass.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "Ai đã giữ giúp điện thoại của Lan?",
                                ["Một bạn sinh viên trẻ ngồi trên ghế đá chờ Lan quay lại", "Một nhân viên phục vụ ở quán cà phê nơi Lan ngồi nghỉ", "Bạn Ben vì cậu ấy đã đi cùng Lan ra bờ sông hôm Thứ Bảy", "Một chú bảo vệ công viên đã cất nó vào phòng giữ đồ"],
                                "Một bạn sinh viên trẻ ngồi trên ghế đá chờ Lan quay lại",
                                "Lan nói: 'A young student was sitting on the bench holding my phone, waiting for me to come back.'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Cụm 'What happened next?' dùng để bày tỏ sự quan tâm và mời người kể tiếp tục câu chuyện.",
                                True,
                                "Đúng. Đây là câu phản hồi cốt lõi trong giao tiếp kể chuyện.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u1-l5-writing-memorable-experience",
                        "title": "Bài 1.5: Viết & Ôn tập Unit 1 — Viết bài kể về trải nghiệm khó quên",
                        "skill_focus": "writing",
                        "objective": "Viết đoạn văn tự sự 8–10 câu kể một kỷ niệm đáng nhớ theo bố cục 4 phần dùng Past Simple, Past Continuous và tính từ -ed/-ing.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Viết đoạn văn tự sự A2 có mạch truyện rõ ràng (Bối cảnh -> Sự việc -> Giải quyết -> Bài học/Cảm xúc).",
                                "Sử dụng chính xác quá khứ bất quy tắc, when/while và trạng từ nối (suddenly, luckily, finally).",
                            ],
                            "introduction": "Khác với bài viết liệt kê ở A1, viết ở trình độ A2 yêu cầu bạn kể được một câu chuyện có mở đầu, cao trào và kết thúc rõ ràng. Hãy áp dụng công thức 4 phần của Unit 1.",
                            "writing": {
                                "objective": "Viết đoạn văn 8–10 câu kể về một trải nghiệm đáng nhớ của bạn (ngày đầu đi học/đi làm, một sự cố nhỏ hoặc một kỷ niệm vui).",
                                "prompt": "Viết đoạn văn 8–10 câu với chủ đề 'An Unforgettable Experience' kể lại một trải nghiệm có thật hoặc ấn tượng với bạn.",
                                "instructions": "Sử dụng ít nhất 1 câu kết hợp Past Continuous + Past Simple (when/while), 2 trạng từ nối chuyện (suddenly, luckily, surprisingly, finally) và 1 cặp tính từ -ed/-ing.",
                                "structure": [
                                    "Mở đầu (1–2 câu): Thời gian, địa điểm và cảm xúc ban đầu (Last year... I was very excited...).",
                                    "Bối cảnh & sự cố (3–4 câu): Dùng Past Continuous + when/while + Past Simple kể điều bất ngờ xảy ra.",
                                    "Cách xử lý (2–3 câu): Bạn hoặc ai đó đã làm gì tiếp theo (Luckily, ...).",
                                    "Kết & bài học (1–2 câu): Cảm xúc sau đó và vì sao đó là kỷ niệm khó quên.",
                                ],
                                "key_language": [
                                    "Last year / Two months ago...",
                                    "While I was ..., suddenly ...",
                                    "Luckily / Surprisingly / Finally,",
                                    "It was an unforgettable experience because...",
                                ],
                                "sample_answer": "Last summer, I had an unforgettable experience during my first trip to Hoi An. I was really excited because I wanted to see the old lanterns at night. On the first evening, while my friends and I were walking along the river, my shoe strap suddenly broke! At first, I felt embarrassed and worried because the shops looked closed. Luckily, a friendly local shoemaker was still sitting near the bridge. He fixed my shoe in five minutes and only charged a tiny amount. Thanks to his kindness, we continued enjoying the exciting night market. It was a small problem, but it taught me how warm and helpful people can be.",
                                "rubric": [
                                    "Có đủ 4 phần truyện: Bối cảnh -> Sự cố -> Xử lý -> Cảm xúc/Bài học.",
                                    "Chia nhất quán thì quá khứ (Past Simple & ít nhất 1 câu Past Continuous với when/while).",
                                    "Dùng chính xác tính từ -ed/-ing và ít nhất 2 từ nối chuyện.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra tính nhất quán thì quá khứ",
                                "steps": [
                                    "Lỗi hay gặp nhất ở A2 là đang kể quá khứ lại trượt về hiện tại ('I went to... then I see...').",
                                    "Rà soát toàn bộ động từ chính của bài viết để chắc chắn mọi sự kiện quá khứ đều chia ở V2/V-ed hoặc was/were + V-ing.",
                                ],
                                "worked_example": "✗ I walked into the room and see my friend. -> ✓ I walked into the room and saw my friend.",
                            },
                            "independent_practice": {
                                "title": "Viết bài tự sự Unit 1",
                                "task": "Nhập đoạn văn 8–10 câu của bạn vào ô Luyện viết và tự kiểm tra tính nhất quán thì quá khứ.",
                                "self_check": ["Có động từ bất quy tắc nào chưa đổi sang cột 2 (go->went, see->saw, feel->felt, meet->met) không?"],
                            },
                            "summary": [
                                "Kể chuyện A2 = Quá khứ nhất quán + Bối cảnh (Past Continuous) + Sự kiện (Past Simple) + Từ nối (suddenly, luckily).",
                                "Kết thúc bằng 1 câu cảm xúc hoặc bài học giúp bài viết sâu sắc và tự nhiên.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp trọn vẹn Unit 1 (English A2).",
                                "next": "Unit 2 áp dụng kỹ năng kể chuyện quá khứ vào chủ đề Du lịch, Khách sạn & Kỳ nghỉ.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu giữ nhất quán thì quá khứ và kết hợp when/while ĐÚNG:",
                                [
                                    "We were walking by the river when it suddenly started to rain.",
                                    "We walked by the river when it suddenly starting to rain.",
                                    "While we walked by the river, it starts to rain suddenly.",
                                    "We were walk by the river when it suddenly started to rain.",
                                ],
                                "We were walking by the river when it suddenly started to rain.",
                                "Hành động dài 'were walking' + 'when' + hành động cắt ngang Past Simple 'started'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "Chia quá khứ bất quy tắc của động từ 'feel': 'At first I ____ nervous, but then I relaxed.'",
                                ["felt"],
                                "Quá khứ đơn (V2) của 'feel' là 'felt'.",
                                "4 chữ cái, bắt đầu bằng f",
                            ),
                            _order(
                                "Sắp xếp thành câu kết bài tự sự A2:",
                                ["It", "was", "an", "unforgettable", "experience", "for", "me."],
                                "Mạo từ 'an' đứng trước 'unforgettable' (âm nguyên âm /ʌ/).",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "Chọn câu đúng về tính từ -ed / -ing:",
                        [
                            "I was surprised because the ending of the movie was so surprising.",
                            "I was surprising because the ending of the movie was so surprised.",
                            "I was surprised because the ending of the movie was so surprised.",
                            "I surprising because the movie surprised.",
                        ],
                        "I was surprised because the ending of the movie was so surprising.",
                        "Cảm xúc của người ('I') dùng -ed ('surprised'); tính chất của cái kết ('the ending') dùng -ing ('surprising').",
                        "vocabulary_practice",
                        15,
                    ),
                    _mcq(
                        "Chọn cặp động từ đúng: 'What ____ you ____ when I ____ you last night?'",
                        ["were / doing / called", "did / doing / called", "was / doing / call", "were / do / called"],
                        "were / doing / called",
                        "Hỏi hành động đang diễn ra tại lúc gọi dùng 'What were you doing', hành động ngắn cắt ngang dùng 'called'.",
                        "grammar_practice",
                        15,
                    ),
                    _fill(
                        "Điền 1 từ nối: '____ I was waiting at the station, I read two chapters of my book.'",
                        ["While"],
                        "Trước mệnh đề Past Continuous (hành động dài đang diễn ra), ta ưu tiên dùng 'While'.",
                        "5 chữ cái, bắt đầu bằng W",
                        15,
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 2: TRAVEL, HOLIDAYS & ACCOMMODATION
            # -----------------------------------------------------------------
            {
                "title": "Unit 2: Travel, Holidays & Accommodation",
                "description": "Từ vựng sân bay, khách sạn, hành lý, quá khứ bất quy tắc trong du lịch và giải quyết tình huống khi đi nghỉ mát.",
                "lessons": [
                    {
                        "slug": "en-a2-u2-l1-travel-hotel-vocab",
                        "title": "Bài 2.1: Từ vựng Sân bay, Đặt phòng khách sạn & Hành lý",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng thành thạo từ vựng du lịch thực tế (boarding pass, luggage, reservation, check in/out, delayed, sightseeing).",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Nắm rõ từ vựng ở sân bay và khách sạn (reservation, boarding pass, luggage, check in/out, single/double room).",
                                "Phân biệt 'luggage / baggage' (không đếm được) với 'suitcase / bag' (đếm được).",
                            ],
                            "introduction": "Đi du lịch nước ngoài tự túc đòi hỏi bạn hiểu bảng thông báo sân bay và làm thủ tục nhận phòng khách sạn. Chú ý: 'luggage' giống 'bread' ở A1 — là danh từ KHÔNG đếm được!",
                            "vocabulary": [
                                {
                                    "word": "reservation",
                                    "reading": "/ˌrez.ɚˈveɪ.ʃən/",
                                    "pos": "noun",
                                    "meaning": "sự đặt chỗ trước (phòng khách sạn, bàn ăn, vé)",
                                    "example": "Hello, I have a reservation under the name Nguyen Minh.",
                                    "example_vi": "Xin chào, tôi có đặt phòng trước dưới tên Nguyễn Minh.",
                                    "collocations": ["make a reservation", "have a reservation", "cancel a reservation"],
                                    "context": "Câu mở đầu chuẩn xác nhất khi check-in khách sạn hoặc nhà hàng.",
                                    "common_mistake": "Nói 'I booked a reservation' (lặp nghĩa) -> ✓ 'I made a reservation' hoặc 'I booked a room'.",
                                },
                                {
                                    "word": "boarding pass / gate",
                                    "reading": "/ˈbɔːr.dɪŋ pæs/ — /ɡeɪt/",
                                    "pos": "noun",
                                    "meaning": "thẻ lên máy bay / cửa ra máy bay",
                                    "example": "Please show your passport and boarding pass at Gate 12.",
                                    "example_vi": "Vui lòng xuất trình hộ chiếu và thẻ lên máy bay tại Cửa số 12.",
                                    "collocations": ["print a boarding pass", "boarding gate", "boarding time"],
                                    "context": "Khác với vé đặt chỗ (ticket/booking), bạn cần 'boarding pass' mới qua được cửa lên máy bay.",
                                    "common_mistake": "Nhầm 'boarding pass' với 'passport' (hộ chiếu).",
                                },
                                {
                                    "word": "luggage / suitcase",
                                    "reading": "/ˈlʌɡ.ɪdʒ/ — /ˈsuːt.keɪs/",
                                    "pos": "noun",
                                    "meaning": "hành lý (không đếm được) / vali (đếm được)",
                                    "example": "I packed light, so I only brought one small suitcase — not much luggage.",
                                    "example_vi": "Tôi mang đồ gọn nhẹ nên chỉ đem một chiếc vali nhỏ — không nhiều hành lý.",
                                    "collocations": ["hand luggage", "checked luggage", "pack a suitcase"],
                                    "context": "KHÔNG thêm -s vào 'luggage' (sai: 'two luggages' -> đúng: 'two pieces of luggage' hoặc 'two suitcases').",
                                    "common_mistake": "Viết 'many luggages' -> ✓ 'a lot of luggage' / 'two suitcases'.",
                                    "confusable_with": "luggage (không đếm được) vs. suitcase (đếm được).",
                                },
                                {
                                    "word": "delayed / cancelled",
                                    "reading": "/dɪˈleɪd/ — /ˈkæn.səld/",
                                    "pos": "adjective",
                                    "meaning": "bị hoãn (chậm giờ) / bị hủy bỏ hoàn toàn",
                                    "example": "Our flight was delayed by two hours because of bad weather.",
                                    "example_vi": "Chuyến bay của chúng tôi bị hoãn 2 tiếng vì thời tiết xấu.",
                                    "collocations": ["a delayed flight", "be delayed by 30 minutes", "cancelled train"],
                                    "context": "Hai từ quan trọng nhất trên bảng điện tử sân bay/nhà ga.",
                                    "common_mistake": "Nhầm 'delayed' (trễ giờ, vẫn bay) với 'cancelled' (hủy chuyến hoàn toàn).",
                                },
                                {
                                    "word": "sightseeing",
                                    "reading": "/ˈsaɪtˌsiː.ɪŋ/",
                                    "pos": "noun",
                                    "meaning": "hoạt động tham quan ngắm cảnh",
                                    "example": "We went sightseeing around the ancient town all afternoon.",
                                    "example_vi": "Chúng tôi đi tham quan quanh phố cổ suốt buổi chiều.",
                                    "collocations": ["go sightseeing", "a sightseeing tour"],
                                    "context": "Luôn đi với động từ 'go' ('go sightseeing', không dùng 'do sightseeing').",
                                    "common_mistake": "Nói 'do sightseeing' hoặc 'go to sightseeing' -> ✓ 'go sightseeing'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Ghép cụm động từ du lịch chuẩn",
                                "steps": [
                                    "make a reservation / book a room (đặt phòng).",
                                    "check in (nhận phòng / làm thủ tục bay) <-> check out (trả phòng).",
                                    "go sightseeing (đi tham quan) | pack a suitcase (xếp vali).",
                                ],
                                "worked_example": "We checked in at 2:00 p.m. and then went sightseeing.",
                            },
                            "independent_practice": {
                                "title": "Đặt 3 câu về một chuyến đi bạn từng đi",
                                "task": "Dùng 'made a reservation', 'packed one suitcase' và 'went sightseeing' để nói về một chuyến du lịch gần nhất.",
                                "self_check": ["Có lỡ thêm -s vào 'luggage' không?"],
                            },
                            "summary": [
                                "luggage = không đếm được (a piece of luggage) | suitcase = đếm được (two suitcases).",
                                "delayed = trễ giờ | cancelled = hủy chuyến | go sightseeing = đi tham quan.",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng chủ đề trải nghiệm cá nhân (Unit 1) sang ngữ cảnh du lịch quốc tế.",
                                "next": "Bài 2.2 hệ thống nhóm động từ bất quy tắc du lịch và câu hỏi Wh-questions ở Past Simple.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Câu nào dùng danh từ 'luggage' / 'suitcase' ĐÚNG ngữ pháp?",
                                [
                                    "I brought two suitcases and a small bag of hand luggage.",
                                    "I brought two luggages and a small suitcase.",
                                    "I brought many luggages on the plane.",
                                    "I went to sightseeing with two luggages.",
                                ],
                                "I brought two suitcases and a small bag of hand luggage.",
                                "'suitcase' đếm được (two suitcases), còn 'luggage' không đếm được (không thêm -s).",
                                "vocabulary_practice",
                            ),
                            _match(
                                "Nối từ du lịch với nghĩa tiếng Việt chính xác:",
                                {
                                    "boarding pass": "thẻ lên máy bay",
                                    "reservation": "đặt chỗ / đặt phòng trước",
                                    "delayed": "bị hoãn / trễ giờ",
                                    "go sightseeing": "đi tham quan ngắm cảnh",
                                },
                                "Phân biệt rõ 'delayed' (trễ giờ) với 'cancelled' (hủy chuyến).",
                            ),
                            _fill(
                                "Điền 1 động từ đúng dạng quá khứ: 'We ____ sightseeing around the old city yesterday.'",
                                ["went"],
                                "Cụm cố định là 'go sightseeing' -> quá khứ đơn là 'went sightseeing'.",
                                "Quá khứ của go",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-past-simple-travel",
                        "title": "Bài 2.2: Thì Quá khứ đơn (Past Simple) & Câu hỏi chi tiết chuyến đi",
                        "skill_focus": "grammar",
                        "objective": "Thành thạo nhóm động từ bất quy tắc du lịch (fly->flew, buy->bought, take->took, stay->stayed) và đặt câu hỏi Wh-questions về chuyến đi.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Sử dụng chính xác 12 động từ quá khứ du lịch cốt lõi (went, flew, stayed, booked, took, ate, bought, saw, visited, spent, had, came).",
                                "Đặt đúng cấu trúc câu hỏi Wh-questions ở quá khứ (Where did you stay? How long did you stay? How much did it cost? / How was the weather?).",
                            ],
                            "introduction": "Khi hỏi thăm bạn bè sau một chuyến du lịch, bạn cần phân biệt rõ khi nào dùng 'Did + S + V' (cho động từ thường: Where did you go?) và khi nào dùng 'Was/Were + S' (cho tính từ/trạng thái: How was the food? Were the hotels expensive?).",
                            "grammar": [
                                {
                                    "title": "Câu hỏi Past Simple: Did + V vs. Was / Were",
                                    "explanation": "Với động từ thường (go, stay, eat, buy, take), dùng trợ động từ 'Did' và giữ động từ nguyên mẫu. Với tính từ, danh từ hoặc vị trí (không có động từ thường), dùng 'Was / Were' và TUYỆT ĐỐI không dùng 'Did'.",
                                    "formula": "Wh-word + did + S + V(nguyên mẫu)?  |  Wh-word + was/were + S + (Adj/Place)?",
                                    "usage": "Where did you stay? / How did you get there? / How long did you stay? / How was the weather? / Were the beaches crowded?",
                                    "conditions": "Chú ý câu hỏi với 'cost' (giá bao nhiêu) và 'take' (mất bao lâu): 'How much did the flight cost?' / 'How long did the flight take?'.",
                                    "affirmative": ["We flew to Phu Quoc and stayed at a seaside hotel.", "We took lots of photos and bought local souvenirs."],
                                    "negative": ["We didn't rent a car because the island was small.", "The weather wasn't rainy at all."],
                                    "question": ["Where did you stay in Da Lat?", "How long did the flight take?", "Was the hotel comfortable?"],
                                    "examples": [
                                        "How was your trip to Japan? — It was amazing! We ate ramen every day.",
                                        "Did you buy any souvenirs? — Yes, I bought some green tea for my parents.",
                                    ],
                                    "common_mistakes": [
                                        "✗ Did you were happy? -> ✓ Were you happy? (Không bao giờ dùng Did chung với was/were)",
                                        "✗ Where did you stayed? -> ✓ Where did you stay? (Sau Did động từ trở về nguyên mẫu)",
                                        "✗ We flied to Da Nang. -> ✓ We flew to Da Nang. ('fly' là động từ bất quy tắc: fly -> flew)",
                                    ],
                                    "comparison": "How did you travel? (hỏi phương tiện -> động từ thường 'travel' dùng did) vs. How was the hotel? (hỏi chất lượng -> tính từ dùng was).",
                                }
                            ],
                            "guided_practice": {
                                "title": "Bảng 6 động từ bất quy tắc du lịch hay sai nhất",
                                "steps": [
                                    "fly -> flew | buy -> bought | take -> took",
                                    "eat -> ate | spend -> spent | see -> saw",
                                    "Ghi nhớ: mọi câu phủ định/câu hỏi đều trả về nguyên mẫu (didn't fly, did you buy).",
                                ],
                                "worked_example": "We ___ (fly) to Hue and ___ (buy) conical hats. -> flew / bought.",
                            },
                            "independent_practice": {
                                "title": "Đặt 4 câu hỏi phỏng vấn bạn đi du lịch về",
                                "task": "Viết 4 câu hỏi (2 câu dùng 'did', 2 câu dùng 'was/were') hỏi về nơi ở, phương tiện, thời tiết và đồ ăn của một chuyến đi.",
                                "self_check": ["Có câu nào dùng chung 'did' với 'was/were' hoặc chia quá khứ sau 'did' không?"],
                            },
                            "summary": [
                                "Động từ thường -> Did + S + V nguyên mẫu (Where did you go?).",
                                "Tính từ / vị trí -> Was/Were + S (How was the weather? Were the streets busy?).",
                                "Bất quy tắc thiết yếu: fly-flew, buy-bought, take-took, eat-ate, spend-spent.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp từ vựng du lịch (2.1) vào câu hỏi và câu kể Past Simple.",
                                "next": "Bài 2.3 đọc bài đánh giá khách sạn & nhật ký du lịch thực tế ở trình độ A2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu hỏi về chuyến đi ĐÚNG ngữ pháp:",
                                [
                                    "How was the weather, and where did you stay?",
                                    "How did the weather was, and where did you stayed?",
                                    "How was the weather, and where you stayed?",
                                    "Did the weather good, and where did you stay?",
                                ],
                                "How was the weather, and where did you stay?",
                                "Hỏi thời tiết dùng 'How was the weather?'; hỏi với động từ thường 'stay' dùng 'where did you stay?'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "Chia quá khứ bất quy tắc của 2 động từ 'fly' và 'buy' (cách nhau 1 dấu cách): 'We ____ to Da Nang and ____ local coffee.'",
                                ["flew bought"],
                                "fly -> flew; buy -> bought.",
                                "2 động từ quá khứ bất quy tắc, cách nhau 1 dấu cách",
                            ),
                            _order(
                                "Sắp xếp thành câu hỏi thời gian chuyến bay:",
                                ["How", "long", "did", "the", "flight", "take?"],
                                "Cấu trúc chuẩn: How long + did + S + take?",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u2-l3-reading-travel-blog",
                        "title": "Bài 2.3: Đọc hiểu — Đánh giá kỳ nghỉ 3 ngày ở Phú Quốc",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài đánh giá du lịch (travel review) gồm ưu điểm, nhược điểm và lời khuyên cho người đi sau.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt thông tin tích cực (pros) và hạn chế (cons) trong một bài review du lịch.",
                                "Hiểu nghĩa các từ nối tương phản cơ bản: although, however, unfortunately.",
                            ],
                            "introduction": "Trước khi đặt phòng khách sạn hay mua tour, người đi du lịch luôn đọc đánh giá (reviews) bằng tiếng Anh. Hãy đọc bài review của Clara về kỳ nghỉ 3 ngày tại Phú Quốc.",
                            "reading": {
                                "objective": "Xác định phương tiện di chuyển, điểm Clara hài lòng nhất, sự cố nhỏ gặp phải và lời khuyên của chị ấy.",
                                "context": "Bài đánh giá du lịch trên trang đặt phòng quốc tế.",
                                "passage": "Last month, my husband and I spent three wonderful days in Phu Quoc. We flew from Ho Chi Minh City, and the flight only took one hour. Unfortunately, our plane was delayed by forty minutes, so we arrived at the hotel later than planned. However, the hotel staff were super friendly! They checked us in quickly and gave us a quiet room with a sea view. During the trip, we rented a motorbike, visited the night market, and ate fresh grilled seafood every evening. On Sunday morning, we went swimming and took a boat tour to three small islands. The only small problem was that the Wi-Fi in our room was a bit slow. Overall, we loved the island and recommend booking your hotel early in the dry season!",
                                "vocabulary_highlights": [
                                    "unfortunately (/ʌnˈfɔːr.tʃən.ət.li/) — thật không may",
                                    "sea view — tầm nhìn hướng biển",
                                    "grilled seafood — hải sản nướng",
                                    "overall (/ˌoʊ.vɚˈɑːl/) — nhìn chung, tổng thể",
                                ],
                                "translation_hint": "Tháng trước Clara và chồng đi Phú Quốc 3 ngày, bay từ TP.HCM mất 1 tiếng (không may bị trễ 40 phút). Tuy nhiên nhân viên khách sạn rất thân thiện, xếp phòng yên tĩnh hướng biển. Họ thuê xe máy, đi chợ đêm, ăn hải sản nướng, bơi và đi tour thuyền 3 đảo. Nhược điểm nhỏ duy nhất là Wi-Fi phòng hơi chậm. Tổng thể rất hài lòng và khuyên nên đặt phòng sớm vào mùa khô.",
                            },
                            "guided_practice": {
                                "title": "Đọc nhanh bài Review bằng 3 từ khóa tín hiệu",
                                "steps": [
                                    "'Unfortunately / The only small problem' -> chỉ điểm trừ / sự cố.",
                                    "'However / Overall' -> chuyển hướng sang nhận xét tổng thể.",
                                    "'recommend + V-ing' -> lời khuyên dành cho khách sau.",
                                ],
                                "worked_example": "Lời khuyên của Clara là gì? -> 'recommend booking your hotel early in the dry season'.",
                            },
                            "independent_practice": {
                                "title": "Liệt kê 2 điểm cộng và 2 điểm trừ trong bài review",
                                "task": "Không nhìn gợi ý dịch, ghi nhanh 2 điều Clara thích và 2 sự cố/điểm trừ nhỏ trong chuyến đi.",
                                "self_check": ["Bạn đã tìm ra cả 'delayed 40 minutes' và 'slow Wi-Fi' chưa?"],
                            },
                            "summary": [
                                "Cấu trúc review chuẩn A2: Hành trình -> Điểm cộng -> Điểm trừ nhỏ -> Nhận xét tổng thể ('Overall...') & lời khuyên ('recommend + V-ing').",
                                "Từ nối mạch lạc: Unfortunately (không may), However (tuy nhiên), Overall (nhìn chung).",
                            ],
                            "knowledge_connection": {
                                "previous": "Áp dụng từ vựng du lịch (2.1) và Past Simple (2.2) vào bài đọc review thực tế.",
                                "next": "Bài 2.4 luyện nghe – nói tình huống check-in khách sạn và xử lý yêu cầu phòng.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Tại sao vợ chồng Clara đến khách sạn muộn hơn dự kiến?",
                                [
                                    "Vì chuyến bay của họ bị hoãn 40 phút",
                                    "Vì họ bị lạc đường từ sân bay",
                                    "Vì họ bị thất lạc hành lý",
                                    "Vì khách sạn không tìm thấy đặt phòng",
                                ],
                                "Vì chuyến bay của họ bị hoãn 40 phút",
                                "Bài viết ghi: 'Unfortunately, our plane was delayed by forty minutes, so we arrived at the hotel later than planned.'",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "Nhược điểm nhỏ duy nhất tại khách sạn mà Clara nhắc tới là gì?",
                                ["Wi-Fi trong phòng hơi chậm", "Nhân viên không thân thiện", "Phòng rất ồn ào", "Hải sản quá đắt"],
                                "Wi-Fi trong phòng hơi chậm",
                                "Bài ghi: 'The only small problem was that the Wi-Fi in our room was a bit slow.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Clara khuyên du khách nên đặt phòng khách sạn sớm vào mùa khô.",
                                True,
                                "Đúng. Câu cuối: 'recommend booking your hotel early in the dry season!'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u2-l4-listening-speaking-hotel-checkin",
                        "title": "Bài 2.4: Nghe & Nói — Làm thủ tục Check-in khách sạn & Hỏi tiện nghi",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu hội thoại check-in khách sạn (số phòng, giờ ăn sáng, mật khẩu Wi-Fi, giờ check-out) và đóng vai du khách.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Nghe bắt đầy đủ thông tin thiết yếu khi nhận phòng: số phòng, tầng, giờ buffet sáng, giờ trả phòng.",
                                "Đặt câu hỏi lịch sự tại quầy lễ tân ('What time is breakfast?', 'Could I have a quiet room?', 'Is Wi-Fi free?').",
                            ],
                            "introduction": "Khi nhận phòng khách sạn nước ngoài, lễ tân thường cung cấp rất nhiều thông tin cùng lúc (số phòng, thang máy, giờ ăn sáng, giờ trả phòng). Hãy luyện nghe và hỏi lại lịch sự bằng 'Could I...?' / 'What time is...?'.",
                            "listening": {
                                "objective": "Nghe chính xác số đêm ở, số phòng, giờ phục vụ bữa sáng và giờ check-out.",
                                "audio_status": "tts_only",
                                "audio_note": AUDIO_NOTE,
                                "audio_text": "Good afternoon! Welcome to Sunrise Hotel. How may I help you? Hi, I have a reservation for two nights under the name Khoa Tran. Let me check... Yes, Mr. Tran, one double room with breakfast included. Could I see your passport, please? Sure, here you are. Thank you. You are in Room 508 on the fifth floor. The elevator is on your right. What time is breakfast served? Breakfast is from 6:30 to 9:30 a.m. on the second floor. And what time is check-out? Check-out is at noon, 12:00 p.m. Enjoy your stay!",
                                "script": [
                                    "Receptionist: Good afternoon! Welcome to Sunrise Hotel. How may I help you?",
                                    "Khoa: Hi, I have a reservation for two nights under the name Khoa Tran.",
                                    "Receptionist: Let me check... Yes, Mr. Tran, one double room with breakfast included. Could I see your passport, please?",
                                    "Khoa: Sure, here you are.",
                                    "Receptionist: Thank you. You are in Room 508 on the fifth floor. The elevator is on your right.",
                                    "Khoa: What time is breakfast served?",
                                    "Receptionist: Breakfast is from 6:30 to 9:30 a.m. on the second floor.",
                                    "Khoa: And what time is check-out?",
                                    "Receptionist: Check-out is at noon, 12:00 p.m. Enjoy your stay!",
                                ],
                                "key_phrases": [
                                    "under the name... — dưới tên...",
                                    "breakfast included — đã bao gồm bữa sáng",
                                    "elevator (Mỹ) / lift (Anh) — thang máy",
                                    "Enjoy your stay! — Chúc quý khách kỳ nghỉ vui vẻ!",
                                ],
                                "speaker_notes": "Chú ý từ 'noon' = 12:00 trưa (12:00 p.m.).",
                            },
                            "speaking": {
                                "topic": "Nhận phòng khách sạn và hỏi thông tin dịch vụ",
                                "situation": "Bạn đến nhận phòng tại khách sạn, xuất trình hộ chiếu và hỏi giờ ăn sáng, mật khẩu Wi-Fi, giờ trả phòng.",
                                "objective": "Hoàn thành đối thoại check-in khách sạn lịch sự ở trình độ A2.",
                                "useful_expressions": [
                                    "Hello, I have a reservation for [number] nights under the name [Name].",
                                    "Is breakfast included? What time is breakfast served?",
                                    "Could I have the Wi-Fi password, please?",
                                    "What time is check-out?",
                                ],
                                "sample_dialogue": [
                                    "Staff: Welcome! Do you have a reservation?",
                                    "You: Yes, under the name Lan Pham for three nights.",
                                    "Staff: Here is your key card for Room 304.",
                                    "You: Thanks! What time is breakfast, and is Wi-Fi free?",
                                ],
                                "guided_task": "Đóng vai Khoa trong hội thoại mẫu và thêm 1 câu hỏi xin mật khẩu Wi-Fi.",
                                "independent_task": "Giả định bạn gặp sự cố nhỏ (phòng hơi ồn hoặc thiếu khăn tắm). Đặt 1 câu yêu cầu lịch sự với lễ tân bằng 'Excuse me, could I...?'",
                                "prompts": [
                                    "State your reservation name and number of nights.",
                                    "Ask about breakfast time and check-out time.",
                                    "Make one polite request using 'Could I...?'",
                                ],
                                "evaluation_criteria": [
                                    "Dùng đúng 'under the name...', 'Could I...?', 'What time is...?'.",
                                    "Giữ ngữ điệu lịch sự xuyên suốt hội thoại.",
                                ],
                                "tips": "Ở A2, dùng 'Could I...?' lịch sự và chuyên nghiệp hơn nhiều so với 'Can I...?' khi nói chuyện tại khách sạn/sân bay.",
                            },
                            "guided_practice": {
                                "title": "Bộ 4 câu hỏi thiết yếu tại quầy lễ tân khách sạn",
                                "steps": [
                                    "1. Giờ ăn sáng: 'What time is breakfast served?'",
                                    "2. Wi-Fi: 'Could I have the Wi-Fi password, please?'",
                                    "3. Giờ trả phòng: 'What time is check-out?'",
                                    "4. Gửi hành lý: 'Could I leave my luggage here after check-out?'",
                                ],
                                "worked_example": "Could I leave my suitcase here until 4 p.m.?",
                            },
                            "independent_practice": {
                                "title": "Thực hành nói 4 câu hỏi trên không nhìn màn hình",
                                "task": "Đọc nhẩm rồi tự hỏi to 3 câu hỏi bất kỳ dành cho lễ tân khách sạn.",
                                "self_check": ["Bạn đã bắt đầu yêu cầu lịch sự bằng 'Could I...?' chưa?"],
                            },
                            "summary": [
                                "Check-in: 'I have a reservation for [X] nights under the name [Name].'",
                                "'Could I...?' là cấu trúc yêu cầu lịch sự cốt lõi của trình độ A2.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết nối bài đọc review khách sạn (2.3) với tình huống nghe – nói thực tế tại lễ tân.",
                                "next": "Bài 2.5 viết email/đánh giá kể về một chuyến đi hoàn chỉnh của bạn.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Phòng của Khoa ở số mấy và tầng nào?",
                                ["Phòng 508, tầng 5", "Phòng 508, tầng 2", "Phòng 208, tầng 2", "Phòng 505, tầng 5"],
                                "Phòng 508, tầng 5",
                                "Lễ tân nói rõ: 'You are in Room 508 on the fifth floor.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "Bữa sáng phục vụ lúc mấy giờ và giờ trả phòng (check-out) là khi nào?",
                                ["Bữa sáng 6:30–9:30 sáng; check-out 12:00 trưa", "Bữa sáng 7:00–10:00 sáng; check-out 11:00 trưa", "Bữa sáng 6:30–9:30 sáng; check-out 2:00 chiều", "Không bao gồm bữa sáng; check-out 12:00 trưa"],
                                "Bữa sáng 6:30–9:30 sáng; check-out 12:00 trưa",
                                "Lễ tân báo: 'Breakfast is from 6:30 to 9:30 a.m... Check-out is at noon, 12:00 p.m.'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Phòng đôi của Khoa đã bao gồm bữa sáng ('breakfast included').",
                                True,
                                "Đúng. Lễ tân xác nhận: 'one double room with breakfast included.'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u2-l5-writing-travel-review",
                        "title": "Bài 2.5: Viết & Ôn tập Unit 2 — Viết bài đánh giá chuyến du lịch",
                        "skill_focus": "writing",
                        "objective": "Viết bài review chuyến đi hoặc khách sạn 8–10 câu có đủ điểm cộng, điểm trừ nhỏ và lời khuyên dùng However / Overall / recommend.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Viết bài review thực tế cân bằng giữa khen (pros) và góp ý nhẹ nhàng (cons).",
                                "Sử dụng đúng cấu trúc 'recommend + V-ing' và các từ nối 'Unfortunately / However / Overall'.",
                            ],
                            "introduction": "Viết review khách sạn hay địa điểm du lịch bằng tiếng Anh giúp bạn chia sẻ trải nghiệm thật với cộng đồng quốc tế. Đây là bài viết tổng kết hoàn chỉnh cho Chương 1 của English A2.",
                            "writing": {
                                "objective": "Viết 8–10 câu đánh giá một chuyến du lịch hoặc nơi lưu trú bạn từng trải nghiệm.",
                                "prompt": "Viết một bài review du lịch (8–10 câu) kể về chuyến đi gần nhất của bạn: đi đâu, di chuyển thế nào, ở đâu, điểm bạn thích nhất, 1 điểm trừ nhỏ và lời khuyên cho du khách khác.",
                                "instructions": "Sử dụng ít nhất 4 động từ quá khứ bất quy tắc, 1 từ nối tương phản (However / Unfortunately) và 1 câu khuyên dùng 'recommend + V-ing'.",
                                "structure": [
                                    "Thông tin chuyến đi (2 câu): Thời gian, địa điểm, cách di chuyển và nơi ở.",
                                    "Trải nghiệm & điểm cộng (3–4 câu): Các hoạt động đã làm (went sightseeing, ate, visited) và điểm hài lòng nhất.",
                                    "Điểm trừ nhỏ (1–2 câu): Unfortunately / The only small problem was...",
                                    "Kết & lời khuyên (2 câu): Overall, ... I recommend [V-ing]...",
                                ],
                                "key_language": [
                                    "Last [month/summer], I spent ... days in ...",
                                    "We flew / took a train / stayed at ...",
                                    "However, ... / Unfortunately, ...",
                                    "Overall, ... I recommend booking / visiting ...",
                                ],
                                "sample_answer": "Last December, I spent three days in Da Lat with my best friends. We took a sleeper bus from Ho Chi Minh City, and the trip took about six hours. We stayed at a cozy homestay near the pine forest, and the host was very welcoming. During the trip, we rented motorbikes, went sightseeing at Xuan Huong Lake, and ate delicious hot soy milk at the night market. Unfortunately, it rained on our second afternoon, so we stayed indoors and drank hot coffee. However, the cool weather and fresh air made the holiday truly relaxing. Overall, it was an unforgettable trip, and I recommend bringing a warm jacket when visiting Da Lat!",
                                "rubric": [
                                    "Đủ thông tin chuyến đi + điểm cộng + điểm trừ nhỏ + kết luận/lời khuyên.",
                                    "Chia chính xác quá khứ đơn (đặc biệt động từ bất quy tắc: spent, took, went, ate, made).",
                                    "Dùng đúng 'recommend + V-ing' (không viết 'recommend to bring').",
                                ],
                            },
                            "guided_practice": {
                                "title": "Cấu trúc 'recommend + V-ing'",
                                "steps": [
                                    "Sau 'recommend' là danh từ hoặc V-ing (KHÔNG dùng 'recommend to V').",
                                    "Ví dụ: 'I recommend visiting Hoi An.' / 'I recommend booking early.'",
                                ],
                                "worked_example": "✗ I recommend to try local food. -> ✓ I recommend trying local food.",
                            },
                            "independent_practice": {
                                "title": "Viết bài review du lịch của riêng bạn",
                                "task": "Nhập 8–10 câu đánh giá vào ô Luyện viết và rà soát theo 3 tiêu chí rubric.",
                                "self_check": ["Sau 'recommend' bạn đã dùng V-ing chưa?"],
                            },
                            "summary": [
                                "Review A2 hay luôn cân bằng: Trải nghiệm tốt + Góp ý thực tế ('Unfortunately / The only small problem') + Lời khuyên ('I recommend + V-ing').",
                                "Hoàn thành Chương 1 là bạn đã làm chủ trọn vẹn kể chuyện quá khứ ở CEFR A2.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp trọn vẹn Unit 1–2 (Chương 1 của English A2).",
                                "next": "Chương 2 (Unit 3–4) mở rộng sang Ẩm thực, Nấu ăn, Định lượng (Quantifiers) và So sánh khi mua sắm.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu đưa ra lời khuyên du lịch ĐÚNG ngữ pháp:",
                                [
                                    "I recommend booking your hotel early in summer.",
                                    "I recommend to book your hotel early in summer.",
                                    "I recommend book your hotel early in summer.",
                                    "I recommending booking your hotel early in summer.",
                                ],
                                "I recommend booking your hotel early in summer.",
                                "Sau động từ 'recommend' dùng trực tiếp V-ing ('recommend booking').",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp câu nhận phòng khách sạn lịch sự:",
                                ["I", "have", "a", "reservation", "under", "the", "name", "Lan."],
                                "Cụm chuẩn tại quầy lễ tân: 'I have a reservation under the name [Name].'",
                            ),
                            _fill(
                                "Điền 1 trạng từ tổng kết (7 chữ cái, bắt đầu bằng O): '____, we had a wonderful holiday in Phu Quoc.'",
                                ["Overall"],
                                "'Overall' (nhìn chung, tổng thể) dùng rất tự nhiên để mở câu kết luận của bài đánh giá.",
                                "Bắt đầu bằng chữ O",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "Tại sân bay, thông báo 'Flight VN214 is delayed by 45 minutes' có nghĩa là gì?",
                        ["Chuyến bay bị hoãn chậm 45 phút", "Chuyến bay bị hủy bỏ hoàn toàn", "Chuyến bay cất cánh sớm 45 phút", "Cửa ra máy bay đổi sang cổng 45"],
                        "Chuyến bay bị hoãn chậm 45 phút",
                        "'delayed' = bị hoãn/trễ giờ (khác với 'cancelled' = hủy chuyến).",
                        "vocabulary_practice",
                        15,
                    ),
                    _mcq(
                        "Chọn câu hỏi lịch sự đúng ngữ pháp tại khách sạn:",
                        ["Could I leave my luggage here until 3 p.m.?", "Could I to leave my luggages here?", "Did you have my luggage?", "Can I leaving my luggage here?"],
                        "Could I leave my luggage here until 3 p.m.?",
                        "'Could I + V nguyên mẫu' lịch sự; 'luggage' không đếm được nên không thêm -s.",
                        "grammar_practice",
                        15,
                    ),
                    _fill(
                        "Chia động từ bất quy tắc ở Past Simple: 'We ____ (spend) three days in Hue and ____ (eat) great food.' (2 từ cách nhau 1 dấu cách)",
                        ["spent ate"],
                        "spend -> spent; eat -> ate.",
                        "2 động từ quá khứ bất quy tắc, cách nhau 1 dấu cách",
                        15,
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "Chọn câu kết hợp Past Continuous và Past Simple ĐÚNG:",
                [
                    "While we were checking in at the hotel, our friend arrived from the airport.",
                    "While we checked in at the hotel, our friend was arriving from the airport.",
                    "When we were checking in, our friend arriving at the hotel.",
                    "We was checking in when our friend arrived.",
                ],
                "While we were checking in at the hotel, our friend arrived from the airport.",
                "Hành động đang làm thủ tục (dài) dùng Past Continuous ('were checking in'), sự kiện bạn đến (ngắn) dùng Past Simple ('arrived').",
                "grammar_practice",
                15,
            ),
            _mcq(
                "Chọn câu dùng tính từ -ed / -ing chính xác:",
                [
                    "The boat tour was exciting, and all the tourists felt excited.",
                    "The boat tour was excited, and all the tourists felt exciting.",
                    "The boat tour was exciting, and all the tourists felt exciting.",
                    "The boat tour was excited, and all the tourists felt excited.",
                ],
                "The boat tour was exciting, and all the tourists felt excited.",
                "Chuyến đi (sự việc) -> 'exciting'; du khách (cảm xúc người) -> 'excited'.",
                "vocabulary_practice",
                15,
            ),
            _fill(
                "Điền 1 động từ đúng: 'I strongly recommend ____ (visit) the ancient town in the evening.'",
                ["visiting"],
                "Sau 'recommend' dùng V-ing ('visiting').",
                "Dạng V-ing",
                15,
            ),
            _order(
                "Sắp xếp câu hỏi về chuyến đi quá khứ:",
                ["How", "was", "your", "trip", "to", "Phu", "Quoc?"],
                "Hỏi cảm nhận chung dùng 'How was + danh từ số ít?'.",
                15,
            ),
        ],
    },
    # =========================================================================
    # MODULE 2: FOOD, COOKING & SMART SHOPPING (UNITS 3–4)
    # =========================================================================
    {
        "title": "Chương 2: Ẩm thực, Nấu ăn & Mua sắm thông minh",
        "description": "Mở rộng chủ đề ẩm thực lên trình độ A2 (công thức nấu ăn, định lượng much/many/a few/a little) và mua sắm so sánh (Comparatives, Superlatives, too/enough).",
        "objectives": [
            "Đọc hiểu và viết hướng dẫn nấu ăn đơn giản dùng động từ bếp núc và từ chỉ định lượng (how much/many, a few, a little, a lot of).",
            "So sánh sản phẩm và dịch vụ bằng so sánh hơn (-er / more), so sánh nhất (-est / most) và too / enough.",
            "Xử lý tình huống thực tế ở nhà hàng (góp ý nhẹ nhàng) và cửa hàng (đổi trả hàng, so sánh giá – chất lượng).",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 3: FOOD, RESTAURANTS & COOKING
            # -----------------------------------------------------------------
            {
                "title": "Unit 3: Food, Restaurants & Cooking",
                "description": "Động từ nấu ăn, nguyên liệu, hương vị, từ chỉ định lượng (much/many/a few/a little) và đặt bàn/giao tiếp tại nhà hàng.",
                "lessons": [
                    {
                        "slug": "en-a2-u3-l1-cooking-ingredients-vocab",
                        "title": "Bài 3.1: Động từ nấu ăn, Nguyên liệu & Mô tả hương vị A2",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng động từ nấu ăn cơ bản (chop, boil, fry, mix, add, serve) và tính từ vị giác (salty, sour, crispy, healthy).",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt các phương pháp nấu ăn quen thuộc: boil (luộc), fry (chiên/xào), grill (nướng vỉ), steam (hấp), chop (thái nhỏ).",
                                "Miêu tả hương vị và kết cấu món ăn cụ thể hơn A1: crispy (giòn), sour (chua), salty (mặn), bland (nhạt), nutritious (bổ dưỡng).",
                            ],
                            "introduction": "Ở A1 bạn đã biết gọi tên món ăn và khen 'delicious'. Lên A2, bạn sẽ biết giải thích MÓN ĐÓ NẤU THẾ NÀO (fried, steamed, grilled) và VỊ RA SAO (crispy, sweet and sour) để giới thiệu ẩm thực Việt Nam cho bạn bè quốc tế!",
                            "vocabulary": [
                                {
                                    "word": "chop / slice",
                                    "reading": "/tʃɑːp/ — /slaɪs/",
                                    "pos": "verb",
                                    "meaning": "băm/thái nhỏ thành miếng / thái lát mỏng",
                                    "example": "First, wash the onions and chop them into small pieces.",
                                    "example_vi": "Đầu tiên, rửa sạch hành và thái nhỏ thành từng miếng.",
                                    "collocations": ["chop vegetables", "slice tomatoes", "cut in half"],
                                    "context": "Động từ mở đầu hầu hết mọi công thức nấu ăn.",
                                    "common_mistake": "Chỉ dùng duy nhất từ 'cut' cho mọi thao tác cắt thái.",
                                },
                                {
                                    "word": "boil / fry / steam",
                                    "reading": "/bɔɪl/ — /fraɪ/ — /stiːm/",
                                    "pos": "verb",
                                    "meaning": "đun sôi, luộc / chiên, rán, xào / hấp",
                                    "example": "I prefer steamed fish to fried food because it is healthier.",
                                    "example_vi": "Tôi thích cá hấp hơn đồ chiên rán vì nó lành mạnh hơn.",
                                    "collocations": ["boiled eggs", "fried spring rolls", "steamed rice", "stir-fry"],
                                    "context": "Thêm -ed tạo tính từ mô tả món ăn: boiled, fried, steamed, grilled.",
                                    "common_mistake": "Quên chuyển y -> ied ở 'fried' (✗ fryed -> ✓ fried).",
                                },
                                {
                                    "word": "ingredient / recipe",
                                    "reading": "/ɪnˈɡriː.di.ənt/ — /ˈres.ə.pi/",
                                    "pos": "noun",
                                    "meaning": "nguyên liệu nấu ăn / công thức nấu ăn",
                                    "example": "This pancake recipe only needs four simple ingredients.",
                                    "example_vi": "Công thức bánh kếp này chỉ cần bốn nguyên liệu đơn giản.",
                                    "collocations": ["fresh ingredients", "follow a recipe", "a family recipe"],
                                    "context": "Đừng nhầm phát âm 'recipe' (/ˈres.ə.pi/ — 3 âm tiết) với 'receipt' (/rɪˈsiːt/ — hóa đơn)!",
                                    "common_mistake": "Nhầm 'recipe' (công thức nấu ăn) với 'receipt' (hóa đơn mua hàng).",
                                    "confusable_with": "recipe (công thức nấu ăn) vs. receipt (hóa đơn).",
                                },
                                {
                                    "word": "crispy / tender",
                                    "reading": "/ˈkrɪs.pi/ — /ˈten.dɚ/",
                                    "pos": "adjective",
                                    "meaning": "giòn rụm / mềm mọng (thịt)",
                                    "example": "Vietnamese spring rolls are golden and crispy on the outside.",
                                    "example_vi": "Nem rán Việt Nam vàng ươm và giòn rụm bên ngoài.",
                                    "collocations": ["crispy skin", "tender beef", "sweet and sour"],
                                    "context": "Từ khóa giúp miêu tả món ăn hấp dẫn như người bản xứ.",
                                    "common_mistake": "Dùng 'soft' cho thịt mềm ngon (tự nhiên hơn nhiều là 'tender').",
                                },
                                {
                                    "word": "allergy / allergic to",
                                    "reading": "/ˈæl.ɚ.dʒi/ — /əˈlɝː.dʒɪk tuː/",
                                    "pos": "noun / adjective",
                                    "meaning": "dị ứng / bị dị ứng với",
                                    "example": "I'm allergic to peanuts, so please check the ingredients.",
                                    "example_vi": "Tôi bị dị ứng với đậu phộng, nên làm ơn kiểm tra giúp nguyên liệu.",
                                    "collocations": ["food allergy", "be allergic to seafood/peanuts"],
                                    "context": "Câu cực kỳ cần thiết khi đi ăn nhà hàng nước ngoài.",
                                    "common_mistake": "Dùng sai giới từ 'allergic with' -> ✓ 'allergic to'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Giới thiệu 1 món ăn Việt bằng công thức A2",
                                "steps": [
                                    "Tên món + phương pháp nấu: 'Nem ran is fried spring rolls.'",
                                    "Nguyên liệu chính: 'The main ingredients are pork, vegetables, and rice paper.'",
                                    "Hương vị: 'It is crispy and delicious with sweet and sour fish sauce.'",
                                ],
                                "worked_example": "Bun cha is grilled pork served with fresh herbs, rice noodles, and sweet and sour sauce.",
                            },
                            "independent_practice": {
                                "title": "Mô tả 1 món ăn Việt Nam bạn thích trong 3 câu",
                                "task": "Nói to tên món, cách chế biến (boiled/fried/grilled/steamed) và 2 tính từ hương vị.",
                                "self_check": ["Bạn đã phát âm đúng 'recipe' (3 âm tiết) khác với 'receipt' chưa?"],
                            },
                            "summary": [
                                "Phân biệt chắc chắn: recipe (/ˈres.ə.pi/ = công thức nấu ăn) vs. receipt (/rɪˈsiːt/ = hóa đơn).",
                                "Phương pháp nấu -> tính từ: boiled, fried, grilled, steamed; dị ứng: 'be allergic to'.",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp chủ đề Food A1 (Unit 6) từ gọi tên món lên miêu tả cách nấu, nguyên liệu và hương vị.",
                                "next": "Bài 3.2 học Quantifiers (How much/many, a few, a little, a lot of) để đo lường nguyên liệu chính xác.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn từ đúng cho nghĩa 'công thức nấu ăn': 'Could you share your grandmother's pho ____ with me?'",
                                ["recipe", "receipt", "reservation", "ingredient"],
                                "recipe",
                                "'recipe' = công thức nấu ăn (đừng nhầm với 'receipt' = hóa đơn mua hàng).",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "Điền 1 giới từ phù hợp: 'My friend is allergic ____ seafood.'",
                                ["to"],
                                "Cụm tính từ cố định: 'be allergic to + thực phẩm/chất gây dị ứng'.",
                                "Giới từ 2 chữ cái",
                            ),
                            _match(
                                "Nối phương pháp nấu với mô tả phù hợp:",
                                {
                                    "boil": "nấu chín trong nước sôi",
                                    "fry": "chiên hoặc rán với dầu",
                                    "steam": "làm chín bằng hơi nước",
                                    "chop": "thái nhỏ nguyên liệu",
                                },
                                "Đây là 4 động từ nền tảng xuất hiện trong hầu hết mọi công thức nấu ăn.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u3-l2-quantifiers-much-many-few-little",
                        "title": "Bài 3.2: Từ chỉ định lượng (How much/many, a few, a little, a lot of)",
                        "skill_focus": "grammar",
                        "objective": "Chọn chính xác How much vs. How many, a few vs. a little, much/many/a lot of cho danh từ đếm được và không đếm được.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt cặp định lượng theo danh từ đếm được số nhiều (How many, a few, many) và không đếm được (How much, a little, much).",
                                "Dùng 'a lot of / lots of' linh hoạt cho cả hai loại danh từ trong câu khẳng định.",
                            ],
                            "introduction": "Khi nấu ăn hay mua thực phẩm, bạn luôn cần hỏi 'Cần bao nhiêu trứng?' (How many eggs?) và 'Cần bao nhiêu đường?' (How much sugar?), cũng như phân biệt 'một vài quả cà chua' (a few tomatoes) với 'một chút muối' (a little salt).",
                            "grammar": [
                                {
                                    "title": "Quantifiers: How much/many, a little/a few, much/many/a lot of",
                                    "explanation": "Nhóm ĐẾM ĐƯỢC số nhiều (eggs, tomatoes, apples): How many, a few (một vài), many. Nhóm KHÔNG ĐẾM ĐƯỢC (sugar, salt, milk, oil, rice): How much, a little (một chút), much. Riêng 'a lot of' dùng được cho CẢ HAI nhóm trong câu khẳng định.",
                                    "formula": "Countable (plural): How many / a few / many / a lot of  |  Uncountable: How much / a little / much / a lot of",
                                    "usage": "Trong văn nói khẳng định, người bản xứ ưu tiên 'a lot of' thay vì 'much' ('We need a lot of water', tự nhiên hơn 'We need much water'). 'much/many' rất phổ biến trong câu hỏi và phủ định.",
                                    "conditions": "'a few / a little' mang nghĩa tích cực (một ít, đủ dùng) khác với 'few / little' không có 'a' (rất ít, gần như không đủ).",
                                    "affirmative": ["Add a little salt and a few chopped onions.", "We eat a lot of fresh vegetables.", "There is a lot of milk in the fridge."],
                                    "negative": ["I don't drink much soda.", "We don't have many eggs left."],
                                    "question": ["How many tomatoes do we need?", "How much oil should I add to the pan?"],
                                    "examples": [
                                        "Could I have a little more fish sauce, please?",
                                        "How much time do we need to boil the soup?",
                                    ],
                                    "common_mistakes": [
                                        "✗ How many sugar do you want? -> ✓ How much sugar do you want? ('sugar' không đếm được)",
                                        "✗ Add a few salt. -> ✓ Add a little salt. ('salt' không đếm được dùng a little)",
                                        "✗ I have much friends. -> ✓ I have a lot of friends. (Khẳng định đếm được ưu tiên 'a lot of')",
                                    ],
                                    "comparison": "a few + N đếm được số nhiều (a few carrots, a few minutes) vs. a little + N không đếm được (a little butter, a little time).",
                                }
                            ],
                            "guided_practice": {
                                "title": "Bảng quyết định nhanh Quantifiers trong 3 giây",
                                "steps": [
                                    "Bước 1: Nhìn danh từ phía sau — có đếm 1, 2, 3 được không?",
                                    "Đếm được (số nhiều) -> How many / a few / many / a lot of.",
                                    "Không đếm được -> How much / a little / much / a lot of.",
                                ],
                                "worked_example": "eggs (đếm được) -> a few eggs | salt (không đếm được) -> a little salt.",
                            },
                            "independent_practice": {
                                "title": "Viết danh sách mua nguyên liệu cho 1 món đơn giản",
                                "task": "Viết 3 câu dùng 'a few', 'a little' và 'a lot of' cho món trứng chiên hoặc salad trái cây.",
                                "self_check": ["Danh từ sau 'a few' đã để ở dạng số nhiều chưa?"],
                            },
                            "summary": [
                                "Đếm được số nhiều: How many / a few / many | Không đếm được: How much / a little / much.",
                                "'a lot of' dùng an toàn và tự nhiên cho cả 2 nhóm trong câu khẳng định.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp động từ nấu ăn & nguyên liệu (3.1) với định lượng chính xác.",
                                "next": "Bài 3.3 đọc một công thức nấu ăn thực tế chứa đầy đủ động từ bếp và định lượng.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn cặp định lượng ĐÚNG: 'Add ____ salt and ____ sliced tomatoes to the pan.'",
                                ["a little / a few", "a few / a little", "many / much", "a little / much"],
                                "a little / a few",
                                "'salt' không đếm được đi với 'a little'; 'sliced tomatoes' đếm được số nhiều đi với 'a few'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "Điền 'much' hoặc 'many': 'How ____ eggs and how ____ milk do we need for the pancakes?' (2 từ cách nhau 1 dấu cách)",
                                ["many much"],
                                "'eggs' đếm được số nhiều -> many; 'milk' không đếm được -> much.",
                                "2 lượng từ (much/many), cách nhau 1 dấu cách",
                            ),
                            _mcq(
                                "Câu nào tự nhiên và ĐÚNG ngữ pháp nhất?",
                                [
                                    "We don't eat much fast food, and we eat a lot of vegetables.",
                                    "We don't eat many fast food, and we eat much vegetables.",
                                    "We don't eat a few fast food, and we eat a little vegetables.",
                                    "We eat much fast foods every week.",
                                ],
                                "We don't eat much fast food, and we eat a lot of vegetables.",
                                "'fast food' không đếm được dùng 'much' trong phủ định; 'a lot of vegetables' tự nhiên trong khẳng định.",
                                "grammar_practice",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u3-l3-reading-recipe-article",
                        "title": "Bài 3.3: Đọc hiểu — Công thức làm món Trứng chiên rau củ 10 phút",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu một công thức nấu ăn hoàn chỉnh (thời gian, khẩu phần, nguyên liệu, các bước thực hiện).",
                        "estimated_minutes": 15,
                        "content": {
                            "learning_objectives": [
                                "Hiểu cấu trúc văn bản hướng dẫn (Ingredients -> Preparation steps -> Serving tip).",
                                "Xác định chính xác thứ tự thao tác và định lượng nguyên liệu trong công thức.",
                            ],
                            "introduction": "Đọc hiểu công thức nấu ăn tiếng Anh không chỉ giúp bạn mở rộng vốn từ thực tế mà còn rèn kỹ năng đọc câu mệnh lệnh (Imperatives) và định lượng (Quantifiers) cực tốt.",
                            "reading": {
                                "objective": "Xác định lượng nguyên liệu, thời gian nấu và thứ tự các bước trong công thức.",
                                "context": "Trang công thức nấu ăn nhanh cho sinh viên và người bận rộn.",
                                "passage": "Quick 10-Minute Veggie Omelette (Serves 2). Ingredients: 4 fresh eggs, a few cherry tomatoes, a little chopped green onion, 2 tablespoons of milk, a little salt and black pepper, and 1 tablespoon of cooking oil. Instructions: First, wash the tomatoes and cut them in half. Second, crack the eggs into a bowl, add the milk, salt, and pepper, and mix everything well with a fork. Third, heat a little oil in a frying pan over medium heat. Pour the egg mixture into the pan and add the tomatoes and green onions on top. Cook for about three minutes until the bottom is golden, then fold the omelette in half and cook for one more minute. Serve warm with crispy toast!",
                                "vocabulary_highlights": [
                                    "serves 2 — khẩu phần cho 2 người",
                                    "tablespoon (/ˈteɪ.bəl.spuːn/) — thìa canh",
                                    "medium heat — lửa vừa",
                                    "fold (/foʊld/) — gập đôi lại",
                                ],
                                "translation_hint": "Món trứng chiên rau củ 10 phút (2 người ăn): 4 trứng, vài quả cà chua bi, chút hành lá, 2 thìa canh sữa, chút muối tiêu, 1 thìa dầu. Cắt đôi cà chua, đánh đều trứng với sữa/muối/tiêu, đun nóng dầu lửa vừa, đổ trứng và rắc cà chua hành lá lên trên, chiên 3 phút cho vàng đáy rồi gập đôi chiên thêm 1 phút. Dùng nóng với bánh mì nướng giòn.",
                            },
                            "guided_practice": {
                                "title": "Đọc công thức theo 4 bước trình tự",
                                "steps": [
                                    "Chú ý từ nối trình tự: First -> Second -> Third -> then.",
                                    "Ghi chú con số: Serves 2 (2 người), 3 minutes + 1 more minute = 4 phút chiên.",
                                ],
                                "worked_example": "Nếu nấu cho 4 người (gấp đôi khẩu phần), cần bao nhiêu trứng? -> 8 eggs.",
                            },
                            "independent_practice": {
                                "title": "Tóm tắt 4 động từ chính của công thức",
                                "task": "Nêu lại 4 hành động cốt lõi theo đúng thứ tự: cut -> crack & mix -> heat & pour -> cook & fold.",
                                "self_check": ["Bạn đã hiểu 'medium heat' và 'fold in half' chưa?"],
                            },
                            "summary": [
                                "Công thức nấu ăn dùng câu mệnh lệnh ngắn (Wash, Crack, Mix, Heat, Pour, Serve) + Quantifiers.",
                                "Đơn vị bếp thông dụng: teaspoon (thìa cà phê), tablespoon (thìa canh), cup (cốc đong).",
                            ],
                            "knowledge_connection": {
                                "previous": "Áp dụng động từ nấu ăn (3.1) và Quantifiers (3.2) vào văn bản thực tế.",
                                "next": "Bài 3.4 luyện nghe – nói đặt bàn nhà hàng và xử lý sự cố nhỏ về món ăn.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Công thức này dành cho bao nhiêu người ăn và cần bao nhiêu trứng?",
                                ["2 người ăn, 4 quả trứng", "4 người ăn, 2 quả trứng", "2 người ăn, 2 quả trứng", "1 người ăn, 4 quả trứng"],
                                "2 người ăn, 4 quả trứng",
                                "Tiêu đề ghi 'Serves 2' và nguyên liệu ghi '4 fresh eggs'.",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "Sau khi đổ hỗn hợp trứng vào chảo và thêm cà chua, cần chiên mặt đáy trong bao lâu trước khi gập đôi?",
                                ["Khoảng 3 phút", "Khoảng 10 phút", "Khoảng 1 phút", "Khoảng 5 phút"],
                                "Khoảng 3 phút",
                                "Hướng dẫn ghi: 'Cook for about three minutes until the bottom is golden, then fold the omelette in half.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Bạn cần trộn sữa, muối và tiêu cùng với trứng trước khi đổ vào chảo.",
                                True,
                                "Đúng. Bước 2: 'crack the eggs into a bowl, add the milk, salt, and pepper, and mix everything well.'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u3-l4-listening-speaking-restaurant-service",
                        "title": "Bài 3.4: Nghe & Nói — Đặt bàn, gọi món & góp ý lịch sự tại nhà hàng",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu hội thoại tại nhà hàng (hỏi món đặc sản, dị ứng thực phẩm, thanh toán hóa đơn) và giao tiếp lịch sự.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Hỏi gợi ý món ngon ('What do you recommend?') và báo dị ứng thực phẩm rõ ràng.",
                                "Yêu cầu hóa đơn ('Could we have the bill/check, please?') và góp ý nhẹ nhàng nếu có nhầm lẫn.",
                            ],
                            "introduction": "Khác với quán cà phê A1 chỉ gọi 1 ly nước, ở nhà hàng A2 bạn sẽ hỏi nhân viên gợi ý món, báo dị ứng thực phẩm, gọi thêm đồ và xin hóa đơn thanh toán.",
                            "listening": {
                                "objective": "Nghe chính xác món khách gọi, lưu ý dị ứng và yêu cầu thêm của khách.",
                                "audio_status": "tts_only",
                                "audio_note": AUDIO_NOTE,
                                "audio_text": "Good evening! Are you ready to order? Almost — what do you recommend for a main course? Our grilled salmon with steamed vegetables is very popular tonight. That sounds delicious! Does it have any peanuts or butter? I'm allergic to peanuts. No peanuts at all, and we can cook it with a little olive oil instead of butter. Perfect! I'll have the grilled salmon and a glass of sparkling water, please. Wonderful. Would you like a starter? Just a small green salad, please. Thank you!",
                                "script": [
                                    "Waiter: Good evening! Are you ready to order?",
                                    "Guest: Almost — what do you recommend for a main course?",
                                    "Waiter: Our grilled salmon with steamed vegetables is very popular tonight.",
                                    "Guest: That sounds delicious! Does it have any peanuts or butter? I'm allergic to peanuts.",
                                    "Waiter: No peanuts at all, and we can cook it with a little olive oil instead of butter.",
                                    "Guest: Perfect! I'll have the grilled salmon and a glass of sparkling water, please.",
                                    "Waiter: Wonderful. Would you like a starter?",
                                    "Guest: Just a small green salad, please. Thank you!",
                                ],
                                "key_phrases": [
                                    "Are you ready to order? — Quý khách đã sẵn sàng gọi món chưa?",
                                    "main course / starter / dessert — món chính / khai vị / tráng miệng",
                                    "instead of — thay vì",
                                    "I'll have... — Tôi sẽ gọi món...",
                                ],
                                "speaker_notes": "Chú ý cụm gọi món rất tự nhiên tại nhà hàng: 'I'll have the grilled salmon, please.'",
                            },
                            "speaking": {
                                "topic": "Gọi món ăn hoàn chỉnh (khai vị – món chính – đồ uống) tại nhà hàng",
                                "situation": "Bạn đi ăn tối tại một nhà hàng quốc tế, hỏi gợi ý món và nêu 1 yêu cầu ăn uống riêng.",
                                "objective": "Hoàn thành hội thoại gọi món nhà hàng 5–6 lượt tự nhiên, lịch sự.",
                                "useful_expressions": [
                                    "What do you recommend for a main course?",
                                    "Does this dish have any [peanuts / seafood / dairy]?",
                                    "I'll have the [dish], please.",
                                    "Excuse me, could we have the bill, please?",
                                ],
                                "sample_dialogue": [
                                    "Waiter: Are you ready to order?",
                                    "You: Yes! What do you recommend? I don't eat spicy food.",
                                    "Waiter: Our steamed chicken with rice is mild and delicious.",
                                    "You: Great, I'll have that and a glass of water, please.",
                                ],
                                "guided_task": "Đọc theo vai Guest trong hội thoại mẫu nhưng thay 'allergic to peanuts' bằng 'don't eat spicy food'.",
                                "independent_task": "Xử lý tình huống: món súp mang ra bị nguội. Nói 1 câu góp ý lịch sự: 'Excuse me, I'm sorry to bother you, but my soup is a bit cold. Could you warm it up, please?'",
                                "prompts": [
                                    "Ask the waiter for a recommendation.",
                                    "Check about an ingredient or food preference.",
                                    "Order a starter, main course, and drink politely.",
                                ],
                                "evaluation_criteria": [
                                    "Dùng được 'What do you recommend?', 'I'll have...', 'Could we have the bill?'.",
                                    "Biết dùng 'instead of' hoặc nêu rõ dị ứng/khẩu vị.",
                                ],
                                "tips": "Khi góp ý tại nhà hàng, mở đầu nhẹ bằng 'Excuse me, I'm sorry to bother you, but...' luôn nhận được hỗ trợ tốt nhất.",
                            },
                            "guided_practice": {
                                "title": "3 phần của bữa ăn nhà hàng phương Tây",
                                "steps": [
                                    "1. Starter / Appetizer (món khai vị: salad, soup).",
                                    "2. Main course (món chính: grilled salmon, beef steak, pasta).",
                                    "3. Dessert (món tráng miệng: fresh fruit, ice cream).",
                                ],
                                "worked_example": "For a starter, I'll have the tomato soup, and for the main course, I'll have the grilled fish.",
                            },
                            "independent_practice": {
                                "title": "Thực hành gọi 1 bữa tối hoàn chỉnh",
                                "task": "Nói thành tiếng đơn gọi gồm 1 starter + 1 main course + 1 drink dùng 'I'll have...'.",
                                "self_check": ["Bạn đã phát âm chuẩn 'dessert' (/dɪˈzɝːt/ — nhấn âm 2) khác với 'desert' (sa mạc — nhấn âm 1) chưa?"],
                            },
                            "summary": [
                                "Hỏi gợi ý: 'What do you recommend?' | Gọi món: 'I'll have..., please.' | Tính tiền: 'Could we have the bill/check, please?'",
                                "'instead of' = thay vì ('olive oil instead of butter').",
                            ],
                            "knowledge_connection": {
                                "previous": "Đưa vốn từ nấu ăn & nguyên liệu (3.1–3.3) vào đối thoại nhà hàng lịch sự.",
                                "next": "Bài 3.5 viết công thức một món ăn đơn giản của riêng bạn.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Khách hàng bị dị ứng với thực phẩm nào?",
                                ["Đậu phộng (peanuts)", "Cá hồi (salmon)", "Rau củ hấp (steamed vegetables)", "Dầu ô liu (olive oil)"],
                                "Đậu phộng (peanuts)",
                                "Khách nói rõ: 'I'm allergic to peanuts.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "Nhà bếp sẽ dùng nguyên liệu nào THAY CHO bơ (butter) khi chế biến cá hồi?",
                                ["Một chút dầu ô liu", "Một chút nước mắm", "Một ít sữa tươi", "Một ít nước tương"],
                                "Một chút dầu ô liu",
                                "Phục vụ trả lời: 'we can cook it with a little olive oil instead of butter.'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Vị khách gọi món khai vị (starter) là một phần salad rau xanh nhỏ.",
                                True,
                                "Đúng. Khi được hỏi 'Would you like a starter?', khách trả lời: 'Just a small green salad, please.'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u3-l5-writing-simple-recipe",
                        "title": "Bài 3.5: Viết & Ôn tập Unit 3 — Viết công thức món ăn đơn giản",
                        "skill_focus": "writing",
                        "objective": "Viết công thức 1 món ăn hoặc đồ uống quen thuộc gồm danh sách nguyên liệu (Quantifiers) và 4–5 bước chế biến (Imperatives).",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Viết văn bản hướng dẫn mạch lạc gồm 2 phần: Ingredients (dùng a few/a little/đơn vị) và Steps (First, Next, Then, Finally).",
                                "Tổng hợp từ vựng nấu ăn và định lượng của toàn bộ Unit 3.",
                            ],
                            "introduction": "Chia sẻ công thức một món ăn Việt Nam đơn giản (trứng rán, gỏi cuốn, cơm chiên hay trà chanh) bằng tiếng Anh là cách tuyệt vời để thực hành viết hướng dẫn rõ ràng ở trình độ A2.",
                            "writing": {
                                "objective": "Viết công thức ngắn cho 1 món ăn/đồ uống dễ làm gồm mục Ingredients và 4–5 bước thực hiện.",
                                "prompt": "Viết công thức bằng tiếng Anh cho một món ăn đơn giản bạn biết làm (ví dụ: trứng chiên, bánh mì kẹp, cơm chiên trứng hoặc trà chanh mật ong).",
                                "instructions": "Gồm đủ: Tên món & khẩu phần, mục Ingredients (dùng ít nhất 'a little' và 'a few' hoặc đơn vị đong), và 4 bước hướng dẫn dùng từ nối (First, Second/Next, Then, Finally).",
                                "structure": [
                                    "Tiêu đề: [Dish Name] (Serves ...)",
                                    "Nguyên liệu: Ingredients: ... (dùng a few / a little / số lượng cụ thể).",
                                    "Các bước: First, ... Next, ... Then, ... Finally, serve ...",
                                ],
                                "key_language": [
                                    "wash, chop, mix, heat, fry, boil, add, serve",
                                    "a little salt / a few slices of ...",
                                    "First, ... Next, ... Then, ... Finally, ...",
                                ],
                                "sample_answer": "Simple Egg Fried Rice (Serves 2). Ingredients: 2 bowls of cooked rice, 2 fresh eggs, a few chopped green onions, a little garlic, 1 tablespoon of cooking oil, and a little soy sauce. Instructions: First, chop the garlic and green onions into small pieces. Next, heat the oil in a pan over medium heat and fry the garlic for thirty seconds. Then, crack the eggs into the pan, stir quickly, and add the cooked rice. Mix everything well and add a little soy sauce for flavor. Finally, add the green onions, cook for one more minute, and serve warm!",
                                "rubric": [
                                    "Có đủ 2 phần Nguyên liệu và Các bước theo trình tự hợp lý.",
                                    "Dùng đúng Quantifiers (a few + đếm được số nhiều, a little + không đếm được).",
                                    "Các bước dùng câu mệnh lệnh rõ ràng và ít nhất 3 động từ nấu ăn.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra nhanh lỗi thường gặp khi viết công thức",
                                "steps": [
                                    "Không cần chủ ngữ 'You' ở đầu các bước: viết 'Heat the oil' gọn hơn 'You heat the oil'.",
                                    "Kiểm tra danh từ sau 'a little' (không đếm được: salt, oil, sugar) vs. 'a few' (số nhiều: eggs, slices).",
                                ],
                                "worked_example": "First, chop a few carrots and add a little salt.",
                            },
                            "independent_practice": {
                                "title": "Viết công thức món tủ của bạn",
                                "task": "Nhập công thức của bạn vào ô Luyện viết và tự kiểm tra bằng rubric.",
                                "self_check": ["Người đọc có thể làm theo các bước của bạn từ đầu đến cuối mà không bị thiếu bước nào không?"],
                            },
                            "summary": [
                                "Văn bản hướng dẫn A2 = Nguyên liệu (Quantifiers) + Các bước mệnh lệnh có từ nối trình tự.",
                                "Ghi nhớ: a few + đếm được số nhiều | a little + không đếm được.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp trọn vẹn Unit 3 (Ẩm thực, Nấu ăn & Định lượng).",
                                "next": "Unit 4 bước sang Mua sắm & So sánh sản phẩm (Comparatives, Superlatives, too/enough).",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu viết hướng dẫn nấu ăn ĐÚNG ngữ pháp và tự nhiên nhất:",
                                [
                                    "Next, heat a little oil in the pan and add a few chopped onions.",
                                    "Next, you heating a few oil in the pan and adding a little onions.",
                                    "Next, heat many oil and add much onions.",
                                    "Next, to heat a little oil and add a few onion.",
                                ],
                                "Next, heat a little oil in the pan and add a few chopped onions.",
                                "Câu mệnh lệnh dùng V nguyên mẫu ('heat', 'add'); 'oil' không đếm được -> 'a little'; 'onions' số nhiều -> 'a few'.",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp thành câu xin thanh toán lịch sự ở nhà hàng:",
                                ["Could", "we", "have", "the", "bill,", "please?"],
                                "Cấu trúc yêu cầu lịch sự A2: Could we have the bill/check, please?",
                            ),
                            _fill(
                                "Điền 2 từ có nghĩa là 'thay vì': 'Use olive oil ____ ____ butter to make the dish healthier.'",
                                ["instead of"],
                                "'instead of + N/V-ing' = thay vì.",
                                "2 từ, bắt đầu bằng i",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "Chọn câu đúng về định lượng:",
                        [
                            "How much rice and how many eggs do we need?",
                            "How many rice and how much eggs do we need?",
                            "How much rice and how much eggs do we need?",
                            "How many rices and how many eggs do we need?",
                        ],
                        "How much rice and how many eggs do we need?",
                        "'rice' không đếm được -> How much; 'eggs' đếm được số nhiều -> How many.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "Trong câu 'This recipe calls for a little ginger', từ 'recipe' nghĩa là gì?",
                        ["Công thức nấu ăn", "Hóa đơn tính tiền", "Thực đơn nhà hàng", "Khẩu phần ăn"],
                        "Công thức nấu ăn",
                        "'recipe' = công thức nấu ăn; không nhầm với 'receipt' (hóa đơn).",
                        "vocabulary_practice",
                        15,
                    ),
                    _fill(
                        "Điền 'a few' hoặc 'a little': 'Add ____ fresh herbs on top before serving.'",
                        ["a few"],
                        "'herbs' ở dạng đếm được số nhiều nên dùng 'a few'.",
                        "a few hoặc a little",
                        15,
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 4: SHOPPING, COMPARISONS & CONSUMER LIFE
            # -----------------------------------------------------------------
            {
                "title": "Unit 4: Shopping, Comparisons & Consumer Life",
                "description": "So sánh sản phẩm và dịch vụ bằng Comparatives, Superlatives, too / enough, mua sắm trực tuyến và đổi trả hàng.",
                "lessons": [
                    {
                        "slug": "en-a2-u4-l1-consumer-shopping-vocab",
                        "title": "Bài 4.1: Mua sắm trực tuyến, Chất lượng & Đổi trả hàng",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng từ vựng tiêu dùng A2 (affordable, quality, delivery, refund, return, customer review, bargain).",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt từ vựng mua sắm hiện đại: affordable (giá phải chăng), bargain (món hời), refund (hoàn tiền), exchange (đổi sản phẩm).",
                                "Đọc hiểu thuật ngữ mua sắm online: free delivery, out of stock, in stock, warranty.",
                            ],
                            "introduction": "Ở A1 bạn đã biết mua một chiếc áo và hỏi giá. Lên A2, bạn học cách cân nhắc chất lượng, so sánh giá trị, mua hàng online và yêu cầu đổi trả/hoàn tiền khi hàng bị lỗi.",
                            "vocabulary": [
                                {
                                    "word": "affordable / bargain",
                                    "reading": "/əˈfɔːr.də.bəl/ — /ˈbɑːr.ɡən/",
                                    "pos": "adjective / noun",
                                    "meaning": "giá cả phải chăng (vừa túi tiền) / món hời (giá rất tốt)",
                                    "example": "This laptop is affordable, and at $400 it was a real bargain!",
                                    "example_vi": "Chiếc laptop này giá phải chăng, và ở mức 400 đô thì đúng là món hời!",
                                    "collocations": ["affordable price", "a great bargain", "good value for money"],
                                    "context": "'affordable' lịch sự và tích cực hơn 'cheap' (đôi khi 'cheap' mang hàm ý rẻ tiền/chất lượng kém).",
                                    "common_mistake": "Dùng 'cheap' để khen sản phẩm chất lượng tốt (nên dùng 'affordable' hoặc 'good value').",
                                    "confusable_with": "affordable (hợp túi tiền) vs. cheap (rẻ, đôi khi hàm ý kém chất lượng).",
                                },
                                {
                                    "word": "quality",
                                    "reading": "/ˈkwɑː.lə.ti/",
                                    "pos": "noun",
                                    "meaning": "chất lượng",
                                    "example": "The jacket is more expensive, but the quality is much better.",
                                    "example_vi": "Chiếc áo khoác đó đắt hơn, nhưng chất lượng tốt hơn nhiều.",
                                    "collocations": ["high quality", "poor quality", "good quality"],
                                    "context": "Cặp đôi kinh điển khi so sánh sản phẩm: price (giá) và quality (chất lượng).",
                                    "common_mistake": "Nhầm 'quality' (chất lượng) với 'quantity' (số lượng).",
                                    "confusable_with": "quality (chất lượng) vs. quantity (số lượng).",
                                },
                                {
                                    "word": "refund / return",
                                    "reading": "/ˈriː.fʌnd/ — /rɪˈtɝːn/",
                                    "pos": "noun / verb",
                                    "meaning": "tiền hoàn lại / trả lại hàng",
                                    "example": "The headphones didn't work, so I returned them and asked for a full refund.",
                                    "example_vi": "Tai nghe bị lỗi nên tôi đã trả lại và yêu cầu hoàn tiền đầy đủ.",
                                    "collocations": ["get a full refund", "return an item", "return policy"],
                                    "context": "'exchange' = đổi sang sản phẩm/cỡ khác; 'refund' = lấy lại tiền.",
                                    "common_mistake": "Nhầm 'refund' (hoàn tiền) với 'exchange' (đổi hàng).",
                                },
                                {
                                    "word": "in stock / out of stock",
                                    "reading": "/ɪn stɑːk/ — /aʊt əv stɑːk/",
                                    "pos": "phrase",
                                    "meaning": "còn hàng / hết hàng",
                                    "example": "Sorry, the black backpack is out of stock, but the grey one is in stock.",
                                    "example_vi": "Xin lỗi, ba lô màu đen đã hết hàng, nhưng màu xám vẫn còn.",
                                    "collocations": ["back in stock", "currently out of stock"],
                                    "context": "Xuất hiện trên mọi trang thương mại điện tử và cửa hàng bán lẻ.",
                                    "common_mistake": "Nói 'no stock' thay vì cụm chuẩn 'out of stock'.",
                                },
                                {
                                    "word": "delivery",
                                    "reading": "/dɪˈlɪv.ɚ.i/",
                                    "pos": "noun",
                                    "meaning": "việc giao hàng",
                                    "example": "Online stores often offer free delivery for orders over $30.",
                                    "example_vi": "Các cửa hàng trực tuyến thường miễn phí giao hàng cho đơn trên 30 đô.",
                                    "collocations": ["free delivery", "fast delivery", "delivery fee"],
                                    "context": "Động từ tương ứng là 'deliver' (giao hàng).",
                                    "common_mistake": "Nhầm danh từ 'delivery' với động từ 'deliver'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân biệt cặp từ tiêu dùng dễ nhầm",
                                "steps": [
                                    "quality (chất lượng) ≠ quantity (số lượng).",
                                    "refund (hoàn tiền) ≠ exchange (đổi món khác).",
                                    "in stock (còn hàng) ≠ out of stock (hết hàng).",
                                ],
                                "worked_example": "If the shirt is the wrong size -> exchange it. If it is broken and you don't want another -> ask for a refund.",
                            },
                            "independent_practice": {
                                "title": "Nói 2 tiêu chí mua hàng của bạn",
                                "task": "Nói to 2 câu giải thích bạn ưu tiên điều gì khi mua online: free delivery, customer reviews, high quality hay affordable price.",
                                "self_check": ["Bạn đã phát âm rõ 'quality' khác với 'quantity' chưa?"],
                            },
                            "summary": [
                                "Từ vựng tiêu dùng A2: affordable, high quality, free delivery, in/out of stock, return & full refund.",
                                "Luôn phân biệt quality/quantity và refund/exchange.",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp từ mua sắm cơ bản A1 (Unit 9) lên tư duy tiêu dùng & thương mại điện tử A2.",
                                "next": "Bài 4.2 học So sánh hơn, So sánh nhất và cấu trúc too / enough để chọn mua sản phẩm.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Sản phẩm bạn mua bị hỏng và bạn muốn lấy lại tiền thay vì đổi món khác. Bạn nên yêu cầu gì?",
                                ["a full refund", "a free delivery", "a quantity", "an out of stock"],
                                "a full refund",
                                "'refund' là hoàn lại tiền; 'exchange' mới là đổi sang món khác.",
                                "vocabulary_practice",
                            ),
                            _mcq(
                                "Cụm từ chuẩn nghĩa 'hết hàng' trong tiếng Anh là gì?",
                                ["out of stock", "no have stock", "off stock", "empty stock"],
                                "out of stock",
                                "Cặp cụm cố định là 'in stock' (còn hàng) và 'out of stock' (hết hàng).",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "Điền 'quality' hoặc 'quantity': 'I prefer buying fewer clothes of higher ____.'",
                                ["quality"],
                                "Mua ít quần áo hơn nhưng 'chất lượng' cao hơn -> 'quality'.",
                                "quality hoặc quantity",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u4-l2-comparatives-superlatives-too-enough",
                        "title": "Bài 4.2: So sánh hơn, So sánh nhất & Cấu trúc Too / Enough",
                        "skill_focus": "grammar",
                        "objective": "Sử dụng thành thạo Comparatives (-er / more ... than), Superlatives (the -est / the most), dạng bất quy tắc (better/best) và too / enough.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Chia chính xác so sánh hơn và so sánh nhất cho tính từ ngắn, tính từ dài và bất quy tắc (good->better->best, bad->worse->worst).",
                                "Phân biệt vị trí 'too + Adj' (quá mức) và 'Adj + enough' / 'enough + Noun' (đủ).",
                            ],
                            "introduction": "Khi phân vân giữa 2 chiếc điện thoại hay 3 đôi giày, bạn không thể thiếu phép so sánh (cheaper than, more reliable than, the best value) và cách giải thích vì sao không mua ('It's too expensive' / 'It isn't big enough').",
                            "grammar": [
                                {
                                    "title": "Comparatives, Superlatives & Too / Enough",
                                    "explanation": "Tính từ ngắn (1 âm tiết, hoặc 2 âm tiết đuôi -y như easy/heavy): thêm -er / the -est (cheaper, easier, the lightest). Tính từ dài (2+ âm tiết): more + Adj + than / the most + Adj (more expensive than, the most comfortable). 'too' đứng TRƯỚC tính từ (too small); 'enough' đứng SAU tính từ (big enough) nhưng TRƯỚC danh từ (enough money).",
                                    "formula": "Short: Adj-er than / the Adj-est  |  Long: more Adj than / the most Adj  |  too + Adj  |  Adj + enough / enough + N",
                                    "usage": "Bất quy tắc bắt buộc thuộc: good -> better -> the best | bad -> worse -> the worst | far -> farther/further -> the farthest.",
                                    "conditions": "Thêm 'much' trước so sánh hơn để nhấn mạnh: 'much better', 'much more comfortable' (KHÔNG dùng 'more better').",
                                    "affirmative": ["This phone is lighter and cheaper than that one.", "It is the most affordable laptop in the shop.", "This jacket is too small for me."],
                                    "negative": ["The room isn't big enough for four people.", "I don't have enough money for the pro model."],
                                    "question": ["Which store has the best customer service?", "Is this backpack large enough for a 15-inch laptop?"],
                                    "examples": [
                                        "Online shopping is more convenient than going to a crowded mall.",
                                        "The blue coat is much better than the grey one.",
                                    ],
                                    "common_mistakes": [
                                        "✗ more cheaper / more better -> ✓ cheaper / much better (Không dùng 'more' với tính từ đã chia -er hoặc better)",
                                        "✗ enough big -> ✓ big enough ('enough' luôn đứng SAU tính từ)",
                                        "✗ money enough -> ✓ enough money ('enough' đứng TRƯỚC danh từ)",
                                    ],
                                    "comparison": "This shirt is too small (quá chật — tiêu cực) = This shirt isn't big enough (không đủ rộng — cùng nghĩa nhưng mềm hơn).",
                                }
                            ],
                            "guided_practice": {
                                "title": "Viết lại câu tương đương bằng too và not... enough",
                                "steps": [
                                    "too + tính từ A = not + tính từ trái nghĩa của A + enough.",
                                    "Ví dụ: 'too expensive' = 'not cheap enough'; 'too small' = 'not big enough'.",
                                ],
                                "worked_example": "These shoes are too tight. = These shoes aren't loose/big enough.",
                            },
                            "independent_practice": {
                                "title": "So sánh 2 cách mua sắm: Online vs. Cửa hàng truyền thống",
                                "task": "Viết 2 câu so sánh dùng Comparatives (convenient, fast, easy) và 1 câu dùng 'enough'.",
                                "self_check": ["Bạn đã đặt 'enough' SAU tính từ và TRƯỚC danh từ chưa?"],
                            },
                            "summary": [
                                "So sánh hơn/nhất: cheap-cheaper-the cheapest | expensive-more expensive-the most expensive | good-better-the best.",
                                "Vị trí chuẩn: TOO + Adj | Adj + ENOUGH | ENOUGH + Noun.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp từ vựng tiêu dùng (4.1) để lập luận chọn sản phẩm có cơ sở.",
                                "next": "Bài 4.3 đọc bảng so sánh 3 mẫu tai nghe không dây thực tế.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu so sánh ĐÚNG ngữ pháp hoàn toàn:",
                                [
                                    "This backpack is much better and more comfortable than my old one.",
                                    "This backpack is more better and comfortabler than my old one.",
                                    "This backpack is much gooder and more comfortable than my old one.",
                                    "This backpack is best than my old one.",
                                ],
                                "This backpack is much better and more comfortable than my old one.",
                                "'good' -> 'better' (nhấn mạnh bằng 'much better', không dùng 'more better'); tính từ dài 'comfortable' -> 'more comfortable'.",
                                "grammar_practice",
                            ),
                            _mcq(
                                "Câu nào đặt vị trí từ 'enough' ĐÚNG cả hai chỗ?",
                                [
                                    "This bag isn't big enough, and I don't have enough money for the larger one.",
                                    "This bag isn't enough big, and I don't have money enough for the larger one.",
                                    "This bag isn't big enough, and I don't have money enough for the larger one.",
                                    "This bag isn't enough big, and I don't have enough money for the larger one.",
                                ],
                                "This bag isn't big enough, and I don't have enough money for the larger one.",
                                "'enough' đứng SAU tính từ ('big enough') và TRƯỚC danh từ ('enough money').",
                                "grammar_practice",
                            ),
                            _fill(
                                "Điền dạng so sánh nhất của 'good' (gồm 2 từ có 'the'): 'Which online shop has ____ ____ delivery service?'",
                                ["the best"],
                                "So sánh nhất của 'good' là 'the best'.",
                                "the + so sánh nhất của good",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u4-l3-reading-product-comparison",
                        "title": "Bài 4.3: Đọc hiểu — So sánh 3 mẫu tai nghe cho người học ngoại ngữ",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài so sánh sản phẩm (giá, pin, trọng lượng, chất lượng âm thanh) để đưa ra lựa chọn phù hợp nhu cầu.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Đọc thông số so sánh nhiều sản phẩm dùng Comparatives & Superlatives.",
                                "Đánh giá lựa chọn phù hợp nhất cho từng nhu cầu người mua (sinh viên, người đi làm, ngân sách thấp).",
                            ],
                            "introduction": "So sánh sản phẩm trước khi mua giúp bạn tránh lãng phí tiền. Hãy đọc bài đánh giá 3 mẫu tai nghe (SoundLite, ClearPro, MaxStudio) để chọn chiếc phù hợp nhất.",
                            "reading": {
                                "objective": "So sánh giá tiền, thời lượng pin, trọng lượng và chỉ ra mẫu tốt nhất theo từng tiêu chí.",
                                "context": "Chuyên mục đánh giá công nghệ cho học viên học trực tuyến.",
                                "passage": "Looking for headphones for online English listening practice? We compared three popular models! First, SoundLite ($25) is the cheapest and lightest model. It is affordable for students, and its 12-hour battery is long enough for daily study, though the sound quality is just average. Second, ClearPro ($55) is more expensive than SoundLite, but it offers much clearer sound and a 25-hour battery. Many learners say ClearPro is the best value for money. Finally, MaxStudio ($120) has the highest sound quality and the longest battery life (40 hours), but it is heavier and too expensive for most students. Remember: all three stores offer free delivery and a 14-day return policy!",
                                "vocabulary_highlights": [
                                    "battery life — thời lượng pin",
                                    "average (/ˈæv.ɚ.ɪdʒ/) — mức trung bình",
                                    "value for money — đáng đồng tiền bát gạo",
                                    "return policy — chính sách đổi trả hàng",
                                ],
                                "translation_hint": "SoundLite ($25): rẻ nhất, nhẹ nhất, pin 12h đủ học mỗi ngày, âm thanh trung bình. ClearPro ($55): đắt hơn SoundLite nhưng âm thanh rõ hơn nhiều, pin 25h, được đánh giá đáng tiền nhất. MaxStudio ($120): chất lượng âm cao nhất, pin lâu nhất (40h) nhưng nặng hơn và quá đắt với đa số sinh viên. Cả 3 đều miễn phí giao hàng và cho đổi trả trong 14 ngày.",
                            },
                            "guided_practice": {
                                "title": "Đọc bài so sánh bằng bảng 3 tiêu chí",
                                "steps": [
                                    "Rẻ nhất / nhẹ nhất -> SoundLite ($25).",
                                    "Đáng tiền nhất (best value) -> ClearPro ($55).",
                                    "Pin lâu nhất & âm hay nhất -> MaxStudio ($120, 40h).",
                                ],
                                "worked_example": "Câu hỏi hỏi 'the best value for money' -> ClearPro (không phải mẫu rẻ nhất hay đắt nhất!).",
                            },
                            "independent_practice": {
                                "title": "Chọn mẫu cho riêng bạn và nêu 1 lý do",
                                "task": "Nói 2 câu tiếng Anh chọn 1 trong 3 mẫu trên dùng so sánh hơn hoặc nhất (e.g., 'I would choose ClearPro because it is...').",
                                "self_check": ["Bạn có sử dụng đúng tính từ so sánh từ bài đọc không?"],
                            },
                            "summary": [
                                "So sánh sản phẩm thực tế dựa trên tiêu chí cụ thể: price, weight, battery life, sound quality, value for money.",
                                "Phân biệt rõ 'the cheapest' (rẻ nhất) với 'the best value for money' (đáng tiền nhất).",
                            ],
                            "knowledge_connection": {
                                "previous": "Áp dụng từ vựng tiêu dùng (4.1) và Comparatives/Superlatives/too/enough (4.2).",
                                "next": "Bài 4.4 luyện nghe – nói tình huống đổi hàng hoặc xin hoàn tiền tại cửa hàng.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Mẫu tai nghe nào được nhiều người học đánh giá là 'đáng đồng tiền nhất' (best value for money)?",
                                ["ClearPro ($55)", "SoundLite ($25)", "MaxStudio ($120)", "Cả ba ngang nhau"],
                                "ClearPro ($55)",
                                "Bài đọc nêu rõ: 'Many learners say ClearPro is the best value for money.'",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "Điểm hạn chế của mẫu MaxStudio ($120) là gì?",
                                [
                                    "Nặng hơn và quá đắt đối với đa số sinh viên",
                                    "Thời lượng pin quá ngắn",
                                    "Chất lượng âm thanh chỉ ở mức trung bình",
                                    "Không có chính sách đổi trả hàng",
                                ],
                                "Nặng hơn và quá đắt đối với đa số sinh viên",
                                "Bài đọc ghi: 'it is heavier and too expensive for most students.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: SoundLite có thời lượng pin lâu hơn ClearPro.",
                                False,
                                "Sai. SoundLite pin 12 giờ, còn ClearPro pin 25 giờ.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u4-l4-listening-speaking-returning-item",
                        "title": "Bài 4.4: Nghe & Nói — Đổi cỡ sản phẩm & Yêu cầu hoàn tiền",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu hội thoại đổi/trả hàng tại cửa hàng và thực hành trình bày lý do (too tight, damaged) một cách lịch sự.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Trình bày rõ ràng vấn đề của sản phẩm ('It's too tight', 'It isn't big enough', 'The zipper is broken').",
                                "Hỏi đổi cỡ hoặc yêu cầu hoàn tiền lịch sự kèm hóa đơn (receipt).",
                            ],
                            "introduction": "Mua đồ về nhưng không vừa cỡ hoặc phát hiện lỗi là chuyện rất bình thường. Ở A2, bạn cần biết cách quay lại cửa hàng giải thích ngắn gọn vấn đề và chọn đổi hàng (exchange) hay hoàn tiền (refund).",
                            "listening": {
                                "objective": "Nghe hiểu lý do khách quay lại cửa hàng, tình trạng hàng trong kho và phương án giải quyết cuối cùng.",
                                "audio_status": "tts_only",
                                "audio_note": AUDIO_NOTE,
                                "audio_text": "Hello, how can I help you today? Hi, I bought this blue jacket here yesterday, but it's a bit too tight for me. Do you have it in a larger size? Let me check... I'm sorry, size large in blue is out of stock right now. We do have size large in black, though. Hmm, I prefer blue. Could I get a refund instead? Of course! Do you have your receipt? Yes, here it is. Thank you. I'll put the refund back on your card right now.",
                                "script": [
                                    "Staff: Hello, how can I help you today?",
                                    "Customer: Hi, I bought this blue jacket here yesterday, but it's a bit too tight for me. Do you have it in a larger size?",
                                    "Staff: Let me check... I'm sorry, size large in blue is out of stock right now. We do have size large in black, though.",
                                    "Customer: Hmm, I prefer blue. Could I get a refund instead?",
                                    "Staff: Of course! Do you have your receipt?",
                                    "Customer: Yes, here it is.",
                                    "Staff: Thank you. I'll put the refund back on your card right now.",
                                ],
                                "key_phrases": [
                                    "It's a bit too tight — Nó hơi chật một chút",
                                    "Do you have it in a larger size? — Bạn có cỡ lớn hơn không?",
                                    "Could I get a refund instead? — Tôi có thể nhận lại tiền thay thế được không?",
                                    "put the refund back on your card — hoàn tiền lại vào thẻ của bạn",
                                ],
                                "speaker_notes": "Chú ý từ 'a bit' ('a bit too tight') giúp lời góp ý nhẹ nhàng và lịch sự hơn.",
                            },
                            "speaking": {
                                "topic": "Đổi trả sản phẩm không vừa hoặc bị lỗi",
                                "situation": "Bạn quay lại cửa hàng với hóa đơn vì đôi giày mua hôm qua hơi chật hoặc bị bung keo.",
                                "objective": "Giải thích vấn đề bằng 'too / not enough', hỏi đổi cỡ hoặc xin hoàn tiền lịch sự.",
                                "useful_expressions": [
                                    "I bought this/these yesterday, but it's too small / they aren't big enough.",
                                    "Could I exchange it for a larger size?",
                                    "Could I get a refund instead? I have the receipt here.",
                                ],
                                "sample_dialogue": [
                                    "Staff: Hi! How can I help?",
                                    "You: I bought these sneakers yesterday, but they aren't big enough. Could I exchange them for size 41?",
                                    "Staff: Sure, let me get size 41 for you!",
                                ],
                                "guided_task": "Đóng vai Customer trong hội thoại mẫu nhưng đổi lý do thành 'the zipper is broken' (khóa kéo bị hỏng).",
                                "independent_task": "Thực hành hội thoại 4 lượt với AI Tutor (English A2, chế độ Hội thoại) trong vai khách trả hàng online bị giao sai màu.",
                                "prompts": [
                                    "Explain when you bought the item and what the problem is.",
                                    "Ask for an exchange or a refund politely.",
                                    "Mention that you have the receipt.",
                                ],
                                "evaluation_criteria": [
                                    "Sử dụng được 'too + Adj' hoặc 'not + Adj + enough'.",
                                    "Phân biệt đúng 'exchange' và 'refund'.",
                                ],
                                "tips": "Luôn nói rõ bạn mua khi nào ('I bought it yesterday') và có mang hóa đơn ('I have my receipt') để xử lý nhanh nhất.",
                            },
                            "guided_practice": {
                                "title": "Làm mềm lời phàn nàn bằng 'a bit' và 'Could I...?'",
                                "steps": [
                                    "Thay vì nói gắt 'This jacket is too tight! Give me my money!', hãy nói 'It's a bit too tight. Could I get a refund, please?'.",
                                ],
                                "worked_example": "Excuse me, these shoes are a bit too tight. Could I try a bigger size?",
                            },
                            "independent_practice": {
                                "title": "Đặt 2 câu yêu cầu đổi trả",
                                "task": "Nói to 1 câu xin đổi cỡ áo (exchange) và 1 câu xin hoàn tiền (refund) cho chiếc tai nghe bị lỗi.",
                                "self_check": ["Bạn đã dùng đúng 'bought' (quá khứ của buy) chưa?"],
                            },
                            "summary": [
                                "Đổi trả hàng lịch sự: nêu ngày mua + vấn đề ('a bit too tight / damaged') + yêu cầu ('Could I exchange it / get a refund?').",
                                "Hoàn tiền về thẻ: 'put the refund back on your card'.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp từ vựng đổi trả (4.1) và too/enough (4.2) vào tình huống thực tế.",
                                "next": "Bài 4.5 viết đoạn so sánh mua sắm online và mua trực tiếp tại cửa hàng.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Tại sao khách hàng quay lại cửa hàng với chiếc áo khoác xanh?",
                                [
                                    "Vì chiếc áo hơi chật so với khách",
                                    "Vì chiếc áo bị rách tay áo",
                                    "Vì khách muốn mua thêm một chiếc nữa",
                                    "Vì giá tính sai trên hóa đơn",
                                ],
                                "Vì chiếc áo hơi chật so với khách",
                                "Khách nói rõ: 'it's a bit too tight for me. Do you have it in a larger size?'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "Cuối cùng nhân viên đã giải quyết yêu cầu của khách bằng cách nào?",
                                [
                                    "Hoàn tiền lại vào thẻ của khách sau khi xem hóa đơn",
                                    "Đổi sang áo khoác màu xanh cỡ lớn",
                                    "Đổi sang áo khoác màu đen cỡ lớn",
                                    "Từ chối hoàn tiền vì đã quá 14 ngày",
                                ],
                                "Hoàn tiền lại vào thẻ của khách sau khi xem hóa đơn",
                                "Vì màu xanh cỡ L hết hàng và khách không thích màu đen, nhân viên nói: 'I'll put the refund back on your card right now.'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Cửa hàng vẫn còn áo khoác màu xanh cỡ lớn (size large).",
                                False,
                                "Sai. Màu xanh cỡ L đã hết hàng ('out of stock'); chỉ còn màu đen cỡ L.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a2-u4-l5-writing-shopping-comparison",
                        "title": "Bài 4.5: Viết & Ôn tập Unit 4 — So sánh mua sắm Online và tại cửa hàng",
                        "skill_focus": "writing",
                        "objective": "Viết đoạn văn 8–10 câu so sánh 2 hình thức mua sắm dùng Comparatives, Superlatives, too/enough và bày tỏ lựa chọn cá nhân.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Trình bày cân bằng ưu – nhược điểm của 2 lựa chọn rồi đưa ra quan điểm cá nhân rõ ràng.",
                                "Tổng hợp chuẩn xác so sánh hơn/nhất, too/enough và từ nối (On the other hand, However, In my opinion).",
                            ],
                            "introduction": "Biết so sánh hai lựa chọn và giải thích mình chọn phương án nào là bước nhảy quan trọng từ A1 (chỉ mô tả) lên A2 (so sánh và bày tỏ ý kiến đơn giản).",
                            "writing": {
                                "objective": "Viết đoạn văn 8–10 câu so sánh mua sắm trực tuyến (online shopping) và mua tại cửa hàng truyền thống (in-store shopping).",
                                "prompt": "Viết đoạn văn 8–10 câu so sánh mua sắm online và mua trực tiếp ở cửa hàng: ưu điểm của mỗi cách, hạn chế của mỗi cách và bạn thích cách nào hơn.",
                                "instructions": "Sử dụng ít nhất 3 phép so sánh (Comparatives/Superlatives), 1 cấu trúc 'too' hoặc 'enough' và 1 cụm nêu ý kiến ('In my opinion' / 'I prefer...').",
                                "structure": [
                                    "Mở đoạn (1–2 câu): Giới thiệu 2 cách mua sắm phổ biến hiện nay.",
                                    "Ưu & nhược của Online (3 câu): Faster, more convenient, cheaper, free delivery — nhưng không thử được nên đôi khi quá chật/không đủ tốt.",
                                    "Ưu & nhược của Cửa hàng (2–3 câu): Thử trực tiếp, kiểm tra chất lượng ngay — nhưng tốn thời gian hơn.",
                                    "Kết luận cá nhân (2 câu): In my opinion / Personally, I prefer... for...",
                                ],
                                "key_language": [
                                    "more convenient than / faster than / the easiest way",
                                    "On the other hand / However",
                                    "too small / not good enough",
                                    "In my opinion, ... / I prefer ... because ...",
                                ],
                                "sample_answer": "Today, people can shop either online or in physical stores, and both ways have clear advantages. Online shopping is much faster and more convenient than visiting crowded malls. It is also easier to compare prices, read customer reviews, and find the cheapest bargains with free delivery. However, you cannot try clothes on online, so sometimes an item arrives and is too tight or the quality isn't good enough. On the other hand, shopping in a store lets you check the quality right away and ask staff for a better size, although it takes more time. In my opinion, online shopping is the best choice for books and electronics, but I still prefer physical stores when buying shoes or jackets!",
                                "rubric": [
                                    "Có so sánh rõ cả 2 mặt (Online và Cửa hàng) + kết luận lựa chọn cá nhân.",
                                    "Dùng chính xác ít nhất 3 phép so sánh hơn/nhất và 1 câu too/enough.",
                                    "Dùng đúng từ nối đối chiếu ('However', 'On the other hand', 'In my opinion').",
                                ],
                            },
                            "guided_practice": {
                                "title": "Dùng 'On the other hand' để chuyển vế đối chiếu",
                                "steps": [
                                    "Vế 1: Nêu mặt tốt của lựa chọn A.",
                                    "Chuyển ý bằng 'On the other hand,' (Mặt khác,) -> nêu mặt tốt của lựa chọn B.",
                                    "Chốt lại bằng 'In my opinion,' (Theo ý kiến tôi,).",
                                ],
                                "worked_example": "Online shopping is faster. On the other hand, in-store shopping lets you try clothes on.",
                            },
                            "independent_practice": {
                                "title": "Viết bài so sánh mua sắm của bạn",
                                "task": "Nhập đoạn văn 8–10 câu vào ô Luyện viết và rà soát từng phép so sánh hơn/nhất.",
                                "self_check": ["Có mắc lỗi 'more cheaper' hay 'enough big' không?"],
                            },
                            "summary": [
                                "Đoạn văn so sánh A2 = Lựa chọn A + 'On the other hand' + Lựa chọn B + 'In my opinion' (Chốt quan điểm).",
                                "Hoàn tất Chương 2 là bạn đã vững kỹ năng định lượng và so sánh thực tế.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp trọn vẹn Unit 3–4 (Chương 2 của English A2).",
                                "next": "Chương 3 (Unit 5–6) chuyển sang Sức khỏe – Lời khuyên (should/have to) và Học tập – Công việc (Present Perfect).",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu so sánh đúng cả cấu trúc lẫn ý nghĩa:",
                                [
                                    "Shopping online is more convenient, but checking quality in a store is much easier.",
                                    "Shopping online is convenienter, but checking quality in a store is more easier.",
                                    "Shopping online is most convenient than checking quality in a store.",
                                    "Shopping online is too convenient enough than a store.",
                                ],
                                "Shopping online is more convenient, but checking quality in a store is much easier.",
                                "'convenient' (tính từ dài) -> 'more convenient'; 'easy' (2 âm tiết đuôi -y) -> 'easier' (nhấn mạnh bằng 'much easier').",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp thành câu nêu quan điểm cá nhân chuẩn A2:",
                                ["In", "my", "opinion,", "ClearPro", "is", "the", "best", "choice."],
                                "Cụm mở đầu nêu ý kiến: 'In my opinion, [Subject] + is + the best choice.'",
                            ),
                            _fill(
                                "Viết lại câu dùng 'enough': 'This jacket is too small.' = 'This jacket isn't ____ ____.' (2 từ)",
                                ["big enough", "large enough"],
                                "'too small' tương đương với 'not big/large enough' ('enough' đứng sau tính từ).",
                                "tính từ + enough",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "Chọn câu so sánh nhất ĐÚNG:",
                        [
                            "This is the most affordable laptop in the store.",
                            "This is the affordablest laptop in the store.",
                            "This is most affordable laptop in the store.",
                            "This is the more affordable laptop in the store.",
                        ],
                        "This is the most affordable laptop in the store.",
                        "So sánh nhất với tính từ dài luôn có 'the most + Adj'.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "Chọn câu đặt đúng vị trí 'too' và 'enough':",
                        [
                            "The shoes are too expensive, and I don't have enough cash.",
                            "The shoes are expensive too, and I don't have cash enough.",
                            "The shoes are too much expensive, and I don't have enough cash.",
                            "The shoes are enough expensive, and I don't have too cash.",
                        ],
                        "The shoes are too expensive, and I don't have enough cash.",
                        "'too' đứng trước tính từ ('too expensive'); 'enough' đứng trước danh từ ('enough cash').",
                        "grammar_practice",
                        15,
                    ),
                    _fill(
                        "Điền 1 từ (refund hoặc exchange): 'The shirt fits fine, so I don't need a ____ or an exchange.'",
                        ["refund"],
                        "Cặp từ đổi trả hàng: 'refund' (hoàn tiền) và 'exchange' (đổi sản phẩm).",
                        "6 chữ cái, bắt đầu bằng r",
                        15,
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "Chọn câu dùng định lượng ĐÚNG trong công thức nấu ăn:",
                [
                    "Add a little olive oil and a few slices of garlic.",
                    "Add a few olive oil and a little slices of garlic.",
                    "Add many olive oil and much slices of garlic.",
                    "Add a little olive oil and much garlics.",
                ],
                "Add a little olive oil and a few slices of garlic.",
                "'olive oil' không đếm được dùng 'a little'; 'slices' đếm được số nhiều dùng 'a few'.",
                "grammar_practice",
                15,
            ),
            _mcq(
                "So sánh hơn và so sánh nhất của tính từ bất quy tắc 'bad' là gì?",
                ["worse / the worst", "badder / the baddest", "more bad / the most bad", "worst / the worse"],
                "worse / the worst",
                "'bad' là tính từ bất quy tắc: bad -> worse -> the worst.",
                "grammar_practice",
                15,
            ),
            _fill(
                "Điền 2 từ: 'The jeans are ____ ____ for me; I need a bigger size.' (quá chật)",
                ["too tight", "too small"],
                "'too + Adj' diễn tả mức độ vượt quá mong muốn ('too tight / too small').",
                "too + tính từ",
                15,
            ),
            _order(
                "Sắp xếp câu so sánh chất lượng sản phẩm:",
                ["The", "quality", "is", "much", "better", "than", "before."],
                "Nhấn mạnh so sánh hơn dùng 'much + Adj-er / better + than'.",
                15,
            ),
        ],
    },
]
