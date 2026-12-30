"""English B2 Master Curriculum — Part 2 (Modules 3-4, Units 5-8, 20 full lessons).

Covers:
- Module 3: Globalization & Environmental Sustainability
  - Unit 5: Globalization, Cultural Identity & Mixed Conditionals (preserves `en-b2-l01-mixed-conditionals`)
  - Unit 6: Climate Policy, Circular Economy & Participle Clauses
- Module 4: Media Literacy & Lifelong Learning
  - Unit 7: Media Literacy, Evidence Evaluation & Impersonal Reporting Passive (preserves `en-b2-l03-reporting-passive-structures`)
  - Unit 8: Higher Education, Lifelong Learning, Cleft Sentences & Inversion
"""

from __future__ import annotations

from app.services.curriculum_packs.part19_en_master.en_a1_part1 import (
    _fill,
    _match,
    _mcq,
    _order,
    _tf,
)
from app.services.curriculum_packs.part20_en_b1_b2.en_b2_part1 import _b2_listening

EN_B2_MODULES_3_4: list[dict] = [
    # =========================================================================
    # MODULE 3: GLOBALIZATION & ENVIRONMENTAL SUSTAINABILITY (UNITS 5–6)
    # =========================================================================
    {
        "title": "Chương 3: Toàn cầu hóa – Bản sắc Văn hóa & Kinh tế Tuần hoàn",
        "description": "Phân tích tác động qua lại giữa quá khứ và hiện tại bằng Third & Mixed Conditionals (và đảo ngữ 'Had we...') cùng kỹ thuật rút gọn câu học thuật bằng Mệnh đề Phân từ (Participle Clauses) trong chủ đề toàn cầu hóa và phát triển bền vững.",
        "objectives": [
            "Phân biệt và vận dụng nhuần nhuyễn Third Conditional (quá khứ → quá khứ) với Mixed Conditionals (quá khứ → hiện tại; hiện tại → quá khứ) và đảo ngữ điều kiện trang trọng ('Had we invested...').",
            "Rút gọn mệnh đề quan hệ và mệnh đề trạng ngữ bằng Present/Past/Perfect Participle Clauses ('Faced with...', 'Having analyzed...', 'Products designed to...') mà không mắc lỗi chủ ngữ treo (dangling participle).",
            "Đọc hiểu, nghe hiểu và viết lập luận phân tích sắc bén về chuỗi cung ứng toàn cầu, bảo tồn bản sắc và kinh tế tuần hoàn bậc CEFR B2.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 5: GLOBALIZATION, CULTURAL IDENTITY & ECONOMIC INTERDEPENDENCE
            # -----------------------------------------------------------------
            {
                "title": "Unit 5: Globalization, Cultural Identity & Economic Interdependence",
                "description": "Từ vựng toàn cầu hóa – chuỗi cung ứng – bảo tồn di sản và làm chủ Third & Mixed Conditionals cùng đảo ngữ điều kiện trang trọng.",
                "lessons": [
                    {
                        "slug": "en-b2-u5-l1-globalization-culture-vocab",
                        "title": "Bài 5.1: Toàn cầu hóa, Bản sắc Văn hóa & Chuỗi cung ứng Liên kết",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 5 thuật ngữ toàn cầu hóa bậc B2 (interdependence, cultural homogenization, supply chain, preserve heritage, indigenous / local identity).",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Diễn đạt cả lợi ích kinh tế (interdependence, global supply chains, cross-border exchange) lẫn thách thức văn hóa (cultural homogenization, erosion of local languages).",
                                "Sử dụng động từ học thuật chuẩn xác: preserve cultural heritage, thrive, diversify, withstand disruptions.",
                            ],
                            "introduction": "Toàn cầu hóa vừa mở ra thương mại, tri thức xuyên biên giới, vừa đặt ra câu hỏi lớn về giữ gìn bản sắc bản địa. Bộ từ vựng này giúp bạn vượt qua cách nói sơ cấp ('countries connect together') để phân tích sâu sắc ở bậc B2.",
                            "vocabulary": [
                                {
                                    "word": "interdependence",
                                    "reading": "/ˌɪn.tɚ.dɪˈpen.dəns/",
                                    "pos": "noun (uncountable)",
                                    "meaning": "sự phụ thuộc lẫn nhau (kinh tế, thương mại, công nghệ giữa các quốc gia)",
                                    "example": "Global economic interdependence means a port closure in one region can delay deliveries worldwide.",
                                    "example_vi": "Sự phụ thuộc lẫn nhau về kinh tế toàn cầu nghĩa là đóng cửa một cảng ở khu vực này có thể làm chậm giao hàng khắp thế giới.",
                                    "collocations": ["economic interdependence", "interdependent markets"],
                                    "context": "Tính từ là 'interdependent' (phụ thuộc qua lại hai chiều — khác với 'dependent' chỉ một chiều).",
                                    "common_mistake": "Nhầm 'interdependence' (phụ thuộc lẫn nhau) với 'independence' (độc lập)!",
                                    "confusable_with": "independence (/ˌɪn.dɪˈpen.dəns/ — sự độc lập)",
                                },
                                {
                                    "word": "cultural homogenization",
                                    "reading": "/ˈkʌl.tʃɚ.əl həˌmɑː.dʒə.nəˈzeɪ.ʃən/",
                                    "pos": "noun phrase (uncountable)",
                                    "meaning": "sự đồng nhất hóa văn hóa (các nền văn hóa địa phương dần giống nhau, mất bản sắc riêng)",
                                    "example": "Critics worry that identical chain stores in every capital accelerate cultural homogenization.",
                                    "example_vi": "Giới phê bình lo ngại rằng các chuỗi cửa hàng giống hệt nhau ở mọi thủ đô làm tăng tốc sự đồng nhất hóa văn hóa.",
                                    "collocations": ["resist cultural homogenization", "preserve cultural diversity"],
                                    "context": "Thuật ngữ cực kỳ đắt giá cho bài luận B2 chủ đề toàn cầu hóa và văn hóa.",
                                    "common_mistake": "Nhầm với 'cultural diversity' (sự đa dạng văn hóa — nghĩa trái ngược).",
                                },
                                {
                                    "word": "supply chain",
                                    "reading": "/səˈplaɪ tʃeɪn/",
                                    "pos": "noun phrase",
                                    "meaning": "chuỗi cung ứng (mạng lưới từ nguyên liệu, sản xuất đến vận chuyển tới người tiêu dùng)",
                                    "example": "Manufacturers are diversifying their supply chains to withstand global shipping disruptions.",
                                    "example_vi": "Các nhà sản xuất đang đa dạng hóa chuỗi cung ứng để chống chịu trước những gián đoạn vận tải toàn cầu.",
                                    "collocations": ["supply chain disruption", "diversify supply chains", "resilient supply chain"],
                                    "context": "Cụm từ phổ biến trong báo chí kinh tế quốc tế.",
                                    "common_mistake": "Quên động từ đi kèm chuẩn 'diversify / disrupt / strengthen a supply chain'.",
                                },
                                {
                                    "word": "preserve heritage",
                                    "reading": "/prɪˈzɝːv ˈher.ɪ.tɪdʒ/",
                                    "pos": "verb phrase",
                                    "meaning": "bảo tồn di sản (văn hóa, ngôn ngữ, kiến trúc, nghề thủ công)",
                                    "example": "Digital archives help younger generations preserve linguistic and musical heritage.",
                                    "example_vi": "Kho lưu trữ số giúp thế hệ trẻ bảo tồn di sản ngôn ngữ và âm nhạc.",
                                    "collocations": ["preserve cultural heritage", "intangible heritage", "heritage craft"],
                                    "context": "'heritage' là danh từ KHÔNG đếm được (không dùng 'heritages').",
                                    "common_mistake": "Viết 'many cultural heritages' -> ✓ 'rich cultural heritage' hoặc 'heritage sites / traditions'.",
                                },
                                {
                                    "word": "withstand / resilient",
                                    "reading": "/wɪðˈstænd/ — /rɪˈzɪl.jənt/",
                                    "pos": "verb / adjective",
                                    "meaning": "chống chịu vững vàng trước (cú sốc, khủng hoảng) / có sức bật, kiên cường",
                                    "example": "Local artisans proved resilient by selling heritage crafts directly to international buyers online.",
                                    "example_vi": "Các nghệ nhân địa phương tỏ ra giàu sức bật khi bán trực tiếp sản phẩm thủ công di sản tới khách quốc tế qua mạng.",
                                    "collocations": ["withstand economic shocks", "resilient local economy", "build resilience"],
                                    "context": "Ngoại động từ 'withstand' đi trực tiếp với tân ngữ (KHÔNG thêm 'against' hay 'to').",
                                    "common_mistake": "Thêm giới từ thừa 'withstand against shocks' -> ✓ 'withstand shocks'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Chú ý 3 bẫy từ vựng kinh tế – văn hóa B2",
                                "steps": [
                                    "interdependence (phụ thuộc lẫn nhau) ≠ independence (độc lập).",
                                    "heritage không đếm được ('preserve cultural heritage', không 'heritages').",
                                    "withstand + N trực tiếp ('withstand disruptions', không có 'against').",
                                ],
                                "worked_example": "Đa dạng hóa chuỗi cung ứng giúp nền kinh tế chống chịu cú sốc tốt hơn -> Diversifying supply chains helps economies withstand shocks better.",
                            },
                            "independent_practice": {
                                "title": "Viết 2 câu phân tích 2 mặt của Toàn cầu hóa",
                                "task": "Nêu 1 lợi ích (global supply chains / resilience) và 1 thách thức (cultural homogenization / preserve heritage).",
                                "self_check": ["Bạn đã phân biệt đúng 'interdependence' với 'independence' và dùng 'heritage' không số nhiều chưa?"],
                            },
                            "summary": [
                                "interdependence (phụ thuộc lẫn nhau), cultural homogenization (đồng nhất hóa văn hóa), supply chain (chuỗi cung ứng), preserve heritage (bảo tồn di sản), withstand/resilient (chống chịu/giàu sức bật).",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng chủ đề trải nghiệm văn hóa (B1 Unit 5) sang phân tích kinh tế – văn hóa vĩ mô bậc B2.",
                                "next": "Bài 5.2 làm chủ Third & Mixed Conditionals để phân tích tác động của các quyết định quá khứ đến hiện tại.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U5.1] Chọn câu sử dụng từ vựng toàn cầu hóa ĐÚNG hoàn toàn:",
                                [
                                    "Digital platforms help artisans preserve cultural heritage and withstand economic shocks.",
                                    "Digital platforms help artisans preserve cultural heritages and withstand against shocks.",
                                    "Economic independence means countries rely closely on each other's supply chains.",
                                    "Cultural homogenization increases the number of unique local crafts.",
                                ],
                                "Digital platforms help artisans preserve cultural heritage and withstand economic shocks.",
                                "'heritage' không đếm được và 'withstand' không kèm giới từ 'against'.",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "[B2 U5.1] Điền 1 danh từ nghĩa là 'sự phụ thuộc lẫn nhau' (cẩn thận không nhầm với independence): 'Modern trade has created deep economic ____ among Asian and European markets.'",
                                ["interdependence"],
                                "'interdependence' = sự phụ thuộc qua lại lẫn nhau.",
                                "15 chữ cái, bắt đầu bằng inter...",
                                10,
                            ),
                            _match(
                                "[B2 U5.1] Nối thuật ngữ toàn cầu hóa với định nghĩa chuẩn:",
                                {
                                    "cultural homogenization": "xu hướng các nền văn hóa địa phương mất dần nét riêng",
                                    "supply chain disruption": "sự gián đoạn chuỗi sản xuất và vận chuyển",
                                    "preserve heritage": "bảo tồn di sản văn hóa, ngôn ngữ và nghề truyền thống",
                                    "resilient": "có sức bật, phục hồi vững vàng trước biến động",
                                },
                                "Sử dụng 4 thuật ngữ này giúp bài phân tích toàn cầu hóa đạt chuẩn học thuật B2.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-l01-mixed-conditionals",
                        "title": "Bài 5.2: Ngữ pháp — Câu Điều kiện loại 3 & Điều kiện Hỗn hợp (Third & Mixed Conditionals + Đảo ngữ 'Had...')",
                        "skill_focus": "grammar",
                        "objective": "Phân biệt chuẩn xác Third Conditional (quá khứ → quá khứ) với 2 dạng Mixed Conditionals (quá khứ → hiện tại & hiện tại → quá khứ) cùng đảo ngữ trang trọng 'Had + S + V3'.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Chia chuẩn Third Conditional ('If + had + V3, S + would/could/might have + V3') để phân tích kết quả giả định trong quá khứ.",
                                "Làm chủ Mixed Conditional loại 1 (nguyên nhân quá khứ -> hậu quả HIỆN TẠI: 'If + had + V3, S + would + V(bare) now') và loại 2 (tính chất HIỆN TẠI -> hành động quá khứ: 'If + Past Simple, S + would have + V3').",
                                "Sử dụng đảo ngữ điều kiện học thuật bậc B2: 'Had the firm diversified earlier, it would not be facing shortages today.' (bỏ 'If', đảo 'Had' lên đầu!).",
                            ],
                            "introduction": "Tại sao Mixed Conditionals là 'vũ khí hạng nặng' của bài luận & phân tích B2? Vì ngoài đời thực, một quyết định trong QUÁ KHỨ thường để lại hệ quả ở HIỆN TẠI ('If manufacturers had diversified supply chains five years ago, factories wouldn't be facing shortages today')!",
                            "grammar": [
                                {
                                    "title": "Third Conditional, Mixed Conditionals & Formal Inversion ('Had + S + V3')",
                                    "formula": "Type 3 (Past -> Past): If + had + V3, would have + V3  |  Mixed A (Past -> Present): If + had + V3, would + V(bare) [now/today]  |  Mixed B (Present -> Past): If + Past Simple, would have + V3  |  Inversion: Had + S + (not) + V3, ...",
                                    "explanation": "1) Third Conditional: cả điều kiện lẫn kết quả đều nằm trong quá khứ không thể thay đổi ('If the port hadn't closed last week, the shipment would have arrived on time'). 2) Mixed A (phổ biến nhất ở B2): điều kiện giả định trong QUÁ KHỨ tạo ra kết quả ở HIỆN TẠI (chú ý dấu hiệu 'now / today / still': 'If she had studied abroad in 2020, she would speak fluent French now'). 3) Mixed B: đặc điểm thường trực ở HIỆN TẠI giải thích tại sao chuyện QUÁ KHỨ đã xảy ra ('If our economy weren't so interdependent, last year's crisis wouldn't have hit local shops so hard'). 4) Đảo ngữ 'Had + S + V3' thay cho 'If + S + had + V3' mang văn phong học thuật sang trọng (phủ định viết 'Had we NOT invested...', KHÔNG rút gọn 'Hadn't we'!).",
                                    "affirmative": "If local craft villages had adopted e-commerce a decade ago, more young artisans would be thriving today.",
                                    "negative": "Had the company not diversified its suppliers in 2022, it would face severe component shortages right now.",
                                    "question": "Would global tourism have recovered so quickly if digital booking platforms hadn't existed?",
                                    "comparison": "Type 3: 'If I had learned Japanese in college, I would have applied for that Tokyo job in 2023.' (cả 2 ở quá khứ) vs. Mixed A: 'If I had learned Japanese in college, I would be working in Tokyo now.' (điều kiện quá khứ -> kết quả hiện tại).",
                                    "usage": "Phân tích nguyên nhân lịch sử – kinh tế, đánh giá chính sách và viết bài luận học thuật bậc B2.",
                                    "examples": [
                                        "If cities had protected historic markets earlier, fewer traditional crafts would be disappearing today.",
                                        "If Minh weren't such a proactive negotiator, he wouldn't have secured that international partnership last year.",
                                        "Had the museum digitized its folk music archives sooner, those rare recordings would not have been lost.",
                                        "Provided that governments support local artisans, globalization need not erase cultural identity.",
                                    ],
                                    "common_mistakes": [
                                        "Dùng 'would have' trong mệnh đề If: ✗ 'If we would have invested earlier...' -> ✓ 'If we had invested earlier...'.",
                                        "Rút gọn 'Hadn't' trong đảo ngữ phủ định: ✗ 'Hadn't they prepared...' -> ✓ 'Had they not prepared...'.",
                                        "Quên kiểm tra mốc thời gian ở vế chính ('today / now' -> Mixed 'would + V', không dùng 'would have + V3').",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "Chọn đúng công thức trong 3 giây theo mốc thời gian 2 vế",
                                "steps": [
                                    "Điều kiện Quá khứ + Kết quả Quá khứ -> If + had V3, would have V3 (Type 3).",
                                    "Điều kiện Quá khứ + Kết quả HIỆN TẠI ('now/today') -> If + had V3, would + V (Mixed A).",
                                    "Bản chất HIỆN TẠI + Kết quả Quá khứ ('yesterday/last year') -> If + Past Simple (were), would have V3 (Mixed B).",
                                    "Đảo ngữ phủ định trang trọng -> 'Had + S + not + V3' (KHÔNG viết 'Hadn't + S').",
                                ],
                                "worked_example": "Nếu thành phố đã xây tàu điện từ 10 năm trước, hôm nay giao thông đã không tắc thế này -> Had the city built the metro ten years ago, traffic wouldn't be this congested today.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu phân tích với Type 3, Mixed A và Đảo ngữ 'Had'",
                                "task": "Viết 1 câu Type 3 (quá khứ -> quá khứ), 1 câu Mixed A (quá khứ -> hiện tại 'today/now'), và 1 câu đảo ngữ phủ định 'Had ... not + V3'.",
                                "self_check": ["Kiểm tra xem có từ 'would' nào lọt vào mệnh đề If hay lỗi 'Hadn't we...' không?"],
                            },
                            "summary": [
                                "Mixed Conditional A (Past -> Present): If + had + V3, S + would + V(bare) [today/now].",
                                "Mixed Conditional B (Present -> Past): If + Past Simple, S + would have + V3 [yesterday/last year].",
                                "Đảo ngữ học thuật: 'Had + S + (not) + V3, ...' thay thế cho 'If + S + had (not) + V3'.",
                            ],
                            "knowledge_connection": {
                                "previous": "Hoàn thiện trọn bộ hệ thống câu điều kiện từ First (A2/B1) -> Second (B1) -> Third & Mixed + Inversion (B2)!",
                                "next": "Bài 5.3 đọc bài phân tích cách các làng nghề truyền thống dùng công nghệ toàn cầu để giữ gìn bản sắc.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U5.2] Chọn câu Điều kiện Hỗn hợp (Nguyên nhân Quá khứ -> Hậu quả Hiện tại 'today') ĐÚNG hoàn toàn:",
                                [
                                    "If manufacturers had diversified their supply chains five years ago, they wouldn't be facing severe delays today.",
                                    "If manufacturers diversified their supply chains five years ago, they wouldn't have faced delays today.",
                                    "If manufacturers would have diversified five years ago, they wouldn't face delays today.",
                                    "If manufacturers had diversified five years ago, they wouldn't have been facing delays today.",
                                ],
                                "If manufacturers had diversified their supply chains five years ago, they wouldn't be facing severe delays today.",
                                "Nguyên nhân quá khứ ('five years ago') -> Past Perfect ('had diversified'); hệ quả đang diễn ra ở hiện tại ('today') -> 'wouldn't be facing'.",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "[B2 U5.2] Chọn câu Đảo ngữ điều kiện loại 3 phủ định ĐÚNG chuẩn học thuật:",
                                [
                                    "Had the town not preserved its historic market, fewer travelers would visit it today.",
                                    "Hadn't the town preserved its historic market, fewer travelers would visit it today.",
                                    "If had the town not preserved its historic market, fewer travelers would visit today.",
                                    "Had the town not preserve its historic market, fewer travelers will visit today.",
                                ],
                                "Had the town not preserved its historic market, fewer travelers would visit it today.",
                                "Đảo ngữ điều kiện phủ định BẮT BUỘC tách 'Had + S + not + V3' (không rút gọn 'Hadn't' ở đầu câu, không giữ 'If').",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "[B2 U5.2] Hoàn thành Mixed Conditional loại B (Bản chất hiện tại -> Kết quả quá khứ): 'If Linh weren't so fluent in English and Japanese, she ____ ____ ____ (would / not / win) the regional trade scholarship last year.' — Điền dạng rút gọn hoặc đầy đủ của vế chính:",
                                ["wouldn't have won", "would not have won"],
                                "Vế chính chỉ kết quả quá khứ ('last year') dùng 'wouldn't have + V3 (won)' hoặc 'would not have won'.",
                                "phủ định của would + have + V3",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u5-l3-glocalization-crafts-reading",
                        "title": "Bài 5.3: Đọc hiểu — 'Toàn cầu hóa Địa phương' (Glocalization): Khi Làng nghề Truyền thống Bước ra Thế giới",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài phân tích văn hóa – kinh tế bậc B2 (~255 từ), hiểu khái niệm 'glocalization' và cách toàn cầu hóa vừa đe dọa vừa có thể hỗ trợ bảo tồn di sản.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Phân tích lập luận hai chiều phức hợp về tác động của thương mại toàn cầu đối với nghề thủ công và ngôn ngữ địa phương.",
                                "Nhận diện vai trò của Mixed Conditionals & đảo ngữ điều kiện trong lập luận kinh tế – xã hội.",
                            ],
                            "introduction": "Nhiều người cho rằng toàn cầu hóa tất yếu xóa sổ bản sắc địa phương. Nhưng khái niệm 'glocalization' cho thấy một câu chuyện thú vị hơn: các nghệ nhân truyền thống đang dùng chính nền tảng toàn cầu để hồi sinh di sản!",
                            "reading": {
                                "title": "Between Homogenization and Revival: How Glocalization Reshapes Local Heritage",
                                "text": "Walk down the main shopping avenue of almost any major metropolis today and you will encounter the same international coffee franchises, fast-fashion logos, and pop playlists. Critics of globalization argue that this rapid cultural homogenization erodes local architecture, displaces neighborhood workshops, and weakens minority languages among younger generations.\n\nYet looking only at global megabrands overlooks an equally significant trend sociologists call 'glocalization'—the blending of global tools with distinct local traditions. Across Vietnam, Peru, and Morocco, small cooperatives of weavers, ceramicists, and traditional musicians have started using international e-commerce platforms and multilingual storytelling to reach niche buyers worldwide. Had these craft villages remained dependent solely on local middlemen, many traditional techniques would no longer be economically viable today. Instead, transparent digital supply chains allow artisans to earn fairer margins while teaching younger apprentices that heritage skills can support a modern livelihood.\n\nOf course, glocalization is not an automatic cure-all. If international brands borrow traditional motifs without crediting or compensating originating communities, cultural exchange quickly turns into exploitation. Preserving authentic identity in an interdependent world therefore demands both digital access and ethical safeguards: fair-trade certification, intellectual property protection for community designs, and local education that celebrates cultural roots alongside global fluency.",
                                "translation": "Hãy dạo bước dọc đại lộ mua sắm chính của hầu hết các đại đô thị ngày nay và bạn sẽ bắt gặp cùng những chuỗi cà phê quốc tế, biểu trưng thời trang nhanh và danh sách nhạc pop giống hệt nhau. Những người chỉ trích toàn cầu hóa lập luận rằng sự đồng nhất hóa văn hóa nhanh chóng này làm xói mòn kiến trúc địa phương, đẩy lùi các xưởng thủ công khu phố và làm suy yếu ngôn ngữ thiểu số trong thế hệ trẻ.\n\nThế nhưng nếu chỉ nhìn vào các siêu thương hiệu toàn cầu, ta sẽ bỏ qua một xu hướng quan trọng không kém mà các nhà xã hội học gọi là 'glocalization' (toàn cầu hóa gắn bản địa) — sự kết hợp công cụ toàn cầu với các truyền thống địa phương đặc sắc. Khắp Việt Nam, Peru và Ma-rốc, các hợp tác xã nhỏ gồm nghệ nhân dệt, gốm và nhạc công truyền thống đã bắt đầu sử dụng các nền tảng thương mại điện tử quốc tế và kể chuyện đa ngôn ngữ để tiếp cận nhóm khách hàng chuyên biệt trên toàn thế giới. Nếu các làng nghề này vẫn chỉ phụ thuộc duy nhất vào thương lái địa phương, nhiều kỹ thuật truyền thống ngày nay đã không còn khả thi về mặt kinh tế nữa. Thay vào đó, chuỗi cung ứng số minh bạch cho phép nghệ nhân hưởng biên lợi nhuận công bằng hơn đồng thời chứng minh với thế hệ học nghề trẻ rằng kỹ năng di sản có thể mang lại sinh kế hiện đại.\n\nTất nhiên, glocalization không phải liều thuốc vạn năng tự động. Nếu các thương hiệu quốc tế vay mượn họa tiết truyền thống mà không ghi nhận hay trả công xứng đáng cho cộng đồng bản địa, giao lưu văn hóa sẽ nhanh chóng biến thành sự khai thác. Do đó, bảo tồn bản sắc đích thực trong một thế giới phụ thuộc lẫn nhau đòi hỏi cả khả năng tiếp cận số lẫn hàng rào đạo đức: chứng nhận thương mại công bằng, bảo hộ sở hữu trí tuệ cho thiết kế cộng đồng và nền giáo dục địa phương tôn vinh cội nguồn song hành cùng sự thành thạo toàn cầu.",
                                "key_vocabulary": [
                                    {"word": "glocalization", "meaning": "toàn cầu hóa gắn với bản sắc địa phương"},
                                    {"word": "economically viable", "meaning": "khả thi về mặt kinh tế, tự nuôi sống được"},
                                    {"word": "cure-all", "meaning": "liều thuốc vạn năng giải quyết mọi vấn đề"},
                                    {"word": "exploitation", "meaning": "sự khai thác/bóc lột thiếu công bằng"},
                                ],
                                "strategy_tips": [
                                    "Chú ý cấu trúc 3 tầng cực chuẩn của bài luận B2: (1) Nỗi lo homogenization -> (2) Góc nhìn đối trọng glocalization (kèm đảo ngữ 'Had these craft villages remained...') -> (3) Giới hạn đạo đức & giải pháp pháp lý.",
                                ],
                                "comprehension_questions": [
                                    "How have transparent digital supply chains changed the economic outlook for young craft apprentices?",
                                    "When does cultural exchange turn into exploitation according to paragraph 3?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Giải mã câu Mixed Conditional đảo ngữ trong bài đọc",
                                "steps": [
                                    "Câu gốc: 'Had these craft villages remained dependent solely on local middlemen, many traditional techniques would no longer be economically viable today.'",
                                    "Viết lại bình thường: 'If these craft villages had remained..., many techniques would no longer be viable today.' (Quá khứ -> Hiện tại).",
                                ],
                                "worked_example": "Câu đảo ngữ này vừa thể hiện sắc thái học thuật B2, vừa chứng minh lợi ích kinh tế trực tiếp của glocalization.",
                            },
                            "independent_practice": {
                                "title": "Viết 1 câu đảo ngữ 'Had...' về 1 nghề truyền thống hoặc món ăn Việt Nam",
                                "task": "Dùng 'Had [chủ thể] not [V3], ... would [V] today.' để nêu tầm quan trọng của việc bảo tồn di sản.",
                                "self_check": ["Bạn đã viết tách 'Had ... not + V3' (không dùng 'Hadn't') và chia 'would + V' cho kết quả 'today' chưa?"],
                            },
                            "summary": [
                                "Toàn cầu hóa không chỉ gây đồng nhất hóa văn hóa mà còn mở ra cơ hội 'glocalization' nếu đi kèm bảo hộ sở hữu trí tuệ và thương mại công bằng.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp từ vựng Unit 5.1 và Mixed Conditional + Đảo ngữ 'Had' từ Unit 5.2.",
                                "next": "Bài 5.4 luyện nghe cuộc phỏng vấn chuyên gia chuỗi cung ứng về bài học từ khủng hoảng vận tải toàn cầu.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U5.3] Theo đoạn 2, xu hướng 'glocalization' đã giúp các hợp tác xã thủ công truyền thống như thế nào?",
                                [
                                    "By using international e-commerce and multilingual storytelling to earn fairer margins directly from niche global buyers",
                                    "By replacing ancestral hand-weaving techniques with standardized fast-fashion factory logos for mass export",
                                    "By selling exclusively through regional wholesale middlemen instead of building transparent digital storefronts",
                                    "By restricting overseas collectors from ordering traditional crafts online to preserve domestic exclusivity",
                                ],
                                "By using international e-commerce and multilingual storytelling to earn fairer margins directly from niche global buyers",
                                "Đoạn 2 chỉ rõ các hợp tác xã dùng thương mại điện tử quốc tế, kể chuyện đa ngôn ngữ và chuỗi cung ứng số minh bạch để hưởng biên lợi nhuận công bằng hơn.",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B2 U5.3] Theo đoạn 3, khi nào giao lưu văn hóa (cultural exchange) bị biến thành sự khai thác bất công (exploitation)?",
                                [
                                    "When international brands borrow traditional motifs without crediting or compensating originating communities",
                                    "When local vocational schools pair traditional craft apprenticeships with practical foreign-language training",
                                    "When rural artisan cooperatives register fair-trade provenance labels to verify ethical workshop standards",
                                    "When international visitors purchase handmade ceramics directly from village cooperatives at published prices",
                                ],
                                "When international brands borrow traditional motifs without crediting or compensating originating communities",
                                "Đoạn 3 nêu trực tiếp: 'If international brands borrow traditional motifs without crediting or compensating originating communities, cultural exchange quickly turns into exploitation.'",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "[B2 U5.3] Tác giả khẳng định 'glocalization' là liều thuốc vạn năng tự động giải quyết mọi rủi ro của toàn cầu hóa mà không cần hàng rào pháp lý.",
                                False,
                                "Sai — đoạn 3 nêu rõ: 'glocalization is not an automatic cure-all... demands both digital access and ethical safeguards.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u5-l4-global-supply-chain-listening",
                        "title": "Bài 5.4: Luyện nghe — Phỏng vấn Chuyên gia: Xây dựng Chuỗi cung ứng Toàn cầu Bền vững",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu cuộc phỏng vấn chuyên gia thương mại quốc tế về rủi ro phụ thuộc một nguồn cung, bài học hậu khủng hoảng bằng Mixed Conditionals và chiến lược đa dạng hóa.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Nghe hiểu mạch phân tích nguyên nhân – hệ quả quá khứ sang hiện tại bằng Third & Mixed Conditionals ('Had they not...', 'wouldn't be struggling now').",
                                "Phân biệt 2 chiến lược thương mại: 'just-in-time' (tối ưu tồn kho sát giờ) vs. 'diversified regional sourcing' (đa dạng nguồn cung khu vực).",
                            ],
                            "introduction": "Những năm gần đây, một cơn bão hay sự cố tắc nghẽn kênh đào ở nửa kia địa cầu có thể khiến nhà máy khắp thế giới ngừng dây chuyền. Hãy nghe chuyên gia thương mại Tiến sĩ Hưng phân tích bài học chuỗi cung ứng!",
                            "listening": _b2_listening(
                                "Phóng viên kinh tế phỏng vấn Tiến sĩ Hưng (Chuyên gia Chuỗi cung ứng Toàn cầu) về sự thay đổi chiến lược của doanh nghiệp sau các đợt gián đoạn vận tải.",
                                "Interviewer: Dr. Hung, global shipping disruptions over the past few years exposed how fragile interdependent supply chains can be. What went wrong with the old model?\nDr. Hung: For two decades, manufacturers prioritized rock-bottom unit costs through a 'just-in-time' model—keeping almost zero backup inventory and relying on a single low-cost supplier thousands of kilometers away. If companies had invested earlier in regional backup suppliers, they wouldn't have halted factory lines for months when container ports closed.\nInterviewer: Have businesses actually learned from that shock, or are they returning to old habits now that shipping rates have stabilized?\nDr. Hung: Interestingly, the smartest firms have permanently changed course. Take a mid-sized Vietnamese electronics exporter I advised: had they not diversified their component suppliers across three neighboring countries in 2022, they would still be vulnerable to single-port bottlenecks today. Meanwhile, local textile cooperatives that weren't flexible enough to meet new green traceability rules wouldn't have kept their European buyers.\nInterviewer: Does diversifying supply chains make products more expensive for consumers?\nDr. Hung: Slightly in the short term—maybe two or three percent. However, resilient supply chains prevent sudden stockouts and protect brand reputation, which saves far more money over five years.",
                                "Phóng viên: Thưa Tiến sĩ Hưng, những đợt gián đoạn vận tải toàn cầu vài năm qua đã phơi bày mức độ mong manh của các chuỗi cung ứng phụ thuộc lẫn nhau. Mô hình cũ đã gặp trục trặc ở đâu ạ?\nTS. Hưng: Trong suốt hai thập kỷ, các nhà sản xuất ưu tiên chi phí đơn vị chạm đáy theo mô hình 'vừa kịp lúc' (just-in-time) — hầu như không giữ hàng tồn kho dự phòng và chỉ phụ thuộc một nhà cung cấp giá rẻ cách xa hàng nghìn km. Nếu các công ty đầu tư sớm hơn vào nhà cung cấp dự phòng trong khu vực, họ đã không phải dừng dây chuyền nhà máy hàng tháng trời khi các cảng container đóng cửa.\nPhóng viên: Doanh nghiệp đã thực sự rút ra bài học từ cú sốc đó chưa, hay họ đang quay lại thói quen cũ khi giá cước vận tải ổn định trở lại?\nTS. Hưng: Điều thú vị là những doanh nghiệp sắc sảo nhất đã thay đổi chiến lược vĩnh viễn. Hãy xem một công ty xuất khẩu điện tử quy mô vừa của Việt Nam mà tôi từng tư vấn: nếu họ không đa dạng hóa nhà cung cấp linh kiện trên ba quốc gia lân cận vào năm 2022, hôm nay họ vẫn sẽ dễ tổn thương trước điểm nghẽn đơn cảng. Trong khi đó, các hợp tác xã dệt may địa phương nếu không đủ linh hoạt để đáp ứng quy định truy xuất nguồn gốc xanh mới thì đã không thể giữ chân khách hàng châu Âu.\nPhóng viên: Việc đa dạng hóa chuỗi cung ứng có làm sản phẩm đắt hơn với người tiêu dùng không ạ?\nTS. Hưng: Tăng nhẹ trong ngắn hạn — có lẽ khoảng hai hoặc ba phần trăm. Tuy nhiên, chuỗi cung ứng có sức bật ngăn ngừa tình trạng cháy hàng đột ngột và bảo vệ uy tín thương hiệu, giúp tiết kiệm nhiều tiền hơn hẳn trong vòng năm năm.",
                                [
                                    "rock-bottom unit costs (chi phí đơn vị thấp chạm đáy)",
                                    "single-port bottlenecks (điểm nghẽn tại một cảng duy nhất)",
                                    "green traceability rules (quy định truy xuất nguồn gốc xanh)",
                                    "sudden stockouts (tình trạng hết hàng đột ngột)",
                                ],
                                "Tách rõ 3 câu điều kiện trong lời TS. Hưng: Type 3 (cảng đóng cửa -> dừng dây chuyền), Mixed A ('had they not diversified in 2022, they would still be vulnerable today'), và Mixed B ('weren't flexible enough -> wouldn't have kept European buyers').",
                            ),
                            "guided_practice": {
                                "title": "So sánh mô hình cũ vs. mô hình mới từ bài nghe",
                                "steps": [
                                    "Mô hình cũ ('just-in-time'): tồn kho ~0, 1 nhà cung cấp giá rẻ xa xôi -> dễ tê liệt khi đóng cảng.",
                                    "Mô hình mới (Diversified regional sourcing): đa dạng hóa ở 3 nước lân cận + tuân thủ truy xuất nguồn gốc xanh.",
                                    "Chi phí: tăng nhẹ 2–3% ngắn hạn nhưng tiết kiệm lớn trong 5 năm nhờ tránh cháy hàng & giữ uy tín.",
                                ],
                                "worked_example": "Câu đảo ngữ Mixed Conditional trong bài: 'had they not diversified... in 2022, they would still be vulnerable... today.'",
                            },
                            "independent_practice": {
                                "title": "Tóm tắt bài học chuỗi cung ứng bằng 1 câu đảo ngữ 'Had...'",
                                "task": "Nói 1 câu đảo ngữ 'Had companies invested earlier..., they wouldn't have...' để tóm gọn lập luận của TS. Hưng.",
                                "self_check": ["Bạn đã chia đúng 'Had + S + V3' và không giữ lại từ 'If' chưa?"],
                            },
                            "summary": [
                                "Nghe phỏng vấn kinh tế B2 đòi hỏi nắm vững cấu trúc điều kiện hỗn hợp để phân biệt sự kiện quá khứ (2022) với tác động hiện tại (today) và đánh giá chi phí ngắn hạn vs. giá trị dài hạn.",
                            ],
                            "knowledge_connection": {
                                "previous": "Luyện nghe trực tiếp đủ cả 3 dạng điều kiện (Type 3, Mixed A đảo ngữ, Mixed B) của Unit 5.2.",
                                "next": "Bài 5.5 thực hành Nói phân tích tác động toàn cầu hóa & Viết Bài luận Đánh giá Toàn cầu hóa – Bản sắc (185 từ).",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U5.4] Theo TS. Hưng, điểm yếu lớn nhất của mô hình 'just-in-time' trước đây là gì?",
                                [
                                    "Keeping almost zero backup inventory and relying on a single distant low-cost supplier",
                                    "Maintaining too many regional suppliers across neighboring countries",
                                    "Raising consumer prices by 30 percent every year",
                                    "Following European green traceability standards too strictly",
                                ],
                                "Keeping almost zero backup inventory and relying on a single distant low-cost supplier",
                                "TS. Hưng giải thích rõ mô hình cũ giữ tồn kho dự phòng gần như bằng 0 và chỉ dựa vào một nhà cung cấp giá rẻ ở xa.",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B2 U5.4] TS. Hưng đánh giá thế nào về tác động chi phí của việc đa dạng hóa chuỗi cung ứng?",
                                [
                                    "It may raise costs by 2–3% short term, but saves far more over five years by preventing stockouts and protecting reputation.",
                                    "It immediately doubles retail prices and makes essential electronics unaffordable for ordinary consumers worldwide.",
                                    "It delivers zero measurable improvement to brand reputation, seasonal inventory stability, or delivery reliability.",
                                    "It forces regional electronics manufacturers to exit international export markets and serve domestic buyers only.",
                                ],
                                "It may raise costs by 2–3% short term, but saves far more over five years by preventing stockouts and protecting reputation.",
                                "TS. Hưng cân bằng rõ ngắn hạn (+2–3%) với dài hạn 5 năm (tránh cháy hàng, giữ uy tín thương hiệu).",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "[B2 U5.4] Công ty xuất khẩu điện tử Việt Nam mà TS. Hưng tư vấn đã đa dạng hóa nhà cung cấp linh kiện trên ba quốc gia lân cận vào năm 2022.",
                                True,
                                "Đúng — TS. Hưng dùng câu đảo ngữ: 'had they not diversified their component suppliers across three neighboring countries in 2022, they would still be vulnerable... today.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u5-l5-globalization-essay-speaking-writing",
                        "title": "Bài 5.5: Nói & Viết — Phân tích Toàn cầu hóa & Bản sắc bằng Mixed Conditionals (Essay 185 từ)",
                        "skill_focus": "mixed",
                        "objective": "Tranh luận có chiều sâu về tác động của toàn cầu hóa với văn hóa địa phương và viết bài luận phân tích chuẩn B2 (175–205 từ) sử dụng tự nhiên Mixed Conditionals và đảo ngữ 'Had...'.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Trình bày phân tích nguyên nhân – hệ quả xuyên thời gian trong phần Nói & Viết học thuật B2 bằng Mixed Conditionals.",
                                "Viết bài luận 'To what extent do you agree or disagree?' (175–205 từ) thể hiện tư duy sắc bén, cân bằng (partial agreement) thay vì một chiều.",
                            ],
                            "introduction": "Với đề bài 'Globalization inevitably destroys local cultural identity. To what extent do you agree or disagree?', lập trường đạt điểm cao nhất ở bậc B2 luôn là 'đồng ý một phần có phân tích sâu' (nuanced stance) — sử dụng chính Mixed Conditionals và dẫn chứng glocalization!",
                            "speaking": {
                                "topic": "Tranh luận: 'Toàn cầu hóa là mối đe dọa hay cơ hội để bảo tồn văn hóa và nghề truyền thống địa phương?'",
                                "scenario": "Phần hỏi đáp chuyên sâu (Part 3 Discussion) chuẩn Cambridge B2 First / IELTS Speaking.",
                                "useful_phrases": [
                                    "While cultural homogenization is a genuine risk, I don't believe the loss of local identity is inevitable.",
                                    "Had rural artisans not embraced global e-commerce, many traditional crafts would no longer be viable today.",
                                    "At the same time, economic interdependence exposes local economies to sudden supply chain shocks unless...",
                                    "Ultimately, preserving heritage depends on pairing digital access with fair-trade protection.",
                                ],
                                "prompts": [
                                    "Acknowledge why many people worry about cultural homogenization.",
                                    "Give one concrete counter-example showing glocalization helping local heritage thrive.",
                                    "Use one Mixed Conditional or 'Had...' inversion to emphasize cause and effect.",
                                ],
                                "sample_dialogue": [
                                    "Examiner: Do you think globalization inevitably destroys traditional local cultures?",
                                    "Candidate: I understand why critics worry about cultural homogenization—especially when identical global chains dominate city centers. However, I only partially agree.",
                                    "Examiner: Why only partially?",
                                    "Candidate: Because digital globalization can also revive local heritage. Look at traditional pottery and silk villages: had they not used international platforms to tell their stories and reach niche buyers directly, many workshops would be struggling to survive today.",
                                    "Examiner: What safeguards are needed so small communities truly benefit?",
                                    "Candidate: Strong intellectual property rules and fair-trade labeling, ensuring local artisans—not just giant distributors—receive fair value for their heritage.",
                                ],
                                "pronunciation_focus": "Nhấn nhịp dứt khoát ở mệnh đề đảo ngữ 'HAD they not USED...' và giữ ngữ điệu lên nhẹ ở dấu phẩy trước khi hạ giọng khẳng định ở vế chính.",
                                "tips": "Câu trả lời 'I only partially agree' mở ra cơ hội trình bày tư duy hai mặt tinh tế — tiêu chuẩn vàng của điểm cao B2!",
                            },
                            "writing": {
                                "task": "Viết bài luận 'To what extent do you agree or disagree?' (175–205 từ) về nhận định: 'Globalization inevitably leads to cultural homogenization and harms local economies.' — sử dụng ít nhất 1 Mixed Conditional và 1 câu đảo ngữ 'Had...'.",
                                "word_count_target": "175–205 từ",
                                "structure_guide": [
                                    "Đoạn 1 — Mở bài (2–3 câu): Giới thiệu nhận định & nêu lập trường cân bằng (chỉ đồng ý một phần: rủi ro có thật nhưng KHÔNG tất yếu).",
                                    "Đoạn 2 — Thừa nhận rủi ro (4–5 câu): Đồng nhất hóa văn hóa ở đô thị & rủi ro gián đoạn chuỗi cung ứng toàn cầu.",
                                    "Đoạn 3 — Luận điểm phản biện chính (4–5 câu): Hiện tượng glocalization + Mixed Conditional đảo ngữ ('Had local cooperatives not...').",
                                    "Đoạn 4 — Kết bài (2–3 câu): Chốt điều kiện bảo hộ đạo đức & giáo dục bản sắc để toàn cầu hóa mang lại giá trị bền vững.",
                                ],
                                "checklist": [
                                    "Độ dài 175–205 từ, bố cục 4 đoạn sắc nét?",
                                    "Có ít nhất 1 Mixed Conditional và 1 câu đảo ngữ 'Had + S + (not) + V3' chuẩn ngữ pháp?",
                                    "Có từ vựng Unit 5 (interdependence, cultural homogenization, supply chain, preserve heritage, resilient)?",
                                ],
                                "sample_answer": "Many observers contend that globalization inevitably erases local identity while leaving regional economies vulnerable. While these risks are undeniable, I only partially agree that cultural and economic harm is unavoidable.\n\nAdmittedly, rapid economic interdependence carries real dangers. Global retail franchises frequently crowd out independent neighborhood shops, accelerating cultural homogenization across major capitals. Furthermore, as recent shipping crises revealed, relying on distant single-source supply chains exposes local manufacturers to severe disruptions. If businesses had diversified regional suppliers earlier, fewer factories would have halted production.\n\nNevertheless, globalization can also empower heritage preservation when paired with local initiative—a phenomenon known as glocalization. Across Asia and Latin America, craft cooperatives now use multilingual e-commerce to connect directly with ethical buyers worldwide. Had these rural artisans not adopted digital storytelling a decade ago, many centuries-old weaving and ceramic techniques would no longer be economically viable today. Global demand has actually made heritage skills attractive to younger apprentices again.\n\nIn conclusion, globalization does not inevitably destroy local culture. Provided that governments strengthen intellectual property safeguards and resilient regional supply chains, communities can thrive globally while proudly preserving their distinct roots.",
                                "sample_vi": "Nhiều nhà quan sát cho rằng toàn cầu hóa tất yếu xóa nhòa bản sắc địa phương đồng thời khiến các nền kinh tế khu vực dễ tổn thương. Dù những rủi ro này không thể phủ nhận, tôi chỉ đồng ý một phần rằng tổn hại văn hóa và kinh tế là điều không thể tránh khỏi.\n\nPhải thừa nhận rằng sự phụ thuộc lẫn nhau nhanh chóng về kinh tế tiềm ẩn nguy cơ thực sự. Các chuỗi bán lẻ toàn cầu thường lấn át cửa hàng khu phố độc lập, đẩy nhanh sự đồng nhất hóa văn hóa tại nhiều thủ đô lớn. Hơn nữa, như các cuộc khủng hoảng vận tải gần đây cho thấy, phụ thuộc vào chuỗi cung ứng đơn nguồn xa xôi khiến nhà sản xuất địa phương dễ chịu gián đoạn nghiêm trọng. Nếu doanh nghiệp đa dạng hóa nhà cung cấp khu vực sớm hơn, ít nhà máy hơn đã phải dừng sản xuất.\n\nTuy nhiên, toàn cầu hóa cũng có thể tiếp sức cho công tác bảo tồn di sản khi kết hợp cùng sáng kiến bản địa — hiện tượng gọi là glocalization. Khắp châu Á và Mỹ Latinh, các hợp tác xã thủ công hiện dùng thương mại điện tử đa ngôn ngữ để kết nối trực tiếp với người mua có ý thức đạo đức trên toàn thế giới. Nếu các nghệ nhân nông thôn này không áp dụng kể chuyện số từ một thập kỷ trước, nhiều kỹ thuật dệt và gốm hàng trăm năm tuổi ngày nay đã không còn khả thi về kinh tế. Nhu cầu toàn cầu thực tế đã khiến kỹ năng di sản trở nên hấp dẫn trở lại với thế hệ học nghề trẻ.\n\nTóm lại, toàn cầu hóa không tất yếu phá hủy văn hóa địa phương. Miễn là các chính phủ củng cố bảo hộ sở hữu trí tuệ và chuỗi cung ứng khu vực có sức bật, các cộng đồng hoàn toàn có thể phát triển toàn cầu trong khi tự hào giữ gìn cội nguồn riêng biệt.",
                                "common_errors": [
                                    "Quên trả lời trực tiếp câu hỏi 'To what extent...' (mức độ đồng ý/không đồng ý ngay trong Mở bài và Kết bài).",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra dấu ấn học thuật trong bài luận Unit 5",
                                "steps": [
                                    "Lập trường rõ mức độ: 'I only partially agree that...'",
                                    "Chuyển đoạn mượt mà: 'Admittedly,...' -> 'Nevertheless,...' -> 'In conclusion, Provided that...'",
                                    "Ngữ pháp điểm cộng B2: Type 3 ('If businesses had diversified..., fewer factories would have halted') + Inverted Mixed A ('Had these rural artisans not adopted..., many techniques would no longer be viable today').",
                                ],
                                "worked_example": "Kết hợp Type 3 + Inverted Mixed Conditional trong cùng một bài luận chứng tỏ năng lực ngữ pháp vững chắc bậc B2.",
                            },
                            "independent_practice": {
                                "title": "Viết bài luận Toàn cầu hóa 185 từ của bạn",
                                "task": "Soạn đủ 4 đoạn theo structure_guide và kiểm tra 3 tiêu chí checklist.",
                                "self_check": ["Bạn đã trả lời rõ 'To what extent' và dùng chuẩn đảo ngữ 'Had + S + not + V3' chưa?"],
                            },
                            "summary": [
                                "Bài luận 'To what extent...' bậc B2 thuyết phục nhất khi có lập trường cân bằng có điều kiện, dẫn chứng cụ thể (glocalization) và câu điều kiện hỗn hợp chuẩn xác.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng kết toàn bộ Unit 5 về Toàn cầu hóa, Bản sắc & Mixed Conditionals.",
                                "next": "Hoàn thành Unit 5 Assessment rồi chuyển sang Unit 6 về Chính sách Khí hậu, Kinh tế Tuần hoàn & Mệnh đề Phân từ (Participle Clauses)!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U5.5] Chọn câu chuyển ý đảo ngữ Mixed Conditional chuẩn học thuật nhất cho bài luận toàn cầu hóa:",
                                [
                                    "Had rural cooperatives not embraced international e-commerce, many heritage crafts would no longer be viable today.",
                                    "Hadn't rural cooperatives embraced e-commerce, many heritage crafts would no longer viable today.",
                                    "If rural cooperatives wouldn't have embraced e-commerce, many crafts aren't viable today.",
                                    "Had rural cooperatives not embrace e-commerce, many heritages wouldn't have been viable today.",
                                ],
                                "Had rural cooperatives not embraced international e-commerce, many heritage crafts would no longer be viable today.",
                                "Đảo ngữ chuẩn 'Had + S + not + V3 (embraced)' kết hợp kết quả hiện tại 'would no longer be viable today'.",
                                "grammar_practice",
                                10,
                            ),
                            _order(
                                "[B2 U5.5] Sắp xếp thành câu mở đầu đoạn thừa nhận rủi ro chuẩn B2:",
                                ["Admittedly,", "rapid", "economic", "interdependence", "exposes", "local", "firms", "to", "supply", "shocks."],
                                "Trạng từ nhượng bộ học thuật 'Admittedly,' đứng đầu câu kèm dấu phẩy.",
                                15,
                            ),
                            _fill(
                                "[B2 U5.5] Điền 1 từ hoàn thành cụm 'khả thi về mặt kinh tế': 'Direct global sales make traditional weaving crafts economically ____ for young artisans.'",
                                ["viable"],
                                "'economically viable' = khả thi về mặt kinh tế, tự duy trì và sinh lời được.",
                                "6 chữ cái, bắt đầu bằng v",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B2 Unit 5 Assessment] Chọn câu ĐÚNG hoàn toàn ở cả cấu trúc đảo ngữ và Mixed Conditional:",
                        [
                            "Had the exporter not diversified suppliers in 2022, its factories would still be facing bottlenecks today.",
                            "Hadn't the exporter diversified suppliers in 2022, its factories would have faced bottlenecks today.",
                            "If the exporter would have diversified in 2022, it wouldn't face bottlenecks today.",
                            "Had the exporter not diversify in 2022, its factories will face bottlenecks today.",
                        ],
                        "Had the exporter not diversified suppliers in 2022, its factories would still be facing bottlenecks today.",
                        "Đảo ngữ phủ định tách 'Had + S + not + V3' kết hợp hệ quả đang tiếp diễn hiện tại 'would still be facing... today'.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[B2 Unit 5 Assessment] Chọn câu Mixed Conditional loại B (Bản chất hiện tại -> Kết quả quá khứ) ĐÚNG:",
                        [
                            "If our team weren't so resilient, we wouldn't have survived last year's supply disruption.",
                            "If our team hadn't been resilient today, we wouldn't survive last year's disruption.",
                            "If our team isn't resilient, we wouldn't have survived last year's disruption.",
                            "If our team weren't resilient, we wouldn't survive last year's disruption.",
                        ],
                        "If our team weren't so resilient, we wouldn't have survived last year's supply disruption.",
                        "Đặc điểm hiện tại thường trực ('weren't so resilient') -> hệ quả trong quá khứ ('last year' -> 'wouldn't have survived').",
                        "grammar_practice",
                        15,
                    ),
                    _fill(
                        "[B2 Unit 5 Assessment] Điền 1 từ (KHÔNG dùng 'against' theo sau): 'Diversified regional sourcing helps manufacturers ____ global shipping shocks.'",
                        ["withstand"],
                        "'withstand' là ngoại động từ nghĩa là chống chịu vững vàng trước cú sốc/biến động.",
                        "9 chữ cái, bắt đầu bằng w",
                        15,
                    ),
                    _tf(
                        "[B2 Unit 5 Assessment] Trong đảo ngữ câu điều kiện phủ định, ta có thể rút gọn thành 'Hadn't they invested earlier, the project would have failed.'",
                        False,
                        "Sai — KHÔNG bao giờ rút gọn 'Hadn't' ở đầu câu đảo ngữ điều kiện; phải tách rõ 'Had they not invested earlier, ...'.",
                        15,
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 6: CLIMATE POLICY, CIRCULAR ECONOMY & SUSTAINABILITY
            # -----------------------------------------------------------------
            {
                "title": "Unit 6: Climate Policy, Circular Economy & Sustainability",
                "description": "Từ vựng kinh tế tuần hoàn – chính sách khí hậu – tẩy xanh (greenwashing) và làm chủ Mệnh đề Phân từ (Participle Clauses: V-ing, V3, Having + V3).",
                "lessons": [
                    {
                        "slug": "en-b2-u6-l1-circular-economy-vocab",
                        "title": "Bài 6.1: Kinh tế Tuần hoàn, Chính sách Khí hậu & Tẩy xanh (Greenwashing)",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 5 thuật ngữ bền vững nâng cao bậc B2 (circular economy, greenwashing, incentive, emissions target, phase out).",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt mô hình kinh tế tuyến tính (take–make–dispose) với kinh tế tuần hoàn (circular economy: repair, refurbish, remanufacture).",
                                "Sử dụng chuẩn xác thuật ngữ chính sách & phê bình doanh nghiệp: greenwashing, financial incentive, phase out, emissions target.",
                            ],
                            "introduction": "Nếu B1 dừng ở thói quen cá nhân (dùng bình nước cá nhân, giảm túi nhựa), thì B2 nâng tầm lên cấp độ hệ thống: tái thiết kế sản phẩm theo kinh tế tuần hoàn (circular economy), tạo đòn bẩy chính sách (incentives) và vạch trần chiêu trò 'tẩy xanh' (greenwashing)!",
                            "vocabulary": [
                                {
                                    "word": "circular economy",
                                    "reading": "/ˌsɝː.kjə.lɚ ɪˈkɑː.nə.mi/",
                                    "pos": "noun phrase",
                                    "meaning": "kinh tế tuần hoàn (thiết kế sản phẩm để sửa chữa, tái chế, kéo dài vòng đời thay vì vứt bỏ)",
                                    "example": "In a circular economy, electronics are designed to be easily repaired and refurbished.",
                                    "example_vi": "Trong nền kinh tế tuần hoàn, thiết bị điện tử được thiết kế để dễ sửa chữa và tân trang.",
                                    "collocations": ["transition to a circular economy", "right to repair", "refurbish"],
                                    "context": "Đối lập với 'linear economy' (kinh tế tuyến tính: khai thác -> sản xuất -> vứt bỏ).",
                                    "common_mistake": "Hiểu hẹp 'circular economy' chỉ là 'phân loại rác' — thực chất nó bắt đầu từ khâu THIẾT KẾ sản phẩm bền và dễ sửa.",
                                },
                                {
                                    "word": "greenwashing",
                                    "reading": "/ˈɡriːnˌwɑː.ʃɪŋ/",
                                    "pos": "noun (uncountable)",
                                    "meaning": "hành vi 'tẩy xanh' (quảng cáo phóng đại tính thân thiện môi trường mà không có hành động thực chất)",
                                    "example": "Consumer watchdogs fined the brand for greenwashing after its 'eco-friendly' claim lacked evidence.",
                                    "example_vi": "Cơ quan bảo vệ người tiêu dùng phạt thương hiệu này vì hành vi tẩy xanh khi tuyên bố 'thân thiện môi trường' thiếu bằng chứng.",
                                    "collocations": ["accuse a brand of greenwashing", "combat greenwashing"],
                                    "context": "Từ vựng cực kỳ thời sự và đắt giá cho bài đọc & luận môi trường B2.",
                                    "common_mistake": "Tách thành 'green washing' hoặc nhầm với việc giặt sạch thân thiện môi trường.",
                                },
                                {
                                    "word": "phase out",
                                    "reading": "/feɪz aʊt/",
                                    "pos": "phrasal verb",
                                    "meaning": "loại bỏ dần dần theo lộ trình (nhà máy than, xe xăng, bao bì khó phân hủy)",
                                    "example": "Several nations have pledged to phase out coal-fired power plants by 2040.",
                                    "example_vi": "Nhiều quốc gia đã cam kết loại bỏ dần các nhà máy nhiệt điện than trước năm 2040.",
                                    "collocations": ["gradually phase out", "phase out fossil fuels", "phase in (đưa vào dần dần)"],
                                    "context": "Chính xác hơn 'stop suddenly' vì phản ánh lộ trình chuyển đổi thực tế của chính sách công.",
                                    "common_mistake": "Viết sai thành 'face out' -> đúng là 'phase out' (/feɪz aʊt/).",
                                },
                                {
                                    "word": "incentive",
                                    "reading": "/ɪnˈsen.tɪv/",
                                    "pos": "noun",
                                    "meaning": "động lực khuyến khích (thường là ưu đãi thuế, trợ giá thúc đẩy hành vi tích cực)",
                                    "example": "Tax incentives encourage factories to switch from fossil fuels to rooftop solar power.",
                                    "example_vi": "Các ưu đãi thuế khuyến khích nhà máy chuyển từ nhiên liệu hóa thạch sang điện mặt trời áp mái.",
                                    "collocations": ["financial / tax incentives", "provide an incentive to...", "lack of incentive"],
                                    "context": "Đi với giới từ 'to + V' hoặc 'for + N/V-ing'.",
                                    "common_mistake": "Nhầm với 'intensive' (chuyên sâu, cường độ cao).",
                                    "confusable_with": "intensive (/ɪnˈten.sɪv/ — chuyên sâu, cường độ cao)",
                                },
                                {
                                    "word": "emissions target / net-zero",
                                    "reading": "/ɪˈmɪʃ.ənz ˈtɑːr.ɡɪt/ — /ˌnet ˈzɪr.oʊ/",
                                    "pos": "noun phrase / adjective",
                                    "meaning": "mục tiêu cắt giảm phát thải / phát thải ròng bằng không",
                                    "example": "Binding emissions targets require corporations to report verified carbon reductions every year.",
                                    "example_vi": "Các mục tiêu phát thải mang tính ràng buộc yêu cầu doanh nghiệp báo cáo mức giảm carbon đã kiểm chứng hằng năm.",
                                    "collocations": ["meet / miss emissions targets", "net-zero pledge", "binding target"],
                                    "context": "'binding' = có tính ràng buộc pháp lý (khác với 'voluntary' = tự nguyện).",
                                    "common_mistake": "Quên -s ở 'emissions' trong cụm 'emissions target / carbon emissions'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân biệt nhanh 3 cặp từ chính sách môi trường B2",
                                "steps": [
                                    "incentive (ưu đãi khuyến khích) ≠ intensive (cường độ cao).",
                                    "phase out (loại bỏ dần theo lộ trình) ≠ phase in (áp dụng dần).",
                                    "binding target (mục tiêu ràng buộc pháp lý) ≠ voluntary pledge (cam kết tự nguyện).",
                                ],
                                "worked_example": "Ưu đãi thuế giúp loại bỏ dần nhiên liệu hóa thạch -> Tax incentives help phase out fossil fuels.",
                            },
                            "independent_practice": {
                                "title": "Viết 2 câu chính sách khí hậu chuẩn B2",
                                "task": "Nêu cách chính phủ nên kết hợp 'tax incentives' và quy định chống 'greenwashing' để thúc đẩy 'circular economy'.",
                                "self_check": ["Bạn đã phân biệt đúng 'incentive' vs. 'intensive' và viết đúng 'phase out' chưa?"],
                            },
                            "summary": [
                                "circular economy (kinh tế tuần hoàn), greenwashing (tẩy xanh), phase out (loại bỏ dần), tax/financial incentive (ưu đãi khuyến khích), binding emissions target (mục tiêu phát thải ràng buộc).",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp chủ đề môi trường cá nhân/đô thị (B1 Unit 7) lên chính sách khí hậu và kinh tế tuần hoàn B2.",
                                "next": "Bài 6.2 làm chủ Participle Clauses (Mệnh đề phân từ) để nén câu văn học thuật ngắn gọn, súc tích chuẩn B2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U6.1] Chọn câu sử dụng thuật ngữ kinh tế tuần hoàn & khí hậu ĐÚNG hoàn toàn:",
                                [
                                    "Tax incentives help manufacturers phase out fossil fuels and transition toward a circular economy.",
                                    "Tax intensives help manufacturers face out fossil fuels and encourage greenwashing.",
                                    "Greenwashing means designing durable electronics so consumers can easily refurbish them.",
                                    "A binding emission target is always completely voluntary for corporations.",
                                ],
                                "Tax incentives help manufacturers phase out fossil fuels and transition toward a circular economy.",
                                "'tax incentives' (ưu đãi thuế), 'phase out' (loại bỏ dần) và 'circular economy' đều chính xác tuyệt đối.",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "[B2 U6.1] Điền 1 danh từ (viết liền 1 từ) chỉ hành vi doanh nghiệp quảng cáo phóng đại tính 'xanh' thiếu căn cứ: 'Strict labeling laws are needed to combat corporate ____.'",
                                ["greenwashing"],
                                "'greenwashing' = chiêu trò tẩy xanh, phóng đại tuyên bố thân thiện môi trường.",
                                "12 chữ cái, bắt đầu bằng green...",
                                10,
                            ),
                            _match(
                                "[B2 U6.1] Nối cụm từ chính sách bền vững B2 với nghĩa tương ứng:",
                                {
                                    "phase out": "loại bỏ dần dần theo lộ trình",
                                    "financial incentive": "ưu đãi tài chính khuyến khích hành động xanh",
                                    "circular economy": "mô hình thiết kế sản phẩm để sửa chữa & tái sử dụng lâu dài",
                                    "binding target": "mục tiêu có tính ràng buộc pháp lý",
                                },
                                "Bộ 4 cụm từ này giúp câu văn phân tích chính sách môi trường của bạn mang tầm B2 rõ rệt.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u6-l2-participle-clauses-grammar",
                        "title": "Bài 6.2: Ngữ pháp — Mệnh đề Phân từ & Rút gọn Mệnh đề Quan hệ (Participle Clauses: V-ing, V3, Having + V3)",
                        "skill_focus": "grammar",
                        "objective": "Sử dụng thành thạo 3 loại Mệnh đề Phân từ (Present V-ing, Past V3 bị động, Perfect Having + V3) để viết câu phức súc tích chuẩn học thuật B2 và tránh tuyệt đối lỗi Chủ ngữ Treo (Dangling Participle).",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Rút gọn mệnh đề chủ động bằng Present Participle (V-ing: 'Facing rising energy costs, factories...') và bị động bằng Past Participle (V3: 'Designed to last ten years, the modular phone...').",
                                "Sử dụng Perfect Participle ('Having analyzed the emissions data, the council...') để nhấn mạnh hành động đã hoàn tất TRƯỚC hành động chính.",
                                "Tuân thủ nguyên tắc vàng chống Dangling Participle: chủ ngữ ẩn của mệnh đề phân từ PHẢI trùng khớp 100% với chủ ngữ ngay sau dấu phẩy!",
                            ],
                            "introduction": "Hãy so sánh hai câu cùng nghĩa: (B1) 'Because they were faced with strict EU rules, exporters redesigned their packaging.' vs. (B2) 'Faced with strict EU rules, exporters redesigned their packaging.' — Mệnh đề Phân từ rút gọn câu văn gọn sắc, giàu tính học thuật như báo The Economist!",
                            "grammar": [
                                {
                                    "title": "Participle Clauses (Present V-ing / Past V3 / Perfect Having + V3) & Reduced Relatives",
                                    "formula": "Chủ động cùng lúc/nguyên nhân: V-ing..., S + V  |  Bị động: V3/ed..., S + V  |  Xảy ra trước: Having + V3..., S + V  |  Rút gọn QH: Noun + V-ing (chủ động) / V3 (bị động)",
                                    "explanation": "1) Present Participle (V-ing) thay cho mệnh đề chủ động diễn tả nguyên nhân, kết quả hoặc hành động song song ('Offering generous tax incentives, the city encouraged rooftop solar'). 2) Past Participle (V3/ed) mang nghĩa BỊ ĐỘNG ('Faced with mounting plastic waste, lawmakers banned single-use bags'; rút gọn quan hệ: 'products designed for easy repair' = 'products which are designed...'). 3) Perfect Participle ('Having + V3' chủ động; 'Having been + V3' bị động) nhấn mạnh việc 1 đã XONG HOÀN TOÀN trước việc 2 ('Having reviewed the audit, regulators fined the company'). 4) QUY TẮC SẮT: Chủ ngữ đứng ngay sau dấu phẩy PHẢI là chủ thể thực hiện/chịu tác động của phân từ đầu câu!",
                                    "affirmative": "Having reviewed independent lab audits, regulators fined two companies for greenwashing.",
                                    "negative": "Not wanting to lose European buyers, local factories phased out coal boilers ahead of schedule.",
                                    "question": "Can electronics designed for easy repair genuinely compete with cheaper disposable models?",
                                    "comparison": "ĐÚNG: 'Walking through the solar park, visitors noticed how quiet the turbines were.' (visitors là người đi bộ ✓) ≠ LỖI DANGLING PARTICIPLE: ✗ 'Walking through the solar park, the turbines looked huge.' (tuabin không biết đi bộ!).",
                                    "usage": "Viết bài luận học thuật, báo cáo môi trường, bản tin kinh tế và rút gọn mệnh đề dài dòng.",
                                    "examples": [
                                        "Faced with rising electricity prices, small workshops installed rooftop solar panels.",
                                        "Products manufactured from recycled aluminum require far less energy than virgin metal.",
                                        "Having missed its 2024 emissions target, the airline pledged to invest in sustainable fuel.",
                                        "The new policy introduced repair vouchers, encouraging residents to fix appliances rather than discard them.",
                                    ],
                                    "common_mistakes": [
                                        "Lỗi Dangling Participle (lệch chủ ngữ): ✗ 'Having analyzed the report, the policy was updated.' (chính sách không biết phân tích!) -> ✓ 'Having analyzed the report, the ministry updated the policy.'",
                                        "Nhầm chủ động V-ing và bị động V3: ✗ 'Designing to last ten years, the laptop...' -> ✓ 'Designed to last ten years, the laptop...'.",
                                        "Quên vị trí 'Not' đứng TRƯỚC phân từ phủ định: 'Not knowing the rules...' (KHÔNG viết 'Knowing not...').",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "Kiểm tra 2 bước để viết Participle Clause chuẩn 100%",
                                "steps": [
                                    "Bước 1 (Chủ động hay Bị động?): Chủ ngữ TỰ làm -> V-ing / Having + V3; Chủ ngữ BỊ tác động -> V3/ed ('Faced with...', 'Designed to...', 'Built in...').",
                                    "Bước 2 (Kiểm tra Chủ ngữ ngay sau dấu phẩy): Hỏi 'Ai là người thực hiện phân từ đầu câu?' -> Đặt chính chủ thể đó làm chủ ngữ ngay sau dấu phẩy!",
                                ],
                                "worked_example": "Sau khi đọc xong báo cáo, ủy ban đã tăng ưu đãi thuế -> Having read the report, the committee expanded tax incentives.",
                            },
                            "independent_practice": {
                                "title": "Rút gọn 3 câu B1 thành câu Participle Clauses B2",
                                "task": "Viết lại bằng Participle Clauses: (1) 'Because it is designed for modular repair, this phone lasts twice as long.' (2) 'After they verified the claims, watchdogs cleared the brand.' (3) 'Policies that encourage recycling reduce landfill waste.'",
                                "self_check": ["Chủ ngữ ngay sau dấu phẩy có khớp 100% với chủ thể của phân từ đầu câu không?"],
                            },
                            "summary": [
                                "V-ing (chủ động) | V3/ed (bị động) | Having + V3 (đã hoàn tất trước đó) | Not + V-ing/V3 (phủ định).",
                                "Quy tắc vàng: tránh Dangling Participle — chủ ngữ sau dấu phẩy phải trùng với chủ ngữ ẩn của mệnh đề phân từ!",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp kỹ năng rút gọn câu từ Relative Clauses (B1 Unit 5) và Passive Voice (B2 Unit 3) lên văn phong nén chặt bậc B2–C1.",
                                "next": "Bài 6.3 đọc bài phân tích mô hình 'Right to Repair' & kinh tế tuần hoàn chứa dày đặc Mệnh đề Phân từ.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U6.2] Chọn câu dùng Mệnh đề Phân từ ĐÚNG ngữ pháp và KHÔNG mắc lỗi chủ ngữ treo (Dangling Participle):",
                                [
                                    "Having reviewed the independent audit, lawmakers tightened regulations against greenwashing.",
                                    "Having reviewed the independent audit, regulations against greenwashing were tightened.",
                                    "Designing to last for a decade, consumers immediately loved the modular laptop.",
                                    "Not wanted to waste aluminum, the factory recycled every scrap.",
                                ],
                                "Having reviewed the independent audit, lawmakers tightened regulations against greenwashing.",
                                "'lawmakers' chính là chủ thể đã đọc báo cáo kiểm toán ('Having reviewed') -> khớp chủ ngữ 100%, không bị Dangling Participle.",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "[B2 U6.2] Chọn dạng phân từ đúng cho nghĩa bị động: '____ with rising landfill fees, the municipality launched a circular repair program.'",
                                ["Faced", "Facing with", "Having face", "Be faced"],
                                "Faced",
                                "Cụm bị động cố định: '(Being) Faced with + N' (hoặc chủ động 'Facing + N' không có 'with').",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "[B2 U6.2] Rút gọn câu bằng Perfect Participle (2 từ cách nhau 1 dấu cách): '____ ____ (have / install) rooftop solar panels, the factory cut its energy bills by 40 percent.'",
                                ["Having installed"],
                                "Hành động lắp pin mặt trời hoàn tất TRƯỚC khi giảm hóa đơn điện -> 'Having installed'.",
                                "Having + V3",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u6-l3-right-to-repair-reading",
                        "title": "Bài 6.3: Đọc hiểu — Phong trào 'Quyền Được Sửa Chữa' (Right to Repair) & Kinh tế Tuần hoàn",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài phân tích chính sách tiêu dùng bền vững bậc B2 (~255 từ), phân tích nguyên nhân rác thải điện tử tăng nhanh và vai trò của pháp luật đối với thiết kế sản phẩm.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Đọc hiểu thành thạo văn bản học thuật sử dụng nhiều Participle Clauses ('Glued shut...', 'Having adopted...', 'Backed by...').",
                                "Phân tích mối liên hệ giữa thiết kế sản phẩm (planned obsolescence), hành vi người tiêu dùng và quy định pháp lý.",
                            ],
                            "introduction": "Tại sao một chiếc điện thoại hay máy giặt hỏng mỗi viên pin nhỏ lại thường bị vứt đi mua mới thay vì sửa? Bài đọc B2 này khám phá phong trào 'Right to Repair' đang làm thay đổi ngành công nghiệp điện tử toàn cầu!",
                            "reading": {
                                "title": "Fix It, Don't Bin It: Why 'Right to Repair' Is Central to a Circular Economy",
                                "text": "Every year, more than sixty million tons of electronic waste—ranging from smartphones to kitchen appliances—are discarded globally, yet less than a quarter is formally recycled. Faced with mounting e-waste, environmental economists increasingly argue that recycling alone cannot solve the crisis. The real bottleneck lies in how products are designed in the first place.\n\nIn a traditional linear economy, many gadgets are built with glued-in batteries, proprietary screws, and unavailable spare parts, making repair almost as expensive as buying a brand-new replacement. Consumers often feel frustrated, forced to throw away an otherwise functional device simply because one tiny component failed. Meanwhile, brands accused of greenwashing sometimes advertise recycled packaging while continuing to sell short-lived electronics that cannot be opened.\n\nBacked by growing public support, 'Right to Repair' legislation is now reshaping industry standards across Europe and parts of Asia. Under these rules, manufacturers must supply affordable spare parts and repair manuals for up to ten years, and products must carry clear 'repairability scores' on store labels. Having introduced repair vouchers in Austria and France—covering up to half the cost of fixing broken appliances—governments reported a sharp surge in local repair workshops and longer device lifespans. By aligning financial incentives with durable design, circular policies prove that sustainability can save households money while phasing out unnecessary waste.",
                                "translation": "Mỗi năm, hơn sáu mươi triệu tấn rác thải điện tử — từ điện thoại thông minh đến thiết bị nhà bếp — bị vứt bỏ trên toàn cầu, nhưng chưa đầy một phần tư được tái chế chính quy. Đối mặt với lượng rác điện tử ngày càng chồng chất, các nhà kinh tế môi trường ngày càng lập luận rằng riêng việc tái chế không thể giải quyết khủng hoảng. Điểm nghẽn thực sự nằm ngay ở cách sản phẩm được thiết kế từ ban đầu.\n\nTrong nền kinh tế tuyến tính truyền thống, nhiều thiết bị được sản xuất với pin dán keo kín, ốc vít độc quyền và linh kiện thay thế không bán sẵn, khiến chi phí sửa chữa gần đắt ngang mua máy mới. Người tiêu dùng thường bực bội khi bị buộc phải vứt bỏ một thiết bị vốn vẫn hoạt động tốt chỉ vì một linh kiện nhỏ bị hỏng. Trong khi đó, các thương hiệu bị cáo buộc tẩy xanh đôi khi quảng cáo bao bì tái chế nhưng vẫn tiếp tục bán đồ điện tử vòng đời ngắn không thể mở ra sửa.\n\nĐược hậu thuẫn bởi sự ủng hộ ngày càng lớn của công chúng, luật 'Quyền được sửa chữa' hiện đang định hình lại tiêu chuẩn ngành khắp châu Âu và một phần châu Á. Theo các quy định này, nhà sản xuất phải cung cấp linh kiện thay thế giá phải chăng và tài liệu sửa chữa trong tối đa mười năm, đồng thời sản phẩm phải gắn nhãn 'điểm dễ sửa chữa' rõ ràng tại cửa hàng. Sau khi triển khai phiếu hỗ trợ sửa chữa tại Áo và Pháp — chi trả tới một nửa chi phí sửa thiết bị hỏng — chính phủ các nước này ghi nhận sự tăng vọt các xưởng sửa chữa địa phương và kéo dài vòng đời thiết bị. Bằng cách kết hợp ưu đãi tài chính với thiết kế bền bỉ, các chính sách tuần hoàn chứng minh tính bền vững vừa giúp hộ gia đình tiết kiệm tiền vừa loại bỏ dần rác thải không cần thiết.",
                                "key_vocabulary": [
                                    {"word": "bottleneck", "meaning": "điểm nghẽn cổ chai (nút thắt cản trở toàn hệ thống)"},
                                    {"word": "proprietary", "meaning": "độc quyền (ốc vít/linh kiện riêng chỉ hãng mới mở được)"},
                                    {"word": "repairability score", "meaning": "chỉ số đánh giá mức độ dễ sửa chữa của thiết bị"},
                                    {"word": "surge", "meaning": "sự tăng vọt đột biến"},
                                ],
                                "strategy_tips": [
                                    "Chú ý chuỗi Participle Clauses trong bài: 'Faced with mounting e-waste,' | 'making repair almost as expensive...' | 'Backed by growing public support,' | 'Having introduced repair vouchers...'.",
                                ],
                                "comprehension_questions": [
                                    "Why do environmental economists say recycling alone cannot solve the e-waste crisis?",
                                    "What happened after Austria and France introduced government repair vouchers?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Đọc sâu cấu trúc lập luận của bài đọc B2",
                                "steps": [
                                    "Thực trạng: >60 triệu tấn e-waste/năm, <25% được tái chế chính quy -> điểm nghẽn nằm ở thiết kế tuyến tính (pin dán keo, thiếu linh kiện).",
                                    "Giải pháp pháp lý: Luật Right to Repair (linh kiện 10 năm + nhãn điểm dễ sửa chữa) + Phiếu trợ giá sửa chữa ở Áo/Pháp.",
                                    "Lợi ích kép: vừa giảm rác thải, vừa phát triển xưởng sửa chữa địa phương và tiết kiệm tiền cho hộ gia đình.",
                                ],
                                "worked_example": "Câu chỉ trích greenwashing trong bài: quảng cáo bao bì tái chế nhưng vẫn bán đồ điện tử vòng đời ngắn không sửa được!",
                            },
                            "independent_practice": {
                                "title": "Viết 2 câu ủng hộ nhãn 'Repairability Score' bằng Participle Clause",
                                "task": "Viết 2 câu dùng 'Backed by...' hoặc 'Encouraging consumers to...' giải thích vì sao điểm dễ sửa chữa hữu ích.",
                                "self_check": ["Chủ ngữ ngay sau dấu phẩy của mệnh đề phân từ đã chuẩn khớp chưa?"],
                            },
                            "summary": [
                                "Kinh tế tuần hoàn không chỉ là tái chế mà bắt đầu từ thiết kế dễ sửa chữa ('Right to Repair'), nhãn minh bạch và ưu đãi tài chính như phiếu hỗ trợ sửa chữa.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp từ vựng Unit 6.1 (circular economy, greenwashing, incentives, phase out) và Participle Clauses Unit 6.2.",
                                "next": "Bài 6.4 luyện nghe cuộc phỏng vấn giám đốc bền vững của một doanh nghiệp thời trang tuần hoàn.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U6.3] Theo các nhà kinh tế môi trường ở đoạn 1–2, vì sao riêng việc tái chế KHÔNG thể giải quyết cuộc khủng hoảng rác thải điện tử?",
                                [
                                    "Because the core bottleneck is linear product design—glued-in batteries, proprietary screws, and costly repairs that push users to discard working devices.",
                                    "Because fewer than ten percent of urban households currently own smartphones, laptops, or modular kitchen appliances.",
                                    "Because independent neighborhood repair workshops refuse to stock affordable spare parts or service older consumer models.",
                                    "Because collecting cardboard retail packaging automatically doubles the functional hardware lifespan of sealed consumer devices.",
                                ],
                                "Because the core bottleneck is linear product design—glued-in batteries, proprietary screws, and costly repairs that push users to discard working devices.",
                                "Đoạn 1–2 chỉ rõ điểm nghẽn nằm ở thiết kế tuyến tính khiến việc sửa chữa đắt gần bằng mua mới.",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B2 U6.3] Kết quả thực tế nào được ghi nhận sau khi Áo và Pháp triển khai phiếu hỗ trợ sửa chữa (repair vouchers)?",
                                [
                                    "A sharp surge in local repair workshops and longer device lifespans",
                                    "A complete ban on selling new kitchen appliances",
                                    "A decrease in consumers repairing broken electronics",
                                    "Manufacturers stopped publishing repairability scores",
                                ],
                                "A sharp surge in local repair workshops and longer device lifespans",
                                "Đoạn 3 nêu trực tiếp: 'governments reported a sharp surge in local repair workshops and longer device lifespans.'",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "[B2 U6.3] Theo bài đọc, hơn một nửa tổng lượng rác thải điện tử toàn cầu hằng năm hiện đã được tái chế chính quy.",
                                False,
                                "Sai — câu đầu nêu rõ: 'less than a quarter is formally recycled' (chưa đầy 1/4).",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u6-l4-circular-business-listening",
                        "title": "Bài 6.4: Luyện nghe — Phỏng vấn Doanh nghiệp Xanh: Phân biệt Hành động Thật với 'Tẩy xanh'",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu buổi phỏng vấn người sáng lập thương hiệu ba-lô tái chế & sửa chữa trọn đời, nhận diện cách doanh nghiệp tránh 'greenwashing' bằng số liệu kiểm toán độc lập.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Nghe hiểu câu hỏi chất vấn sắc bén từ phóng viên về greenwashing và cách doanh nhân phản hồi bằng dẫn chứng cụ thể.",
                                "Nắm rõ 3 trụ cột kinh doanh tuần hoàn của thương hiệu được nêu trong bài nghe.",
                            ],
                            "introduction": "Nhiều thương hiệu treo nhãn 'Eco' rất đẹp nhưng lại không chứng minh được nguồn gốc vật liệu. Hãy nghe phóng viên chất vấn nhà sáng lập Mai Anh — xem một doanh nghiệp tuần hoàn thực chất chứng minh độ tin cậy ra sao!",
                            "listening": _b2_listening(
                                "Phóng viên kinh doanh phỏng vấn Mai Anh — đồng sáng lập một thương hiệu ba-lô và phụ kiện du lịch theo mô hình kinh tế tuần hoàn.",
                                "Reporter: Mai Anh, shoppers today are understandably skeptical of 'eco-friendly' labels because of widespread greenwashing. How does your backpack brand prove its circular economy claims are genuine?\nMai Anh: That skepticism is completely healthy! Having seen so many vague marketing slogans in fashion, we built our model around three verifiable commitments. First, rather than claiming vague 'green fabric,' every bag carries a QR code linking to independent third-party audits showing its exact recycled nylon content and factory emissions.\nReporter: Impressive transparency. What about product lifespan—how do you move beyond just using recycled material?\nMai Anh: Great question. Designed with modular zippers and stitched straps instead of cheap glue, our bags can be repaired in fifteen minutes. We also offer free lifetime repairs at our workshops and run a trade-in program: customers returning worn-out bags receive a 25 percent voucher toward a refurbished or new item.\nReporter: Facing higher ethical manufacturing costs, how do you stay economically viable compared to fast-fashion competitors?\nMai Anh: We phased out wasteful seasonal discounts and stopped overproducing twenty styles a year. Focusing on six timeless designs cuts unsold inventory to nearly zero, proving that lower waste and healthier profit margins can go hand in hand.",
                                "Phóng viên: Chào Mai Anh, người mua sắm ngày nay hoàn toàn có lý do để hoài nghi các nhãn mác 'thân thiện môi trường' vì tình trạng tẩy xanh tràn lan. Thương hiệu ba-lô của chị chứng minh các tuyên bố kinh tế tuần hoàn của mình là thực chất bằng cách nào?\nMai Anh: Sự hoài nghi đó hoàn toàn lành mạnh! Sau khi chứng kiến quá nhiều khẩu hiệu marketing mơ hồ trong ngành thời trang, chúng tôi xây dựng mô hình xoay quanh ba cam kết kiểm chứng được. Thứ nhất, thay vì nói chung chung 'vải xanh', mỗi chiếc ba-lô đều gắn mã QR dẫn tới báo cáo kiểm toán bên thứ ba độc lập cho thấy chính xác tỷ lệ sợi nylon tái chế và lượng phát thải nhà máy.\nPhóng viên: Mức độ minh bạch rất ấn tượng. Còn về vòng đời sản phẩm thì sao — chị làm thế nào để vượt xa việc chỉ dùng vật liệu tái chế?\nMai Anh: Câu hỏi rất hay. Được thiết kế với khóa kéo mô-đun và dây đeo may chỉ chắc chắn thay vì dán keo rẻ tiền, ba-lô của chúng tôi có thể sửa trong mười lăm phút. Chúng tôi cũng miễn phí sửa chữa trọn đời tại xưởng và chạy chương trình thu cũ đổi mới: khách hàng trả lại ba-lô cũ nhận phiếu giảm giá 25% khi mua sản phẩm tân trang hoặc sản phẩm mới.\nPhóng viên: Đối mặt với chi phí sản xuất có đạo đức cao hơn, chị giữ tính khả thi kinh tế ra sao trước các đối thủ thời trang nhanh?\nMai Anh: Chúng tôi đã loại bỏ dần các đợt giảm giá theo mùa lãng phí và ngừng sản xuất thừa hai mươi mẫu mỗi năm. Tập trung vào sáu thiết kế vượt thời gian giúp cắt hàng tồn kho ế xuống gần như bằng không, chứng minh rằng ít rác thải hơn và biên lợi nhuận lành mạnh hơn hoàn toàn có thể song hành.",
                                [
                                    "understandably skeptical (hoài nghi một cách dễ hiểu)",
                                    "third-party audits (báo cáo kiểm toán độc lập bên thứ ba)",
                                    "trade-in program (chương trình thu cũ đổi mới)",
                                    "go hand in hand (song hành, đi đôi với nhau)",
                                ],
                                "Lập bảng 3 trụ cột trong lời Mai Anh: (1) Minh bạch QR kiểm toán bên thứ 3 -> (2) Thiết kế khóa mô-đun + sửa miễn phí trọn đời + trade-in 25% -> (3) Chỉ làm 6 mẫu vượt thời gian -> tồn kho ~0.",
                            ),
                            "guided_practice": {
                                "title": "Phân tích mô hình kinh doanh tuần hoàn từ bài nghe",
                                "steps": [
                                    "Chống greenwashing: QR code trỏ tới kiểm toán độc lập bên thứ ba (tỷ lệ nylon tái chế + phát thải nhà máy).",
                                    "Kéo dài vòng đời: khóa mô-đun dễ sửa trong 15 phút + sửa miễn phí trọn đời + thu cũ đổi mới nhận voucher 25%.",
                                    "Khả thi kinh tế: bỏ sản xuất ồ ạt 20 mẫu/năm, chỉ tập trung 6 mẫu bền dáng -> gần như không tồn kho.",
                                ],
                                "worked_example": "Câu Participle Clauses nghe được: 'Having seen...', 'Designed with modular zippers...', 'Facing higher ethical manufacturing costs...'.",
                            },
                            "independent_practice": {
                                "title": "Tóm tắt bài học kinh doanh tuần hoàn bằng 2 câu B2",
                                "task": "Dùng 'Designed with...' và 'Focusing on...' để tóm gọn bí quyết thành công của thương hiệu Mai Anh.",
                                "self_check": ["Bạn đã tránh lỗi Dangling Participle trong cả 2 câu chưa?"],
                            },
                            "summary": [
                                "Doanh nghiệp tuần hoàn thực chất vượt qua hoài nghi tẩy xanh nhờ kiểm toán độc lập bên thứ ba, thiết kế dễ sửa chữa và loại bỏ sản xuất dư thừa.",
                            ],
                            "knowledge_connection": {
                                "previous": "Luyện nghe trực tiếp Participle Clauses và toàn bộ từ vựng kinh tế tuần hoàn Unit 6.1–6.3.",
                                "next": "Bài 6.5 thực hành thuyết trình bảo vệ giải pháp khí hậu & viết Policy Brief / Bài luận Môi trường B2 (185 từ).",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U6.4] Thương hiệu của Mai Anh chứng minh tuyên bố môi trường của mình KHÔNG phải 'greenwashing' bằng cách nào?",
                                [
                                    "Each bag has a QR code linking to independent third-party audits showing exact recycled content and factory emissions.",
                                    "They print bold eco-friendly slogans across disposable packaging without disclosing supplier audits or factory data.",
                                    "They launch twenty fast-changing seasonal bag styles every year and clear surplus stock at steep markdowns.",
                                    "They refuse to repair damaged zippers or worn straps once the initial six-month retail warranty expires.",
                                ],
                                "Each bag has a QR code linking to independent third-party audits showing exact recycled content and factory emissions.",
                                "Mai Anh nêu rõ mỗi chiếc ba-lô có mã QR dẫn tới báo cáo kiểm toán độc lập bên thứ ba.",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B2 U6.4] Làm thế nào thương hiệu của Mai Anh vẫn duy trì khả năng sinh lời dù chi phí sản xuất có đạo đức cao hơn?",
                                [
                                    "By phasing out seasonal discounts and focusing on six timeless designs, cutting unsold inventory to nearly zero",
                                    "By substituting low-grade industrial glue for reinforced stitched straps to slash unit manufacturing costs",
                                    "By charging customers premium service surcharges for every routine fifteen-minute buckle or seam repair",
                                    "By switching their core luggage line away from certified recycled nylon toward cheaper virgin petroleum plastic",
                                ],
                                "By phasing out seasonal discounts and focusing on six timeless designs, cutting unsold inventory to nearly zero",
                                "Mai Anh giải thích rõ việc tập trung vào 6 thiết kế vượt thời gian giúp hàng tồn kho gần như bằng không.",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "[B2 U6.4] Khách hàng mang ba-lô cũ tham gia chương trình thu cũ đổi mới của thương hiệu sẽ nhận voucher giảm 25%.",
                                True,
                                "Đúng — Mai Anh nói: 'customers returning worn-out bags receive a 25 percent voucher toward a refurbished or new item.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u6-l5-climate-policy-speaking-writing",
                        "title": "Bài 6.5: Nói & Viết — Bảo vệ Chính sách Kinh tế Tuần hoàn & Viết Bài luận Bền vững (Essay 185 từ)",
                        "skill_focus": "mixed",
                        "objective": "Trình bày bài nói lập luận sắc sảo về trách nhiệm môi trường (Chính phủ vs. Doanh nghiệp vs. Cá nhân) và viết bài luận học thuật B2 (175–205 từ) ứng dụng nhuần nhuyễn Participle Clauses.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Trả lời câu hỏi trừu tượng bậc B2 về vai trò giữa chính sách công (incentives & regulation) với hành động cá nhân.",
                                "Viết bài luận học thuật ngắn gọn, nén ý hiệu quả bằng 3 loại Participle Clauses (V-ing, V3, Having + V3).",
                            ],
                            "introduction": "Khả năng nén hai câu rời rạc thành một câu giàu sức nặng bằng Mệnh đề Phân từ ('Faced with...', 'Backed by...', 'Having introduced...') chính là tiêu chí nâng band ngữ pháp (Grammatical Range) lên thẳng mức B2 vững chắc!",
                            "speaking": {
                                "topic": "Tranh luận: 'Để giải quyết khủng hoảng khí hậu và rác thải, trách nhiệm lớn hơn thuộc về Chính phủ & Doanh nghiệp hay Người tiêu dùng cá nhân?'",
                                "scenario": "Phần thảo luận học thuật mở rộng (2 phút) chuẩn CEFR B2.",
                                "useful_phrases": [
                                    "While individual eco-friendly habits matter culturally, structural change depends heavily on government regulation and corporate design.",
                                    "Faced with glued-in batteries and misleading greenwashing, ordinary consumers have limited power on their own.",
                                    "Backed by binding emissions targets and tax incentives, industries can phase out wasteful practices at scale.",
                                    "Having seen how repair vouchers boosted local workshops in Europe, I believe smart incentives work better than guilt.",
                                ],
                                "prompts": [
                                    "Acknowledge the role of individual consumers without overstating it.",
                                    "Explain why systemic corporate design and binding regulation have far larger impact.",
                                    "Cite one concrete policy example (repairability labels, repair vouchers, or third-party audits).",
                                ],
                                "sample_dialogue": [
                                    "Examiner: Who bears greater responsibility for building a sustainable economy—governments, businesses, or individual consumers?",
                                    "Candidate: Although individual choices send important market signals, I believe governments and corporations bear the decisive responsibility. Faced with short-lived gadgets and widespread greenwashing, ordinary shoppers cannot fix linear supply chains alone.",
                                    "Examiner: What specific policy would make the fastest practical impact?",
                                    "Candidate: Combining Right to Repair laws with clear repairability scores and tax incentives. Having introduced repair vouchers in Austria and France, authorities proved that when repairing costs far less than replacing, consumers happily keep devices longer while local repair businesses thrive.",
                                ],
                                "pronunciation_focus": "Phân biệt rõ trọng âm danh từ vs. tính từ/động từ: in-CEN-tive, SUS-tain-a-BIL-i-ty, re-PAIR-a-BIL-i-ty, cir-CU-lar.",
                                "tips": "Đưa một ví dụ chính sách thật (như phiếu hỗ trợ sửa chữa ở Áo/Pháp hay QR kiểm toán bên thứ 3) sẽ khiến lập luận nói B2 vượt trội hẳn các câu trả lời chung chung.",
                            },
                            "writing": {
                                "task": "Viết bài luận học thuật (175–205 từ) trả lời câu hỏi: 'Individual recycling habits are not enough to solve global waste and climate challenges; strict regulation and circular product design are essential. To what extent do you agree?' — sử dụng ít nhất 3 Participle Clauses không mắc lỗi Dangling Participle.",
                                "word_count_target": "175–205 từ",
                                "structure_guide": [
                                    "Đoạn 1 — Mở bài (2–3 câu): Giới thiệu vấn đề và nêu rõ lập trường đồng ý mạnh mẽ (nhưng vẫn ghi nhận vai trò bổ trợ của cá nhân).",
                                    "Đoạn 2 — Giới hạn của nỗ lực cá nhân (4 câu): Dùng 'Faced with...' nêu rác điện tử, thiết kế tuyến tính & greenwashing.",
                                    "Đoạn 3 — Sức mạnh của Luật pháp & Thiết kế Tuần hoàn (5 câu): Dùng 'Backed by...' và 'Having introduced...' nêu Right to Repair, tax incentives & third-party audits.",
                                    "Đoạn 4 — Kết bài (2 câu): Tổng hợp vai trò phối hợp: chính sách tạo khung -> doanh nghiệp thiết kế bền -> cá nhân hưởng ứng.",
                                ],
                                "checklist": [
                                    "Có đủ 3 loại Participle Clauses (V-ing, V3 bị động, Having + V3) và ZERO lỗi Dangling Participle?",
                                    "Có từ vựng Unit 6 (circular economy, greenwashing, phase out, incentives, binding emissions targets)?",
                                    "Độ dài 175–205 từ, giọng học thuật khách quan chuẩn B2?",
                                ],
                                "sample_answer": "While encouraging households to sort trash and carry reusable bottles builds environmental awareness, I strongly agree that individual recycling alone cannot solve global waste and climate crises without systemic regulation and circular design.\n\nFaced with linear manufacturing practices—such as electronics glued shut with non-replaceable batteries—ordinary consumers have very little leverage. Moreover, misled by pervasive corporate greenwashing, well-meaning buyers struggle to distinguish genuinely sustainable products from vague marketing claims. Recycling only addresses waste after damage has already occurred, leaving over three-quarters of global e-waste unprocessed.\n\nIn contrast, binding policies transform entire industries upstream. Backed by Right to Repair legislation, governments can require manufacturers to publish clear repairability scores, supply affordable spare parts, and verify emissions targets through independent third-party audits. Having introduced repair vouchers and tax incentives for durable goods, several European countries saw local repair workshops expand while phasing out premature product disposal.\n\nUltimately, personal habits flourish best within a supportive system. When governments align financial incentives with circular economy standards, sustainable choices become affordable, transparent, and scalable for everyone. Sustained municipal investment in local repair networks will further accelerate this circular transition.",
                                "sample_vi": "Dù khuyến khích các hộ gia đình phân loại rác và mang bình nước tái sử dụng giúp nâng cao nhận thức môi trường, tôi hoàn toàn đồng ý rằng riêng nỗ lực tái chế cá nhân không thể giải quyết khủng hoảng rác thải và khí hậu toàn cầu nếu thiếu quy định mang tính hệ thống và thiết kế tuần hoàn.\n\nĐối mặt với tập quán sản xuất tuyến tính — như thiết bị điện tử dán kín với pin không thể thay thế — người tiêu dùng bình thường có rất ít đòn bẩy tác động. Hơn nữa, bị đánh lạc hướng bởi tình trạng tẩy xanh tràn lan của doanh nghiệp, những người mua có thiện chí khó phân biệt đâu là sản phẩm bền vững thực chất và đâu là lời quảng cáo mơ hồ. Tái chế chỉ xử lý rác sau khi tổn hại đã xảy ra, để lại hơn ba phần tư lượng rác điện tử toàn cầu chưa được xử lý chính quy.\n\nNgược lại, các chính sách mang tính ràng buộc có thể chuyển đổi toàn ngành từ thượng nguồn. Được hậu thuẫn bởi luật Quyền được sửa chữa, chính phủ có thể yêu cầu nhà sản xuất công bố điểm dễ sửa chữa rõ ràng, cung cấp linh kiện giá hợp lý và xác minh mục tiêu phát thải qua kiểm toán độc lập bên thứ ba. Sau khi triển khai phiếu hỗ trợ sửa chữa và ưu đãi thuế cho hàng hóa bền bỉ, nhiều nước châu Âu chứng kiến xưởng sửa chữa địa phương mở rộng đồng thời loại bỏ dần tình trạng vứt bỏ sản phẩm quá sớm.\n\nCuối cùng, thói quen cá nhân phát huy mạnh nhất trong một hệ thống hỗ trợ tốt. Khi chính phủ gắn kết ưu đãi tài chính với tiêu chuẩn kinh tế tuần hoàn, lựa chọn bền vững sẽ trở nên vừa túi tiền, minh bạch và có khả năng nhân rộng cho tất cả mọi người.",
                                "common_errors": [
                                    "Lỗi Dangling Participle: 'Having introduced repair vouchers, local workshops expanded' (xưởng sửa chữa không phải người ban hành voucher! -> ✓ 'Having introduced repair vouchers..., several European countries saw...').",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra khớp chủ ngữ cho 4 Participle Clauses trong bài mẫu",
                                "steps": [
                                    "'Faced with linear practices, ordinary consumers...' -> consumers đối mặt (✓).",
                                    "'Misled by greenwashing, well-meaning buyers...' -> buyers bị đánh lạc hướng (✓).",
                                    "'Backed by legislation, governments...' -> governments được hậu thuẫn (✓).",
                                    "'Having introduced repair vouchers, several European countries...' -> countries đã triển khai (✓).",
                                ],
                                "worked_example": "Cả 4 câu đều khớp chủ ngữ 100% — đây chính là chuẩn mực viết học thuật B2!",
                            },
                            "independent_practice": {
                                "title": "Viết bài luận Chính sách Khí hậu 185 từ của riêng bạn",
                                "task": "Soạn đủ 4 đoạn theo structure_guide và rà soát từng mệnh đề phân từ xem có bị Dangling Participle không.",
                                "self_check": ["Có ít nhất 3 Participle Clauses chuẩn khớp chủ ngữ và dùng đúng thuật ngữ Unit 6 chưa?"],
                            },
                            "summary": [
                                "Kết hợp Participle Clauses khớp chủ ngữ với dẫn chứng chính sách cụ thể tạo nên bài luận môi trường sắc sảo chuẩn CEFR B2.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng kết toàn bộ Unit 6 và Chương 3 (Toàn cầu hóa & Kinh tế tuần hoàn).",
                                "next": "Hoàn thành Unit 6 & Chương 3 Assessment để bước sang Chương 4 (Năng lực Truyền thông & Học tập Suốt đời — Reporting Passive, Cleft Sentences & Inversion)!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U6.5] Câu nào KHÔNG mắc lỗi Dangling Participle (chủ ngữ treo) và chia phân từ ĐÚNG?",
                                [
                                    "Misled by vague greenwashing slogans, shoppers increasingly demand independent third-party audits.",
                                    "Misled by vague greenwashing slogans, independent third-party audits are demanded.",
                                    "Having introduced repair vouchers in Austria, device lifespans immediately rose.",
                                    "Backing by strict Right to Repair laws, manufacturers supply spare parts for ten years.",
                                ],
                                "Misled by vague greenwashing slogans, shoppers increasingly demand independent third-party audits.",
                                "'shoppers' là chủ thể bị đánh lạc hướng bởi khẩu hiệu tẩy xanh ('Misled') -> khớp chủ ngữ 100%!",
                                "grammar_practice",
                                10,
                            ),
                            _order(
                                "[B2 U6.5] Sắp xếp thành câu rút gọn mệnh đề quan hệ bị động chuẩn B2:",
                                ["Electronics", "designed", "for", "modular", "repair", "significantly", "reduce", "global", "e-waste."],
                                "Rút gọn mệnh đề quan hệ bị động: 'Electronics (which are) designed for modular repair...'.",
                                15,
                            ),
                            _fill(
                                "[B2 U6.5] Điền 2 từ (cách nhau 1 dấu cách): 'Several countries have pledged to ____ ____ (loại bỏ dần) coal-fired power plants before 2040.'",
                                ["phase out"],
                                "Cụm động từ chuẩn: 'phase out' (loại bỏ dần theo lộ trình).",
                                "2 từ",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B2 Unit 6 Assessment] Chọn câu dùng Perfect Participle & tránh lỗi Dangling Participle ĐÚNG:",
                        [
                            "Having audited the supplier's emissions data, the watchdog cleared the brand of greenwashing.",
                            "Having audited the supplier's emissions data, the brand was cleared of greenwashing.",
                            "Faced with glue-sealed batteries, recycling became impossible for consumers.",
                            "Designing for circular use, customers repaired the backpack in fifteen minutes.",
                        ],
                        "Having audited the supplier's emissions data, the watchdog cleared the brand of greenwashing.",
                        "'the watchdog' chính là chủ thể đã kiểm toán dữ liệu phát thải ('Having audited') -> khớp chủ ngữ 100%.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[B2 Unit 6 Assessment] Chọn câu dùng từ vựng bền vững B2 CHÍNH XÁC nhất:",
                        [
                            "Binding emissions targets and tax incentives encourage industries to phase out linear waste and build a circular economy.",
                            "Voluntary tax intensives encourage manufacturing companies to face out independent repairability scores across markets.",
                            "Corporate greenwashing helps ordinary households lower annual costs by funding subsidized neighborhood repair vouchers.",
                            "In a traditional linear economy, every consumer electronic gadget is modularly refurbished for at least ten years.",
                        ],
                        "Binding emissions targets and tax incentives encourage industries to phase out linear waste and build a circular economy.",
                        "Cả 4 thuật ngữ cốt lõi của Unit 6 đều được sử dụng đúng ngữ cảnh và từ loại.",
                        "vocabulary_practice",
                        15,
                    ),
                    _fill(
                        "[B2 Unit 6 Assessment] Điền 1 từ phân từ bị động đúng: '____ (back) by strong public demand, Right to Repair laws are spreading across Europe.'",
                        ["Backed"],
                        "Mệnh đề phân từ bị động đầu câu: 'Backed by...' (= Supported by...).",
                        "V3 viết hoa chữ cái đầu",
                        15,
                    ),
                    _tf(
                        "[B2 Unit 6 Assessment] Câu 'Having introduced tax incentives, solar installations doubled across the city' là câu đúng chuẩn không mắc lỗi chủ ngữ treo.",
                        False,
                        "Sai — 'solar installations' không phải là chủ thể ban hành ưu đãi thuế! Câu đúng phải đặt chủ thể ban hành sau dấu phẩy: 'Having introduced tax incentives, the city saw solar installations double.'",
                        15,
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[B2 Chương 3] Chọn câu kết hợp Đảo ngữ điều kiện và Mệnh đề Phân từ ĐÚNG chuẩn học thuật:",
                [
                    "Faced with rising shipping disruptions, manufacturers realized that had they diversified suppliers earlier, they would be far more resilient today.",
                    "Facing with shipping disruptions, manufacturers realized hadn't they diversified suppliers earlier, they would be resilient today.",
                    "Having diversified regional component suppliers back in 2022, severe factory delays dropped sharply across the sector today.",
                    "Had national governments not phase out older coal facilities earlier, coastal global heritages would suffer much more today.",
                ],
                "Faced with rising shipping disruptions, manufacturers realized that had they diversified suppliers earlier, they would be far more resilient today.",
                "'Faced with...' khớp chủ ngữ 'manufacturers' + đảo ngữ Mixed Conditional 'had they diversified..., they would be... today' chuẩn mực hoàn toàn.",
                "grammar_practice",
                15,
            ),
            _mcq(
                "[B2 Chương 3] Chọn cặp từ hoàn chỉnh: 'Strong labeling rules combat ____, while ____ help artisans preserve heritage crafts.'",
                ["greenwashing / fair-trade incentives", "interdependence / intensives", "exploitation / linear bottles", "homogenization / stockouts"],
                "greenwashing / fair-trade incentives",
                "Khớp hoàn toàn về nghĩa giữa chống tẩy xanh và ưu đãi thương mại công bằng.",
                "vocabulary_practice",
                15,
            ),
            _fill(
                "[B2 Chương 3] Điền 1 từ: 'Products ____ (manufacture) with modular parts can be repaired in minutes rather than discarded.'",
                ["manufactured"],
                "Rút gọn mệnh đề quan hệ bị động: 'Products (which are) manufactured with modular parts...'.",
                "V3 của manufacture",
                15,
            ),
            _order(
                "[B2 Chương 3] Sắp xếp thành câu đảo ngữ Mixed Conditional chuẩn B2:",
                ["Had", "we", "not", "invested", "early,", "costs", "would", "be", "higher", "today."],
                "Đảo ngữ phủ định tách 'Had we not invested early,' + kết quả hiện tại 'costs would be higher today.'",
                15,
            ),
        ],
    },
    # =========================================================================
    # MODULE 4: MEDIA LITERACY & LIFELONG LEARNING (UNITS 7–8)
    # =========================================================================
    {
        "title": "Chương 4: Năng lực Truyền thông Phản biện & Học tập Suốt đời",
        "description": "Đánh giá độ tin cậy của bằng chứng báo chí bằng Bị động Tường thuật & Ngôn ngữ Thận trọng Học thuật (Impersonal Reporting Passive & Hedging) và làm chủ Cấu trúc Nhấn mạnh (Cleft Sentences & Inversion) trong chủ đề giáo dục đại học và tự học suốt đời.",
        "objectives": [
            "Sử dụng thành thạo hai dạng Bị động Tường thuật học thuật: 'It is widely believed that...' và 'S is thought / reported to V / to be V-ing / to have V3'.",
            "Áp dụng ngôn ngữ thận trọng học thuật (hedging: tend to, appear to, suggest that, largely) để tránh khái quát hóa võ đoán.",
            "Nhấn mạnh lập luận sắc bén bằng Câu chẻ (What matters most is... / It was X that...) và Đảo ngữ phủ định/hạn chế (Not only did..., Rarely have..., Little did...).",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 7: MEDIA LITERACY, MISINFORMATION & EVIDENCE EVALUATION
            # -----------------------------------------------------------------
            {
                "title": "Unit 7: Media Literacy, Misinformation & Evidence Evaluation",
                "description": "Từ vựng đánh giá nguồn tin – thiên kiến xác nhận – bằng chứng khoa học và làm chủ Bị động Tường thuật (Impersonal Reporting Passive) cùng Academic Hedging.",
                "lessons": [
                    {
                        "slug": "en-b2-u7-l1-media-literacy-evidence-vocab",
                        "title": "Bài 7.1: Đánh giá Bằng chứng, Thiên kiến Xác nhận & Phân biệt Thông tin Sai lệch",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 5 thuật ngữ năng lực truyền thông bậc B2 (misinformation vs. disinformation, confirmation bias, peer-reviewed, corroborate, sensationalize).",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt chuẩn xác 'misinformation' (thông tin sai lan truyền vô tình) với 'disinformation' (thông tin giả cố ý tạo ra để lừa dối).",
                                "Sử dụng từ vựng đánh giá nguồn tin học thuật: confirmation bias, peer-reviewed study, corroborate a claim, sensationalize.",
                            ],
                            "introduction": "Nếu B1 dạy bạn kiểm chứng đường link (verify), thì B2 đưa bạn lên cấp độ phân tích báo chí & khoa học: nhận diện thiên kiến xác nhận (confirmation bias) trong chính bản thân mình và kiểm tra xem nghiên cứu có qua bình duyệt (peer-reviewed) hay được nguồn độc lập đối chứng (corroborate) hay không!",
                            "vocabulary": [
                                {
                                    "word": "misinformation / disinformation",
                                    "reading": "/ˌmɪs.ɪn.fɚˈmeɪ.ʃən/ — /ˌdɪs.ɪn.fɚˈmeɪ.ʃən/",
                                    "pos": "noun (uncountable)",
                                    "meaning": "thông tin sai lệch (vô tình) / thông tin bịa đặt có chủ đích lừa dối",
                                    "example": "Unlike accidental misinformation, coordinated disinformation is deliberately designed to mislead voters or consumers.",
                                    "example_vi": "Khác với thông tin sai lệch vô tình, thông tin giả có tổ chức được cố ý thiết kế để đánh lừa cử tri hoặc người tiêu dùng.",
                                    "collocations": ["combat disinformation", "spread misinformation unintentionally"],
                                    "context": "Cả hai đều là danh từ KHÔNG đếm được (như 'information').",
                                    "common_mistake": "Thêm -s ('misinformations') hoặc dùng lẫn hai khái niệm mà không phân biệt yếu tố 'cố ý' (intent).",
                                },
                                {
                                    "word": "confirmation bias",
                                    "reading": "/ˌkɑːn.fɚˈmeɪ.ʃən ˈbaɪ.əs/",
                                    "pos": "noun phrase (uncountable)",
                                    "meaning": "thiên kiến xác nhận (xu hướng chỉ tin và tìm thông tin ủng hộ niềm tin sẵn có của mình)",
                                    "example": "Confirmation bias makes readers accept weak claims that agree with their existing views.",
                                    "example_vi": "Thiên kiến xác nhận khiến người đọc dễ chấp nhận những tuyên bố yếu ớt miễn là khớp với quan điểm sẵn có của họ.",
                                    "collocations": ["overcome confirmation bias", "reinforce confirmation bias"],
                                    "context": "Khái niệm tâm lý học cốt lõi trong tư duy phản biện B2–C1.",
                                    "common_mistake": "Chỉ quy lỗi tin giả cho thuật toán mà quên yếu tố tâm lý 'confirmation bias' của chính người đọc.",
                                },
                                {
                                    "word": "peer-reviewed",
                                    "reading": "/ˌpɪr.rɪˈvjuːd/",
                                    "pos": "adjective",
                                    "meaning": "đã được bình duyệt khoa học (các chuyên gia độc lập cùng ngành kiểm định trước khi công bố)",
                                    "example": "Health journalists should prioritize findings from peer-reviewed medical journals over viral blog posts.",
                                    "example_vi": "Các nhà báo y tế nên ưu tiên phát hiện từ tạp chí y khoa có bình duyệt hơn là các bài blog lan truyền.",
                                    "collocations": ["peer-reviewed study / journal / research"],
                                    "context": "Tính từ ghép có dấu gạch nối đứng trước danh từ.",
                                    "common_mistake": "Hiểu nhầm 'peer-reviewed' là 'được bạn bè trên mạng bình luận'.",
                                },
                                {
                                    "word": "corroborate",
                                    "reading": "/kəˈrɑː.bə.reɪt/",
                                    "pos": "verb",
                                    "meaning": "xác thực bổ sung, đối chứng bằng bằng chứng hoặc nhân chứng độc lập",
                                    "example": "Independent satellite images corroborated the local reporters' account of the flood damage.",
                                    "example_vi": "Ảnh vệ tinh độc lập đã đối chứng xác thực bài tường thuật của phóng viên địa phương về thiệt hại lũ lụt.",
                                    "collocations": ["corroborate a claim/story/finding", "corroborating evidence"],
                                    "context": "Nâng cấp học thuật bậc B2–C1 của 'confirm / support with extra proof'.",
                                    "common_mistake": "Nhầm với 'collaborate' (hợp tác làm việc cùng nhau)!",
                                    "confusable_with": "collaborate (/kəˈlæb.ə.reɪt/ — hợp tác cùng làm việc)",
                                },
                                {
                                    "word": "sensationalize",
                                    "reading": "/senˈseɪ.ʃən.ə.laɪz/",
                                    "pos": "verb",
                                    "meaning": "giật gân hóa, thổi phồng sự việc để câu lượt xem/tương tác",
                                    "example": "Clickbait outlets often sensationalize preliminary studies as if they were miracle cures.",
                                    "example_vi": "Các trang câu view thường giật gân hóa các nghiên cứu sơ bộ như thể chúng là phương thuốc thần kỳ.",
                                    "collocations": ["sensationalize a headline/issue", "sensationalized coverage"],
                                    "context": "Tính từ đã biết ở B1 là 'sensational'; động từ B2 là 'sensationalize'.",
                                    "common_mistake": "Nhầm với 'sensitive' (nhạy cảm).",
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân biệt 2 cặp từ dễ nhầm nhất của Unit 7",
                                "steps": [
                                    "misinformation (sai vô tình) ≠ disinformation (bịa đặt có chủ đích đánh lừa).",
                                    "corroborate (đối chứng xác thực bằng bằng chứng độc lập) ≠ collaborate (hợp tác làm việc chung).",
                                ],
                                "worked_example": "Bằng chứng độc lập đã đối chứng xác thực kết quả nghiên cứu có bình duyệt -> Independent evidence corroborated the peer-reviewed findings.",
                            },
                            "independent_practice": {
                                "title": "Đề xuất 2 câu hỏi tự kiểm chứng trước khi tin 1 tin nóng",
                                "task": "Viết 2 câu hỏi tiếng Anh kiểm tra một bài báo sức khỏe lan truyền, dùng 'peer-reviewed', 'corroborate' và 'sensationalize'.",
                                "self_check": ["Bạn đã tránh nhầm lẫn giữa 'corroborate' và 'collaborate' chưa?"],
                            },
                            "summary": [
                                "misinformation (vô tình sai) ≠ disinformation (cố ý lừa dối), confirmation bias (thiên kiến xác nhận), peer-reviewed (có bình duyệt khoa học), corroborate (đối chứng xác thực ≠ collaborate), sensationalize (giật gân hóa).",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp chủ đề truyền thông số B1 Unit 6 lên năng lực đánh giá bằng chứng báo chí & khoa học B2.",
                                "next": "Bài 7.2 làm chủ Bị động Tường thuật (Impersonal Reporting Passive) và Hedging học thuật.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U7.1] Chọn câu phân biệt ĐÚNG 'corroborate' và 'disinformation / misinformation':",
                                [
                                    "Unlike accidental misinformation, disinformation is spread deliberately, so journalists corroborate claims with independent evidence.",
                                    "Unlike accidental disinformation, misinformation is always deliberate, so journalists collaborate claims with blogs.",
                                    "Peer-reviewed scientific studies are viral blog articles endorsed by thousands of followers across social media platforms.",
                                    "Confirmation bias is an analytical habit that encourages readers to seek out challenging counter-evidence objectively.",
                                ],
                                "Unlike accidental misinformation, disinformation is spread deliberately, so journalists corroborate claims with independent evidence.",
                                "'disinformation' (có chủ đích) đối lập 'misinformation' (vô tình), và 'corroborate' (đối chứng xác thực, không phải 'collaborate').",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "[B2 U7.1] Điền 1 động từ nghĩa là 'đối chứng, xác thực bằng nguồn độc lập' (cẩn thận không nhầm với collaborate): 'Two independent laboratories were able to ____ the original climate data.'",
                                ["corroborate"],
                                "'corroborate' = xác thực/đối chứng bổ sung bằng bằng chứng độc lập.",
                                "11 chữ cái, bắt đầu bằng corr...",
                                10,
                            ),
                            _match(
                                "[B2 U7.1] Nối khái niệm năng lực truyền thông B2 với định nghĩa đúng:",
                                {
                                    "confirmation bias": "xu hướng chỉ tin thông tin khớp với niềm tin sẵn có",
                                    "peer-reviewed": "được chuyên gia độc lập cùng ngành bình duyệt trước khi đăng",
                                    "sensationalize": "thổi phồng, giật gân hóa tiêu đề để câu tương tác",
                                    "disinformation": "thông tin giả cố ý tạo ra nhằm đánh lừa",
                                },
                                "4 khái niệm này là nền tảng tư duy phản biện cho bài đọc và viết luận B2.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-l03-reporting-passive-structures",
                        "title": "Bài 7.2: Ngữ pháp — Bị động Tường thuật Học thuật (Impersonal Reporting Passive) & Ngôn ngữ Thận trọng (Hedging)",
                        "skill_focus": "grammar",
                        "objective": "Chuyển đổi và sử dụng chính xác 2 cấu trúc Bị động Tường thuật ('It is widely believed that...' và 'S is thought to V / to be V-ing / to have V3') kết hợp Academic Hedging.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Chuyển đổi nhuần nhuyễn giữa dạng chủ ngữ giả 'It is believed / reported / estimated that...' và dạng chủ ngữ thật 'S is believed / reported / expected to + V / to be + V-ing / to have + V3'.",
                                "Chọn đúng dạng nguyên mẫu sau 'is reported / believed': 'to V' (hiện tại/thường xuyên), 'to be V-ing' (đang diễn ra), 'to have V3' (đã xảy ra trong quá khứ!).",
                                "Áp dụng Academic Hedging (tend to, appear to, suggest that, largely, may well) để viết nhận định học thuật khách quan, tránh nói tuyệt đối hóa ('always / proves 100%').",
                            ],
                            "introduction": "Trong báo chí uy tín (BBC, Reuters) và bài luận học thuật B2–C1, người viết rất hiếm khi nói 'Everyone knows that fake news caused the panic' — thay vào đó, họ viết: 'Coordinated disinformation is widely believed to have fueled the panic.' Cấu trúc này vừa khách quan, vừa truyền tải độ chính xác thời gian cực cao!",
                            "grammar": [
                                {
                                    "title": "Impersonal Reporting Passive (It is said that / S is said to...) & Academic Hedging",
                                    "formula": "Dạng 1: It + is/was + believed/reported/estimated/claimed + that + S + V  |  Dạng 2: S + is/are + believed/reported/expected + to V (hiện tại/tương lai) / to be V-ing (đang diễn ra) / to have V3 (đã xảy ra quá khứ)",
                                    "explanation": "1) Dùng với các động từ tường thuật/nhận định khách quan: believe, report, estimate, expect, think, claim, allege, understand. 2) Ở Dạng 2 (Personal Reporting Passive), động từ nguyên mẫu phía sau phản ánh thời điểm của hành động được tường thuật: hiện tại/sự thật chung -> 'to V' ('is expected to grow'); đang diễn ra -> 'to be V-ing' ('is thought to be spreading'); ĐÃ xảy ra trước đó -> 'to have + V3' ('is reported to have reached two million users'). 3) Academic Hedging dùng động từ thận trọng (appear to, tend to, suggest that) và trạng từ giảm mức độ (widely, largely, potentially) để tránh khẳng định võ đoán.",
                                    "affirmative": "It is widely believed that early media-literacy courses help teenagers resist disinformation. / Early media-literacy courses are widely believed to help teenagers resist disinformation.",
                                    "negative": "The viral health claim is not thought to have been corroborated by any peer-reviewed journal.",
                                    "question": "How many users are estimated to have been affected by last month's data breach?",
                                    "comparison": "Hiện tại: 'The algorithm is thought to prioritize emotional posts.' (đang/luôn ưu tiên) vs. Quá khứ: 'The fake clip is reported to have been viewed three million times before removal.' (ĐÃ được xem 3 triệu lần trước khi gỡ!).",
                                    "usage": "Viết bài báo phân tích, báo cáo nghiên cứu, mở đầu luận điểm học thuật và diễn đạt số liệu ước tính.",
                                    "examples": [
                                        "It is estimated that over 60 percent of young adults encounter breaking news primarily on social apps.",
                                        "Confirmation bias is widely understood to influence how readers judge unfamiliar sources.",
                                        "The leaked report is alleged to have originated from an unverified forum post.",
                                        "Preliminary findings suggest that short fact-checking tips tend to reduce impulsive sharing.",
                                    ],
                                    "common_mistakes": [
                                        "Quên chuyển sang 'to have + V3' cho sự việc ĐÃ xảy ra trong quá khứ: ✗ 'The rumor is reported to start yesterday' -> ✓ 'The rumor is reported to have started yesterday'.",
                                        "Ghép nhầm 'that' vào Dạng 2: ✗ 'The study is believed that it shows...' -> ✓ 'It is believed that the study shows...' HOẶC 'The study is believed to show...'.",
                                        "Khái quát hóa quá đà trong văn học thuật ('Social media always destroys focus' -> ✓ 'Heavy social media use tends to disrupt focus').",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "Chuyển đổi 2 bước từ 'It is reported that...' sang 'S is reported to...'",
                                "steps": [
                                    "Bước 1: Đưa chủ ngữ trong mệnh đề 'that' lên đầu câu -> chia 'is/are + reported/believed/expected'.",
                                    "Bước 2: Kiểm tra thì động từ cũ: Hiện tại/tương lai -> 'to + V'; Đang tiếp diễn -> 'to be + V-ing'; Quá khứ/Hiện tại hoàn thành -> 'to have + V3' (bị động quá khứ: 'to have been + V3').",
                                ],
                                "worked_example": "It is reported that the video reached 2M views -> The video is reported to have reached 2M views.",
                            },
                            "independent_practice": {
                                "title": "Viết lại 3 câu báo chí bằng Personal Reporting Passive",
                                "task": "Chuyển sang 'S is/are + V3 + to...': (1) 'It is widely believed that peer review improves accuracy.' (2) 'It is estimated that the scam cost victims $2 million last year.' (3) 'It is thought that AI tools are changing journalism rapidly.'",
                                "self_check": ["Câu (2) đã dùng 'to have cost' và câu (3) đã dùng 'to be changing' chưa?"],
                            },
                            "summary": [
                                "It is widely believed/reported that + clause  ↔  S is widely believed/reported + to V / to be V-ing / to have V3.",
                                "Academic Hedging (tend to, appear to, suggest that, widely, largely) giúp lập luận B2 khách quan và khó bị bắt bẻ.",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng từ Passive Voice (B1 Unit 6 & B2 Unit 3) và Reporting Verbs (B2 Unit 4) lên cấu trúc Bị động Tường thuật học thuật chuẩn B2–C1!",
                                "next": "Bài 7.3 đọc bài phân tích phương pháp kiểm chứng tin tức 'Lateral Reading' của các chuyên gia kiểm chứng sự thật.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U7.2] Chuyển câu sau sang Bị động Tường thuật (Personal Reporting Passive) ĐÚNG hoàn toàn: 'It is reported that the fake news clip reached two million users last week.'",
                                [
                                    "The fake news clip is reported to have reached two million users last week.",
                                    "The fake news clip is reported to reach two million users last week.",
                                    "The fake news clip is reported that it reached two million users last week.",
                                    "The fake news clip reported to have reached two million users last week.",
                                ],
                                "The fake news clip is reported to have reached two million users last week.",
                                "Sự việc ĐÃ xảy ra trong quá khứ ('reached ... last week') -> dùng Perfect Infinitive 'to have reached'.",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "[B2 U7.2] Chọn câu sử dụng Academic Hedging và Reporting Passive ĐÚNG chuẩn học thuật:",
                                [
                                    "Confirmation bias is widely believed to influence how readers evaluate unfamiliar headlines.",
                                    "Confirmation bias is widely believed that it influences every single reader 100 percent of the time.",
                                    "The study is expected to has been changing public opinion next year.",
                                    "It is estimating that sensational headlines tend spreading faster.",
                                ],
                                "Confirmation bias is widely believed to influence how readers evaluate unfamiliar headlines.",
                                "'is widely believed to influence' (sự thật hiện tại) kết hợp 'widely' tạo giọng học thuật thận trọng chuẩn B2.",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "[B2 U7.2] Hoàn thành Bị động Tường thuật quá khứ dạng bị động (4 từ cách nhau 1 dấu cách, dùng cấu trúc 'to have been + V3'): 'The leaked document is believed ____ ____ ____ ____ (fabricate) using AI tools.'",
                                ["to have been fabricated"],
                                "Hành động bị động ĐÃ xảy ra trong quá khứ: 'to have been + V3 (fabricated)'.",
                                "to + have + been + V3",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u7-l3-lateral-reading-factchecking-reading",
                        "title": "Bài 7.3: Đọc hiểu — 'Đọc Ngang' (Lateral Reading): Bí quyết Kiểm chứng Tin tức của Chuyên gia",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài nghiên cứu truyền thông bậc B2 (~255 từ), đối chiếu chiến lược 'vertical reading' của người dùng phổ thông với 'lateral reading' của chuyên gia kiểm chứng sự thật.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Phân tích nghiên cứu thực nghiệm trong bài đọc (Stanford study) và phân biệt hai phương pháp đọc kiểm chứng.",
                                "Nhận diện ngôn ngữ học thuật (Reporting Passive & Hedging) được tác giả dùng để trình bày kết quả nghiên cứu.",
                            ],
                            "introduction": "Khi gặp một trang web có giao diện cực kỳ chuyên nghiệp và trích dẫn đầy số liệu, bạn làm gì để kiểm tra độ tin cậy? Nghiên cứu của Đại học Stanford phát hiện ngay cả giáo sư lịch sử cũng bị lừa nếu chỉ đọc kỹ trang đó — còn chuyên gia kiểm chứng thì làm ngược lại hoàn toàn!",
                            "reading": {
                                "title": "Leave the Page: Why Fact-Checkers Read Laterally Instead of Vertically",
                                "text": "When encountering an unfamiliar website that makes a bold scientific or political claim, most educated readers are trained to examine the page closely—checking whether the layout looks professional, reading the 'About Us' tab, and scanning for impressive footnotes. Yet a landmark Stanford University study found that this 'vertical reading' strategy often fails dramatically. Even trained academics were misled by polished websites that appeared authoritative on the surface.\n\nProfessional fact-checkers, by contrast, behaved completely differently. Within seconds of landing on an unknown article, they left the page entirely, opened new browser tabs, and searched for what independent, reliable outlets said about the organization behind the site. This habit—known as 'lateral reading'—is widely believed to be the single most effective defense against coordinated disinformation. Rather than trusting a source's own description of itself, lateral readers ask three rapid questions: Who funds this site? What is the evidence? And do peer-reviewed studies or other reputable newsrooms corroborate the claim?\n\nTeaching lateral reading appears to pay off quickly. In classroom trials, high school and university students who spent just two hours practicing lateral reading were reported to have doubled their accuracy in spotting sensationalized or biased articles compared with peers who relied on vertical checklists. Overcoming confirmation bias is never effortless, yet simply pausing to open a second tab tends to protect readers far better than judging a website by its polished cover.",
                                "translation": "Khi bắt gặp một trang web lạ đưa ra tuyên bố khoa học hoặc chính trị táo bạo, hầu hết độc giả có học thức thường được dạy phải xem xét kỹ trang đó — kiểm tra giao diện có chuyên nghiệp không, đọc mục 'Về chúng tôi' và rà soát các chú thích ấn tượng. Thế nhưng một nghiên cứu bước ngoặt của Đại học Stanford phát hiện chiến lược 'đọc dọc' (vertical reading) này thường thất bại nặng nề. Ngay cả các học giả được đào tạo bài bản cũng bị đánh lừa bởi những trang web trau chuốt trông có vẻ uy tín bề ngoài.\n\nNgược lại, các chuyên gia kiểm chứng sự thật chuyên nghiệp hành xử hoàn toàn khác. Chỉ trong vài giây sau khi mở một bài viết lạ, họ lập tức rời khỏi trang đó, mở các thẻ trình duyệt mới và tìm xem các cơ quan báo chí độc lập, đáng tin cậy nói gì về tổ chức đứng sau trang web kia. Thói quen này — gọi là 'đọc ngang' (lateral reading) — được tin rộng rãi là lá chắn hiệu quả nhất chống lại thông tin giả có tổ chức. Thay vì tin vào lời tự giới thiệu của chính nguồn đó, người đọc ngang đặt nhanh ba câu hỏi: Ai tài trợ cho trang này? Bằng chứng là gì? Và liệu các nghiên cứu có bình duyệt hoặc tòa soạn uy tín khác có đối chứng xác thực tuyên bố đó không?\n\nDạy kỹ thuật đọc ngang dường như mang lại hiệu quả nhanh chóng. Trong các thử nghiệm lớp học, học sinh trung học và sinh viên đại học chỉ dành hai giờ thực hành đọc ngang được báo cáo là đã tăng gấp đôi độ chính xác khi phát hiện bài viết giật gân hoặc thiên kiến so với nhóm dùng bảng kiểm tra đọc dọc. Vượt qua thiên kiến xác nhận chưa bao giờ dễ dàng, nhưng chỉ cần dừng lại mở thêm một thẻ trình duyệt thứ hai có xu hướng bảo vệ người đọc tốt hơn nhiều so với việc đánh giá một trang web qua lớp vỏ bóng bẩy của nó.",
                                "key_vocabulary": [
                                    {"word": "landmark study", "meaning": "nghiên cứu mang tính bước ngoặt"},
                                    {"word": "polished / authoritative", "meaning": "trau chuốt bóng bẩy / có vẻ uy tín chuyên môn"},
                                    {"word": "lateral reading", "meaning": "kỹ thuật đọc ngang (mở tab mới kiểm tra uy tín nguồn từ bên ngoài)"},
                                    {"word": "pay off", "meaning": "mang lại kết quả xứng đáng"},
                                ],
                                "strategy_tips": [
                                    "Đối chiếu trực tiếp 'vertical reading' (ở yên trên trang, đọc About Us & giao diện -> dễ bị lừa) vs. 'lateral reading' (mở tab mới kiểm tra từ bên ngoài -> tăng gấp đôi độ chính xác).",
                                ],
                                "comprehension_questions": [
                                    "Why did vertical reading fail even for trained academics in the Stanford study?",
                                    "What three rapid questions do lateral readers ask after opening new browser tabs?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Áp dụng ngay kỹ thuật Lateral Reading trong 30 giây",
                                "steps": [
                                    "Bước 1: Đừng chỉ đọc mục 'About Us' trên chính trang lạ đó!",
                                    "Bước 2: Mở tab mới tìm '[Tên tổ chức/tác giả] + review / funding / credibility'.",
                                    "Bước 3: Tìm xem có ít nhất 2 nguồn độc lập hoặc nghiên cứu peer-reviewed đối chứng (corroborate) không.",
                                ],
                                "worked_example": "Câu Reporting Passive quá khứ trong bài: 'students... were reported to have doubled their accuracy'.",
                            },
                            "independent_practice": {
                                "title": "Giải thích kỹ thuật Lateral Reading trong 2 câu B2",
                                "task": "Dùng 'is widely believed to...' và 'tends to...' để giải thích vì sao đọc ngang hiệu quả hơn đọc dọc.",
                                "self_check": ["Bạn đã sử dụng ngôn ngữ thận trọng học thuật (hedging) thay vì khẳng định 100% võ đoán chưa?"],
                            },
                            "summary": [
                                "Đọc ngang (mở tab kiểm chứng từ nguồn độc lập bên ngoài) vượt trội hoàn toàn so với đánh giá giao diện bề ngoài ('đọc dọc') trong việc chống disinformation.",
                            ],
                            "knowledge_connection": {
                                "previous": "Ứng dụng trọn vẹn từ vựng Unit 7.1 (disinformation, peer-reviewed, corroborate, confirmation bias) và Reporting Passive + Hedging Unit 7.2.",
                                "next": "Bài 7.4 luyện nghe cuộc trò chuyện giải mã một tiêu đề y tế bị báo mạng giật gân hóa.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U7.3] Theo nghiên cứu của Đại học Stanford, chiến lược 'lateral reading' (đọc ngang) khác với 'vertical reading' ở điểm nào?",
                                [
                                    "Lateral readers quickly leave the unfamiliar page and open new tabs to check what independent sources say about it.",
                                    "Lateral readers spend more time checking the website's logo, fonts, and 'About Us' page.",
                                    "Lateral readers restrict their research strictly to printed legacy newspapers rather than evaluating online articles.",
                                    "Lateral readers judge a website's trustworthiness rapidly from its polished layout and first visual impression.",
                                ],
                                "Lateral readers quickly leave the unfamiliar page and open new tabs to check what independent sources say about it.",
                                "Đoạn 2 nêu rõ: chuyên gia kiểm chứng rời trang lạ ngay trong vài giây, mở tab mới kiểm tra từ các nguồn độc lập bên ngoài.",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B2 U7.3] Kết quả thử nghiệm lớp học ở đoạn 3 cho thấy điều gì về học sinh/sinh viên thực hành đọc ngang trong hai giờ?",
                                [
                                    "They were reported to have doubled their accuracy in spotting sensationalized or biased articles.",
                                    "They completely eliminated personal confirmation bias across every academic discipline and social media feed.",
                                    "They scored significantly lower than control-group peers who relied on traditional vertical website checklists.",
                                    "They concluded that online science reporting was too unreliable and stopped reading peer-reviewed journals.",
                                ],
                                "They were reported to have doubled their accuracy in spotting sensationalized or biased articles.",
                                "Đoạn 3 nêu rõ: 'students who spent just two hours practicing lateral reading were reported to have doubled their accuracy'.",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "[B2 U7.3] Trong nghiên cứu của Stanford, các học giả được đào tạo bài bản không bao giờ bị đánh lừa bởi các trang web có giao diện trau chuốt.",
                                False,
                                "Sai — đoạn 1 nêu: 'Even trained academics were misled by polished websites that appeared authoritative on the surface.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u7-l4-factcheck-podcast-listening",
                        "title": "Bài 7.4: Luyện nghe — Podcast Giải mã Tin tức: Khi Tiêu đề Sức khỏe Giật gân Bóp méo Nghiên cứu",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu podcast khoa học phân tích một tiêu đề lan truyền sai lệch, phân biệt kết quả thật của nghiên cứu gốc (mẫu nhỏ trên chuột) với tiêu đề giật gân của trang mạng.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Nghe nhận diện 3 lỗi bóp méo khoa học phổ biến: phóng đại cỡ mẫu nhỏ, nhầm tương quan với nhân quả (correlation vs. causation), bỏ qua tài trợ thương mại.",
                                "Nghe hiểu chính xác Reporting Passive & Hedging trong đối thoại phân tích bằng chứng.",
                            ],
                            "introduction": "Bạn từng thấy tiêu đề kiểu 'Thức uống X giúp tăng trí nhớ 200% chỉ sau một tuần!' chưa? Hãy nghe bác sĩ Khoa và biên tập viên Linh thực hành 'đọc ngang' để giải mã một tin sức khỏe đang lan truyền chóng mặt!",
                            "listening": _b2_listening(
                                "Biên tập viên Linh và bác sĩ y tế công cộng Khoa phân tích một bài viết lan truyền tuyên bố 'loại trà thảo mộc mới giúp tăng trí nhớ tức thì'.",
                                "Linh: Welcome to Fact Check Weekly! Over the past three days, a viral post claiming that 'purple berry tea doubles exam memory in seven days' is reported to have been shared over four hundred thousand times. Dr. Khoa, you tracked down the original paper—what did it actually say?\nDr. Khoa: This is a textbook case of how preliminary science gets sensationalized. When I practiced lateral reading and opened the actual study, three red flags appeared immediately. First, the study wasn't even conducted on human students—it was a tiny lab trial on thirty elderly mice!\nLinh: Wait—so headlines turned a mouse trial into exam advice for teenagers?\nDr. Khoa: Exactly! Second, the paper hasn't been peer-reviewed yet; it was uploaded as an early preprint, and no independent university has corroborated the results. Third, the research is disclosed at the bottom to have been funded by a beverage company that happens to sell purple berry extract.\nLinh: That explains why the viral headline left out all the details! So what should listeners remember when reading dramatic health headlines?\nDr. Khoa: Always watch out for absolute words like 'cures' or 'doubles.' Genuine science tends to use cautious hedging—phrases like 'preliminary evidence suggests'—and always asks about sample size, peer review, and who funded the study.",
                                "Linh: Chào mừng đến với Fact Check Weekly! Trong ba ngày qua, một bài đăng lan truyền tuyên bố 'trà quả mọng tím tăng gấp đôi trí nhớ thi cử trong bảy ngày' được báo cáo là đã được chia sẻ hơn bốn trăm nghìn lần. Bác sĩ Khoa ơi, anh đã lần ra bài nghiên cứu gốc — nó thực sự nói gì ạ?\nBS. Khoa: Đây là ví dụ sách giáo khoa về việc khoa học sơ bộ bị giật gân hóa ra sao. Khi tôi áp dụng đọc ngang và mở bài nghiên cứu gốc, ba dấu hiệu cảnh báo lập tức hiện ra. Thứ nhất, nghiên cứu thậm chí không tiến hành trên học sinh con người — đó chỉ là một thử nghiệm phòng lab nhỏ trên ba mươi con chuột lớn tuổi!\nLinh: Khoan đã — vậy các tiêu đề đã biến một thí nghiệm trên chuột thành lời khuyên ôn thi cho thanh thiếu niên sao?\nBS. Khoa: Chính xác! Thứ hai, bài báo thậm chí chưa qua bình duyệt khoa học; nó chỉ được đăng dưới dạng bản thảo sơ bộ và chưa có trường đại học độc lập nào đối chứng kết quả. Thứ ba, phần cuối bài nghiên cứu có công khai rằng nó được tài trợ bởi một công ty đồ uống tình cờ lại đang bán chiết xuất quả mọng tím.\nLinh: Thảo nào tiêu đề lan truyền lờ đi hết các chi tiết đó! Vậy thính giả nên nhớ điều gì khi đọc những tiêu đề sức khỏe gây sốc?\nBS. Khoa: Luôn cảnh giác với các từ tuyệt đối như 'chữa khỏi hoàn toàn' hay 'tăng gấp đôi'. Khoa học chân chính có xu hướng dùng ngôn ngữ thận trọng — những cụm như 'bằng chứng sơ bộ gợi ý rằng' — và luôn hỏi về cỡ mẫu, bình duyệt và ai là người tài trợ nghiên cứu.",
                                [
                                    "a textbook case (một ví dụ điển hình như sách giáo khoa)",
                                    "tracked down the original paper (lần tìm ra bài nghiên cứu gốc)",
                                    "early preprint (bản thảo công bố sớm chưa qua bình duyệt)",
                                    "sample size (cỡ mẫu nghiên cứu)",
                                ],
                                "Lập nhanh danh sách 3 dấu hiệu cảnh báo (3 red flags) BS. Khoa tìm ra: (1) 30 con chuột già chứ không phải sinh viên; (2) Chưa peer-reviewed / chưa corroborate; (3) Được tài trợ bởi công ty bán chiết xuất quả mọng tím.",
                            ),
                            "guided_practice": {
                                "title": "Bộ kiểm tra 3 câu hỏi cho mọi tin khoa học lan truyền",
                                "steps": [
                                    "1. Đối tượng & cỡ mẫu: Thử nghiệm trên người hay chuột? Mẫu lớn hay nhỏ?",
                                    "2. Bình duyệt & đối chứng: Đã peer-reviewed chưa? Có nhóm độc lập nào corroborate chưa?",
                                    "3. Xung đột lợi ích: Ai tài trợ (funded by)?",
                                ],
                                "worked_example": "Câu Reporting Passive trong bài: 'is reported to have been shared' & 'is disclosed... to have been funded'.",
                            },
                            "independent_practice": {
                                "title": "Viết 2 câu giải mã tin giả bằng Reporting Passive & Hedging",
                                "task": "Tóm tắt phát hiện của BS. Khoa bằng 1 câu 'is disclosed to have been funded by...' và 1 câu 'Genuine science tends to...'.",
                                "self_check": ["Bạn đã chia đúng bị động quá khứ nguyên mẫu 'to have been + V3' chưa?"],
                            },
                            "summary": [
                                "Khoa học chân chính luôn thận trọng (hedging), minh bạch cỡ mẫu, bình duyệt và nguồn tài trợ; tiêu đề câu view thường dùng từ tuyệt đối hóa ('doubles', 'miracle cure').",
                            ],
                            "knowledge_connection": {
                                "previous": "Luyện nghe trực tiếp tất cả thuật ngữ Unit 7.1–7.3 và cấu trúc 'to have been + V3' trong phân tích báo chí thật.",
                                "next": "Bài 7.5 thực hành Nói phản biện tin tức & Viết bài Phân tích Năng lực Truyền thông (Media Literacy Essay) 185 từ.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U7.4] Đâu KHÔNG PHẢI là một trong ba dấu hiệu cảnh báo mà BS. Khoa phát hiện khi kiểm tra bài nghiên cứu gốc về 'trà quả mọng tím'?",
                                [
                                    "The study proved that four hundred thousand teenagers doubled their exam scores.",
                                    "The experiment was actually a tiny lab trial on thirty elderly mice, not human students.",
                                    "The paper was an early preprint that had not been peer-reviewed or corroborated.",
                                    "The study was funded by a beverage company selling purple berry extract.",
                                ],
                                "The study proved that four hundred thousand teenagers doubled their exam scores.",
                                "400.000 là số lượt CHIA SẺ bài đăng lan truyền, không phải cỡ mẫu sinh viên; thí nghiệm gốc chỉ làm trên 30 con chuột già!",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B2 U7.4] Theo BS. Khoa, dấu hiệu ngôn ngữ nào thường phân biệt khoa học chân chính với tiêu đề giật gân?",
                                [
                                    "Genuine science uses cautious hedging like 'preliminary evidence suggests' instead of absolute promises like 'cures' or 'doubles'.",
                                    "Genuine scientific reporting guarantees 100 percent universal clinical cures within a single seven-day trial window.",
                                    "Genuine scientific articles deliberately omit institutional funding sources and author affiliations to appear neutral.",
                                    "Genuine scientific publications avoid disclosing participant sample sizes or study limitations so headlines stay clear.",
                                ],
                                "Genuine science uses cautious hedging like 'preliminary evidence suggests' instead of absolute promises like 'cures' or 'doubles'.",
                                "BS. Khoa nhấn mạnh: 'Genuine science tends to use cautious hedging—phrases like preliminary evidence suggests'.",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "[B2 U7.4] Nghiên cứu gốc về trà quả mọng tím đã được bình duyệt (peer-reviewed) và xác thực bởi nhiều trường đại học độc lập.",
                                False,
                                "Sai — BS. Khoa nêu rõ: 'the paper hasn't been peer-reviewed yet; it was uploaded as an early preprint, and no independent university has corroborated the results.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u7-l5-media-literacy-speaking-writing",
                        "title": "Bài 7.5: Nói & Viết — Đánh giá Nguồn tin Phản biện & Viết Bài Phân tích Chống Tin giả (Essay 185 từ)",
                        "skill_focus": "mixed",
                        "objective": "Trình bày nhận định thận trọng, có dẫn chứng khi thảo luận tin giả và viết bài phân tích chuẩn B2 (175–205 từ) ứng dụng nhuần nhuyễn Impersonal Reporting Passive & Academic Hedging.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Thay thế các nhận định cảm tính/tuyệt đối bằng ngôn ngữ đánh giá thận trọng (hedging) và Bị động Tường thuật trong nói & viết học thuật.",
                                "Viết bài phân tích (Analytical Essay) đề xuất giải pháp nâng cao năng lực truyền thông cho giới trẻ.",
                            ],
                            "introduction": "Sử dụng Impersonal Reporting Passive ('is widely believed to...', 'is reported to have...') kết hợp Academic Hedging ('tend to', 'suggest that') là bước nhảy quyết định giúp bài viết của bạn đạt giọng văn báo chí & đại học chuẩn B2!",
                            "speaking": {
                                "topic": "Thảo luận: 'Các trường trung học và đại học có nên bắt buộc dạy môn Năng lực Truyền thông (Media Literacy) như một kỹ năng cốt lõi không?'",
                                "scenario": "Phần thảo luận học thuật chuẩn B2 về giáo dục tư duy phản biện thời đại số.",
                                "useful_phrases": [
                                    "Lateral reading is widely believed to be far more effective than judging a website by its appearance.",
                                    "Preliminary classroom studies suggest that even brief training tends to double fact-checking accuracy.",
                                    "Coordinated disinformation is estimated to reach millions of users within hours unless readers pause to corroborate claims.",
                                    "While platform regulation plays an important role, equipping young readers to recognize confirmation bias appears equally essential.",
                                ],
                                "prompts": [
                                    "Explain why traditional 'vertical' reading checklists are no longer enough.",
                                    "Use one Reporting Passive sentence and two hedging expressions.",
                                    "Describe two habits a media-literacy course should teach.",
                                ],
                                "sample_dialogue": [
                                    "Examiner: Should media literacy be taught as a mandatory subject in schools?",
                                    "Candidate: Yes, I believe it has become as essential as basic math or reading. Young people are estimated to encounter most breaking news on social feeds, where sensationalized headlines tend to travel faster than peer-reviewed facts.",
                                    "Examiner: What should such a class focus on?",
                                    "Candidate: Rather than asking students to memorize lists of 'bad websites,' schools should teach practical lateral reading—opening a second tab to check who funds a source, whether independent outlets corroborate the claim, and how confirmation bias shapes our reactions.",
                                ],
                                "pronunciation_focus": "Phát âm chuẩn các từ học thuật khó: cor-ROB-o-rate (/kəˈrɑː.bə.reɪt/), sen-SA-tion-al-ize, LAT-er-al, peer-re-VIEWED.",
                                "tips": "Tập thói quen thay 'always / never / proves' bằng 'tends to / appears to / suggests' — điểm học thuật của bạn sẽ tăng ngay lập tức!",
                            },
                            "writing": {
                                "task": "Viết bài phân tích học thuật (175–205 từ) trả lời câu hỏi: 'Why does misinformation spread so rapidly online, and how can education help citizens evaluate evidence more critically?' — sử dụng ít nhất 2 câu Reporting Passive và 3 cụm Academic Hedging.",
                                "word_count_target": "175–205 từ",
                                "structure_guide": [
                                    "Đoạn 1 — Mở bài (2–3 câu): Giới thiệu tầm quan trọng của media literacy bằng Reporting Passive ('It is widely recognized that...').",
                                    "Đoạn 2 — Nguyên nhân (4–5 câu): Sự kết hợp giữa thuật toán ưu tiên cảm xúc, tiêu đề sensationalized và thiên kiến xác nhận (confirmation bias).",
                                    "Đoạn 3 — Vai trò giáo dục (4–5 câu): Dạy kỹ thuật lateral reading, kiểm tra peer-reviewed sources & nguồn tài trợ (dùng 'were reported to have...').",
                                    "Đoạn 4 — Kết bài (2 câu): Khẳng định giáo dục phản biện song hành cùng quy định nền tảng là lá chắn bền vững nhất.",
                                ],
                                "checklist": [
                                    "Có ít nhất 2 câu Bị động Tường thuật (1 câu dạng 'It is ... that' và 1 câu dạng 'S is ... to / to have V3')?",
                                    "Có ít nhất 3 cụm Hedging (widely, tend to, appear to, suggest that, largely)?",
                                    "Có từ vựng Unit 7 (disinformation, confirmation bias, peer-reviewed, corroborate, sensationalize)?",
                                ],
                                "sample_answer": "It is widely recognized that misleading health claims and coordinated disinformation now spread faster than ever across digital platforms. Understanding why false stories go viral—and how education can counter them—has become an urgent civic priority.\n\nTwo forces largely explain this rapid spread. First, social media algorithms tend to amplify sensationalized headlines that trigger anger or surprise, often distorting tiny preliminary trials into miraculous claims. Second, confirmation bias appears to make even educated readers accept weak arguments that match their existing beliefs, particularly when a website looks polished on the surface.\n\nFortunately, targeted education offers practical protection. Rather than relying on surface-level checklists, schools should teach 'lateral reading'—leaving an unfamiliar page immediately to check who funds the outlet and whether peer-reviewed research or independent newsrooms corroborate the claim. In Stanford classroom trials, students trained for just two hours were reported to have doubled their accuracy in identifying biased sources.\n\nWhile platform accountability remains vital, equipping citizens with lateral reading habits is widely believed to be our most durable defense against online manipulation. Embedding practical verification workshops across schools and public libraries can turn passive scrolling into disciplined civic inquiry.",
                                "sample_vi": "Người ta công nhận rộng rãi rằng các tuyên bố sức khỏe sai lệch và thông tin giả có tổ chức hiện lan truyền nhanh hơn bao giờ hết trên các nền tảng số. Hiểu vì sao tin sai lan truyền chóng mặt — và giáo dục có thể ứng phó thế nào — đã trở thành một ưu tiên công dân cấp bách.\n\nHai động lực phần lớn giải thích tốc độ lan truyền này. Thứ nhất, thuật toán mạng xã hội có xu hướng khuếch đại các tiêu đề giật gân kích thích sự phẫn nộ hoặc bất ngờ, thường bóp méo những thử nghiệm sơ bộ nhỏ thành tuyên bố thần kỳ. Thứ hai, thiên kiến xác nhận dường như khiến ngay cả độc giả có học thức dễ chấp nhận lập luận yếu ớt khớp với niềm tin sẵn có của họ, đặc biệt khi một trang web có bề ngoài trau chuốt.\n\nMay mắn thay, giáo dục có định hướng mang lại sự bảo vệ thiết thực. Thay vì dựa vào bảng kiểm tra bề mặt, trường học nên dạy kỹ thuật 'đọc ngang' — rời khỏi trang lạ ngay lập tức để kiểm tra ai tài trợ cho cơ quan đó và liệu nghiên cứu bình duyệt hay tòa soạn độc lập có đối chứng tuyên bố ấy không. Trong các thử nghiệm lớp học của Stanford, sinh viên được đào tạo chỉ hai giờ được báo cáo là đã tăng gấp đôi độ chính xác khi nhận diện nguồn thiên kiến.\n\nDù trách nhiệm của các nền tảng vẫn thiết yếu, việc trang bị cho công dân thói quen đọc ngang được tin rộng rãi là lá chắn bền vững nhất chống lại sự thao túng trực tuyến.",
                                "common_errors": [
                                    "Dùng ngôn ngữ quá cực đoan ('All websites lie', 'Media literacy solves 100% of fake news') thay vì Hedging chuẩn học thuật.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Nâng cấp 2 câu tuyệt đối hóa sang Academic Hedging",
                                "steps": [
                                    "Tuyệt đối hóa: 'Social media always causes misinformation.' -> Hedging B2: 'Social media algorithms tend to amplify sensationalized claims.'",
                                    "Tuyệt đối hóa: 'Everyone knows lateral reading works.' -> Reporting Passive: 'Lateral reading is widely believed to be an effective defense.'",
                                ],
                                "worked_example": "Hedging không làm lập luận yếu đi — ngược lại, nó khiến lập luận chặt chẽ và có độ tin cậy khoa học cao hơn!",
                            },
                            "independent_practice": {
                                "title": "Viết bài phân tích Media Literacy 185 từ của bạn",
                                "task": "Soạn đủ 4 đoạn theo structure_guide và rà soát checklist Reporting Passive + Hedging.",
                                "self_check": ["Đoạn văn đã có cả dạng 'It is ... that' và 'S is ... to / to have V3' chưa?"],
                            },
                            "summary": [
                                "Bị động Tường thuật + Academic Hedging tạo nên chuẩn mực văn phong phân tích học thuật của CEFR B2.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng kết toàn bộ Unit 7 về Năng lực Truyền thông & Đánh giá Bằng chứng.",
                                "next": "Hoàn thành Unit 7 Assessment rồi chuyển sang Unit 8 về Giáo dục Đại học, Tự học Suốt đời & Cấu trúc Nhấn mạnh (Cleft Sentences & Inversion)!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U7.5] Câu nào kết hợp Reporting Passive & Academic Hedging ĐÚNG chuẩn viết học thuật B2?",
                                [
                                    "Students trained in lateral reading were reported to have doubled their accuracy, suggesting that brief workshops tend to pay off.",
                                    "Students trained in lateral reading were reported that they doubled accuracy, proving workshops always work 100%.",
                                    "Lateral reading across independent tabs is widely believing to collaborate sensational and biased news claims.",
                                    "It is widely estimate by researchers that confirmation bias never affects experienced or highly educated academics.",
                                ],
                                "Students trained in lateral reading were reported to have doubled their accuracy, suggesting that brief workshops tend to pay off.",
                                "'were reported to have doubled' + hedging 'suggesting that ... tend to' hoàn hảo về ngữ pháp lẫn phong cách học thuật.",
                                "grammar_practice",
                                10,
                            ),
                            _order(
                                "[B2 U7.5] Sắp xếp thành câu Bị động Tường thuật chuẩn B2:",
                                ["Lateral", "reading", "is", "widely", "believed", "to", "reduce", "online", "manipulation."],
                                "Personal Reporting Passive: 'S + is widely believed + to V'.",
                                15,
                            ),
                            _fill(
                                "[B2 U7.5] Điền 1 động từ hedging (thay cho 'always') trong văn học thuật: 'Sensationalized headlines ____ to travel faster than peer-reviewed reports.'",
                                ["tend", "appear"],
                                "'tend to + V' (có xu hướng) hoặc 'appear to + V' (dường như) là hai động từ hedging kinh điển bậc B2.",
                                "4 chữ cái, bắt đầu bằng t (có xu hướng)",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B2 Unit 7 Assessment] Chuyển câu sau sang Personal Reporting Passive ĐÚNG: 'It is alleged that the company funded the biased report last year.'",
                        [
                            "The company is alleged to have funded the biased report last year.",
                            "The company is alleged to fund the biased report last year.",
                            "The company is alleged that it funded the biased report last year.",
                            "The company alleged to have funded the biased report last year.",
                        ],
                        "The company is alleged to have funded the biased report last year.",
                        "Hành động tài trợ đã xảy ra trong quá khứ ('funded ... last year') -> 'is alleged to have funded'.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[B2 Unit 7 Assessment] Chọn câu sử dụng thuật ngữ năng lực truyền thông ĐÚNG chuẩn:",
                        [
                            "Lateral reading helps readers overcome confirmation bias by checking whether peer-reviewed studies corroborate sensational claims.",
                            "Vertical reading means leaving an unfamiliar website immediately to search other tabs.",
                            "Online disinformation is always shared unintentionally by sincere readers without any deliberate intent to mislead.",
                            "Independent university labs collaborated the original clinical study by verifying its methodology and sponsor list.",
                        ],
                        "Lateral reading helps readers overcome confirmation bias by checking whether peer-reviewed studies corroborate sensational claims.",
                        "Khớp chính xác 4 khái niệm cốt lõi của Unit 7 (lateral reading, confirmation bias, peer-reviewed, corroborate).",
                        "vocabulary_practice",
                        15,
                    ),
                    _fill(
                        "[B2 Unit 7 Assessment] Điền 3 từ (cách nhau 1 dấu cách): 'Over four hundred thousand users are estimated ____ ____ ____ (to / have / share) the viral post.'",
                        ["to have shared"],
                        "Sự việc đã hoàn tất trong quá khứ -> Perfect Infinitive 'to have shared'.",
                        "to + have + V3",
                        15,
                    ),
                    _tf(
                        "[B2 Unit 7 Assessment] Trong văn viết học thuật B2, việc sử dụng Academic Hedging ('tend to', 'suggest that', 'largely') làm cho lập luận thiếu chuyên nghiệp và nên thay hết bằng 'always' hoặc 'proves 100%'.",
                        False,
                        "Sai — Academic Hedging là tiêu chuẩn quan trọng giúp bài viết học thuật khách quan, chính xác theo bằng chứng và không bị bắt bẻ vì khái quát hóa quá đà.",
                        15,
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 8: HIGHER EDUCATION, RESEARCH & LIFELONG LEARNING
            # -----------------------------------------------------------------
            {
                "title": "Unit 8: Higher Education, Research & Lifelong Learning",
                "description": "Từ vựng tự học suốt đời – tái đào tạo kỹ năng và làm chủ Câu chẻ nhấn mạnh (Cleft Sentences: What... is / It is... that) cùng Đảo ngữ Phủ định/Hạn chế (Not only did..., Rarely have...).",
                "lessons": [
                    {
                        "slug": "en-b2-u8-l1-lifelong-learning-vocab",
                        "title": "Bài 8.1: Học tập Suốt đời, Tái đào tạo Kỹ năng (Reskilling) & Tư duy Độc lập",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 5 khái niệm giáo dục hiện đại bậc B2 (lifelong learning, upskill / reskill, curriculum, interdisciplinary, intrinsic motivation).",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt chuẩn xác 'upskilling' (nâng cấp kỹ năng trong ngành hiện tại) với 'reskilling' (học kỹ năng mới để chuyển sang vai trò/ngành mới).",
                                "Sử dụng từ vựng học thuật giáo dục bậc B2: interdisciplinary, lifelong learning, intrinsic motivation, obsolete.",
                            ],
                            "introduction": "Trong thời đại công nghệ thay đổi từng năm, học xong đại học không còn là điểm kết thúc của việc học. Unit 8 trang bị ngôn ngữ học thuật để bạn bàn về học tập suốt đời (lifelong learning), tái đào tạo (reskilling) và giáo dục liên ngành (interdisciplinary).",
                            "vocabulary": [
                                {
                                    "word": "upskill / reskill",
                                    "reading": "/ˈʌp.skɪl/ — /ˌriːˈskɪl/",
                                    "pos": "verb",
                                    "meaning": "nâng cao kỹ năng trong nghề hiện tại / tái đào tạo để chuyển sang vai trò hoặc ngành mới",
                                    "example": "Employers are funding micro-courses so mid-career staff can upskill in data literacy or reskill into digital roles.",
                                    "example_vi": "Các nhà tuyển dụng đang tài trợ khóa học ngắn để nhân sự giữa sự nghiệp nâng cấp kỹ năng dữ liệu hoặc chuyển đổi sang vai trò số.",
                                    "collocations": ["upskill employees", "reskilling program", "continuous upskilling"],
                                    "context": "Cặp từ thời sự cực hay gặp trong báo cáo kinh tế – giáo dục (World Economic Forum, UNESCO).",
                                    "common_mistake": "Dùng lẫn hai từ mà không phân biệt nâng cấp cùng nghề (upskill) vs. chuyển sang nghề mới (reskill).",
                                },
                                {
                                    "word": "interdisciplinary",
                                    "reading": "/ˌɪn.tɚˈdɪs.ə.plə.ner.i/",
                                    "pos": "adjective",
                                    "meaning": "liên ngành (kết hợp kiến thức và phương pháp từ nhiều lĩnh vực khác nhau)",
                                    "example": "Solving climate change requires interdisciplinary teams combining engineering, economics, and public policy.",
                                    "example_vi": "Giải quyết biến đổi khí hậu đòi hỏi các nhóm liên ngành kết hợp kỹ thuật, kinh tế và chính sách công.",
                                    "collocations": ["interdisciplinary research", "interdisciplinary approach", "interdisciplinary degree"],
                                    "context": "Tính từ học thuật cực mạnh cho bài luận đại học và nghiên cứu.",
                                    "common_mistake": "Quên tiền tố 'inter-' (giữa các ngành) -> nhầm với 'disciplinary' (mang tính kỷ luật!).",
                                },
                                {
                                    "word": "intrinsic motivation",
                                    "reading": "/ɪnˈtrɪn.zɪk ˌmoʊ.təˈveɪ.ʃən/",
                                    "pos": "noun phrase (uncountable)",
                                    "meaning": "động lực nội tại (học vì tò mò, đam mê và ý nghĩa tự thân, không chỉ vì điểm số hay thưởng phạt)",
                                    "example": "Learners driven by intrinsic motivation tend to keep studying long after exams finish.",
                                    "example_vi": "Người học được thúc đẩy bởi động lực nội tại có xu hướng tiếp tục học rất lâu sau khi kỳ thi kết thúc.",
                                    "collocations": ["foster intrinsic motivation", "extrinsic motivation (động lực bên ngoài)"],
                                    "context": "Đối lập với 'extrinsic motivation' (động lực bên ngoài: tiền thưởng, điểm số, áp lực).",
                                    "common_mistake": "Nhầm 'intrinsic' (bên trong) với 'extrinsic' (bên ngoài).",
                                },
                                {
                                    "word": "obsolete",
                                    "reading": "/ˌɑːb.səˈliːt/",
                                    "pos": "adjective",
                                    "meaning": "lỗi thời, không còn được sử dụng vì có giải pháp mới thay thế",
                                    "example": "Technical tools can become obsolete within five years, whereas critical thinking stays valuable for life.",
                                    "example_vi": "Công cụ kỹ thuật có thể lỗi thời trong vòng năm năm, trong khi tư duy phản biện giữ giá trị suốt đời.",
                                    "collocations": ["become / render obsolete", "obsolete skills"],
                                    "context": "Cụm học thuật cực đắt giá: 'render something obsolete' (làm cho thứ gì trở nên lỗi thời).",
                                    "common_mistake": "Nhầm với 'absolute' (tuyệt đối)!",
                                    "confusable_with": "absolute (/ˈæb.sə.luːt/ — tuyệt đối)",
                                },
                                {
                                    "word": "curiosity / self-directed learning",
                                    "reading": "/ˌkjʊr.iˈɑː.sə.ti/ — /ˌself.dəˈrek.tɪd ˈlɝː.nɪŋ/",
                                    "pos": "noun / noun phrase",
                                    "meaning": "sự tò mò ham học hỏi / tự học có định hướng",
                                    "example": "Higher education should nurture intellectual curiosity and self-directed learning rather than rote memorization.",
                                    "example_vi": "Giáo dục đại học nên nuôi dưỡng sự tò mò trí tuệ và khả năng tự học thay vì học thuộc lòng máy móc.",
                                    "collocations": ["intellectual curiosity", "rote memorization (học vẹt)", "lifelong learner"],
                                    "context": "Đối lập rõ nét giữa 'self-directed learning' và 'rote memorization' (học vẹt).",
                                    "common_mistake": "Viết sai chính tả 'curiousity' (thừa 'u') -> ✓ 'curiosity'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Nhớ nhanh 3 cặp đối lập giáo dục bậc B2",
                                "steps": [
                                    "upskill (nâng cao cùng ngành) ↔ reskill (tái đào tạo sang ngành mới).",
                                    "intrinsic motivation (động lực nội tại) ↔ extrinsic motivation (thưởng/điểm bên ngoài).",
                                    "self-directed learning (tự học chủ động) ↔ rote memorization (học vẹt máy móc).",
                                ],
                                "worked_example": "Học vẹt nhanh lỗi thời, còn động lực nội tại nuôi dưỡng học tập suốt đời -> Rote memorization becomes obsolete quickly, whereas intrinsic motivation sustains lifelong learning.",
                            },
                            "independent_practice": {
                                "title": "Mô tả triết lý tự học của bạn trong 2 câu B2",
                                "task": "Dùng 'intrinsic motivation', 'interdisciplinary' và 'obsolete' để nêu điều quan trọng nhất đại học nên dạy.",
                                "self_check": ["Bạn đã viết đúng 'curiosity' (không thừa chữ u) và phân biệt 'obsolete' với 'absolute' chưa?"],
                            },
                            "summary": [
                                "upskill vs. reskill, interdisciplinary (liên ngành), intrinsic vs. extrinsic motivation, render obsolete (làm lỗi thời), intellectual curiosity vs. rote memorization.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết nối chủ đề học tập & sự nghiệp (B1 Unit 2) sang tư duy giáo dục đại học & học tập suốt đời B2.",
                                "next": "Bài 8.2 làm chủ Cleft Sentences và Negative Inversion để nhấn mạnh luận điểm sắc bén trong nói & viết học thuật.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U8.1] Chọn câu sử dụng từ vựng giáo dục bậc B2 ĐÚNG hoàn toàn:",
                                [
                                    "Because technical tools quickly become obsolete, universities should foster intrinsic motivation and interdisciplinary thinking.",
                                    "Because technical tools quickly become absolute, universities should foster extrinsic rote memorization.",
                                    "Professional reskilling means refusing to acquire digital tools so workers can preserve outdated manual routines.",
                                    "Sustained intellectual curiousity is far less useful in modern careers than short-term disciplinary memorization.",
                                ],
                                "Because technical tools quickly become obsolete, universities should foster intrinsic motivation and interdisciplinary thinking.",
                                "'obsolete' (lỗi thời, không phải 'absolute'), 'intrinsic motivation' và 'interdisciplinary' chuẩn mực hoàn toàn.",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "[B2 U8.1] Điền 1 tính từ ghép nghĩa là 'liên ngành' (kết hợp nhiều lĩnh vực): 'Tackling urban sustainability requires an ____ curriculum combining science and economics.'",
                                ["interdisciplinary"],
                                "'interdisciplinary' = liên ngành.",
                                "17 chữ cái, bắt đầu bằng inter...",
                                10,
                            ),
                            _match(
                                "[B2 U8.1] Nối khái niệm giáo dục B2 với định nghĩa chính xác:",
                                {
                                    "upskill": "nâng cấp kỹ năng mới trong chính lĩnh vực đang làm",
                                    "reskill": "tái đào tạo kỹ năng để chuyển sang vai trò/ngành mới",
                                    "intrinsic motivation": "động lực tự thân từ sự tò mò và ý nghĩa việc học",
                                    "rote memorization": "học thuộc lòng máy móc thiếu hiểu sâu",
                                },
                                "4 khái niệm này giúp bài luận giáo dục B2 đạt độ sâu học thuật vượt trội.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u8-l2-cleft-sentences-inversion-grammar",
                        "title": "Bài 8.2: Ngữ pháp — Câu Chẻ Nhấn mạnh (Cleft Sentences) & Đảo ngữ Phủ định (Not only did..., Rarely have...)",
                        "skill_focus": "grammar",
                        "objective": "Sử dụng linh hoạt Câu chẻ ('What matters most is...', 'It was X that...') và Đảo ngữ phủ định/hạn chế ('Not only did..., but also...', 'Rarely have...', 'Never before has...') để tạo điểm nhấn hùng biện chuẩn B2.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Tạo Câu chẻ chuẩn xác với 'What + S + V + is/was...' (Wh-cleft) và 'It is/was + [trọng tâm] + that/who...' (It-cleft).",
                                "Áp dụng chuẩn cấu trúc Đảo ngữ sau trạng từ phủ định/hạn chế ở đầu câu: '[Negative Adverb] + Trợ động từ (do/does/did/have/has/can/will) + S + V!'",
                                "Dùng đúng cặp tương quan 'Not only + Aux + S + V, but S + also + V' — công cụ ghi điểm ngữ pháp mạnh nhất trong bài luận B2!",
                            ],
                            "introduction": "Hãy nghe sự khác biệt về sức nặng tu từ giữa hai câu: (B1) 'Online courses save time and make reskilling accessible.' vs. (B2) 'Not only do online courses save commuting time, but they also make mid-career reskilling genuinely accessible.' Đảo ngữ và Câu chẻ đặt đúng chỗ giúp bài viết & thuyết trình của bạn tỏa sáng ngay lập tức!",
                            "grammar": [
                                {
                                    "title": "Cleft Sentences (What / It-clefts) & Negative / Restrictive Inversion",
                                    "formula": "Wh-cleft: What + S + V + is/was + [trọng tâm]  |  It-cleft: It is/was + [trọng tâm] + that/who + ...  |  Inversion: Not only / Rarely / Seldom / Never before / Little + Aux (do/did/have/has/can) + S + V",
                                    "explanation": "1) Wh-cleft ('What matters most is consistent curiosity') đặt thông tin quan trọng nhất ra cuối câu để tạo lực nhấn mạnh. 2) It-cleft ('It was a hands-on research project that sparked her interest in neuroscience') cô lập và làm nổi bật một yếu tố cụ thể (người/vật/thời điểm). 3) Đảo ngữ phủ định/hạn chế: khi đưa 'Not only', 'Rarely', 'Seldom', 'Never before', 'Little' lên ĐẦU CÂU để nhấn mạnh, mệnh đề ngay sau nó PHẢI đảo trợ động từ lên trước chủ ngữ giống trật tự câu hỏi (nhưng KHÔNG có dấu chấm hỏi!). Dùng tiết chế (1–2 lần/bài luận) để đạt hiệu quả hùng biện cao nhất.",
                                    "affirmative": "What universities need most is an interdisciplinary curriculum that nurtures curiosity. / Not only did the reskilling program boost salaries, but it also raised employee retention.",
                                    "negative": "Rarely have so many industries transformed simultaneously within a single decade.",
                                    "question": "Was it intrinsic motivation or exam pressure that kept you studying every evening?",
                                    "comparison": "Câu thường: 'We rarely see such rapid change.' vs. Đảo ngữ nhấn mạnh B2: 'Rarely do we see such rapid change.' (phải mượn trợ động từ 'do' và đưa động từ chính về nguyên mẫu 'see'!).",
                                    "usage": "Mở bài/kết bài luận học thuật, nhấn mạnh luận điểm cốt lõi trong bài thuyết trình và phản biện.",
                                    "examples": [
                                        "It is self-directed learning, rather than rote memorization, that prepares graduates for uncertain careers.",
                                        "What surprised researchers most was how quickly older learners adapted to modular online labs.",
                                        "Not only does lifelong learning keep skills current, but it also protects mental sharpness.",
                                        "Never before have learners in remote towns had access to so many world-class university lectures.",
                                    ],
                                    "common_mistakes": [
                                        "Quên đảo trợ động từ sau 'Not only / Rarely': ✗ 'Not only she finished the course, but...' -> ✓ 'Not only did she finish the course, but...'.",
                                        "Vẫn chia quá khứ động từ chính sau khi đã đảo 'did': ✗ 'Not only did she finished...' -> ✓ 'Not only did she finish...'.",
                                        "Dùng 'What' xong quên động từ 'is/was' nối trọng tâm: ✗ 'What matters most consistent practice' -> ✓ 'What matters most is consistent practice'.",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "3 bước viết câu Đảo ngữ 'Not only...' không bao giờ sai",
                                "steps": [
                                    "Bước 1: Xác định thì của động từ vế 1 (Hiện tại đơn -> do/does; Quá khứ đơn -> did; Hiện tại hoàn thành -> have/has; Khuyết thiếu -> can/will/should).",
                                    "Bước 2: Đặt cấu trúc: Not only + [Trợ động từ] + [Chủ ngữ] + [Động từ nguyên mẫu / V3]...",
                                    "Bước 3: Nối vế 2 bằng ', but + S + also + V' (vế 2 KHÔNG đảo ngữ!).",
                                ],
                                "worked_example": "Khóa học vừa cắt chi phí vừa cải thiện kỹ năng -> Not only did the course cut costs, but it also improved practical skills.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu nhấn mạnh về giáo dục & tự học",
                                "task": "Viết 1 câu Wh-cleft ('What matters most is...'), 1 câu It-cleft ('It is ... that...'), và 1 câu đảo ngữ ('Not only do/does/did...').",
                                "self_check": ["Vế sau 'Not only' đã đảo trợ động từ + giữ nguyên mẫu động từ chính chưa? Vế sau 'but also' giữ trật tự thường chưa?"],
                            },
                            "summary": [
                                "Wh-cleft: What + S + V + is/was + [trọng tâm] | It-cleft: It is/was + [trọng tâm] + that/who...",
                                "Negative Inversion: Not only / Rarely / Never before + Auxiliary + S + V (nhớ nguyên mẫu sau do/does/did!).",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết nối đảo ngữ điều kiện 'Had...' (Unit 5) sang hệ thống Câu chẻ & Đảo ngữ phủ định nhấn mạnh lập luận học thuật B2.",
                                "next": "Bài 8.3 đọc bài nghiên cứu về 'Micro-credentials' và tương lai của đại học trong thế kỷ 21.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U8.2] Chọn câu Đảo ngữ 'Not only...' ĐÚNG ngữ pháp hoàn toàn:",
                                [
                                    "Not only did the interdisciplinary course sharpen analytical skills, but it also sparked lasting curiosity.",
                                    "Not only did the interdisciplinary course sharpened analytical skills, but it also sparked curiosity.",
                                    "Not only the interdisciplinary course sharpened analytical skills, but also did it spark curiosity.",
                                    "Not only does the course sharpened skills, but it also sparks curiosity.",
                                ],
                                "Not only did the interdisciplinary course sharpen analytical skills, but it also sparked lasting curiosity.",
                                "Đảo trợ động từ 'did' trước chủ ngữ và đưa động từ chính về nguyên mẫu 'sharpen'; vế sau 'but it also sparked' giữ trật tự bình thường.",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "[B2 U8.2] Chọn câu Đảo ngữ với 'Rarely' ĐÚNG ngữ pháp hoàn toàn:",
                                [
                                    "Rarely have mid-career professionals had so many flexible ways to reskill.",
                                    "Rarely mid-career professionals have had so many flexible ways to reskill.",
                                    "Rarely do mid-career professionals had so many ways to reskill.",
                                    "Rarely has mid-career professionals had so many ways to reskill.",
                                ],
                                "Rarely have mid-career professionals had so many flexible ways to reskill.",
                                "Chủ ngữ số nhiều 'mid-career professionals' ở Hiện tại hoàn thành -> đảo 'have' lên trước chủ ngữ: 'Rarely have ... had'.",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "[B2 U8.2] Hoàn thành Câu chẻ nhấn mạnh (2 từ cách nhau 1 dấu cách): '____ ____ self-directed curiosity, rather than rote memorization, that sustains lifelong learning.'",
                                ["It is"],
                                "Cấu trúc It-cleft: 'It is + [trọng tâm] + that...'.",
                                "It + động từ to be",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u8-l3-microcredentials-universities-reading",
                        "title": "Bài 8.3: Đọc hiểu — Chứng chỉ Mô-đun (Micro-credentials) & Cuộc Chuyển mình của Đại học",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài phân tích giáo dục đại học bậc B2 (~255 từ), đánh giá vai trò bổ trợ của micro-credentials đối với bằng đại học truyền thống và nhận diện các câu nhấn mạnh học thuật.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Đọc hiểu văn bản thảo luận cải cách giáo dục đại học có sử dụng Cleft Sentences và Negative Inversion.",
                                "Phân tích ưu điểm và thách thức chất lượng của các chứng chỉ ngắn hạn trực tuyến (micro-credentials).",
                            ],
                            "introduction": "Khi tuổi thọ trung bình tăng lên và kỹ năng công nghệ thay đổi mỗi 5 năm, mô hình 'học dồn 4 năm đại học rồi dừng học 40 năm' không còn phù hợp. Bài đọc B2 này khám phá cuộc chuyển mình sang học tập mô-đun suốt đời.",
                            "reading": {
                                "title": "The Sixty-Year Curriculum: How Micro-Credentials Are Reshaping Higher Education",
                                "text": "For over a century, higher education followed a predictable front-loaded model: young adults spent four intensive years earning a degree in their early twenties and rarely returned to a lecture hall again. Never before has that model faced such intense pressure. As automation reshapes entire sectors, specific technical skills can become obsolete in less than five years, leaving mid-career workers in urgent need of flexible ways to upskill or reskill.\n\nIn response, universities and industry associations worldwide are expanding 'micro-credentials'—focused, credit-bearing courses lasting six to twelve weeks that verify mastery of a concrete skill, from sustainable supply-chain auditing to clinical data analysis. Not only do micro-credentials allow working adults to learn without pausing their income, but they can also be stacked gradually toward a full interdisciplinary diploma. What employers appreciate most is that high-quality micro-credentials assess practical projects rather than rote memorization.\n\nNevertheless, educators caution against treating short courses as a full replacement for university degrees. Without rigorous quality assurance, a flood of unaccredited online badges could confuse hiring managers rather than help them. It is the combination of deep foundational education—which cultivates critical thinking, ethics, and intrinsic curiosity—with modular lifelong learning that best prepares citizens for a sixty-year career.",
                                "translation": "Trong hơn một thế kỷ, giáo dục đại học tuân theo mô hình dồn tải đầu đời dễ đoán: người trẻ dành bốn năm chuyên sâu lấy tấm bằng ở đầu tuổi đôi mươi và hiếm khi quay lại giảng đường lần nữa. Chưa bao giờ mô hình đó chịu áp lực mạnh mẽ đến thế. Khi tự động hóa tái định hình toàn bộ nhiều lĩnh vực, các kỹ năng kỹ thuật cụ thể có thể lỗi thời trong chưa đầy năm năm, khiến người lao động giữa sự nghiệp cực kỳ cần những cách linh hoạt để nâng cấp kỹ năng hoặc tái đào tạo.\n\nĐáp lại, các trường đại học và hiệp hội ngành nghề toàn cầu đang mở rộng 'chứng chỉ vi mô' (micro-credentials) — các khóa học chuyên sâu có tích lũy tín chỉ kéo dài sáu đến mười hai tuần nhằm xác thực sự thành thạo một kỹ năng cụ thể, từ kiểm toán chuỗi cung ứng bền vững đến phân tích dữ liệu lâm sàng. Không chỉ cho phép người đi làm học mà không phải tạm dừng thu nhập, chứng chỉ vi mô còn có thể tích lũy dần thành một văn bằng liên ngành hoàn chỉnh. Điều nhà tuyển dụng đánh giá cao nhất là các chứng chỉ vi mô chất lượng cao đánh giá qua dự án thực tiễn thay vì học vẹt.\n\nTuy vậy, các nhà giáo dục cảnh báo không nên coi khóa học ngắn là sự thay thế hoàn toàn cho bằng đại học. Nếu thiếu kiểm định chất lượng nghiêm ngặt, làn sóng huy hiệu trực tuyến không được kiểm chứng có thể làm rối nhà tuyển dụng thay vì giúp ích cho họ. Chính sự kết hợp giữa nền giáo dục nền tảng sâu sắc — nơi nuôi dưỡng tư duy phản biện, đạo đức và sự tò mò nội tại — với việc học mô-đun suốt đời mới chuẩn bị tốt nhất cho công dân trong một sự nghiệp kéo dài sáu mươi năm.",
                                "key_vocabulary": [
                                    {"word": "front-loaded model", "meaning": "mô hình dồn toàn bộ việc học vào giai đoạn đầu đời"},
                                    {"word": "credit-bearing", "meaning": "có tích lũy tín chỉ học thuật chính thức"},
                                    {"word": "stacked toward", "meaning": "cộng dồn, tích lũy dần hướng tới (một văn bằng lớn hơn)"},
                                    {"word": "unaccredited", "meaning": "chưa được kiểm định chất lượng bởi cơ quan có thẩm quyền"},
                                ],
                                "strategy_tips": [
                                    "Chú ý cả 4 cấu trúc nhấn mạnh của Unit 8.2 xuất hiện tự nhiên trong bài: 'Never before has...', 'Not only do...', 'What employers appreciate most is...', và 'It is the combination of... that...'.",
                                ],
                                "comprehension_questions": [
                                    "What are two practical advantages of stackable micro-credentials for working adults?",
                                    "What risk do educators warn about if micro-credentials lack rigorous quality assurance?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Nhận diện tác dụng hùng biện của 4 câu nhấn mạnh trong bài",
                                "steps": [
                                    "Mở bài: 'Never before has that model faced such intense pressure.' -> tạo sức nặng tính cấp bách.",
                                    "Thân bài: 'Not only do micro-credentials allow..., but they can also be stacked...' -> gom 2 lợi ích mạnh mẽ.",
                                    "Kết bài: 'It is the combination of... that best prepares citizens...' -> chốt luận điểm cân bằng cực rõ!",
                                ],
                                "worked_example": "Tác giả KHÔNG cho rằng micro-credentials thay thế hoàn toàn đại học, mà khuyên kết hợp cả hai!",
                            },
                            "independent_practice": {
                                "title": "Tóm tắt luận điểm kết bài bằng câu chẻ của riêng bạn",
                                "task": "Dùng 'What matters most in lifelong learning is...' viết 1 câu chốt quan điểm của bạn về micro-credentials.",
                                "self_check": ["Bạn đã có đầy đủ động từ 'is' nối phần trọng tâm sau mệnh đề 'What...' chưa?"],
                            },
                            "summary": [
                                "Mô hình 'chương trình học 60 năm' kết hợp nền tảng tư duy đại học với chứng chỉ mô-đun có kiểm định chất lượng (credit-bearing micro-credentials).",
                            ],
                            "knowledge_connection": {
                                "previous": "Ứng dụng trực tiếp toàn bộ từ vựng Unit 8.1 và Cleft Sentences / Inversion của Unit 8.2.",
                                "next": "Bài 8.4 luyện nghe cuộc trò chuyện giữa hai cựu sinh viên về trải nghiệm học lên và tái đào tạo ở tuổi 35.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U8.3] Theo đoạn 2, điều gì khiến nhà tuyển dụng đánh giá cao nhất ở các chứng chỉ vi mô (micro-credentials) chất lượng cao?",
                                [
                                    "They assess practical real-world projects rather than rote memorization.",
                                    "They require four full years of front-loaded lecture attendance.",
                                    "They allow workers to skip quality assurance checks.",
                                    "They completely replace university degrees in every profession.",
                                ],
                                "They assess practical real-world projects rather than rote memorization.",
                                "Đoạn 2 dùng Wh-cleft nhấn mạnh rõ: 'What employers appreciate most is that high-quality micro-credentials assess practical projects rather than rote memorization.'",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B2 U8.3] Cảnh báo nào được các nhà giáo dục nêu ra ở đoạn 3?",
                                [
                                    "Without rigorous quality assurance, a flood of unaccredited online badges could confuse hiring managers.",
                                    "Modular micro-credentials require several decades of full-time tuition before learners earn a certificate.",
                                    "Experienced working adults generally lack the intrinsic motivation required to complete flexible online modules.",
                                    "Traditional universities should discontinue interdisciplinary degrees and replace them entirely with short badges.",
                                ],
                                "Without rigorous quality assurance, a flood of unaccredited online badges could confuse hiring managers.",
                                "Đoạn 3 nêu rõ: 'Without rigorous quality assurance, a flood of unaccredited online badges could confuse hiring managers rather than help them.'",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "[B2 U8.3] Theo bài đọc, các chứng chỉ vi mô có tích lũy tín chỉ có thể cộng dồn dần thành một văn bằng liên ngành hoàn chỉnh.",
                                True,
                                "Đúng — đoạn 2 nêu: 'they can also be stacked gradually toward a full interdisciplinary diploma.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u8-l4-reskilling-journey-listening",
                        "title": "Bài 8.4: Luyện nghe — Phỏng vấn Người học Trọn đời: Tái đào tạo Nghề nghiệp ở Tuổi 35",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu cuộc phỏng vấn học viên trưởng thành quay lại học liên ngành ở tuổi 35, nhận diện động lực nội tại, trở ngại quản lý thời gian và bài học tự học.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Nghe hiểu hội thoại tốc độ tự nhiên bậc B2 có sử dụng câu chẻ ('What surprised me most was...', 'It was my curiosity that...') và đảo ngữ ('Not only did...', 'Little did I realize...').",
                                "Phân biệt động lực ban đầu với kết quả ngoài dự kiến sau khi hoàn thành chương trình tái đào tạo.",
                            ],
                            "introduction": "Quay lại học một lĩnh vực hoàn toàn mới ở tuổi 35 khi vừa đi làm vừa chăm gia đình có đáng không? Hãy nghe câu chuyện truyền cảm hứng của anh Phong trên chương trình radio Giáo dục!",
                            "listening": _b2_listening(
                                "Người dẫn chương trình phỏng vấn anh Phong — cựu nhân viên logistics 35 tuổi vừa hoàn thành chứng chỉ liên ngành về phân tích dữ liệu bền vững.",
                                "Host: Phong, after twelve years in traditional logistics, you decided at thirty-five to enroll in a part-time interdisciplinary certificate in sustainable data analytics. What pushed you to take that leap?\nPhong: Honestly, two things. First, I saw manual scheduling spreadsheets becoming obsolete almost overnight. Second, I didn't want to learn purely out of fear—it was genuine intellectual curiosity about cutting freight emissions that drew me to data analytics.\nHost: Balancing evening labs with a full-time job and two kids must have been tough! What surprised you most about going back to school?\nPhong: Little did I realize how much my workplace experience would actually help me in class! Younger classmates were faster at syntax, whereas I understood real port bottlenecks. Not only did the evening seminars help me reskill technically, but they also expanded my professional network across three industries.\nHost: Any advice for mid-career listeners who feel they're 'too old' to start learning again?\nPhong: Drop the idea that learning ends at twenty-two. Start with one accredited, project-based micro-credential rather than trying to overhaul your entire career in one month. What matters most is protecting thirty focused minutes every day and staying driven by intrinsic motivation.",
                                "Host: Anh Phong ơi, sau mười hai năm làm logistics truyền thống, ở tuổi ba mươi lăm anh đã quyết định theo học chứng chỉ liên ngành bán thời gian về phân tích dữ liệu bền vững. Điều gì thúc đẩy anh thực hiện bước nhảy đó?\nPhong: Thật lòng có hai điều. Thứ nhất, tôi thấy các bảng tính điều phối thủ công đang lỗi thời gần như chỉ sau một đêm. Thứ hai, tôi không muốn học chỉ vì nỗi sợ — chính sự tò mò trí tuệ thực sự về việc cắt giảm phát thải vận tải đã kéo tôi đến với phân tích dữ liệu.\nHost: Cân bằng các buổi thực hành tối với công việc toàn thời gian và hai con nhỏ chắc hẳn rất vất vả! Điều gì khiến anh bất ngờ nhất khi quay lại đi học?\nPhong: Tôi hoàn toàn không ngờ kinh nghiệm làm việc thực tế lại giúp mình nhiều đến thế trên lớp! Các bạn học trẻ nhanh hơn về cú pháp lập trình, trong khi tôi hiểu rõ các điểm nghẽn cảng thực tế. Các buổi hội thảo tối không chỉ giúp tôi tái đào tạo kỹ thuật mà còn mở rộng mạng lưới nghề nghiệp của tôi sang ba ngành khác nhau.\nHost: Anh có lời khuyên nào cho thính giả giữa sự nghiệp đang cảm thấy mình 'quá tuổi' để bắt đầu học lại không?\nPhong: Hãy bỏ suy nghĩ rằng việc học kết thúc ở tuổi hai mươi hai. Bắt đầu bằng một chứng chỉ vi mô có kiểm định và dựa trên dự án thay vì cố thay đổi toàn bộ sự nghiệp trong một tháng. Điều quan trọng nhất là bảo vệ ba mươi phút tập trung mỗi ngày và luôn giữ động lực nội tại.",
                                [
                                    "Little did I realize... (Tôi hoàn toàn không ngờ rằng...)",
                                    "overhaul your entire career (lột xác toàn bộ sự nghiệp)",
                                    "project-based micro-credential (chứng chỉ vi mô dựa trên dự án thực tế)",
                                    "protecting thirty focused minutes (bảo vệ ba mươi phút tập trung mỗi ngày)",
                                ],
                                "Lắng nghe câu đảo ngữ 'Little did I realize...' — nó tiết lộ điều khiến anh Phong bất ngờ nhất (kinh nghiệm công việc cũ lại là lợi thế lớn trên lớp!).",
                            ),
                            "guided_practice": {
                                "title": "Tóm lược câu chuyện anh Phong theo 3 ý chính",
                                "steps": [
                                    "Động lực kép: bảng tính thủ công lỗi thời + sự tò mò trí tuệ về giảm phát thải vận tải.",
                                    "Điều bất ngờ nhất ('Little did I realize...'): kinh nghiệm 12 năm logistics giúp anh hiểu bài toán cảng thực tế, bổ trợ tốt cho bạn trẻ giỏi cú pháp.",
                                    "Lời khuyên: bắt đầu bằng 1 micro-credential có kiểm định, dựa trên dự án + duy trì 30 phút tập trung/ngày bằng động lực nội tại.",
                                ],
                                "worked_example": "Anh Phong có học chỉ vì sợ mất việc không? -> Không, anh nhấn mạnh 'it was genuine intellectual curiosity... that drew me'.",
                            },
                            "independent_practice": {
                                "title": "Tóm tắt lời khuyên của anh Phong bằng 1 câu đảo ngữ 'Not only...'",
                                "task": "Nói 1 câu dùng 'Not only did... help Phong..., but it also...' để tóm gọn giá trị khóa học tối đối với anh Phong.",
                                "self_check": ["Bạn đã chia đúng 'Not only did the program help..., but it also expanded...' chưa?"],
                            },
                            "summary": [
                                "Học tập suốt đời ở giai đoạn giữa sự nghiệp phát huy mạnh nhất khi kết hợp kinh nghiệm thực tiễn sẵn có với động lực nội tại và các khóa dự án có kiểm định.",
                            ],
                            "knowledge_connection": {
                                "previous": "Luyện nghe trực tiếp 4 cấu trúc nhấn mạnh của Unit 8.2 ('It was ... that...', 'Little did I realize...', 'Not only did...', 'What matters most is...').",
                                "next": "Bài 8.5 thực hành Nói thuyết trình giáo dục & Viết Bài luận Học tập Suốt đời (Essay 190 từ).",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U8.4] Điều gì khiến anh Phong bất ngờ nhất khi quay lại lớp học ở tuổi 35?",
                                [
                                    "How much his twelve years of practical logistics experience actually helped him in class",
                                    "How quickly he could overhaul his entire career in a single month",
                                    "That younger classmates refused to collaborate on syntax",
                                    "That manual spreadsheets were still the most popular industry tool",
                                ],
                                "How much his twelve years of practical logistics experience actually helped him in class",
                                "Anh Phong nói rõ: 'Little did I realize how much my workplace experience would actually help me in class!'",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B2 U8.4] Ngoài kỹ năng kỹ thuật mới, các buổi hội thảo tối còn mang lại lợi ích nào khác cho anh Phong?",
                                [
                                    "They expanded his professional network across three different industries.",
                                    "They allowed him to stop working full-time immediately.",
                                    "They guaranteed a free master's degree without projects.",
                                    "They replaced all need for daily self-directed study.",
                                ],
                                "They expanded his professional network across three different industries.",
                                "Anh Phong chia sẻ: 'Not only did the evening seminars help me reskill technically, but they also expanded my professional network across three industries.'",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "[B2 U8.4] Anh Phong khuyên người đi làm nên bắt đầu bằng một chứng chỉ vi mô có kiểm định, dựa trên dự án và duy trì 30 phút tập trung mỗi ngày.",
                                True,
                                "Đúng — anh khuyên: 'Start with one accredited, project-based micro-credential... protecting thirty focused minutes every day.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u8-l5-lifelong-learning-speaking-writing",
                        "title": "Bài 8.5: Nói & Viết — Thuyết trình Tương lai Đại học & Viết Bài luận Nhấn mạnh Lập luận B2",
                        "skill_focus": "mixed",
                        "objective": "Thuyết trình ngắn có sức nặng hùng biện bằng Câu chẻ & Đảo ngữ và viết bài luận học thuật về Giáo dục Suốt đời (180–210 từ) chuẩn CEFR B2.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Sử dụng tiết chế nhưng hiệu quả Cleft Sentences và Negative Inversion (1–2 lần/bài) để nâng cao độ sắc bén của bài nói & viết B2.",
                                "Xây dựng bài luận giáo dục có ví dụ thực tế, phân biệt rõ giáo dục nền tảng và tái đào tạo mô-đun.",
                            ],
                            "introduction": "Bí quyết dùng Đảo ngữ và Câu chẻ của người viết B2–C1 giỏi là 'ít nhưng đắt': đặt một câu đảo ngữ ở phần mở hoặc phát triển luận điểm lớn, và một câu chẻ ở câu chốt — bài viết của bạn sẽ nổi bật ngay lập tức!",
                            "speaking": {
                                "topic": "Trình bày quan điểm: 'Vai trò quan trọng nhất của trường đại học hiện đại là dạy kỹ năng nghề nghiệp cụ thể hay rèn luyện năng lực tự học suốt đời?'",
                                "scenario": "Phần thuyết trình ngắn 90 giây & trả lời câu hỏi phản biện bậc B2.",
                                "useful_phrases": [
                                    "Never before have specific technical tools become obsolete as rapidly as they do today.",
                                    "While practical job training helps graduates land their first role, what matters most over a sixty-year career is self-directed learning.",
                                    "Not only does an interdisciplinary education build critical thinking, but it also prepares graduates to reskill smoothly.",
                                    "It is intrinsic curiosity—not rote memorization—that keeps professionals adaptable.",
                                ],
                                "prompts": [
                                    "Open with one striking inversion or cleft sentence.",
                                    "Compare short-lived technical skills with durable foundational thinking.",
                                    "Suggest how universities can blend foundational degrees with accredited micro-credentials.",
                                ],
                                "sample_dialogue": [
                                    "Examiner: Should universities prioritize specific job training or broader lifelong learning skills?",
                                    "Candidate: Never before have technical tools become obsolete so quickly. While job-ready skills help students enter the workforce, what matters most over a long career is knowing how to think critically and learn independently.",
                                    "Examiner: How can universities deliver both effectively?",
                                    "Candidate: Not only should universities maintain strong interdisciplinary foundations, but they should also offer accredited, project-based micro-credentials that alumni can return for whenever industries evolve.",
                                ],
                                "pronunciation_focus": "Tạo nhịp nhấn rõ ở trợ động từ đảo ngữ và từ khóa trọng tâm ('NEver beFORE have...', 'NOT only should...', 'WHAT matters MOST is...').",
                                "tips": "Đừng đảo ngữ quá 2 lần trong một bài nói ngắn 90 giây — dùng đúng chỗ ở câu mở và câu chốt sẽ tự nhiên và ấn tượng nhất.",
                            },
                            "writing": {
                                "task": "Viết bài luận học thuật (180–210 từ) trả lời câu hỏi: 'In an era of rapid automation, universities should focus less on memorizing facts and more on teaching students how to learn independently throughout life. To what extent do you agree?' — sử dụng ít nhất 1 câu Đảo ngữ ('Not only / Rarely / Never before') và 1 Câu chẻ ('What... is' hoặc 'It is... that').",
                                "word_count_target": "180–210 từ",
                                "structure_guide": [
                                    "Đoạn 1 — Mở bài (2–3 câu): Dùng 1 câu đảo ngữ mở bối cảnh ('Never before have...') và nêu lập trường đồng ý mạnh mẽ.",
                                    "Đoạn 2 — Hạn chế của học vẹt & tính ngắn hạn của công cụ (4–5 câu): Giải thích vì sao kỹ năng kỹ thuật nhanh obsolete nếu thiếu nền tảng tư duy.",
                                    "Đoạn 3 — Sức mạnh của học liên ngành & chứng chỉ vi mô (4–5 câu): Dùng 'Not only do/does..., but...' nối lợi ích tư duy phản biện + tái đào tạo linh hoạt.",
                                    "Đoạn 4 — Kết bài (2 câu): Chốt bằng Câu chẻ ('It is ... that...' hoặc 'What universities must cultivate most is...').",
                                ],
                                "checklist": [
                                    "Có ít nhất 1 câu Đảo ngữ phủ định chia trợ động từ + động từ chính chuẩn 100%?",
                                    "Có ít nhất 1 Câu chẻ (Wh-cleft hoặc It-cleft) tạo điểm nhấn rõ ràng?",
                                    "Có từ vựng Unit 8 (obsolete, upskill/reskill, interdisciplinary, intrinsic motivation, rote memorization)?",
                                ],
                                "sample_answer": "Never before have specific workplace tools become obsolete as rapidly as they do in today's automated economy. Consequently, I strongly agree that modern universities should move away from rote memorization and prioritize self-directed lifelong learning.\n\nAlthough mastering foundational facts remains necessary in fields such as medicine or engineering, memorizing static textbook answers is no longer sufficient when industries transform every five years. Graduates who only study for short-term exam grades often struggle once familiar software or procedures change. In contrast, learners guided by intellectual curiosity and intrinsic motivation treat unfamiliar challenges as opportunities to grow rather than threats.\n\nTo prepare students for sixty-year careers, higher education must evolve structurally. Not only should universities design interdisciplinary curricula centered on real-world problem-solving, but they should also offer accredited, project-based micro-credentials that allow mid-career professionals to upskill or reskill without pausing their livelihoods.\n\nUltimately, what matters most is not how much information a student can recall on graduation day, but whether they leave campus equipped to keep questioning, adapting, and learning for decades to come. Universities that reward interdisciplinary curiosity prepare graduates to navigate rapid economic and technological shifts with confidence.",
                                "sample_vi": "Chưa bao giờ các công cụ nghề nghiệp cụ thể lại trở nên lỗi thời nhanh như trong nền kinh tế tự động hóa ngày nay. Do đó, tôi hoàn toàn đồng ý rằng các trường đại học hiện đại nên rời xa lối học thuộc lòng máy móc và ưu tiên năng lực tự học suốt đời.\n\nDù nắm vững kiến thức nền tảng vẫn cần thiết ở những lĩnh vực như y khoa hay kỹ thuật, việc ghi nhớ các đáp án giáo trình tĩnh không còn đủ khi các ngành nghề chuyển mình mỗi năm năm. Sinh viên tốt nghiệp chỉ học vì điểm thi ngắn hạn thường chật vật khi phần mềm hay quy trình quen thuộc thay đổi. Ngược lại, người học được dẫn dắt bởi sự tò mò trí tuệ và động lực nội tại xem những thách thức mới là cơ hội trưởng thành thay vì mối đe dọa.\n\nĐể chuẩn bị cho sinh viên hướng tới sự nghiệp sáu mươi năm, giáo dục đại học phải thay đổi về cấu trúc. Các trường đại học không chỉ nên thiết kế chương trình liên ngành lấy giải quyết vấn đề thực tiễn làm trung tâm, mà còn nên cung cấp các chứng chỉ vi mô có kiểm định dựa trên dự án giúp người đi làm nâng cấp kỹ năng hoặc tái đào tạo mà không phải gián đoạn sinh kế.\n\nCuối cùng, điều quan trọng nhất không phải là sinh viên nhớ được bao nhiêu thông tin vào ngày tốt nghiệp, mà là liệu họ có rời giảng đường với hành trang đủ vững để tiếp tục đặt câu hỏi, thích nghi và học hỏi suốt nhiều thập kỷ tới hay không.",
                                "common_errors": [
                                    "Đảo ngữ cả hai vế của 'Not only..., but also...' (chỉ đảo ngữ ở vế đầu!).",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra độ chuẩn xác của 3 câu nhấn mạnh trong bài mẫu",
                                "steps": [
                                    "Mở bài: 'Never before have specific workplace tools become obsolete...' (đảo 'have' + V3 'become' ✓).",
                                    "Thân bài: 'Not only should universities design..., but they should also offer...' (đảo 'should' vế 1, vế 2 giữ trật tự thường ✓).",
                                    "Kết bài: 'what matters most is not..., but whether...' (Wh-cleft sắc nét ✓).",
                                ],
                                "worked_example": "Ba câu nhấn mạnh phân bổ đều ở Mở – Thân – Kết giúp bài luận B2 có nhịp điệu cực kỳ chuyên nghiệp!",
                            },
                            "independent_practice": {
                                "title": "Viết bài luận Học tập Suốt đời 190 từ của riêng bạn",
                                "task": "Soạn đủ 4 đoạn theo structure_guide và tự chấm theo 3 tiêu chí checklist.",
                                "self_check": ["Bạn đã chắc chắn chỉ đảo ngữ ở vế đầu của 'Not only...' và chia đúng động từ sau 'What matters most is...' chưa?"],
                            },
                            "summary": [
                                "Sử dụng tiết chế và chuẩn xác Negative Inversion + Cleft Sentences là bước nâng tầm phong cách học thuật rõ rệt nhất của CEFR B2.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng kết toàn bộ Unit 8 và Chương 4 (Năng lực Truyền thông & Học tập Suốt đời).",
                                "next": "Hoàn thành Unit 8 & Chương 4 Assessment để tiến vào Chương 5 — chương tổng kết đỉnh cao của English B2 (Tư duy Phản biện, Nhượng bộ, Lập luận Học thuật & Capstone B2)!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U8.5] Chọn câu mở bài luận học thuật dùng Đảo ngữ ĐÚNG hoàn toàn:",
                                [
                                    "Never before have mid-career workers needed flexible ways to upskill and reskill so urgently.",
                                    "Never before mid-career workers have needed flexible ways to upskill so urgently.",
                                    "Not only do universities should teach critical thinking, but also they offer micro-credentials.",
                                    "What matters most for lifelong learning intrinsic motivation.",
                                ],
                                "Never before have mid-career workers needed flexible ways to upskill and reskill so urgently.",
                                "Đảo ngữ chuẩn sau 'Never before': trợ động từ 'have' đảo trước chủ ngữ số nhiều 'mid-career workers' + V3 'needed'.",
                                "grammar_practice",
                                10,
                            ),
                            _order(
                                "[B2 U8.5] Sắp xếp thành câu Wh-cleft chốt luận điểm chuẩn B2:",
                                ["What", "employers", "value", "most", "is", "consistent", "self-directed", "curiosity."],
                                "Cấu trúc Wh-cleft: 'What + S + V + is + cụm danh từ trọng tâm'.",
                                15,
                            ),
                            _fill(
                                "[B2 U8.5] Điền 1 trợ động từ đảo ngữ thích hợp: 'Little ____ Phong realize how helpful his twelve years of logistics experience would be in class.'",
                                ["did"],
                                "Kể sự việc quá khứ với động từ thường 'realize' -> đảo trợ động từ quá khứ 'did' ('Little did Phong realize...').",
                                "3 chữ cái",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B2 Unit 8 Assessment] Chọn câu Đảo ngữ ĐÚNG ngữ pháp hoàn toàn:",
                        [
                            "Not only does an interdisciplinary degree broaden perspective, but it also strengthens adaptability.",
                            "Not only does an interdisciplinary degree broadens perspective, but also does it strengthen adaptability.",
                            "Rarely we have seen technical tools become absolute so rapidly.",
                            "Little did the researchers knew how quickly the micro-credential would expand.",
                        ],
                        "Not only does an interdisciplinary degree broaden perspective, but it also strengthens adaptability.",
                        "Sau 'does' dùng động từ nguyên mẫu 'broaden', và vế sau 'but it also strengthens' không đảo ngữ.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[B2 Unit 8 Assessment] Chọn câu dùng Câu chẻ và từ vựng giáo dục B2 ĐÚNG chuẩn:",
                        [
                            "It is intrinsic motivation, rather than rote memorization, that keeps lifelong learners progressing.",
                            "It is extrinsic curiousity that makes technical tools obsolete in two days.",
                            "What matters most for reskilling are skipping accredited project assessments.",
                            "Upskilling means refusing to learn anything inside your current profession.",
                        ],
                        "It is intrinsic motivation, rather than rote memorization, that keeps lifelong learners progressing.",
                        "It-cleft 'It is X, rather than Y, that...' kết hợp chuẩn cặp đối lập 'intrinsic motivation' vs. 'rote memorization'.",
                        "grammar_practice",
                        15,
                    ),
                    _fill(
                        "[B2 Unit 8 Assessment] Điền 1 tính từ nghĩa là 'lỗi thời' (không nhầm với absolute): 'Fast-changing AI tools can quickly render manual spreadsheet routines ____.'",
                        ["obsolete"],
                        "Cụm học thuật 'render something obsolete' = làm cho cái gì trở nên lỗi thời.",
                        "8 chữ cái, bắt đầu bằng o",
                        15,
                    ),
                    _tf(
                        "[B2 Unit 8 Assessment] Trong câu 'Not only did she complete the accredited course, but did she also lead the project', việc đảo ngữ ở cả hai vế là bắt buộc.",
                        False,
                        "Sai — chỉ đảo ngữ ở vế đầu sau 'Not only'; vế sau giữ trật tự chủ ngữ–động từ bình thường ('but she also led the project').",
                        15,
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[B2 Chương 4] Chọn câu ĐÚNG hoàn toàn kết hợp Bị động Tường thuật và Đảo ngữ:",
                [
                    "Not only is lateral reading widely believed to counter disinformation, but it also appears to reduce confirmation bias.",
                    "Not only lateral reading is widely believed to counter disinformation, but it also reduces bias.",
                    "Students were reported to double their accuracy last year after they collaborated the sources.",
                    "Rarely do peer-reviewed studies always proves every single claim 100 percent.",
                ],
                "Not only is lateral reading widely believed to counter disinformation, but it also appears to reduce confirmation bias.",
                "Đảo động từ 'is' trong 'Not only is lateral reading widely believed to...' kết hợp hedging 'appears to' chuẩn xác tuyệt đối.",
                "grammar_practice",
                15,
            ),
            _mcq(
                "[B2 Chương 4] Chọn cặp từ hoàn chỉnh: 'Genuine researchers rely on ____ journals to ____ claims rather than ____ headlines.'",
                ["peer-reviewed / corroborate / sensationalizing", "unaccredited / collaborate / upskilling", "obsolete / mislead / reskilling", "extrinsic / ignore / hedging"],
                "peer-reviewed / corroborate / sensationalizing",
                "Khớp hoàn hảo cả 3 thuật ngữ cốt lõi của Chương 4.",
                "vocabulary_practice",
                15,
            ),
            _fill(
                "[B2 Chương 4] Điền 2 từ (cách nhau 1 dấu cách): 'The viral health claim is thought ____ ____ (to / have) originated from an unverified blog.'",
                ["to have"],
                "Bị động Tường thuật chỉ sự việc đã xảy ra trước đó: 'is thought to have + V3 (originated)'.",
                "2 từ",
                15,
            ),
            _order(
                "[B2 Chương 4] Sắp xếp thành câu Đảo ngữ phủ định chuẩn B2:",
                ["Rarely", "have", "so", "many", "industries", "transformed", "within", "one", "decade."],
                "Đảo ngữ Hiện tại hoàn thành: 'Rarely + have + S + V3'.",
                15,
            ),
        ],
    },
]
