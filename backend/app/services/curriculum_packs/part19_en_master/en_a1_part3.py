"""English A1 Master Curriculum — Part 3 (Module 5, Units 9-10, 10 full lessons + Final A1 Assessment).

Preserves legacy slug `en-a1-reading-weekend` (Unit 10) so existing learner progress is preserved.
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

EN_A1_MODULE_5: list[dict] = [
    # =========================================================================
    # MODULE 5: SHOPPING, FREE TIME & A1 COMMUNICATION REVIEW (UNITS 9–10)
    # =========================================================================
    {
        "title": "Chương 5: Mua sắm, Thời gian rảnh & Tổng kết A1",
        "description": "Giao tiếp mua sắm, hỏi giá, mô tả hành động đang diễn ra (Present Continuous), diễn đạt khả năng với can/can't và tổng hợp toàn bộ kỹ năng CEFR A1.",
        "objectives": [
            "Hỏi giá, kích cỡ, màu sắc và thử đồ tự nhiên tại cửa hàng (How much is/are...?, this/that/these/those).",
            "Phân biệt hành động đang diễn ra lúc nói (Present Continuous) với thói quen hằng ngày (Present Simple).",
            "Nói về sở thích cuối tuần, khả năng bản thân (can/can't) và hoàn thành đánh giá tổng kết CEFR A1.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 9: SHOPPING, PRICES & BASIC SERVICES
            # -----------------------------------------------------------------
            {
                "title": "Unit 9: Shopping, Prices & Basic Services",
                "description": "Từ vựng quần áo, màu sắc, kích cỡ, giá tiền, đại từ chỉ định (this/that/these/those) và thì Hiện tại tiếp diễn cơ bản.",
                "lessons": [
                    {
                        "slug": "en-a1-u9-l1-clothes-shopping-vocab",
                        "title": "Bài 9.1: Quần áo, Kích cỡ, Màu sắc & Mua sắm cơ bản",
                        "skill_focus": "vocabulary",
                        "objective": "Gọi tên trang phục thông dụng, hỏi giá (How much is/are...?), kích cỡ và phương thức thanh toán.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt trang phục số ít (a shirt, a jacket, a dress) với trang phục luôn ở số nhiều (jeans, trousers/pants, shoes).",
                                "Sử dụng cụm mua sắm thực tế: try on (thử đồ), fitting room (phòng thử đồ), receipt (hóa đơn), pay by card/cash.",
                            ],
                            "introduction": "Khi đi mua quần áo, biết rằng 'jeans' và 'shoes' luôn là SỐ NHIỀU giúp bạn hỏi đúng 'How much ARE these jeans?' thay vì hỏi nhầm 'How much is...'.",
                            "vocabulary": [
                                {
                                    "word": "shirt / T-shirt / jacket",
                                    "reading": "/ʃɝːt/ — /ˈtiː.ʃɝːt/ — /ˈdʒæk.ɪt/",
                                    "pos": "noun",
                                    "meaning": "áo sơ mi / áo thun / áo khoác",
                                    "example": "I am looking for a blue jacket in size medium.",
                                    "example_vi": "Tôi đang tìm một chiếc áo khoác màu xanh cỡ vừa.",
                                    "collocations": ["a white shirt", "a denim jacket", "in size M"],
                                    "context": "Tính từ màu sắc luôn đứng TRƯỚC danh từ trang phục ('a blue jacket', không phải 'a jacket blue').",
                                    "common_mistake": "Đặt màu sắc sau danh từ như tiếng Việt ('shirt white' -> ✓ 'white shirt').",
                                },
                                {
                                    "word": "jeans / shoes",
                                    "reading": "/dʒiːnz/ — /ʃuːz/",
                                    "pos": "noun (plural)",
                                    "meaning": "quần bò / đôi giày (luôn dùng số nhiều)",
                                    "example": "How much are these black shoes?",
                                    "example_vi": "Đôi giày màu đen này bao nhiêu tiền ạ?",
                                    "collocations": ["a pair of jeans", "a pair of shoes", "running shoes"],
                                    "context": "Khi muốn đếm 1 cái/đôi, dùng 'a pair of jeans / a pair of shoes'.",
                                    "common_mistake": "Hỏi 'How much is this shoes?' -> ✓ 'How much are these shoes?'.",
                                },
                                {
                                    "word": "try on",
                                    "reading": "/traɪ ɑːn/",
                                    "pos": "phrasal verb",
                                    "meaning": "mặc thử (quần áo, giày dép)",
                                    "example": "Can I try on this jacket? — Sure, the fitting room is over there.",
                                    "example_vi": "Tôi có thể mặc thử chiếc áo khoác này không? — Được chứ, phòng thử đồ ở đằng kia.",
                                    "collocations": ["try it on", "try them on", "fitting room"],
                                    "context": "Khi dùng đại từ it/them, đặt ở giữa: 'try it on' / 'try them on'.",
                                    "common_mistake": "Nói 'try on it' -> ✓ 'try it on'.",
                                },
                                {
                                    "word": "cheap / expensive",
                                    "reading": "/tʃiːp/ — /ɪkˈspen.sɪv/",
                                    "pos": "adjective",
                                    "meaning": "rẻ / đắt",
                                    "example": "This T-shirt is cheap, only twelve dollars, but the coat is expensive.",
                                    "example_vi": "Chiếc áo thun này rẻ, chỉ 12 đô, nhưng chiếc áo khoác dài thì đắt.",
                                    "collocations": ["very cheap", "too expensive", "a good price"],
                                    "context": "Dùng với To Be để nhận xét giá cả khi mua sắm.",
                                    "common_mistake": "Nhầm 'cheap' với 'chip' (khoai tây chiên) — 'cheap' là âm /iː/ kéo dài.",
                                },
                                {
                                    "word": "cash / card / receipt",
                                    "reading": "/kæʃ/ — /kɑːrd/ — /rɪˈsiːt/",
                                    "pos": "noun",
                                    "meaning": "tiền mặt / thẻ ngân hàng / hóa đơn biên lai",
                                    "example": "Can I pay by card? And could I have a receipt, please?",
                                    "example_vi": "Tôi có thể thanh toán bằng thẻ không? Và cho tôi xin hóa đơn nhé?",
                                    "collocations": ["pay in cash", "pay by card", "keep the receipt"],
                                    "context": "Chữ 'p' trong 'receipt' là ÂM CÂM: đọc là /rɪˈsiːt/.",
                                    "common_mistake": "Đọc âm /p/ trong 'receipt' hoặc nói 'pay by cash' (chuẩn tự nhiên là 'pay in cash' / 'pay by card').",
                                },
                            ],
                            "guided_practice": {
                                "title": "Trật tự tính từ màu sắc + trang phục & câu hỏi giá",
                                "steps": [
                                    "Màu sắc + Danh từ: a red dress, white shoes, a black shirt.",
                                    "Số ít: 'How much is this shirt?' -> 'It's $20.'",
                                    "Số nhiều: 'How much are these jeans?' -> 'They're $35.'",
                                ],
                                "worked_example": "chiếc áo khoác xanh -> a blue jacket (KHÔNG viết 'a jacket blue').",
                            },
                            "independent_practice": {
                                "title": "Tự hỏi giá & xin thử 2 món đồ",
                                "task": "Nói to 2 câu hỏi cho (1) một chiếc áo sơ mi trắng và (2) một đôi giày đen.",
                                "self_check": ["Đã dùng đúng 'is this' cho áo sơ mi và 'are these' cho đôi giày chưa?"],
                            },
                            "summary": [
                                "Màu sắc đứng TRƯỚC danh từ (a white shirt, black shoes).",
                                "Trang phục 2 ống/đôi (jeans, pants, shoes) luôn chia số nhiều ('are these').",
                                "Thanh toán: 'pay in cash' / 'pay by card'; 'receipt' có âm p câm (/rɪˈsiːt/).",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp số đếm & giá tiền (Unit 3, 6) vào ngữ cảnh mua sắm quần áo.",
                                "next": "Bài 9.2 học đại từ chỉ định (this/that/these/those) và thì Hiện tại tiếp diễn (Present Continuous).",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu hỏi giá ĐÚNG cho một đôi giày đen ở ngay trước mặt bạn:",
                                [
                                    "How much are these black shoes?",
                                    "How much is this black shoes?",
                                    "How much are these shoes black?",
                                    "How many are these black shoes?",
                                ],
                                "How much are these black shoes?",
                                "Hỏi giá tiền dùng 'How much'; 'shoes' là số nhiều ở gần dùng 'are these'; màu sắc 'black' đứng trước 'shoes'.",
                                "vocabulary_practice",
                            ),
                            _match(
                                "Nối cụm mua sắm với nghĩa tiếng Việt chính xác:",
                                {
                                    "try on": "mặc thử đồ",
                                    "fitting room": "phòng thử đồ",
                                    "pay by card": "trả bằng thẻ",
                                    "receipt": "hóa đơn biên lai",
                                },
                                "Chú ý phát âm 'receipt' (/rɪˈsiːt/) không đọc âm p.",
                            ),
                            _fill(
                                "Điền 1 giới từ: 'Can I pay ____ cash?'",
                                ["in"],
                                "Cụm chuẩn: 'pay in cash' (trả tiền mặt) và 'pay by card' (trả bằng thẻ).",
                                "in hoặc by",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u9-l2-demonstratives-present-continuous",
                        "title": "Bài 9.2: This / That / These / Those & Thì Hiện tại tiếp diễn",
                        "skill_focus": "grammar",
                        "objective": "Phân biệt this/that/these/those theo khoảng cách – số lượng và dùng Present Continuous (am/is/are + V-ing) tả việc đang diễn ra.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Dùng đúng: this (1 vật gần), that (1 vật xa), these (nhiều vật gần), those (nhiều vật xa).",
                                "Tạo câu Hiện tại tiếp diễn (S + am/is/are + V-ing) để nói bạn đang mặc gì hoặc đang làm gì ngay lúc này.",
                                "Phân biệt Present Simple (thói quen hằng ngày) với Present Continuous (đang xảy ra ngay bây giờ).",
                            ],
                            "introduction": "Khi đứng trong cửa hàng hoặc gọi video cho bạn bè, bạn vừa chỉ vào đồ vật gần/xa (this/that/these/those) vừa mô tả điều ĐANG xảy ra ngay lúc này ('I am looking for a jacket', 'She is wearing a red dress').",
                            "grammar": [
                                {
                                    "title": "This/That/These/Those & Hiện tại tiếp diễn (Present Continuous)",
                                    "explanation": "This/These chỉ vật ở gần người nói; That/Those chỉ vật ở xa. Thì Hiện tại tiếp diễn dùng 'am/is/are + V-ing' diễn tả hành động đang diễn ra ngay thời điểm nói hoặc trang phục đang mặc trên người.",
                                    "formula": "(+) S + am/is/are + V-ing  |  (-) S + am not/isn't/aren't + V-ing  |  (?) Am/Is/Are + S + V-ing?",
                                    "usage": "Dấu hiệu nhận biết Present Continuous: now, right now, at the moment, Look!, Listen!",
                                    "conditions": "Quy tắc thêm -ing: bỏ 'e' câm cuối từ (make -> making, write -> writing); gấp đôi phụ âm cuối với từ 1 âm tiết CVC (shop -> shopping, sit -> sitting).",
                                    "affirmative": ["I am looking for a medium T-shirt.", "She is wearing a blue dress right now.", "They are shopping at the mall."],
                                    "negative": ["I'm not buying those shoes.", "He isn't working at the moment."],
                                    "question": ["Are you looking for something?", "What is Minh wearing today?"],
                                    "examples": [
                                        "This shirt is nice, but those shirts over there are cheaper.",
                                        "Usually I wear jeans, but today I am wearing a formal shirt.",
                                    ],
                                    "common_mistakes": [
                                        "✗ I looking for a jacket. -> ✓ I am looking for a jacket. (Quên động từ To Be trước V-ing)",
                                        "✗ She is wear a red dress. -> ✓ She is wearing a red dress. (Quên đuôi -ing)",
                                        "✗ This jeans are too big. -> ✓ These jeans are too big. ('jeans' số nhiều dùng these/those)",
                                    ],
                                    "comparison": "Present Simple: 'I wear jeans every day' (thói quen) vs. Present Continuous: 'I am wearing a suit today' (ngay lúc này/hôm nay).",
                                }
                            ],
                            "guided_practice": {
                                "title": "Chọn nhanh Present Simple hay Present Continuous",
                                "steps": [
                                    "Có 'every day / usually / always'? -> Present Simple (V / V-s).",
                                    "Có 'now / right now / at the moment / today / Look!'? -> Present Continuous (am/is/are + V-ing).",
                                ],
                                "worked_example": "Right now, Lan ___ (try) on a new coat. -> is trying.",
                            },
                            "independent_practice": {
                                "title": "Mô tả bản thân ngay lúc này trong 2 câu",
                                "task": "Viết 1 câu nói bạn đang mặc gì hôm nay ('Today I am wearing...') và 1 câu nói bạn đang làm gì ngay lúc này ('Right now I am...').",
                                "self_check": ["Có đủ cả To Be (am/is/are) lẫn đuôi -ing chưa?"],
                            },
                            "summary": [
                                "Gần: this (ít) / these (nhiều) | Xa: that (ít) / those (nhiều).",
                                "Hiện tại tiếp diễn BẮT BUỘC có đủ 2 phần: am/is/are + V-ing.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết nối Present Simple (Unit 5) để thấy sự tương phản rõ với Present Continuous.",
                                "next": "Bài 9.3 đọc thông báo giảm giá cửa hàng và tin nhắn bạn bè đang đi mua sắm.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu chia thì Hiện tại tiếp diễn ĐÚNG:",
                                [
                                    "Look! Linh is shopping for a winter coat right now.",
                                    "Look! Linh shopping for a winter coat right now.",
                                    "Look! Linh is shop for a winter coat right now.",
                                    "Look! Linh shops for a winter coat right now.",
                                ],
                                "Look! Linh is shopping for a winter coat right now.",
                                "Có dấu hiệu 'Look!' và 'right now' -> dùng Hiện tại tiếp diễn 'is shopping' (gấp đôi chữ p).",
                                "grammar_practice",
                            ),
                            _mcq(
                                "Chỉ vào đôi giày ở kệ phía xa kia, bạn hỏi giá thế nào?",
                                [
                                    "How much are those shoes over there?",
                                    "How much is that shoes over there?",
                                    "How much are these shoes over there?",
                                    "How much is those shoes over there?",
                                ],
                                "How much are those shoes over there?",
                                "'shoes' số nhiều và ở xa ('over there') nên dùng 'are those'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "Chia động từ trong ngoặc: 'At the moment, I ____ (wear) a white T-shirt.' (gồm 2 từ: To Be + V-ing)",
                                ["am wearing", "'m wearing"],
                                "'At the moment' dùng Hiện tại tiếp diễn: 'am wearing'.",
                                "am + V-ing",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u9-l3-reading-weekend-sale",
                        "title": "Bài 9.3: Đọc hiểu — Chương trình giảm giá cuối tuần & Tin nhắn mua sắm",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu thông báo khuyến mãi cửa hàng và đoạn tin nhắn bạn bè đang mua sắm (Present Continuous).",
                        "estimated_minutes": 15,
                        "content": {
                            "learning_objectives": [
                                "Đọc hiểu thông tin giảm giá (sale, discount, percent off, size, exchange policy).",
                                "Nhận diện câu Hiện tại tiếp diễn trong tin nhắn thực tế.",
                            ],
                            "introduction": "Tin nhắn giữa hai người bạn đang đi mua sắm thường dùng rất nhiều thì Hiện tại tiếp diễn và các từ chỉ giá cả/giảm giá. Hãy đọc tin nhắn của Mai gửi cho Hoa.",
                            "reading": {
                                "objective": "Xác định món đồ Mai đang thử, mức giảm giá và câu hỏi Mai nhờ Hoa góp ý.",
                                "context": "Tin nhắn trò chuyện cuối tuần tại trung tâm thương mại.",
                                "passage": "Hi Hoa! I am shopping at Blue Mall right now because they are having a big weekend sale — 30% off all summer clothes! Right now, I am standing in the fitting room and trying on a yellow dress. It is very comfortable, and it only costs $18 after the discount. I am also looking at a pair of white sneakers, but they are $55, so they are a bit expensive for me. By the way, they accept both cash and cards, and you can exchange items within seven days with a receipt. Do you like yellow or blue dresses better?",
                                "vocabulary_highlights": [
                                    "30% off — giảm giá 30%",
                                    "discount (/ˈdɪs.kaʊnt/) — khoản giảm giá",
                                    "sneakers (/ˈsniː.kɚz/) — giày thể thao",
                                    "exchange (/ɪksˈtʃeɪndʒ/) — đổi hàng",
                                ],
                                "translation_hint": "Mai đang mua sắm ở Blue Mall vì có đợt giảm giá 30% đồ hè. Mai đang ở phòng thử đồ mặc thử chiếc váy vàng (rất thoải mái, chỉ còn $18 sau giảm giá). Mai cũng xem đôi giày thể thao trắng $55 nhưng hơi đắt. Cửa hàng nhận tiền mặt & thẻ, cho đổi hàng trong 7 ngày nếu có hóa đơn.",
                            },
                            "guided_practice": {
                                "title": "Đọc số liệu phần trăm & chính sách đổi trả",
                                "steps": [
                                    "'30% off' = giảm 30% so với giá gốc.",
                                    "'within seven days with a receipt' = trong vòng 7 ngày kèm hóa đơn.",
                                ],
                                "worked_example": "Điều kiện để đổi hàng là gì? -> Trong vòng 7 ngày và phải giữ hóa đơn (receipt).",
                            },
                            "independent_practice": {
                                "title": "Nhận diện 3 hành động đang diễn ra trong tin nhắn",
                                "task": "Tìm 3 cụm động từ Present Continuous mô tả Mai đang làm gì ngay lúc nhắn tin.",
                                "self_check": ["Bạn tìm đủ: am shopping, am standing / trying on, am looking at chưa?"],
                            },
                            "summary": [
                                "Từ vựng mua sắm thực tế: 30% off, discount, exchange, within seven days, receipt.",
                                "Tin nhắn tường thuật trực tiếp ('right now') luôn dùng Present Continuous.",
                            ],
                            "knowledge_connection": {
                                "previous": "Áp dụng từ vựng trang phục (9.1) và Present Continuous (9.2) vào văn cảnh thực tế.",
                                "next": "Bài 9.4 luyện nghe – nói đối thoại trực tiếp với nhân viên bán hàng.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chiếc váy màu vàng Mai đang thử có giá bao nhiêu sau giảm giá?",
                                ["$18", "$30", "$55", "$25"],
                                "$18",
                                "Mai viết: 'it only costs $18 after the discount.'",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "Tại sao Mai chưa chắc mua đôi giày thể thao trắng (white sneakers)?",
                                [
                                    "Vì giá $55 hơi đắt đối với Mai",
                                    "Vì cửa hàng hết cỡ của Mai",
                                    "Vì không được thử giày",
                                    "Vì cửa hàng chỉ nhận tiền mặt",
                                ],
                                "Vì giá $55 hơi đắt đối với Mai",
                                "Mai viết: 'they are $55, so they are a bit expensive for me.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Khách hàng có thể đổi hàng trong vòng 7 ngày nếu giữ lại hóa đơn.",
                                True,
                                "Đúng. 'you can exchange items within seven days with a receipt.'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u9-l4-listening-speaking-clothes-shop",
                        "title": "Bài 9.4: Nghe & Nói — Mua quần áo và hỏi cỡ tại cửa hàng",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu hội thoại mua quần áo (hỏi cỡ, màu sắc, thử đồ, thanh toán) và đóng vai khách mua hàng.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Hiểu và phản hồi lời chào cửa hàng: 'Can I help you?' -> 'I'm just looking' hoặc 'I'm looking for...'.",
                                "Hỏi cỡ lớn hơn/nhỏ hơn ('Do you have this in medium?') và quyết định mua ('I'll take it').",
                            ],
                            "introduction": "Khi bước vào cửa hàng quần áo, câu mở đầu quen thuộc nhất của nhân viên là 'Can I help you?'. Nếu bạn chỉ muốn xem qua, nói 'I'm just looking, thank you.' Nếu cần tìm đồ, dùng 'I'm looking for...'.",
                            "listening": {
                                "objective": "Nghe đúng món đồ khách mua, kích cỡ, giá tiền và cách thanh toán.",
                                "audio_status": "tts_only",
                                "audio_note": AUDIO_NOTE,
                                "audio_text": "Hello! Can I help you today? Yes, please. I'm looking for a dark blue shirt. What size are you? I'm a medium. Here is a medium one. Would you like to try it on? Yes, please. Where is the fitting room? It's right over there on the left. ... How does it fit? It fits great! How much is it? It's twenty-five dollars. Great, I'll take it. Can I pay by card? Yes, of course!",
                                "script": [
                                    "Assistant: Hello! Can I help you today?",
                                    "Customer: Yes, please. I'm looking for a dark blue shirt.",
                                    "Assistant: What size are you?",
                                    "Customer: I'm a medium.",
                                    "Assistant: Here is a medium one. Would you like to try it on?",
                                    "Customer: Yes, please. Where is the fitting room?",
                                    "Assistant: It's right over there on the left. ... How does it fit?",
                                    "Customer: It fits great! How much is it?",
                                    "Assistant: It's twenty-five dollars.",
                                    "Customer: Great, I'll take it. Can I pay by card?",
                                    "Assistant: Yes, of course!",
                                ],
                                "key_phrases": [
                                    "I'm looking for... — Tôi đang tìm...",
                                    "What size are you? — Bạn mặc cỡ nào?",
                                    "It fits great! — Mặc vừa vặn lắm!",
                                    "I'll take it! — Tôi lấy món này nhé!",
                                ],
                                "speaker_notes": "Chú ý câu chốt mua hàng rất tự nhiên của người bản xứ: 'I'll take it!' (hoặc 'I'll take them!' với số nhiều).",
                            },
                            "speaking": {
                                "topic": "Mua một món đồ tại cửa hàng thời trang",
                                "situation": "Bạn cần mua một chiếc áo khoác hoặc đôi giày, hỏi cỡ, xin thử đồ và thanh toán.",
                                "objective": "Hoàn thành hội thoại mua sắm 4–5 lượt tự nhiên và lịch sự.",
                                "useful_expressions": [
                                    "I'm just looking, thank you. / I'm looking for a...",
                                    "Do you have this in size [S/M/L]?",
                                    "Can I try it on? Where is the fitting room?",
                                    "It fits well. I'll take it! Can I pay by card?",
                                ],
                                "sample_dialogue": [
                                    "Staff: Hi! Can I help you?",
                                    "You: Yes, I'm looking for a black jacket in size large.",
                                    "Staff: Here you are. It's forty dollars.",
                                    "You: Can I try it on? ... Great, I'll take it!",
                                ],
                                "guided_task": "Đóng vai Customer trong hội thoại mẫu nhưng đổi sang 'a white T-shirt, size small'.",
                                "independent_task": "Thực hành từ chối lịch sự khi món đồ quá đắt: 'It's nice, but it's a bit expensive. Thank you anyway!'",
                                "prompts": [
                                    "Tell the assistant what item and color you are looking for.",
                                    "Ask for your size and ask to try it on.",
                                    "Decide to buy ('I'll take it') or politely decline.",
                                ],
                                "evaluation_criteria": [
                                    "Dùng đúng 'I'm looking for...', 'Can I try it on?', 'I'll take it'.",
                                    "Giữ giọng điệu lịch sự với 'please' và 'thank you'.",
                                ],
                                "tips": "Với quần jeans hay giày (số nhiều), nhớ đổi thành 'Can I try them on?' và 'I'll take them!'.",
                            },
                            "guided_practice": {
                                "title": "Phân biệt số ít (it) và số nhiều (them) khi mua sắm",
                                "steps": [
                                    "Áo sơ mi / váy / áo khoác -> try it on | I'll take it.",
                                    "Quần jeans / giày -> try them on | I'll take them.",
                                ],
                                "worked_example": "These jeans fit great! -> I'll take them!",
                            },
                            "independent_practice": {
                                "title": "Đọc nhanh 3 câu chốt giao dịch",
                                "task": "Nói to 3 câu: hỏi giá -> chốt mua -> hỏi thanh toán bằng thẻ.",
                                "self_check": ["Bạn đã đọc chuẩn 'I'll take it' thay vì 'I buy it' chưa?"],
                            },
                            "summary": [
                                "Bộ câu vàng khi mua sắm: 'I'm looking for...', 'Can I try it on?', 'How much is it?', 'I'll take it!'.",
                                "Khi chỉ xem qua: 'I'm just looking, thank you.'",
                            ],
                            "knowledge_connection": {
                                "previous": "Đưa từ vựng mua sắm (9.1–9.3) vào đối thoại giao tiếp trực tiếp.",
                                "next": "Bài 9.5 viết mô tả bức ảnh người đang mặc gì và làm gì bằng Present Continuous.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Khách hàng đang tìm mua món đồ nào và mặc cỡ gì?",
                                ["Áo sơ mi xanh đậm cỡ vừa (M)", "Áo thun trắng cỡ nhỏ (S)", "Quần bò đen cỡ lớn (L)", "Áo khoác xanh cỡ lớn (L)"],
                                "Áo sơ mi xanh đậm cỡ vừa (M)",
                                "Khách nói: 'I'm looking for a dark blue shirt... I'm a medium.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "Chiếc áo có giá bao nhiêu và khách thanh toán bằng cách nào?",
                                ["$25, thanh toán bằng thẻ", "$25, thanh toán bằng tiền mặt", "$35, thanh toán bằng thẻ", "$15, thanh toán bằng thẻ"],
                                "$25, thanh toán bằng thẻ",
                                "Nhân viên báo '$25' và khách hỏi 'Can I pay by card? — Yes, of course!'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Khi quyết định mua một chiếc áo, cách nói tự nhiên nhất là 'I'll take it!'.",
                                True,
                                "Đúng. 'I'll take it!' (hoặc 'I'll take them!' cho số nhiều) là cách nói mua hàng chuẩn tự nhiên.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u9-l5-writing-photo-description",
                        "title": "Bài 9.5: Viết & Ôn tập Unit 9 — Mô tả bức ảnh đang diễn ra",
                        "skill_focus": "writing",
                        "objective": "Viết đoạn văn 5–6 câu miêu tả một cảnh sinh hoạt/mua sắm đang diễn ra dùng Present Continuous và từ vựng trang phục.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt rõ câu miêu tả bối cảnh (There is/are) với câu miêu tả hành động & trang phục trong ảnh (is/are + V-ing).",
                                "Viết đoạn mô tả ảnh 5–6 câu sinh động, đúng chính tả V-ing.",
                            ],
                            "introduction": "Mô tả một bức ảnh (Photo Description) là dạng bài cực kỳ phổ biến ở kỳ thi Cambridge A1 Movers / KET tiền đề. Quy tắc vàng: tả người trong ảnh ĐANG mặc gì và ĐANG làm gì luôn dùng Hiện tại tiếp diễn!",
                            "writing": {
                                "objective": "Viết 5–6 câu mô tả một bức ảnh bạn bè đang đi mua sắm hoặc ngồi quán cà phê.",
                                "prompt": "Hãy tưởng tượng một bức ảnh chụp bạn và 2 người bạn đang ở quán cà phê hoặc cửa hàng cuối tuần. Viết 5–6 câu mô tả địa điểm, mọi người đang mặc gì và đang làm gì.",
                                "instructions": "Dùng ít nhất 3 động từ Hiện tại tiếp diễn (is/are wearing, is/are drinking/holding/smiling...) và 2 cụm màu sắc + trang phục.",
                                "structure": [
                                    "Bối cảnh (1 câu): In this photo, my friends and I are at a café / shopping mall.",
                                    "Trang phục & hành động (3–4 câu): Minh is wearing a white T-shirt and jeans. He is holding a cup of coffee. Lan is wearing a blue dress and she is smiling.",
                                    "Cảm nhận (1 câu): Everyone is having a great time!",
                                ],
                                "key_language": [
                                    "In this photo, ... are at ...",
                                    "He/She is wearing a [color] [item].",
                                    "They are shopping / talking / smiling.",
                                    "Everyone is having a good time.",
                                ],
                                "sample_answer": "In this photo, my friends and I are at a busy coffee shop on Saturday morning. On the left, Tuan is wearing a white shirt and dark jeans. He is drinking an iced coffee and smiling. Next to him, Mai is wearing a yellow dress, and she is holding a shopping bag. On the table, there are two glasses of juice and a small cake. Everyone is talking and having a great time!",
                                "rubric": [
                                    "Dùng Present Continuous chính xác cho hành động & trang phục trong ảnh.",
                                    "Màu sắc đứng trước danh từ trang phục; chia đúng số ít/nhiều.",
                                    "Kết hợp tốt giới từ vị trí (on the left, next to him, on the table).",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra quy tắc viết V-ing trước khi nộp",
                                "steps": [
                                    "smile -> smiling (bỏ e), have -> having (bỏ e).",
                                    "shop -> shopping (gấp đôi p), sit -> sitting (gấp đôi t).",
                                    "wear -> wearing, hold -> holding (giữ nguyên + ing).",
                                ],
                                "worked_example": "✗ She is smileing. -> ✓ She is smiling.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn mô tả bức ảnh của bạn",
                                "task": "Nhập 5–6 câu mô tả ảnh vào ô Luyện viết và rà soát từng động từ V-ing.",
                                "self_check": ["Mọi câu hành động trong ảnh đều có đủ am/is/are + V-ing chưa?"],
                            },
                            "summary": [
                                "Khi mô tả ảnh: luôn dùng Hiện tại tiếp diễn cho trang phục ('is wearing') và hành động ('is smiling').",
                                "Chú ý chính tả V-ing: smiling, having, shopping, sitting.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp Unit 9 (Quần áo, Giá cả, Demonstratives và Present Continuous).",
                                "next": "Unit 10 hoàn thiện A1 với Thời gian rảnh, Khả năng (can/can't) và Ôn tập tổng hợp toàn cấp độ A1.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Câu nào miêu tả bức ảnh ĐÚNG chính tả và ngữ pháp?",
                                [
                                    "She is wearing a yellow dress and smiling at the camera.",
                                    "She wearing a dress yellow and smileing at the camera.",
                                    "She is wear a yellow dress and is smile at the camera.",
                                    "She wears a yellow dress right now in this photo.",
                                ],
                                "She is wearing a yellow dress and smiling at the camera.",
                                "Miêu tả ảnh dùng Present Continuous ('is wearing ... and smiling'); 'smile' bỏ 'e' thành 'smiling'.",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp thành câu hoàn chỉnh:",
                                ["They", "are", "shopping", "for", "new", "shoes", "today."],
                                "Cấu trúc Present Continuous: S + are + V-ing + for + cụm danh từ + thời gian.",
                            ),
                            _fill(
                                "Viết dạng V-ing đúng chính tả của động từ 'have': 'We are ____ a great time!'",
                                ["having"],
                                "'have' kết thúc bằng chữ e câm -> bỏ e rồi thêm -ing thành 'having'.",
                                "Bỏ e + ing",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "Chọn câu đúng phân biệt Present Simple và Present Continuous:",
                        [
                            "I usually wear jeans, but today I am wearing a formal shirt.",
                            "I usually am wearing jeans, but today I wear a formal shirt.",
                            "I usually wearing jeans, but today I am wear a formal shirt.",
                            "I am usually wear jeans, but today I wearing a formal shirt.",
                        ],
                        "I usually wear jeans, but today I am wearing a formal shirt.",
                        "'usually' đi với Hiện tại đơn ('wear'); 'today' (tạm thời hôm nay) đi với Hiện tại tiếp diễn ('am wearing').",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "Chọn đại từ chỉ định đúng: 'Can I try on ____ black jeans right here?'",
                        ["these", "this", "that", "those"],
                        "these",
                        "'jeans' là danh từ số nhiều và ở gần ('right here') nên dùng 'these'.",
                        "grammar_practice",
                        15,
                    ),
                    _fill(
                        "Điền 1 từ hoàn thành câu chốt mua hàng: 'It fits great! I'll ____ it.'",
                        ["take"],
                        "Cụm mua hàng tự nhiên nhất là 'I'll take it.'",
                        "4 chữ cái, bắt đầu bằng t",
                        15,
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 10: FREE TIME, ABILITIES & A1 COMMUNICATION REVIEW
            # -----------------------------------------------------------------
            {
                "title": "Unit 10: Free Time, Abilities & A1 Review",
                "description": "Hoạt động giải trí cuối tuần, động từ khuyết thiếu can/can't diễn đạt khả năng, rủ bạn bè và ôn tập tổng hợp chuẩn đầu ra CEFR A1.",
                "lessons": [
                    {
                        "slug": "en-a1-u10-l1-hobbies-free-time-vocab",
                        "title": "Bài 10.1: Sở thích, Thời gian rảnh & Cụm play / go / do",
                        "skill_focus": "vocabulary",
                        "objective": "Gọi tên các hoạt động giải trí cuối tuần và chọn đúng động từ play / go / do đi kèm thể thao – sở thích.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt chuẩn xác 3 động từ thể thao: PLAY (môn có bóng/trò chơi), GO (+ V-ing), DO (tập luyện cá nhân).",
                                "Diễn đạt mức độ yêu thích với like / love / enjoy + V-ing.",
                            ],
                            "introduction": "Người Việt thường nói 'chơi bơi lội' hay 'chơi yoga', nhưng trong tiếng Anh mỗi môn thể thao đi với một động từ riêng: play football, go swimming, do yoga!",
                            "vocabulary": [
                                {
                                    "word": "play football / play the guitar",
                                    "reading": "/pleɪ ˈfʊt.bɔːl/ — /pleɪ ðə ɡɪˈtɑːr/",
                                    "pos": "verb phrase",
                                    "meaning": "chơi bóng đá / chơi đàn guitar",
                                    "example": "Nam plays football with friends and plays the guitar at home.",
                                    "example_vi": "Nam chơi bóng đá với bạn và chơi đàn guitar ở nhà.",
                                    "collocations": ["play badminton", "play chess", "play the piano"],
                                    "context": "Thể thao KHÔNG có 'the' (play football), còn nhạc cụ CÓ 'the' (play the guitar/piano).",
                                    "common_mistake": "Viết 'play the football' hoặc quên 'the' ở 'play guitar' trong văn viết chuẩn.",
                                },
                                {
                                    "word": "go swimming / go cycling",
                                    "reading": "/ɡoʊ ˈswɪm.ɪŋ/ — /ɡoʊ ˈsaɪ.klɪŋ/",
                                    "pos": "verb phrase",
                                    "meaning": "đi bơi / đi đạp xe",
                                    "example": "On Sunday mornings, we often go swimming or go cycling in the park.",
                                    "example_vi": "Sáng Chủ Nhật, chúng tôi thường đi bơi hoặc đạp xe ở công viên.",
                                    "collocations": ["go jogging", "go shopping", "go hiking"],
                                    "context": "Hầu hết hoạt động ngoài trời kết thúc bằng -ing đều đi với 'go'.",
                                    "common_mistake": "Nói 'play swimming' -> ✓ 'go swimming'.",
                                },
                                {
                                    "word": "do yoga / do exercise",
                                    "reading": "/duː ˈjoʊ.ɡə/ — /duː ˈek.sɚ.saɪz/",
                                    "pos": "verb phrase",
                                    "meaning": "tập yoga / tập thể dục",
                                    "example": "My mother does yoga every morning to stay healthy.",
                                    "example_vi": "Mẹ tôi tập yoga mỗi sáng để giữ sức khỏe.",
                                    "collocations": ["do martial arts", "do homework", "do exercise"],
                                    "context": "'do' đi với các hoạt động rèn luyện cá nhân không dùng bóng.",
                                    "common_mistake": "Nói 'play yoga' -> ✓ 'do yoga'.",
                                },
                                {
                                    "word": "listen to music",
                                    "reading": "/ˈlɪs.ən tuː ˈmjuː.zɪk/",
                                    "pos": "verb phrase",
                                    "meaning": "nghe nhạc",
                                    "example": "I love listening to music when I relax.",
                                    "example_vi": "Tôi thích nghe nhạc khi thư giãn.",
                                    "collocations": ["listen to podcasts", "listen to English songs"],
                                    "context": "Động từ 'listen' LUÔN cần giới từ 'to' trước tân ngữ (listen to music).",
                                    "common_mistake": "Quên 'to': ✗ 'I like listen music' -> ✓ 'I like listening to music'.",
                                },
                                {
                                    "word": "hang out with friends",
                                    "reading": "/hæŋ aʊt wɪð frendz/",
                                    "pos": "phrasal verb",
                                    "meaning": "đi chơi, tụ tập cùng bạn bè",
                                    "example": "I usually hang out with friends at a coffee shop on weekends.",
                                    "example_vi": "Tôi thường đi chơi cùng bạn bè ở quán cà phê vào cuối tuần.",
                                    "collocations": ["hang out at the mall", "spend time with family"],
                                    "context": "Cụm từ cực kỳ tự nhiên, phổ biến trong giao tiếp đời sống.",
                                    "common_mistake": "Dịch cứng 'go play with friends' (dùng cho trẻ nhỏ) thay vì 'hang out with friends'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Quy tắc 3 nhóm PLAY – GO – DO",
                                "steps": [
                                    "PLAY + môn thể thao có bóng/thi đấu (football, badminton, chess) & the + nhạc cụ.",
                                    "GO + hoạt động V-ing (swimming, jogging, cycling, shopping).",
                                    "DO + hoạt động rèn luyện cá nhân (yoga, exercise, karate).",
                                ],
                                "worked_example": "swimming -> go swimming | badminton -> play badminton | yoga -> do yoga.",
                            },
                            "independent_practice": {
                                "title": "Kể 3 sở thích cuối tuần của bạn",
                                "task": "Nói to 3 câu dùng 'In my free time, I like / love + V-ing...'",
                                "self_check": ["Có quên 'to' trong 'listening to music' không?"],
                            },
                            "summary": [
                                "play football / play the guitar | go swimming / go cycling | do yoga / do exercise.",
                                "Sau like / love / enjoy dùng V-ing (I love listening to music).",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết nối thì Hiện tại đơn và V-ing (Unit 5 & 9) vào chủ đề sở thích.",
                                "next": "Bài 10.2 học động từ khuyết thiếu can / can't để diễn đạt khả năng và đề nghị lịch sự.",
                            },
                        },
                        "exercises": [
                            _match(
                                "Nối đúng động từ (play / go / do / listen to) với hoạt động tương ứng:",
                                {
                                    "badminton": "play",
                                    "swimming": "go",
                                    "yoga": "do",
                                    "music": "listen to",
                                },
                                "play + môn có bóng/cầu, go + V-ing, do + yoga/exercise, listen to + music.",
                            ),
                            _mcq(
                                "Câu nào ĐÚNG ngữ pháp và tự nhiên nhất?",
                                [
                                    "I love listening to music and hanging out with friends.",
                                    "I love listen music and play with friends.",
                                    "I love to listening music and go yoga.",
                                    "I love play swimming on weekends.",
                                ],
                                "I love listening to music and hanging out with friends.",
                                "Sau 'love' dùng V-ing; 'listen' bắt buộc có 'to'; 'hang out with friends' tự nhiên nhất.",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "Điền 1 động từ đúng (play / go / do): 'My sister ____ cycling in the park every Sunday.' (chia ngôi thứ 3)",
                                ["goes"],
                                "'cycling' đi với 'go', và chủ ngữ số ít 'My sister' chia thành 'goes'.",
                                "go chia ngôi thứ 3",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u10-l2-can-cant-abilities-requests",
                        "title": "Bài 10.2: Can / Can't — Diễn đạt khả năng & Lời nhờ vả lịch sự",
                        "skill_focus": "grammar",
                        "objective": "Sử dụng thành thạo can / can't + V nguyên mẫu cho mọi ngôi để nói khả năng, xin phép và nhờ giúp đỡ.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Nắm vững đặc điểm của động từ khuyết thiếu 'can': KHÔNG chia -s với He/She/It và theo sau LUÔN là động từ nguyên mẫu không 'to'.",
                                "Dùng 'Can you...?' (nhờ giúp đỡ) và 'Can I...?' (xin phép) lịch sự trong đời sống.",
                            ],
                            "introduction": "'Can' là một trong những động từ dễ dùng và đa năng nhất ở trình độ A1: chỉ 1 từ 'can' giúp bạn nói mình biết làm gì ('I can cook'), không biết làm gì ('I can't drive') và nhờ ai đó giúp ('Can you help me, please?').",
                            "grammar": [
                                {
                                    "title": "Động từ khuyết thiếu Can / Can't",
                                    "explanation": "'Can' giữ nguyên hình thức cho TẤT CẢ các ngôi (I, you, he, she, it, we, they). Sau 'can / can't' là động từ nguyên mẫu KHÔNG 'to'.",
                                    "formula": "(+) S + can + V  |  (-) S + can't (cannot) + V  |  (?) Can + S + V?",
                                    "usage": "1) Khả năng: She can speak English and Japanese. 2) Xin phép: Can I open the window? 3) Nhờ vả: Can you repeat that, please?",
                                    "conditions": "Thêm trạng từ mức độ ở cuối câu: very well (rất giỏi), quite well (khá tốt), a little (một chút), not at all (không chút nào).",
                                    "affirmative": ["I can swim very well.", "He can cook Vietnamese food.", "We can speak English a little."],
                                    "negative": ["She can't drive a car.", "I can't play the piano at all."],
                                    "question": ["Can you ride a motorbike? — Yes, I can. / No, I can't.", "Can you help me with this bag, please?"],
                                    "examples": [
                                        "Lan can speak English, but she can't speak French yet.",
                                        "Can I borrow your pen, please?",
                                    ],
                                    "common_mistakes": [
                                        "✗ She cans swim. -> ✓ She can swim. (KHÔNG bao giờ thêm -s vào can)",
                                        "✗ I can to cook. -> ✓ I can cook. (KHÔNG dùng 'to' sau can)",
                                        "✗ Do you can swim? -> ✓ Can you swim? (Không dùng trợ động từ Do/Does với can)",
                                    ],
                                    "comparison": "Can you swim? (hỏi khả năng) vs. Do you go swimming? (hỏi thói quen có hay đi bơi không).",
                                }
                            ],
                            "guided_practice": {
                                "title": "Kiểm tra 3 quy tắc vàng của Can",
                                "steps": [
                                    "Không thêm -s/-es (He can, She can).",
                                    "Không dùng 'to' trước động từ chính (can cook, can speak).",
                                    "Câu hỏi chỉ đảo 'Can' lên đầu (Can you...?, KHÔNG dùng Do you can).",
                                ],
                                "worked_example": "✗ Does he can play chess? -> ✓ Can he play chess?",
                            },
                            "independent_practice": {
                                "title": "Nói 2 khả năng của bạn và 1 điều bạn chưa làm được",
                                "task": "Viết 1 câu nối bằng 'but': 'I can ... and ..., but I can't ... yet.'",
                                "self_check": ["Có lỡ thêm 'to' sau 'can' hoặc thêm '-s' vào 'can' không?"],
                            },
                            "summary": [
                                "S + can / can't + V nguyên mẫu (không -s, không 'to', không dùng Do/Does).",
                                "Kết hợp mức độ: very well, quite well, a little.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp các hoạt động ở Bài 10.1 với khả năng can/can't.",
                                "next": "Bài 10.3 đọc câu chuyện cuối tuần của Nam — tổng hợp nhiều thì và kỹ năng A1.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu ĐÚNG hoàn toàn về động từ khuyết thiếu 'can':",
                                [
                                    "My sister can play the guitar very well, but she can't swim.",
                                    "My sister cans play the guitar very well, but she can't to swim.",
                                    "Does your sister can play the guitar?",
                                    "My sister can plays the guitar very well.",
                                ],
                                "My sister can play the guitar very well, but she can't swim.",
                                "'can' không chia -s và động từ theo sau luôn ở dạng nguyên mẫu không 'to'.",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp thành câu nhờ giúp đỡ lịch sự:",
                                ["Can", "you", "repeat", "that,", "please?"],
                                "Đảo 'Can' lên đầu câu trước chủ ngữ 'you', thêm 'please' cuối câu để lịch sự.",
                            ),
                            _fill(
                                "Điền 2 từ hoàn thành câu hỏi khả năng: '____ ____ speak English? — Yes, I can a little.'",
                                ["Can you"],
                                "Câu hỏi khả năng dùng 'Can you + V nguyên mẫu?' (không dùng 'Do you can').",
                                "2 từ đầu câu hỏi",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-reading-weekend",
                        "title": "Bài 10.3: Đọc hiểu — Cuối tuần của Nam (Nam's Weekend)",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu đoạn văn tổng hợp A1 (100+ từ) kết hợp Hiện tại đơn, Hiện tại tiếp diễn, can/can't và sở thích.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Đọc hiểu trôi chảy bài văn tổng hợp nhiều chủ điểm của cả 10 Units A1.",
                                "Phân biệt trong cùng một đoạn văn: thói quen cuối tuần (Present Simple) và cảnh đang diễn ra lúc viết (Present Continuous).",
                            ],
                            "introduction": "Bài đọc tổng kết này kết nối tất cả những gì bạn đã học từ Unit 1 đến Unit 10: gia đình, thời gian, ẩm thực, địa điểm, sở thích và khả năng. Hãy đọc liền mạch để cảm nhận sự tiến bộ của chính mình!",
                            "reading": {
                                "objective": "Hiểu đầy đủ thói quen cuối tuần của Nam, khả năng của các thành viên và hoạt động đang diễn ra lúc này.",
                                "context": "Bài nhật ký cuối tuần của Nam gửi người bạn qua thư ở nước ngoài.",
                                "passage": "On weekends, Nam has a relaxing routine. On Saturday mornings, he wakes up at 7:30 a.m. and goes cycling around Hoan Kiem Lake with his older brother. After cycling, they usually have a bowl of pho at a small restaurant opposite the post office. Nam loves sports — he can play football and badminton very well, but he can't swim yet. On Sunday afternoons, he often visits his grandparents and helps his grandmother in the kitchen. Right now, it is Sunday morning. Nam is sitting at a sunny café with two classmates. He is wearing a blue T-shirt, drinking iced coffee, and practicing English for his A1 test next week!",
                                "vocabulary_highlights": [
                                    "relaxing (/rɪˈlæk.sɪŋ/) — thư giãn, dễ chịu",
                                    "lake (/leɪk/) — hồ nước",
                                    "yet (/jet/) — vẫn chưa (dùng cuối câu phủ định)",
                                    "practice (/ˈpræk.tɪs/) — luyện tập",
                                ],
                                "translation_hint": "Cuối tuần Nam có lịch trình thư giãn: sáng thứ Bảy dậy lúc 7:30 đi đạp xe quanh Hồ Hoàn Kiếm cùng anh trai, rồi ăn phở ở quán nhỏ đối diện bưu điện. Nam chơi bóng đá và cầu lông rất giỏi nhưng chưa biết bơi. Chiều Chủ Nhật hay thăm ông bà và phụ bà nấu ăn. Ngay lúc này (sáng Chủ Nhật), Nam đang ngồi quán cà phê cùng 2 bạn cùng lớp, mặc áo thun xanh, uống cà phê đá và ôn thi A1 cho tuần sau.",
                            },
                            "guided_practice": {
                                "title": "Nhận diện 2 lớp thời gian trong cùng một bài đọc",
                                "steps": [
                                    "Phần 1 ('On weekends / On Saturday mornings / often'): nói thói quen -> Present Simple.",
                                    "Phần 2 ('Right now, it is Sunday morning'): nói cảnh đang diễn ra -> Present Continuous.",
                                ],
                                "worked_example": "Nam đang làm gì ngay lúc này? -> He is sitting at a café, drinking iced coffee, and practicing English.",
                            },
                            "independent_practice": {
                                "title": "Tự kiểm tra mức độ đọc hiểu A1",
                                "task": "Đọc lại toàn bài 1 lần không xem gợi ý tiếng Việt và tự đánh dấu xem bạn đã hiểu >85% bài chưa.",
                                "self_check": ["Bạn đã nhận ra mọi cấu trúc quen thuộc từ Unit 1–10 trong bài chưa?"],
                            },
                            "summary": [
                                "Ở cuối A1, bạn đã có thể đọc hiểu trôi chảy đoạn văn ~120 từ kết hợp nhiều chủ điểm thực tế.",
                                "Luôn chú ý từ khóa chuyển thì như 'On weekends' (thói quen) vs. 'Right now' (đang xảy ra).",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp đọc hiểu toàn bộ 10 Units của English A1.",
                                "next": "Bài 10.4 luyện nghe – nói lên kế hoạch gặp nhau cuối tuần.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Sáng thứ Bảy, Nam và anh trai thường làm gì sau khi đạp xe?",
                                [
                                    "Ăn phở tại một quán nhỏ đối diện bưu điện",
                                    "Đi bơi ở hồ Hoàn Kiếm",
                                    "Thăm ông bà ở ngoại thành",
                                    "Ngồi học nhóm ở thư viện",
                                ],
                                "Ăn phở tại một quán nhỏ đối diện bưu điện",
                                "Bài đọc nêu: 'After cycling, they usually have a bowl of pho at a small restaurant opposite the post office.'",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "Môn thể thao nào Nam CHƯA biết làm?",
                                ["Bơi lội (swim)", "Bóng đá (football)", "Cầu lông (badminton)", "Đạp xe (cycling)"],
                                "Bơi lội (swim)",
                                "Bài ghi rõ: 'he can play football and badminton very well, but he can't swim yet.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Ngay lúc này vào sáng Chủ Nhật, Nam đang mặc áo thun xanh và ôn tiếng Anh ở quán cà phê.",
                                True,
                                "Đúng. 'Right now, it is Sunday morning. Nam is sitting at a sunny café... wearing a blue T-shirt... practicing English.'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u10-l4-listening-speaking-weekend-plans",
                        "title": "Bài 10.4: Nghe & Nói — Rủ bạn đi chơi cuối tuần & Giao tiếp tổng hợp A1",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu lời mời cuối tuần (Let's... / How about...?) và thực hành rủ bạn, đồng ý hoặc từ chối lịch sự.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Sử dụng 2 mẫu câu rủ bạn chuẩn A1: 'Let's + V' và 'How about + V-ing / thời gian?'.",
                                "Đồng ý nhiệt tình ('Sounds great!') hoặc từ chối lịch sự có lý do ('Sorry, I can't. I have...').",
                            ],
                            "introduction": "Biết rủ bạn đi chơi, hẹn giờ và từ chối lịch sự khi bận là kỹ năng giao tiếp cốt lõi giúp bạn dùng tiếng Anh trong đời sống thật.",
                            "listening": {
                                "objective": "Nghe hiểu lời rủ ban đầu, lý do bận vào sáng thứ Bảy và lịch hẹn chốt cuối cùng.",
                                "audio_status": "tts_only",
                                "audio_note": AUDIO_NOTE,
                                "audio_text": "Hey Linh, are you free this weekend? Let's go cycling in the park on Saturday morning! Oh, sorry, I can't on Saturday morning. I have an English class from nine to eleven. No problem! How about Sunday afternoon at four o'clock? Sunday at four sounds great! Can we also get some iced tea after cycling? Sure! See you at the park gate on Sunday!",
                                "script": [
                                    "Bao: Hey Linh, are you free this weekend? Let's go cycling in the park on Saturday morning!",
                                    "Linh: Oh, sorry, I can't on Saturday morning. I have an English class from nine to eleven.",
                                    "Bao: No problem! How about Sunday afternoon at four o'clock?",
                                    "Linh: Sunday at four sounds great! Can we also get some iced tea after cycling?",
                                    "Bao: Sure! See you at the park gate on Sunday!",
                                ],
                                "key_phrases": [
                                    "Are you free this weekend? — Cuối tuần này bạn có rảnh không?",
                                    "Let's + V! — Chúng mình cùng ... đi!",
                                    "How about...? — Thế còn ... thì sao?",
                                    "Sounds great! — Nghe tuyệt đấy!",
                                ],
                                "speaker_notes": "Chú ý cấu trúc lịch sự khi từ chối: Sorry, I can't + lý do -> đối phương đề xuất giờ khác bằng 'How about...?'",
                            },
                            "speaking": {
                                "topic": "Rủ bạn đi chơi cuối tuần và thống nhất lịch hẹn",
                                "situation": "Bạn rủ một người bạn cùng lớp đi uống cà phê hoặc chơi thể thao cuối tuần này.",
                                "objective": "Thực hiện hội thoại 5–6 lượt gồm: hỏi lịch rảnh, đề xuất hoạt động, điều chỉnh giờ và chốt điểm hẹn.",
                                "useful_expressions": [
                                    "Are you free on Saturday / Sunday?",
                                    "Let's play badminton / go to a café!",
                                    "Sorry, I can't. I'm busy on Saturday.",
                                    "How about Sunday at 3:00 p.m.? — Sounds great!",
                                ],
                                "sample_dialogue": [
                                    "A: Are you free this Sunday? Let's play badminton!",
                                    "B: Sounds great! What time?",
                                    "A: How about 8:00 a.m. at the park?",
                                    "B: Perfect! See you on Sunday.",
                                ],
                                "guided_task": "Đóng vai cả Bảo và Linh trong hội thoại mẫu, nhấn giọng hào hứng ở 'Sounds great!'.",
                                "independent_task": "Mở AI Tutor (English A1, chế độ Hội thoại) và rủ AI đi chơi cuối tuần theo lịch thật của bạn.",
                                "prompts": [
                                    "Ask if your partner is free this weekend.",
                                    "Suggest an activity using 'Let's + V'.",
                                    "Agree on a final day, time, and meeting place.",
                                ],
                                "evaluation_criteria": [
                                    "Dùng đúng 'Let's + V nguyên mẫu' (không dùng 'Let's to go').",
                                    "Thống nhất rõ ngày (on), giờ (at) và địa điểm (at).",
                                ],
                                "tips": "Cụm 'Sounds great!' hoặc 'That sounds fun!' khiến bạn nghe tự nhiên hơn nhiều so với chỉ nói 'OK'.",
                            },
                            "guided_practice": {
                                "title": "So sánh 'Let's' và 'How about'",
                                "steps": [
                                    "Let's + V nguyên mẫu: 'Let's go swimming!' / 'Let's have lunch!'",
                                    "How about + Danh từ / Thời gian / V-ing: 'How about Sunday?' / 'How about going swimming?'",
                                ],
                                "worked_example": "Let's meet at 4:00. = How about meeting at 4:00?",
                            },
                            "independent_practice": {
                                "title": "Viết 2 lời rủ cuối tuần",
                                "task": "Nói to 1 câu rủ dùng 'Let's...' và 1 câu đề xuất giờ khác dùng 'How about...?'",
                                "self_check": ["Sau 'Let's' bạn có dùng nguyên mẫu không 'to' chưa?"],
                            },
                            "summary": [
                                "Rủ rê: 'Let's + V' | Đề xuất phương án khác: 'How about + time / V-ing?'",
                                "Đồng ý: 'Sounds great!' | Từ chối lịch sự: 'Sorry, I can't. I have...'",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp kỹ năng nghe – nói giao tiếp đời sống của toàn bộ cấp độ A1.",
                                "next": "Bài 10.5 viết bài tổng kết A1 giới thiệu toàn diện bản thân, cuộc sống và sở thích.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Tại sao Linh không thể đi đạp xe vào sáng thứ Bảy?",
                                [
                                    "Linh có lớp tiếng Anh từ 9 giờ đến 11 giờ sáng",
                                    "Linh phải làm thêm ca sáng tại văn phòng trung tâm",
                                    "Linh chưa biết đi xe đạp ngoài đường công viên",
                                    "Linh đi thăm ông bà ngoại ở ngoại thành cả sáng",
                                ],
                                "Linh có lớp tiếng Anh từ 9 giờ đến 11 giờ sáng",
                                "Linh nói: 'I have an English class from nine to eleven.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "Hai bạn cuối cùng chốt gặp nhau khi nào và ở đâu?",
                                ["Chiều Chủ Nhật lúc 4 giờ, tại cổng công viên", "Sáng thứ Bảy lúc 9 giờ, ở quán trà đá", "Chiều thứ Bảy lúc 4 giờ, tại thư viện", "Sáng Chủ Nhật lúc 8 giờ, tại nhà Bảo"],
                                "Chiều Chủ Nhật lúc 4 giờ, tại cổng công viên",
                                "Bảo và Linh chốt: 'Sunday afternoon at four o'clock... See you at the park gate on Sunday!'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Sau 'Let's' luôn là động từ nguyên mẫu không 'to' (ví dụ: 'Let's go cycling').",
                                True,
                                "Đúng. 'Let's' = 'Let us' + V nguyên mẫu không 'to'.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u10-l5-writing-a1-capstone",
                        "title": "Bài 10.5: Viết & Tổng kết A1 — Bức thư giới thiệu cuộc sống của bạn",
                        "skill_focus": "writing",
                        "objective": "Viết bức thư/email ngắn 8–10 câu tổng hợp toàn bộ chủ điểm A1 (bản thân, gia đình, thói quen, khu phố, sở thích và khả năng).",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Viết trọn vẹn một email thân mật (Chào mở đầu -> 2 đoạn thân ngắn -> Câu hỏi kết -> Ký tên).",
                                "Tổng hợp trơn tru To Be, Present Simple, There is/are, can/can't và các giới từ at/on/in.",
                            ],
                            "introduction": "Chúc mừng bạn đã đi đến bài học cuối cùng (Bài 50/50) của chương trình English A1! Bài viết tổng kết này giúp bạn ghép mọi mảnh ghép từ Unit 1 đến Unit 10 thành một email hoàn chỉnh gửi cho người bạn quốc tế.",
                            "writing": {
                                "objective": "Viết email 8–10 câu gửi một người bạn qua thư (pen pal) giới thiệu bản thân, cuộc sống hằng ngày và sở thích cuối tuần.",
                                "prompt": "Viết một email ngắn (8–10 câu) cho người bạn quốc tế mới quen gồm: (1) thông tin cá nhân & gia đình/khu phố, (2) lịch sinh hoạt & món ăn yêu thích, (3) sở thích cuối tuần & khả năng của bạn, và 1 câu hỏi lại bạn ấy.",
                                "instructions": "Sử dụng đầy đủ: lời chào email, ít nhất 4 cấu trúc ngữ pháp A1 khác nhau (To Be, Present Simple, There is/are, can/can't) và lời chào kết thư.",
                                "structure": [
                                    "Mở thư: Dear [Name], / Hi [Name],",
                                    "Đoạn 1 (Bản thân, gia đình & nơi ở — 3–4 câu): Tên, quốc tịch, nghề nghiệp, gia đình, khu phố.",
                                    "Đoạn 2 (Thói quen, sở thích & khả năng — 4–5 câu): Một ngày thường, món yêu thích, hoạt động cuối tuần và 1 điều bạn làm tốt (can).",
                                    "Kết thư (1–2 câu): What about you? Please write back soon! Best wishes, [Your Name].",
                                ],
                                "key_language": [
                                    "Dear ..., / Best wishes,",
                                    "I am ... from ... There are ... people in my family.",
                                    "On weekdays, I usually ... On weekends, I love ...",
                                    "I can ... very well, but I can't ... yet.",
                                ],
                                "sample_answer": "Hi Alex, My name is Minh, and I am a twenty-one-year-old student from Hanoi, Vietnam. There are four people in my family, and we live in a quiet neighborhood near a big park. On weekdays, I usually wake up at 6:30 a.m., have some bread for breakfast, and go to university by bus. My favorite food is beef noodles because it is warm and delicious. In my free time, I love playing badminton and listening to English songs. I can cook simple Vietnamese dishes very well, and now I am studying English every day! What about you? What do you do on weekends? Best wishes, Minh.",
                                "rubric": [
                                    "Đủ bố cục email thân mật (Mở thư – 2 đoạn rõ ý – Câu hỏi tương tác – Kết thư).",
                                    "Dùng chính xác ít nhất 4 mảng ngữ pháp A1 (To Be, Present Simple, There is/are, can/can't hoặc Present Continuous).",
                                    "Không mắc lỗi cơ bản về viết hoa, mạo từ a/an, giới từ at/on/in và cụm cố định (go home, on foot, listen to).",
                                ],
                            },
                            "guided_practice": {
                                "title": "Danh sách rà soát 5 điểm vàng trước khi hoàn thành A1",
                                "steps": [
                                    "1. To Be: mọi câu không có động từ thường đều có am/is/are.",
                                    "2. Hiện tại đơn: ngôi He/She/It có -s/-es; sau doesn't/can dùng V nguyên mẫu.",
                                    "3. Giới từ: at + giờ/night, on + thứ/ngày/foot, in + tháng/buổi.",
                                    "4. Danh từ: không thêm -s vào rice/bread/water; luôn có -s với parents/jeans/glasses.",
                                    "5. Chính tả & viết hoa: 'I', tên riêng, tên thứ/tháng/quốc gia.",
                                ],
                                "worked_example": "Rà soát xong 5 điểm trên là bạn đã đạt độ chính xác chuẩn CEFR A1!",
                            },
                            "independent_practice": {
                                "title": "Viết Email tổng kết A1 & làm Final A1 Assessment",
                                "task": "Hoàn thành email 8–10 câu của bạn vào ô Luyện viết, sau đó làm Bài kiểm tra cuối cấp (Final Assessment) của English A1.",
                                "self_check": ["Bạn đã viết trơn tru đủ 8–10 câu về cuộc sống của chính mình chưa?"],
                            },
                            "summary": [
                                "Bạn đã hoàn tất 10 Units (50 bài học) bao phủ trọn vẹn khung năng lực CEFR A1.",
                                "Sẵn sàng làm Final Assessment A1 (>= 70%) để bước lên English A2 (Elementary)!",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp toàn bộ 10 Units của English A1 Master Curriculum.",
                                "next": "Chuyển tiếp sang English A2 (Unit 1: Personal Experiences & Past Simple) — kể chuyện quá khứ và mở rộng diễn đạt.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu kết hợp ĐÚNG cả 3 mảng ngữ pháp A1 (There are, Present Simple, can):",
                                [
                                    "There are four people in my family; my mother cooks well, and I can speak English a little.",
                                    "Have four people in my family; my mother cook well, and I can to speak English.",
                                    "There is four people in my family; my mother cooking well, and I cans speak English.",
                                    "There are four peoples in my family; my mother cooks well, and I can speaking English.",
                                ],
                                "There are four people in my family; my mother cooks well, and I can speak English a little.",
                                "'There are four people' (số nhiều, people không thêm -s), 'my mother cooks' (ngôi 3 số ít), 'can speak' (V nguyên mẫu).",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp thành câu rủ bạn cuối tuần chuẩn xác:",
                                ["Let's", "go", "swimming", "on", "Sunday", "morning!"],
                                "Cấu trúc 'Let's + V nguyên mẫu (go swimming)' + 'on' trước cụm ngày có thứ.",
                            ),
                            _fill(
                                "Điền 1 động từ đúng: 'How about ____ (go) to the coffee shop after class?'",
                                ["going"],
                                "Sau giới từ 'about' trong 'How about...?', động từ phải ở dạng V-ing ('going').",
                                "Dạng V-ing của go",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "Chọn câu hỏi khả năng ĐÚNG chuẩn:",
                        ["Can your brother play the guitar?", "Does your brother can play the guitar?", "Can your brother plays the guitar?", "Can your brother to play the guitar?"],
                        "Can your brother play the guitar?",
                        "Câu hỏi với 'Can' đảo 'Can' lên đầu và giữ nguyên mẫu 'play'.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "Cụm động từ nào ĐÚNG với hoạt động thể thao?",
                        ["go cycling & do yoga", "play cycling & play yoga", "do cycling & go yoga", "go badminton & play yoga"],
                        "go cycling & do yoga",
                        "cycling (V-ing ngoài trời) đi với 'go'; yoga (rèn luyện cá nhân) đi với 'do'.",
                        "vocabulary_practice",
                        15,
                    ),
                    _fill(
                        "Điền 1 từ: 'I love listening ____ English podcasts in my free time.'",
                        ["to"],
                        "Động từ 'listen' luôn đi kèm giới từ 'to' trước tân ngữ.",
                        "Giới từ 2 chữ cái",
                        15,
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "Chọn câu trả lời phù hợp nhất khi nhân viên cửa hàng hỏi 'Can I help you?' và bạn chỉ muốn xem qua:",
                ["I'm just looking, thank you.", "I only look around here.", "No, please go away now.", "I'll buy this shirt right now."],
                "I'm just looking, thank you.",
                "'I'm just looking, thank you' là cách trả lời tự nhiên và lịch sự nhất khi bạn chỉ xem đồ.",
                "multiple_choice",
                15,
            ),
            _mcq(
                "Chọn câu đúng thì Hiện tại tiếp diễn:",
                [
                    "Look! They are playing badminton in the park.",
                    "Look! They playing badminton in the park.",
                    "Look! They play badminton in the park right now.",
                    "Look! They are play badminton in the park.",
                ],
                "Look! They are playing badminton in the park.",
                "'Look!' báo hiệu hành động đang xảy ra -> 'are playing'.",
                "grammar_practice",
                15,
            ),
            _fill(
                "Điền 1 từ: 'She can cook well, ____ she can't swim yet.' (liên từ tương phản)",
                ["but"],
                "Dùng liên từ 'but' (nhưng) để nối 2 vế trái ngược nhau.",
                "3 chữ cái",
                15,
            ),
            _order(
                "Sắp xếp thành câu hỏi giá tiền số nhiều:",
                ["How", "much", "are", "these", "white", "sneakers?"],
                "'sneakers' số nhiều ở gần dùng 'How much are these...?'",
                15,
            ),
        ],
    },
]

# 10-question comprehensive A1 Final Assessment spanning all 10 Units & 4 skills
EN_A1_FINAL_ASSESSMENT: list[dict] = [
    _mcq(
        "[Unit 1] Chọn cặp chào hỏi – giới thiệu đúng hoàn toàn lúc 9:00 sáng:",
        [
            "Good morning! I am Linh, and I am a new student.",
            "Good night! I Linh, and I a new student.",
            "Good morning! I am Linh, and I am new student.",
            "Good afternoon! I'm Linh, and Yes, I'm.",
        ],
        "Good morning! I am Linh, and I am a new student.",
        "9 giờ sáng dùng Good morning; luôn có động từ To Be 'am' và mạo từ 'a' trước 'new student'.",
        "grammar_practice",
        20,
    ),
    _mcq(
        "[Unit 2] Chọn câu đúng về quốc gia, quốc tịch và nghề nghiệp:",
        [
            "Kenji is from Japan. He is Japanese, and he is an engineer.",
            "Kenji is from Japanese. He is Japan, and he is a engineer.",
            "Kenji is Japan. He is from Japanese, and he is engineer.",
            "Kenji from Japan. He is Japanese, and she is an engineer.",
        ],
        "Kenji is from Japan. He is Japanese, and he is an engineer.",
        "'from + Country (Japan)', 'be + Nationality (Japanese)', đại từ 'he' và 'be + an engineer' (có mạo từ 'an' trước nguyên âm).",
        "vocabulary_practice",
        20,
    ),
    _fill(
        "[Unit 3] Điền 2 giới từ thời gian (cách nhau 1 dấu cách): 'Our exam is ____ Friday ____ 8:30 a.m.'",
        ["on at"],
        "Thứ dùng 'on' (on Friday), giờ cụ thể dùng 'at' (at 8:30 a.m.).",
        "2 giới từ trong bộ at/on/in, cách nhau 1 dấu cách",
        20,
    ),
    _mcq(
        "[Unit 4] Chọn câu đúng về gia đình với 'doesn't have' và sở hữu cách:",
        [
            "Minh's sister doesn't have a car, but she has a motorbike.",
            "Minh's sister doesn't has a car, but she have a motorbike.",
            "The sister of Minh don't have a car, but she has a motorbike.",
            "Minh sister doesn't have a car, but she is have a motorbike.",
        ],
        "Minh's sister doesn't have a car, but she has a motorbike.",
        "Sở hữu cách 'Minh's sister', phủ định 'doesn't have' (nguyên mẫu), khẳng định 'she has'.",
        "grammar_practice",
        20,
    ),
    _mcq(
        "[Unit 5] Chọn câu chia Hiện tại đơn & trạng từ tần suất đúng:",
        [
            "She is always on time and usually goes home at 5:30 p.m.",
            "She always is on time and usually go to home at 5:30 p.m.",
            "She is always on time and goes usually home at 5:30 p.m.",
            "She always on time and usually goes to home at 5:30 p.m.",
        ],
        "She is always on time and usually goes home at 5:30 p.m.",
        "'always' đứng sau To Be ('is always'), 'usually' đứng trước động từ thường ('usually goes'), và 'go home' không có 'to'.",
        "grammar_practice",
        20,
    ),
    _mcq(
        "[Unit 6] Ở quán cà phê, câu gọi món nào lịch sự và đúng ngữ pháp?",
        [
            "I'd like a glass of orange juice and some bread, please.",
            "I want any orange juice and two breads.",
            "I like some orange juice and a breads right now.",
            "Would you like me a orange juice?",
        ],
        "I'd like a glass of orange juice and some bread, please.",
        "Gọi món lịch sự dùng 'I'd like' + 'a glass of' / 'some bread' (không đếm được).",
        "vocabulary_practice",
        20,
    ),
    _mcq(
        "[Unit 7] Chọn câu miêu tả phòng ngủ ĐÚNG:",
        [
            "There is a wooden desk between the bed and the window.",
            "Have a wooden desk between the bed and the window.",
            "There are a wooden desk next the window.",
            "There isn't any desk between the window.",
        ],
        "There is a wooden desk between the bed and the window.",
        "Sự tồn tại số ít dùng 'There is'; nằm giữa 2 vật dùng 'between A and B'.",
        "grammar_practice",
        20,
    ),
    _order(
        "[Unit 8] Sắp xếp câu chỉ đường chuẩn xác:",
        ["Go", "straight", "ahead", "and", "turn", "left", "at", "the", "bank."],
        "Câu mệnh lệnh bắt đầu bằng V nguyên mẫu ('Go straight ahead', 'turn left') + 'at' trước điểm mốc.",
        20,
    ),
    _mcq(
        "[Unit 9] Chọn câu ĐÚNG phân biệt thói quen vs. hành động đang xảy ra:",
        [
            "Nam usually wears jeans, but right now he is wearing a white shirt.",
            "Nam usually is wearing jeans, but right now he wears a white shirt.",
            "Nam usually wear jeans, but right now he wearing a white shirt.",
            "Nam is usually wear jeans, but right now he is wear a white shirt.",
        ],
        "Nam usually wears jeans, but right now he is wearing a white shirt.",
        "'usually' dùng Present Simple ('wears'); 'right now' dùng Present Continuous ('is wearing').",
        "grammar_practice",
        20,
    ),
    _mcq(
        "[Unit 10] Đọc đoạn ngắn: 'Hoa can speak English and play badminton very well, but she can't swim. On Sundays, she loves going cycling.' — Câu nào ĐÚNG?",
        [
            "Hoa plays badminton well and enjoys cycling on Sundays.",
            "Hoa swims very well and goes cycling on Saturdays.",
            "Hoa speaks French well, but she can't play badminton.",
            "Hoa plays cycling every morning and loves swimming.",
        ],
        "Hoa plays badminton well and enjoys cycling on Sundays.",
        "Đoạn văn nêu rõ Hoa chơi cầu lông rất giỏi, chưa biết bơi và thích đi đạp xe vào Chủ Nhật.",
        "reading_comprehension",
        20,
    ),
]
