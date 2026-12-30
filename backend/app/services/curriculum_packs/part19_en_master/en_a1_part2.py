"""English A1 Master Curriculum — Part 2 (Modules 3-4, Units 5-8, 20 full lessons).

Preserves legacy slugs `en-a1-daily-routine-present-simple` (Unit 5) and
`en-a1-listening-coffee-shop` (Unit 6) so existing learner progress is preserved.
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

EN_A1_MODULES_3_4: list[dict] = [
    # =========================================================================
    # MODULE 3: DAILY ROUTINES & FOOD CULTURE (UNITS 5–6)
    # =========================================================================
    {
        "title": "Chương 3: Thói quen hằng ngày & Ẩm thực",
        "description": "Làm chủ thì Hiện tại đơn với động từ thường, trạng từ tần suất, từ vựng đồ ăn thức uống và giao tiếp gọi món tại quán cà phê/nhà hàng.",
        "objectives": [
            "Miêu tả thói quen sinh hoạt hằng ngày dùng thì Hiện tại đơn (V / V-s/es, don't/doesn't, Do/Does).",
            "Sử dụng trạng từ tần suất (always, usually, sometimes, never) đúng vị trí trong câu.",
            "Gọi đồ ăn, đồ uống lịch sự bằng 'I'd like...' / 'Can I have...?' và dùng some/any cơ bản.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 5: DAILY ROUTINES & PRESENT SIMPLE
            # -----------------------------------------------------------------
            {
                "title": "Unit 5: Daily Routines & Present Simple",
                "description": "Động từ sinh hoạt hằng ngày, thì Hiện tại đơn ngôi thứ 3 số ít, trạng từ tần suất và thời gian biểu trong ngày.",
                "lessons": [
                    {
                        "slug": "en-a1-u5-l1-daily-actions-vocab",
                        "title": "Bài 5.1: Động từ thói quen hằng ngày & Cụm từ cố định",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng đúng các cụm động từ sinh hoạt hằng ngày (wake up, brush my teeth, have breakfast, go to work/school).",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt các cụm động từ dễ nhầm: wake up vs. get up, go to work vs. go home (không có 'to').",
                                "Dùng đúng động từ đi kèm bữa ăn: have breakfast / have lunch / have dinner.",
                            ],
                            "introduction": "Để kể về một ngày bình thường của bạn, bạn không học từng từ rời mà học theo cụm động từ cố định (collocations). Ví dụ: người bản xứ nói 'have breakfast' và 'go home' (không nói 'go to home').",
                            "vocabulary": [
                                {
                                    "word": "wake up / get up",
                                    "reading": "/weɪk ʌp/ — /ɡet ʌp/",
                                    "pos": "phrasal verb",
                                    "meaning": "tỉnh giấc (mở mắt) / thức dậy (ra khỏi giường)",
                                    "example": "I wake up at 6:00 a.m. and get up at 6:15.",
                                    "example_vi": "Tôi tỉnh giấc lúc 6 giờ sáng và ra khỏi giường lúc 6 giờ 15.",
                                    "collocations": ["wake up early", "get up late"],
                                    "context": "Cặp cụm động từ mở đầu mọi bài kể về thói quen buổi sáng.",
                                    "common_mistake": "Quên giới từ 'up' hoặc dùng nhầm 'open my eyes' thay cho 'wake up'.",
                                    "confusable_with": "wake up (tỉnh ngủ) vs. get up (rời khỏi giường).",
                                },
                                {
                                    "word": "have breakfast",
                                    "reading": "/hæv ˈbrek.fəst/",
                                    "pos": "verb phrase",
                                    "meaning": "ăn sáng",
                                    "example": "I usually have breakfast with my family at 7:00.",
                                    "example_vi": "Tôi thường ăn sáng cùng gia đình lúc 7 giờ.",
                                    "collocations": ["have lunch", "have dinner", "have a quick breakfast"],
                                    "context": "Không dùng mạo từ 'a/the' trước tên bữa ăn khi nói chung (have breakfast, NOT have the breakfast).",
                                    "common_mistake": "Viết 'eat the breakfast' hoặc 'have a breakfast' (khi không có tính từ đứng trước).",
                                },
                                {
                                    "word": "go to work / go home",
                                    "reading": "/ɡoʊ tuː wɝːk/ — /ɡoʊ hoʊm/",
                                    "pos": "verb phrase",
                                    "meaning": "đi làm / về nhà",
                                    "example": "I go to work at 8:00 a.m. and go home at 5:30 p.m.",
                                    "example_vi": "Tôi đi làm lúc 8 giờ sáng và về nhà lúc 5 giờ 30 chiều.",
                                    "collocations": ["go to school", "go to bed", "get home"],
                                    "context": "'home' là trạng từ chỉ hướng nên KHÔNG có 'to' trước nó.",
                                    "common_mistake": "Nói 'go to home' -> ✓ Đúng phải là 'go home'.",
                                },
                                {
                                    "word": "take a shower",
                                    "reading": "/teɪk ə ˈʃaʊ.ɚ/",
                                    "pos": "verb phrase",
                                    "meaning": "tắm vòi sen",
                                    "example": "I take a shower before dinner.",
                                    "example_vi": "Tôi tắm vòi sen trước bữa tối.",
                                    "collocations": ["take a quick shower", "have a shower (Anh-Anh)"],
                                    "context": "Cụm từ tự nhiên nhất trong tiếng Anh-Mỹ (Anh-Anh dùng 'have a shower').",
                                    "common_mistake": "Dịch thẳng từ tiếng Việt thành 'bath myself' hoặc 'wash shower'.",
                                },
                                {
                                    "word": "go to bed",
                                    "reading": "/ɡoʊ tuː bed/",
                                    "pos": "verb phrase",
                                    "meaning": "đi ngủ (lên giường ngủ)",
                                    "example": "On weekdays, I go to bed at 10:30 p.m.",
                                    "example_vi": "Vào các ngày trong tuần, tôi đi ngủ lúc 10 giờ 30 tối.",
                                    "collocations": ["go to bed early", "go to bed late"],
                                    "context": "Không dùng 'the' trong cụm cố định 'go to bed' khi chỉ hành động đi ngủ.",
                                    "common_mistake": "Viết 'go to the bed' hoặc nhầm với 'go to sleep' (chìm vào giấc ngủ).",
                                },
                            ],
                            "guided_practice": {
                                "title": "Sắp xếp chuỗi 5 hoạt động từ sáng đến tối",
                                "steps": [
                                    "Sáng: wake up -> get up -> brush my teeth -> have breakfast -> go to work/school.",
                                    "Chiều/Tối: go home -> take a shower -> have dinner -> study English -> go to bed.",
                                ],
                                "worked_example": "I get up at 6:30, have breakfast at 7:00, and go to school at 7:30.",
                            },
                            "independent_practice": {
                                "title": "Kể 4 mốc sinh hoạt của riêng bạn",
                                "task": "Nói thành tiếng 4 câu về sáng – trưa – chiều – tối của bạn kèm mốc giờ chính xác (at ...).",
                                "self_check": ["Có lỡ viết 'go to home' thay vì 'go home' không?"],
                            },
                            "summary": [
                                "Cụm cố định KHÔNG có 'to/the': go home, go to bed, have breakfast/lunch/dinner.",
                                "Phân biệt wake up (tỉnh giấc) với get up (ra khỏi giường).",
                            ],
                            "knowledge_connection": {
                                "previous": "Gắn mốc giờ và giới từ 'at' ở Unit 3 vào các hành động hằng ngày.",
                                "next": "Bài 5.2 dạy cách chia thì Hiện tại đơn (Present Simple) và trạng từ tần suất.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn cụm động từ ĐÚNG để nói 'Tôi về nhà lúc 6 giờ chiều':",
                                ["I go home at 6:00 p.m.", "I go to home at 6:00 p.m.", "I go to the home at 6:00 p.m.", "I going home at 6:00 p.m."],
                                "I go home at 6:00 p.m.",
                                "Trước 'home' không dùng giới từ 'to' hay mạo từ 'the': luôn là 'go home'.",
                                "vocabulary_practice",
                            ),
                            _match(
                                "Nối cụm tiếng Anh với nghĩa tiếng Việt tương ứng:",
                                {
                                    "wake up": "tỉnh giấc",
                                    "have breakfast": "ăn sáng",
                                    "take a shower": "tắm vòi sen",
                                    "go to bed": "đi ngủ",
                                },
                                "Học theo cụm động từ giúp bạn nói tiếng Anh tự nhiên và không sai giới từ.",
                            ),
                            _fill(
                                "Điền 1 động từ phù hợp: 'I usually ____ a shower at 6:30 p.m.'",
                                ["take", "have"],
                                "Ta dùng 'take a shower' (Anh-Mỹ) hoặc 'have a shower' (Anh-Anh).",
                                "take hoặc have",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-daily-routine-present-simple",
                        "title": "Bài 5.2: Thì Hiện tại đơn (Present Simple) & Trạng từ tần suất",
                        "skill_focus": "grammar",
                        "objective": "Chia chính xác động từ thì Hiện tại đơn (đặc biệt ngôi thứ 3 số ít -s/-es), phủ định don't/doesn't và vị trí trạng từ tần suất.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Thêm đúng đuôi -s / -es / -ies cho động từ ngôi thứ 3 số ít (works, watches, studies, goes).",
                                "Đặt câu phủ định (don't / doesn't + V) và câu hỏi (Do / Does + S + V?).",
                                "Đặt đúng vị trí trạng từ tần suất: TRƯỚC động từ thường, SAU động từ To Be.",
                            ],
                            "introduction": "Thì Hiện tại đơn là thì quan trọng nhất ở trình độ A1 để nói về thói quen, lịch trình và sự thật hiển nhiên. Điểm dễ sai nhất là quên thêm -s/-es với He/She/It hoặc quên đưa động từ về nguyên mẫu sau doesn't/Does.",
                            "grammar": [
                                {
                                    "title": "Thì Hiện tại đơn với động từ thường & Trạng từ tần suất",
                                    "explanation": "Với I/You/We/They giữ nguyên động từ. Với He/She/It thêm -s (works), thêm -es sau o/ch/sh/s/x (goes, watches), đổi phụ âm + y thành -ies (studies). Trạng từ tần suất (always 100% -> usually -> often -> sometimes -> never 0%) đứng trước động từ thường nhưng đứng sau To Be.",
                                    "formula": "(+) S + V / V(s/es)  |  (-) S + don't/doesn't + V  |  (?) Do/Does + S + V?",
                                    "usage": "Diễn tả thói quen lặp lại hằng ngày, sở thích và sự thật chung.",
                                    "conditions": "Dấu hiệu nhận biết: every day, on Mondays, always, usually, often, sometimes, never.",
                                    "affirmative": ["I usually walk to school.", "She goes to work at 8:00 a.m.", "Nam studies English every evening."],
                                    "negative": ["They don't drink coffee at night.", "He doesn't watch TV on weekdays."],
                                    "question": ["Do you exercise in the morning? — Yes, I do.", "Does she work on Saturdays? — No, she doesn't."],
                                    "examples": [
                                        "She is always on time. (Sau To Be)",
                                        "She always arrives on time. (Trước động từ thường)",
                                    ],
                                    "common_mistakes": [
                                        "✗ He go to work at 8. -> ✓ He goes to work at 8. (Quên -es với He)",
                                        "✗ Does she works here? -> ✓ Does she work here? (Đã có Does thì động từ giữ nguyên mẫu)",
                                        "✗ I drink always tea. -> ✓ I always drink tea. (Trạng từ tần suất đứng trước động từ thường)",
                                    ],
                                    "comparison": "To Be + Frequency Adverb ('He is never late') vs. Frequency Adverb + Action Verb ('He never comes late').",
                                }
                            ],
                            "guided_practice": {
                                "title": "Quy tắc chính tả thêm -s/-es/-ies",
                                "steps": [
                                    "Đa số động từ: thêm -s (work -> works, play -> plays).",
                                    "Kết thúc bằng -o, -ch, -sh, -s, -x: thêm -es (go -> goes, watch -> watches, brush -> brushes).",
                                    "Kết thúc bằng phụ âm + y: đổi y -> ies (study -> studies, try -> tries).",
                                ],
                                "worked_example": "study -> She studies | play (nguyên âm a + y) -> He plays.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu về thói quen của người thân",
                                "task": "Chọn 1 người thân (bố/mẹ/bạn thân) và viết 2 câu khẳng định + 1 câu phủ định ở ngôi thứ 3 số ít có dùng trạng từ tần suất.",
                                "self_check": [
                                    "Động từ khẳng định đã chia -s/-es/-ies đúng chưa?",
                                    "Động từ sau 'doesn't' đã bỏ -s/-es chưa?",
                                ],
                            },
                            "summary": [
                                "He/She/It: (+) V-s/es/ies | (-) doesn't + V nguyên mẫu | (?) Does + S + V nguyên mẫu?",
                                "Vị trí trạng từ tần suất: SAU To Be, TRƯỚC động từ thường.",
                            ],
                            "knowledge_connection": {
                                "previous": "Áp dụng trực tiếp các cụm động từ sinh hoạt ở Bài 5.1 vào câu ngôi 1 và ngôi 3.",
                                "next": "Bài 5.3 đọc một ngày điển hình của một bác sĩ trẻ để thấy Hiện tại đơn trong ngữ cảnh thật.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu chia thì Hiện tại đơn ĐÚNG hoàn toàn:",
                                [
                                    "She studies English every evening and never goes to bed late.",
                                    "She studys English every evening and goes never to bed late.",
                                    "She study English every evening and never go to bed late.",
                                    "She studies English every evening and doesn't goes to bed late.",
                                ],
                                "She studies English every evening and never goes to bed late.",
                                "'study' -> 'studies' (phụ âm d + y -> ies); trạng từ 'never' đứng trước động từ thường 'goes'.",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp thành câu có trạng từ tần suất đúng vị trí:",
                                ["He", "is", "always", "on", "time", "for", "class."],
                                "Trạng từ tần suất 'always' đứng ngay SAU động từ To Be 'is'.",
                            ),
                            _fill(
                                "Chia động từ trong ngoặc: 'Does your brother ____ (watch) TV after dinner?'",
                                ["watch"],
                                "Trong câu hỏi đã có trợ động từ 'Does', động từ chính giữ nguyên mẫu 'watch'.",
                                "Nguyên mẫu không chia -es",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u5-l3-reading-typical-day",
                        "title": "Bài 5.3: Đọc hiểu — Một ngày làm việc của y tá Hương",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài văn mô tả lịch trình hằng ngày ở ngôi thứ 3 số ít và nắm bắt trình tự thời gian.",
                        "estimated_minutes": 15,
                        "content": {
                            "learning_objectives": [
                                "Đọc hiểu chuỗi hoạt động theo thứ tự thời gian (First, Then, After work, Before bed).",
                                "Nhận diện động từ ngôi thứ 3 số ít và trạng từ tần suất trong đoạn văn thực tế.",
                            ],
                            "introduction": "Bài đọc này kể về một ngày làm việc bận rộn của chị Hương — một điều dưỡng viên tại bệnh viện. Hãy chú ý cách dùng từ nối trình tự thời gian và động từ thêm -s/-es.",
                            "reading": {
                                "objective": "Xác định mốc giờ làm việc, thói quen ăn uống và hoạt động buổi tối của chị Hương.",
                                "context": "Chuyên mục 'A Day in the Life' trên tạp chí tiếng Anh cho người mới bắt đầu.",
                                "passage": "Huong is a nurse at a busy hospital in Ho Chi Minh City. On weekdays, she always wakes up at 5:30 a.m. She takes a quick shower and has a light breakfast of bread and warm milk. She rides her motorbike to work at 6:30 a.m. At the hospital, she checks patients and helps doctors all morning. She usually has lunch in the canteen at 12:15 p.m. After work, she goes home at 5:00 p.m., cooks dinner, and calls her parents. She never drinks coffee in the evening because she likes to sleep early at 10:00 p.m.",
                                "vocabulary_highlights": [
                                    "light breakfast — bữa sáng nhẹ",
                                    "patient (/ˈpeɪ.ʃənt/) — bệnh nhân",
                                    "canteen (/kænˈtiːn/) — căng-tin, nhà ăn tập thể",
                                    "because (/bɪˈkɑːz/) — bởi vì",
                                ],
                                "translation_hint": "Hương là y tá ở TP.HCM. Ngày thường chị luôn dậy lúc 5:30, tắm nhanh, ăn sáng nhẹ (bánh mì và sữa ấm), chạy xe máy đi làm lúc 6:30. Buổi trưa ăn ở căng-tin lúc 12:15. Chiều 5:00 về nhà nấu ăn, gọi bố mẹ. Chị không bao giờ uống cà phê tối và ngủ sớm lúc 10:00.",
                            },
                            "guided_practice": {
                                "title": "Đọc hiểu quan hệ nguyên nhân với 'because'",
                                "steps": [
                                    "Tìm từ 'because' trong câu hỏi 'Why...?' (Tại sao...?).",
                                    "Phần đứng ngay sau 'because' chính là lý do trực tiếp.",
                                ],
                                "worked_example": "Why does Huong never drink coffee in the evening? -> Because she likes to sleep early at 10:00 p.m.",
                            },
                            "independent_practice": {
                                "title": "Gạch chân 5 động từ ngôi thứ 3 trong bài",
                                "task": "Đọc lại đoạn văn và tự nhẩm lại 5 động từ chia -s/-es của chị Hương (wakes, takes, has, rides, goes...).",
                                "self_check": ["Bạn đã hiểu vì sao 'have' đổi thành 'has' và 'go' đổi thành 'goes' chưa?"],
                            },
                            "summary": [
                                "Từ nối trình tự (On weekdays, At the hospital, After work) giúp bài kể lịch trình mạch lạc.",
                                "'because' giới thiệu lý do trực tiếp cho câu hỏi 'Why?'.",
                            ],
                            "knowledge_connection": {
                                "previous": "Áp dụng toàn bộ cụm từ sinh hoạt (5.1) và Present Simple (5.2) vào bài đọc thực tế.",
                                "next": "Bài 5.4 luyện nghe – nói phỏng vấn về thói quen hằng ngày.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chị Hương đi làm bằng phương tiện gì và lúc mấy giờ?",
                                ["Đi xe máy lúc 6:30 sáng", "Đi xe buýt lúc 6:30 sáng", "Đi xe máy lúc 5:30 sáng", "Đi bộ lúc 6:15 sáng"],
                                "Đi xe máy lúc 6:30 sáng",
                                "Bài đọc nêu: 'She rides her motorbike to work at 6:30 a.m.'",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "Tại sao chị Hương không bao giờ uống cà phê vào buổi tối?",
                                [
                                    "Vì chị thích đi ngủ sớm lúc 10 giờ tối",
                                    "Vì chị không thích vị cà phê",
                                    "Vì căng-tin đóng cửa buổi tối",
                                    "Vì bác sĩ không cho phép",
                                ],
                                "Vì chị thích đi ngủ sớm lúc 10 giờ tối",
                                "Câu cuối ghi rõ: 'She never drinks coffee in the evening because she likes to sleep early at 10:00 p.m.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Chị Hương thường ăn trưa ở nhà lúc 12:15.",
                                False,
                                "Sai. Chị Hương thường ăn trưa ở căng-tin bệnh viện ('in the canteen at 12:15 p.m.').",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u5-l4-listening-speaking-routine-interview",
                        "title": "Bài 5.4: Nghe & Nói — Hỏi đáp về lịch sinh hoạt hằng ngày",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu hội thoại hỏi đáp về giờ thức dậy, thói quen cuối tuần và thực hành phỏng vấn bạn học.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Nghe bắt tần suất (always, usually, sometimes, never) và mốc giờ trong câu trả lời.",
                                "Đặt câu hỏi 'What time do you...?' và 'How often do you...?' tự nhiên.",
                            ],
                            "introduction": "Hãy nghe cuộc trò chuyện giữa Khoa và Emma về thói quen ngày thường so với cuối tuần, sau đó tự luyện hỏi – đáp 4 lượt.",
                            "listening": {
                                "objective": "Nghe chính xác giờ dậy, cách đi làm và hoạt động buổi tối của Emma.",
                                "audio_status": "tts_only",
                                "audio_note": AUDIO_NOTE,
                                "audio_text": "Emma, what time do you usually get up on weekdays? I usually get up at seven o'clock. Do you drive to work? No, I don't. I always take the bus because traffic is busy. What do you do in the evening? I cook dinner at six thirty, and I sometimes go to the gym. On Sundays, I never wake up early!",
                                "script": [
                                    "Khoa: Emma, what time do you usually get up on weekdays?",
                                    "Emma: I usually get up at seven o'clock.",
                                    "Khoa: Do you drive to work?",
                                    "Emma: No, I don't. I always take the bus because traffic is busy.",
                                    "Khoa: What do you do in the evening?",
                                    "Emma: I cook dinner at six thirty, and I sometimes go to the gym. On Sundays, I never wake up early!",
                                ],
                                "key_phrases": [
                                    "What time do you usually...? — Bạn thường ... lúc mấy giờ?",
                                    "take the bus — đi xe buýt",
                                    "traffic is busy — giao thông đông đúc",
                                ],
                                "speaker_notes": "Chú ý sự tương phản giữa ngày thường (usually 7:00) và Chủ Nhật (never wake up early).",
                            },
                            "speaking": {
                                "topic": "Phỏng vấn thói quen hằng ngày",
                                "situation": "Bạn và một người bạn quốc tế trao đổi xem một ngày bình thường của nhau diễn ra thế nào.",
                                "objective": "Hỏi và trả lời ít nhất 3 câu hỏi về giờ dậy, cách đi học/đi làm và hoạt động buổi tối.",
                                "useful_expressions": [
                                    "What time do you usually get up?",
                                    "I usually ... at ...",
                                    "Do you walk / take the bus to work?",
                                    "In the evening, I sometimes ...",
                                ],
                                "sample_dialogue": [
                                    "A: What time do you usually get up?",
                                    "B: I usually get up at 6:30 a.m. What about you?",
                                    "A: I get up at 7:00. What do you do in the evening?",
                                    "B: I study English and sometimes watch a movie.",
                                ],
                                "guided_task": "Trả lời to 3 câu hỏi của Khoa bằng lịch trình thật của chính bạn.",
                                "independent_task": "Nói liền mạch 45 giây mô tả ngày thường vs. Chủ Nhật của bạn dùng ít nhất 3 trạng từ tần suất.",
                                "prompts": [
                                    "Say what time you wake up and have breakfast.",
                                    "Explain how you go to school or work.",
                                    "Compare one weekday habit with one Sunday habit.",
                                ],
                                "evaluation_criteria": [
                                    "Đặt đúng trạng từ tần suất trước động từ thường.",
                                    "Dùng đúng giới từ 'at' cho giờ và 'on' cho thứ.",
                                ],
                                "tips": "Dùng 'because' thêm 1 lý do ngắn giúp câu trả lời nghe tự nhiên và dài hơn (e.g., 'I take the bus because...').",
                            },
                            "guided_practice": {
                                "title": "Nhận diện câu hỏi Yes/No vs. Wh-question khi nghe",
                                "steps": [
                                    "Bắt đầu bằng 'Do you...?' -> Trả lời 'Yes, I do.' / 'No, I don't.' rồi thêm thông tin.",
                                    "Bắt đầu bằng 'What time / What do you...?' -> Trả lời thẳng giờ hoặc hoạt động.",
                                ],
                                "worked_example": "Do you drive to work? -> No, I don't. I always take the bus.",
                            },
                            "independent_practice": {
                                "title": "Luyện nói phản xạ 20 giây",
                                "task": "Tự hỏi to câu 'What do you do in the evening?' rồi trả lời ngay 3 hoạt động nối bằng 'and'.",
                                "self_check": ["Bạn có bị khựng khi dùng 'usually / sometimes / never' không?"],
                            },
                            "summary": [
                                "Câu hỏi giờ quen thuộc: 'What time do you usually [V]?'",
                                "Trả lời lịch sự cho Yes/No: 'No, I don't.' kèm câu giải thích ngắn.",
                            ],
                            "knowledge_connection": {
                                "previous": "Chuyển ngôn ngữ bài đọc 5.3 thành câu hỏi – đáp hội thoại.",
                                "next": "Bài 5.5 viết đoạn văn hoàn chỉnh về một ngày bình thường của bạn.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Emma đi làm bằng phương tiện gì?",
                                ["Xe buýt", "Ô tô riêng", "Xe máy", "Đi bộ"],
                                "Xe buýt",
                                "Emma nói: 'No, I don't. I always take the bus because traffic is busy.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "Hoạt động nào Emma 'thỉnh thoảng' (sometimes) làm vào buổi tối?",
                                ["Đi tập gym", "Nấu bữa tối", "Dậy sớm", "Lái xe đi làm"],
                                "Đi tập gym",
                                "Emma nói: 'I cook dinner at six thirty, and I sometimes go to the gym.'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Vào Chủ Nhật, Emma luôn dậy sớm lúc 7 giờ.",
                                False,
                                "Sai. Emma nói rõ: 'On Sundays, I never wake up early!'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u5-l5-writing-my-typical-day",
                        "title": "Bài 5.5: Viết & Ôn tập Unit 5 — Viết đoạn văn về một ngày của bạn",
                        "skill_focus": "writing",
                        "objective": "Viết đoạn văn 6–8 câu mô tả lịch trình từ sáng đến tối dùng Present Simple, trạng từ tần suất và từ nối thời gian.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Tổ chức đoạn văn theo trình tự thời gian rõ ràng (In the morning -> In the afternoon -> In the evening).",
                                "Sử dụng chính xác các cụm động từ sinh hoạt, at/on/in và trạng từ tần suất.",
                            ],
                            "introduction": "Hãy tổng kết Unit 5 bằng một đoạn văn 'My Typical Day' (Một ngày bình thường của tôi) — một trong những chủ đề viết và nói xuất hiện nhiều nhất ở các kỳ thi A1.",
                            "writing": {
                                "objective": "Viết đoạn văn 6–8 câu kể về lịch trình ngày thường của bạn từ lúc thức dậy đến lúc đi ngủ.",
                                "prompt": "Viết đoạn văn 6–8 câu mô tả một ngày bình thường của bạn (buổi sáng, buổi chiều và buổi tối).",
                                "instructions": "Sử dụng ít nhất 3 cụm động từ thói quen, 2 trạng từ tần suất (always/usually/sometimes/never) và 2 từ nối (Then, After that, Finally).",
                                "structure": [
                                    "Buổi sáng (2–3 câu): Giờ dậy, ăn sáng, đi học/đi làm.",
                                    "Buổi chiều (2 câu): Ăn trưa, làm việc/học tập, giờ về nhà.",
                                    "Buổi tối (2–3 câu): Ăn tối, hoạt động thư giãn/học tiếng Anh, giờ đi ngủ.",
                                ],
                                "key_language": [
                                    "On weekdays, I usually wake up at...",
                                    "Then, I have breakfast and go to...",
                                    "In the afternoon, I...",
                                    "After dinner, I sometimes... Finally, I go to bed at...",
                                ],
                                "sample_answer": "On weekdays, I usually wake up at 6:30 a.m. First, I brush my teeth and have breakfast at 7:00. Then, I go to university by bus. In the afternoon, I study at the library and go home at 5:00 p.m. After I take a shower, I have dinner with my family at 6:30. In the evening, I always practice English for thirty minutes and sometimes listen to music. Finally, I go to bed at 10:30 p.m.",
                                "rubric": [
                                    "Đủ 6–8 câu theo đúng mạch thời gian Sáng → Chiều → Tối.",
                                    "Có ít nhất 2 trạng từ tần suất đặt đúng vị trí và 2 từ nối trình tự.",
                                    "Dùng đúng 'go home', 'have breakfast', 'at + giờ', 'in the + buổi'.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Nâng cấp câu đơn rời rạc bằng từ nối",
                                "steps": [
                                    "Tránh viết cộc lốc: 'I wake up. I eat. I go.'",
                                    "Thêm từ nối tự nhiên: 'First, I wake up... Then, I have breakfast... After that, I go to work.'",
                                ],
                                "worked_example": "I go home at 5:00. I take a shower. -> After I go home at 5:00, I take a shower.",
                            },
                            "independent_practice": {
                                "title": "Viết bài 'My Typical Day'",
                                "task": "Nhập đoạn văn 6–8 câu của bạn vào ô Luyện viết và tự chấm theo 3 tiêu chí rubric.",
                                "self_check": ["Có câu nào dùng sai 'go to home' hay đặt sai vị trí trạng từ tần suất không?"],
                            },
                            "summary": [
                                "Bộ từ nối mạch thời gian A1: First -> Then -> After that -> In the evening -> Finally.",
                                "Kết hợp Present Simple + Trạng từ tần suất + Giới từ thời gian tạo nên đoạn văn chuẩn CEFR A1.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp trọn vẹn Unit 5 (Bài 5.1–5.4).",
                                "next": "Unit 6 khám phá chủ đề Ẩm thực, Đồ uống và cách gọi món tại quán cà phê/nhà hàng.",
                            },
                        },
                        "exercises": [
                            _order(
                                "Sắp xếp câu kể thói quen buổi tối có trạng từ tần suất:",
                                ["I", "always", "study", "English", "in", "the", "evening."],
                                "Trạng từ tần suất 'always' đứng trước động từ thường 'study'; buổi tối dùng 'in the evening'.",
                            ),
                            _mcq(
                                "Chọn câu viết đúng cả ngữ pháp lẫn cụm từ cố định:",
                                [
                                    "She has breakfast at 7:00 and goes home at 5:00.",
                                    "She have breakfast at 7:00 and go to home at 5:00.",
                                    "She has the breakfast on 7:00 and goes home at 5:00.",
                                    "She is have breakfast at 7:00 and goes home in 5:00.",
                                ],
                                "She has breakfast at 7:00 and goes home at 5:00.",
                                "Ngôi thứ 3 'She' đi với 'has breakfast' (không dùng 'the') và 'goes home' (không dùng 'to').",
                                "grammar_practice",
                            ),
                            _fill(
                                "Điền từ nối chỉ bước cuối cùng (7 chữ cái, bắt đầu bằng F): '____, I go to bed at 10:30 p.m.'",
                                ["Finally"],
                                "'Finally' dùng để giới thiệu hành động cuối cùng trong chuỗi sự việc.",
                                "Bắt đầu bằng chữ F",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "Chọn câu phủ định đúng ở thì Hiện tại đơn:",
                        [
                            "Nam doesn't drink coffee at night.",
                            "Nam don't drink coffee at night.",
                            "Nam doesn't drinks coffee at night.",
                            "Nam isn't drink coffee at night.",
                        ],
                        "Nam doesn't drink coffee at night.",
                        "Chủ ngữ số ít Nam -> doesn't + động từ nguyên mẫu 'drink'.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "Vị trí trạng từ tần suất nào ĐÚNG?",
                        [
                            "My sister is never late for school.",
                            "My sister never is late for school.",
                            "My sister arrives always early.",
                            "My sister doesn't always wakes up early.",
                        ],
                        "My sister is never late for school.",
                        "Trạng từ tần suất đứng SAU To Be ('is never') và TRƯỚC động từ thường ('always arrives').",
                        "grammar_practice",
                        15,
                    ),
                    _fill(
                        "Chia đúng động từ 'study' cho ngôi thứ 3 số ít: 'Linh ____ English on Mondays and Wednesdays.'",
                        ["studies"],
                        "Động từ kết thúc bằng phụ âm + y (study) đổi y thành ies -> 'studies'.",
                        "Đổi y -> ies",
                        15,
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 6: FOOD, DRINKS & ORDERING AT A CAFE
            # -----------------------------------------------------------------
            {
                "title": "Unit 6: Food, Drinks & Ordering at a Café",
                "description": "Từ vựng đồ ăn thức uống, danh từ đếm được/không đếm được căn bản, some/any và giao tiếp gọi món lịch sự.",
                "lessons": [
                    {
                        "slug": "en-a1-u6-l1-food-drinks-vocab",
                        "title": "Bài 6.1: Từ vựng Đồ ăn, Đồ uống & Khẩu vị cơ bản",
                        "skill_focus": "vocabulary",
                        "objective": "Gọi tên thực phẩm, đồ uống hằng ngày và diễn đạt sở thích ăn uống với like / love / don't like.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Nhận biết nhóm đồ ăn đếm được (apple, egg, sandwich) và không đếm được (rice, water, coffee, bread).",
                                "Diễn đạt sở thích ăn uống tự nhiên bằng I like / I love / I don't like / My favorite food is...",
                            ],
                            "introduction": "Khi đi ăn cùng bạn bè hay gọi món khi du lịch, biết tên đồ ăn và phân biệt món nào thêm được -s (two sandwiches) hay không thêm được -s (rice, water) giúp bạn nói chuẩn ngay từ A1.",
                            "vocabulary": [
                                {
                                    "word": "rice / noodles",
                                    "reading": "/raɪs/ — /ˈnuː.dəlz/",
                                    "pos": "noun",
                                    "meaning": "cơm, gạo (không đếm được) / mì, phở, bún (thường dùng số nhiều)",
                                    "example": "I usually eat rice for lunch and beef noodles for breakfast.",
                                    "example_vi": "Tôi thường ăn cơm vào bữa trưa và phở bò vào bữa sáng.",
                                    "collocations": ["a bowl of rice", "chicken noodles", "fried rice"],
                                    "context": "'rice' không bao giờ thêm -s; muốn đếm thì dùng đơn vị 'a bowl of rice'.",
                                    "common_mistake": "Viết 'two rices' -> ✓ 'two bowls of rice'.",
                                },
                                {
                                    "word": "bread",
                                    "reading": "/bred/",
                                    "pos": "noun (uncountable)",
                                    "meaning": "bánh mì (không đếm được trong tiếng Anh)",
                                    "example": "We have fresh bread and eggs for breakfast.",
                                    "example_vi": "Chúng tôi ăn bánh mì tươi và trứng vào bữa sáng.",
                                    "collocations": ["a slice of bread", "a loaf of bread", "fresh bread"],
                                    "context": "Khác tiếng Việt ('2 cái bánh mì'), trong tiếng Anh 'bread' là danh từ không đếm được.",
                                    "common_mistake": "Nói 'two breads' -> ✓ 'two slices/loaves of bread' hoặc 'two sandwiches'.",
                                    "confusable_with": "bread (không đếm được) vs. sandwich (đếm được: two sandwiches).",
                                },
                                {
                                    "word": "vegetables / fruit",
                                    "reading": "/ˈvedʒ.tə.bəlz/ — /fruːt/",
                                    "pos": "noun",
                                    "meaning": "rau củ / trái cây",
                                    "example": "My mother buys fresh fruit and vegetables at the market.",
                                    "example_vi": "Mẹ tôi mua trái cây tươi và rau củ ở chợ.",
                                    "collocations": ["fresh vegetables", "green vegetables", "fresh fruit"],
                                    "context": "Chú ý phát âm 'vegetables' chỉ có 3 âm tiết: /ˈvedʒ.tə.bəlz/ (KHÔNG đọc 4 âm ve-ge-ta-ble).",
                                    "common_mistake": "Đọc sai 'vegetable' thành 4 âm tiết rõ rệt.",
                                },
                                {
                                    "word": "iced coffee / orange juice",
                                    "reading": "/aɪst ˈkɑː.fi/ — /ˈɔːr.ɪndʒ dʒuːs/",
                                    "pos": "noun phrase",
                                    "meaning": "cà phê đá / nước ép cam",
                                    "example": "I'd like a glass of orange juice and an iced coffee, please.",
                                    "example_vi": "Cho tôi một ly nước cam và một ly cà phê đá nhé.",
                                    "collocations": ["a cup of coffee", "a glass of juice", "a bottle of water"],
                                    "context": "Dùng đơn vị chứa (cup, glass, bottle) để gọi đồ uống rất tự nhiên.",
                                    "common_mistake": "Viết 'ice coffee' thay vì 'iced coffee' (tính từ phân từ).",
                                },
                                {
                                    "word": "delicious / spicy",
                                    "reading": "/dɪˈlɪʃ.əs/ — /ˈspaɪ.si/",
                                    "pos": "adjective",
                                    "meaning": "ngon tuyệt / cay",
                                    "example": "This noodle soup is delicious, but it's a little spicy.",
                                    "example_vi": "Món phở này ngon tuyệt, nhưng hơi cay một chút.",
                                    "collocations": ["really delicious", "too spicy", "sweet and sour"],
                                    "context": "Khen món ăn hoặc hỏi độ cay khi gọi món ở nhà hàng.",
                                    "common_mistake": "Dùng 'hot' mà không rõ nghĩa nóng (nhiệt độ) hay cay (nên dùng 'spicy' cho vị cay).",
                                },
                            ],
                            "guided_practice": {
                                "title": "Ghép đơn vị chứa với đồ ăn/đồ uống không đếm được",
                                "steps": [
                                    "Đồ uống nóng -> a cup of tea / coffee.",
                                    "Đồ uống lạnh/nước ép -> a glass of water / orange juice.",
                                    "Cơm/phở/súp -> a bowl of rice / noodle soup.",
                                ],
                                "worked_example": "water (không đếm được) -> 'two bottles of water' (đếm được!).",
                            },
                            "independent_practice": {
                                "title": "Nói 3 món bạn thích và 1 món bạn không thích",
                                "task": "Nói thành tiếng 2 câu theo mẫu: 'My favorite food is ... I also like ..., but I don't like ...'",
                                "self_check": ["Có thêm -s nhầm vào rice/bread/water không?"],
                            },
                            "summary": [
                                "Không thêm -s vào danh từ không đếm được: rice, bread, water, milk, coffee, juice.",
                                "Dùng đơn vị chứa để đếm: a cup of, a glass of, a bottle of, a bowl of, a slice of.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết nối bữa ăn (have breakfast/lunch/dinner ở Unit 5) với thực đơn cụ thể.",
                                "next": "Bài 6.2 dạy cách dùng a/an, some, any và mẫu câu gọi món lịch sự 'Would you like / I'd like'.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Cách gọi 2 ly nước cam và 1 tô phở nào tự nhiên và ĐÚNG ngữ pháp?",
                                [
                                    "Two glasses of orange juice and a bowl of noodles, please.",
                                    "Two orange juices waters and a rice noodles, please.",
                                    "Two breads and a glass of rice, please.",
                                    "Two cup of orange juice and a bottle of noodles, please.",
                                ],
                                "Two glasses of orange juice and a bowl of noodles, please.",
                                "Nước ép dùng đơn vị 'glass' (số nhiều: glasses), phở/mì dùng 'a bowl of noodles'.",
                                "vocabulary_practice",
                            ),
                            _match(
                                "Nối đơn vị chứa với đồ ăn/thức uống phù hợp nhất:",
                                {
                                    "a cup of": "hot tea",
                                    "a bottle of": "mineral water",
                                    "a bowl of": "noodle soup",
                                    "a slice of": "bread",
                                },
                                "Mỗi loại thực phẩm không đếm được đi với một đơn vị chứa tự nhiên riêng.",
                            ),
                            _fill(
                                "Điền 1 tính từ có nghĩa là 'cay' (5 chữ cái, bắt đầu bằng s): 'This soup is delicious, but it is a bit ____.'",
                                ["spicy"],
                                "'spicy' dùng rõ nghĩa cho vị cay của món ăn.",
                                "Bắt đầu bằng chữ s",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u6-l2-some-any-would-like",
                        "title": "Bài 6.2: A / An, Some / Any & Mẫu câu lịch sự I'd like / Would you like...?",
                        "skill_focus": "grammar",
                        "objective": "Phân biệt chính xác a/an, some, any và sử dụng 'Would you like...?' / 'I'd like...' thay cho 'I want' khi gọi món.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Chọn đúng a/an (đếm được số ít), some (khẳng định & lời mời/yêu cầu lịch sự), any (phủ định & câu hỏi chung).",
                                "Sử dụng 'I'd like...' (= I would like...) và 'Would you like...?' lịch sự khi gọi món.",
                            ],
                            "introduction": "Nếu bạn vào quán cà phê và nói 'I want a coffee', câu đúng ngữ pháp nhưng nghe hơi cộc lốc. Người bản xứ luôn dùng 'I'd like a coffee, please' (hoặc 'Can I have...?') — và đặc biệt, trong câu mời 'Would you like some tea?' ta dùng SOME chứ không dùng ANY!",
                            "grammar": [
                                {
                                    "title": "Some / Any & I'd like / Would you like...?",
                                    "explanation": "'Some' dùng trong câu khẳng định VÀ câu mời/yêu cầu lịch sự ('Would you like some...?', 'Can I have some...?'). 'Any' dùng trong câu phủ định ('don't have any') và câu hỏi thông thường ('Do you have any...?').",
                                    "formula": "I'd like + a/an/some + N, please.  |  Would you like + a/an/some + N?  |  (-) ... not ... any + N",
                                    "usage": "a/an + danh từ đếm được số ít (an egg, a sandwich) | some/any + danh từ số nhiều hoặc không đếm được (some water, any apples).",
                                    "conditions": "'I'd like' là viết tắt của 'I would like' — lịch sự hơn nhiều so với 'I want'.",
                                    "affirmative": ["I'd like some green tea, please.", "There is some milk in the fridge.", "We have some apples."],
                                    "negative": ["We don't have any orange juice.", "There isn't any sugar on the table."],
                                    "question": ["Would you like some water? — Yes, please.", "Do you have any vegetarian dishes?"],
                                    "examples": [
                                        "Can I have some ice, please?",
                                        "No, thank you. I don't want any sugar.",
                                    ],
                                    "common_mistakes": [
                                        "✗ I'd like a water. (trong văn viết chuẩn) -> ✓ I'd like some water / a glass of water.",
                                        "✗ We don't have some eggs. -> ✓ We don't have any eggs. (Phủ định dùng any)",
                                        "✗ I like a coffee now. -> ✓ I'd like a coffee, please. ('I like' = thích nói chung; 'I'd like' = muốn gọi ngay lúc này)",
                                    ],
                                    "comparison": "I like coffee (tôi thích uống cà phê — sở thích chung) vs. I'd like a coffee (tôi muốn gọi 1 ly cà phê ngay bây giờ).",
                                }
                            ],
                            "guided_practice": {
                                "title": "Phân biệt nhanh 'like' vs. 'would like'",
                                "steps": [
                                    "Nói về sở thích lâu dài -> 'I like tea.' / 'Do you like tea?'",
                                    "Đang gọi món hoặc mời khách ngay lúc này -> 'I'd like some tea.' / 'Would you like some tea?'",
                                ],
                                "worked_example": "Phục vụ hỏi khách: 'Would you like some water?' (mời ngay lúc này -> dùng Would you like + some).",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu gọi món & hỏi thực đơn",
                                "task": "Viết 1 câu gọi đồ ăn dùng 'I'd like...', 1 câu hỏi cửa hàng có món không dùng 'Do you have any...?', và 1 câu mời bạn dùng 'Would you like some...?'.",
                                "self_check": ["Trong câu mời 'Would you like...?' bạn đã dùng 'some' chưa?"],
                            },
                            "summary": [
                                "SOME: câu khẳng định + câu mời/yêu cầu lịch sự (Would you like some...? / Can I have some...?).",
                                "ANY: câu phủ định + câu hỏi kiểm tra thông tin (Do you have any...?).",
                                "I'd like (= I would like) lịch sự hơn 'I want' khi gọi món.",
                            ],
                            "knowledge_connection": {
                                "previous": "Áp dụng danh từ đếm được/không đếm được (6.1) vào cấu trúc some/any và gọi món.",
                                "next": "Bài 6.3 đọc thực đơn quán ăn sáng và bữa trưa kiểu café.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Bạn đang ở quán cà phê và muốn gọi một ly trà nóng ngay bây giờ. Câu nào lịch sự và chính xác nhất?",
                                ["I'd like some hot tea, please.", "I like some hot tea, please.", "I want any hot tea.", "I'd like a hot teas, please."],
                                "I'd like some hot tea, please.",
                                "Khi gọi món ngay lúc này ta dùng 'I'd like' (= I would like) + 'some' (cho danh từ không đếm được 'tea') + 'please'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "Điền 'some' hoặc 'any': 'Sorry, we don't have ____ orange juice today.'",
                                ["any"],
                                "Trong câu phủ định ('don't have'), ta dùng 'any'.",
                                "some hoặc any",
                            ),
                            _mcq(
                                "Câu mời khách nào ĐÚNG chuẩn tiếng Anh?",
                                ["Would you like some water?", "Do you would like some water?", "Would you like any water, please?", "Are you like some water?"],
                                "Would you like some water?",
                                "Câu mời lịch sự dùng cấu trúc cố định 'Would you like some + N?'.",
                                "grammar_practice",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u6-l3-reading-cafe-menu",
                        "title": "Bài 6.3: Đọc hiểu — Thực đơn quán Sunny Café & Bữa ăn gia đình",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu thực đơn quán ăn đơn giản kèm giá tiền, món chay và khung giờ phục vụ bữa sáng.",
                        "estimated_minutes": 15,
                        "content": {
                            "learning_objectives": [
                                "Đọc thông tin thực đơn (món chính, đồ uống, giá tiền, lựa chọn chay, khung giờ).",
                                "Tính nhanh tổng chi phí đơn giản từ thực đơn tiếng Anh.",
                            ],
                            "introduction": "Đọc được thực đơn tiếng Anh giúp bạn tự tin gọi đúng món mình ăn được (ví dụ món chay, ít đường) và biết rõ giá trước khi gọi.",
                            "reading": {
                                "objective": "Xác định giá món, giờ phục vụ bữa sáng và món phù hợp cho người ăn chay.",
                                "context": "Bảng thực đơn tại Sunny Café.",
                                "passage": "Welcome to Sunny Café! We serve breakfast from 7:00 a.m. to 10:30 a.m. Our breakfast menu has egg sandwiches ($4), fresh fruit salad ($3), and warm noodle soup ($5). For drinks, we have iced coffee ($3), hot green tea ($2), and fresh orange juice ($3). All drinks can be made with less sugar or no ice. Do you eat vegetarian food? Our fruit salad and vegetable sandwiches ($4) are 100% vegetarian. Free Wi-Fi and cold water are available for all customers!",
                                "vocabulary_highlights": [
                                    "serve (/sɝːv/) — phục vụ (đồ ăn)",
                                    "less sugar — ít đường",
                                    "vegetarian (/ˌvedʒ.əˈter.i.ən/) — ăn chay / món chay",
                                    "available (/əˈveɪ.lə.bəl/) — có sẵn",
                                ],
                                "translation_hint": "Sunny Café phục vụ bữa sáng từ 7:00–10:30 sáng: bánh mì trứng $4, salad trái cây $3, phở/mì $5; cà phê đá $3, trà xanh nóng $2, nước cam $3. Có tùy chọn ít đường/không đá; có món chay là salad trái cây và bánh mì rau củ ($4); miễn phí Wi-Fi và nước lạnh.",
                            },
                            "guided_practice": {
                                "title": "Mẹo đọc thực đơn nhanh cho người đi du lịch",
                                "steps": [
                                    "Tìm khung giờ phục vụ ('from ... to ...').",
                                    "Chú ý ghi chú yêu cầu riêng: 'less sugar' (ít đường), 'no ice' (không đá), 'vegetarian' (món chay).",
                                ],
                                "worked_example": "1 egg sandwich ($4) + 1 hot green tea ($2) = $6.",
                            },
                            "independent_practice": {
                                "title": "Chọn 1 combo dưới $7",
                                "task": "Từ thực đơn Sunny Café, chọn 1 món ăn + 1 đồ uống sao cho tổng giá <= $7 và nói câu gọi món bằng 'I'd like...'.",
                                "self_check": ["Bạn có nhớ thêm 'less sugar' hoặc 'no ice' nếu muốn tùy chỉnh đồ uống không?"],
                            },
                            "summary": [
                                "Cụm yêu cầu đồ uống cực hữu ích: 'less sugar' (ít đường), 'no ice' (không đá), 'less ice' (ít đá).",
                                "Biết nhận diện 'vegetarian' giúp chọn đúng thực phẩm theo chế độ ăn.",
                            ],
                            "knowledge_connection": {
                                "previous": "Áp dụng từ vựng đồ ăn (6.1) và some/any/I'd like (6.2) vào thực đơn thật.",
                                "next": "Bài 6.4 luyện nghe – nói trực tiếp tình huống gọi đồ uống tại quán cà phê.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Một khách hàng gọi 1 bánh mì trứng ($4) và 1 ly trà xanh nóng ($2). Tổng số tiền là bao nhiêu?",
                                ["$6", "$5", "$7", "$8"],
                                "$6",
                                "Egg sandwich ($4) + hot green tea ($2) = $6.",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "Món nào dưới đây phù hợp với người ăn chay tại Sunny Café?",
                                ["Fruit salad và vegetable sandwiches", "Warm noodle soup và egg sandwiches", "Chỉ có nước lạnh miễn phí", "Không có món chay nào"],
                                "Fruit salad và vegetable sandwiches",
                                "Thực đơn ghi rõ: 'Our fruit salad and vegetable sandwiches ($4) are 100% vegetarian.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Quán phục vụ bữa sáng đến 11 giờ 30 trưa.",
                                False,
                                "Sai. Quán phục vụ bữa sáng từ 7:00 a.m. đến 10:30 a.m.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-listening-coffee-shop",
                        "title": "Bài 6.4: Nghe & Nói — Gọi đồ uống tại quán cà phê",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu hội thoại gọi món tại quán cà phê (tại chỗ/mang đi, kích cỡ, giá tiền) và đóng vai gọi món lịch sự.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Nghe hiểu các câu hỏi quen thuộc của nhân viên thu ngân: 'For here or to go?', 'Anything else?', 'That's $...'.",
                                "Đóng vai khách hàng gọi 1 đồ uống + 1 món ăn và thanh toán lịch sự.",
                            ],
                            "introduction": "Khi bước vào quán cà phê quốc tế, nhân viên thường hỏi 3 câu cực quen thuộc: Bạn uống gì? Dùng tại quán hay mang đi ('For here or to go?')? Có gọi thêm gì nữa không ('Anything else?')?",
                            "listening": {
                                "objective": "Nghe chính xác món khách gọi, hình thức dùng (tại quán/mang đi) và tổng tiền.",
                                "audio_status": "tts_only",
                                "audio_note": AUDIO_NOTE,
                                "audio_text": "Good morning! Welcome to Bear Coffee. What can I get for you? Hi, I'd like a medium iced coffee with less sugar, please. Sure! Would you like anything to eat? Yes, can I have one cheese sandwich? Of course. Is that for here or to go? For here, please. Great, that is seven dollars in total. Here you are. Thank you!",
                                "script": [
                                    "Barista: Good morning! Welcome to Bear Coffee. What can I get for you?",
                                    "Customer: Hi, I'd like a medium iced coffee with less sugar, please.",
                                    "Barista: Sure! Would you like anything to eat?",
                                    "Customer: Yes, can I have one cheese sandwich?",
                                    "Barista: Of course. Is that for here or to go?",
                                    "Customer: For here, please.",
                                    "Barista: Great, that is seven dollars in total.",
                                    "Customer: Here you are. Thank you!",
                                ],
                                "key_phrases": [
                                    "What can I get for you? — Bạn muốn dùng gì ạ?",
                                    "For here or to go? — Dùng tại quán hay mang đi?",
                                    "Here you are — Của bạn đây (khi đưa tiền/đồ)",
                                ],
                                "speaker_notes": "Chú ý cụm 'For here' (dùng tại quán) vs. 'To go' / 'Takeaway' (mang đi).",
                            },
                            "speaking": {
                                "topic": "Gọi đồ uống và thanh toán tại quán cà phê",
                                "situation": "Bạn vào quán cà phê gọi 1 đồ uống có tùy chỉnh (ít đường/không đá) và 1 món bánh mang đi.",
                                "objective": "Gọi món lịch sự, trả lời đúng câu hỏi 'For here or to go?' và cảm ơn khi thanh toán.",
                                "useful_expressions": [
                                    "Hi, I'd like a [size] [drink] with less sugar, please.",
                                    "Can I also have a [food item]?",
                                    "To go, please. / For here, please.",
                                    "How much is that? — Here you are. Thank you!",
                                ],
                                "sample_dialogue": [
                                    "Barista: Hi! What can I get for you?",
                                    "You: I'd like a small orange juice with no ice, please.",
                                    "Barista: Anything else? For here or to go?",
                                    "You: No, that's all. To go, please.",
                                ],
                                "guided_task": "Đọc theo vai Customer trong hội thoại mẫu nhưng đổi sang 'to go' và món bạn yêu thích.",
                                "independent_task": "Mở AI Tutor ở chế độ Hội thoại và thử gọi 2 món tại Bear Coffee không nhìn mẫu.",
                                "prompts": [
                                    "Order one drink with a preference (less sugar / no ice).",
                                    "Answer whether it is for here or to go.",
                                    "Ask for the total price and say 'Here you are'.",
                                ],
                                "evaluation_criteria": [
                                    "Sử dụng 'I'd like...' hoặc 'Can I have...?' kèm 'please'.",
                                    "Phản hồi đúng câu hỏi 'For here or to go?'.",
                                ],
                                "tips": "Khi đưa tiền cho thu ngân, nói 'Here you are' (không nói 'Give you').",
                            },
                            "guided_practice": {
                                "title": "Phản xạ với 3 câu hỏi kinh điển của Barista",
                                "steps": [
                                    "1. 'What can I get for you?' -> 'I'd like..., please.'",
                                    "2. 'Anything else?' -> 'Yes, can I have...?' hoặc 'No, that's all, thanks.'",
                                    "3. 'For here or to go?' -> 'For here, please.' hoặc 'To go, please.'",
                                ],
                                "worked_example": "Anything else? -> No, that's all, thank you.",
                            },
                            "independent_practice": {
                                "title": "Thực hành gọi món 15 giây",
                                "task": "Tự gọi 1 trà xanh nóng cỡ vừa, không đường, mang đi trong 2 câu tiếng Anh.",
                                "self_check": ["Đã dùng đúng 'medium', 'no sugar', 'to go, please' chưa?"],
                            },
                            "summary": [
                                "Gọi món lịch sự: 'I'd like..., please.' / 'Can I have...?'",
                                "'For here' = dùng tại quán | 'To go' (Mỹ) / 'Takeaway' (Anh) = mang đi.",
                            ],
                            "knowledge_connection": {
                                "previous": "Đưa thực đơn ở Bài 6.3 vào tình huống giao tiếp nghe – nói trực tiếp.",
                                "next": "Bài 6.5 thực hành viết đoạn ngắn về món ăn yêu thích và bữa ăn gia đình.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Khách hàng muốn uống cà phê đá theo yêu cầu nào?",
                                ["Cỡ vừa, ít đường", "Cỡ lớn, không đá", "Cỡ nhỏ, nhiều sữa", "Cà phê nóng không đường"],
                                "Cỡ vừa, ít đường",
                                "Khách nói: 'I'd like a medium iced coffee with less sugar, please.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "Khách chọn dùng tại quán hay mang đi, và tổng tiền bao nhiêu?",
                                ["Dùng tại quán, tổng $7", "Mang đi, tổng $7", "Dùng tại quán, tổng $5", "Mang đi, tổng $10"],
                                "Dùng tại quán, tổng $7",
                                "Khách trả lời 'For here, please' và nhân viên báo 'seven dollars in total'.",
                                "listening_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Khi đưa tiền cho nhân viên, cụm từ tự nhiên là 'Here you are.'",
                                True,
                                "Đúng. 'Here you are' là cách nói tự nhiên khi trao tiền hoặc đồ vật cho ai đó.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u6-l5-writing-favorite-meal",
                        "title": "Bài 6.5: Viết & Ôn tập Unit 6 — Viết về bữa ăn & món ăn yêu thích",
                        "skill_focus": "writing",
                        "objective": "Viết đoạn văn 5–6 câu về món ăn yêu thích và thói quen ăn uống hằng ngày dùng some/any và tính từ vị giác.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Viết đoạn mô tả bữa sáng/trưa/tối và món yêu thích dùng đúng danh từ đếm được/không đếm được.",
                                "Tổng hợp từ vựng đồ ăn, đơn vị chứa và ngữ pháp some/any của Unit 6.",
                            ],
                            "introduction": "Để kết thúc Chương 3, bạn sẽ viết một đoạn văn ngắn chia sẻ với bạn bè quốc tế về món ăn Việt Nam bạn yêu thích nhất và thói quen ăn uống hằng ngày của mình.",
                            "writing": {
                                "objective": "Viết 5–6 câu kể về bữa sáng hoặc bữa tối của bạn và giới thiệu 1 món ăn bạn thích nhất.",
                                "prompt": "Viết đoạn văn 5–6 câu về chủ đề 'My Favorite Food and Meals' (nêu món hay ăn trong ngày, món yêu thích và 1 thứ bạn không ăn/uống).",
                                "instructions": "Sử dụng ít nhất 1 cụm đơn vị chứa (a bowl of / a glass of), 1 từ 'some', 1 từ 'any' (trong câu phủ định) và 1 tính từ mô tả vị (delicious, fresh, spicy).",
                                "structure": [
                                    "Mở đoạn: My favorite food is [dish] because it is [adjective].",
                                    "Bữa ăn hằng ngày: For breakfast, I usually have... For lunch/dinner, we eat...",
                                    "Sở thích/không thích: I don't drink any... / I love fresh...",
                                ],
                                "key_language": [
                                    "My favorite food is...",
                                    "a bowl of pho / a glass of orange juice",
                                    "some fresh vegetables / don't drink any soda",
                                    "delicious, healthy, fresh, warm",
                                ],
                                "sample_answer": "My favorite Vietnamese food is beef pho because it is warm and delicious. For breakfast, I usually have a bowl of noodles or some bread with eggs. At lunch, I eat rice, fish, and some fresh vegetables at home. I love orange juice, so I often drink a glass of juice in the afternoon. However, I don't drink any coffee at night because I want to sleep well.",
                                "rubric": [
                                    "Đủ 5–6 câu đúng chính tả và chia động từ Hiện tại đơn chính xác.",
                                    "Dùng đúng some (khẳng định) và any (phủ định).",
                                    "Không thêm -s sai vào các danh từ không đếm được (rice, bread, water, coffee).",
                                ],
                            },
                            "guided_practice": {
                                "title": "Rà soát danh từ không đếm được trước khi hoàn tất bài viết",
                                "steps": [
                                    "Kiểm tra các từ: rice, bread, water, milk, tea, coffee, juice, fruit -> KHÔNG thêm -s.",
                                    "Kiểm tra các từ đếm được: eggs, apples, sandwiches, vegetables -> dùng số nhiều khi nói chung.",
                                ],
                                "worked_example": "✗ I eat rices and breads. -> ✓ I eat rice and bread.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn văn về ẩm thực của bạn",
                                "task": "Nhập bài viết 5–6 câu vào ô Luyện viết và tự kiểm tra bằng rubric.",
                                "self_check": ["Bài viết đã có cả 'some' và 'any' đúng ngữ pháp chưa?"],
                            },
                            "summary": [
                                "Cấu trúc giới thiệu món yêu thích: 'My favorite food is ... because it is ...'",
                                "Luôn kiểm tra 2 lỗi vàng: danh từ không đếm được và cặp some/any.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp trọn vẹn Unit 6 và toàn bộ Chương 3 (Thói quen & Ẩm thực).",
                                "next": "Chương 4 (Unit 7) mở sang không gian sống: Ngôi nhà, Đồ vật và cấu trúc There is / There are.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Câu nào ĐÚNG cả ngữ pháp lẫn danh từ không đếm được?",
                                [
                                    "I usually have some bread and a glass of milk for breakfast.",
                                    "I usually have a breads and two milks for breakfast.",
                                    "I usually have any bread and a glass of milk for breakfast.",
                                    "I usually has some bread and a glass of milk for breakfast.",
                                ],
                                "I usually have some bread and a glass of milk for breakfast.",
                                "'bread' không đếm được đi với 'some' trong câu khẳng định; 'milk' đi với 'a glass of'.",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp thành câu gọi món lịch sự tại quán:",
                                ["Can", "I", "have", "a", "bowl", "of", "noodles,", "please?"],
                                "Cấu trúc yêu cầu lịch sự: Can I have + [đơn vị + món], please?",
                            ),
                            _fill(
                                "Điền 'some' hoặc 'any': 'I don't put ____ sugar in my green tea.'",
                                ["any"],
                                "Câu phủ định ('don't put') dùng 'any'.",
                                "some hoặc any",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "Nhân viên hỏi: 'Would you like some orange juice?' — Câu trả lời từ chối lịch sự nào đúng?",
                        ["No, thank you. I'd like some water, please.", "No, I don't like orange juice at all today.", "No, give me a glass of cold water right now.", "No, I'm not want any juice, bring me water."],
                        "No, thank you. I'd like some water, please.",
                        "Khi từ chối lời mời lịch sự, dùng 'No, thank you.' và đề xuất món muốn dùng bằng 'I'd like...'.",
                        "multiple_choice",
                        15,
                    ),
                    _fill(
                        "Điền 'some' hoặc 'any': 'Are there ____ apples on the table?'",
                        ["any"],
                        "Câu hỏi kiểm tra sự tồn tại ('Are there...?') dùng 'any'.",
                        "some hoặc any",
                        15,
                    ),
                    _mcq(
                        "Cụm nào sau đây SAI ngữ pháp?",
                        ["two breads", "two sandwiches", "two slices of bread", "two bowls of rice"],
                        "two breads",
                        "'bread' là danh từ không đếm được nên không đếm trực tiếp thành 'two breads'.",
                        "vocabulary_practice",
                        15,
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "Chọn câu đúng ngữ pháp hoàn chỉnh:",
                [
                    "He usually wakes up at 6:30 and has some bread for breakfast.",
                    "He wakes usually up at 6:30 and have some bread for breakfast.",
                    "He usually wake up at 6:30 and has any bread for breakfast.",
                    "He usually wakes up in 6:30 and has a breads for breakfast.",
                ],
                "He usually wakes up at 6:30 and has some bread for breakfast.",
                "'usually' đứng trước 'wakes up', 'at 6:30', 'has some bread' (khẳng định, không đếm được).",
                "grammar_practice",
                15,
            ),
            _mcq(
                "Câu hỏi 'For here or to go?' ở quán cà phê có nghĩa là gì?",
                ["Dùng tại quán hay mang đi?", "Uống nóng hay uống đá?", "Trả tiền mặt hay thẻ?", "Cỡ nhỏ hay cỡ lớn?"],
                "Dùng tại quán hay mang đi?",
                "'For here' = dùng tại quán; 'to go' = mang đi.",
                "vocabulary_practice",
                15,
            ),
            _fill(
                "Điền 1 trợ động từ thích hợp: '____ your father drink tea every morning?'",
                ["Does"],
                "Chủ ngữ số ít 'your father' dùng trợ động từ 'Does' ở đầu câu hỏi Hiện tại đơn.",
                "Do hoặc Does",
                15,
            ),
            _order(
                "Sắp xếp thành câu mời lịch sự:",
                ["Would", "you", "like", "some", "hot", "tea?"],
                "Cấu trúc lời mời lịch sự chuẩn: Would you like some + N?",
                15,
            ),
        ],
    },
    # =========================================================================
    # MODULE 4: HOME, NEIGHBORHOOD & DIRECTIONS (UNITS 7–8)
    # =========================================================================
    {
        "title": "Chương 4: Ngôi nhà, Không gian sống & Chỉ đường",
        "description": "Miêu tả phòng ốc và đồ vật hằng ngày với There is/There are, giới từ vị trí, địa điểm trong thành phố và hỏi – chỉ đường thực tế.",
        "objectives": [
            "Miêu tả ngôi nhà, phòng ốc và đồ vật dùng There is / There are và giới từ vị trí (in, on, under, next to, between).",
            "Gọi tên các địa điểm quen thuộc trong thành phố (bank, hospital, bus stop, pharmacy, supermarket).",
            "Hỏi đường lịch sự ('Excuse me, how do I get to...?') và hiểu câu mệnh lệnh chỉ đường (Go straight, Turn left/right).",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 7: HOME, ROOMS & EVERYDAY OBJECTS
            # -----------------------------------------------------------------
            {
                "title": "Unit 7: Home, Rooms & Everyday Objects",
                "description": "Các phòng trong nhà, đồ nội thất & vật dụng hằng ngày, cấu trúc There is/There are và giới từ chỉ vị trí.",
                "lessons": [
                    {
                        "slug": "en-a1-u7-l1-rooms-furniture-vocab",
                        "title": "Bài 7.1: Các phòng trong nhà & Đồ vật hằng ngày",
                        "skill_focus": "vocabulary",
                        "objective": "Gọi tên các phòng cơ bản, đồ nội thất và vật dụng quen thuộc trong nhà ở trình độ A1.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt tên các phòng (living room, bedroom, kitchen, bathroom, balcony).",
                                "Gọi tên các đồ vật thiết yếu (sofa, desk, lamp, fridge, wardrobe, keys) và phân loại theo phòng.",
                            ],
                            "introduction": "Khi thuê nhà, miêu tả căn phòng hay nhờ ai đó tìm hộ chiếc chìa khóa, bạn cần nắm vững tên các phòng và đồ vật xung quanh mình.",
                            "vocabulary": [
                                {
                                    "word": "living room / bedroom",
                                    "reading": "/ˈlɪv.ɪŋ ruːm/ — /ˈbed.ruːm/",
                                    "pos": "noun",
                                    "meaning": "phòng khách / phòng ngủ",
                                    "example": "Our apartment has a bright living room and two bedrooms.",
                                    "example_vi": "Căn hộ của chúng tôi có một phòng khách sáng sủa và hai phòng ngủ.",
                                    "collocations": ["small bedroom", "bright living room", "dining room"],
                                    "context": "'living room' viết tách 2 chữ; 'bedroom' và 'bathroom' viết liền 1 chữ.",
                                    "common_mistake": "Viết liền 'livingroom' hoặc tách 'bed room'.",
                                },
                                {
                                    "word": "kitchen",
                                    "reading": "/ˈkɪtʃ.ən/",
                                    "pos": "noun",
                                    "meaning": "nhà bếp",
                                    "example": "My father is cooking in the kitchen.",
                                    "example_vi": "Bố tôi đang nấu ăn trong bếp.",
                                    "collocations": ["modern kitchen", "in the kitchen", "kitchen table"],
                                    "context": "Đừng nhầm với 'chicken' (con gà) — chú ý vị trí chữ k và ch!",
                                    "common_mistake": "Đọc nhầm 'kitchen' (/ˈkɪtʃ.ən/) thành 'chicken' (/ˈtʃɪk.ən/).",
                                    "confusable_with": "kitchen (nhà bếp) vs. chicken (thịt gà/con gà).",
                                },
                                {
                                    "word": "desk / table",
                                    "reading": "/desk/ — /ˈteɪ.bəl/",
                                    "pos": "noun",
                                    "meaning": "bàn học, bàn làm việc / cái bàn (ăn, tiếp khách)",
                                    "example": "My laptop and notebooks are on my study desk.",
                                    "example_vi": "Laptop và vở của tôi ở trên bàn học.",
                                    "collocations": ["study desk", "dining table", "coffee table"],
                                    "context": "'desk' dùng để học/làm việc; 'table' dùng để ăn cơm, đặt đồ chung.",
                                    "common_mistake": "Gọi bàn ăn là 'dining desk' (đúng phải là 'dining table').",
                                    "confusable_with": "desk (bàn làm việc/học) vs. table (bàn ăn/bàn trà).",
                                },
                                {
                                    "word": "fridge",
                                    "reading": "/frɪdʒ/",
                                    "pos": "noun",
                                    "meaning": "tủ lạnh (dạng ngắn thông dụng của refrigerator)",
                                    "example": "There is cold water and fruit in the fridge.",
                                    "example_vi": "Có nước lạnh và trái cây trong tủ lạnh.",
                                    "collocations": ["in the fridge", "open the fridge"],
                                    "context": "Trong giao tiếp hằng ngày, 95% người bản xứ dùng 'fridge' thay cho 'refrigerator'.",
                                    "common_mistake": "Quên âm /dʒ/ cuối từ.",
                                },
                                {
                                    "word": "balcony",
                                    "reading": "/ˈbæl.kə.ni/",
                                    "pos": "noun",
                                    "meaning": "ban công",
                                    "example": "We have small green plants on the balcony.",
                                    "example_vi": "Chúng tôi có vài chậu cây xanh nhỏ ngoài ban công.",
                                    "collocations": ["on the balcony", "a sunny balcony"],
                                    "context": "Dùng giới từ 'on the balcony' (trên ban công).",
                                    "common_mistake": "Dùng 'in the balcony' thay vì 'on the balcony'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân nhóm đồ vật theo 3 phòng chính",
                                "steps": [
                                    "Living room: sofa, coffee table, TV, armchair.",
                                    "Bedroom: bed, desk, chair, lamp, wardrobe.",
                                    "Kitchen: fridge, stove, sink, dining table.",
                                ],
                                "worked_example": "Where is the fridge? -> It's in the kitchen.",
                            },
                            "independent_practice": {
                                "title": "Nhìn quanh phòng bạn và gọi tên 5 đồ vật",
                                "task": "Quan sát căn phòng bạn đang ngồi và đọc to tên tiếng Anh của 5 đồ vật xung quanh.",
                                "self_check": ["Bạn có phân biệt rõ 'desk' và 'table', 'kitchen' và 'chicken' chưa?"],
                            },
                            "summary": [
                                "Phân biệt desk (bàn học/làm việc) vs. table (bàn ăn/bàn khách); kitchen (bếp) vs. chicken (gà).",
                                "Giới từ quen thuộc: in the kitchen / in the fridge / on the balcony.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết nối thực phẩm ở Unit 6 với nơi bảo quản/chế biến (in the fridge, in the kitchen).",
                                "next": "Bài 7.2 học cấu trúc There is/There are và giới từ vị trí để miêu tả chính xác đồ vật ở đâu.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Từ nào dùng chính xác cho 'bàn học / bàn làm việc' trong phòng ngủ?",
                                ["desk", "dining table", "sofa", "fridge"],
                                "desk",
                                "'desk' là bàn học/bàn làm việc, còn 'dining table' là bàn ăn.",
                                "vocabulary_practice",
                            ),
                            _match(
                                "Nối mỗi đồ vật với căn phòng phù hợp nhất:",
                                {
                                    "fridge": "kitchen",
                                    "sofa": "living room",
                                    "bed": "bedroom",
                                    "shower": "bathroom",
                                },
                                "Phân nhóm đồ vật theo phòng giúp nhớ từ vựng theo hệ thống nhanh hơn gấp đôi.",
                            ),
                            _fill(
                                "Điền 1 từ chỉ 'nhà bếp' (chú ý chính tả không nhầm với 'chicken'): 'My mother is in the ____.'",
                                ["kitchen"],
                                "'kitchen' = nhà bếp (/ˈkɪtʃ.ən/).",
                                "7 chữ cái, bắt đầu bằng k",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u7-l2-there-is-are-prepositions-place",
                        "title": "Bài 7.2: Cấu trúc There is / There are & Giới từ vị trí",
                        "skill_focus": "grammar",
                        "objective": "Dùng chính xác There is / There are (+ phủ định, câu hỏi) và giới từ vị trí (in, on, under, next to, between, in front of).",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt 'There is' (số ít / không đếm được) và 'There are' (số nhiều) — tránh lỗi dùng 'Have' ở đầu câu.",
                                "Xác định vị trí đồ vật chính xác bằng 6 giới từ: in, on, under, next to, between, in front of.",
                            ],
                            "introduction": "Lỗi kinh điển của người Việt là dịch 'Có một cái bàn trong phòng' thành 'Have a table in the room' (SAI!). Trong tiếng Anh, để nói sự tồn tại ở một nơi nào đó, ta LUÔN dùng 'There is / There are'.",
                            "grammar": [
                                {
                                    "title": "There is / There are & Giới từ chỉ vị trí",
                                    "explanation": "'There is' đi với danh từ số ít hoặc không đếm được; 'There are' đi với danh từ số nhiều. Giới từ vị trí nối đồ vật với điểm mốc xung quanh.",
                                    "formula": "There is + a/an/some + N(ít/KĐĐ) | There are + (some/số) + N(nhiều) | (?) Is there...? / Are there...?",
                                    "usage": "in (bên trong), on (trên bề mặt), under (bên dưới), next to (bên cạnh), between A and B (ở giữa 2 vật), in front of (phía trước), behind (phía sau).",
                                    "conditions": "Trong phủ định và câu hỏi với số nhiều/không đếm được, kết hợp với 'any': 'There aren't any chairs' / 'Is there any milk?'.",
                                    "affirmative": ["There is a lamp on the desk.", "There are two chairs next to the table.", "The cat is under the sofa."],
                                    "negative": ["There isn't a TV in my bedroom.", "There aren't any windows in the bathroom."],
                                    "question": ["Is there a balcony in your apartment? — Yes, there is.", "Are there any books on the shelf? — No, there aren't."],
                                    "examples": [
                                        "The desk is between the bed and the window.",
                                        "My keys are on the table, next to my phone.",
                                    ],
                                    "common_mistakes": [
                                        "✗ Have two beds in the room. -> ✓ There are two beds in the room. (Không dùng 'Have' không có chủ ngữ)",
                                        "✗ There is two chairs. -> ✓ There are two chairs. (Số nhiều phải dùng There are)",
                                        "✗ The lamp is next the bed. -> ✓ The lamp is next to the bed. (Thiếu 'to' sau 'next')",
                                    ],
                                    "comparison": "I have a desk (Tôi sở hữu 1 cái bàn) vs. There is a desk in my room (Có 1 cái bàn ở trong phòng tôi).",
                                }
                            ],
                            "guided_practice": {
                                "title": "Kiểm tra số ít/số nhiều ngay sau There is/are",
                                "steps": [
                                    "1 vật (a desk, a bed) hoặc không đếm được (some water) -> There is.",
                                    "2 vật trở lên (two chairs, some books) -> There are.",
                                ],
                                "worked_example": "___ a sofa and two chairs -> 'There is a sofa and two chairs' (chia theo danh từ gần nhất 'a sofa').",
                            },
                            "independent_practice": {
                                "title": "Miêu tả 3 đồ vật trong phòng bạn",
                                "task": "Viết 3 câu dùng There is/There are kết hợp 3 giới từ khác nhau (on, under, next to / between).",
                                "self_check": ["Có câu nào quên 'to' trong 'next to' hay quên 'and' trong 'between A and B' không?"],
                            },
                            "summary": [
                                "Luôn dùng 'There is / There are' để nói 'Có...' ở một địa điểm (không dùng 'Have...').",
                                "Ghi nhớ cụm giới từ đủ chữ: next to, in front of, between A and B.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp từ vựng phòng & đồ vật (Bài 7.1) để mô tả không gian sống hoàn chỉnh.",
                                "next": "Bài 7.3 đọc bài quảng cáo cho thuê căn hộ thực tế có đầy đủ There is/are.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu miêu tả phòng ngủ ĐÚNG ngữ pháp:",
                                [
                                    "There is a desk next to the window.",
                                    "Have a desk next the window.",
                                    "There are a desk next to the window.",
                                    "There is a desk between the window.",
                                ],
                                "There is a desk next to the window.",
                                "'a desk' số ít dùng 'There is'; 'bên cạnh' là 'next to' ('between' cần 2 vật).",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp thành câu hỏi về căn hộ:",
                                ["Is", "there", "a", "balcony", "in", "your", "apartment?"],
                                "Câu hỏi Yes/No với There is đảo 'Is' lên đầu câu: 'Is there a...?'",
                            ),
                            _fill(
                                "Điền giới từ phù hợp: 'The study desk is ____ the bed and the wardrobe.'",
                                ["between"],
                                "Nằm ở giữa 2 vật (A and B) dùng giới từ 'between'.",
                                "7 chữ cái, bắt đầu bằng b",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u7-l3-reading-apartment-listing",
                        "title": "Bài 7.3: Đọc hiểu — Tin cho thuê căn hộ mini tại Đà Nẵng",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu mô tả căn hộ cho thuê, nhận biết tiện nghi có sẵn, không có sẵn và giá thuê.",
                        "estimated_minutes": 15,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt tiện nghi có sẵn ('There is / It has') và không có sẵn ('There isn't / No pets').",
                                "Đọc hiểu thông số phòng, vị trí và chi phí thuê nhà cơ bản.",
                            ],
                            "introduction": "Đọc tin cho thuê phòng hoặc mô tả khách sạn là kỹ năng cực kỳ thực tế khi đi học hay du lịch. Hãy đọc tin cho thuê căn hộ dưới đây.",
                            "reading": {
                                "objective": "Xác định số phòng, nội thất có sẵn, nội thất chưa có và quy định của căn hộ.",
                                "context": "Tin đăng cho thuê căn hộ dành cho sinh viên và người đi làm.",
                                "passage": "Bright Mini Apartment for Rent in Da Nang! This quiet apartment is on the third floor, five minutes from the beach. There is one bedroom, one modern bathroom, and a small kitchen. In the bedroom, there is a big bed, a wardrobe, and a wooden desk next to the window. In the kitchen, there is a new fridge and an electric stove, but there isn't a microwave. Outside, there is a sunny balcony with two chairs. Rent is $320 per month, including free Wi-Fi. Sorry, no pets allowed.",
                                "vocabulary_highlights": [
                                    "for rent — cho thuê",
                                    "floor (/flɔːr/) — tầng nhà (third floor = tầng 3)",
                                    "microwave (/ˈmaɪ.kroʊ.weɪv/) — lò vi sóng",
                                    "including (/ɪnˈkluː.dɪŋ/) — bao gồm",
                                ],
                                "translation_hint": "Căn hộ yên tĩnh tầng 3 ở Đà Nẵng, cách biển 5 phút. Có 1 phòng ngủ (giường lớn, tủ quần áo, bàn gỗ cạnh cửa sổ), 1 phòng tắm hiện đại, bếp nhỏ (tủ lạnh mới, bếp điện, không có lò vi sóng) và ban công có 2 ghế. Giá thuê $320/tháng đã gồm Wi-Fi miễn phí. Không cho nuôi thú cưng.",
                            },
                            "guided_practice": {
                                "title": "Chú ý từ đảo chiều 'but' trong bài đọc",
                                "steps": [
                                    "Khi gặp 'but' (nhưng), vế sau thường nêu điểm thiếu hoặc giới hạn (ví dụ: 'but there isn't a microwave').",
                                    "Kiểm tra câu cuối cùng của tin đăng — thường chứa quy định quan trọng ('no pets', 'no smoking').",
                                ],
                                "worked_example": "Does the kitchen have a microwave? -> 'but there isn't a microwave' -> No.",
                            },
                            "independent_practice": {
                                "title": "Đánh giá nhanh nhu cầu thuê nhà",
                                "task": "Giả sử bạn nuôi một chú mèo nhỏ và cần lò vi sóng. Căn hộ này có phù hợp với bạn không? Nêu 2 lý do bằng tiếng Anh đơn giản.",
                                "self_check": ["Bạn có tìm ra cả 2 điểm: 'no pets allowed' và 'there isn't a microwave' không?"],
                            },
                            "summary": [
                                "Chú ý 'but there isn't...' và quy định ở cuối tin đăng ('no pets allowed').",
                                "'per month' = mỗi tháng; 'including' = đã bao gồm.",
                            ],
                            "knowledge_connection": {
                                "previous": "Áp dụng từ vựng nhà cửa (7.1) và There is/are + giới từ (7.2) vào tin đăng thực tế.",
                                "next": "Bài 7.4 luyện nghe – nói tìm đồ vật thất lạc và hỏi về căn phòng.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Đồ dùng nào KHÔNG có sẵn trong nhà bếp của căn hộ?",
                                ["Lò vi sóng (microwave)", "Tủ lạnh mới (new fridge)", "Bếp điện (electric stove)", "Cửa sổ"],
                                "Lò vi sóng (microwave)",
                                "Tin đăng ghi rõ: 'there is a new fridge and an electric stove, but there isn't a microwave.'",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "Giá thuê căn hộ là bao nhiêu và nằm ở tầng mấy?",
                                ["$320/tháng, tầng 3", "$320/tháng, tầng 5", "$230/tháng, tầng 3", "$350/tháng, tầng 1"],
                                "$320/tháng, tầng 3",
                                "'on the third floor... Rent is $320 per month, including free Wi-Fi.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Người thuê được phép nuôi mèo hoặc chó trong căn hộ này.",
                                False,
                                "Sai. Cuối bài ghi: 'Sorry, no pets allowed.'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u7-l4-listening-speaking-finding-objects",
                        "title": "Bài 7.4: Nghe & Nói — Hỏi tìm đồ vật trong nhà",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu vị trí các đồ vật hằng ngày (chìa khóa, kính, ba lô) và thực hành hỏi đáp 'Where is / Where are...?'.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt câu hỏi số ít 'Where is my...?' (It's...) và số nhiều 'Where are my...?' (They're...).",
                                "Nghe chính xác giới từ vị trí (on, under, next to, behind, in) trong hội thoại sinh hoạt.",
                            ],
                            "introduction": "Mỗi sáng vội đi học hay đi làm, câu hỏi bạn dùng nhiều nhất ở nhà là: 'Where are my keys?' (Chìa khóa đâu rồi?) hay 'Where is my backpack?'. Lưu ý: 'keys' và 'glasses' (kính mắt) luôn là SỐ NHIỀU nên phải hỏi 'Where ARE my keys/glasses?'.",
                            "listening": {
                                "objective": "Nghe chính xác vị trí của chìa khóa, kính mắt và chiếc ba lô trong hội thoại.",
                                "audio_status": "tts_only",
                                "audio_note": AUDIO_NOTE,
                                "audio_text": "Mom, I'm late! Where are my keys? Let me look. Are they on your desk? No, they aren't. Oh, I see them! They are on the kitchen table, next to the fruit bowl. Thanks, Mom! And where is my backpack? It's under the chair in the living room. What about my glasses? Haha, they are on your head!",
                                "script": [
                                    "Minh: Mom, I'm late! Where are my keys?",
                                    "Mom: Let me look. Are they on your desk?",
                                    "Minh: No, they aren't.",
                                    "Mom: Oh, I see them! They are on the kitchen table, next to the fruit bowl.",
                                    "Minh: Thanks, Mom! And where is my backpack?",
                                    "Mom: It's under the chair in the living room.",
                                    "Minh: What about my glasses?",
                                    "Mom: Haha, they are on your head!",
                                ],
                                "key_phrases": [
                                    "I'm late! — Con bị trễ rồi!",
                                    "Where are my keys / glasses? — Chìa khóa / kính của con đâu?",
                                    "It's under the chair — Nó ở dưới cái ghế",
                                ],
                                "speaker_notes": "Chú ý sự khác biệt: backpack (số ít -> Where is / It's) vs. keys & glasses (số nhiều -> Where are / They're).",
                            },
                            "speaking": {
                                "topic": "Hỏi tìm đồ vật bị thất lạc trong nhà",
                                "situation": "Bạn chuẩn bị ra khỏi nhà nhưng không thấy điện thoại, chìa khóa và ba lô của mình.",
                                "objective": "Hỏi vị trí đồ vật số ít & số nhiều đúng ngữ pháp và trả lời dùng đúng giới từ.",
                                "useful_expressions": [
                                    "Where is my phone / wallet / backpack?",
                                    "Where are my keys / glasses / shoes?",
                                    "It's on / under / next to the...",
                                    "They're in / behind the...",
                                ],
                                "sample_dialogue": [
                                    "A: Excuse me, where is my notebook?",
                                    "B: It's on the desk, next to your laptop.",
                                    "A: Thanks! And where are my keys?",
                                    "B: They're in your bag.",
                                ],
                                "guided_task": "Đặt 2 câu hỏi tìm đồ số ít (Where is...) và 2 câu hỏi tìm đồ số nhiều (Where are...) rồi tự trả lời.",
                                "independent_task": "Mô tả vị trí chính xác của 3 đồ vật bạn đang để trên bàn hoặc trong phòng ngay lúc này.",
                                "prompts": [
                                    "Ask where one singular item is (phone/bag).",
                                    "Ask where one plural item is (keys/glasses/shoes).",
                                    "Describe the location using on, under, or next to.",
                                ],
                                "evaluation_criteria": [
                                    "Dùng đúng 'is / It's' cho số ít và 'are / They're' cho số nhiều.",
                                    "Phát âm rõ các giới từ vị trí.",
                                ],
                                "tips": "Kính mắt (glasses), giày (shoes), chìa khóa chùm (keys) luôn đi với 'are / they'.",
                            },
                            "guided_practice": {
                                "title": "Phân loại nhanh Số ít vs. Số nhiều với đồ dùng cá nhân",
                                "steps": [
                                    "Số ít (Where is...? -> It's...): phone, wallet, backpack, laptop, watch.",
                                    "Số nhiều (Where are...? -> They're...): keys, glasses, shoes, headphones.",
                                ],
                                "worked_example": "Where are my glasses? -> They are on the table.",
                            },
                            "independent_practice": {
                                "title": "Trò chơi tự hỏi – đáp nhanh",
                                "task": "Chọn 1 món đồ số ít và 1 món đồ số nhiều trên bàn bạn, đọc to cặp câu hỏi và trả lời.",
                                "self_check": ["Bạn có dùng nhầm 'Where is my glasses?' không?"],
                            },
                            "summary": [
                                "Số ít: Where is my [item]? -> It's [preposition]...",
                                "Số nhiều: Where are my [items]? -> They're [preposition]...",
                            ],
                            "knowledge_connection": {
                                "previous": "Luyện nghe – nói phản xạ với giới từ vị trí từ Bài 7.2.",
                                "next": "Bài 7.5 viết đoạn văn miêu tả căn phòng yêu thích trong nhà bạn.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Trong đoạn nghe, chùm chìa khóa của Minh ở đâu?",
                                [
                                    "Trên bàn bếp, cạnh tô trái cây",
                                    "Trên bàn học của Minh",
                                    "Dưới ghế ở phòng khách",
                                    "Trong ba lô của Minh",
                                ],
                                "Trên bàn bếp, cạnh tô trái cây",
                                "Mẹ nói: 'They are on the kitchen table, next to the fruit bowl.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "Chiếc ba lô (backpack) của Minh nằm ở đâu?",
                                ["Dưới ghế ở phòng khách", "Trên đầu Minh", "Trên bàn bếp", "Ngoài ban công"],
                                "Dưới ghế ở phòng khách",
                                "Mẹ trả lời: 'It's under the chair in the living room.'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Với từ 'glasses' (kính mắt), ta hỏi 'Where are my glasses?' thay vì 'Where is my glasses?'.",
                                True,
                                "Đúng. 'glasses' luôn ở dạng số nhiều nên đi với 'are' và đại từ 'they'.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u7-l5-writing-my-room",
                        "title": "Bài 7.5: Viết & Ôn tập Unit 7 — Miêu tả căn phòng hoặc ngôi nhà của bạn",
                        "skill_focus": "writing",
                        "objective": "Viết đoạn văn 6–7 câu miêu tả ngôi nhà hoặc phòng ngủ dùng There is/There are, giới từ vị trí và tính từ.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Sắp xếp mô tả không gian có trật tự (tổng quan căn phòng -> đồ vật lớn -> chi tiết nhỏ -> cảm nhận).",
                                "Tổng hợp chuẩn xác There is/There are, phủ định There isn't/aren't và giới từ vị trí.",
                            ],
                            "introduction": "Một đoạn miêu tả không gian hay đi từ tổng quan (căn phòng nhỏ hay sáng, ở tầng mấy) đến vị trí các đồ vật chính. Hãy áp dụng công thức này để viết về căn phòng của bạn.",
                            "writing": {
                                "objective": "Viết đoạn văn 6–7 câu mô tả phòng ngủ hoặc phòng khách nhà bạn.",
                                "prompt": "Viết đoạn văn 6–7 câu với chủ đề 'My Favorite Room' miêu tả vị trí các đồ vật trong phòng và lý do bạn thích căn phòng đó.",
                                "instructions": "Sử dụng ít nhất 2 câu 'There is / There are', 1 câu phủ định 'There isn't / There aren't' và 3 giới từ vị trí khác nhau.",
                                "structure": [
                                    "Tổng quan (1–2 câu): My favorite room is my bedroom. It is small but bright and quiet.",
                                    "Mô tả đồ vật (3–4 câu): There is a bed... Next to the bed, there is... On the desk, there are...",
                                    "Điểm không có & cảm nhận (1–2 câu): There isn't a TV in my room, so I can study well. I love my room!",
                                ],
                                "key_language": [
                                    "My favorite room is...",
                                    "There is a ... next to / between / on ...",
                                    "There are ... / There isn't a ...",
                                    "bright, quiet, clean, comfortable",
                                ],
                                "sample_answer": "My favorite room in my house is my bedroom. It is not very big, but it is clean and bright. There is a comfortable bed next to the wall and a wooden desk in front of the window. On my desk, there is a small lamp and there are many English books. Under the desk, there is a small bin. There isn't a TV in my bedroom, so it is very quiet for studying. I love relaxing there every evening.",
                                "rubric": [
                                    "Có câu mở tổng quan và câu kết cảm nhận rõ ràng.",
                                    "Dùng chính xác There is / There are / There isn't (không dùng 'Have' ở đầu câu).",
                                    "Sử dụng đúng ít nhất 3 giới từ vị trí.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Tránh lỗi liệt kê nhàm chán bằng đảo giới từ lên đầu câu",
                                "steps": [
                                    "Thay vì mọi câu đều bắt đầu bằng 'There is...', thỉnh thoảng đưa vị trí lên đầu: 'On my desk, there is a lamp.'",
                                    "Đặt dấu phẩy sau cụm vị trí ở đầu câu.",
                                ],
                                "worked_example": "Next to the window, there is a wooden desk.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn miêu tả căn phòng của bạn",
                                "task": "Nhập 6–7 câu miêu tả căn phòng của bạn vào khung Luyện viết và rà soát theo rubric.",
                                "self_check": ["Có câu nào dùng sai 'There is' cho danh từ số nhiều không?"],
                            },
                            "summary": [
                                "Bố cục miêu tả không gian: Tổng quan -> Đồ vật + vị trí -> Điểm không có -> Cảm nhận.",
                                "Đưa cụm giới từ lên đầu câu ('On the desk, there is...') giúp đoạn văn sinh động hơn.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp toàn bộ từ vựng và ngữ pháp không gian sống của Unit 7.",
                                "next": "Unit 8 mở rộng không gian ra ngoài phố: Địa điểm trong thành phố và Hỏi – Chỉ đường.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu miêu tả phòng ĐÚNG hoàn toàn:",
                                [
                                    "On my desk, there is a lamp and there are two notebooks.",
                                    "On my desk, have a lamp and two notebooks.",
                                    "In my desk, there are a lamp and two notebooks.",
                                    "On my desk, there is two notebooks and a lamp.",
                                ],
                                "On my desk, there is a lamp and there are two notebooks.",
                                "Đặt trên bề mặt bàn dùng 'On'; số ít 'a lamp' dùng 'there is', số nhiều 'two notebooks' dùng 'there are'.",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp thành câu phủ định miêu tả phòng ngủ:",
                                ["There", "isn't", "a", "TV", "in", "my", "bedroom."],
                                "Phủ định số ít dùng 'There isn't a + N'.",
                            ),
                            _fill(
                                "Điền 'is' hoặc 'are': 'Where ____ my keys? — They ____ on the table.' (2 từ cách nhau 1 dấu cách)",
                                ["are are"],
                                "'keys' là danh từ số nhiều nên cả câu hỏi và câu trả lời đều dùng 'are'.",
                                "2 động từ To Be (is/are), cách nhau 1 dấu cách",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "Chọn câu dùng There isn't / There aren't ĐÚNG ngữ pháp:",
                        [
                            "There aren't any chairs on the balcony.",
                            "There isn't any chairs on the balcony.",
                            "Have not any chairs on the balcony.",
                            "There aren't some chairs on the balcony.",
                        ],
                        "There aren't any chairs on the balcony.",
                        "'chairs' số nhiều ở thể phủ định dùng 'There aren't any'.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "Câu nào dùng giới từ vị trí ĐÚNG?",
                        [
                            "The lamp is next to the bed.",
                            "The lamp is next the bed.",
                            "The lamp is between the bed.",
                            "The lamp is in front the bed.",
                        ],
                        "The lamp is next to the bed.",
                        "Giới từ đúng là 'next to' và 'in front of'; 'between' cần 2 vật (between A and B).",
                        "grammar_practice",
                        15,
                    ),
                    _fill(
                        "Điền 1 từ: 'Where are my ____? I cannot read without them!' (kính mắt)",
                        ["glasses"],
                        "'glasses' là danh từ số nhiều chỉ kính mắt.",
                        "7 chữ cái, bắt đầu bằng g",
                        15,
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 8: PLACES IN TOWN & ASKING FOR DIRECTIONS
            # -----------------------------------------------------------------
            {
                "title": "Unit 8: Places in Town & Asking for Directions",
                "description": "Địa điểm công cộng trong thành phố, câu mệnh lệnh chỉ đường (Imperatives) và giao tiếp hỏi – chỉ đường thực tế.",
                "lessons": [
                    {
                        "slug": "en-a1-u8-l1-places-in-town-vocab",
                        "title": "Bài 8.1: Địa điểm trong thành phố & Vị trí khu phố",
                        "skill_focus": "vocabulary",
                        "objective": "Gọi tên các địa điểm công cộng thiết yếu và mô tả vị trí tòa nhà bằng opposite / across from / on the corner.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Gọi tên 8+ địa điểm phổ biến (supermarket, pharmacy, bank, post office, bus stop, hospital, park, bookstore).",
                                "Dùng giới từ chỉ vị trí đường phố: opposite / across from (đối diện), on the corner of (ở góc đường).",
                            ],
                            "introduction": "Khi đến một thành phố mới, biết gọi tên nhà thuốc (pharmacy), trạm xe buýt (bus stop) hay siêu thị (supermarket) là kỹ năng sinh tồn cực kỳ quan trọng.",
                            "vocabulary": [
                                {
                                    "word": "pharmacy",
                                    "reading": "/ˈfɑːr.mə.si/",
                                    "pos": "noun",
                                    "meaning": "hiệu thuốc, nhà thuốc",
                                    "example": "Is there a pharmacy near here?",
                                    "example_vi": "Có hiệu thuốc nào gần đây không?",
                                    "collocations": ["a 24-hour pharmacy", "go to the pharmacy"],
                                    "context": "Ở Anh còn gọi là 'chemist's', ở Mỹ và quốc tế dùng phổ biến 'pharmacy / drugstore'.",
                                    "common_mistake": "Đọc sai chữ 'ph' thành /p/ (ph luôn đọc là /f/: /ˈfɑːr.mə.si/).",
                                },
                                {
                                    "word": "bus stop / train station",
                                    "reading": "/ˈbʌs stɑːp/ — /ˈtreɪn ˌsteɪ.ʃən/",
                                    "pos": "noun phrase",
                                    "meaning": "trạm dừng xe buýt / nhà ga tàu hỏa",
                                    "example": "The bus stop is right in front of the supermarket.",
                                    "example_vi": "Trạm xe buýt nằm ngay trước siêu thị.",
                                    "collocations": ["at the bus stop", "near the train station"],
                                    "context": "Dùng giới từ 'at' khi nói đang đứng chờ tại trạm ('at the bus stop').",
                                    "common_mistake": "Nhầm 'bus stop' (điểm dừng nhỏ ngoài đường) với 'bus station' (bến xe lớn).",
                                },
                                {
                                    "word": "opposite / across from",
                                    "reading": "/ˈɑː.pə.zɪt/ — /əˈkrɑːs frʌm/",
                                    "pos": "preposition",
                                    "meaning": "đối diện (bên kia đường)",
                                    "example": "The bank is opposite the post office.",
                                    "example_vi": "Ngân hàng nằm đối diện bưu điện.",
                                    "collocations": ["across from the park", "opposite the hospital"],
                                    "context": "'opposite' không có 'to' đứng sau (opposite the bank, NOT opposite to the bank ở A1 chuẩn hiện đại).",
                                    "common_mistake": "Viết 'across the park' (có nghĩa là đi xuyên qua) thay vì 'across from the park' (đối diện).",
                                    "confusable_with": "across from (đối diện) vs. across (băng qua).",
                                },
                                {
                                    "word": "on the corner",
                                    "reading": "/ɑːn ðə ˈkɔːr.nɚ/",
                                    "pos": "phrase",
                                    "meaning": "ở góc đường / góc ngã tư",
                                    "example": "There is a nice bakery on the corner of Main Street.",
                                    "example_vi": "Có một tiệm bánh ngon ở góc đường Main.",
                                    "collocations": ["on the corner of ... Street", "around the corner"],
                                    "context": "Dùng giới từ 'on' cho góc đường ngoài trời ('on the corner').",
                                    "common_mistake": "Dùng 'in the corner' (thường chỉ góc bên trong một căn phòng).",
                                },
                                {
                                    "word": "neighborhood",
                                    "reading": "/ˈneɪ.bɚ.hʊd/",
                                    "pos": "noun",
                                    "meaning": "khu phố, khu dân cư xung quanh",
                                    "example": "My neighborhood is quiet and safe.",
                                    "example_vi": "Khu phố tôi ở yên tĩnh và an toàn.",
                                    "collocations": ["in my neighborhood", "a quiet neighborhood"],
                                    "context": "Từ tuyệt vời để mở đầu khi miêu tả nơi bạn sống.",
                                    "common_mistake": "Nhầm 'neighbor' (người hàng xóm) với 'neighborhood' (khu phố).",
                                },
                            ],
                            "guided_practice": {
                                "title": "Định vị một tòa nhà bằng 2 điểm mốc",
                                "steps": [
                                    "Dùng 'opposite / across from' khi hai nơi ở hai bên đường đối diện nhau.",
                                    "Dùng 'next to' khi sát cạnh nhau; 'on the corner' khi ở ngã tư.",
                                ],
                                "worked_example": "The bookstore is on the corner, opposite the bank.",
                            },
                            "independent_practice": {
                                "title": "Mô tả 3 địa điểm gần nhà bạn",
                                "task": "Nói 3 câu dùng 'There is a...' + giới từ (near, next to, opposite) để giới thiệu khu phố của bạn.",
                                "self_check": ["Bạn đã dùng đúng 'across from' (có 'from') chưa?"],
                            },
                            "summary": [
                                "Địa điểm thiết yếu: pharmacy, supermarket, bank, post office, bus stop, hospital, bookstore.",
                                "Vị trí đường phố: opposite / across from (đối diện), on the corner (ở góc phố).",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng There is/are & giới từ vị trí từ trong nhà (Unit 7) ra khu phố.",
                                "next": "Bài 8.2 học Câu mệnh lệnh (Imperatives) để chỉ đường rõ ràng, ngắn gọn.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Bạn cần mua thuốc cảm. Bạn nên hỏi tìm địa điểm nào?",
                                ["a pharmacy", "a post office", "a bookstore", "a bank"],
                                "a pharmacy",
                                "'pharmacy' là hiệu thuốc / nhà thuốc.",
                                "vocabulary_practice",
                            ),
                            _mcq(
                                "Chọn câu ĐÚNG nghĩa 'Công viên nằm đối diện siêu thị':",
                                [
                                    "The park is across from the supermarket.",
                                    "The park is across the supermarket.",
                                    "The park is next the supermarket.",
                                    "The park is under the supermarket.",
                                ],
                                "The park is across from the supermarket.",
                                "'across from' (hoặc 'opposite') có nghĩa là đối diện bên kia đường.",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "Điền 1 giới từ: 'There is a small café ____ the corner of Le Loi Street.'",
                                ["on"],
                                "Góc đường ngoài trời dùng cụm cố định 'on the corner'.",
                                "at, on hoặc in",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u8-l2-imperatives-directions",
                        "title": "Bài 8.2: Câu mệnh lệnh (Imperatives) & Cấu trúc Hỏi – Chỉ đường",
                        "skill_focus": "grammar",
                        "objective": "Sử dụng câu mệnh lệnh khẳng định/phủ định (Go straight, Turn left, Don't turn right) và hỏi đường lịch sự.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Tạo câu mệnh lệnh chỉ đường bắt đầu trực tiếp bằng động từ nguyên mẫu (không cần chủ ngữ 'You').",
                                "Hỏi đường lịch sự với 'Excuse me, how do I get to...?' và 'Is there a ... near here?'.",
                            ],
                            "introduction": "Khi chỉ đường, người nói cần câu ngắn, rõ và trực tiếp. Đó là lý do tiếng Anh dùng Câu mệnh lệnh (Imperatives) bắt đầu ngay bằng động từ nguyên mẫu: 'Go straight', 'Turn left', 'Cross the street'.",
                            "grammar": [
                                {
                                    "title": "Câu mệnh lệnh (Imperatives) trong chỉ đường",
                                    "explanation": "Câu mệnh lệnh không cần chủ ngữ, bắt đầu bằng động từ nguyên mẫu (V). Thể phủ định đặt 'Don't' trước động từ nguyên mẫu. Có thể thêm 'please' để lịch sự hơn.",
                                    "formula": "(+) V (nguyên mẫu) + ...  |  (-) Don't + V (nguyên mẫu) + ...  |  (?) Excuse me, how do I get to the [place]?",
                                    "usage": "Go straight ahead (đi thẳng), Turn left/right at the traffic lights (rẽ trái/phải ở đèn giao thông), Walk past the bank (đi ngang qua ngân hàng), Take the first/second left (rẽ trái ở ngã rẽ thứ nhất/hai).",
                                    "conditions": "Chú ý KHÔNG thêm 'to' vào 'Go straight' và KHÔNG dùng 'You go straight' khi đang ra chỉ dẫn nhanh.",
                                    "affirmative": ["Go straight ahead for two blocks.", "Turn right at the traffic lights.", "Cross the street at the zebra crossing."],
                                    "negative": ["Don't turn left here — it's a one-way street.", "Don't cross on a red light."],
                                    "question": ["Excuse me, how do I get to the train station?", "Excuse me, where is the nearest bank?"],
                                    "examples": [
                                        "Walk past the pharmacy, then turn left. The post office is on your right.",
                                        "It takes about five minutes on foot.",
                                    ],
                                    "common_mistakes": [
                                        "✗ Go straight to ahead. -> ✓ Go straight ahead. (Không có 'to')",
                                        "✗ Turn to left -> ✓ Turn left (Không có 'to' trước left/right)",
                                        "✗ No turn right! -> ✓ Don't turn right! (Phủ định mệnh lệnh luôn dùng Don't)",
                                    ],
                                    "comparison": "Turn left (động từ chỉ hướng rẽ — không có 'the') vs. It's on your left / on the left (vị trí ở phía bên trái — có 'your/the').",
                                }
                            ],
                            "guided_practice": {
                                "title": "Công thức chỉ đường 3 bước rõ ràng",
                                "steps": [
                                    "Bước 1 — Đi thẳng/vượt mốc: 'Go straight ahead for two blocks / Walk past the park.'",
                                    "Bước 2 — Rẽ hướng: 'Turn left/right at the traffic lights.'",
                                    "Bước 3 — Chốt vị trí đích: 'The [place] is on your left/right, opposite the...'",
                                ],
                                "worked_example": "Go straight ahead, turn right at the bank, and the library is on your left.",
                            },
                            "independent_practice": {
                                "title": "Viết chỉ dẫn 3 bước từ cửa nhà ra đường chính",
                                "task": "Tự viết 3 câu mệnh lệnh chỉ đường đi từ nhà bạn đến một quán cà phê hoặc siêu thị gần nhất.",
                                "self_check": ["Có viết nhầm 'Turn to left' hay 'No turn' không?"],
                            },
                            "summary": [
                                "Mệnh lệnh: (+) V nguyên mẫu (Go straight, Turn left) | (-) Don't + V nguyên mẫu (Don't turn right).",
                                "Phân biệt: 'Turn left' (rẽ trái — hành động) vs. 'It's on your left' (ở bên trái bạn — vị trí).",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp tên địa điểm (Bài 8.1) với động từ chỉ hướng.",
                                "next": "Bài 8.3 đọc bản đồ và hướng dẫn đường đi đến bảo tàng.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu chỉ đường ĐÚNG chuẩn tiếng Anh:",
                                [
                                    "Go straight ahead and turn left at the traffic lights.",
                                    "Go straight to ahead and turn to left at the traffic lights.",
                                    "Going straight ahead and turning left at the traffic lights.",
                                    "You going straight and turn the left at traffic lights.",
                                ],
                                "Go straight ahead and turn left at the traffic lights.",
                                "Câu mệnh lệnh dùng động từ nguyên mẫu 'Go straight ahead' và 'turn left' (không có 'to').",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp thành câu hỏi đường lịch sự:",
                                ["Excuse", "me,", "how", "do", "I", "get", "to", "the", "bank?"],
                                "Cấu trúc hỏi đường kinh điển: Excuse me, how do I get to the [place]?",
                            ),
                            _fill(
                                "Điền dạng phủ định mệnh lệnh (1 từ viết tắt): '____ turn right here; it is a one-way street.'",
                                ["Don't", "Do not"],
                                "Mệnh lệnh phủ định luôn dùng 'Don't + V nguyên mẫu'.",
                                "Phủ định của câu mệnh lệnh",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u8-l3-reading-city-directions",
                        "title": "Bài 8.3: Đọc hiểu — Hướng dẫn đường đi đến Bảo tàng Thành phố",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu email hướng dẫn đường đi nhiều bước và xác định đúng lộ trình, mốc rẽ và thời gian đi bộ.",
                        "estimated_minutes": 15,
                        "content": {
                            "learning_objectives": [
                                "Theo dõi đúng trình tự các bước chỉ đường (First, Walk past, Turn right, On your left).",
                                "Phân biệt thời gian đi bộ ('on foot') và khoảng cách theo dãy phố ('blocks').",
                            ],
                            "introduction": "Khi đi du lịch hoặc hẹn gặp bạn ở một địa điểm mới, bạn thường nhận được tin nhắn chỉ đường từng bước. Hãy đọc hướng dẫn từ trạm xe buýt đến Bảo tàng Thành phố.",
                            "reading": {
                                "objective": "Xác định chính xác hướng rẽ, tòa nhà đối diện bảo tàng và thời gian đi bộ.",
                                "context": "Tin nhắn hướng dẫn đường đi từ hướng dẫn viên cho khách du lịch.",
                                "passage": "Hi David! Here is how to get from Central Bus Stop to the City Museum on foot. First, walk out of the bus stop and go straight ahead along Nguyen Hue Street for two blocks. Walk past a big bookstore and a pharmacy on your right. At the traffic lights, turn left onto Le Loi Street. Continue walking for about three minutes. The City Museum is a large white building on your left, right opposite Green Park. Don't worry — it only takes ten minutes on foot!",
                                "vocabulary_highlights": [
                                    "on foot (/ɑːn fʊt/) — đi bộ",
                                    "block (/blɑːk/) — dãy phố (khoảng cách giữa 2 ngã tư)",
                                    "traffic lights (/ˈtræf.ɪk laɪts/) — đèn giao thông",
                                    "continue (/kənˈtɪn.juː/) — tiếp tục",
                                ],
                                "translation_hint": "Từ trạm xe buýt trung tâm: đi thẳng dọc đường Nguyễn Huệ 2 dãy phố, đi qua hiệu sách và nhà thuốc bên phải. Đến đèn giao thông thì rẽ trái vào đường Lê Lợi, đi tiếp khoảng 3 phút. Bảo tàng Thành phố là tòa nhà trắng lớn bên trái bạn, đối diện Công viên Xanh. Chỉ mất 10 phút đi bộ.",
                            },
                            "guided_practice": {
                                "title": "Vẽ nháp lộ trình khi đọc bài chỉ đường",
                                "steps": [
                                    "Vẽ mũi tên thẳng (2 blocks -> qua bookstore & pharmacy bên phải).",
                                    "Đến đèn giao thông -> vẽ mũi tên rẽ trái vào Le Loi Street.",
                                    "Đích: tòa nhà trắng bên trái, đối diện Green Park.",
                                ],
                                "worked_example": "Mốc rẽ trái là gì? -> traffic lights.",
                            },
                            "independent_practice": {
                                "title": "Tóm tắt lộ trình trong 3 gạch đầu dòng tiếng Anh",
                                "task": "Tóm tắt ngắn chỉ dẫn trên thành 3 bước lệnh ngắn (1. Go straight... 2. Turn left... 3. Look on your left...).",
                                "self_check": ["Bạn đã ghi nhớ cụm 'on foot' (không nói 'by foot') chưa?"],
                            },
                            "summary": [
                                "Đi bộ dùng 'on foot' (tương phản với 'by bus / by train / by car').",
                                "Đọc bài chỉ đường hiệu quả nhất là đánh dấu từng điểm mốc (bookstore, traffic lights, Green Park).",
                            ],
                            "knowledge_connection": {
                                "previous": "Áp dụng địa điểm (8.1) và câu mệnh lệnh (8.2) vào tin nhắn chỉ đường thực tế.",
                                "next": "Bài 8.4 luyện nghe – nói hỏi đường trực tiếp ngoài phố.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Đến đèn giao thông (traffic lights), David cần rẽ theo hướng nào?",
                                ["Rẽ trái vào đường Lê Lợi", "Rẽ phải vào đường Nguyễn Huệ", "Đi thẳng thêm 2 dãy phố", "Quay lại trạm xe buýt"],
                                "Rẽ trái vào đường Lê Lợi",
                                "Bài đọc nêu rõ: 'At the traffic lights, turn left onto Le Loi Street.'",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "Bảo tàng Thành phố nằm đối diện địa điểm nào và mất bao lâu đi bộ?",
                                ["Đối diện Green Park, mất 10 phút đi bộ", "Đối diện hiệu sách, mất 3 phút đi bộ", "Đối diện nhà thuốc, mất 10 phút đi xe buýt", "Đối diện trạm xe buýt, mất 5 phút"],
                                "Đối diện Green Park, mất 10 phút đi bộ",
                                "Bài ghi: 'right opposite Green Park. Don't worry — it only takes ten minutes on foot!'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Để nói 'đi bộ', cụm từ đúng là 'on foot'.",
                                True,
                                "Đúng. Phương tiện dùng 'by' (by bus, by car), riêng đi bộ dùng 'on foot'.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u8-l4-listening-speaking-asking-directions",
                        "title": "Bài 8.4: Nghe & Nói — Hỏi đường lịch sự ngoài phố",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu chỉ dẫn đường đi ngoài phố và thực hành mở lời lịch sự ('Excuse me...'), hỏi lại khi nghe chưa rõ.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Nghe bắt điểm rẽ (first right, second left) và khoảng cách đi bộ.",
                                "Biết mở lời lịch sự bằng 'Excuse me' và xác nhận lại hướng đi để không bị lạc.",
                            ],
                            "introduction": "Khi hỏi đường người lạ trên phố, bắt đầu bằng 'Excuse me' luôn tạo thiện cảm. Và nếu người ta nói hơi nhanh, bạn hoàn toàn có thể hỏi lại: 'Sorry, turn right at the bank?' để chắc chắn 100%.",
                            "listening": {
                                "objective": "Nghe đúng điểm rẽ, vị trí của hiệu thuốc và thời gian đi bộ.",
                                "audio_status": "tts_only",
                                "audio_note": AUDIO_NOTE,
                                "audio_text": "Excuse me! Is there a pharmacy near here? Yes, there is one on Tran Phu Street. How do I get there? Go straight ahead and take the first right. Walk past the coffee shop, and the pharmacy is on your right, next to the bank. Is it far? No, not at all. It's about four minutes on foot. Thank you very much! You're welcome!",
                                "script": [
                                    "Tourist: Excuse me! Is there a pharmacy near here?",
                                    "Local: Yes, there is one on Tran Phu Street.",
                                    "Tourist: How do I get there?",
                                    "Local: Go straight ahead and take the first right. Walk past the coffee shop, and the pharmacy is on your right, next to the bank.",
                                    "Tourist: Is it far?",
                                    "Local: No, not at all. It's about four minutes on foot.",
                                    "Tourist: Thank you very much!",
                                    "Local: You're welcome!",
                                ],
                                "key_phrases": [
                                    "Excuse me! — Xin lỗi cho tôi hỏi!",
                                    "take the first right — rẽ phải ở ngã rẽ đầu tiên",
                                    "Is it far? — Có xa không?",
                                    "Not at all — Không hề / Không có gì đâu",
                                ],
                                "speaker_notes": "Chú ý câu hỏi ngắn rất thực tế 'Is it far?' (Có xa không?).",
                            },
                            "speaking": {
                                "topic": "Hỏi và chỉ đường trên phố",
                                "situation": "Một du khách nước ngoài hỏi bạn đường tới trạm xe buýt hoặc ngân hàng gần nhất.",
                                "objective": "Đóng vai cả người hỏi đường lịch sự và người chỉ đường rõ ràng trong 3 bước.",
                                "useful_expressions": [
                                    "Excuse me, how do I get to the [place]?",
                                    "Go straight ahead and take the first left/right.",
                                    "It's on your left/right, next to / opposite the...",
                                    "It's about five minutes on foot. You're welcome!",
                                ],
                                "sample_dialogue": [
                                    "Tourist: Excuse me, is there a bank near here?",
                                    "You: Yes! Go straight ahead, then turn left at the supermarket. It's on your right.",
                                    "Tourist: Is it far?",
                                    "You: No, about three minutes on foot.",
                                ],
                                "guided_task": "Đọc to vai Local để chỉ đường đến hiệu thuốc, chú ý lên giọng nhẹ ở cuối câu 'You're welcome!'.",
                                "independent_task": "Tự chỉ đường cho du khách từ vị trí hiện tại của bạn ra trạm xe buýt hoặc siêu thị gần nhất.",
                                "prompts": [
                                    "Open politely with 'Excuse me' and ask for a place.",
                                    "Give 2 clear direction steps with imperatives.",
                                    "State the walking time using 'on foot'.",
                                ],
                                "evaluation_criteria": [
                                    "Mở đầu bằng 'Excuse me' và kết thúc bằng 'Thank you / You're welcome'.",
                                    "Dùng câu mệnh lệnh đúng chuẩn (Go straight, Turn left/right).",
                                ],
                                "tips": "Đừng ngại nhắc lại hướng rẽ ('So, first right, next to the bank?') — đó là kỹ năng giao tiếp rất tự nhiên.",
                            },
                            "guided_practice": {
                                "title": "Phân biệt 'Excuse me' và 'I'm sorry'",
                                "steps": [
                                    "'Excuse me': dùng TRƯỚC khi làm phiền ai đó để hỏi đường, gọi phục vụ, nhờ nhường lối.",
                                    "'I'm sorry': dùng SAU khi mình đã lỡ làm sai hoặc gây bất tiện.",
                                ],
                                "worked_example": "Muốn hỏi đường người lạ -> 'Excuse me, where is the bus stop?' (KHÔNG mở đầu bằng 'Sorry' quá nặng).",
                            },
                            "independent_practice": {
                                "title": "Thực hành 2 vai trong 30 giây",
                                "task": "Tự đóng vai du khách hỏi đường đến 'post office' và tự chỉ đường 2 bước.",
                                "self_check": ["Bạn đã dùng đúng 'take the first right' thay vì 'turn first right' chưa?"],
                            },
                            "summary": [
                                "Hỏi đường lịch sự: 'Excuse me, is there a ... near here?' / 'How do I get there?'",
                                "Hỏi khoảng cách: 'Is it far?' -> 'No, about [X] minutes on foot.'",
                            ],
                            "knowledge_connection": {
                                "previous": "Chuyển kỹ năng đọc chỉ đường (8.3) sang phản xạ nghe – nói thực tế.",
                                "next": "Bài 8.5 viết tin nhắn mô tả khu phố và chỉ đường đến nhà bạn.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Người dân địa phương hướng dẫn du khách rẽ ở đâu để đến hiệu thuốc?",
                                ["Đi thẳng rồi rẽ phải ở ngã rẽ đầu tiên", "Rẽ trái ngay ở góc đường", "Đi thẳng 4 dãy phố không rẽ", "Bắt xe buýt đến đường Trần Phú"],
                                "Đi thẳng rồi rẽ phải ở ngã rẽ đầu tiên",
                                "Hướng dẫn rõ: 'Go straight ahead and take the first right.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "Hiệu thuốc nằm cạnh địa điểm nào và cách bao xa?",
                                ["Cạnh ngân hàng, khoảng 4 phút đi bộ", "Đối diện ngân hàng, khoảng 10 phút đi bộ", "Cạnh quán cà phê, khoảng 15 phút đi bộ", "Trong siêu thị, khoảng 2 phút"],
                                "Cạnh ngân hàng, khoảng 4 phút đi bộ",
                                "Hội thoại nói: 'next to the bank... It's about four minutes on foot.'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Khi muốn mở lời hỏi đường người lạ, cụm từ phù hợp nhất là 'Excuse me'.",
                                True,
                                "Đúng. 'Excuse me' dùng để thu hút sự chú ý một cách lịch sự trước khi hỏi.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u8-l5-writing-neighborhood-guide",
                        "title": "Bài 8.5: Viết & Ôn tập Unit 8 — Viết chỉ dẫn đến nhà & mô tả khu phố",
                        "skill_focus": "writing",
                        "objective": "Viết tin nhắn 6–7 câu giới thiệu khu phố của bạn và chỉ đường từ mốc gần nhất đến nhà mình.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Kết hợp There is/are (Unit 7) để tả khu phố với Imperatives (Unit 8) để viết chỉ đường rõ ràng.",
                                "Viết tin nhắn hướng dẫn đường đi thực dụng, dễ làm theo.",
                            ],
                            "introduction": "Khi mời một người bạn mới đến nhà chơi, bạn cần mô tả ngắn khu phố và viết chỉ dẫn từ trạm xe buýt hoặc con đường lớn gần nhất. Đây là bài tổng hợp hoàn chỉnh cho Chương 4.",
                            "writing": {
                                "objective": "Viết tin nhắn 6–7 câu mời bạn đến nhà, mô tả khu phố và chỉ đường 3 bước đơn giản.",
                                "prompt": "Viết một tin nhắn (6–7 câu) cho bạn học: giới thiệu ngắn khu phố nhà bạn và chỉ đường từ trạm xe buýt/siêu thị gần nhất đến nhà bạn.",
                                "instructions": "Sử dụng ít nhất 1 câu 'There is/are', 2 câu mệnh lệnh chỉ đường (Go straight, Turn left/right), 1 giới từ vị trí (opposite/next to) và thời gian đi bộ ('on foot').",
                                "structure": [
                                    "Mở tin nhắn & khu phố (2 câu): Welcome to my neighborhood! It is quiet, and there is a big park near my house.",
                                    "Chỉ đường 3 bước (3 câu): From the bus stop, go straight... Turn left/right at... Walk past...",
                                    "Nhận diện nhà & kết (1–2 câu): My house is on your left, opposite the bakery. It only takes five minutes on foot!",
                                ],
                                "key_language": [
                                    "My neighborhood is quiet / convenient.",
                                    "From the bus stop, go straight ahead...",
                                    "Turn left/right at the...",
                                    "on your left/right · opposite · on foot",
                                ],
                                "sample_answer": "Hi Anna! Here are directions to my house. My neighborhood is quiet and convenient, and there is a big supermarket on the main street. From the supermarket, go straight ahead for one block. Walk past the pharmacy and turn right at the corner. My house is the blue one on your left, opposite a small coffee shop. It takes only five minutes on foot. See you on Saturday!",
                                "rubric": [
                                    "Đủ 2 phần: mô tả ngắn khu phố + chỉ đường rõ ràng từng bước.",
                                    "Dùng đúng câu mệnh lệnh (không thêm 'to' sai vào Turn left/right, Go straight).",
                                    "Có mốc dễ nhận diện (opposite/next to) và thời gian 'on foot'.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra tính dễ hiểu của bài chỉ đường",
                                "steps": [
                                    "Đọc lại từng bước như thể bạn chưa từng đến đó bao giờ: có điểm bắt đầu ('From...') chưa?",
                                    "Có mốc để biết lúc nào cần rẽ ('at the traffic lights / at the corner') chưa?",
                                ],
                                "worked_example": "Mơ hồ: 'Turn left.' -> Rõ ràng: 'Turn left at the pharmacy.'",
                            },
                            "independent_practice": {
                                "title": "Viết tin nhắn chỉ đường đến nhà bạn",
                                "task": "Nhập tin nhắn 6–7 câu vào khung Luyện viết và tự kiểm tra theo rubric.",
                                "self_check": ["Bạn đã viết đúng 'on foot' và 'on your left/right' chưa?"],
                            },
                            "summary": [
                                "Chỉ đường tốt luôn có: Điểm xuất phát (From...) -> Bước đi & mốc rẽ -> Đặc điểm nhận diện đích đến.",
                                "Hoàn thành Unit 8 là bạn đã làm chủ trọn vẹn kỹ năng tả không gian trong nhà và ngoài phố.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp Unit 7–8 (Chương 4: Nhà cửa & Khu phố).",
                                "next": "Chương 5 (Unit 9) chuyển sang Mua sắm, Giá tiền, Quần áo và thì Hiện tại tiếp diễn.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Câu nào kết hợp đúng cả mệnh lệnh chỉ đường lẫn giới từ vị trí?",
                                [
                                    "Walk past the bank, turn right, and the café is on your left.",
                                    "Walk past the bank, turn to right, and the café is in your left.",
                                    "Walking past the bank, turn right, and the café is opposite to left.",
                                    "Walk past the bank, don't to turn right, and the café is on foot.",
                                ],
                                "Walk past the bank, turn right, and the café is on your left.",
                                "Mệnh lệnh nguyên mẫu 'Walk past', 'turn right' (không có 'to') và vị trí 'on your left'.",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp thành câu nêu thời gian đi bộ chuẩn:",
                                ["It", "takes", "five", "minutes", "on", "foot."],
                                "Cấu trúc cố định nói thời gian di chuyển: It takes [thời gian] on foot.",
                            ),
                            _fill(
                                "Điền 1 từ hoàn thành cụm 'đối diện công viên': 'My house is ____ the park.' (1 từ bắt đầu bằng o)",
                                ["opposite"],
                                "'opposite' = đối diện (tương đương 'across from').",
                                "8 chữ cái, bắt đầu bằng o",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "Chọn câu hỏi đường đúng ngữ pháp:",
                        [
                            "Excuse me, how do I get to the train station?",
                            "Excuse me, how I get to the train station?",
                            "Excuse me, where I go to the train station?",
                            "Excuse me, how do I going to the train station?",
                        ],
                        "Excuse me, how do I get to the train station?",
                        "Câu hỏi đường chuẩn dùng trợ động từ 'do': 'how do I get to + địa điểm?'.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "Câu mệnh lệnh phủ định nào ĐÚNG?",
                        ["Don't cross on a red light.", "No cross on a red light.", "Doesn't cross on a red light.", "Not crossing on a red light."],
                        "Don't cross on a red light.",
                        "Mệnh lệnh phủ định luôn bắt đầu bằng 'Don't + V nguyên mẫu'.",
                        "grammar_practice",
                        15,
                    ),
                    _fill(
                        "Điền 1 giới từ: 'The museum is only ten minutes ____ foot.'",
                        ["on"],
                        "Cụm cố định chỉ đi bộ là 'on foot'.",
                        "in, on hoặc by",
                        15,
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "Chọn câu đúng để miêu tả phòng khách:",
                [
                    "There is a big sofa and there are two lamps in the living room.",
                    "Have a big sofa and two lamps in the living room.",
                    "There are a big sofa and two lamps in the living room.",
                    "There is a big sofa in front the TV.",
                ],
                "There is a big sofa and there are two lamps in the living room.",
                "Số ít dùng 'There is', số nhiều dùng 'There are'; không dùng 'Have' không chủ ngữ.",
                "grammar_practice",
                15,
            ),
            _mcq(
                "Cụm nào có nghĩa là 'rẽ trái ở đèn giao thông'?",
                [
                    "Turn left at the traffic lights.",
                    "Turn to left on the traffic lights.",
                    "Take left in the traffic lights.",
                    "Go left under the traffic lights.",
                ],
                "Turn left at the traffic lights.",
                "Động từ 'turn left' không có 'to'; điểm giao cắt dùng giới từ 'at'.",
                "vocabulary_practice",
                15,
            ),
            _fill(
                "Điền 1 từ: 'The bank is ____ from the post office.' (đối diện)",
                ["across"],
                "'across from' = đối diện (tương đương 'opposite').",
                "6 chữ cái, bắt đầu bằng a",
                15,
            ),
            _order(
                "Sắp xếp thành câu hỏi tìm đồ số nhiều:",
                ["Where", "are", "my", "keys", "and", "glasses?"],
                "Chủ ngữ số nhiều dùng 'Where are...?'",
                15,
            ),
        ],
    },
]
