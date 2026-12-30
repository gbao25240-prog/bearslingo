"""English B1 Master Curriculum — Part 2 (Modules 3-4, Units 5-8, 20 full lessons).

Covers:
- Module 3: Travel, Cultural Encounters & Living Abroad (Unit 5, preserves `en-b1-l06-relative-clauses-defining`)
  + Media, News & Digital Technology (Unit 6, preserves `en-b1-l05-passive-present-past`)
- Module 4: Environment, Urban Sustainability & Community Action (Unit 7, preserves `en-b1-l08-modals-deduction-present`)
  + Health, Mental Well-Being & Modern Lifestyle (Unit 8)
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

EN_B1_MODULES_3_4: list[dict] = [
    # =========================================================================
    # MODULE 3: TRAVEL, CULTURE & DIGITAL MEDIA (UNITS 5–6)
    # =========================================================================
    {
        "title": "Chương 3: Du lịch – Văn hóa & Truyền thông – Công nghệ số",
        "description": "Khám phá trải nghiệm đa văn hóa bằng mệnh đề quan hệ xác định & không xác định (who/which/that/whose/where) và phân tích tin tức, công nghệ số bằng Câu bị động (Passive Voice).",
        "objectives": [
            "Phân biệt chuẩn xác mệnh đề quan hệ xác định (không dấu phẩy, dùng được 'that') và không xác định (có dấu phẩy, cấm dùng 'that') cùng 'whose'.",
            "Sử dụng thành thạo Câu bị động ở Hiện tại đơn, Quá khứ đơn, Hiện tại hoàn thành và với động từ khuyết thiếu trong quy trình, tin tức và công nghệ.",
            "Đọc hiểu bài viết văn hóa – công nghệ, nghe hiểu bản tin/phỏng vấn và viết bài review du lịch + bản tin ngắn chuẩn CEFR B1.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 5: TRAVEL, CULTURAL ENCOUNTERS & LIVING ABROAD
            # -----------------------------------------------------------------
            {
                "title": "Unit 5: Travel, Cultural Encounters & Living Abroad",
                "description": "Từ vựng du lịch bền vững & trải nghiệm văn hóa, phân biệt Defining vs. Non-Defining Relative Clauses (who, which, that, whose, where).",
                "lessons": [
                    {
                        "slug": "en-b1-u5-l1-travel-culture-vocab",
                        "title": "Bài 5.1: Trải nghiệm Văn hóa, Du lịch Bền vững & Sốc văn hóa",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng 5 cụm từ bậc B1 về du lịch có chiều sâu và giao lưu văn hóa (itinerary, local custom, authentic, culture shock, broaden one's horizons).",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt 'travel' (không đếm được), 'trip' (chuyến đi ngắn), 'journey' (hành trình di chuyển) và 'itinerary' (lịch trình chi tiết).",
                                "Diễn đạt giá trị văn hóa của việc du lịch và sống ở nước ngoài bằng ngôn ngữ tự nhiên bậc B1.",
                            ],
                            "introduction": "Ở A2 bạn biết đặt phòng khách sạn và lên máy bay. Lên B1, bạn sẽ bàn về việc du lịch có trách nhiệm, thưởng thức ẩm thực bản địa đích thực (authentic), tôn trọng phong tục địa phương (local customs) và mở rộng tầm nhìn (broaden your horizons).",
                            "vocabulary": [
                                {
                                    "word": "itinerary",
                                    "reading": "/aɪˈtɪn.ə.rer.i/",
                                    "pos": "noun",
                                    "meaning": "lịch trình chi tiết theo ngày/giờ của một chuyến đi",
                                    "example": "We kept our five-day itinerary flexible so we could explore hidden neighborhoods.",
                                    "example_vi": "Chúng tôi giữ lịch trình năm ngày thật linh hoạt để có thể khám phá những khu phố ẩn mình.",
                                    "collocations": ["plan an itinerary", "packed itinerary", "flexible itinerary"],
                                    "context": "Chính xác hơn 'travel plan' khi nói về bảng kế hoạch di chuyển và điểm tham quan.",
                                    "common_mistake": "Nhầm với 'journey' (bản thân hành trình đi từ A đến B).",
                                },
                                {
                                    "word": "authentic",
                                    "reading": "/ɔːˈθen.tɪk/",
                                    "pos": "adjective",
                                    "meaning": "đích thực, nguyên bản (ẩm thực, trải nghiệm văn hóa bản địa)",
                                    "example": "Our host showed us a family-run café that serves authentic Hue beef noodle soup.",
                                    "example_vi": "Chủ nhà chỉ cho chúng tôi một quán gia đình phục vụ bún bò Huế chuẩn vị nguyên bản.",
                                    "collocations": ["authentic local cuisine", "an authentic cultural experience"],
                                    "context": "Đối lập với 'touristy' (chỉ làm để phục vụ khách du lịch, mất nét bản địa).",
                                    "common_mistake": "Viết sai chính tả 'authenthic' -> ✓ 'authentic'.",
                                },
                                {
                                    "word": "local custom / etiquette",
                                    "reading": "/ˈloʊ.kəl ˈkʌs.təm/ — /ˈet.ɪ.ket/",
                                    "pos": "noun phrase / noun",
                                    "meaning": "phong tục địa phương / phép lịch sự ứng xử theo văn hóa",
                                    "example": "Learning basic local customs—like removing your shoes indoors—shows respect.",
                                    "example_vi": "Tìm hiểu những phong tục địa phương cơ bản — như cởi giày khi vào nhà — thể hiện sự tôn trọng.",
                                    "collocations": ["respect local customs", "dining etiquette", "cultural norms"],
                                    "context": "Phân biệt 'custom' (phong tục) với 'customs' ở sân bay (hải quan) và 'costume' (trang phục hóa trang).",
                                    "common_mistake": "Nhầm 'custom' (phong tục) với 'costume' (trang phục lễ hội/hóa trang).",
                                    "confusable_with": "costume (/ˈkɑːs.tuːm/ — trang phục biểu diễn/hóa trang)",
                                },
                                {
                                    "word": "culture shock",
                                    "reading": "/ˈkʌl.tʃɚ ʃɑːk/",
                                    "pos": "noun phrase (uncountable)",
                                    "meaning": "cú sốc văn hóa (bỡ ngỡ khi sống ở nền văn hóa khác)",
                                    "example": "Many exchange students experience mild culture shock during their first month abroad.",
                                    "example_vi": "Nhiều sinh viên trao đổi trải qua cú sốc văn hóa nhẹ trong tháng đầu tiên ở nước ngoài.",
                                    "collocations": ["experience culture shock", "get over culture shock"],
                                    "context": "Danh từ không đếm được — không dùng 'a culture shock'.",
                                    "common_mistake": "Thêm mạo từ 'a' ('a culture shock' -> ✓ 'culture shock').",
                                },
                                {
                                    "word": "broaden one's horizons",
                                    "reading": "/ˈbrɔː.dən wʌnz həˈraɪ.zənz/",
                                    "pos": "idiomatic verb phrase",
                                    "meaning": "mở rộng tầm nhìn, kiến thức và góc nhìn thế giới",
                                    "example": "Traveling independently and talking with locals truly broadens your horizons.",
                                    "example_vi": "Du lịch tự túc và trò chuyện với người bản địa thực sự mở rộng tầm nhìn của bạn.",
                                    "collocations": ["broaden my/your/our horizons"],
                                    "context": "Thành ngữ chuẩn mực dùng được trong cả bài nói lẫn bài viết luận B1–B2.",
                                    "common_mistake": "Quên số nhiều ở 'horizons' -> luôn là 'horizons'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân biệt bộ 3 dễ nhầm: travel / trip / journey & custom / costume",
                                "steps": [
                                    "travel (không đếm được): 'Air travel is convenient.' (KHÔNG nói 'a travel').",
                                    "trip (đếm được): 'a five-day business trip'.",
                                    "custom (phong tục) ≠ costume (trang phục hóa trang) ≠ customs (hải quan).",
                                ],
                                "worked_example": "Tìm hiểu phong tục địa phương giúp mở rộng tầm nhìn -> Learning local customs helps broaden your horizons.",
                            },
                            "independent_practice": {
                                "title": "Mô tả 1 trải nghiệm văn hóa đáng nhớ",
                                "task": "Nói 3 câu về một chuyến đi bạn từng yêu thích, dùng ít nhất 3 từ: itinerary, authentic, local custom, broaden one's horizons.",
                                "self_check": ["Bạn đã tránh lỗi 'a travel' và nhầm 'custom/costume' chưa?"],
                            },
                            "summary": [
                                "itinerary (lịch trình chi tiết), authentic (đích thực bản địa), local custom (phong tục), culture shock (sốc văn hóa), broaden one's horizons (mở rộng tầm nhìn).",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp từ vựng du lịch cơ bản A2 Unit 2 (luggage, check in) lên góc nhìn văn hóa sâu sắc bậc B1.",
                                "next": "Bài 5.2 học mệnh đề quan hệ xác định & không xác định (who/which/that/whose/where) để mô tả địa danh và con người tinh tế.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U5.1] Chọn câu sử dụng từ vựng du lịch – văn hóa ĐÚNG chuẩn:",
                                [
                                    "Respecting local customs and trying authentic dishes truly broadens your horizons.",
                                    "Respecting local costumes and trying authentic dishes truly broadens your horizon.",
                                    "We had a wonderful travel to Kyoto with a flexible journey.",
                                    "Many students feel a culture shock when they experience customs.",
                                ],
                                "Respecting local customs and trying authentic dishes truly broadens your horizons.",
                                "'local customs' (phong tục, không phải 'costumes') và 'broadens your horizons' (số nhiều 'horizons').",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U5.1] Điền 1 danh từ chỉ 'lịch trình chuyến đi chi tiết': 'Before flying to Japan, we planned a flexible seven-day ____.'",
                                ["itinerary"],
                                "'itinerary' nghĩa là lịch trình chi tiết theo ngày của chuyến du lịch.",
                                "9 chữ cái, bắt đầu bằng i",
                                10,
                            ),
                            _match(
                                "[B1 U5.1] Nối cụm từ với nghĩa tiếng Việt chính xác:",
                                {
                                    "authentic cuisine": "ẩm thực bản địa nguyên bản, đích thực",
                                    "dining etiquette": "phép lịch sự trên bàn ăn theo văn hóa",
                                    "culture shock": "sự bỡ ngỡ khi tiếp xúc nền văn hóa mới",
                                    "broaden one's horizons": "mở rộng tầm nhìn và góc nhìn thế giới",
                                },
                                "Ghi nhớ bộ từ này cho toàn bộ Unit 5 về Du lịch & Văn hóa.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-l06-relative-clauses-defining",
                        "title": "Bài 5.2: Ngữ pháp — Mệnh đề Quan hệ Xác định vs. Không xác định (who, which, that, whose, where)",
                        "skill_focus": "grammar",
                        "objective": "Phân biệt rành mạch mệnh đề quan hệ xác định (Defining) và không xác định (Non-defining có dấu phẩy, CẤM dùng 'that') và dùng chuẩn đại từ sở hữu 'whose'.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt Defining Relative Clauses (thông tin bắt buộc, không dấu phẩy, được dùng 'that') với Non-defining Relative Clauses (thông tin bổ sung giữa 2 dấu phẩy, CẤM dùng 'that'!).",
                                "Sử dụng chính xác 'whose + danh từ' để chỉ quan hệ sở hữu cho cả người và nơi chốn/vật.",
                                "Biết khi nào được lược bỏ đại từ quan hệ (khi làm tân ngữ trong mệnh đề xác định: 'the guide [who] we met').",
                            ],
                            "introduction": "Ở A2 bạn đã biết nối câu đơn bằng who/which/that. Lên B1, bạn mở khóa 2 nâng cấp cực kỳ quan trọng: thêm thông tin bổ sung tinh tế cho tên riêng bằng dấu phẩy (Non-defining: 'Hoi An, which is famous for its lanterns, attracts...') và dùng 'whose' ('a host whose family has run the bakery for 40 years')!",
                            "grammar": [
                                {
                                    "title": "Defining vs. Non-Defining Relative Clauses & 'whose'",
                                    "formula": "Defining (không phẩy): Noun + who/which/that/whose/where...  |  Non-defining (CÓ dấu phẩy): Tên riêng/Danh từ đã xác định, + who/which/whose/where..., (KHÔNG dùng 'that'!)",
                                    "explanation": "1) Defining Relative Clause xác định rõ người/vật đang nói tới (bỏ đi câu sẽ tối nghĩa); KHÔNG có dấu phẩy và có thể dùng 'that' thay who/which. 2) Non-defining Relative Clause chỉ bổ sung thông tin phụ cho danh từ vốn đã xác định (tên thành phố, tên người, 'my mother'); LUÔN tách bằng dấu phẩy, KHÔNG ĐƯỢC dùng 'that' và KHÔNG ĐƯỢC lược bỏ đại từ quan hệ. 3) 'whose + Noun' diễn đạt 'mà ... của họ/nó'.",
                                    "affirmative": "Hoi An, which is a UNESCO heritage town, preserves centuries-old architecture.",
                                    "negative": "Tourists who ignore local etiquette often miss the warmest cultural connections.",
                                    "question": "Have you visited the mountain village whose artisans weave silk by hand?",
                                    "comparison": "Defining: 'The café that serves authentic phở is on Le Loi Street.' (✓ dùng 'that', không phẩy) vs. Non-defining: 'Kyoto, which used to be Japan's capital, has over 1,600 temples.' (✓ dùng 'which' giữa 2 dấu phẩy; ✗ 'Kyoto, that used to be...').",
                                    "usage": "Viết bài giới thiệu điểm đến, miêu tả nhân vật văn hóa và làm câu văn B1 uyển chuyển, học thuật hơn.",
                                    "examples": [
                                        "We stayed with a local host whose cooking skills amazed everyone in our group.",
                                        "Da Lat, where temperatures stay cool year-round, is popular with domestic travelers.",
                                        "The travel guide (who/that) our friend recommended saved us hours of planning.",
                                        "My cousin Linh, who has lived in Seoul for three years, taught us basic dining etiquette.",
                                    ],
                                    "common_mistakes": [
                                        "Dùng 'that' sau dấu phẩy: ✗ 'Paris, that is the capital of France, ...' -> ✓ 'Paris, which is the capital of France, ...'.",
                                        "Nhầm 'who's' (= who is/has) với 'whose' (của ai): ✗ 'a chef who's restaurant is famous' -> ✓ 'a chef whose restaurant is famous'.",
                                        "Quên đóng dấu phẩy thứ hai ở mệnh đề không xác định nằm giữa câu.",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "3 phép kiểm tra nhanh cho mọi mệnh đề quan hệ B1",
                                "steps": [
                                    "Phép 1: Danh từ đứng trước là tên riêng (Hanoi, Minh, my father)? -> Bắt buộc đặt dấu phẩy và CẤM dùng 'that'.",
                                    "Phép 2: Sau chỗ trống là một danh từ thuộc sở hữu của chủ thể trước? -> Chọn 'whose' (không phải 'who's').",
                                    "Phép 3: Nơi chốn + S + V diễn ra tại đó -> 'where'; Nơi chốn + V (miêu tả chính nó) -> 'which/that'.",
                                ],
                                "worked_example": "Đà Nẵng, nơi có những bãi biển tuyệt đẹp, nằm ở miền Trung -> Da Nang, which has beautiful beaches, is in central Vietnam.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu mô tả quê hương hoặc điểm du lịch bạn yêu thích",
                                "task": "Viết 1 câu Non-defining (có 2 dấu phẩy + which/where), 1 câu dùng 'whose', và 1 câu Defining.",
                                "self_check": ["Bạn đã kiểm tra tuyệt đối không dùng 'that' sau dấu phẩy và phân biệt 'whose' vs. 'who's' chưa?"],
                            },
                            "summary": [
                                "Non-defining Relative Clause = CÓ dấu phẩy, CẤM dùng 'that', KHÔNG lược bỏ đại từ.",
                                "'whose + Noun' chỉ sự sở hữu (khác hoàn toàn với 'who's' = who is / who has).",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp từ mệnh đề quan hệ cơ bản A2 Unit 7 lên đầy đủ Defining/Non-defining & 'whose' bậc B1.",
                                "next": "Bài 5.3 đọc bài viết về du lịch chậm (Slow Travel) chứa đầy đủ các mệnh đề quan hệ không xác định.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U5.2] Chọn câu dùng mệnh đề quan hệ KHÔNG XÁC ĐỊNH (Non-defining) ĐÚNG hoàn toàn:",
                                [
                                    "Hoi An, which is famous for its ancient lantern-lit streets, welcomes visitors year-round.",
                                    "Hoi An, that is famous for its ancient lantern-lit streets, welcomes visitors year-round.",
                                    "Hoi An which is famous for its ancient lantern-lit streets welcomes visitors year-round.",
                                    "Hoi An, where is famous for its ancient lantern-lit streets, welcomes visitors year-round.",
                                ],
                                "Hoi An, which is famous for its ancient lantern-lit streets, welcomes visitors year-round.",
                                "'Hoi An' là tên riêng đã xác định -> dùng 2 dấu phẩy và 'which' (CẤM dùng 'that', và trước động từ 'is' không dùng 'where').",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "[B1 U5.2] Chọn đại từ quan hệ thích hợp: 'We met a pottery artisan ____ family has worked in Bat Trang for four generations.'",
                                ["whose", "who's", "which", "where"],
                                "whose",
                                "'family' thuộc sở hữu của 'a pottery artisan' -> dùng đại từ sở hữu 'whose' (không phải 'who's').",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U5.2] Điền 'which' hoặc 'where': 'Kyoto, ____ traditional wooden teahouses line narrow alleys, feels peaceful at dawn.'",
                                ["where"],
                                "Phía sau có mệnh đề hoàn chỉnh 'traditional wooden teahouses line narrow alleys' diễn ra TẠI Kyoto -> dùng 'where'.",
                                "5 chữ cái",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u5-l3-slow-travel-reading",
                        "title": "Bài 5.3: Đọc hiểu — Du lịch Chậm (Slow Travel): Ít điểm đến hơn, Trải nghiệm sâu hơn",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài báo xu hướng du lịch bền vững bậc B1 (~215 từ), đối chiếu du lịch nhanh và du lịch chậm và rút ra lợi ích cộng đồng.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Phân tích so sánh giữa hai phong cách du lịch và lợi ích kinh tế – văn hóa đối với cộng đồng bản địa.",
                                "Hiểu cách mệnh đề quan hệ không xác định bổ sung thông tin bối cảnh trong bài báo.",
                            ],
                            "introduction": "Nhiều du khách từng đi qua 5 thành phố trong 4 ngày rồi trở về còn mệt hơn trước khi đi! Bài đọc này giới thiệu trào lưu 'Slow Travel' đang lan rộng toàn cầu.",
                            "reading": {
                                "title": "The Rise of Slow Travel: Seeing Less to Experience More",
                                "text": "For many years, budget flights and packed group tours encouraged travelers to tick off as many landmarks as possible in a single week. You might snap photos in front of three famous museums in one afternoon, yet leave without remembering a single conversation with a local resident.\n\nIn response, a growing movement called 'slow travel' has been reshaping how people plan their holidays. Slow travelers choose one town or region—such as Chiang Mai, which is surrounded by mountain villages, or Ninh Binh, where cycling paths wind past limestone hills—and stay long enough to notice everyday rhythms. Instead of rushing through a strict itinerary, they shop at neighborhood markets, take cooking classes from families whose recipes have been passed down for generations, and travel by regional train rather than short-haul flights.\n\nBeyond reducing stress and carbon emissions, slow travel supports small local businesses directly. When visitors spend a week in one community, their money stays with family-run guesthouses, independent artisans, and neighborhood cafés. Travelers often say that slowing down turns a simple vacation into an authentic journey that genuinely broadens their horizons.",
                                "translation": "Trong nhiều năm, các chuyến bay giá rẻ và tour đoàn dày đặc đã khuyến khích du khách cố gắng điểm danh càng nhiều địa danh nổi tiếng càng tốt trong một tuần. Bạn có thể chụp ảnh trước ba bảo tàng nổi tiếng chỉ trong một buổi chiều, nhưng rời đi mà chẳng nhớ nổi một cuộc trò chuyện nào với người dân bản địa.\n\nĐáp lại, một trào lưu đang lớn mạnh gọi là 'du lịch chậm' đã thay đổi cách mọi người lên kế hoạch kỳ nghỉ. Người theo đuổi du lịch chậm chọn một thị trấn hoặc vùng đất — như Chiang Mai vốn được bao quanh bởi các bản làng miền núi, hay Ninh Bình nơi những con đường đạp xe uốn lượn qua núi đá vôi — và ở lại đủ lâu để cảm nhận nhịp sống thường nhật. Thay vì chạy đua theo một lịch trình cứng nhắc, họ đi chợ khu phố, học nấu ăn từ những gia đình có công thức truyền qua nhiều thế hệ và di chuyển bằng tàu hỏa khu vực thay vì các chuyến bay chặng ngắn.\n\nNgoài việc giảm căng thẳng và khí thải carbon, du lịch chậm còn hỗ trợ trực tiếp cho các doanh nghiệp địa phương nhỏ. Khi du khách ở lại một tuần tại một cộng đồng, chi tiêu của họ ở lại với các nhà nghỉ gia đình, nghệ nhân độc lập và quán cà phê khu phố. Du khách thường chia sẻ rằng sống chậm lại biến một kỳ nghỉ thông thường thành một hành trình đích thực giúp mở rộng tầm nhìn sâu sắc.",
                                "key_vocabulary": [
                                    {"word": "tick off landmarks", "meaning": "đánh dấu/điểm danh các địa danh cho đủ danh sách"},
                                    {"word": "short-haul flights", "meaning": "các chuyến bay chặng ngắn"},
                                    {"word": "carbon emissions", "meaning": "lượng khí thải carbon"},
                                    {"word": "passed down", "meaning": "được truyền lại qua nhiều thế hệ"},
                                ],
                                "strategy_tips": [
                                    "Tìm cụm 'Beyond reducing...' ở đoạn 3 — từ 'Beyond' báo hiệu còn có thêm 1 lợi ích quan trọng nữa (hỗ trợ kinh tế địa phương).",
                                ],
                                "comprehension_questions": [
                                    "What are two environmental or personal benefits of slow travel mentioned in the passage?",
                                    "How does staying a full week in one community help the local economy?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Tách 3 nhóm lợi ích của Slow Travel trong bài",
                                "steps": [
                                    "1. Cá nhân: ít căng thẳng hơn, trải nghiệm văn hóa đích thực, mở rộng tầm nhìn.",
                                    "2. Môi trường: giảm khí thải carbon nhờ đi tàu thay cho chuyến bay ngắn.",
                                    "3. Cộng đồng: hỗ trợ trực tiếp nhà nghỉ gia đình, nghệ nhân, quán nhỏ.",
                                ],
                                "worked_example": "Slow travel ≠ đi thật ít tiền; Slow travel = ở đủ lâu tại 1 nơi để kết nối sâu với văn hóa và cộng đồng.",
                            },
                            "independent_practice": {
                                "title": "Thiết kế 1 ngày Slow Travel tại Việt Nam",
                                "task": "Viết 3 câu giới thiệu 1 địa điểm ở Việt Nam phù hợp cho du lịch chậm, sử dụng 1 mệnh đề quan hệ không xác định (dấu phẩy + which/where).",
                                "self_check": ["Bạn đã đặt đủ 2 dấu phẩy và tránh dùng 'that' sau dấu phẩy chưa?"],
                            },
                            "summary": [
                                "Du lịch chậm ưu tiên chất lượng trải nghiệm, bảo vệ môi trường (giảm short-haul flights) và tạo thu nhập trực tiếp cho cộng đồng địa phương.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp từ vựng Unit 5.1 và Non-defining Relative Clauses ('Chiang Mai, which...', 'families whose recipes...') từ Bài 5.2.",
                                "next": "Bài 5.4 luyện nghe cuộc trò chuyện chia sẻ kinh nghiệm sống và làm việc ở nước ngoài.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U5.3] Theo bài đọc, người theo đuổi 'slow travel' thường làm gì khác với du lịch đoàn dày đặc?",
                                [
                                    "They stay longer in one area, shop at local markets, and connect with everyday community life.",
                                    "They try to visit as many famous museums as possible in one afternoon.",
                                    "They take multiple short-haul flights to save time.",
                                    "They avoid speaking with local residents to keep their schedule strict.",
                                ],
                                "They stay longer in one area, shop at local markets, and connect with everyday community life.",
                                "Đoạn 2 nêu rõ du khách du lịch chậm ở lại đủ lâu tại một vùng, đi chợ địa phương, học nấu ăn từ gia đình bản xứ và đi tàu hỏa khu vực.",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U5.3] Ngoài việc giảm căng thẳng và khí thải carbon, du lịch chậm còn mang lại lợi ích nào ở đoạn 3?",
                                [
                                    "It directly supports family-run guesthouses, independent artisans, and neighborhood cafés.",
                                    "It guarantees discounted or free international airline tickets for university students year-round.",
                                    "It replaces major historical museums and cultural landmarks with private cooking schools.",
                                    "It eliminates the legal need for visas, accommodation bookings, and international travel insurance.",
                                ],
                                "It directly supports family-run guesthouses, independent artisans, and neighborhood cafés.",
                                "Đoạn 3 nhấn mạnh: 'slow travel supports small local businesses directly' (nhà nghỉ gia đình, nghệ nhân độc lập, quán cà phê khu phố).",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U5.3] Tác giả khuyên du khách nên chọn các chuyến bay chặng ngắn thay vì tàu hỏa khu vực để thực hành du lịch chậm.",
                                False,
                                "Sai — bài nêu ngược lại: 'travel by regional train rather than short-haul flights.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u5-l4-living-abroad-listening",
                        "title": "Bài 5.4: Luyện nghe — Chia sẻ Trải nghiệm Văn hóa & Phép lịch sự ở Nhật Bản",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu hội thoại kể kinh nghiệm du lịch – văn hóa, bắt chính xác 3 quy tắc ứng xử địa phương và lý do người nói đánh giá cao chuyến đi.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Nghe và ghi chú các chi tiết văn hóa cụ thể (phép lịch sự ăn uống, đi tàu, mang quà nhỏ).",
                                "Nhận diện câu bổ sung thông tin qua mệnh đề quan hệ khi nghe tốc độ tự nhiên.",
                            ],
                            "introduction": "Khi chuẩn bị đi du lịch hoặc công tác sang một quốc gia mới, nghe lời khuyên từ người từng sống ở đó sẽ giúp bạn tránh những tình huống lúng túng. Hãy nghe lời khuyên của Hân về văn hóa Nhật Bản!",
                            "listening": _b1_listening(
                                "Tùng sắp đi công tác và du lịch tự túc 10 ngày ở Nhật Bản nên hỏi kinh nghiệm ứng xử văn hóa từ chị Hân.",
                                "Tung: Han, since you lived in Osaka for a year, could you give me a few cultural tips before my ten-day trip to Japan?\nHan: Of course! You're going to love it. First, pay attention to etiquette on trains, where people keep their phones on silent mode and avoid making voice calls so everyone can ride peacefully.\nTung: Good to know—I'll definitely switch my phone to silent. What about dining etiquette?\nHan: Never stick your chopsticks upright into a bowl of rice, and remember that tipping isn't part of local custom in Japan. In fact, if you leave extra coins on the table, the waiter might run after you to return them!\nTung: Haha, thanks for warning me! Any tips on where to stay?\nHan: Instead of staying only in central Tokyo, spend two nights in Kanazawa, which is famous for its traditional gardens and craft workshops. I stayed at a small family guesthouse whose owner lent me a bicycle every morning—that slow pace made the trip unforgettable.",
                                "Tùng: Chị Hân ơi, vì chị từng sống ở Osaka một năm, chị cho em vài lời khuyên văn hóa trước chuyến đi Nhật 10 ngày được không ạ?\nHân: Tất nhiên rồi! Em sẽ thích mê cho xem. Thứ nhất, để ý phép lịch sự trên tàu điện — nơi mọi người để điện thoại chế độ im lặng và tránh gọi điện thoại nói chuyện để cả toa đi êm ái.\nTùng: Hay quá — em chắc chắn sẽ bật chế độ im lặng. Còn phép lịch sự trên bàn ăn thì sao ạ?\nHân: Đừng bao giờ cắm thẳng đũa vào bát cơm, và nhớ là tiền boa (tipping) không phải phong tục địa phương ở Nhật. Thực tế, nếu em để tiền lẻ thừa trên bàn, nhân viên phục vụ có thể chạy theo trả lại em đấy!\nTùng: Haha, cảm ơn chị đã nhắc trước! Chị có gợi ý chỗ ở nào không?\nHân: Thay vì chỉ ở trung tâm Tokyo, hãy dành hai đêm ở Kanazawa — nơi nổi tiếng với những khu vườn truyền thống và xưởng thủ công. Chị từng ở một nhà nghỉ gia đình nhỏ có bác chủ cho mượn xe đạp mỗi sáng — nhịp sống chậm đó khiến chuyến đi thật khó quên.",
                                [
                                    "keep their phones on silent mode (để điện thoại ở chế độ im lặng)",
                                    "tipping isn't part of local custom (tiền boa không phải phong tục địa phương)",
                                    "run after you to return them (chạy theo để trả lại)",
                                    "craft workshops (xưởng thủ công truyền thống)",
                                ],
                                "Lắng nghe 3 mảng chủ đề rõ rệt trong hội thoại: (1) Tàu điện -> (2) Bàn ăn & tiền boa -> (3) Gợi ý điểm đến Kanazawa.",
                            ),
                            "guided_practice": {
                                "title": "Ghi nhanh 3 quy tắc ứng xử từ bài nghe",
                                "steps": [
                                    "Trên tàu điện: bật chế độ im lặng, không gọi điện nói chuyện.",
                                    "Ăn uống: không cắm đũa thẳng đứng vào bát cơm; KHÔNG boa tiền (tipping).",
                                    "Gợi ý điểm đến: 2 đêm ở Kanazawa (vườn truyền thống, xưởng thủ công, nhà nghỉ gia đình cho mượn xe đạp).",
                                ],
                                "worked_example": "Điều gì có thể xảy ra nếu bạn để lại tiền tip ở Nhật? -> Nhân viên có thể chạy theo trả lại tiền.",
                            },
                            "independent_practice": {
                                "title": "Cho 2 lời khuyên văn hóa cho du khách đến Việt Nam",
                                "task": "Nói thành tiếng 2 lời khuyên ứng xử văn hóa hữu ích cho một người bạn nước ngoài sắp đến Việt Nam.",
                                "self_check": ["Bạn đã dùng cụm 'local custom', 'etiquette' hoặc 1 mệnh đề quan hệ chưa?"],
                            },
                            "summary": [
                                "Khi nghe tư vấn văn hóa/du lịch, tách riêng lời khuyên 'nên làm' (keep phones on silent) và 'tránh làm' (never stick chopsticks upright, no tipping).",
                            ],
                            "knowledge_connection": {
                                "previous": "Củng cố nghe hiểu Non-defining Relative Clauses ('Kanazawa, which is famous for...', 'guesthouse whose owner...') trong lời nói tự nhiên.",
                                "next": "Bài 5.5 luyện Nói chia sẻ trải nghiệm du lịch & Viết bài Travel Guide / Review 140 từ.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U5.4] Theo Hân, điều gì có thể xảy ra nếu bạn để lại tiền boa (tip) trên bàn ở nhà hàng Nhật Bản?",
                                [
                                    "The waiter might run after you to return the extra money.",
                                    "The restaurant will give you a free bicycle to ride.",
                                    "You will be asked to pay an additional service tax.",
                                    "The waiter will expect at least 20 percent more.",
                                ],
                                "The waiter might run after you to return the extra money.",
                                "Hân giải thích: 'tipping isn't part of local custom in Japan. In fact, if you leave extra coins on the table, the waiter might run after you to return them!'",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U5.4] Tại sao Hân gợi ý Tùng nên dành hai đêm ở thành phố Kanazawa?",
                                [
                                    "It is famous for traditional gardens, craft workshops, and a peaceful slow pace.",
                                    "It serves as Japan's cheapest low-cost airport hub for international short-haul flights.",
                                    "It is the only city where people make phone calls on trains.",
                                    "It is located right inside central Tokyo, only ten minutes away from Shinjuku by subway.",
                                ],
                                "It is famous for traditional gardens, craft workshops, and a peaceful slow pace.",
                                "Hân nói Kanazawa nổi tiếng với vườn truyền thống, xưởng thủ công và nhịp sống chậm rãi đáng nhớ.",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U5.4] Trên tàu điện ở Nhật Bản, hành khách thường thoải mái gọi điện thoại nói chuyện lớn tiếng.",
                                False,
                                "Sai — Hân nhắc rõ hành khách 'keep their phones on silent mode and avoid making voice calls'.",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u5-l5-travel-guide-speaking-writing",
                        "title": "Bài 5.5: Nói & Viết — Giới thiệu Điểm đến Văn hóa & Viết Cẩm nang Du lịch Ngắn",
                        "skill_focus": "mixed",
                        "objective": "Thuyết phục bạn bè ghé thăm một điểm đến văn hóa khi nói và viết bài giới thiệu điểm đến (130–160 từ) sử dụng chuẩn Defining/Non-defining Relative Clauses.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Giới thiệu một điểm đến giàu cảm xúc và thông tin thực tế (đặc sắc văn hóa, ẩm thực bản địa, lưu ý ứng xử).",
                                "Viết bài Travel Recommendation chuẩn B1 có ít nhất 2 mệnh đề quan hệ không xác định (dấu phẩy + which/where/whose).",
                            ],
                            "introduction": "Bài viết giới thiệu địa điểm du lịch (article / travel blog) là một trong những dạng đề yêu thích nhất của chứng chỉ B1. Mệnh đề quan hệ sẽ giúp câu văn của bạn mượt mà và giàu thông tin gấp đôi!",
                            "speaking": {
                                "topic": "Giới thiệu một thành phố hoặc làng văn hóa đáng trải nghiệm theo phong cách Slow Travel",
                                "scenario": "Một người bạn nước ngoài có 4 ngày rảnh ở Việt Nam và nhờ bạn tư vấn một điểm đến đậm bản sắc địa phương.",
                                "useful_phrases": [
                                    "If you want an authentic experience, I strongly recommend...",
                                    "[City], which is located in..., is well known for...",
                                    "There is a riverside neighborhood where local artisans...",
                                    "One small cultural tip to keep in mind is...",
                                ],
                                "prompts": [
                                    "Introduce the destination with a Non-defining relative clause.",
                                    "Recommend one authentic food or local craft activity.",
                                    "Share one practical etiquette or itinerary tip.",
                                ],
                                "sample_dialogue": [
                                    "Friend: I have four days in central Vietnam next month. Where should I go for a real cultural experience?",
                                    "You: You should definitely spend at least three days in Hue, which used to be Vietnam's imperial capital.",
                                    "Friend: What makes it special compared to bigger cities?",
                                    "You: It has a calm, poetic pace. You can cycle along the Perfume River, visit historic pagodas, and eat at small family shops whose recipes have been passed down for decades.",
                                    "Friend: Any local custom I should know before visiting pagodas?",
                                    "You: Yes—wear clothes that cover your shoulders and knees, and speak softly inside the temple grounds.",
                                ],
                                "pronunciation_focus": "Hạ nhẹ giọng và dừng một nhịp ngắn tại hai dấu phẩy của mệnh đề quan hệ không xác định ('Hue, [pause] which used to be Vietnam's imperial capital, [pause] ...').",
                                "tips": "Kết thúc phần giới thiệu bằng 1 mẹo ứng xử địa phương thực tế giúp câu trả lời B1 cực kỳ thuyết phục.",
                            },
                            "writing": {
                                "task": "Viết một bài blog du lịch ngắn (130–160 từ) giới thiệu một điểm đến văn hóa bạn yêu thích: nêu nét đặc trưng, trải nghiệm ẩm thực/văn hóa đích thực, lời khuyên lịch trình và 1 lưu ý phong tục.",
                                "word_count_target": "130–160 từ",
                                "structure_guide": [
                                    "Tiêu đề cuốn hút: Ví dụ 'Why Slow Travelers Fall in Love with [Tên địa điểm]'",
                                    "Đoạn 1 (Giới thiệu): Vị trí & nét đặc sắc (dùng Non-defining: '[Nơi], which is..., ...').",
                                    "Đoạn 2 (Trải nghiệm bản địa): Ẩm thực/làng nghề (dùng 'where' hoặc 'whose').",
                                    "Đoạn 3 (Mẹo lịch trình & Phong tục): Khuyên ở bao lâu & 1 phép lịch sự địa phương.",
                                ],
                                "checklist": [
                                    "Có ít nhất 1 mệnh đề quan hệ không xác định đúng dấu phẩy (KHÔNG dùng 'that')?",
                                    "Có ít nhất 1 mệnh đề dùng 'where' hoặc 'whose'?",
                                    "Có từ vựng Unit 5 (authentic, itinerary, local custom, broaden one's horizons)?",
                                ],
                                "sample_answer": "Why Slow Travelers Fall in Love with Hue\n\nIf you want a journey that truly broadens your horizons, skip a rushed itinerary and spend three relaxed days in Hue, which served as Vietnam's imperial capital for more than a century. Unlike noisier tourist hubs, Hue invites visitors to slow down and absorb centuries of history.\n\nStart your mornings by cycling across the Perfume River to peaceful garden houses, where elderly hosts gladly share stories over lotus tea. For lunch, look for small neighborhood eateries whose owners have perfected authentic dishes like bun bo Hue and steamed rice cakes for generations. Visiting local markets in the late afternoon also lets you observe everyday life up close.\n\nOne important local custom to keep in mind is dressing modestly—covering your shoulders and knees—when visiting royal tombs and pagodas. Stay unhurried, talk with locals, and Hue will reward you with unforgettable memories.",
                                "sample_vi": "Vì sao người yêu du lịch chậm phải lòng xứ Huế\n\nNếu bạn muốn một hành trình thực sự mở rộng tầm nhìn, hãy bỏ qua lịch trình vội vã và dành ba ngày thư thái ở Huế — nơi từng là kinh đô của Việt Nam suốt hơn một thế kỷ. Khác với những điểm du lịch ồn ào hơn, Huế mời gọi du khách chậm lại và cảm nhận hàng thế kỷ lịch sử.\n\nHãy bắt đầu buổi sáng bằng cách đạp xe qua sông Hương tới những ngôi nhà vườn yên bình, nơi các gia chủ lớn tuổi vui vẻ kể chuyện bên tách trà sen. Bữa trưa, hãy tìm những quán ăn khu phố nhỏ mà chủ quán đã gìn giữ hương vị đích thực của bún bò Huế và các loại bánh bèo, bánh nậm qua nhiều thế hệ. Ghé chợ địa phương vào cuối chiều cũng giúp bạn quan sát đời sống thường nhật thật gần.\n\nMột phong tục địa phương quan trọng cần nhớ là ăn mặc kín đáo — che vai và đầu gối — khi tham quan lăng tẩm và chùa chiền. Hãy thong thả, trò chuyện với người dân bản địa, và Huế sẽ tặng bạn những kỷ niệm khó quên.",
                                "common_errors": [
                                    "Đặt dấu phẩy rồi lại dùng 'that' ('Hue, that served as...').",
                                    "Viết sai chính tả 'broaden your horizon' (thiếu -s ở horizons).",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra dấu phẩy & đại từ quan hệ trước khi xuất bản bài viết",
                                "steps": [
                                    "Mệnh đề sau tên thành phố ('Hue, which...') -> có dấu phẩy mở & đóng, dùng 'which/where', KHÔNG dùng 'that'.",
                                    "Chỉ chủ sở hữu ('eateries whose owners...') -> dùng 'whose'.",
                                ],
                                "worked_example": "Da Nang, which sits between mountains and the sea, is easy to explore by bike.",
                            },
                            "independent_practice": {
                                "title": "Viết bài blog du lịch 140 từ về địa điểm yêu thích của bạn",
                                "task": "Soạn đủ 3 đoạn có tiêu đề theo structure_guide và kiểm tra 3 tiêu chí checklist.",
                                "self_check": ["Đoạn văn đã có đủ tên địa điểm, ẩm thực bản địa và 1 lưu ý phong tục chưa?"],
                            },
                            "summary": [
                                "Bài viết điểm đến chuẩn B1 kết hợp giọng văn sinh động với mệnh đề quan hệ xác định/không xác định và mẹo văn hóa thực tế.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng kết trọn vẹn Unit 5 về Du lịch, Văn hóa & Mệnh đề quan hệ.",
                                "next": "Hoàn thành Unit 5 Assessment rồi sang Unit 6 về Truyền thông, Tin tức & Câu bị động (Passive Voice)!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U5.5] Chọn câu ghép 2 ý về cố đô Huế ĐÚNG chuẩn B1 nhất:",
                                [
                                    "Hue, which sits along the Perfume River, is renowned for its authentic royal cuisine.",
                                    "Hue, that sits along the Perfume River, is renowned for its authentic royal cuisine.",
                                    "Hue, where sits along the Perfume River, is renowned for its authentic royal cuisine.",
                                    "Hue which sits along the Perfume River is renowned for authentic cuisine.",
                                ],
                                "Hue, which sits along the Perfume River, is renowned for its authentic royal cuisine.",
                                "Tên riêng 'Hue' cần mệnh đề không xác định giữa 2 dấu phẩy và đại từ 'which' (trước động từ 'sits').",
                                "grammar_practice",
                                10,
                            ),
                            _order(
                                "[B1 U5.5] Sắp xếp thành câu dùng đại từ sở hữu 'whose' chuẩn xác:",
                                ["We", "visited", "a", "bakery", "whose", "recipes", "date", "back", "fifty", "years."],
                                "Cấu trúc 'a bakery whose recipes...' diễn đạt 'tiệm bánh mà công thức của nó...'.",
                                15,
                            ),
                            _fill(
                                "[B1 U5.5] Điền 1 từ hoàn thành thành ngữ: 'Living abroad for a semester really helps broaden your ____.'",
                                ["horizons"],
                                "Thành ngữ luôn dùng dạng số nhiều 'horizons'.",
                                "8 chữ cái, kết thúc bằng s",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B1 Unit 5 Assessment] Chọn câu ĐÚNG hoàn toàn về mệnh đề quan hệ:",
                        [
                            "Sapa, which is known for its terraced rice fields, attracts hikers whose dream is to explore mountain villages.",
                            "Sapa, that is known for its terraced rice fields, attracts hikers who's dream is to explore villages.",
                            "Sapa, where is known for its terraced rice fields, attracts hikers which dream is hiking.",
                            "Sapa which is known for terraced fields attracts hikers whose dreaming is exploring.",
                        ],
                        "Sapa, which is known for its terraced rice fields, attracts hikers whose dream is to explore mountain villages.",
                        "Mệnh đề không xác định dùng 2 dấu phẩy + 'which' (không 'that'); sở hữu dùng 'whose dream' (không 'who's').",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[B1 Unit 5 Assessment] Chọn câu dùng đúng từ vựng văn hóa – du lịch:",
                        [
                            "Before designing our itinerary, we researched local dining etiquette so we wouldn't offend anyone.",
                            "Before designing our travel, we researched local dining costume so we wouldn't offend anyone.",
                            "She experienced a culture shock during her first travel abroad.",
                            "Short-haul flights always reduce carbon emissions more than regional trains.",
                        ],
                        "Before designing our itinerary, we researched local dining etiquette so we wouldn't offend anyone.",
                        "'itinerary' (lịch trình) và 'dining etiquette' (phép lịch sự bàn ăn) chính xác hoàn toàn.",
                        "vocabulary_practice",
                        15,
                    ),
                    _fill(
                        "[B1 Unit 5 Assessment] Điền 1 đại từ quan hệ duy nhất: 'We stayed with a welcoming host ____ daughter is studying architecture in Hanoi.'",
                        ["whose"],
                        "'daughter' là con gái của 'host' -> đại từ sở hữu 'whose'.",
                        "5 chữ cái",
                        15,
                    ),
                    _tf(
                        "[B1 Unit 5 Assessment] Trong mệnh đề quan hệ không xác định (có dấu phẩy), ta có thể thay 'which' bằng 'that'.",
                        False,
                        "Sai — TUYỆT ĐỐI không được dùng 'that' trong mệnh đề quan hệ không xác định sau dấu phẩy.",
                        15,
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 6: MEDIA, NEWS & DIGITAL TECHNOLOGY
            # -----------------------------------------------------------------
            {
                "title": "Unit 6: Media, News & Digital Technology",
                "description": "Từ vựng truyền thông số – bảo mật – tin giả và làm chủ Câu bị động (Passive Voice) ở Hiện tại, Quá khứ, Hiện tại hoàn thành và với động từ khuyết thiếu.",
                "lessons": [
                    {
                        "slug": "en-b1-u6-l1-media-technology-vocab",
                        "title": "Bài 6.1: Tin tức số, Quyền riêng tư & Công nghệ Đời sống",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác từ vựng truyền thông và công nghệ B1 (reliable source, privacy, algorithm, verify, cyberbullying / scam).",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt nguồn tin đáng tin cậy (reliable/credible source) với tin sai lệch (misinformation) và hành động kiểm chứng (verify / fact-check).",
                                "Sử dụng tự nhiên từ vựng an toàn số: privacy settings, personal data, algorithm, online scam.",
                            ],
                            "introduction": "Mỗi ngày chúng ta tiếp nhận hàng trăm bản tin, video ngắn và thông báo ứng dụng. Ở bậc B1, bạn cần vốn từ đủ sắc bén để thảo luận về cách mạng xã hội đề xuất nội dung (algorithms), bảo vệ dữ liệu cá nhân (privacy) và kiểm chứng tin tức (verify).",
                            "vocabulary": [
                                {
                                    "word": "verify / fact-check",
                                    "reading": "/ˈver.ə.faɪ/ — /ˈfækt.tʃek/",
                                    "pos": "verb",
                                    "meaning": "xác minh, kiểm chứng tính đúng sai của thông tin",
                                    "example": "Always verify shocking headlines before sharing them on social media.",
                                    "example_vi": "Luôn kiểm chứng những tiêu đề giật gân trước khi chia sẻ lên mạng xã hội.",
                                    "collocations": ["verify a claim", "verify your account", "fact-check a news story"],
                                    "context": "Động từ chủ chốt trong thời đại truyền thông số và an toàn mạng.",
                                    "common_mistake": "Viết sai dạng quá khứ 'verifyed' -> ✓ 'verified' (đổi y -> ied).",
                                },
                                {
                                    "word": "reliable source",
                                    "reading": "/rɪˈlaɪ.ə.bəl sɔːrs/",
                                    "pos": "noun phrase",
                                    "meaning": "nguồn tin đáng tin cậy",
                                    "example": "Journalists are trained to confirm facts with at least two reliable sources.",
                                    "example_vi": "Các nhà báo được đào tạo để xác nhận sự kiện qua ít nhất hai nguồn tin đáng tin cậy.",
                                    "collocations": ["a reliable news source", "official source", "unreliable"],
                                    "context": "'source' (nguồn tin/tài liệu) khác với 'resource' (tài nguyên/nguồn lực).",
                                    "common_mistake": "Nhầm 'source' (nguồn thông tin) với 'resource' (tài nguyên học tập/nhân lực).",
                                    "confusable_with": "resource (/ˈriː.sɔːrs/ — tài nguyên, nguồn lực)",
                                },
                                {
                                    "word": "privacy",
                                    "reading": "/ˈpraɪ.və.si/",
                                    "pos": "noun (uncountable)",
                                    "meaning": "quyền riêng tư, sự bảo mật thông tin cá nhân",
                                    "example": "Users should review their app privacy settings every few months.",
                                    "example_vi": "Người dùng nên kiểm tra lại cài đặt quyền riêng tư ứng dụng vài tháng một lần.",
                                    "collocations": ["protect your privacy", "privacy policy", "privacy settings"],
                                    "context": "Phát âm chuẩn Anh-Mỹ /ˈpraɪ.və.si/ hoặc Anh-Anh /ˈprɪv.ə.si/ đều đúng.",
                                    "common_mistake": "Nhầm danh từ 'privacy' với tính từ 'private' ('protect your private' -> ✓ 'protect your privacy').",
                                },
                                {
                                    "word": "algorithm",
                                    "reading": "/ˈæl.ɡə.rɪ.ðəm/",
                                    "pos": "noun",
                                    "meaning": "thuật toán (hệ thống gợi ý nội dung trên mạng xã hội/tìm kiếm)",
                                    "example": "Video platforms use algorithms to recommend clips based on your watch history.",
                                    "example_vi": "Các nền tảng video dùng thuật toán để gợi ý clip dựa trên lịch sử xem của bạn.",
                                    "collocations": ["recommendation algorithm", "social media algorithm"],
                                    "context": "Danh từ công nghệ rất phổ biến trong bài đọc & thảo luận B1–B2.",
                                    "common_mistake": "Quên trọng âm rơi vào âm tiết ĐẦU TIÊN: AL-go-rithm.",
                                },
                                {
                                    "word": "online scam / phishing",
                                    "reading": "/ˈɑːn.laɪn skæm/ — /ˈfɪʃ.ɪŋ/",
                                    "pos": "noun phrase / noun",
                                    "meaning": "lừa đảo trực tuyến / giả mạo tin nhắn, email để đánh cắp mật khẩu",
                                    "example": "Many people are tricked by online scams that pretend to be bank alerts.",
                                    "example_vi": "Nhiều người bị lừa bởi các vụ lừa đảo trực tuyến giả mạo thông báo ngân hàng.",
                                    "collocations": ["fall for an online scam", "report a scam", "phishing link"],
                                    "context": "'fall for a scam' = mắc bẫy lừa đảo.",
                                    "common_mistake": "Dùng 'cheating' thay vì 'scam' cho hành vi lừa đảo chiếm đoạt tài sản trên mạng.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân biệt chuẩn từ loại & từ dễ nhầm công nghệ",
                                "steps": [
                                    "private (tính từ: a private account) vs. privacy (danh từ: protect your privacy).",
                                    "source (nguồn tin: a reliable source) vs. resource (tài nguyên: learning resources).",
                                    "verify -> verified -> verifying.",
                                ],
                                "worked_example": "Đừng chia sẻ tin tức trước khi xác minh nguồn đáng tin cậy -> Don't share news before verifying a reliable source.",
                            },
                            "independent_practice": {
                                "title": "Nêu 2 thói quen an toàn mạng của bạn",
                                "task": "Viết 2 câu tiếng Anh nêu cách bạn bảo vệ quyền riêng tư và tránh tin giả/lừa đảo trực tuyến.",
                                "self_check": ["Bạn đã dùng đúng danh từ 'privacy' và động từ 'verify' chưa?"],
                            },
                            "summary": [
                                "verify / fact-check (kiểm chứng), reliable source (nguồn tin cậy), privacy (quyền riêng tư), algorithm (thuật toán), online scam (lừa đảo trực tuyến).",
                            ],
                            "knowledge_connection": {
                                "previous": "Chuyển từ chủ đề giải trí (A2 Unit 8) sang tư duy phản biện về truyền thông số & công nghệ B1.",
                                "next": "Bài 6.2 học Câu bị động (Passive Voice) — cấu trúc xương sống của bản tin báo chí và quy trình công nghệ.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U6.1] Chọn câu sử dụng đúng từ vựng và từ loại về an toàn số:",
                                [
                                    "You should check your privacy settings and verify links from unknown senders to avoid online scams.",
                                    "You should check your private settings and verifyed links to avoid online cheatings.",
                                    "Journalists always check two reliable resources before publishing a private.",
                                    "Social media algorithms never use your watch history to recommend videos.",
                                ],
                                "You should check your privacy settings and verify links from unknown senders to avoid online scams.",
                                "'privacy settings', 'verify' (nguyên mẫu sau should) và 'online scams' hoàn toàn chính xác.",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U6.1] Điền dạng quá khứ/phân từ đúng của 'verify': 'Every news report must be carefully ____ before publication.'",
                                ["verified"],
                                "verify đổi -y thành -ied -> 'verified'.",
                                "V3 của verify",
                                10,
                            ),
                            _match(
                                "[B1 U6.1] Nối thuật ngữ truyền thông số với nghĩa chính xác:",
                                {
                                    "reliable source": "nguồn tin đáng tin cậy",
                                    "algorithm": "thuật toán gợi ý hoặc xử lý dữ liệu",
                                    "privacy policy": "chính sách bảo vệ quyền riêng tư",
                                    "fall for a scam": "mắc bẫy một vụ lừa đảo",
                                },
                                "Ghi nhớ bộ thuật ngữ này để đọc hiểu tin tức công nghệ ở Bài 6.3.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-l05-passive-present-past",
                        "title": "Bài 6.2: Ngữ pháp — Câu Bị Động (Passive Voice: Hiện tại, Quá khứ, Hiện tại hoàn thành & Modals)",
                        "skill_focus": "grammar",
                        "objective": "Chuyển đổi và sử dụng tự nhiên Câu bị động across 4 dạng (is/are + V3, was/were + V3, has/have been + V3, modal + be + V3) và biết khi nào KHÔNG cần thêm 'by + tác nhân'.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Nắm công thức cốt lõi mọi thì bị động: BE (chia theo thì & chủ ngữ) + V3/ed (Past Participle).",
                                "Ứng dụng chuẩn 4 thì bị động phổ biến nhất ở B1: Present Simple, Past Simple, Present Perfect và Modal Verbs (can/must/should be + V3).",
                                "Biết lược bỏ tác nhân 'by people / by someone' khi tác nhân không rõ, hiển nhiên hoặc không quan trọng — giống văn phong báo chí thật!",
                            ],
                            "introduction": "Tại sao báo chí và tài liệu công nghệ dùng Câu bị động nhiều đến vậy? Vì người đọc quan tâm SỰ VIỆC hay ĐỐI TƯỢNG chịu tác động ('Millions of fake accounts were removed yesterday') hơn là tên từng nhân viên thực hiện!",
                            "grammar": [
                                {
                                    "title": "Passive Voice: Present Simple, Past Simple, Present Perfect & Modals",
                                    "formula": "Present: am/is/are + V3 | Past: was/were + V3 | Present Perfect: has/have been + V3 | Modal: can/must/should/will + be + V3",
                                    "explanation": "Trong câu bị động, tân ngữ của câu chủ động trở thành chủ ngữ mới để nhấn mạnh kết quả hoặc quy trình. Động từ 'be' gánh trách nhiệm chỉ thì và số ít/nhiều, còn động từ chính LUÔN ở dạng V3/ed. Chỉ thêm 'by + agent' khi người/tổ chức thực hiện mang thông tin quan trọng ('The app was built by three students').",
                                    "affirmative": "Personal data is encrypted automatically. / Two new security features have been released this week.",
                                    "negative": "Suspicious links should not be clicked. / The broken server wasn't repaired until midnight.",
                                    "question": "How is your watch history used by social media algorithms? / When was the first smartphone invented?",
                                    "comparison": "Active: 'Engineers updated the privacy policy yesterday.' (nhấn mạnh Engineers) vs. Passive: 'The privacy policy was updated yesterday.' (nhấn mạnh chính sách đã cập nhật — gọn và chuyên nghiệp hơn khi tác nhân hiển nhiên).",
                                    "usage": "Viết tin tức, mô tả quy trình sản xuất/công nghệ, thông báo hệ thống và nội quy bảo mật.",
                                    "examples": [
                                        "Over 500 hours of video are uploaded to the platform every minute.",
                                        "The phishing campaign was discovered by cybersecurity researchers last month.",
                                        "All user passwords have been protected with stronger encryption since March.",
                                        "Unverified rumors must not be shared in official community groups.",
                                    ],
                                    "common_mistakes": [
                                        "Quên động từ 'be': ✗ 'The news published yesterday' -> ✓ 'The news was published yesterday'.",
                                        "Quên chia V3 sau 'be': ✗ 'Passwords must be change regularly' -> ✓ 'Passwords must be changed regularly'.",
                                        "Dùng bị động cho nội động từ không có tân ngữ (happen, arrive, appear, die): ✗ 'The outage was happened at 9 a.m.' -> ✓ 'The outage happened at 9 a.m.'.",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "3 bước viết câu bị động không bao giờ sai",
                                "steps": [
                                    "Bước 1: Xác định thì & chủ ngữ số ít/nhiều -> chọn đúng dạng 'be' (is/are, was/were, has/have been, must be).",
                                    "Bước 2: Đưa động từ chính về V3/ed (written, sent, built, verified, stolen).",
                                    "Bước 3: Hỏi 'Tác nhân có cần thiết không?' — nếu là 'someone / people / they', hãy BỎ 'by someone' đi!",
                                ],
                                "worked_example": "Someone has stolen my account -> My account has been stolen.",
                            },
                            "independent_practice": {
                                "title": "Chuyển 3 câu chủ động sang bị động",
                                "task": "Chuyển sang bị động: (1) Users share millions of posts every day; (2) A student designed this app in 2024; (3) You must verify every link.",
                                "self_check": ["Bạn đã bỏ 'by users / by you' khi không cần thiết và chia đủ BE + V3 chưa?"],
                            },
                            "summary": [
                                "Mọi câu bị động đều có BE (theo thì) + V3/ed.",
                                "4 thì lõi B1: is/are + V3 | was/were + V3 | has/have been + V3 | modal + be + V3.",
                                "Không chia bị động với nội động từ (happen, appear, arrive, occur).",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng khả năng viết khách quan chuẩn B1 từ câu chủ động A1–A2 sang giọng văn báo chí – quy trình.",
                                "next": "Bài 6.3 đọc bài phân tích cách thuật toán mạng xã hội hoạt động sử dụng dày đặc Câu bị động.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U6.2] Chọn câu bị động ở thì Hiện tại hoàn thành ĐÚNG ngữ pháp:",
                                [
                                    "Three major security updates have been released since January.",
                                    "Three major security updates have released since January.",
                                    "Three major security updates has been released since January.",
                                    "Three major security updates were been released since January.",
                                ],
                                "Three major security updates have been released since January.",
                                "Chủ ngữ số nhiều 'Three major security updates' + 'since January' -> 'have been + V3 (released)'.",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "[B1 U6.2] Chọn câu ĐÚNG về nội động từ 'happen' và bị động với động từ khuyết thiếu:",
                                [
                                    "The network outage happened at noon, so all files must be backed up immediately.",
                                    "The network outage was happened at noon, so all files must be back up immediately.",
                                    "The network outage happened at noon, so all files must backed up immediately.",
                                    "The network outage is happened at noon, so all files must be backing up.",
                                ],
                                "The network outage happened at noon, so all files must be backed up immediately.",
                                "'happen' là nội động từ nên KHÔNG chia bị động; bị động với 'must' là 'must be + V3 (backed up)'.",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U6.2] Chuyển sang bị động Quá khứ đơn (2 từ): 'The fake website ____ ____ (shut down) by authorities last week.'",
                                ["was shut"],
                                "Chủ ngữ số ít 'The fake website' + mốc 'last week' -> 'was shut' (shut – shut – shut).",
                                "was/were + V3 của shut",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u6-l3-algorithms-news-reading",
                        "title": "Bài 6.3: Đọc hiểu — Thuật toán Mạng xã hội chọn Tin tức cho bạn như thế nào?",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài giải thích công nghệ bậc B1 (~215 từ), hiểu quy trình hoạt động của thuật toán và tác động của 'buồng vang thông tin' (echo chamber).",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Đọc hiểu văn bản giải thích quy trình công nghệ dùng nhiều Câu bị động (is tracked, are ranked, are shown).",
                                "Nhận diện khuyến nghị thực tế để trở thành người đọc tin tức chủ động.",
                            ],
                            "introduction": "Vì sao hai người mở cùng một ứng dụng mạng xã hội lại thấy hai thế giới tin tức hoàn toàn khác nhau? Hãy đọc bài giải thích cơ chế hoạt động của thuật toán để hiểu rõ!",
                            "reading": {
                                "title": "Inside Your Feed: How Social Media Algorithms Shape What You Read",
                                "text": "Have you ever wondered why your social media feed looks completely different from your friend's, even when you follow similar pages? Every second you spend online, signals are collected automatically: which videos are watched to the end, which posts are liked or commented on, and even how long you pause before scrolling past a headline.\n\nAll of this behavior is analyzed by recommendation algorithms whose main goal is to keep users on the app for as long as possible. Posts that trigger strong emotions—such as surprise, anger, or excitement—are often ranked higher because people react to them quickly. As a result, sensational claims sometimes travel much faster than carefully verified news reports.\n\nOver time, this personalization can create an 'echo chamber,' where users are mainly shown opinions that already match their own beliefs. Fortunately, digital literacy experts say the problem can be managed with simple habits. Readers are encouraged to follow several reliable news sources with different perspectives, verify dramatic stories before sharing them, and turn off unnecessary notifications so their attention is controlled by their own choices rather than an algorithm.",
                                "translation": "Bạn có bao giờ tự hỏi vì sao bảng tin mạng xã hội của mình trông khác hẳn bảng tin của bạn bè, ngay cả khi cả hai theo dõi các trang tương tự? Mỗi giây bạn trực tuyến, các tín hiệu đều được thu thập tự động: video nào được xem tới cuối, bài đăng nào được thích hay bình luận, thậm chí bạn dừng lại bao lâu trước khi lướt qua một tiêu đề.\n\nToàn bộ hành vi này được phân tích bởi các thuật toán gợi ý có mục tiêu chính là giữ người dùng ở lại ứng dụng càng lâu càng tốt. Những bài đăng kích thích cảm xúc mạnh — như bất ngờ, giận dữ hay phấn khích — thường được xếp hạng cao hơn vì mọi người tương tác với chúng nhanh chóng. Hệ quả là những tuyên bố giật gân đôi khi lan truyền nhanh hơn nhiều so với các bản tin đã được kiểm chứng kỹ lưỡng.\n\nTheo thời gian, sự cá nhân hóa này có thể tạo ra một 'buồng vang thông tin', nơi người dùng chủ yếu chỉ được hiển thị những quan điểm vốn đã trùng khớp với niềm tin sẵn có của họ. May mắn thay, các chuyên gia năng lực số cho biết vấn đề này có thể được kiểm soát bằng những thói quen đơn giản. Người đọc được khuyến khích theo dõi nhiều nguồn tin đáng tin cậy với các góc nhìn khác nhau, kiểm chứng câu chuyện giật gân trước khi chia sẻ, và tắt các thông báo không cần thiết để sự chú ý được kiểm soát bởi chính lựa chọn của bạn thay vì một thuật toán.",
                                "key_vocabulary": [
                                    {"word": "trigger strong emotions", "meaning": "kích thích cảm xúc mạnh"},
                                    {"word": "sensational", "meaning": "giật gân, câu view"},
                                    {"word": "echo chamber", "meaning": "buồng vang thông tin (chỉ nghe lại quan điểm giống mình)"},
                                    {"word": "digital literacy", "meaning": "năng lực hiểu và sử dụng thông tin số an toàn"},
                                ],
                                "strategy_tips": [
                                    "Để ý chuỗi Câu bị động giải thích quy trình ở đoạn 1–2: 'signals are collected', 'is analyzed', 'are ranked higher', 'are mainly shown'.",
                                ],
                                "comprehension_questions": [
                                    "Why do sensational posts often get ranked higher by social media algorithms?",
                                    "What is an 'echo chamber' according to paragraph 3?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Vẽ sơ đồ quy trình 4 bước của Thuật toán từ bài đọc",
                                "steps": [
                                    "1) User signals (watch time, likes, pauses) are collected.",
                                    "2) Data is analyzed to maximize time spent on the app.",
                                    "3) Emotional/sensational posts are ranked higher -> fast reactions.",
                                    "4) Echo chamber forms -> users are mainly shown views matching their existing beliefs.",
                                ],
                                "worked_example": "Cách phá vỡ echo chamber: theo dõi nhiều nguồn tin cậy đa góc nhìn + kiểm chứng trước khi chia sẻ.",
                            },
                            "independent_practice": {
                                "title": "Viết 2 câu mô tả thói quen đọc tin của bạn",
                                "task": "Viết 2 câu nêu cách bạn kiểm chứng tin tức và quản lý thông báo điện thoại, sử dụng ít nhất 1 Câu bị động.",
                                "self_check": ["Bạn đã sử dụng đúng cấu trúc BE + V3 trong câu bị động chưa?"],
                            },
                            "summary": [
                                "Thuật toán ưu tiên giữ chân người dùng nên dễ đẩy mạnh nội dung giật gân và tạo 'echo chamber'.",
                                "Giải pháp năng lực số: đa dạng nguồn tin cậy, kiểm chứng trước khi chia sẻ, tắt thông báo không cần thiết.",
                            ],
                            "knowledge_connection": {
                                "previous": "Ứng dụng trọn vẹn từ vựng Bài 6.1 (algorithm, verify, reliable source) và Câu bị động Bài 6.2.",
                                "next": "Bài 6.4 luyện nghe bản tin ngắn & thảo luận radio về phòng chống lừa đảo trực tuyến.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U6.3] Theo bài đọc, mục tiêu chính của các thuật toán gợi ý mạng xã hội là gì?",
                                [
                                    "To keep users staying on the app for as long as possible",
                                    "To make sure every user reads the exact same news feed",
                                    "To automatically turn off unnecessary phone notifications",
                                    "To block all emotional posts from appearing online",
                                ],
                                "To keep users staying on the app for as long as possible",
                                "Đoạn 2 nêu rõ: 'recommendation algorithms whose main goal is to keep users on the app for as long as possible.'",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U6.3] 'Echo chamber' (buồng vang thông tin) trong đoạn 3 được giải thích là gì?",
                                [
                                    "A situation where users are mainly shown opinions that already match their own beliefs",
                                    "A soundproof digital studio where independent journalists record and edit daily podcasts",
                                    "A browser security extension that automatically encrypts personal passwords and private chats",
                                    "A public directory of fact-checked newsrooms curated by international journalism associations",
                                ],
                                "A situation where users are mainly shown opinions that already match their own beliefs",
                                "Đoạn 3 định nghĩa trực tiếp: 'an echo chamber, where users are mainly shown opinions that already match their own beliefs.'",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U6.3] Theo bài đọc, các bài báo đã kiểm chứng kỹ luôn lan truyền nhanh hơn các tuyên bố giật gân.",
                                False,
                                "Sai — bài đọc nói ngược lại: 'sensational claims sometimes travel much faster than carefully verified news reports.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u6-l4-tech-safety-radio-listening",
                        "title": "Bài 6.4: Luyện nghe — Chương trình Radio Công nghệ: Nhận diện Lừa đảo & Bảo vệ Tài khoản",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu cuộc phỏng vấn chuyên gia an ninh mạng trên radio, ghi nhận 3 dấu hiệu cảnh báo lừa đảo và 2 biện pháp bảo vệ tài khoản.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Nghe hiểu văn phong phát thanh/phỏng vấn công nghệ sử dụng nhiều Câu bị động ('are sent', 'have been targeted', 'can be protected').",
                                "Nắm chắc các bước hành động cụ thể chuyên gia khuyến nghị cho người dùng phổ thông.",
                            ],
                            "introduction": "Các chiêu lừa đảo tin nhắn giả mạo ngân hàng hay đơn vị giao hàng ngày càng tinh vi. Hãy lắng nghe chuyên gia an ninh mạng chia sẻ cách nhận biết nhanh chỉ trong vài giây!",
                            "listening": _b1_listening(
                                "Biên tập viên radio phỏng vấn chuyên gia an ninh mạng Kiên về làn sóng tin nhắn giả mạo (phishing) gần đây.",
                                "Host: Welcome to Tech Today. Over the past few months, thousands of residents have been targeted by text messages claiming a delivery fee must be paid immediately. Cybersecurity specialist Kien is here to explain how these scams work. Kien, why are so many careful people tricked?\nKien: Great question. Modern phishing messages are designed to create panic. They often say your bank account will be locked within two hours unless you tap a link right now. When people feel rushed, they don't pause to verify the web address.\nHost: So what red flags should listeners look out for?\nKien: First, check the sender's address carefully—fake links usually have small spelling mistakes. Second, remember that legitimate banks will never ask for your password or one-time verification code through a link or phone call.\nHost: And how can our accounts be protected more effectively?\nKien: Two quick habits make a huge difference: turn on two-factor authentication on every important account, and never reuse the same password across different websites. If a suspicious message is received, delete it and contact the company directly using its official app.",
                                "Biên tập viên: Chào mừng đến với Tech Today. Trong vài tháng qua, hàng nghìn người dân đã bị nhắm tới bởi các tin nhắn yêu cầu đóng phí giao hàng ngay lập tức. Chuyên gia an ninh mạng Kiên có mặt hôm nay để giải thích cách các vụ lừa đảo này hoạt động. Anh Kiên ơi, vì sao rất nhiều người cẩn thận vẫn bị lừa?\nKiên: Câu hỏi rất hay. Các tin nhắn giả mạo hiện đại được thiết kế để gây hoảng loạn. Chúng thường nói tài khoản ngân hàng của bạn sẽ bị khóa trong vòng hai tiếng nếu bạn không bấm vào đường link ngay. Khi thấy gấp gáp, mọi người không kịp dừng lại để kiểm chứng địa chỉ web.\nBiên tập viên: Vậy thính giả nên chú ý những dấu hiệu cảnh báo nào?\nKiên: Thứ nhất, kiểm tra kỹ địa chỉ người gửi — đường link giả thường có lỗi chính tả nhỏ. Thứ hai, hãy nhớ rằng ngân hàng thật không bao giờ yêu cầu mật khẩu hoặc mã xác thực một lần (OTP) qua đường link hay cuộc gọi.\nBiên tập viên: Và tài khoản của chúng ta có thể được bảo vệ hiệu quả hơn bằng cách nào?\nKiên: Hai thói quen nhanh tạo nên khác biệt rất lớn: bật xác thực hai yếu tố trên mọi tài khoản quan trọng, và không bao giờ dùng lại cùng một mật khẩu cho nhiều trang web khác nhau. Nếu nhận được tin nhắn khả nghi, hãy xóa nó và liên hệ trực tiếp với công ty qua ứng dụng chính thức.",
                                [
                                    "have been targeted by (đã bị nhắm mục tiêu bởi)",
                                    "red flags (dấu hiệu cảnh báo nguy hiểm)",
                                    "two-factor authentication (xác thực hai yếu tố — 2FA)",
                                    "one-time verification code (mã xác thực một lần — OTP)",
                                ],
                                "Tách rõ 2 phần câu hỏi của Host: [Red flags — dấu hiệu nhận biết] và [Protection habits — 2 thói quen bảo vệ].",
                            ),
                            "guided_practice": {
                                "title": "Ghi nhanh cẩm nang an toàn từ chuyên gia Kiên",
                                "steps": [
                                    "Chiêu tâm lý kẻ lừa đảo: tạo sự hoảng loạn/gấp gáp ('locked within two hours').",
                                    "2 Red flags: lỗi chính tả nhỏ ở link; yêu cầu mật khẩu hoặc mã OTP qua link/điện thoại.",
                                    "2 Thói quen bảo vệ: bật xác thực 2 yếu tố (2FA) + không dùng chung 1 mật khẩu cho nhiều trang.",
                                ],
                                "worked_example": "Khi nhận tin nhắn nghi ngờ -> xóa và liên hệ trực tiếp qua ứng dụng chính thức.",
                            },
                            "independent_practice": {
                                "title": "Nhắc nhở người thân bằng 3 câu tiếng Anh",
                                "task": "Tóm tắt 2 biện pháp bảo vệ tài khoản của chuyên gia Kiên cho người thân trong gia đình bằng tiếng Anh.",
                                "self_check": ["Bạn đã sử dụng cụm 'two-factor authentication' và 'official app' chính xác chưa?"],
                            },
                            "summary": [
                                "Nhận diện phishing qua cảm giác bị hối thúc gấp gáp, lỗi chính tả trên link và yêu cầu mật khẩu/OTP.",
                            ],
                            "knowledge_connection": {
                                "previous": "Luyện nghe trực tiếp Câu bị động ở nhiều thì ('have been targeted', 'are designed', 'will be locked', 'can be protected').",
                                "next": "Bài 6.5 thực hành Nói thảo luận tác động công nghệ & Viết bài báo ngắn/bản tin hướng dẫn B1.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U6.4] Theo chuyên gia Kiên, vì sao nhiều người cẩn thận vẫn mắc bẫy tin nhắn giả mạo (phishing)?",
                                [
                                    "Because the messages create panic and rush people so they don't pause to verify the web address.",
                                    "Because legitimate banks always ask for passwords through text links.",
                                    "Because official apps do not allow users to delete messages.",
                                    "Because two-factor authentication cannot be turned on for mobile phones.",
                                ],
                                "Because the messages create panic and rush people so they don't pause to verify the web address.",
                                "Kiên giải thích: 'Modern phishing messages are designed to create panic... When people feel rushed, they don't pause to verify the web address.'",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U6.4] Hai thói quen bảo vệ tài khoản nào được Kiên khuyến nghị mạnh mẽ nhất?",
                                [
                                    "Turn on two-factor authentication and never reuse the same password across websites",
                                    "Share your OTP code only over phone calls and keep one simple password",
                                    "Click links quickly to check if they are real and turn off all apps",
                                    "Avoid using official banking apps completely",
                                ],
                                "Turn on two-factor authentication and never reuse the same password across websites",
                                "Kiên nêu rõ 2 thói quen: bật 'two-factor authentication' và 'never reuse the same password across different websites'.",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U6.4] Nếu nhận được tin nhắn khả nghi, chuyên gia khuyên nên bấm ngay vào link để kiểm tra rồi mới gọi ngân hàng.",
                                False,
                                "Sai — Kiên khuyên: 'delete it and contact the company directly using its official app.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u6-l5-media-tech-speaking-writing",
                        "title": "Bài 6.5: Nói & Viết — Thảo luận Truyền thông Số & Viết Bài hướng dẫn An toàn Mạng",
                        "skill_focus": "mixed",
                        "objective": "Thảo luận cân bằng hai mặt của mạng xã hội khi nói và viết bài viết hướng dẫn/bản tin ngắn (130–160 từ) sử dụng tự nhiên Câu bị động.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Trình bày quan điểm cân bằng về công nghệ số (lợi ích + rủi ro + giải pháp) trong thảo luận B1.",
                                "Viết bài viết dạng thông tin/hướng dẫn (article) có giọng văn khách quan bằng Câu bị động (is collected, should be verified, must be protected).",
                            ],
                            "introduction": "Kết hợp giọng chủ động (lời khuyên trực tiếp cho người đọc) và giọng bị động (mô tả cơ chế, quy định khách quan) giúp bài viết công nghệ của bạn đạt chuẩn báo chí bậc B1.",
                            "speaking": {
                                "topic": "Thảo luận: 'Mạng xã hội giúp ta cập nhật tin tức tốt hơn hay khiến ta dễ bị nhiễu thông tin hơn?'",
                                "scenario": "Bạn thảo luận cùng bạn học về cách sử dụng mạng xã hội thông minh để học tập và đọc tin.",
                                "useful_phrases": [
                                    "On the one hand, breaking news is shared within seconds...",
                                    "On the other hand, unverified rumors can spread just as quickly...",
                                    "In my experience, the key is how information is verified...",
                                    "If we follow reliable sources and limit notifications, social media becomes a useful tool.",
                                ],
                                "prompts": [
                                    "Mention one real advantage of getting news through digital platforms.",
                                    "Explain one risk (algorithms, echo chambers, or online scams).",
                                    "Suggest two practical habits every young user should adopt.",
                                ],
                                "sample_dialogue": [
                                    "A: Do you mostly read news on social media or on official news websites?",
                                    "B: Honestly, I discover many headlines on social media first because breaking updates are posted immediately. However, I never stop there.",
                                    "A: Why not?",
                                    "B: Because algorithms often push emotional posts rather than balanced facts. Whenever a story looks dramatic, I check whether it has been reported by at least two reliable sources.",
                                    "A: That's smart! I've also started turning off non-essential app alerts so I don't waste an hour scrolling every evening.",
                                ],
                                "pronunciation_focus": "Phát âm rõ đuôi -ed của các động từ bị động phổ biến: shared (/ʃerd/), posted (/ˈpoʊs.tɪd/), verified (/ˈver.ə.faɪd/), protected (/prəˈtek.tɪd/).",
                                "tips": "Sử dụng cặp 'On the one hand... On the other hand...' để thể hiện tư duy hai chiều đặc trưng của CEFR B1.",
                            },
                            "writing": {
                                "task": "Viết một bài viết ngắn (130–160 từ) cho bản tin sinh viên với chủ đề 'How Students Can Stay Safe and Informed Online', sử dụng ít nhất 3 Câu bị động (Passive Voice).",
                                "word_count_target": "130–160 từ",
                                "structure_guide": [
                                    "Tiêu đề rõ ràng và thu hút.",
                                    "Đoạn 1 (Thực trạng): Nêu vai trò của mạng xã hội & rủi ro (dữ liệu cá nhân được thu thập / tin giả được chia sẻ).",
                                    "Đoạn 2 (3 nguyên tắc thực tế): Kiểm chứng nguồn tin cậy, bảo vệ quyền riêng tư & bật 2FA.",
                                    "Đoạn 3 (Kết luận): Khẳng định công nghệ phục vụ tốt khi người dùng chủ động kiểm soát.",
                                ],
                                "checklist": [
                                    "Có ít nhất 3 Câu bị động chia chuẩn (is/are + V3, has/have been + V3, should/must be + V3)?",
                                    "Có từ vựng Unit 6 (verify, reliable source, privacy, algorithm, online scam)?",
                                    "Độ dài nằm trong khoảng 130–160 từ?",
                                ],
                                "sample_answer": "How Students Can Stay Safe and Informed Online\n\nEvery day, millions of news clips and messages are shared across social media platforms. While digital tools make learning and staying updated faster than ever, students are also frequently targeted by sensational misinformation and clever online scams.\n\nFortunately, most digital risks can be reduced with three simple habits. First, dramatic headlines should always be verified using at least two reliable news sources before they are forwarded to friends. Second, personal privacy must be protected carefully: review app permissions regularly, turn on two-factor authentication, and never reuse the same password on multiple websites. Finally, remember that social feeds are shaped by algorithms designed to hold your attention, so mute unnecessary notifications during study hours.\n\nWhen technology is used with awareness and critical thinking, students can enjoy its benefits while staying safe and focused.",
                                "sample_vi": "Sinh viên làm thế nào để an toàn và cập nhật tin tức thông minh trên mạng\n\nMỗi ngày, hàng triệu đoạn tin và thông điệp được chia sẻ trên các nền tảng mạng xã hội. Dù các công cụ số giúp việc học và cập nhật nhanh hơn bao giờ hết, sinh viên cũng thường xuyên bị nhắm tới bởi thông tin sai lệch giật gân và các vụ lừa đảo trực tuyến tinh vi.\n\nMay mắn thay, hầu hết rủi ro số có thể được giảm thiểu bằng ba thói quen đơn giản. Thứ nhất, những tiêu đề giật gân luôn nên được kiểm chứng qua ít nhất hai nguồn tin đáng tin cậy trước khi chuyển tiếp cho bạn bè. Thứ hai, quyền riêng tư cá nhân phải được bảo vệ cẩn thận: rà soát quyền ứng dụng thường xuyên, bật xác thực hai yếu tố và không bao giờ dùng chung một mật khẩu cho nhiều trang web. Cuối cùng, hãy nhớ bảng tin mạng xã hội được định hình bởi các thuật toán nhằm giữ sự chú ý của bạn, nên hãy tắt thông báo không cần thiết trong giờ học.\n\nKhi công nghệ được sử dụng bằng sự tỉnh táo và tư duy phản biện, sinh viên có thể tận hưởng lợi ích của nó mà vẫn an toàn và tập trung.",
                                "common_errors": [
                                    "Viết bị động thiếu 'be' ('headlines should always verified' -> ✓ 'should always be verified').",
                                ],
                            },
                            "guided_practice": {
                                "title": "Rà soát 5 câu bị động trong bài mẫu",
                                "steps": [
                                    "are shared (Present Simple Passive)",
                                    "are targeted (Present Simple Passive)",
                                    "can be reduced / should be verified / must be protected (Modal Passive)",
                                ],
                                "worked_example": "Câu bị động giúp bài viết hướng dẫn mang giọng khách quan, chuyên nghiệp thay vì lặp lại 'You should...' quá nhiều.",
                            },
                            "independent_practice": {
                                "title": "Viết bài bản tin sinh viên 140 từ của bạn",
                                "task": "Soạn bài viết về an toàn mạng hoặc đọc tin thông minh có ít nhất 3 Câu bị động và kiểm tra theo checklist.",
                                "self_check": ["Tất cả các động từ chính sau be đều đã chia ở V3/ed chưa?"],
                            },
                            "summary": [
                                "Phối hợp Câu bị động với cặp chuyển ý 'On the one hand... On the other hand...' giúp bài nói/viết chủ đề công nghệ đạt chuẩn CEFR B1.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng kết toàn bộ Unit 6 và Chương 3 (Du lịch – Văn hóa & Truyền thông – Công nghệ số).",
                                "next": "Hoàn thành Unit 6 & Chương 3 Assessment rồi sang Chương 4 (Môi trường – Đô thị & Sức khỏe – Lối sống)!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U6.5] Chọn câu bị động với động từ khuyết thiếu ĐÚNG hoàn toàn cho bài viết an toàn mạng:",
                                [
                                    "Personal passwords must never be shared, and suspicious claims should always be verified.",
                                    "Personal passwords must never shared, and suspicious claims should always verified.",
                                    "Personal passwords must never be sharing, and suspicious claims should always be verify.",
                                    "Personal passwords mustn't to be shared, and suspicious claims should verified.",
                                ],
                                "Personal passwords must never be shared, and suspicious claims should always be verified.",
                                "Cấu trúc Modal Passive chuẩn: modal + (adverb) + be + V3 ('must never be shared', 'should always be verified').",
                                "grammar_practice",
                                10,
                            ),
                            _order(
                                "[B1 U6.5] Sắp xếp thành câu bị động mô tả vai trò của thuật toán:",
                                ["Social", "media", "feeds", "are", "shaped", "by", "recommendation", "algorithms."],
                                "Câu bị động Hiện tại đơn số nhiều: 'feeds are shaped by + tác nhân'.",
                                15,
                            ),
                            _fill(
                                "[B1 U6.5] Điền 2 từ (cách nhau 1 dấu cách): 'Most online risks can ____ ____ (reduce) with simple security habits.'",
                                ["be reduced"],
                                "Modal Passive: can + be + V3 ('be reduced').",
                                "be + V3",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B1 Unit 6 Assessment] Chọn câu bị động ĐÚNG ngữ pháp ở cả hai vế:",
                        [
                            "The phishing website was reported yesterday and has already been blocked by the network.",
                            "The phishing website reported yesterday and has already blocked by the network.",
                            "The phishing website was happened yesterday and has been blocking.",
                            "The phishing website is reported yesterday and was already be blocked.",
                        ],
                        "The phishing website was reported yesterday and has already been blocked by the network.",
                        "'yesterday' -> Past Simple Passive ('was reported'); 'already' -> Present Perfect Passive ('has already been blocked').",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[B1 Unit 6 Assessment] Chọn câu sử dụng từ vựng truyền thông số CHÍNH XÁC nhất:",
                        [
                            "Readers should verify shocking claims with reliable sources to avoid falling for misinformation.",
                            "Readers should verifyed shocking claims with reliable resources to protect their private.",
                            "An echo chamber happens when users read many opposing reliable sources.",
                            "Legitimate banks always ask for your OTP code through text links.",
                        ],
                        "Readers should verify shocking claims with reliable sources to avoid falling for misinformation.",
                        "'verify + claims', 'reliable sources' và 'avoid + V-ing' đều chuẩn xác.",
                        "vocabulary_practice",
                        15,
                    ),
                    _fill(
                        "[B1 Unit 6 Assessment] Điền 2 từ: 'All sensitive user files ____ ____ (encrypt) automatically every night.' (Hiện tại đơn bị động)",
                        ["are encrypted"],
                        "Chủ ngữ số nhiều 'files' + 'every night' -> Present Simple Passive 'are encrypted'.",
                        "are + V3",
                        15,
                    ),
                    _tf(
                        "[B1 Unit 6 Assessment] Câu 'A serious server outage was happened at 3 p.m.' sử dụng Câu bị động chính xác.",
                        False,
                        "Sai — 'happen' là nội động từ nên KHÔNG có dạng bị động; phải viết 'A serious server outage happened at 3 p.m.'",
                        15,
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[B1 Chương 3] Chọn câu kết hợp Mệnh đề quan hệ không xác định và Câu bị động ĐÚNG:",
                [
                    "Hoi An, which was recognized as a UNESCO heritage site in 1999, is visited by travelers from around the world.",
                    "Hoi An, that was recognized as a UNESCO heritage site in 1999, visited by travelers.",
                    "Hoi An which was recognized as a UNESCO heritage site in 1999 is visit by international travelers every year.",
                    "Hoi An, where was recognized as a UNESCO heritage site in 1999, has visited by thousands of travelers.",
                ],
                "Hoi An, which was recognized as a UNESCO heritage site in 1999, is visited by travelers from around the world.",
                "Mệnh đề không xác định dùng dấu phẩy + 'which' kết hợp Past Passive ('was recognized') và Present Passive ('is visited').",
                "grammar_practice",
                15,
            ),
            _mcq(
                "[B1 Chương 3] Chọn cặp từ hoàn chỉnh: 'Before sharing dramatic news, ____ the facts with a ____ source.'",
                ["verify / reliable", "broaden / private", "adapt / authentic", "reschedule / cultural"],
                "verify / reliable",
                "'verify the facts' (kiểm chứng sự thật) và 'a reliable source' (nguồn tin đáng tin cậy).",
                "vocabulary_practice",
                15,
            ),
            _fill(
                "[B1 Chương 3] Điền 1 từ: 'We interviewed a local chef ____ family has run this restaurant since 1975.'",
                ["whose"],
                "Chỉ quan hệ sở hữu giữa 'chef' và 'family' -> dùng 'whose'.",
                "5 chữ cái",
                15,
            ),
            _order(
                "[B1 Chương 3] Sắp xếp thành câu bị động Hiện tại hoàn thành chuẩn:",
                ["Two", "new", "privacy", "features", "have", "been", "added", "this", "week."],
                "Present Perfect Passive số nhiều: 'Two new privacy features have been added this week.'",
                15,
            ),
        ],
    },
    # =========================================================================
    # MODULE 4: ENVIRONMENT, SUSTAINABILITY & MODERN HEALTH (UNITS 7–8)
    # =========================================================================
    {
        "title": "Chương 4: Môi trường Bền vững & Sức khỏe – Cân bằng Lối sống",
        "description": "Thảo luận vấn đề môi trường đô thị bằng động từ khuyết thiếu suy luận & nghĩa vụ (must/might/can't/ought to) và phân tích thói quen sức khỏe bằng Gerunds/Infinitives đổi nghĩa (remember/stop/try/forget) cùng used to / be used to.",
        "objectives": [
            "Sử dụng chính xác động từ khuyết thiếu suy luận hiện tại (must be, might/could be, can't be) và nghĩa vụ/khuyên nhủ (must, have to, mustn't, don't have to, ought to).",
            "Phân biệt rành mạch sự thay đổi nghĩa của remember, forget, stop, try khi đi với V-ing vs. to V.",
            "Phân biệt chuẩn xác 'used to + V' (thói quen quá khứ đã bỏ) với 'be/get used to + V-ing/N' (đã/đang quen với điều gì ở hiện tại).",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 7: ENVIRONMENT, URBAN SUSTAINABILITY & COMMUNITY ACTION
            # -----------------------------------------------------------------
            {
                "title": "Unit 7: Environment, Urban Sustainability & Community Action",
                "description": "Từ vựng môi trường đô thị – năng lượng xanh và làm chủ Modals of Present Deduction (must / might / can't) cùng Obligation (mustn't vs. don't have to).",
                "lessons": [
                    {
                        "slug": "en-b1-u7-l1-environment-sustainability-vocab",
                        "title": "Bài 7.1: Môi trường Đô thị, Năng lượng Tái tạo & Hành động Cộng đồng",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 5 cụm từ môi trường bậc B1 (renewable energy, single-use plastic, carbon footprint, sustainable, eco-friendly).",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Gọi tên chuẩn các giải pháp bền vững: renewable energy, reusable containers, public bike lanes, recycling campaign.",
                                "Phân biệt 'reduce / reuse / recycle' và sử dụng cụm 'carbon footprint', 'sustainable', 'single-use plastic' trong ngữ cảnh thực tế.",
                            ],
                            "introduction": "Môi trường và phát triển bền vững là một trong những chủ đề trọng tâm nhất của mọi kỳ thi và thảo luận quốc tế bậc B1–B2. Bộ từ vựng này giúp bạn nói cụ thể về giải pháp thay vì chỉ nói chung chung 'protect the earth'.",
                            "vocabulary": [
                                {
                                    "word": "renewable energy",
                                    "reading": "/rɪˈnuː.ə.bəl ˈen.ɚ.dʒi/",
                                    "pos": "noun phrase",
                                    "meaning": "năng lượng tái tạo (mặt trời, gió, thủy điện)",
                                    "example": "More cities are investing in renewable energy such as solar panels on school roofs.",
                                    "example_vi": "Ngày càng nhiều thành phố đầu tư vào năng lượng tái tạo như pin mặt trời trên mái trường học.",
                                    "collocations": ["invest in renewable energy", "solar and wind power", "fossil fuels"],
                                    "context": "Đối lập với 'fossil fuels' (nhiên liệu hóa thạch: than, dầu, khí đốt).",
                                    "common_mistake": "Viết 'renew energy' -> tính từ đúng là 'renewable energy'.",
                                },
                                {
                                    "word": "single-use plastic",
                                    "reading": "/ˌsɪŋ.ɡəl.juːs ˈplæs.tɪk/",
                                    "pos": "noun phrase",
                                    "meaning": "đồ nhựa dùng một lần (ống hút, túi ni-lông, ly nhựa)",
                                    "example": "Many cafés now offer a discount when customers avoid single-use plastic cups.",
                                    "example_vi": "Nhiều quán cà phê hiện giảm giá khi khách hàng tránh dùng ly nhựa một lần.",
                                    "collocations": ["cut down on single-use plastic", "ban single-use bags", "reusable bottle"],
                                    "context": "Cụm từ cực kỳ chính xác thay cho 'throw-away plastic'.",
                                    "common_mistake": "Nhầm với 'reusable' (có thể tái sử dụng nhiều lần).",
                                },
                                {
                                    "word": "carbon footprint",
                                    "reading": "/ˌkɑːr.bən ˈfʊt.prɪnt/",
                                    "pos": "noun phrase",
                                    "meaning": "dấu chân carbon (tổng lượng khí thải nhà kính tạo ra từ hoạt động của một người/tổ chức)",
                                    "example": "Cycling to work twice a week is a simple way to lower your carbon footprint.",
                                    "example_vi": "Đạp xe đi làm hai lần mỗi tuần là cách đơn giản để giảm dấu chân carbon của bạn.",
                                    "collocations": ["reduce / lower one's carbon footprint", "measure carbon footprint"],
                                    "context": "Đi với động từ 'reduce / lower / shrink'.",
                                    "common_mistake": "Nói 'destroy my carbon footprint' -> ✓ 'reduce / lower my carbon footprint'.",
                                },
                                {
                                    "word": "sustainable",
                                    "reading": "/səˈsteɪ.nə.bəl/",
                                    "pos": "adjective",
                                    "meaning": "bền vững (duy trì lâu dài mà không làm cạn kiệt tài nguyên thiên nhiên)",
                                    "example": "Community gardens promote sustainable urban living and cleaner air.",
                                    "example_vi": "Các khu vườn cộng đồng thúc đẩy lối sống đô thị bền vững và bầu không khí trong lành hơn.",
                                    "collocations": ["sustainable lifestyle", "sustainable transport", "sustainability (danh từ)"],
                                    "context": "Trọng âm rơi vào âm tiết thứ hai: sus-TAIN-a-ble.",
                                    "common_mistake": "Nhầm tính từ 'sustainable' với danh từ 'sustainability'.",
                                },
                                {
                                    "word": "cut down on",
                                    "reading": "/kʌt daʊn ɑːn/",
                                    "pos": "phrasal verb",
                                    "meaning": "cắt giảm, dùng ít đi (rác thải, điện, đồ nhựa, đường)",
                                    "example": "Our office cut down on paper waste by moving all forms online.",
                                    "example_vi": "Văn phòng chúng tôi cắt giảm rác thải giấy bằng cách chuyển toàn bộ biểu mẫu lên mạng.",
                                    "collocations": ["cut down on waste", "cut down on electricity", "cut down on driving"],
                                    "context": "Luôn đủ 3 từ 'cut down on' + danh từ / V-ing.",
                                    "common_mistake": "Quên giới từ 'on' ('cut down plastic' mang nghĩa chặt đổ -> ✓ 'cut down on plastic').",
                                },
                            ],
                            "guided_practice": {
                                "title": "Ghép cặp động từ + danh từ môi trường chuẩn B1",
                                "steps": [
                                    "invest in -> renewable energy.",
                                    "cut down on -> single-use plastic / paper waste.",
                                    "reduce / lower -> your carbon footprint.",
                                    "promote -> sustainable transport / living.",
                                ],
                                "worked_example": "Cắt giảm đồ nhựa dùng một lần giúp giảm dấu chân carbon -> Cutting down on single-use plastic helps reduce your carbon footprint.",
                            },
                            "independent_practice": {
                                "title": "Nêu 2 thói quen xanh của cá nhân hoặc địa phương",
                                "task": "Nói 2 câu sử dụng 'cut down on', 'reusable' và 'carbon footprint'.",
                                "self_check": ["Bạn đã dùng đủ 3 từ 'cut down on' và đúng tính từ 'renewable / sustainable' chưa?"],
                            },
                            "summary": [
                                "renewable energy (năng lượng tái tạo), single-use plastic (nhựa dùng 1 lần), carbon footprint (dấu chân carbon), sustainable (bền vững), cut down on (cắt giảm).",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết nối chủ đề giao thông công cộng (A2 Unit 7) và du lịch bền vững (B1 Unit 5) sang chủ đề môi trường đô thị.",
                                "next": "Bài 7.2 học Modals of Deduction (must/might/can't) và Obligation (mustn't vs. don't have to) để phân tích bằng chứng môi trường & quy định cộng đồng.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U7.1] Chọn câu sử dụng collocations môi trường ĐÚNG hoàn toàn:",
                                [
                                    "Bringing a reusable bottle helps you cut down on single-use plastic and lower your carbon footprint.",
                                    "Bringing a reusable bottle helps you cut down single-use plastic and destroy your carbon footprint.",
                                    "Cities should invest in renew energy to build sustainability transport.",
                                    "Fossil fuels are the cleanest type of renewable energy.",
                                ],
                                "Bringing a reusable bottle helps you cut down on single-use plastic and lower your carbon footprint.",
                                "'cut down on + N' và 'lower your carbon footprint' là hai collocations chuẩn tự nhiên.",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U7.1] Điền 2 từ (cách nhau 1 dấu cách): 'Solar and wind power are popular forms of ____ ____.'",
                                ["renewable energy"],
                                "'renewable energy' = năng lượng tái tạo.",
                                "Năng lượng tái tạo",
                                10,
                            ),
                            _match(
                                "[B1 U7.1] Nối cụm từ môi trường với định nghĩa phù hợp:",
                                {
                                    "carbon footprint": "tổng lượng khí thải nhà kính từ hoạt động sống",
                                    "single-use plastic": "đồ nhựa chỉ dùng một lần rồi bỏ",
                                    "cut down on": "chủ động cắt giảm mức tiêu thụ",
                                    "sustainable": "bền vững, không làm cạn kiệt tài nguyên",
                                },
                                "Ghi nhớ các cụm từ này để áp dụng vào bài đọc và bài viết giải pháp môi trường cuối Unit 7.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-l08-modals-deduction-present",
                        "title": "Bài 7.2: Ngữ pháp — Suy luận Hiện tại (must / might / can't) & Quy định (mustn't vs. don't have to)",
                        "skill_focus": "grammar",
                        "objective": "Sử dụng chính xác must / might / could / can't để đưa ra suy luận logic dựa trên bằng chứng ở hiện tại, và phân biệt tuyệt đối mustn't (cấm) với don't have to (không cần).",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt 3 mức độ suy luận hiện tại từ bằng chứng: must (chắc hẳn là ~95%), might/may/could (có thể là ~50%), can't (chắc chắn KHÔNG thể là — LƯU Ý: KHÔNG dùng 'mustn't' để suy luận phủ định!).",
                                "Phân biệt rõ nghĩa quy định: mustn't (CẤM tuyệt đối) ≠ don't have to (không bắt buộc).",
                                "Sử dụng dạng tiếp diễn của suy luận: 'They must be building a new bike lane.'",
                            ],
                            "introduction": "Thấy trời đầy khói bụi và hàng xe dừng dài, bạn suy luận: 'There must be a traffic jam ahead!' Nhưng khi muốn nói 'Chắc chắn KHÔNG phải là...', rất nhiều người học sai khi viết 'It mustn't be...' — trong tiếng Anh, suy luận phủ định BẮT BUỘC dùng 'can't' ('It can't be true')!",
                            "grammar": [
                                {
                                    "title": "Modals of Present Deduction (must / might / could / can't) & Obligation (mustn't vs. don't have to)",
                                    "formula": "Suy luận chắc chắn ĐÚNG: S + must + V / be + V-ing  |  Có khả năng: S + might/may/could + V  |  Suy luận chắc chắn SAI: S + can't + V (KHÔNG dùng mustn't!)",
                                    "explanation": "1) Suy luận hiện tại dựa vào dấu hiệu trước mắt: 'must' (logic khẳng định 95%), 'might/may/could' (khả năng chưa chắc chắn), 'can't' (logic bác bỏ 95% — trái nghĩa với 'must' khi suy luận!). 2) Nghĩa vụ & cấm đoán: 'mustn't' = bị cấm ('Visitors mustn't litter in the national park'), còn 'don't have to' = không cần thiết ('You don't have to bring gloves—volunteers provide them'). 'ought to' tương đương 'should' nhưng trang trọng hơn một chút.",
                                    "affirmative": "Look at all those solar panels on the roof—their electricity bill must be very low.",
                                    "negative": "That river water can't be safe to drink; it's full of factory waste.",
                                    "question": "Could the sudden noise outside be the new recycling truck?",
                                    "comparison": "Suy luận phủ định: 'He just finished lunch, so he can't be hungry.' (✓) ≠ ✗ 'He mustn't be hungry.' | Quy định: 'You mustn't burn plastic here.' (Cấm!) ≠ 'You don't have to sort glass here.' (Không bắt buộc).",
                                    "usage": "Suy đoán nguyên nhân sự cố môi trường/đời sống từ bằng chứng và nêu rõ quy định cộng đồng.",
                                    "examples": [
                                        "The air quality index dropped to green today—the morning rain must have cleared the dust, and the wind must be helping too.",
                                        "If the recycling bin is overflowing, the collection truck might be running late.",
                                        "She lives only two blocks away and cycles everywhere, so that SUV can't belong to her.",
                                        "Campers mustn't leave food waste on the trail, though they don't have to carry their own water filters because clean taps are available.",
                                    ],
                                    "common_mistakes": [
                                        "Dùng 'mustn't' thay cho 'can't' khi suy luận phủ định: ✗ 'That price mustn't be right' -> ✓ 'That price can't be right'.",
                                        "Thêm 'to' sau must/might/can't: ✗ 'It might to rain' -> ✓ 'It might rain'.",
                                        "Dùng 'can' (khẳng định) cho suy luận cụ thể: dùng 'could / might / may' thay vì 'can' ('It could be a leak', không nói 'It can be a leak').",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "Bảng đối lập 1 giây: Suy luận vs. Quy định",
                                "steps": [
                                    "Suy luận: Chắc chắn ĐÚNG -> MUST | Có thể -> MIGHT/COULD | Chắc chắn SAI -> CAN'T.",
                                    "Quy định: Bắt buộc -> MUST/HAVE TO | Cấm -> MUSTN'T | Không cần -> DON'T HAVE TO.",
                                ],
                                "worked_example": "Đèn văn phòng tắt hết và cửa đã khóa -> Chắc chắn không còn ai bên trong -> Nobody can be inside / There can't be anyone inside.",
                            },
                            "independent_practice": {
                                "title": "Đưa 3 suy luận từ bằng chứng đời sống",
                                "task": "Quan sát 1 tình huống (VD: công viên rất sạch và đông người đạp xe) và viết 3 câu suy luận dùng must, might và can't.",
                                "self_check": ["Bạn đã chắc chắn dùng 'can't' (chứ không phải 'mustn't') cho câu suy luận phủ định chưa?"],
                            },
                            "summary": [
                                "Suy luận hiện tại: must (chắc chắn đúng) ↔ can't (chắc chắn sai); might/may/could (có thể).",
                                "Quy định: mustn't (bị cấm) ≠ don't have to (không cần thiết).",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp từ should/have to ở A2 Unit 5 lên hệ thống suy luận logic bậc B1 (chuẩn bị cho Past Modals 'must have / can't have' ở B2 Unit 2!).",
                                "next": "Bài 7.3 đọc bài về các sáng kiến thành phố xanh tại châu Á và châu Âu.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U7.2] 'The office lights are all off and the doors are locked, so everyone ____ have gone home, and the manager ____ still be inside.' — Chọn cặp suy luận đúng:",
                                ["must / can't", "must / mustn't", "can / mustn't", "might / don't have to"],
                                "must / can't",
                                "Suy luận chắc chắn ĐÚNG dùng 'must'; suy luận chắc chắn SAI bắt buộc dùng 'can't' (KHÔNG dùng 'mustn't').",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "[B1 U7.2] Chọn câu diễn đạt ĐÚNG quy định công viên sinh thái (CẤM xả rác vs. KHÔNG CẦN mua vé):",
                                [
                                    "Visitors mustn't leave plastic trash on the trail, and they don't have to pay an entrance fee.",
                                    "Visitors don't have to leave plastic trash on the trail, and they mustn't pay an entrance fee.",
                                    "Visitors can't to leave trash on the trail, and they mustn't to pay.",
                                    "Visitors mustn't bringing plastic bottles, and they don't have pay.",
                                ],
                                "Visitors mustn't leave plastic trash on the trail, and they don't have to pay an entrance fee.",
                                "'mustn't' = bị cấm (cấm xả rác); 'don't have to' = không bắt buộc (miễn phí vé vào cổng).",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U7.2] Điền 1 động từ khuyết thiếu suy luận phủ định: 'That tiny solar lamp ____ cost 500 dollars—there must be a typo on the price tag!'",
                                ["can't", "cannot"],
                                "Suy luận bác bỏ ('chắc chắn không thể tốn 500 đô được') bắt buộc dùng 'can't' / 'cannot'.",
                                "Suy luận chắc chắn sai",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u7-l3-green-cities-reading",
                        "title": "Bài 7.3: Đọc hiểu — Cách các Thành phố Xanh cắt giảm Rác thải và Nhiệt độ Đô thị",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài viết môi trường đô thị bậc B1 (~215 từ), đối chiếu 3 giải pháp thực tiễn ở các thành phố khác nhau và đánh giá tính khả thi.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Đọc phân tích mối liên hệ nguyên nhân – giải pháp trong các sáng kiến môi trường đô thị.",
                                "Nắm từ vựng quy hoạch bền vững: urban heat island, shaded bike lane, rooftop garden, deposit-return scheme.",
                            ],
                            "introduction": "Mùa hè ở các đô thị lớn ngày càng oi bức do bê tông và giao thông dày đặc. Bài đọc này cho thấy những thay đổi thiết thực ở cấp cộng đồng và thành phố đang tạo ra khác biệt lớn ra sao.",
                            "reading": {
                                "title": "Cooler Streets, Cleaner Air: Practical Ideas from Green Cities",
                                "text": "Large cities often feel several degrees hotter than nearby rural areas—a pattern scientists call the 'urban heat island' effect. Concrete roads and dark roofs absorb sunlight all day and release heat long after sunset. Waiting for huge global treaties alone might take years, so many local governments and neighborhoods have started taking practical steps right now.\n\nFirst, tree-lined streets and rooftop gardens are expanding rapidly. In cities like Singapore and Medellin, green corridors planted along busy avenues have lowered street temperatures by up to two degrees while giving pedestrians pleasant shade. Second, several European and Asian towns have introduced deposit-return schemes for plastic and glass bottles: shoppers pay a small refundable deposit when buying a drink and get the cash back automatically at recycling machines. Where these programs exist, bottle recycling rates often jump above 85 percent.\n\nFinally, making sustainable transport safe and convenient matters more than simply telling people to drive less. When cities build protected bike lanes and reliable electric buses, commuters don't have to sacrifice comfort to lower their carbon footprint. As urban planners point out, green habits stick longest when the eco-friendly choice is also the easiest daily choice.",
                                "translation": "Các thành phố lớn thường nóng hơn vùng nông thôn lân cận vài độ — một hiện tượng các nhà khoa học gọi là hiệu ứng 'đảo nhiệt đô thị'. Đường bê tông và mái nhà sẫm màu hấp thụ ánh nắng cả ngày và tỏa nhiệt kéo dài sau khi mặt trời lặn. Chờ đợi các hiệp ước toàn cầu lớn có thể mất nhiều năm, nên nhiều chính quyền địa phương và khu dân cư đã bắt đầu hành động thiết thực ngay lúc này.\n\nThứ nhất, các tuyến phố rợp bóng cây và vườn trên mái đang mở rộng nhanh chóng. Ở những thành phố như Singapore và Medellin, các hành lang xanh trồng dọc đại lộ đông đúc đã giúp giảm nhiệt độ mặt đường tới hai độ đồng thời mang lại bóng mát dễ chịu cho người đi bộ. Thứ hai, nhiều thị trấn châu Âu và châu Á đã áp dụng cơ chế đặt cọc – hoàn tiền cho chai nhựa và thủy tinh: người mua trả thêm khoản cọc nhỏ có thể hoàn lại khi mua đồ uống và nhận lại tiền tự động tại máy tái chế. Ở những nơi có chương trình này, tỷ lệ tái chế chai thường vọt lên trên 85%.\n\nCuối cùng, làm cho giao thông bền vững trở nên an toàn và tiện lợi quan trọng hơn việc chỉ khuyên mọi người ít lái xe hơn. Khi thành phố xây làn xe đạp có rào chắn bảo vệ và xe buýt điện đáng tin cậy, người đi làm không phải hy sinh sự thoải mái để giảm dấu chân carbon. Như các nhà quy hoạch đô thị chỉ ra, thói quen xanh tồn tại lâu nhất khi lựa chọn thân thiện môi trường cũng chính là lựa chọn tiện lợi nhất hằng ngày.",
                                "key_vocabulary": [
                                    {"word": "urban heat island", "meaning": "hiệu ứng đảo nhiệt đô thị"},
                                    {"word": "green corridor", "meaning": "hành lang cây xanh trong đô thị"},
                                    {"word": "refundable deposit", "meaning": "khoản tiền đặt cọc được hoàn lại"},
                                    {"word": "stick longest", "meaning": "duy trì bền vững lâu dài nhất"},
                                ],
                                "strategy_tips": [
                                    "Đọc kỹ câu kết bài ('green habits stick longest when...') — đây thường là đáp án cho câu hỏi ý chính/thông điệp tác giả.",
                                ],
                                "comprehension_questions": [
                                    "How does a deposit-return scheme encourage higher bottle recycling rates?",
                                    "According to urban planners, when do green habits last the longest?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Tổng hợp 3 giải pháp đô thị xanh từ bài đọc",
                                "steps": [
                                    "1) Green corridors & rooftop gardens -> hạ nhiệt độ đường phố tới 2°C.",
                                    "2) Deposit-return schemes -> hoàn tiền cọc chai nhựa/thủy tinh -> tỷ lệ tái chế > 85%.",
                                    "3) Protected bike lanes & electric buses -> biến lựa chọn xanh thành lựa chọn dễ dàng nhất.",
                                ],
                                "worked_example": "Nguyên lý cốt lõi: thiết kế hạ tầng tiện lợi hiệu quả hơn chỉ kêu gọi suông.",
                            },
                            "independent_practice": {
                                "title": "Đánh giá giải pháp phù hợp nhất với thành phố bạn",
                                "task": "Chọn 1 trong 3 giải pháp trên và viết 2 câu giải thích vì sao nó khả thi ở nơi bạn sống.",
                                "self_check": ["Bạn đã dùng đúng từ vựng bền vững (carbon footprint, sustainable, green corridors)?"],
                            },
                            "summary": [
                                "Hiệu ứng đảo nhiệt đô thị được giảm nhờ hành lang cây xanh; rác thải nhựa giảm nhờ cơ chế hoàn cọc chai; thói quen xanh bền vững nhất khi nó tiện lợi.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp từ vựng Unit 7.1 và ngữ pháp Unit 7.2 ('might take years', 'don't have to sacrifice').",
                                "next": "Bài 7.4 luyện nghe cuộc họp cộng đồng khu dân cư lên kế hoạch ngày dọn rác & giảm nhựa.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U7.3] Cơ chế 'deposit-return scheme' (đặt cọc – hoàn tiền) hoạt động như thế nào theo đoạn 2?",
                                [
                                    "Shoppers pay a small refundable deposit when buying a drink and get cash back at recycling machines.",
                                    "Supermarket shoppers are legally banned from purchasing any plastic or glass bottled drinks.",
                                    "Municipal councils distribute free rooftop solar panels to households that buy reusable glass bottles.",
                                    "Commuters must pay an environmental surcharge whenever they board a city bus without a tumbler.",
                                ],
                                "Shoppers pay a small refundable deposit when buying a drink and get cash back at recycling machines.",
                                "Đoạn 2 giải thích rõ: người mua trả khoản cọc nhỏ có hoàn lại và lấy lại tiền tự động tại máy tái chế.",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U7.3] Theo các nhà quy hoạch đô thị ở đoạn 3, khi nào thói quen xanh duy trì bền vững lâu nhất?",
                                [
                                    "When the eco-friendly choice is also the easiest and most convenient daily choice",
                                    "When governments only tell citizens to drive less without improving transit",
                                    "When cities wait for global treaties before planting trees",
                                    "When commuters sacrifice all comfort to cycle on unsafe roads",
                                ],
                                "When the eco-friendly choice is also the easiest and most convenient daily choice",
                                "Câu kết bài nêu: 'green habits stick longest when the eco-friendly choice is also the easiest daily choice.'",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U7.3] Các hành lang cây xanh tại Singapore và Medellin đã giúp giảm nhiệt độ đường phố lên tới hai độ.",
                                True,
                                "Đúng — đoạn 2 nêu: 'green corridors planted along busy avenues have lowered street temperatures by up to two degrees.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u7-l4-community-cleanup-listening",
                        "title": "Bài 7.4: Luyện nghe — Cuộc họp Cộng đồng: Chiến dịch Không Nhựa Dùng Một Lần",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu cuộc họp tổ chức chiến dịch môi trường tại trường/khu phố, nắm quy định bắt buộc (mustn't), vật dụng không cần mang (don't have to) và suy luận nguyên nhân.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt rõ trong bài nghe đâu là việc tình nguyện viên PHẢI làm, CẤM làm và KHÔNG CẦN chuẩn bị.",
                                "Bắt chính xác con số, địa điểm tập trung và thay đổi kế hoạch của chiến dịch.",
                            ],
                            "introduction": "Trong các buổi phổ biến hoạt động tình nguyện, trưởng nhóm thường nhắc kỹ quy tắc an toàn và vật dụng đã được ban tổ chức chuẩn bị sẵn. Hãy nghe kỹ phần phổ biến của Mai và Quân!",
                            "listening": _b1_listening(
                                "Mai và Quân điều phối buổi họp chuẩn bị cho ngày hội 'Green Campus Sunday' dọn sạch công viên ven hồ.",
                                "Mai: Thanks for joining our planning call, everyone. We already have sixty volunteers signed up for Green Campus Sunday! Let's check a few practical rules before we post the final notice.\nQuan: Great turnout! That must be our biggest volunteer group this year. First, where are we meeting, and what should volunteers bring?\nMai: We're meeting at the South Lake entrance at 7:30 a.m. Volunteers don't have to bring gloves or trash bags because the district committee is supplying reusable cloth bags and heavy-duty gloves for everyone. However, everyone ought to bring a refillable water bottle and sunscreen.\nQuan: Should we remind people about sorting waste?\nMai: Definitely. Volunteers mustn't mix glass bottles with general waste because broken glass can injure sorting staff. Also, the forecast says it might get windy around noon, so we'll set up the water refill station under the concrete shelter instead of by the pier.\nQuan: Smart thinking. And remember, this can't be a one-day event—let's ask local cafés near the lake to join our reusable cup discount program next month too.",
                                "Mai: Cảm ơn mọi người đã tham gia cuộc gọi chuẩn bị. Chúng ta đã có sáu mươi tình nguyện viên đăng ký cho ngày hội Green Campus Sunday! Hãy kiểm tra vài quy định thực tế trước khi đăng thông báo cuối cùng nhé.\nQuân: Lượng tham gia tuyệt quá! Đó chắc hẳn là nhóm tình nguyện lớn nhất năm nay của tụi mình. Đầu tiên, chúng ta tập trung ở đâu và tình nguyện viên nên mang gì?\nMai: Chúng ta gặp nhau ở cổng Nam hồ lúc 7:30 sáng. Tình nguyện viên không cần mang găng tay hay túi rác vì ủy ban quận đang cung cấp túi vải tái sử dụng và găng tay dày cho mọi người. Tuy nhiên, ai cũng nên mang bình nước cá nhân có thể châm thêm và kem chống nắng.\nQuân: Mình có nên nhắc mọi người về việc phân loại rác không?\nMai: Chắc chắn rồi. Tình nguyện viên tuyệt đối không được trộn chai thủy tinh với rác thường vì mảnh vỡ có thể làm nhân viên phân loại bị thương. Ngoài ra, dự báo nói trưa trời có thể nổi gió nên ta sẽ đặt trạm châm nước dưới mái che bê tông thay vì sát cầu tàu.\nQuân: Tính toán hợp lý đấy. Và nhớ là chiến dịch này không thể chỉ là sự kiện một ngày — tháng sau tụi mình hãy mời các quán cà phê quanh hồ tham gia chương trình giảm giá ly tái sử dụng nữa nhé.",
                                [
                                    "Great turnout! (Số lượng người tham gia thật tuyệt vời!)",
                                    "heavy-duty gloves (găng tay bảo hộ dày)",
                                    "refillable water bottle (bình nước có thể nạp lại)",
                                    "a one-day event (sự kiện chỉ diễn ra một ngày rồi thôi)",
                                ],
                                "Lập nhanh bảng 3 cột khi nghe quy định: [Don't have to] (gloves, trash bags) — [Ought to] (refillable bottle, sunscreen) — [Mustn't] (mix glass with general waste).",
                            ),
                            "guided_practice": {
                                "title": "Phân loại quy định cho tình nguyện viên",
                                "steps": [
                                    "KHÔNG CẦN mang: găng tay, túi rác (ủy ban quận phát).",
                                    "NÊN mang: bình nước cá nhân, kem chống nắng.",
                                    "TUYỆT ĐỐI CẤM: trộn chai thủy tinh vào rác thường.",
                                    "Vị trí trạm châm nước: dưới mái che bê tông (vì dự báo trưa có thể nổi gió).",
                                ],
                                "worked_example": "Vì sao đổi chỗ đặt trạm nước? -> Because the forecast says it might get windy around noon.",
                            },
                            "independent_practice": {
                                "title": "Thông báo miệng ngắn 3 câu cho tình nguyện viên mới",
                                "task": "Dùng 'don't have to', 'ought to' và 'mustn't' để nhắc lại 3 quy định của ngày hội Green Campus Sunday.",
                                "self_check": ["Bạn đã phân biệt đúng 'don't have to' và 'mustn't' chưa?"],
                            },
                            "summary": [
                                "Trong bài nghe điều phối sự kiện, nghe kỹ 'don't have to', 'ought to', 'mustn't' và 'instead of' để không bị nhầm yêu cầu.",
                            ],
                            "knowledge_connection": {
                                "previous": "Luyện nghe trực tiếp Modals of Deduction ('must be', 'might get', 'can't be') và Obligation ('don't have to', 'mustn't', 'ought to') từ Bài 7.2.",
                                "next": "Bài 7.5 thực hành Nói đề xuất giải pháp môi trường & Viết đề xuất cộng đồng ngắn (Proposal) 140 từ.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U7.4] Tình nguyện viên KHÔNG CẦN mang theo những gì tới Green Campus Sunday?",
                                [
                                    "Gloves and trash bags",
                                    "A refillable water bottle and sunscreen",
                                    "Comfortable shoes for walking",
                                    "Reusable cups for local cafés",
                                ],
                                "Gloves and trash bags",
                                "Mai thông báo rõ: 'Volunteers don't have to bring gloves or trash bags because the district committee is supplying reusable cloth bags and heavy-duty gloves.'",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U7.4] Vì sao ban tổ chức đặt trạm châm nước dưới mái che bê tông thay vì sát cầu tàu?",
                                [
                                    "Because the weather forecast says it might get windy around noon",
                                    "Because the pier is closed for construction all month",
                                    "Because local cafés asked them to move away from the lake",
                                    "Because only sixty volunteers signed up",
                                ],
                                "Because the weather forecast says it might get windy around noon",
                                "Mai giải thích: 'the forecast says it might get windy around noon, so we'll set up the water refill station under the concrete shelter instead of by the pier.'",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U7.4] Tình nguyện viên bị cấm trộn chai thủy tinh vào rác thải sinh hoạt chung.",
                                True,
                                "Đúng — Mai nhấn mạnh: 'Volunteers mustn't mix glass bottles with general waste because broken glass can injure sorting staff.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u7-l5-sustainability-speaking-writing",
                        "title": "Bài 7.5: Nói & Viết — Đề xuất Sáng kiến Xanh cho Trường học / Văn phòng",
                        "skill_focus": "mixed",
                        "objective": "Trình bày đề xuất hành động môi trường có tính thuyết phục khi nói và viết bản đề xuất ngắn (Proposal / Suggestion Email, 130–160 từ) rõ vấn đề – giải pháp – lợi ích.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Thảo luận đề xuất giải pháp thực tế thay vì chỉ phàn nàn về vấn đề môi trường.",
                                "Viết văn bản đề xuất (short proposal) có bố cục 3 phần: Current Problem -> Practical Actions -> Expected Benefits.",
                            ],
                            "introduction": "Biết viết một bản đề xuất ngắn gửi ban giám hiệu, quản lý tòa nhà hay công ty là kỹ năng ứng dụng tuyệt vời của CEFR B1, kết hợp hoàn hảo từ vựng môi trường và động từ khuyết thiếu.",
                            "speaking": {
                                "topic": "Thảo luận: 'Trường học hoặc văn phòng của bạn nên làm 2 việc gì trước tiên để giảm rác thải nhựa?'",
                                "scenario": "Bạn cùng đồng đội đề xuất ý tưởng cho chương trình 'Green Office / Green Campus' của cơ quan/trường học.",
                                "useful_phrases": [
                                    "One obvious issue we've noticed is...",
                                    "Instead of banning everything overnight, we ought to make the green choice easy.",
                                    "Installing water refill stations might cost a little upfront, yet it will cut down on hundreds of plastic bottles every week.",
                                    "Students/Staff don't have to spend extra money if...",
                                ],
                                "prompts": [
                                    "Identify one specific waste or energy issue in your school/office.",
                                    "Propose two practical, low-cost improvements.",
                                    "Explain why people will actually stick to these habits.",
                                ],
                                "sample_dialogue": [
                                    "A: If we want our campus to cut down on single-use plastic, what should we prioritize first?",
                                    "B: Look at the bins after lunch—hundreds of disposable drink cups are thrown away every day! Installing two filtered water refill stations near the library would make an immediate difference.",
                                    "A: True, and the cafeteria could offer a 5,000 VND discount for anyone who brings a reusable cup.",
                                    "B: That's smart because students don't have to feel forced—they save money while lowering their carbon footprint.",
                                    "A: Exactly! Let's write a short proposal to the student union this week.",
                                ],
                                "pronunciation_focus": "Đọc nối mượt cụm 'cut down on' (/kʌt daʊn ɑːn/) và nhấn rõ từ đối lập 'reusable' vs. 'disposable'.",
                                "tips": "Đề xuất luôn thuyết phục hơn khi bạn chỉ ra lợi ích kép: vừa bảo vệ môi trường, vừa tiết kiệm chi phí hoặc tiện lợi hơn.",
                            },
                            "writing": {
                                "task": "Viết một bản đề xuất ngắn (130–160 từ) gửi ban quản lý trường học hoặc công ty đề xuất 2 giải pháp thực tế giúp giảm rác thải nhựa hoặc tiết kiệm điện năng.",
                                "word_count_target": "130–160 từ",
                                "structure_guide": [
                                    "Tiêu đề: Proposal: Practical Steps for a Greener [Campus / Office]",
                                    "Đoạn 1 (Vấn đề hiện tại): Nêu quan sát cụ thể (dùng số liệu ước lượng thực tế / bị động).",
                                    "Đoạn 2 (2 giải pháp khả thi): Dùng cấu trúc đề xuất rõ ràng (ought to / could / don't have to).",
                                    "Đoạn 3 (Lợi ích & Kết): Nêu kết quả lâu dài (lower carbon footprint, save costs) và mong được thảo luận thêm.",
                                ],
                                "checklist": [
                                    "Nêu rõ vấn đề thực tế + ít nhất 2 giải pháp cụ thể, khả thi?",
                                    "Dùng chính xác động từ khuyết thiếu (mustn't / don't have to / ought to / might)?",
                                    "Có từ vựng Unit 7 (single-use plastic, carbon footprint, sustainable, cut down on)?",
                                ],
                                "sample_answer": "Subject: Proposal – Two Simple Steps to Cut Down on Campus Plastic Waste\n\nDear Campus Management Team,\n\nEvery week, hundreds of single-use plastic bottles and disposable cups are thrown away around our cafeteria and study halls. Because many students simply want quick access to drinking water between classes, we believe this waste can be reduced significantly without causing any inconvenience.\n\nFirst, we ought to install two free filtered water refill stations near the library and main courtyard. Students won't have to buy bottled water every afternoon, and a small sign can remind everyone to bring a reusable bottle. Second, the cafeteria could introduce a small discount for drinks served in personal tumblers while clearly labeling recycling bins so glass and plastic aren't mixed.\n\nAlthough setting up refill stations might require a modest initial budget, it will lower our campus carbon footprint and cut waste-collection costs long term. We would welcome the chance to discuss this sustainable initiative further.\n\nKind regards,\nGreen Campus Club",
                                "sample_vi": "Tiêu đề: Đề xuất – Hai bước đơn giản giúp cắt giảm rác thải nhựa trong khuôn viên trường\n\nKính gửi Ban Quản lý Khuôn viên,\n\nMỗi tuần, hàng trăm chai nhựa dùng một lần và ly dùng một lần bị vứt bỏ quanh căn tin và các phòng tự học. Vì nhiều sinh viên chỉ đơn giản cần nước uống nhanh giữa các tiết học, chúng tôi tin rằng lượng rác này có thể được giảm đáng kể mà không gây bất tiện.\n\nThứ nhất, chúng ta nên lắp đặt hai trạm châm nước lọc miễn phí gần thư viện và sân chính. Sinh viên sẽ không cần phải mua nước đóng chai mỗi chiều, và một bảng nhỏ có thể nhắc mọi người mang bình nước tái sử dụng. Thứ hai, căn tin có thể áp dụng mức giảm giá nhỏ cho đồ uống đựng trong bình cá nhân đồng thời dán nhãn rõ các thùng phân loại để thủy tinh và nhựa không bị trộn lẫn.\n\nDù việc lắp trạm châm nước có thể cần một khoản ngân sách ban đầu khiêm tốn, nó sẽ giảm dấu chân carbon của trường và cắt giảm chi phí thu gom rác về lâu dài. Chúng tôi rất mong có cơ hội trao đổi thêm về sáng kiến bền vững này.\n\nTrân trọng,\nCâu lạc bộ Khuôn viên Xanh",
                                "common_errors": [
                                    "Chỉ viết khẩu hiệu chung chung ('Everyone must save the Earth!') mà thiếu giải pháp cụ thể.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Cấu trúc 3 phần của một Proposal ngắn chuẩn B1",
                                "steps": [
                                    "1. Problem: Quan sát thực tế ngắn gọn, không chỉ trích.",
                                    "2. Solutions: 2 hành động cụ thể, dễ làm ngay (First,... Second,...).",
                                    "3. Impact: Thừa nhận chi phí nhỏ ('Although ... might require...') rồi nhấn mạnh lợi ích dài hạn.",
                                ],
                                "worked_example": "Although it might cost a little upfront, it will lower waste long term.",
                            },
                            "independent_practice": {
                                "title": "Viết Proposal xanh 140 từ của riêng bạn",
                                "task": "Chọn nơi học hoặc nơi làm việc của bạn và viết đề xuất 2 giải pháp xanh theo 3 bước trên.",
                                "self_check": ["Bạn đã nêu lợi ích kép và dùng từ vựng Unit 7 chính xác chưa?"],
                            },
                            "summary": [
                                "Bản đề xuất chuyên nghiệp bậc B1 luôn đi từ quan sát cụ thể -> giải pháp khả thi -> thừa nhận hạn chế nhỏ & chốt lợi ích bền vững.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng kết toàn bộ Unit 7 về Môi trường & Động từ khuyết thiếu.",
                                "next": "Hoàn thành Unit 7 Assessment rồi chuyển sang Unit 8 về Sức khỏe tinh thần, Thói quen & Gerunds/Infinitives đổi nghĩa!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U7.5] Câu nào mở đầu đoạn đánh giá chi phí – lợi ích tự nhiên và thuyết phục nhất trong một bản đề xuất B1?",
                                [
                                    "Although installing water refill stations might require a modest budget, it will cut down on waste long term.",
                                    "Although installing water refill stations might require a budget, but it will cut down waste.",
                                    "Everyone mustn't buy water bottles because you must save the Earth right now!",
                                    "Installing water stations must be impossible because it might to cost money.",
                                ],
                                "Although installing water refill stations might require a modest budget, it will cut down on waste long term.",
                                "Cân bằng nhượng bộ chuẩn mực ('Although ... might require..., it will cut down on...'), không dùng thừa 'but'.",
                                "grammar_practice",
                                10,
                            ),
                            _order(
                                "[B1 U7.5] Sắp xếp thành câu đề xuất chuẩn mực với 'ought to':",
                                ["Our", "office", "ought", "to", "cut", "down", "on", "paper", "waste."],
                                "Cấu trúc 'S + ought to + V nguyên mẫu ('cut down on')'.",
                                15,
                            ),
                            _fill(
                                "[B1 U7.5] Điền 1 tính từ trái nghĩa với 'disposable' (dùng 1 lần): 'Bring a ____ cup to receive a discount at the campus café.'",
                                ["reusable"],
                                "'reusable' = có thể tái sử dụng nhiều lần.",
                                "8 chữ cái, bắt đầu bằng re...",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B1 Unit 7 Assessment] Chọn câu suy luận hiện tại ĐÚNG ngữ pháp hoàn toàn:",
                        [
                            "The park bins are spotless and every café offers tumbler discounts—this neighborhood must be very eco-conscious.",
                            "He walks to work every day and doesn't own a car, so his carbon footprint mustn't be high.",
                            "The neighborhood recycling truck might to arrive thirty minutes late today because of heavy downtown traffic.",
                            "Those neatly sorted glass bottles can be belong to the organic café right next to the community park.",
                        ],
                        "The park bins are spotless and every café offers tumbler discounts—this neighborhood must be very eco-conscious.",
                        "Suy luận khẳng định dựa trên bằng chứng rõ ràng dùng 'must be'. (Câu 2 sai vì dùng 'mustn't' thay cho 'can't').",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[B1 Unit 7 Assessment] Chọn câu phân biệt đúng 'mustn't' và 'don't have to':",
                        [
                            "Volunteers don't have to bring their own gloves, but they mustn't throw broken glass into general waste.",
                            "Volunteers mustn't bring their own gloves, and they don't have to avoid throwing broken glass.",
                            "Volunteers can't have to bring gloves, so they mustn't to worry.",
                            "Volunteers ought not bring water bottles to the cleanup.",
                        ],
                        "Volunteers don't have to bring their own gloves, but they mustn't throw broken glass into general waste.",
                        "'don't have to' = không cần mang (vì đã có sẵn); 'mustn't' = bị cấm (không được trộn thủy tinh vỡ).",
                        "grammar_practice",
                        15,
                    ),
                    _fill(
                        "[B1 Unit 7 Assessment] Điền 2 giới từ (cách nhau 1 dấu cách): 'Our community wants to cut ____ ____ single-use plastic this summer.'",
                        ["down on"],
                        "Cụm động từ cố định 'cut down on + N' = cắt giảm.",
                        "2 từ",
                        15,
                    ),
                    _tf(
                        "[B1 Unit 7 Assessment] Khi muốn suy luận 'Chắc chắn điều đó không đúng đâu', ta dùng 'That mustn't be true.'",
                        False,
                        "Sai — suy luận phủ định BẮT BUỘC dùng 'can't' ('That can't be true').",
                        15,
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 8: HEALTH, MENTAL WELL-BEING & MODERN LIFESTYLE
            # -----------------------------------------------------------------
            {
                "title": "Unit 8: Health, Mental Well-Being & Modern Lifestyle",
                "description": "Từ vựng sức khỏe tinh thần – cân bằng cuộc sống và làm chủ Gerunds/Infinitives đổi nghĩa (remember/stop/try/forget) cùng used to vs. be/get used to.",
                "lessons": [
                    {
                        "slug": "en-b1-u8-l1-wellbeing-lifestyle-vocab",
                        "title": "Bài 8.1: Sức khỏe Tinh thần, Kiệt sức (Burnout) & Cân bằng Cuộc sống",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng thành thạo từ vựng chăm sóc sức khỏe thể chất & tinh thần bậc B1 (burnout, work-life balance, recharge, sedentary, cope with stress).",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt 'tired' (mệt mỏi thông thường ở A1–A2) với 'burnout' (kiệt sức kéo dài vì áp lực công việc/học tập) và 'sedentary lifestyle' (lối sống ít vận động).",
                                "Dùng chính xác các cụm động từ quản lý căng thẳng: cope with stress, recharge one's batteries, maintain a healthy work-life balance.",
                            ],
                            "introduction": "Ở A2 bạn học cách đi khám cảm cúm; lên B1 bạn thảo luận những vấn đề sức khỏe hiện đại sâu sắc hơn nhiều: làm sao nhận biết kiệt sức (burnout), thoát khỏi lối sống ngồi nhiều (sedentary) và tái tạo năng lượng (recharge).",
                            "vocabulary": [
                                {
                                    "word": "burnout",
                                    "reading": "/ˈbɝːn.aʊt/",
                                    "pos": "noun (uncountable)",
                                    "meaning": "tình trạng kiệt sức thể chất & tinh thần do làm việc/học quá tải kéo dài",
                                    "example": "Working 60 hours a week without real breaks can quickly lead to burnout.",
                                    "example_vi": "Làm việc 60 tiếng mỗi tuần không nghỉ ngơi thực sự có thể nhanh chóng dẫn đến kiệt sức.",
                                    "collocations": ["prevent burnout", "suffer from burnout", "lead to burnout"],
                                    "context": "Danh từ viết liền 1 từ; tính từ là 'burned out / burnt out'.",
                                    "common_mistake": "Viết nhầm 'burn out' (động từ) ở vị trí danh từ ('prevent burn out' -> ✓ 'prevent burnout').",
                                },
                                {
                                    "word": "work-life balance",
                                    "reading": "/ˌwɝːk.laɪf ˈbæl.əns/",
                                    "pos": "noun phrase",
                                    "meaning": "sự cân bằng giữa công việc/học tập và cuộc sống cá nhân",
                                    "example": "Flexible hours have helped many young parents maintain a healthier work-life balance.",
                                    "example_vi": "Giờ làm việc linh hoạt đã giúp nhiều phụ huynh trẻ duy trì cân bằng công việc – cuộc sống lành mạnh hơn.",
                                    "collocations": ["maintain / achieve a good work-life balance", "poor work-life balance"],
                                    "context": "Chủ đề xuất hiện rất thường xuyên trong bài thi Nói và Viết B1–B2.",
                                    "common_mistake": "Quên mạo từ 'a' khi có tính từ đứng trước ('a healthy work-life balance').",
                                },
                                {
                                    "word": "sedentary",
                                    "reading": "/ˈsed.ən.ter.i/",
                                    "pos": "adjective",
                                    "meaning": "ít vận động, ngồi nhiều một chỗ",
                                    "example": "A sedentary lifestyle increases the risk of back pain and poor sleep quality.",
                                    "example_vi": "Lối sống ít vận động làm tăng nguy cơ đau lưng và chất lượng giấc ngủ kém.",
                                    "collocations": ["a sedentary lifestyle", "sedentary job"],
                                    "context": "Từ vựng cực kỳ đắt giá để nâng tầm bài viết sức khỏe từ A2 lên B1.",
                                    "common_mistake": "Nhầm với 'secondary' (thứ yếu / trung học).",
                                },
                                {
                                    "word": "cope with",
                                    "reading": "/koʊp wɪð/",
                                    "pos": "phrasal verb",
                                    "meaning": "đối phó, xoay xở và vượt qua (áp lực, căng thẳng, tình huống khó)",
                                    "example": "Regular jogging and journaling help me cope with exam stress calmly.",
                                    "example_vi": "Chạy bộ đều đặn và viết nhật ký giúp tôi đối phó với căng thẳng thi cử một cách bình tĩnh.",
                                    "collocations": ["cope with stress", "cope with pressure", "coping strategies"],
                                    "context": "Luôn đi kèm giới từ 'with' (KHÔNG bao giờ viết 'cope up with'!).",
                                    "common_mistake": "Lỗi cực hay gặp: ✗ 'cope up with stress' -> ✓ 'cope with stress' (KHÔNG có 'up'!).",
                                },
                                {
                                    "word": "recharge",
                                    "reading": "/ˌriːˈtʃɑːrdʒ/",
                                    "pos": "verb",
                                    "meaning": "nạp lại năng lượng, hồi phục tinh thần sau thời gian căng thẳng",
                                    "example": "Stepping away from screens on Sunday mornings helps me recharge for the new week.",
                                    "example_vi": "Rời xa màn hình vào sáng Chủ Nhật giúp tôi nạp lại năng lượng cho tuần mới.",
                                    "collocations": ["recharge your batteries", "take time to recharge"],
                                    "context": "Dùng cho cả thiết bị điện tử lẫn con người ('recharge my batteries').",
                                    "common_mistake": "Dùng 'charge myself' -> tự nhiên phải là 'recharge' hoặc 'recharge my batteries'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Sửa 3 lỗi dùng từ sức khỏe hiện đại hay gặp",
                                "steps": [
                                    "✗ cope up with stress -> ✓ cope with stress (bỏ 'up').",
                                    "✗ charge myself -> ✓ recharge / recharge my batteries.",
                                    "✗ secondary lifestyle -> ✓ sedentary lifestyle (lối sống ít vận động).",
                                ],
                                "worked_example": "Để phòng tránh kiệt sức, ta cần cách ứng phó với áp lực lành mạnh -> To prevent burnout, we need healthy ways to cope with pressure.",
                            },
                            "independent_practice": {
                                "title": "Chia sẻ cách bạn tái tạo năng lượng cuối tuần",
                                "task": "Nói 3 câu mô tả cách bạn tránh lối sống ít vận động và nạp lại năng lượng, dùng 'sedentary', 'cope with' và 'recharge'.",
                                "self_check": ["Bạn đã chắc chắn không thêm 'up' vào sau 'cope' chưa?"],
                            },
                            "summary": [
                                "burnout (kiệt sức kéo dài), work-life balance (cân bằng công việc – đời sống), sedentary (ít vận động), cope with (đối phó — không có 'up'), recharge (nạp lại năng lượng).",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp chủ đề sức khỏe thể chất A2 Unit 5 lên sức khỏe tinh thần và lối sống hiện đại B1.",
                                "next": "Bài 8.2 học 2 điểm ngữ pháp bẫy kinh điển của B1: Gerunds/Infinitives đổi nghĩa (stop/remember/try) và used to vs. be used to!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U8.1] Chọn câu sử dụng từ vựng sức khỏe tinh thần ĐÚNG chuẩn:",
                                [
                                    "Regular exercise helps office workers cope with stress and prevent burnout.",
                                    "Regular exercise helps office workers cope up with stress and prevent burn out.",
                                    "A secondary lifestyle is great for charging yourself every weekend.",
                                    "He maintains healthy work-life balance by working 70 hours without recharge.",
                                ],
                                "Regular exercise helps office workers cope with stress and prevent burnout.",
                                "'cope with' (KHÔNG có 'up') và danh từ 'burnout' viết liền 1 từ.",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U8.1] Điền 1 tính từ nghĩa là 'ngồi nhiều, ít vận động': 'Sitting at a desk for ten hours a day leads to a ____ lifestyle.'",
                                ["sedentary"],
                                "'sedentary' mô tả lối sống hoặc công việc ngồi nhiều, ít vận động thể chất.",
                                "9 chữ cái, bắt đầu bằng s",
                                10,
                            ),
                            _match(
                                "[B1 U8.1] Nối cụm từ lối sống B1 với nghĩa tiếng Việt đúng:",
                                {
                                    "prevent burnout": "phòng ngừa tình trạng kiệt sức kéo dài",
                                    "cope with pressure": "xoay xở và vượt qua áp lực",
                                    "recharge your batteries": "nghỉ ngơi để nạp lại năng lượng tinh thần",
                                    "work-life balance": "sự cân bằng giữa công việc và cuộc sống riêng",
                                },
                                "Sử dụng chuẩn 4 cụm từ này giúp bài nói & viết về sức khỏe bậc B1 sâu sắc và tự nhiên.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u8-l2-gerunds-infinitives-used-to-grammar",
                        "title": "Bài 8.2: Ngữ pháp — Stop / Remember / Try (+ V-ing vs. to V) & Phân biệt used to vs. be/get used to",
                        "skill_focus": "grammar",
                        "objective": "Phân biệt chính xác sự đổi nghĩa hoàn toàn của stop/remember/forget/try theo sau bởi V-ing vs. to V, và không bao giờ nhầm 'used to + V' với 'be/get used to + V-ing'.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt rõ cặp nghĩa đối lập: 'stop smoking' (bỏ hẳn thuốc lá) vs. 'stop to drink water' (dừng việc đang làm lại ĐỂ uống nước).",
                                "Phân biệt 'remember/forget + V-ing' (nhớ/quên ký ức đã xảy ra) vs. 'remember/forget + to V' (nhớ/quên nhiệm vụ cần phải làm); 'try + V-ing' (thử nghiệm một giải pháp) vs. 'try + to V' (cố gắng nỗ lực làm việc khó).",
                                "Phân biệt tuyệt đối 'used to + V nguyên mẫu' (thói quen quá khứ nay KHÔNG còn nữa) với 'be / get used to + V-ing / Noun' (đã / đang quen với việc gì).",
                            ],
                            "introduction": "Hai câu 'I stopped checking work emails at night' (Tôi bỏ hẳn thói quen check email đêm) và 'I stopped to check my email' (Tôi dừng đi bộ lại ĐỂ check email) có nghĩa TRÁI NGƯỢC nhau hoàn toàn chỉ nhờ V-ing hay to V! Đây là một trong những mốc phân biệt rõ nhất giữa người học A2 và B1.",
                            "grammar": [
                                {
                                    "title": "Meaning-Changing Verbs (stop / remember / forget / try) & used to vs. be/get used to",
                                    "formula": "stop/remember/forget/try + V-ing (bỏ hẳn / ký ức quá khứ / thử giải pháp)  ≠  + to V (dừng để làm / nhiệm vụ cần làm / cố gắng)  |  used to + V(bare)  ≠  be/get used to + V-ing/Noun",
                                    "explanation": "1) STOP: 'stop + V-ing' = từ bỏ một thói quen/hành động; 'stop + to V' = tạm dừng việc đang làm để làm việc khác. 2) REMEMBER / FORGET: '+ V-ing' nhìn về quá khứ (nhớ đã từng làm); '+ to V' hướng tới nhiệm vụ phải làm ('Remember to stretch!'). 3) TRY: '+ V-ing' = thử nghiệm xem có hiệu quả không ('Try drinking herbal tea'); '+ to V' = nỗ lực làm việc khó ('I tried to sleep, but it was too noisy'). 4) USED TO: 'S + used to + V(bare)' = trước kia thường làm nhưng giờ thôi; 'S + be/get used to + V-ing/N' = đã/đang quen với ('to' là giới từ -> bắt buộc V-ing!).",
                                    "affirmative": "I used to drink four cups of coffee a day, but now I'm used to drinking green tea instead.",
                                    "negative": "I didn't use to exercise in the morning, and I still haven't got used to waking up at 5:30 a.m.",
                                    "question": "Have you tried doing ten minutes of stretching before bed? / Did you remember to take a break?",
                                    "comparison": "I stopped drinking soda (bỏ hẳn nước ngọt) ≠ I stopped to buy water (dừng chân giữa đường để mua nước). | I used to jog (trước kia từng chạy, giờ không) ≠ I am used to jogging (hiện tại đã quen với việc chạy bộ).",
                                    "usage": "Kể về quá trình thay đổi thói quen sức khỏe, đưa giải pháp thử nghiệm (try + V-ing) và nhắc nhở lịch sinh hoạt.",
                                    "examples": [
                                        "Remember to turn off notifications before going to bed tonight.",
                                        "I'll never forget finishing my first 10-kilometer charity run.",
                                        "If you feel stressed, try going for a 15-minute walk without your phone.",
                                        "She wasn't used to working remotely at first, but she quickly got used to managing her own schedule.",
                                    ],
                                    "common_mistakes": [
                                        "Dùng V nguyên mẫu sau 'be/get used to': ✗ 'I am used to wake up early' -> ✓ 'I am used to waking up early'.",
                                        "Giữ chữ 'd' trong câu phủ định/hỏi của 'used to': ✗ 'I didn't used to jog' -> ✓ 'I didn't use to jog'.",
                                        "Nhầm 'stop to V' với 'stop V-ing': ✗ 'He stopped to smoke last year' (nghĩa thành dừng lại để hút!) -> ✓ 'He stopped smoking last year'.",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "Bộ mẹo nhớ nhanh 4 cặp đổi nghĩa & used to",
                                "steps": [
                                    "Bỏ hẳn thói quen -> stop + V-ing | Dừng lại ĐỂ làm -> stop + to V.",
                                    "Nhiệm vụ cần nhớ làm -> remember + to V | Ký ức đã xảy ra -> remember + V-ing.",
                                    "Thử giải pháp xem có ổn không -> try + V-ing | Cố gắng hết sức -> try + to V.",
                                    "Có 'be/get' trước 'used to' -> LUÔN đi với V-ing/Noun!",
                                ],
                                "worked_example": "Cô ấy đã quen với việc đi ngủ trước 11 giờ -> She is used to going to bed before 11 p.m.",
                            },
                            "independent_practice": {
                                "title": "So sánh thói quen xưa và nay của bạn",
                                "task": "Viết 3 câu: 1 câu 'used to + V', 1 câu 'be/get used to + V-ing', và 1 câu lời khuyên dùng 'try + V-ing'.",
                                "self_check": ["Kiểm tra xem sau 'am/is/are/get used to' đã chia V-ing chưa?"],
                            },
                            "summary": [
                                "stop V-ing (bỏ hẳn) ≠ stop to V (dừng lại để); remember to V (nhiệm vụ) ≠ remember V-ing (ký ức); try V-ing (thử cách) ≠ try to V (cố gắng).",
                                "used to + V (quá khứ đã bỏ; phủ định 'didn't use to') ≠ be/get used to + V-ing/Noun (đã/đang quen với).",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng từ Gerunds & Infinitives cơ bản (A2 Unit 8) lên nhóm động từ đổi nghĩa & used to/be used to chuẩn B1.",
                                "next": "Bài 8.3 đọc bài viết về 'Digital Detox' và thói quen ngủ ngon chứa trọn vẹn các cấu trúc này.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U8.2] Chọn câu ĐÚNG nghĩa 'Anh ấy đã bỏ hẳn việc kiểm tra email công việc sau 9 giờ tối':",
                                [
                                    "He stopped checking work emails after 9 p.m.",
                                    "He stopped to check work emails after 9 p.m.",
                                    "He is used to stop check work emails after 9 p.m.",
                                    "He didn't used to checking work emails after 9 p.m.",
                                ],
                                "He stopped checking work emails after 9 p.m.",
                                "'stop + V-ing' nghĩa là từ bỏ hẳn một hành động/thói quen; 'stop + to V' mang nghĩa ngược lại là dừng việc khác để kiểm tra email!",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "[B1 U8.2] Chọn câu phân biệt ĐÚNG 'used to' và 'be/get used to':",
                                [
                                    "I didn't use to cook at home, but now I'm completely used to preparing healthy meals.",
                                    "I didn't used to cook at home, but now I'm completely used to prepare healthy meals.",
                                    "I used to cooking at home, but now I get used to eat out.",
                                    "I am used to drank coffee every night in college.",
                                ],
                                "I didn't use to cook at home, but now I'm completely used to preparing healthy meals.",
                                "Phủ định quá khứ là 'didn't use to + V(bare)'; đã quen ở hiện tại là 'be used to + V-ing' ('preparing').",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U8.2] Chia dạng đúng của 'take' (mang nghĩa thử một giải pháp): 'If you feel burned out at 3 p.m., try ____ a ten-minute walk outside.'",
                                ["taking"],
                                "Đề xuất thử một giải pháp xem có hiệu quả không dùng 'try + V-ing' ('taking').",
                                "V-ing của take",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u8-l3-sleep-digital-detox-reading",
                        "title": "Bài 8.3: Đọc hiểu — Thử nghiệm 14 ngày 'Cai Màn Hình Buổi Tối' để Cải thiện Giấc Ngủ",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài viết trải nghiệm lối sống bậc B1 (~215 từ), phân tích thay đổi thói quen trước – sau và đánh giá bằng chứng cải thiện sức khỏe.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Theo dõi tiến trình thay đổi thói quen của tác giả (used to -> tried V-ing -> got used to V-ing).",
                                "Phân biệt khó khăn giai đoạn đầu (ngày 1–4) với kết quả cuối thử nghiệm (tuần 2).",
                            ],
                            "introduction": "Hầu hết chúng ta đều từng tự nhủ 'lướt điện thoại 5 phút rồi ngủ' — và rồi 1 tiếng trôi qua! Hãy đọc nhật ký thử nghiệm 14 ngày của Huy để xem điều gì xảy ra khi đặt điện thoại ngoài phòng ngủ.",
                            "reading": {
                                "title": "Fourteen Nights Without My Phone: What Actually Changed",
                                "text": "Until two months ago, I used to scroll through short videos and work messages in bed until nearly 1:00 a.m. Even when I felt exhausted, I couldn't stop checking my screen. Unsurprisingly, I woke up groggy, relied on three cups of iced coffee to survive the morning, and felt close to burnout by every Friday.\n\nOn a colleague's advice, I decided to try a 14-day evening 'digital detox.' The rule was simple: at 10:00 p.m., my phone stayed on a charging shelf in the living room, and I used a basic alarm clock instead. I won't pretend it was easy at first. For the first four nights, I wasn't used to lying in a quiet room without background noise, and I kept reaching for a phone that wasn't there. To cope with the restlessness, I tried reading paperback novels and doing five minutes of light stretching.\n\nBy the second week, something remarkable happened. I started falling asleep within fifteen minutes instead of an hour, and I stopped needing afternoon caffeine to stay focused. Now I've completely got used to ending my day offline. Remember to protect your final hour before sleep—it might be the easiest way to recharge your mind.",
                                "translation": "Cho đến hai tháng trước, tôi từng hay lướt video ngắn và tin nhắn công việc trên giường đến gần 1 giờ sáng. Ngay cả khi kiệt sức, tôi vẫn không thể bỏ thói quen kiểm tra màn hình. Không có gì bất ngờ, tôi thức dậy uể oải, phụ thuộc vào ba ly cà phê đá để trụ qua buổi sáng và gần như kiệt sức vào mỗi thứ Sáu.\n\nTheo lời khuyên của một đồng nghiệp, tôi quyết định thử 'cai thiết bị số buổi tối' trong 14 ngày. Quy tắc rất đơn giản: đúng 10 giờ tối, điện thoại nằm lại trên kệ sạc ở phòng khách, và tôi dùng một chiếc đồng hồ báo thức cơ bản thay thế. Tôi sẽ không giả vờ rằng ban đầu mọi thứ dễ dàng. Trong bốn đêm đầu, tôi chưa quen nằm trong căn phòng yên tĩnh không có tiếng ồn nền và cứ theo phản xạ với tay tìm điện thoại. Để đối phó với cảm giác bồn chồn, tôi thử đọc tiểu thuyết giấy và giãn cơ nhẹ năm phút.\n\nĐến tuần thứ hai, một điều đáng kinh ngạc xảy ra. Tôi bắt đầu chìm vào giấc ngủ trong vòng mười lăm phút thay vì cả tiếng đồng hồ, và không còn cần caffeine buổi chiều để giữ tập trung nữa. Giờ tôi đã hoàn toàn quen với việc kết thúc ngày dài ngoại tuyến. Hãy nhớ bảo vệ một giờ cuối trước khi ngủ — đó có thể là cách dễ nhất để nạp lại năng lượng cho tâm trí.",
                                "key_vocabulary": [
                                    {"word": "groggy", "meaning": "uể oải, lơ mơ thiếu tỉnh táo sau khi ngủ dậy"},
                                    {"word": "restlessness", "meaning": "cảm giác bồn chồn, khó yên"},
                                    {"word": "paperback novel", "meaning": "tiểu thuyết bìa mềm in giấy"},
                                    {"word": "offline", "meaning": "ngoại tuyến, không kết nối mạng"},
                                ],
                                "strategy_tips": [
                                    "So sánh trực tiếp 3 mốc: Trước thử nghiệm (1:00 a.m., 3 coffees) -> Đêm 1–4 (khó quen, bồn chồn) -> Tuần 2 (ngủ trong 15 phút, hết cần cà phê chiều).",
                                ],
                                "comprehension_questions": [
                                    "What did the writer use instead of his phone to wake up on time?",
                                    "How did the writer cope with restlessness during the first four nights?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Nhận diện chuỗi ngữ pháp Bài 8.2 trong bài đọc",
                                "steps": [
                                    "used to scroll (thói quen cũ đã bỏ)",
                                    "wasn't used to lying / got used to ending (chưa quen -> đã quen)",
                                    "tried reading / stopped needing / Remember to protect (3 cặp đổi nghĩa V-ing vs. to V!)",
                                ],
                                "worked_example": "Tác giả không che giấu khó khăn 4 đêm đầu — điều này làm bài viết chân thực và đáng tin cậy hơn.",
                            },
                            "independent_practice": {
                                "title": "Thử đề xuất 1 quy tắc 'giờ cuối trước khi ngủ' cho bản thân",
                                "task": "Viết 2 câu mô tả 1 thói quen cũ bạn muốn bỏ ('stop + V-ing') và 1 thói quen mới bạn muốn thử ('try + V-ing').",
                                "self_check": ["Bạn đã chia đúng V-ing sau cả 'stop' và 'try' chưa?"],
                            },
                            "summary": [
                                "Đọc hiểu trải nghiệm cá nhân B1 cần theo dõi sự chuyển biến qua các mốc thời gian (Until recently -> First four nights -> By the second week -> Now).",
                            ],
                            "knowledge_connection": {
                                "previous": "Ứng dụng 100% ngữ pháp Bài 8.2 và từ vựng Bài 8.1 trong bài đọc thực tế.",
                                "next": "Bài 8.4 luyện nghe cuộc trò chuyện với huấn luyện viên sức khỏe về cân bằng học tập – vận động.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U8.3] Điều gì xảy ra trong bốn đêm đầu tiên của thử nghiệm 14 ngày?",
                                [
                                    "The writer wasn't used to the quiet room and kept reaching for his phone out of habit.",
                                    "The writer immediately fell asleep in fifteen minutes on the first night.",
                                    "The writer overslept because he didn't use an alarm clock.",
                                    "The writer quit the experiment after two nights.",
                                ],
                                "The writer wasn't used to the quiet room and kept reaching for his phone out of habit.",
                                "Đoạn 2 kể rõ 4 đêm đầu tác giả chưa quen phòng yên tĩnh và liên tục theo phản xạ với tay tìm điện thoại.",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U8.3] Tác giả đã dùng cách nào để đối phó với cảm giác bồn chồn (restlessness) vào buổi tối?",
                                [
                                    "Reading paperback novels and doing five minutes of light stretching",
                                    "Drinking three cups of iced coffee after 10 p.m.",
                                    "Checking work messages on a tablet instead of a phone",
                                    "Watching short videos with the sound turned off",
                                ],
                                "Reading paperback novels and doing five minutes of light stretching",
                                "Đoạn 2 nêu rõ: 'To cope with the restlessness, I tried reading paperback novels and doing five minutes of light stretching.'",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U8.3] Đến tuần thứ hai, tác giả không còn cần caffeine buổi chiều để giữ sự tập trung nữa.",
                                True,
                                "Đúng — đoạn 3 nêu: 'I stopped needing afternoon caffeine to stay focused.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u8-l4-wellness-coaching-listening",
                        "title": "Bài 8.4: Luyện nghe — Tư vấn Sức khỏe & Cân bằng Lịch học – Làm việc",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu buổi trao đổi giữa nhân viên văn phòng và huấn luyện viên lối sống, xác định nguyên nhân kiệt sức và 2 thay đổi thực tế được chọn.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Nghe hiểu hội thoại phân tích thói quen sống (sedentary job, skipping breaks, unrealistic fitness goals).",
                                "Phân biệt mục tiêu quá tham vọng (bị bác bỏ) với kế hoạch nhỏ bền vững (được chốt áp dụng).",
                            ],
                            "introduction": "Rất nhiều người đặt mục tiêu tập thể dục quá gắt rồi bỏ cuộc sau 1 tuần. Hãy nghe lời khuyên thực tế từ huấn luyện viên sức khỏe Nina dành cho Đức nhé!",
                            "listening": _b1_listening(
                                "Đức — nhân viên lập trình làm việc từ xa — trao đổi với huấn luyện viên lối sống Nina về tình trạng mệt mỏi và đau vai gáy.",
                                "Nina: Hi Duc! Tell me a bit about your current weekday routine.\nDuc: Well, since I started working remotely last year, my job has become super sedentary. I used to walk to the bus stop and eat lunch outside with colleagues, but now I often sit at my laptop for five hours straight without noticing.\nNina: No wonder your shoulders feel stiff and your energy crashes in the afternoon! Have you tried building short breaks into your calendar?\nDuc: Last month I tried to run ten kilometers every morning before work, but I couldn't keep up—I felt even more exhausted and quit after four days.\nNina: That's a classic mistake! When you aren't used to intense workouts, jumping straight into ten kilometers leads straight to burnout. Instead, remember to take a five-minute movement break every hour, and try walking briskly for twenty minutes right after lunch.\nDuc: Twenty minutes after lunch sounds way more realistic! And I should probably stop answering work messages during dinner so I actually recharge in the evening.\nNina: Exactly. Start small, stay consistent, and in three weeks you'll be completely used to your new routine.",
                                "Nina: Chào Đức! Kể mình nghe một chút về lịch sinh hoạt các ngày trong tuần hiện tại của bạn nhé.\nĐức: À, kể từ khi mình bắt đầu làm việc từ xa năm ngoái, công việc trở nên cực kỳ ít vận động. Trước kia mình thường đi bộ ra trạm xe buýt và ăn trưa ngoài cùng đồng nghiệp, nhưng giờ mình hay ngồi lì trước laptop năm tiếng liền không để ý.\nNina: Thảo nào vai bạn bị cứng và năng lượng tụt dốc vào buổi chiều! Bạn đã thử xếp các khoảng nghỉ ngắn vào lịch chưa?\nĐức: Tháng trước mình cố gắng chạy mười cây số mỗi sáng trước giờ làm, nhưng không theo nổi — mình thấy còn kiệt sức hơn và bỏ cuộc sau bốn ngày.\nNina: Đó là sai lầm kinh điển đấy! Khi bạn chưa quen với bài tập cường độ cao, nhảy thẳng vào mười cây số sẽ dẫn thẳng tới kiệt sức. Thay vào đó, hãy nhớ nghỉ vận động năm phút mỗi giờ, và thử đi bộ nhanh hai mươi phút ngay sau bữa trưa.\nĐức: Hai mươi phút sau bữa trưa nghe thực tế hơn nhiều! Và mình có lẽ cũng nên bỏ thói quen trả lời tin nhắn công việc trong bữa tối để thực sự nạp lại năng lượng buổi tối.\nNina: Chuẩn xác. Bắt đầu nhỏ, giữ đều đặn, và sau ba tuần bạn sẽ hoàn toàn quen với nhịp sinh hoạt mới.",
                                [
                                    "five hours straight (năm tiếng liên tục không nghỉ)",
                                    "energy crashes (năng lượng tụt dốc mạnh)",
                                    "walk briskly (đi bộ nhanh)",
                                    "start small, stay consistent (bắt đầu nhỏ, giữ đều đặn)",
                                ],
                                "Chú ý sự tương phản ngữ pháp 'tried to run 10 km' (cố làm việc quá sức và thất bại) vs. 'try walking briskly for 20 minutes' (thử giải pháp nhỏ khả thi).",
                            ),
                            "guided_practice": {
                                "title": "So sánh kế hoạch thất bại vs. kế hoạch khả thi của Đức",
                                "steps": [
                                    "Thất bại tháng trước: cố chạy 10 km mỗi sáng -> kiệt sức, bỏ sau 4 ngày.",
                                    "Kế hoạch mới: nghỉ vận động 5 phút mỗi giờ + đi bộ nhanh 20 phút sau bữa trưa + ngừng trả lời tin nhắn công việc trong bữa tối.",
                                ],
                                "worked_example": "Vì sao công việc Đức trở nên ít vận động hơn từ năm ngoái? -> Because he started working remotely and stopped walking to the bus stop.",
                            },
                            "independent_practice": {
                                "title": "Áp dụng nguyên tắc 'Start small' vào lịch của bạn",
                                "task": "Nói 2 câu về một thay đổi sức khỏe nhỏ bạn có thể duy trì mỗi ngày trong 3 tuần tới.",
                                "self_check": ["Bạn đã dùng tự nhiên cụm 'sedentary', 'try + V-ing' hoặc 'stop + V-ing' chưa?"],
                            },
                            "summary": [
                                "Nghe tư vấn lối sống chú ý phân biệt thử nghiệm cũ thất bại ('tried to...') với khuyến nghị khả thi mới ('try + V-ing', 'remember to...').",
                            ],
                            "knowledge_connection": {
                                "previous": "Nghe trực tiếp đầy đủ cặp đối lập Bài 8.2 (used to walk, tried to run, try walking, stop answering, aren't used to, be used to).",
                                "next": "Bài 8.5 luyện Nói thảo luận cân bằng cuộc sống & Viết bài chia sẻ thói quen sống khỏe 140 từ.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U8.4] Vì sao mục tiêu chạy bộ tháng trước của Đức thất bại chỉ sau bốn ngày?",
                                [
                                    "He tried to run ten kilometers every morning when he wasn't used to intense workouts.",
                                    "His doctor told him not to exercise outdoors in the morning.",
                                    "He didn't have time because he still commuted by bus every day.",
                                    "He walked briskly for twenty minutes after lunch instead.",
                                ],
                                "He tried to run ten kilometers every morning when he wasn't used to intense workouts.",
                                "Nina giải thích: 'When you aren't used to intense workouts, jumping straight into ten kilometers leads straight to burnout.'",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U8.4] Ngoài việc nghỉ 5 phút mỗi giờ, Nina khuyên Đức thử hoạt động vận động nào?",
                                [
                                    "Walking briskly for twenty minutes right after lunch",
                                    "Running ten kilometers every weekend",
                                    "Working five hours straight in the morning",
                                    "Going to a gym at midnight",
                                ],
                                "Walking briskly for twenty minutes right after lunch",
                                "Nina gợi ý: 'try walking briskly for twenty minutes right after lunch.'",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U8.4] Đức quyết định ngừng trả lời tin nhắn công việc trong bữa tối để nạp lại năng lượng buổi tối.",
                                True,
                                "Đúng — Đức nói: 'I should probably stop answering work messages during dinner so I actually recharge in the evening.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u8-l5-lifestyle-balance-speaking-writing",
                        "title": "Bài 8.5: Nói & Viết — Chia sẻ Thay đổi Thói quen & Viết Bài Blog Sống Cân Bằng",
                        "skill_focus": "mixed",
                        "objective": "Kể mạch lạc quá trình thay đổi một thói quen sức khỏe (trước kia vs. hiện tại) và viết bài blog chia sẻ kinh nghiệm lối sống (130–160 từ).",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "So sánh sinh động 'Before vs. Now' bằng cặp cấu trúc 'used to + V' và 'have got used to + V-ing'.",
                                "Viết bài blog lối sống gần gũi nhưng chuẩn ngữ pháp, lồng ghép lời khuyên thực tế dùng 'try + V-ing' và 'remember to + V'.",
                            ],
                            "introduction": "Bài blog chia sẻ câu chuyện thay đổi thói quen cá nhân (Lifestyle Article) vừa tự nhiên, vừa là cơ hội hoàn hảo để phô diễn toàn bộ ngữ pháp sắc bén của Unit 8!",
                            "speaking": {
                                "topic": "Chia sẻ một thói quen sức khỏe hoặc học tập bạn đã thay đổi thành công",
                                "scenario": "Bạn trò chuyện trong câu lạc bộ tiếng Anh về cách duy trì cân bằng giữa công việc/học tập và nghỉ ngơi.",
                                "useful_phrases": [
                                    "A year ago, I used to...",
                                    "At first, I wasn't used to..., so I struggled a bit.",
                                    "What really helped me cope with stress was trying...",
                                    "Once I stopped + V-ing, I noticed a huge boost in energy.",
                                    "If you feel close to burnout, try + V-ing for just two weeks!",
                                ],
                                "prompts": [
                                    "Describe one unhealthy habit you used to have.",
                                    "Explain what small change you tried and how you got used to it.",
                                    "Give one practical tip to your listener.",
                                ],
                                "sample_dialogue": [
                                    "A: You always seem so energetic in morning classes! What's your secret?",
                                    "B: Honestly, I didn't use to be a morning person at all. I used to stay up past midnight checking social media and skip breakfast.",
                                    "A: How did you change that?",
                                    "B: I stopped bringing my phone into the bedroom and tried going for a short 15-minute walk after breakfast. At first I wasn't used to waking up at 6:30, but after two weeks it felt natural.",
                                    "A: That sounds doable! Maybe I should try leaving my phone outside my bedroom too.",
                                ],
                                "pronunciation_focus": "Phân biệt đọc mượt 'used to' (/ˈjuːst tə/ — âm /s/, không phải /z/) trong cả 'I used to stay up' và 'I'm used to waking up'.",
                                "tips": "Kết hợp ít nhất 1 chi tiết trước kia ('didn't use to...') và 1 chi tiết kết quả hiện tại ('now I'm used to...').",
                            },
                            "writing": {
                                "task": "Viết một bài blog ngắn (130–160 từ) chia sẻ cách bạn hoặc một sinh viên/nhân viên trẻ cải thiện cân bằng cuộc sống và tránh kiệt sức, sử dụng ít nhất 1 câu 'used to', 1 câu 'be/get used to + V-ing' và 1 cặp 'stop/try/remember'.",
                                "word_count_target": "130–160 từ",
                                "structure_guide": [
                                    "Tiêu đề thân thiện, rõ giá trị thực tiễn.",
                                    "Đoạn 1 (Thói quen cũ): Kể tình trạng mệt mỏi trước kia (used to + V, sedentary / burnout).",
                                    "Đoạn 2 (Thay đổi nhỏ): Hành động cụ thể đã áp dụng (stopped + V-ing, tried + V-ing, got used to + V-ing).",
                                    "Đoạn 3 (Kết quả & Lời khuyên): Nêu cải thiện hiện tại + 1 lời nhắc 'Remember to...'.",
                                ],
                                "checklist": [
                                    "Dùng chính xác 'used to + V(bare)' và 'be/get used to + V-ing'?",
                                    "Dùng đúng nghĩa cặp 'stop / try / remember'?",
                                    "Có từ vựng Unit 8 (burnout, work-life balance, sedentary, cope with, recharge)?",
                                ],
                                "sample_answer": "Small Shifts That Restored My Work-Life Balance\n\nLast year, I used to spend ten hours a day sitting in front of my laptop without taking real breaks. Because my routine was completely sedentary, I suffered from neck pain and felt close to burnout every weekend. I even tried to fix everything overnight by signing up for intense 6:00 a.m. workouts, which only left me more exhausted.\n\nEventually, I realized small changes work much better. First, I stopped checking work emails during dinner so my mind could genuinely recharge. Second, I tried taking a brisk twenty-minute walk every afternoon to cope with stress. At first, I wasn't used to stepping away from my desk mid-day, yet within three weeks I got used to protecting that short break.\n\nToday, I sleep better and finish tasks faster. Remember to start small—sustainable habits always beat extreme resolutions.",
                                "sample_vi": "Những thay đổi nhỏ giúp tôi lấy lại cân bằng công việc – cuộc sống\n\nNăm ngoái, tôi từng dành mười tiếng mỗi ngày ngồi trước laptop mà không có khoảng nghỉ thực sự. Vì lịch sinh hoạt hoàn toàn ít vận động, tôi bị đau cổ và cảm thấy gần như kiệt sức mỗi cuối tuần. Tôi thậm chí đã cố gắng sửa mọi thứ chỉ sau một đêm bằng cách đăng ký tập cường độ cao lúc 6 giờ sáng, điều đó chỉ khiến tôi mệt lả hơn.\n\nCuối cùng, tôi nhận ra những thay đổi nhỏ hiệu quả hơn nhiều. Thứ nhất, tôi bỏ thói quen kiểm tra email công việc trong bữa tối để tâm trí thực sự nạp lại năng lượng. Thứ hai, tôi thử đi bộ nhanh hai mươi phút mỗi chiều để đối phó với căng thẳng. Lúc đầu tôi chưa quen rời bàn làm việc giữa ngày, nhưng trong vòng ba tuần tôi đã quen với việc bảo vệ khoảng nghỉ ngắn đó.\n\nHôm nay, tôi ngủ ngon hơn và hoàn thành công việc nhanh hơn. Hãy nhớ bắt đầu từ điều nhỏ — thói quen bền vững luôn thắng những quyết tâm cực đoan.",
                                "common_errors": [
                                    "Viết 'got used to protect' thay vì 'got used to protecting' (sau 'be/get used to' phải là V-ing!).",
                                ],
                            },
                            "guided_practice": {
                                "title": "Soi lỗi kinh điển trong bài viết về thói quen",
                                "steps": [
                                    "Kiểm tra mọi chữ 'used to': có 'am/is/are/was/were/get/got' đứng trước -> BẮT BUỘC V-ing!",
                                    "Không có 'be/get' đứng trước -> V nguyên mẫu (và phủ định viết 'didn't use to', bỏ chữ 'd').",
                                ],
                                "worked_example": "I got used to walking every afternoon (✓) vs. I used to walk every afternoon (✓).",
                            },
                            "independent_practice": {
                                "title": "Viết bài blog sống cân bằng 140 từ của bạn",
                                "task": "Viết đủ 3 đoạn theo structure_guide và đối chiếu checklist.",
                                "self_check": ["Độ dài 130–160 từ và sạch lỗi 'cope up with' hay 'be used to + V nguyên mẫu' chưa?"],
                            },
                            "summary": [
                                "Khung Before (used to) -> Small shift (stopped/tried + V-ing) -> Adapted now (got used to + V-ing) -> Tip (Remember to...) tạo nên bài viết lối sống chuẩn CEFR B1 xuất sắc.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng kết toàn bộ Unit 8 và Chương 4 (Môi trường & Sức khỏe).",
                                "next": "Hoàn thành Unit 8 & Chương 4 Assessment rồi bước vào Chương 5 — chương cuối của English B1 (Tranh luận Quan điểm, Điều kiện loại 1–2 & Tổng kết CEFR B1)!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U8.5] Chọn câu ĐÚNG ngữ pháp và tự nhiên nhất cho bài blog lối sống:",
                                [
                                    "I wasn't used to disconnecting at 10 p.m., but once I stopped scrolling in bed, my sleep improved dramatically.",
                                    "I wasn't used to disconnect at 10 p.m., but once I stopped to scroll in bed, my sleep improved.",
                                    "I didn't used to cope up with stress well until I tried to going for walks.",
                                    "Remember turning off your phone tonight so you can charge yourself.",
                                ],
                                "I wasn't used to disconnecting at 10 p.m., but once I stopped scrolling in bed, my sleep improved dramatically.",
                                "'wasn't used to + V-ing' (disconnecting) và 'stopped + V-ing' (scrolling — bỏ hẳn thói quen).",
                                "grammar_practice",
                                10,
                            ),
                            _order(
                                "[B1 U8.5] Sắp xếp thành câu lời khuyên sống cân bằng chuẩn ngữ pháp:",
                                ["Remember", "to", "take", "short", "breaks", "to", "prevent", "burnout."],
                                "Nhắc nhở nhiệm vụ cần làm dùng 'Remember + to V' ('Remember to take...').",
                                15,
                            ),
                            _fill(
                                "[B1 U8.5] Điền dạng đúng của 'wake': 'After three weeks, Duc finally got used to ____ up early for a brisk walk.'",
                                ["waking"],
                                "Sau 'get/got used to' luôn dùng V-ing ('waking').",
                                "V-ing của wake",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B1 Unit 8 Assessment] Chọn cặp nghĩa CHÍNH XÁC giữa hai câu: (A) 'I remembered locking the door.' vs. (B) 'I remembered to lock the door.'",
                        [
                            "(A) Tôi nhớ lại ký ức mình đã khóa cửa rồi; (B) Tôi nhớ nhiệm vụ cần khóa cửa nên đã khóa.",
                            "(A) Tôi quên khóa cửa; (B) Tôi nhớ lại ký ức đã khóa cửa.",
                            "Cả hai câu (A) và (B) có nghĩa giống hệt nhau hoàn toàn.",
                            "(A) Tôi đã bỏ thói quen khóa cửa; (B) Tôi cố gắng khóa cửa nhưng không được.",
                        ],
                        "(A) Tôi nhớ lại ký ức mình đã khóa cửa rồi; (B) Tôi nhớ nhiệm vụ cần khóa cửa nên đã khóa.",
                        "'remember + V-ing' = nhớ lại sự việc đã xảy ra; 'remember + to V' = nhớ nhiệm vụ phải làm.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[B1 Unit 8 Assessment] Chọn câu ĐÚNG ngữ pháp hoàn toàn:",
                        [
                            "She didn't use to enjoy running, yet now she is completely used to jogging five kilometers.",
                            "She didn't used to enjoy running, yet now she is completely used to jog five kilometers.",
                            "She used to coping up with burnout by sleeping less.",
                            "If you can't sleep, try to drinking warm chamomile tea.",
                        ],
                        "She didn't use to enjoy running, yet now she is completely used to jogging five kilometers.",
                        "'didn't use to + V(bare)' và 'is used to + V-ing' ('jogging') đều hoàn toàn chính xác.",
                        "grammar_practice",
                        15,
                    ),
                    _fill(
                        "[B1 Unit 8 Assessment] Điền 1 giới từ duy nhất (KHÔNG thêm từ thừa): 'Healthy daily routines help students cope ____ exam pressure.'",
                        ["with"],
                        "Cụm đúng luôn là 'cope with' (KHÔNG viết 'cope up with').",
                        "4 chữ cái",
                        15,
                    ),
                    _tf(
                        "[B1 Unit 8 Assessment] Câu 'On the way home, Minh stopped buying a bottle of water' có nghĩa là 'Trên đường về, Minh dừng chân lại để mua một chai nước'.",
                        False,
                        "Sai — 'stopped buying' nghĩa là Minh BỎ HẲN việc mua nước đóng chai; muốn nói dừng lại ĐỂ mua phải viết 'stopped to buy'.",
                        15,
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[B1 Chương 4] Chọn câu ĐÚNG ngữ pháp hoàn toàn kết hợp suy luận và thói quen:",
                [
                    "He cycles to work every day and stopped driving years ago, so his carbon footprint can't be very large.",
                    "He cycles to work every day and stopped to drive years ago, so his carbon footprint mustn't be large.",
                    "She is used to cycle in the protected bike lane, though she mustn't to wear a vest.",
                    "Students don't have to litter in the courtyard if they want a sustainable campus.",
                ],
                "He cycles to work every day and stopped driving years ago, so his carbon footprint can't be very large.",
                "'stopped driving' (bỏ hẳn lái xe) và suy luận phủ định 'can't be' hoàn toàn chuẩn xác.",
                "grammar_practice",
                15,
            ),
            _mcq(
                "[B1 Chương 4] Chọn cặp từ hoàn chỉnh: 'To prevent ____, office workers should ____ stress with regular short walks.'",
                ["burnout / cope with", "sedentary / cut down", "recharge / cope up with", "footprint / fall for"],
                "burnout / cope with",
                "'prevent burnout' (ngừa kiệt sức) và 'cope with stress' (đối phó căng thẳng).",
                "vocabulary_practice",
                15,
            ),
            _fill(
                "[B1 Chương 4] Điền 1 từ: 'I'm finally getting used to ____ (drink) herbal tea instead of sugary soda.'",
                ["drinking"],
                "Sau 'get used to' bắt buộc dùng V-ing ('drinking').",
                "V-ing của drink",
                15,
            ),
            _order(
                "[B1 Chương 4] Sắp xếp thành câu quy định môi trường rõ ràng:",
                ["Volunteers", "mustn't", "mix", "broken", "glass", "with", "general", "waste."],
                "Cấu trúc cấm đoán nghiêm ngặt: 'S + mustn't + V nguyên mẫu'.",
                15,
            ),
        ],
    },
]
