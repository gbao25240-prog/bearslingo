"""English C2 Master Curriculum — Part 2 (Modules 3–4, Units 5–8, 20 full lessons).

CEFR-oriented C2 Proficiency — Modules 3 & 4:
- Module 3: Rhetoric, Persuasion & Critical Discourse Analysis
  - Unit 5: Rhetorical Architecture, Prosodic Rhythm & Precision Editing
    (preserves legacy slug `en-c2-l02-rhetorical-editing-precision`)
  - Unit 6: Conceptual Metaphor, Ideological Framing & Concessive Verb Fronting
- Module 4: Literature, Philosophy, Culture & Complex Non-Fiction
  - Unit 7: Literary Stylistics, Narrative Voice & Free Indirect Discourse
  - Unit 8: Epistemology, Philosophy of Science & Resumptive Multi-Clause Prose
"""

from __future__ import annotations

from app.services.curriculum_packs.part19_en_master.en_a1_part1 import (
    _fill,
    _match,
    _mcq,
    _order,
    _tf,
)
from app.services.curriculum_packs.part21_en_c1_c2.en_c2_part1 import _c2_listening

EN_C2_MODULES_3_4: list[dict] = [
    # =========================================================================
    # MODULE 3: RHETORIC, PERSUASION & CRITICAL DISCOURSE ANALYSIS (UNITS 5–6)
    # =========================================================================
    {
        "title": "Chương 3: Nghệ thuật Tu từ Học, Biên tập Sắc thái & Phân tích Diễn ngôn Phê phán C2",
        "description": "Làm chủ cấu trúc hùng biện cổ điển và hiện đại (Antithesis, Tricolon, Chiasmus, Anaphora), biên tập cắt gọt ngôn ngữ hành chính mù mờ (obfuscation), đảo động từ nhượng bộ ('Try as they might, ...') và giải phẫu khung ẩn dụ ý thức hệ trong diễn ngôn công cộng.",
        "objectives": [
            "Nhận diện và vận dụng có kiểm soát các phép tu từ bậc C2 (Chiasmus, Antithesis, Tricolon) cùng từ vựng phê bình diễn ngôn (obfuscation, platitude, incisive, hyperbolic, euphemistic, pithy).",
            "Biên tập văn bản lệch thanh ghi hoặc ẩn dụ pha tạp (mixed metaphors) về chuẩn C2 súc tích, sắc lạnh.",
            "Sử dụng thành thạo cấu trúc Đảo động từ nhượng bộ ('Try as legislators might, ...') và phân tích cách ẩn dụ định khung trách nhiệm xã hội.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 5: RHETORICAL ARCHITECTURE, PROSODIC RHYTHM & PRECISION EDITING
            # -----------------------------------------------------------------
            {
                "title": "Unit 5: Rhetorical Architecture, Prosodic Rhythm & Precision Editing",
                "description": "Các phép tu từ cấu trúc (Chiasmus, Antithesis, Tricolon), nhịp điệu câu văn và nghệ thuật biên tập tinh chuẩn bậc C2.",
                "lessons": [
                    {
                        "slug": "en-c2-u5-l1-rhetorical-critique-vocab",
                        "title": "Bài 5.1: Từ vựng Tu từ Học & Phê bình Phong cách (obfuscation, pithy, platitude, incisive, turgid)",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 6 từ vựng thẩm định phong cách diễn ngôn bậc C2 (obfuscation, pithy, platitude, incisive, turgid, mixed metaphor) để phân tích và tinh chỉnh chất lượng biểu đạt.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt hai cực của chất lượng văn xuôi C2: sắc bén – cô đọng ('incisive', 'pithy') vs. sáo mòn – nặng nề – cố tình gây mù mờ ('platitude', 'turgid', 'obfuscation').",
                                "Nhận diện và loại bỏ lỗi 'mixed metaphor' (pha trộn hai hình ảnh ẩn dụ xung đột nhau trong cùng một câu).",
                            ],
                            "introduction": "Để biên tập văn bản ở đẳng cấp C2, trước hết bạn cần bộ thuật ngữ chẩn đoán chính xác căn bệnh của câu chữ: câu này đang mắc bệnh 'turgid' (phình to rỗng tuếch), bệnh 'platitude' (sáo ngữ ai cũng biết), hay hành vi 'obfuscation' (cố tình viết rối để che giấu trách nhiệm)?",
                            "vocabulary": [
                                {
                                    "word": "obfuscation",
                                    "reading": "/ˌɑːb.fəˈskeɪ.ʃən/",
                                    "pos": "noun",
                                    "meaning": "hành vi cố tình làm mờ đục, rắc rối hóa ngôn từ để che đậy sự thật hoặc né tránh trách nhiệm",
                                    "example": "Burying fee hikes inside forty pages of legalistic obfuscation eroded depositor goodwill.",
                                    "example_vi": "Việc chôn giấu các đợt tăng phí bên trong bốn mươi trang ngôn từ pháp lý cố tình gây rối rắm đã bào mòn thiện chí của người gửi tiền.",
                                    "collocations": ["bureaucratic/deliberate obfuscation", "obfuscate the issue (verb)"],
                                    "context": "Khác với 'ambiguity' (có thể vô tình mơ hồ): 'obfuscation' mang hàm ý chủ động tung hỏa mù ngôn ngữ!",
                                    "common_mistake": "Đọc sai trọng âm của động từ 'obfuscate' (/ˈɑːb.fə.skeɪt/) và danh từ 'obfuscation' (/ˌɑːb.fəˈskeɪ.ʃən/).",
                                },
                                {
                                    "word": "pithy",
                                    "reading": "/ˈpɪθ.i/",
                                    "pos": "adjective",
                                    "meaning": "ngắn gọn mà sắc lẹm, cô đúc trọn tinh tủy như châm ngôn",
                                    "example": "The dissenting judge summarized the constitutional flaw in a single pithy maxim.",
                                    "example_vi": "Vị thẩm phán bảo lưu ý kiến đã tóm gọn lỗ hổng hiến pháp chỉ trong một câu châm ngôn ngắn gọn sắc lẹm.",
                                    "collocations": ["a pithy observation/maxim/rejoinder"],
                                    "context": "Mạnh và giàu tính nghệ thuật ngôn từ hơn cả 'succinct': 'pithy' vừa cực ngắn vừa có lực châm chích đáng nhớ.",
                                    "common_mistake": "Nhầm với 'pity' (lòng thương hại!).",
                                    "confusable_with": "pity (/ˈpɪt.i/ — sự thương cảm)",
                                },
                                {
                                    "word": "platitude",
                                    "reading": "/ˈplæt.ə.tuːd/",
                                    "pos": "noun",
                                    "meaning": "lời sáo rỗng, chân lý mòn cũ được phát biểu với vẻ trang trọng nhưng vô bổ cho hành động",
                                    "example": "Commencement speeches too often substitute comforting platitudes for honest structural analysis.",
                                    "example_vi": "Các bài diễn văn tốt nghiệp quá thường xuyên đem những lời sáo ngữ êm tai thay thế cho phân tích cấu trúc trung thực.",
                                    "collocations": ["empty/banal platitudes", "mouth platitudes"],
                                    "context": "Tính từ là 'platitudinous'. Dùng để phê bình những câu kiểu 'Stakeholders should work together for a brighter future.'",
                                    "common_mistake": "Nhầm chính tả với 'latitude' (vĩ độ / biên độ tự do) hoặc 'gratitude' (lòng biết ơn).",
                                },
                                {
                                    "word": "incisive",
                                    "reading": "/ɪnˈsaɪ.sɪv/",
                                    "pos": "adjective",
                                    "meaning": "sắc bén như lưỡi dao mổ, cắt thẳng vào bản chất cốt lõi của vấn đề",
                                    "example": "Her incisive questioning exposed the circularity of the defense expert's model.",
                                    "example_vi": "Loạt câu hỏi sắc bén của bà đã phơi bày tính chất luẩn quẩn vòng quanh trong mô hình của chuyên gia phía bị đơn.",
                                    "collocations": ["incisive critique/analysis", "an incisive mind"],
                                    "context": "Cùng gốc với 'incision' (vết rạch phẫu thuật) — lời khen cao quý nhất dành cho trí tuệ phê bình C2.",
                                    "common_mistake": "Nhầm 'incisive' (phân tích sắc bén) với 'decisive' (quyết đoán nhanh / mang tính quyết định).",
                                    "confusable_with": "decisive (quyết đoán / có tính định đoạt)",
                                },
                                {
                                    "word": "turgid",
                                    "reading": "/ˈtɝː.dʒɪd/",
                                    "pos": "adjective",
                                    "meaning": "phình to nặng nề, khoa trương cầu kỳ một cách mệt mỏi khó đọc (văn phong)",
                                    "example": "Generations of undergraduates have struggled through turgid translations of nineteenth-century treatises.",
                                    "example_vi": "Nhiều thế hệ sinh viên đại học đã phải chật vật đọc qua những bản dịch nặng nề sưng phồng của các chuyên luận thế kỷ mười chín.",
                                    "collocations": ["turgid prose/jargon"],
                                    "context": "Đối lập trực tiếp với 'pithy / lucid'.",
                                    "common_mistake": "Phát âm sai âm 'g' thành /ɡ/; phải đọc âm /dʒ/: /ˈtɝː.dʒɪd/.",
                                },
                                {
                                    "word": "mixed metaphor",
                                    "reading": "/mɪkst ˈmet.ə.fɔːr/",
                                    "pos": "noun phrase",
                                    "meaning": "lỗi pha trộn hai ẩn dụ không ăn nhập hình ảnh trong cùng một câu gây hiệu ứng buồn cười ngoài ý muốn",
                                    "example": "Saying 'Once we iron out the bottlenecks, this project will really set sail' produces an awkward mixed metaphor.",
                                    "example_vi": "Nói 'Một khi chúng ta là phẳng được các cổ chai, dự án này sẽ thực sự căng buồm ra khơi' tạo ra một lỗi trộn ẩn dụ rất ngô nghê.",
                                    "collocations": ["avoid mixed metaphors", "jarring mixed metaphor"],
                                    "context": "Không ai lấy bàn là đi 'là phẳng cổ chai' rồi đem cổ chai 'căng buồm' cả! Người viết C2 luôn giữ nhất quán trường hình ảnh (sustained metaphor).",
                                    "common_mistake": "Ghép ẩn dụ nông nghiệp ('seed funding'), hàng hải ('anchor'), và giải phẫu ('backbone') hỗn loạn trong một mệnh đề.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Chẩn đoán và chữa lỗi Mixed Metaphor & Turgid Platitudes",
                                "steps": [
                                    "Chỉ ra 3 hình ảnh xung đột trong câu: 'If we don't nip this flood in the bud, it will derail our flagship' -> bấm nụ hoa ('nip in the bud') + lũ lụt ('flood') + trật đường ray tàu hỏa ('derail') + soái hạm ('flagship')!",
                                    "Viết lại nhất quán trường hình ảnh hàng hải C2: 'Unless we seal this hull breach early, it could cripple our flagship program.'",
                                ],
                                "worked_example": "Replacing turgid platitudes with a pithy, incisive thesis eliminates bureaucratic obfuscation.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu phê bình phong cách diễn ngôn",
                                "task": "Viết 3 câu nhận xét về ngôn ngữ truyền thông hoặc báo cáo ngành: sử dụng 'obfuscation', 'empty platitudes', 'pithy / incisive', và tránh hoàn toàn lỗi mixed metaphor.",
                                "self_check": [
                                    "Kiểm tra mọi ẩn dụ trong cùng một câu có thuộc cùng một miền hình ảnh không.",
                                    "Không nhầm 'incisive' (phân tích sắc bén) với 'decisive'.",
                                ],
                            },
                            "summary": [
                                "6 khái niệm thẩm định văn phong C2: pithy & incisive (chuẩn mực súc tích sắc bén) đối lập với obfuscation, platitude, turgid prose và lỗi mixed metaphor.",
                            ],
                            "knowledge_connection": {
                                "previous": "Nối tiếp kỷ luật cắt bỏ tautology (Unit 2) và châm biếm veneer (Unit 3) sang lý thuyết tu từ học.",
                                "next": "Học 3 cấu trúc Hùng biện Kinh điển (Chiasmus, Antithesis, Ascending Tricolon) tạo nhịp điệu văn xuôi C2 ở Bài 5.2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U5.1] Câu nào dưới đây mắc lỗi 'mixed metaphor' (trộn lẫn các hình ảnh ẩn dụ xung đột nhau) cần biên tập lại ở cấp độ C2?",
                                [
                                    "Once our task force irons out the remaining bottlenecks, the new curriculum will spread its wings and set sail.",
                                    "Unless legislators seal these fiscal loopholes early, tax erosion will continue to drain municipal reserves.",
                                    "Early mentoring planted the seeds of analytical curiosity that bore fruit in her doctoral dissertation.",
                                    "Stripped of bureaucratic obfuscation, the commissioner's dissent delivered an incisive warning.",
                                ],
                                "Once our task force irons out the remaining bottlenecks, the new curriculum will spread its wings and set sail.",
                                "Câu A va chạm 4 miền hình ảnh hoàn toàn lệch nhau: ủi quần áo ('iron out'), cổ chai thủy tinh ('bottlenecks'), chim sải cánh ('spread its wings') và thuyền căng buồm ('set sail').",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C2 U5.1] Điền danh từ C2 chỉ 'hành vi cố tình viết rối rắm mù mờ để che đậy sự thật': 'Translating simple fee increases into impenetrably dense legalese is an exercise in deliberate ___.'",
                                ["obfuscation"],
                                "'deliberate/bureaucratic obfuscation' = sự cố tình tung hỏa mù ngôn ngữ để che giấu bản chất.",
                                hint="Danh từ 11 chữ cái bắt đầu bằng 'obfusc...'",
                            ),
                            _match(
                                "[C2 U5.1] Nối thuật ngữ phê bình văn phong C2 với nghĩa chính xác:",
                                {
                                    "pithy": "ngắn gọn mà cô đúc sắc lẹm như châm ngôn",
                                    "incisive": "phân tích sắc bén, cắt thẳng vào bản chất cốt lõi",
                                    "platitude": "lời sáo rỗng mòn cũ nghe êm tai nhưng vô bổ",
                                    "turgid": "văn phong phình to, nặng nề khoa trương gây mệt mỏi",
                                },
                                "Làm chủ bộ từ vựng thẩm định này giúp bạn tự biên tập văn bản của mình đạt độ tinh khiết C2.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u5-l2-chiasmus-antithesis-tricolon-rhetoric",
                        "title": "Bài 5.2: Kiến trúc Tu từ Bậc thầy — Antithesis, Chiasmus & Ascending Tricolon",
                        "skill_focus": "grammar",
                        "objective": "Xây dựng các cấu trúc đối ngẫu (Antithesis), giao thoa đảo đối (Chiasmus: A–B → B'–A') và bộ ba tăng tiến âm tiết (Ascending Tricolon) để tạo điểm nhấn đáng nhớ bậc C2.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Kiến tạo phép Antithesis (đối lập hai khái niệm trên hai khung cú pháp song hành cân xứng) và Chiasmus (đảo chéo vị trí A–B thành B–A để phơi bày tác động hai chiều).",
                                "Điều khiển nhịp âm thanh bằng Ascending Tricolon (3 vế song hành có độ dài và sức nặng tăng dần từ vế 1 đến vế 3).",
                            ],
                            "introduction": "Vì sao câu nói của Marshall McLuhan 'We shape our tools, and thereafter our tools shape us' hay câu 'Failing to plan is planning to fail' vang vọng suốt nhiều thập kỷ? Đó là Chiasmus (phép đối chéo A–B / B–A)—đỉnh cao của nghệ thuật đúc câu bậc C2, nơi chính hình học của ngữ pháp trở thành minh chứng cho lập luận.",
                            "grammar": [
                                {
                                    "title": "1. Antithesis (Phép Đối ngẫu) & Chiasmus (Phép Giao thoa Đảo chéo A–B : B–A)",
                                    "formula": "Antithesis: [Parallel Structure 1 with Concept X] ; [Parallel Structure 2 with Opposite Y]  |  Chiasmus: [Element A + Verb + Element B] , and/yet [Element B + Verb' + Element A]",
                                    "usage": "Antithesis làm bật ranh giới phân định sắc như dao giữa hai lựa chọn. Chiasmus đảo ngược chủ thể – tân ngữ hoặc danh từ – bổ ngữ để khắc họa mối quan hệ tương hỗ hoặc nghịch lý biện chứng. QUY TẮC TIẾT CHẾ C2: Dùng tối đa 1 câu Chiasmus ở câu mở màn hoặc câu kết tinh cuối bài!",
                                    "examples": [
                                        "Antithesis: Censors fear what citizens might read; democrats fear what citizens are forbidden to know.",
                                        "Chiasmus: First we design our metrics, and soon enough our metrics redesign us.",
                                        "Chiasmus: A benchmark should measure what we value, lest we come to value only what we can easily measure.",
                                    ],
                                    "common_mistakes": [
                                        "Đảo chéo cơ học vô nghĩa ('We eat the food, and the food eats us'!) -> Chiasmus bậc C2 chỉ thành công khi vế đảo B–A mở ra một SỰ THẬT SÂU SẮC thực sự!",
                                    ],
                                },
                                {
                                    "title": "2. Ascending Tricolon (Bộ Ba Tăng tiến Âm tiết & Trọng lượng — Behaghel's Law)",
                                    "formula": "[Short Limb 1 (2–3 words)] , [Medium Limb 2 (3–5 words)] , and [Longest Climactic Limb 3 (6–9 words)]",
                                    "usage": "Theo quy luật trọng lượng cuối câu (end-weight principle) của ngữ âm tiếng Anh, đặt vế ngắn đanh ở đầu và vế dài giàu chi tiết nhất ở vị trí thứ ba tạo độ vang kết đoạn tự nhiên vượt trội so với xếp vế ngắn cụt lủn ở cuối.",
                                    "examples": [
                                        "Ascending Tricolon (Strong): Unchecked monopolies stifle entry, hollow out supply chains, and quietly subordinate public policy to private balance sheets.",
                                        "Anticlimactic Order (Weak rhythm): Unchecked monopolies quietly subordinate public policy to private balance sheets, hollow out supply chains, and stifle entry.",
                                    ],
                                    "common_mistakes": [
                                        "Xếp vế dài nhất lên đầu rồi kết bằng một vế cụt 2 chữ khiến nhịp câu bị hẫng (trừ khi cố ý tạo hiệu ứng hài hước bathos!).",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Chỉnh nhịp Ascending Tricolon & Đúc câu Chiasmus có chiều sâu",
                                "steps": [
                                    "Sắp xếp lại 3 vế theo trật tự Ascending Tricolon chuẩn âm điệu C2: (a) 'corroding long-term institutional legitimacy', (b) 'delaying repairs', (c) 'inflating debt' -> 'Short-sighted budgets end up delaying repairs, inflating municipal debt, and corroding long-term institutional legitimacy.'",
                                    "Phân tích cặp đảo chéo A–B / B–A trong câu: 'Measure what you value, lest you value only what you measure.' (A=measure, B=value -> B'=value, A'=measure).",
                                ],
                                "worked_example": "Algorithms built to predict our preferences subtly train our preferences to become predictable.",
                            },
                            "independent_practice": {
                                "title": "Sáng tác 1 câu Antithesis, 1 câu Chiasmus & 1 câu Ascending Tricolon",
                                "task": "Viết 3 câu độc lập về chủ đề Giáo dục, Công nghệ hoặc Pháp quyền: (1) Antithesis đối xứng qua dấu chấm phẩy, (2) Chiasmus đảo chéo A–B / B–A có ý nghĩa triết lý thực chất, (3) Ascending Tricolon có độ dài 3 vế tăng dần rõ rệt.",
                                "self_check": [
                                    "Đếm số âm tiết của 3 vế trong câu Tricolon để chắc chắn Vế 1 <= Vế 2 < Vế 3.",
                                    "Kiểm tra câu Chiasmus có thực sự đúng về mặt thực tế ở cả hai chiều không.",
                                ],
                            },
                            "summary": [
                                "Ba vũ khí tu từ cấu trúc bậc C2: Antithesis (đối ngẫu phân ranh giới), Chiasmus (đảo chéo A–B -> B–A phơi bày tương tác ngược) và Ascending Tricolon (bộ ba tăng tiến trọng lượng âm tiết).",
                            ],
                            "knowledge_connection": {
                                "previous": "Đưa tiêu chuẩn 'pithy & incisive' của Bài 5.1 thành các khuôn hình cú pháp cụ thể.",
                                "next": "Đọc phân tích bài diễn văn tu từ bậc thầy về Quản trị Sự chú ý (The Political Economy of Attention) ở Bài 5.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U5.2] Câu nào dưới đây là ví dụ chuẩn xác nhất của phép tu từ 'Chiasmus' (giao thoa đảo chéo A–B -> B–A) có chiều sâu lập luận C2?",
                                [
                                    "Societies first invent metrics to serve public goals, yet soon reshape public goals to serve their metrics.",
                                    "Modern societies carefully invent metrics, systematically collect annual statistics, and publish transparent oversight reports.",
                                    "Although quantitative metrics remain useful for policy planning, many widely cited indicators remain structurally incomplete.",
                                    "Had societies invented clearer accountability metrics decades ago, annual institutional audit reports would have greatly improved.",
                                ],
                                "Societies first invent metrics to serve public goals, yet soon reshape public goals to serve their metrics.",
                                "Đảo chéo chính xác hai thành tố 'metrics' (A) và 'public goals' (B) thành 'public goals' (B) và 'metrics' (A) để phơi bày hiện tượng tha hóa chỉ số.",
                                "grammar_practice",
                            ),
                            _mcq(
                                "[C2 U5.2] Câu nào sắp xếp 3 nhánh vị ngữ theo đúng nhịp 'Ascending Tricolon' (độ dài và sức nặng âm điệu tăng tiến dần đến cuối câu)?",
                                [
                                    "Rigorous peer review filters errors, sharpens causal logic, and safeguards the cumulative integrity of public science.",
                                    "Rigorous peer review safeguards the cumulative integrity of public science, sharpens causal logic, and filters errors.",
                                    "Rigorous peer review sharpens causal logic, safeguards the cumulative integrity of public science, and errors are filtered.",
                                    "Filtering errors, rigorous peer review safeguards public science integrity and sharpens.",
                                ],
                                "Rigorous peer review filters errors, sharpens causal logic, and safeguards the cumulative integrity of public science.",
                                "Độ dài tăng tiến nhịp nhàng từ 2 từ ('filters errors') -> 3 từ ('sharpens causal logic') -> 9 từ cao trào ('safeguards the cumulative integrity of public science') đồng thời giữ nguyên phép song hành động từ.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C2 U5.2] Điền động từ nguyên mẫu (5 chữ cái) hoàn tất câu Chiasmus kinh điển về đo lường chính sách: 'Benchmark what you value, lest you ___ only what is effortless to benchmark.'",
                                ["value"],
                                "Đảo chéo 'Benchmark (A) ... value (B)' sang 'value (B) ... benchmark (A)' kèm cấu trúc giả định sau 'lest' ('lest you value').",
                                hint="Động từ 5 chữ cái lặp lại đảo chéo từ vế đầu",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u5-l3-rhetorical-discourse-analysis-reading",
                        "title": "Bài 5.3: Đọc sâu Phê bình Hùng biện — Orwell's Legacy & Bureaucratic Prose Today",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài tiểu luận phê bình ngôn ngữ – chính trị bậc C2 (~300 từ) lấy cảm hứng từ truyền thống phân tích văn xuôi công cộng, giải phẫu cơ chế bị động hóa xóa chủ thể và cách nhịp điệu câu phục hồi trách nhiệm.",
                        "estimated_minutes": 27,
                        "content": {
                            "learning_objectives": [
                                "Phân tích mối liên hệ hữu cơ giữa sự suy thoái câu chữ ('turgid passives & bloodless abstractions') và sự trốn tránh trách nhiệm đạo đức.",
                                "Nhận diện trực tiếp cách tác giả tự thực hành đúng điều mình viết thông qua Antithesis, Ascending Tricolon và Chiasmus ở câu kết.",
                            ],
                            "introduction": "Từ tiểu luận bất hủ *Politics and the English Language* của George Orwell đến phân tích diễn ngôn hiện đại, một nguyên lý C2 luôn đứng vững: ngôn từ lộn xộn làm tư duy mục ruỗng, và đến lượt tư duy mục ruỗng lại sản sinh ngôn từ dối trá hơn. Bài đọc dưới đây khảo sát căn bệnh đó trong thế kỷ 21.",
                            "reading": {
                                "title": "Bloodless Verbs: How Institutional Euphemism Erases Human Agency",
                                "passage": (
                                    "When an institution wishes to confess error without accepting blame, its first casualty is the active transitive verb. "
                                    "Patients are not injured by understaffed wards; 'suboptimal clinical outcomes are experienced.' "
                                    "Workers are not laid off by an over-leveraged board; 'workforce synergies are unlocked amid headwinds.' "
                                    "Such turgid formulations are rarely accidental slips of style. "
                                    "Grammatical obfuscation performs precise political labor: by severing acts from actors, agentless passives and swollen nominalizations turn human choices into weather events for which nobody stands accountable.\n\n"
                                    "Notice too how dead metaphors cushion conscience. "
                                    "Executives who would recoil from describing concrete families losing health coverage speak serenely of 'trimming fat,' 'streamlining footprints,' or 'sunsetting legacy obligations'—mixed or anesthetized images that interpose a screen of managerial abstraction between decision and consequence. "
                                    "Where vivid nouns awaken moral imagination, prefabricated platitudes put it back to sleep.\n\n"
                                    "Restoring integrity to public discourse therefore begins at the level of syntax. "
                                    "Incisive prose names the actor, specifies the stakes, and measures every euphemism against lived human cost. "
                                    "Clear thinking demands honest language, yet honest language also disciplines our thinking—forcing institutions to confront in plain daylight what opaque jargon allowed them to evade in the dark."
                                ),
                                "translation": (
                                    "Khi một định chế muốn thú nhận sai sót mà không chịu nhận trách nhiệm, nạn nhân đầu tiên của nó chính là ngoại động từ chủ động. "
                                    "Bệnh nhân không bị tổn thương bởi các khoa phòng thiếu nhân sự; mà là 'các kết quả lâm sàng dưới mức tối ưu đã được trải nghiệm'. "
                                    "Người lao động không bị sa thải bởi một hội đồng quản trị vay nợ quá đà; mà là 'hiệu ứng cộng hưởng nhân lực được mở khóa giữa những cơn gió ngược'. "
                                    "Những cách diễn đạt sưng phồng nặng nề ấy hiếm khi là sự sơ sẩy tình cờ về phong cách. "
                                    "Sự tung hỏa mù ngữ pháp thực hiện một công việc chính trị hết sức chính xác: bằng cách chặt đứt hành vi khỏi người thực hiện, câu bị động khuyết chủ thể và những cụm danh từ hóa phình to đã biến các lựa chọn của con người thành những hiện tượng thời tiết mà chẳng một ai phải đứng ra chịu trách nhiệm.\n\n"
                                    "Hãy để ý thêm cách những ẩn dụ chết làm tấm đệm ru ngủ lương tâm. "
                                    "Những giám đốc vốn sẽ chùn bước nếu phải mô tả những gia đình bằng xương bằng thịt mất bảo hiểm y tế lại có thể nói đầy thanh thản về việc 'gọt bớt mỡ thừa', 'tinh gọn dấu chân', hay 'đưa các nghĩa vụ cũ về hoàng hôn'—những hình ảnh pha tạp hoặc đã bị gây tê giúp dựng lên một bức màn trừu tượng quản trị ngăn giữa quyết định và hệ quả. "
                                    "Ở nơi danh từ sống động đánh thức trí tưởng tượng đạo đức, những lời sáo ngữ đúc sẵn lại ru nó ngủ trở lại.\n\n"
                                    "Vì thế, khôi phục tính liêm chính cho diễn ngôn công cộng phải bắt đầu ngay từ cấp độ cú pháp. "
                                    "Văn xuôi sắc bén gọi thẳng tên chủ thể hành động, chỉ rõ cái giá phải trả, và đối chiếu mọi uyển ngữ với tổn phí đời sống thực của con người. "
                                    "Tư duy sáng rõ đòi hỏi ngôn từ trung thực, song ngôn từ trung thực đến lượt mình cũng rèn giũa kỷ luật cho tư duy—buộc các thiết chế phải đối diện giữa ánh sáng ban ngày với những gì mà biệt ngữ mù mờ từng cho phép họ lẩn tránh trong bóng tối."
                                ),
                                "strategy_tips": [
                                    "Chiêm ngưỡng 3 tuyệt kỹ tu từ Bài 5.2 hội tụ ở nửa cuối bài: (1) Antithesis cuối đoạn 2 ('Where vivid nouns awaken moral imagination, prefabricated platitudes put it back to sleep'), (2) Ascending Tricolon ở câu 2 đoạn 3 ('names the actor [3], specifies the stakes [3], and measures every euphemism against lived human cost [8]'), (3) Chiasmus + Antithesis light/dark ở câu kết ('Clear thinking demands honest language, yet honest language also disciplines our thinking... plain daylight / evade in the dark').",
                                    "Lưu ý: Bị động KHÔNG phải lúc nào cũng xấu (khoa học dùng bị động khi quy trình quan trọng hơn người làm), nhưng bài đọc chỉ đích danh sự lạm dụng 'agentless passives' ĐỂ TRỐN TRÁCH NHIỆM ('grammatical obfuscation').",
                                ],
                                "key_vocabulary": [
                                    {"word": "agentless passives", "meaning": "câu bị động lược bỏ hoàn toàn tác nhân thực hiện hành động (không có 'by...')"},
                                    {"word": "anesthetized images", "meaning": "những hình ảnh ngôn từ đã bị 'gây tê', làm mất cảm giác về nỗi đau/hệ quả thật"},
                                    {"word": "sunsetting legacy obligations", "meaning": "biệt ngữ doanh nghiệp mỹ miều hóa việc cắt bỏ quyền lợi/hỗ trợ cũ"},
                                    {"word": "lived human cost", "meaning": "cái giá thực tế mà con người bằng xương bằng thịt phải gánh chịu"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Giải phẫu 'Công việc Chính trị của Ngữ pháp' (Political Labor of Syntax)",
                                "steps": [
                                    "So sánh cặp câu ở đoạn 1: 'An understaffed ward injured three patients' vs. 'Suboptimal clinical outcomes were experienced' — những thông tin nào đã bị xóa sổ ở câu thứ hai?",
                                    "Chỉ ra cấu trúc Chiasmus ở câu cuối cùng và giải thích vì sao chiều thứ hai ('honest language disciplines our thinking') lại quan trọng không kém chiều thứ nhất.",
                                ],
                                "worked_example": "Agentless passive + abstract nominalization deletes both cause ('understaffed ward') and moral severity ('injured') -> syntax becomes an alibi.",
                            },
                            "independent_practice": {
                                "title": "Dịch ngược 2 câu uyển ngữ hành chính về câu chủ động sắc bén C2",
                                "task": "Cho câu thông cáo mù mờ: 'Regrettably, unauthorized credential exposures were experienced during a transitional security optimization.' Hãy viết lại 1 câu chủ động minh bạch nêu rõ chủ thể/hệ quả, sau đó viết 2 câu bình luận dùng 1 Antithesis hoặc Ascending Tricolon.",
                                "self_check": [
                                    "Ngoại động từ chủ động rõ chủ thể.",
                                    "Nhịp câu Tricolon tăng tiến tự nhiên.",
                                ],
                            },
                            "summary": [
                                "Phê bình diễn ngôn bậc C2 chỉ ra cách cú pháp (agentless passives, swollen nominalizations, anesthetized metaphors) có thể bị biến thành công cụ xóa dấu vết trách nhiệm, và cách tu từ minh xác phục hồi sự thật.",
                            ],
                            "knowledge_connection": {
                                "previous": "Hội tụ xuất sắc từ vựng Bài 5.1 và 3 khuôn hình tu từ Bài 5.2 trong một văn bản mẫu mực.",
                                "next": "Luyện nghe buổi mổ xẻ bài phát biểu khủng hoảng truyền thông giữa chuyên gia tu từ học và giám đốc truyền thông ở Bài 5.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U5.3] Theo đoạn 1, câu bị động khuyết chủ thể ('suboptimal clinical outcomes are experienced') thực hiện chức năng ngầm ('political labor') gì?",
                                [
                                    "Tách rời hành vi khỏi chủ thể gây ra, biến các quyết định của con người thành như hiện tượng tự nhiên không ai phải chịu trách nhiệm.",
                                    "Giúp bệnh nhân và gia đình dễ dàng tiếp cận, đọc hiểu hồ sơ bệnh án chuyên môn hơn so với cách viết chủ động trực diện.",
                                    "Tăng tốc độ bàn giao thông tin lâm sàng khẩn cấp và giảm thiểu hiểu nhầm giữa các kíp trực điều dưỡng trong bệnh viện.",
                                    "Tuân thủ quy chuẩn bắt buộc của văn phong ngữ pháp tiếng Anh học thuật cổ điển vốn cấm sử dụng động từ ngoại động ở thể chủ động.",
                                ],
                                "Tách rời hành vi khỏi chủ thể gây ra, biến các quyết định của con người thành như hiện tượng tự nhiên không ai phải chịu trách nhiệm.",
                                "Đoạn 1 phân tích rõ: 'by severing acts from actors, agentless passives and swollen nominalizations turn human choices into weather events for which nobody stands accountable.'",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C2 U5.3] Câu 'Where vivid nouns awaken moral imagination, prefabricated platitudes put it back to sleep' ở cuối đoạn 2 sử dụng thủ pháp tu từ chính nào?",
                                [
                                    "Antithesis (Phép đối ngẫu song hành hai khái niệm và hành động trái ngược nhau: vivid nouns/awaken vs. prefabricated platitudes/put back to sleep).",
                                    "Mixed metaphor (Lỗi pha trộn hai hình ảnh ẩn dụ không tương thích về giấc ngủ và trí tưởng tượng gây rối nghĩa).",
                                    "Mandative Subjunctive (Thức giả định quy phạm dùng động từ nguyên mẫu không chia để áp đặt nghĩa vụ pháp lý).",
                                    "Conditional Inversion (Phép đảo ngữ câu điều kiện loại 3 trang trọng lược bỏ liên từ 'If' để nhấn mạnh giả định quá khứ).",
                                ],
                                "Antithesis (Phép đối ngẫu song hành hai khái niệm và hành động trái ngược nhau: vivid nouns/awaken vs. prefabricated platitudes/put back to sleep).",
                                "Hai vế đối xứng chặt chẽ từng thành phần ('vivid nouns' <-> 'prefabricated platitudes'; 'awaken' <-> 'put back to sleep') tạo nên phép Antithesis sắc lẹm.",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C2 U5.3] Đúng hay Sai: Câu kết bài dùng phép đảo chéo Chiasmus ('Clear thinking demands honest language, yet honest language also disciplines our thinking') để khẳng định mối tác động hai chiều giữa tư duy và ngôn ngữ.",
                                True,
                                "Đúng — đảo chéo 'Clear thinking (A) -> honest language (B)' sang 'honest language (B) -> our thinking (A)' chứng minh viết trung thực chính là kỷ luật rèn giũa tư duy.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u5-l4-speechwriting-critique-listening",
                        "title": "Bài 5.4: Luyện nghe Biên tập Diễn văn C2 — Rewriting an Evasive Crisis Statement",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu buổi làm việc trực tiếp giữa Chủ tịch Hội đồng và Chuyên gia Diễn văn C2 khi cắt bỏ biệt ngữ né trách nhiệm để viết lại lời xin lỗi công chúng đanh thép, có nhịp điệu.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Nghe nhận diện sự khác biệt tức thì về độ tin cậy giữa bản nháp PR ('mistakes were experienced amid headwinds') và bản biên tập C2 ('we underinvested... we are compensating...').",
                                "Phân tích cách chuyên gia diễn văn dùng Ascending Tricolon và Antithesis để khôi phục uy tín lãnh đạo.",
                            ],
                            "introduction": "Không gì rèn kỹ năng biên tập C2 nhanh bằng việc nghe trực tiếp hai phiên bản của cùng một thông điệp đặt sát cạnh nhau: một bản trơn tuột đầy 'obfuscation' do bộ phận né rủi ro soạn, và một bản 'pithy, incisive' xứng tầm lãnh đạo thực thụ.",
                            "listening": _c2_listening(
                                scenario="Phòng họp chuẩn bị điều trần công khai sau sự cố gián đoạn dịch vụ đường sắt ngoại ô kéo dài 3 ngày giữa Chủ tịch Tập đoàn ( Eleanor) và Cố vấn Diễn văn Trưởng (Marcus).",
                                transcript=(
                                    "Eleanor: Marcus, external PR sent over this opening statement for tomorrow's hearing: 'Regrettably, service discontinuities were experienced across suburban corridors as legacy signaling assets interacted suboptimally with winter precipitation.' Thoughts?\n"
                                    "Marcus: If your goal is to infuriate stranded commuters within twelve seconds, Eleanor, read it verbatim. It's pure bureaucratic obfuscation—thirty words devoid of a single human subject, capped off by blaming 'winter precipitation' as though January frost in northern Europe were an unforeseen cosmic anomaly.\n"
                                    "Eleanor: Legal worried that active verbs might invite compensation claims.\n"
                                    "Marcus: Passengers are already entitled to statutory refunds; evasive platitudes won't shield our balance sheet, yet they will destroy our remaining credibility. Listen to the alternative: 'For three days, our signaling failures stranded commuters. We deferred relay replacements to protect short-term margins, and that choice proved myopic. Beginning Monday, we are refunding every weekly pass automatically, publishing daily repair audits, and ring-fencing eighty million euros to modernize every junction before next winter.'\n"
                                    "Eleanor: Crisp, candid, and impossible to misread. Let's cut the PR draft and go with yours."
                                ),
                                transcript_vi=(
                                    "Eleanor: Marcus này, công ty PR bên ngoài vừa gửi qua lời phát biểu mở đầu cho buổi điều trần ngày mai: 'Đáng tiếc là các gián đoạn dịch vụ đã được trải nghiệm dọc các hành lang ngoại ô khi tài sản tín hiệu cũ tương tác dưới mức tối ưu với lượng giáng thủy mùa đông.' Anh thấy sao?\n"
                                    "Marcus: Nếu mục tiêu của bà là chọc giận hành khách mắc kẹt chỉ trong vòng mười hai giây, Eleanor à, thì cứ đọc nguyên văn bản đó. Đó là thứ hỏa mù hành chính nguyên chất—ba mươi chữ không có nổi một chủ thể con người nào, chốt lại bằng màn đổ lỗi cho 'lượng giáng thủy mùa đông' cứ như thể sương giá tháng Giêng ở Bắc Âu là một dị thường vũ trụ không thể lường trước vậy.\n"
                                    "Eleanor: Bộ phận pháp chế lo rằng dùng động từ chủ động có thể kéo theo yêu cầu đòi bồi thường.\n"
                                    "Marcus: Hành khách vốn đã được hưởng hoàn tiền theo luật định rồi; những lời sáo ngữ né tránh chẳng bảo vệ được bảng cân đối của chúng ta, nhưng chắc chắn sẽ phá hủy chút uy tín còn sót lại. Bà hãy nghe thử bản thay thế này: 'Suốt ba ngày qua, lỗi hệ thống tín hiệu của chúng tôi đã làm hành khách mắc kẹt. Chúng tôi đã trì hoãn thay thế rơ-le để bảo vệ biên lợi nhuận ngắn hạn, và lựa chọn đó tỏ ra thiển cận. Bắt đầu từ thứ Hai, chúng tôi sẽ tự động hoàn tiền mọi vé tuần, công bố kiểm toán sửa chữa hằng ngày, và khoanh riêng tám mươi triệu euro để hiện đại hóa toàn bộ các nút giao trước mùa đông tới.'\n"
                                    "Eleanor: Gọn đanh, thẳng thắn và không thể hiểu sai đi đâu được. Bỏ bản nháp PR đi, ta dùng bản của anh."
                                ),
                                key_expressions=[
                                    "read it verbatim (đọc nguyên văn từng chữ — dùng mỉa mai sắc lạnh ở câu mở lời của Marcus!)",
                                    "thirty words devoid of a single human subject (chẩn đoán trúng tim đen căn bệnh câu bị động khuyết chủ thể)",
                                    "evasive platitudes won't shield our balance sheet, yet they will destroy our credibility (Antithesis phân định rạch ròi lợi – hại)",
                                    "refunding every weekly pass..., publishing daily repair audits, and ring-fencing eighty million euros... (Ascending Tricolon 3 hành động tăng tiến!)",
                                ],
                                listening_strategy="Đối chiếu trực tiếp 2 chi tiết: (1) Cách bản PR gọi 'tuyết/sương giá' là 'winter precipitation' và lỗi bảo trì là 'interacted suboptimally' vs. (2) Câu Ascending Tricolon 3 cam kết hành động ở cuối bản viết lại của Marcus.",
                            ),
                            "guided_practice": {
                                "title": "Đo độ chênh tu từ giữa Bản Nháp PR và Bản Biên tập C2",
                                "steps": [
                                    "Đếm độ dài của 3 nhánh trong câu Ascending Tricolon của Marcus: (1) 'refunding every weekly pass automatically' [5 words], (2) 'publishing daily repair audits' [4 words — crisp beat], (3) 'and ring-fencing eighty million euros to modernize every junction before next winter' [12 words — climactic structural commitment!].",
                                    "Vì sao lập luận pháp lý ('sợ bị đòi bồi thường') bị Marcus bác bỏ gọn gàng?",
                                ],
                                "worked_example": "Statutory refunds already apply -> obfuscation buys zero legal protection at the cost of total reputational ruin.",
                            },
                            "independent_practice": {
                                "title": "Thực hành biên tập nói 75 giây: Biến thông cáo mù mờ thành tuyên bố C2",
                                "task": "Đọc to câu PR mù mờ: 'Data latency anomalies were encountered by certain users amid peak traffic synergies', chẩn đoán ngắn gọn lỗi 'obfuscation' của nó, rồi đọc bản tuyên bố chủ động 3 câu kết bằng một Ascending Tricolon.",
                                "self_check": [
                                    "Có chủ ngữ con người/tổ chức ('We / Our engineering team') chịu trách nhiệm rõ ràng.",
                                    "Vế thứ ba của Tricolon là cam kết cải cách dài hạn có trọng lượng lớn nhất.",
                                ],
                            },
                            "summary": [
                                "Biên tập diễn văn C2 thay thế bị động trốn trách nhiệm và mỹ từ gây tê ('winter precipitation') bằng chủ ngữ trực diện, thừa nhận 'myopic choice' và kết bằng Ascending Tricolon hành động.",
                            ],
                            "knowledge_connection": {
                                "previous": "Hiện thực hóa bằng âm thanh những nguyên lý phê bình văn xuôi công cộng của Bài 5.3.",
                                "next": "Thực hành Biên tập Tinh chuẩn & Viết Phản biện Học thuật C2 ở Bài 5.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U5.4] Marcus phê phán bản nháp mở đầu của công ty PR ở những điểm cụ thể nào?",
                                [
                                    "Dùng 30 từ bị động mù mờ không có một chủ thể con người nào và đổ lỗi cho thời tiết mùa đông Bắc Âu như thể đó là dị thường không thể lường trước.",
                                    "Bản nháp bị đánh giá là quá ngắn gọn, thiếu bối cảnh kỹ thuật và thừa nhận quá nhiều trách nhiệm trực tiếp của hội đồng quản trị.",
                                    "Bản nháp tự ý cam kết khoanh riêng ngân sách tám mươi triệu euro nâng cấp tín hiệu mà chưa thông qua phê duyệt của phòng tài chính.",
                                    "Bản nháp lạm dụng quá nhiều thủ pháp hùng biện cổ điển như Chiasmus và Ascending Tricolon khiến văn phong nghe thiếu chân thành.",
                                ],
                                "Dùng 30 từ bị động mù mờ không có một chủ thể con người nào và đổ lỗi cho thời tiết mùa đông Bắc Âu như thể đó là dị thường không thể lường trước.",
                                "Marcus chỉ thẳng: 'pure bureaucratic obfuscation—thirty words devoid of a single human subject, capped off by blaming winter precipitation...'.",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C2 U5.4] Vì sao Marcus khẳng định việc dùng ngôn từ né tránh cũng không hề mang lại lợi ích pháp lý như bộ phận luật lo ngại?",
                                [
                                    "Vì hành khách vốn đã có quyền được hoàn tiền theo luật định; lối nói sáo rỗng né tránh không che chắn được tài chính mà chỉ hủy hoại uy tín còn lại.",
                                    "Vì quy định tòa án hành chính cấm các công ty vận tải đường sắt thuê đơn vị tư vấn truyền thông bên ngoài soạn thảo phát ngôn.",
                                    "Vì thực tế thống kê cho thấy không có chuyến tàu ngoại ô nào bị chậm quá ba mươi phút nên công ty không phải bồi thường.",
                                    "Vì hợp đồng bảo hiểm thời tiết sẽ tự động bồi hoàn 100% toàn bộ chi phí thay mới hệ thống rơ-le tín hiệu lẫn tiền hoàn vé.",
                                ],
                                "Vì hành khách vốn đã có quyền được hoàn tiền theo luật định; lối nói sáo rỗng né tránh không che chắn được tài chính mà chỉ hủy hoại uy tín còn lại.",
                                "Ông giải thích rõ: 'Passengers are already entitled to statutory refunds; evasive platitudes won't shield our balance sheet, yet they will destroy our remaining credibility.'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C2 U5.4] Đúng hay Sai: Câu cuối trong bản viết lại của Marcus kết thúc bằng một bộ ba hành động tăng tiến (Ascending Tricolon): hoàn tiền vé tuần tự động, công bố kiểm toán sửa chữa hằng ngày, và khoanh riêng 80 triệu euro hiện đại hóa toàn bộ nút giao.",
                                True,
                                "Đúng — đây là một Ascending Tricolon mẫu mực đi từ khắc phục tức thì đến cam kết vốn đầu tư cấu trúc dài hạn.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-l02-rhetorical-editing-precision",
                        "title": "Bài 5.5: Thực hành C2 — Biên tập Sắc thái (Register Precision), Nhịp điệu Tu từ & Phản biện Học thuật",
                        "skill_focus": "writing",
                        "objective": "Phát hiện sự lệch thanh ghi (register mismatch), cắt gọt triệt để văn phong phình to (turgid obfuscation & mixed metaphors) và sáng tác văn bản phản biện học thuật bậc C2 (250–300 từ) giàu nhịp điệu tu từ.",
                        "estimated_minutes": 30,
                        "content": {
                            "learning_objectives": [
                                "Biên tập một đoạn văn dài dòng, lệch thanh ghi hoặc trộn ẩn dụ thành những câu C2 tinh gọn, chuẩn mực.",
                                "Viết bài Phản biện & Tái định hình Diễn ngôn (250–300 từ) kết hợp có chủ đích Antithesis, Ascending Tricolon và tối thiểu 1 câu Chiasmus chốt bài.",
                            ],
                            "introduction": "Bài tổng kết Unit 5 (nâng cấp toàn diện bài thực hành cốt lõi về Biên tập Sắc thái & Phản biện Học thuật C2) đặt cây bút biên tập trưởng vào tay bạn: gọt bỏ mọi lớp mỡ ngôn từ dư thừa và đúc lại lập luận bằng kiến trúc tu từ sắc lạnh, vang vọng.",
                            "vocabulary": [
                                {
                                    "word": "nuanced",
                                    "reading": "/ˈnuː.ɑːnst/",
                                    "pos": "adjective",
                                    "meaning": "tinh tế, phân tầng nhiều sắc thái thay vì quy giản trắng đen",
                                    "example": "A nuanced appraisal distinguishes structural underfunding from pedagogical failure.",
                                    "example_vi": "Một đánh giá tinh tế phân biệt rõ tình trạng thiếu hụt ngân sách cấu trúc với sự thất bại về phương pháp sư phạm.",
                                    "collocations": ["a nuanced appraisal/reading", "finely nuanced"],
                                    "context": "Phẩm chất cốt lõi xuyên suốt mọi bài phê bình C2.",
                                    "common_mistake": "Viết thiếu '-d' thành 'a nuance appraisal' -> ✓ 'a nuanced appraisal'.",
                                },
                                {
                                    "word": "lucid",
                                    "reading": "/ˈluː.sɪd/",
                                    "pos": "adjective",
                                    "meaning": "trong sáng, minh triết, dễ hiểu rành mạch ngay cả khi trình bày tư tưởng cực kỳ phức tạp",
                                    "example": "Truly mastered scholarship expresses abstruse theory in lucid, unpretentious prose.",
                                    "example_vi": "Học thuật thực sự đạt độ chín luôn diễn đạt lý thuyết thâm sâu bằng văn xuôi sáng rõ, không kiểu cách.",
                                    "collocations": ["lucid prose/exposition", "a lucid synthesis"],
                                    "context": "Mục tiêu tối thượng của C2: phức tạp về tư duy nhưng 'lucid' (trong vắt) về biểu đạt — đối cực hoàn toàn của 'turgid'!",
                                    "common_mistake": "Lầm tưởng viết C2 là phải viết câu tối nghĩa khó đọc; C2 đích thực là 'lucid precision'!",
                                },
                            ],
                            "grammar": [
                                {
                                    "title": "Quy trình 3 Bước Biên tập Tinh chuẩn Bậc C2 (Precision Editing Protocol)",
                                    "formula": "Pass 1 (Purge): Cut bloat, tautology & mixed metaphors -> Pass 2 (Calibrate Register): Replace colloquialisms ('totally fell apart') & evasive passives with precise C2 lexis ('proved untenable') -> Pass 3 (Sculpt Cadence): Balance clauses via Antithesis, Ascending Tricolon, or Chiasmus",
                                    "usage": "Nâng cấp bất kỳ bản nháp thô nào lên chuẩn xuất bản học thuật hoặc diễn văn cấp cao.",
                                    "examples": [
                                        "Raw: Due to the fact that the evidence was super weak, the theory totally fell apart. -> Edited C2: Given the paucity of corroborating evidence, the hypothesis proved untenable.",
                                        "Edited C2 Synthesis: Given the persistent mismatch between curriculum pacing and assessment rigor, incremental adjustments have proved insufficient. Only through coherent alignment across pedagogy, feedback, and evaluation can durable proficiency be achieved.",
                                    ],
                                    "common_mistakes": [
                                        "Thay từ suồng sã bằng từ dài nhưng sai trường nghĩa hoặc tạo ra cụm danh từ hóa quan liêu nặng nề.",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Phát biểu 2 phút đóng góp biên tập & phản biện Tuyên bố Sứ mệnh Học thuật",
                                "scenario": "Một tiểu ban đề xuất bản Tuyên bố Chất lượng Giáo dục đầy từ sáo rỗng ('unlocking synergistic learning ecosystems amidst paradigm headwinds'). Hãy phản biện lịch thiệp và đọc bản đề xuất thay thế trong 2 phút.",
                                "sample_dialogue": [
                                    "Subcommittee Chair: We wanted our quality charter to sound forward-looking: 'empowering synergistic learner journeys across paradigm headwinds.'",
                                    "You: Admirable though the ambition is, packing three corporate buzzwords and a weather metaphor into eight words risks sounding more like brochure obfuscation than an academic charter. Platitudes reassure committees, yet lucid commitments guide faculty. Listen to how much sharper our pledge becomes when we name concrete actors and actions: 'We judge our teaching not by the slogans on our prospectus, but by the intellectual independence of our graduates. Every program must define transparent proficiency benchmarks, provide candid formative feedback, and verify that students can synthesize unfamiliar evidence under open scrutiny. Standards exist to serve learners, lest learners be reduced to serving rankings.'",
                                ],
                                "useful_phrases": [
                                    "Platitudes reassure committees, yet lucid commitments guide action. (Antithesis)",
                                    "We judge our craft not by [veneer], but by [substantive outcome].",
                                    "Standards exist to serve learners, lest learners be reduced to serving rankings. (Chiasmus + lest!)",
                                ],
                                "pronunciation_focus": "Đọc chậm và nhấn đối xứng hai đỉnh của câu Chiasmus cuối ('STAN-dards exist to serve LEARN-ers, | lest LEARN-ers be reduced to serving STAN-dards/RANK-ings') để kết thúc đầy uy lực.",
                            },
                            "writing": {
                                "prompt": "Thực hiện bài Viết & Biên tập C2 hai phần (tổng 250–300 từ): (Phần A — 50 từ) Biên tập lại đoạn nháp rườm rà/lệch thanh ghi sau thành đúng 2 câu C2 tinh gọn: 'Due to the fact that at this point in time the audit logs were super incomplete and totally lacked past history, the agency's excuse fell apart and mistakes were experienced when they tried to iron out the flagship's bottlenecks.' (Phần B — 200–250 từ) Viết bài tiểu luận ngắn bàn về vai trò của ngôn ngữ minh xác ('lucid precision') trong khoa học hoặc quản trị công.",
                                "word_count_target": "250–300 từ",
                                "instructions": "Ở Phần A: cắt sạch 100% tautology, tiếng lóng, bị động trốn trách nhiệm và mixed metaphor. Ở Phần B: sử dụng tự nhiên ít nhất 1 Antithesis, 1 Ascending Tricolon, 1 Chiasmus và 3 từ vựng Unit 5 (obfuscation, pithy, platitude, incisive, turgid, lucid).",
                                "sample_answer": (
                                    "Part A — Precision Edit:\n"
                                    "Given the paucity of complete audit logs, the agency's defense proved untenable. "
                                    "By deferring core telemetry repairs, leadership compounded the very operational bottlenecks it had pledged to resolve.\n\n"
                                    "Part B — Commentary on Lucid Precision:\n"
                                    "Across public administration and empirical research alike, turgid prose frequently masquerades as intellectual depth. "
                                    "Yet complexity of thought and obscurity of expression are antithetical virtues. "
                                    "When an institutional report retreats into agentless passives and comforting platitudes, stylistic fog rarely reflects subtle nuance; more often, it signals deliberate obfuscation designed to shield fragile assumptions from scrutiny.\n\n"
                                    "Genuine expertise moves in the opposite direction. "
                                    "Whether diagnosing a liquidity crisis or critiquing a clinical trial, lucid scholarship strips away decorative jargon, names causal mechanisms candidly, and states the exact empirical conditions under which its own claims would stand refuted. "
                                    "Pithy formulation does not flatten reality; rather, it clears away verbal clutter so genuine complexity can be examined without distortion.\n\n"
                                    "Syntax, ultimately, is an ethical choice as much as an aesthetic one. "
                                    "Where opaque rhetoric insulates power from inquiry, incisive prose equips citizens for judgment. "
                                    "Institutions shape the language of public debate, and in time that language shapes what institutions dare to justify. Whenever spokespeople hide preventable staffing failures behind bloodless passive abstractions, they do more than offend stylistic purists; they quietly dull the civic vocabulary required to assign responsibility and demand reform. Clear syntax—naming who acted, who suffered, and what concrete remedy follows—is never mere ornament. Rather, disciplined prose functions as an everyday democratic safeguard, ensuring public hearings examine reality rather than manicured euphemisms."
                                ),
                                "rubric": [
                                    "Điểm mạnh ở Phần A (Precision Editing C2): Khử sạch 100% lỗi ('due to the fact that', 'at this point in time', 'super/totally', 'past history', 'mistakes were experienced', 'iron out flagship bottlenecks') thành 2 câu C2 trong vắt, sắc gọn; cần cải thiện nếu còn sót từ thừa hoặc lệch thanh ghi.",
                                    "Điểm mạnh ở Phần B (Rhetorical Architecture): Tích hợp hoàn hảo Ascending Tricolon ('strips away decorative jargon [4], names causal mechanisms candidly [4], and states the exact empirical conditions... [13]'), Antithesis ('Where opaque rhetoric insulates..., incisive prose equips...') và Chiasmus kết bài ('Institutions shape the language..., and in time that language shapes what institutions...'); cần cải thiện nếu phép đảo chéo gượng ép.",
                                    "Điểm mạnh về Từ vựng Phong cách: Dùng tự nhiên 'paucity', 'untenable', 'turgid prose', 'platitudes', 'deliberate obfuscation', 'lucid scholarship', 'Pithy', 'incisive prose'.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Đối chiếu bản gốc lỗi và bản biên tập 2 câu ở Phần A",
                                "steps": [
                                    "Đếm số từ của câu gốc Phần A (39 từ hỗn độn, 6 lỗi phong cách) so với 2 câu biên tập (29 từ, 0 lỗi, 2 mệnh đề phân tích nhân quả rõ nét).",
                                    "Chỉ ra 3 thiết kế tu từ lớn ở hai đoạn cuối Phần B của bài mẫu.",
                                ],
                                "worked_example": "39 words of bloated slang & mixed metaphor -> 29 words of lucid, active C2 precision.",
                            },
                            "independent_practice": {
                                "title": "Hoàn thành bài Biên tập Phần A + Tiểu luận Tu từ Phần B (250–300 từ)",
                                "task": "Tự tay viết bản biên tập 2 câu của riêng bạn cho Phần A và viết bài bình luận Phần B (200–250 từ), sau đó kiểm định nhịp đọc thành tiếng để cảm nhận độ vang của câu Tricolon và Chiasmus.",
                                "self_check": [
                                    "Đọc to câu Tricolon và câu Chiasmus: nhịp thở phải thuận tai, tự nhiên, không trẹo lưỡi.",
                                    "0 lỗi mixed metaphor, 0 lỗi tautology.",
                                ],
                            },
                            "summary": [
                                "Hoàn thành Unit 5 C2: kết hợp con mắt biên tập sắc lạnh không dung thứ từ thừa với nghệ thuật chạm khắc nhịp điệu hùng biện bậc thầy.",
                            ],
                            "knowledge_connection": {
                                "previous": "Hợp nhất kỷ luật súc tích (Chương 1) và phê bình lớp vỏ ngôn từ (Chương 2) vào năng lực biên tập tu từ.",
                                "next": "Làm Unit 5 Assessment rồi bước sang Unit 6: Phân tích Khung Ẩn dụ Ý thức hệ & Đảo Động từ Nhượng bộ ('Try as they might, ...').",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U5.5] Chọn phương án biên tập súc tích và chuẩn thanh ghi C2 nhất thay cho câu lệch thanh ghi: 'Due to the fact that the evidence was super weak, the theory totally fell apart':",
                                [
                                    "Given the paucity of corroborating evidence, the hypothesis proved untenable.",
                                    "Because the evidence was super weak, the theory totally fell apart.",
                                    "Due to weak past history evidence, the hypothesis ironed out its sails.",
                                    "An experience of falling apart was undergone by the theory at this point in time.",
                                ],
                                "Given the paucity of corroborating evidence, the hypothesis proved untenable.",
                                "Chuyển đổi hoàn hảo từ tiếng lóng/cụm đệm rườm rà sang thanh ghi học thuật tinh chuẩn C2 ('paucity of corroborating evidence', 'proved untenable').",
                                "multiple_choice",
                            ),
                            _match(
                                "[C2 U5.5] Nối cấu trúc C2 với chức năng tu từ – ngữ pháp chính xác:",
                                {
                                    "Had we known...": "Đảo ngữ câu điều kiện loại 3 trang trọng",
                                    "It is vital that he attend": "Mandative Subjunctive (giả định quy phạm)",
                                    "We shape tools, and tools shape us": "Chiasmus (phép giao thoa đảo chéo A-B : B-A)",
                                    "Were it to fail...": "Đảo ngữ giả định loại 2 giảm xác suất",
                                },
                                "Nhận diện chuẩn xác hệ thống cấu trúc trụ cột tạo nên văn phong tiếng Anh C2.",
                            ),
                            _tf(
                                "[C2 U5.5] Đúng hay Sai: Trong câu 'The committee recommended that the clause be amended, lest ambiguous wording invite litigation', cả hai động từ 'be' và 'invite' đều ở dạng giả định chuẩn C2.",
                                True,
                                "Đúng — 'be amended' là Mandative Subjunctive sau 'recommended that', còn 'invite' là Subjunctive nguyên mẫu không '-s' sau 'lest' với chủ ngữ số ít 'ambiguous wording'.",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C2 Unit 5 Assessment] Chọn câu đạt chuẩn cao nhất về cả nhịp Ascending Tricolon, độ trong sáng ('lucid precision') và không mắc lỗi mixed metaphor:",
                        [
                            "Transparent fiscal rules curb waste, discipline borrowing, and preserve generational equity across economic cycles.",
                            "Once fiscal rules iron out the flood of debt, the budget will spread its wings and drop anchor.",
                            "Due to the fact that past history was turgid, mistakes were experienced by fiscal rules.",
                            "Transparent fiscal rules preserve generational equity across economic cycles, discipline borrowing, and waste.",
                        ],
                        "Transparent fiscal rules curb waste, discipline borrowing, and preserve generational equity across economic cycles.",
                        "Câu A song hành hoàn hảo và tăng tiến nhịp nhàng về độ dài âm tiết (2 từ -> 2 từ/5 âm tiết -> 8 từ/21 âm tiết) với trường nghĩa nhất quán.",
                    ),
                    _fill(
                        "[C2 Unit 5 Assessment] Điền tính từ C2 (5 chữ cái, đối lập với 'turgid', ca ngợi văn phong trong sáng, minh triết dễ hiểu ngay cả khi bàn chuyện thâm sâu): 'Even non-specialists could follow the physicist's remarkably ___ explanation of quantum decoherence.'",
                        ["lucid"],
                        "'lucid explanation/prose' = lời giải thích/văn phong sáng rõ, minh triết.",
                        hint="Tính từ 5 chữ cái bắt đầu bằng 'luc...'",
                    ),
                    _tf(
                        "[C2 Unit 5 Assessment] Đúng hay Sai: Một bài luận càng dùng nhiều câu bị động khuyết chủ thể và danh từ hóa trừu tượng khó đọc ('turgid prose') thì càng được chấm điểm cao ở trình độ CEFR C2.",
                        False,
                        "Sai — C2 tôn vinh 'lucid, pithy, incisive precision' (tư duy sâu sắc diễn đạt bằng ngôn từ chính xác, trong sáng, có chủ đích tu từ), không phải sự rườm rà tối nghĩa ('turgid obfuscation').",
                    ),
                    _order(
                        "[C2 Unit 5 Assessment] Sắp xếp các cụm thành câu Antithesis phê bình diễn ngôn chuẩn C2:",
                        ["Where vivid nouns", "awaken", "moral imagination,", "prefabricated platitudes", "put it", "back to sleep."],
                        "Phép đối ngẫu Antithesis cân xứng tuyệt đối giữa hai mệnh đề tạo sức công phá tu từ mạnh mẽ.",
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 6: CONCEPTUAL METAPHOR, IDEOLOGICAL FRAMING & CONCESSIVE VERB FRONTING
            # -----------------------------------------------------------------
            {
                "title": "Unit 6: Conceptual Metaphor, Ideological Framing & Concessive Verb Fronting",
                "description": "Phân tích diễn ngôn phê phán (Critical Discourse Analysis): cách ẩn dụ khái niệm định hướng tư duy chính sách và cấu trúc Đảo Động từ Nhượng bộ ('Try as they might, ...').",
                "lessons": [
                    {
                        "slug": "en-c2-u6-l1-framing-presupposition-vocab",
                        "title": "Bài 6.1: Từ vựng Phân tích Khung Ẩn dụ & Tiền Giả định (disingenuous, pernicious, trope, naturalize, presupposition, conflate)",
                        "skill_focus": "vocabulary",
                        "objective": "Vận dụng chính xác 6 mục từ phân tích diễn ngôn bậc C2 (trope, naturalize, pernicious, disingenuous, presupposition, framing) để bóc tách cách ngôn từ định hướng nhận thức công chúng.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Hiểu và dùng chính xác: rhetorical trope, naturalize (an inequality/policy), pernicious, disingenuous, embedded presupposition, ideological framing.",
                                "Phân biệt rõ 'disingenuous' (giả vờ ngây thơ/thành thật nhưng thực chất thiếu trung thực đầy toan tính) với 'ingenious' (thông minh tài tình) và 'ingenuous' (ngây thơ thật thà!).",
                            ],
                            "introduction": "Ba tính từ tiếng Anh dễ gây tai nạn nhất ngay cả với người học nâng cao là *ingenious* (tài tình), *ingenuous* (chân chất ngây thơ) và *disingenuous* (giả vờ ngây thơ/khiêm tốn một cách không thành thật!). Trong Phân tích Diễn ngôn Phê phán C2, 'a disingenuous apology' và 'a trope that naturalizes policy failure' là những công cụ giải phẫu sắc bén bậc nhất.",
                            "vocabulary": [
                                {
                                    "word": "disingenuous",
                                    "reading": "/ˌdɪs.ɪnˈdʒen.ju.əs/",
                                    "pos": "adjective",
                                    "meaning": "thiếu thành thật một cách tinh vi: giả vờ khách quan, ngây thơ hoặc biết ít hơn thực tế để đánh lạc hướng",
                                    "example": "It was deeply disingenuous of the lobbyist to pose as an ordinary concerned commuter.",
                                    "example_vi": "Thật hết sức thiếu thành thật và giả tạo khi tay vận động hành lang ấy đóng vai một hành khách bình thường đang lo lắng.",
                                    "collocations": ["deeply/patently disingenuous", "a disingenuous defense"],
                                    "context": "Phủ định của 'ingenuous' (/ɪnˈdʒen.ju.əs/ — chân thật hồn nhiên); KHÔNG liên quan tới 'ingenious' (/ɪnˈdʒiː.ni.əs/ — thiên tài khéo léo)!",
                                    "common_mistake": "Nhầm bộ ba kinh điển C2: ingenious (sáng tạo tài tình) vs. ingenuous (ngây thơ chân thật) vs. disingenuous (giả vờ ngây thơ / đạo đức giả tinh vi).",
                                    "confusable_with": "ingenious (tài tình) & ingenuous (hồn nhiên, thật thà)",
                                },
                                {
                                    "word": "pernicious",
                                    "reading": "/pɚˈnɪʃ.əs/",
                                    "pos": "adjective",
                                    "meaning": "độc hại sâu sắc, gây hủy hoại nghiêm trọng một cách tinh vi kéo dài",
                                    "example": "Equating poverty with personal moral failure remains one of policy's most pernicious tropes.",
                                    "example_vi": "Đánh đồng sự nghèo đói với thất bại đạo đức cá nhân vẫn là một trong những mô-típ độc hại nhất của diễn ngôn chính sách.",
                                    "collocations": ["a pernicious myth/effect/influence", "most pernicious"],
                                    "context": "Cường độ lên án cao hơn 'harmful', thường đi cùng 'insidious' để chỉ các định kiến hoặc cơ chế phá hoại âm thầm.",
                                    "common_mistake": "Phát âm sai thành /pɚˈnɪk.əs/; chữ 'ci' đọc là /ʃ/: /pɚˈnɪʃ.əs/.",
                                },
                                {
                                    "word": "trope",
                                    "reading": "/troʊp/",
                                    "pos": "noun",
                                    "meaning": "hình ảnh ẩn dụ, mô-típ tu từ hoặc khuôn mẫu diễn đạt lặp đi lặp lại trong văn hóa/truyền thông",
                                    "example": "Disaster coverage routinely leans on the tired trope of cities 'drowning under waves' of migration.",
                                    "example_vi": "Tin tức thảm họa thường xuyên dựa dẫm vào mô-típ ẩn dụ mòn cũ về những thành phố 'chết chìm dưới những con sóng' di cư.",
                                    "collocations": ["a familiar/tired/rhetorical trope", "subvert a trope"],
                                    "context": "Thuật ngữ chuẩn của cả phê bình văn học lẫn phân tích truyền thông chính trị C2.",
                                    "common_mistake": "Nhầm với 'troupe' (/truːp/ — đoàn kịch / gánh hát!).",
                                    "confusable_with": "troupe (/truːp/ — đoàn nghệ thuật biểu diễn)",
                                },
                                {
                                    "word": "naturalize",
                                    "reading": "/ˈnætʃ.ɚ.ə.laɪz/",
                                    "pos": "verb (critical discourse sense)",
                                    "meaning": "tự nhiên hóa: trình bày một dàn xếp do con người/lịch sử tạo ra như thể đó là quy luật tự nhiên bất biến không thể thay đổi",
                                    "example": "Describing housing crises as 'market droughts' naturalizes zoning choices made by city councils.",
                                    "example_vi": "Mô tả khủng hoảng nhà ở như 'những đợt hạn hán thị trường' đã tự nhiên hóa các lựa chọn quy hoạch vốn do hội đồng thành phố tạo ra.",
                                    "collocations": ["naturalize inequality/hierarchy", "naturalized assumptions"],
                                    "context": "Ngoài nghĩa hành chính 'nhập quốc tịch', nghĩa phê bình diễn ngôn C2 này cực kỳ quan trọng trong khoa học xã hội và nhân văn.",
                                    "common_mistake": "Chỉ biết nghĩa 'nhập tịch' nên không hiểu câu phê bình văn hóa 'Media tropes naturalize contingent hierarchies'.",
                                },
                                {
                                    "word": "presupposition",
                                    "reading": "/ˌpriː.sʌp.əˈzɪʃ.ən/",
                                    "pos": "noun",
                                    "meaning": "tiền giả định: điều được câu chữ mặc nhiên coi là có thật dù không khẳng định trực tiếp để mở ra tranh luận",
                                    "example": "Asking 'How can we curb rampant student laziness?' smuggles in an unverified presupposition.",
                                    "example_vi": "Đặt câu hỏi 'Làm sao kiềm chế sự lười biếng tràn lan của sinh viên?' đã lén cài vào một tiền giả định chưa hề được kiểm chứng.",
                                    "collocations": ["unexamined/tacit presupposition", "presuppose (verb)"],
                                    "context": "Khái niệm ngôn ngữ học ngữ dụng (pragmatics) giúp gọi tên chính xác cơ chế của câu hỏi gài bẫy.",
                                    "common_mistake": "Viết thiếu chữ 'p' kép ở phần '-supp-': 'presupposition'.",
                                },
                                {
                                    "word": "conflate",
                                    "reading": "/kənˈfleɪt/",
                                    "pos": "verb",
                                    "meaning": "nhập nhằng gộp làm một (hai khái niệm lẽ ra phải được phân biệt tách bạch)",
                                    "example": "Partisan commentators routinely conflate healthy skepticism toward a model with denial of science itself.",
                                    "example_vi": "Các nhà bình luận phe phái thường xuyên đánh đồng gộp sự hoài nghi lành mạnh đối với một mô hình cụ thể với thái độ phủ nhận bản thân khoa học.",
                                    "collocations": ["conflate A with B", "a dangerous conflation of"],
                                    "context": "Động từ chuẩn xác nhất ở C1–C2 để chỉ lỗi đánh tráo/trộn lẫn hai phạm trù gần nhau.",
                                    "common_mistake": "Nhầm với 'inflate' (thổi phồng số liệu/lạm phát).",
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân định tam giác dễ nhầm nhất tiếng Anh C2: ingenious / ingenuous / disingenuous",
                                "steps": [
                                    "Điền đúng từng từ vào 3 chỗ trống: (1) 'An ___ folding bridge design won the engineering prize.' -> ingenious (tài tình). (2) 'A child's ___ question silenced the room.' -> ingenuous (hồn nhiên thật thà). (3) 'Claiming ignorance after signing the memo himself was patently ___.' -> disingenuous (giả vờ vô tội thiếu trung thực).",
                                    "Giải thích cách ẩn dụ 'financial tsunami' 'naturalizes' sai lầm quản trị ngân hàng như thế nào.",
                                ],
                                "worked_example": "Conflating regulatory neglect with 'natural market tsunamis' is a disingenuous trope that naturalizes avoidable crises.",
                            },
                            "independent_practice": {
                                "title": "Giải phẫu một khung ẩn dụ truyền thông (85–105 từ)",
                                "task": "Chọn một ẩn dụ thường gặp trên báo chí (ví dụ: gọi AI là 'cơn sóng thần', gọi cạnh tranh thương mại là 'chiến tranh', hoặc gọi việc cắt giảm phúc lợi là 'ăn kiêng thắt lưng buộc bụng'), viết 3–4 câu phân tích nó bằng 'trope', 'naturalize', 'presupposition', và 'pernicious' hoặc 'disingenuous'.",
                                "self_check": [
                                    "Kiểm tra chính tả 'disingenuous' (có 'u' trước 'ous') và 'presupposition'.",
                                    "Dùng đúng 'conflate A with B' nếu kết hợp.",
                                ],
                            },
                            "summary": [
                                "Bộ công cụ Phân tích Diễn ngôn Phê phán C2: disingenuous (khác ingenious & ingenuous!), pernicious, trope (khác troupe!), naturalize (biến lựa chọn xã hội thành như quy luật tự nhiên), presupposition, conflate (A with B).",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng phê bình cú pháp bị động (Unit 5) sang phê bình ẩn dụ khái niệm (Conceptual Metaphor Theory).",
                                "next": "Học cấu trúc Đảo Động từ Nhượng bộ ('Try as they might', 'Fail though it did') & Mệnh đề nhượng bộ bất định ở Bài 6.2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U6.1] Chọn tính từ đúng trong bộ ba kinh điển (ingenious / ingenuous / disingenuous): 'For a tech giant employing forty full-time lobbyists to portray itself as a helpless startup was patently ___.'",
                                ["disingenuous", "ingenious", "ingenuous", "indigenous"],
                                "disingenuous",
                                "'patently disingenuous' = rõ ràng là giả tạo, thiếu thành thật khi cố tình đóng vai ngây thơ yếu thế.",
                                "vocabulary_practice",
                            ),
                            _mcq(
                                "[C2 U6.1] Trong phân tích diễn ngôn phê phán bậc C2, động từ 'naturalize' trong câu 'Meteorological metaphors naturalize financial crashes' mang nghĩa gì?",
                                [
                                    "Khiến những cuộc khủng hoảng do quyết định của con người gây ra trông giống như thiên tai tất yếu không ai có thể ngăn chặn hay chịu trách nhiệm.",
                                    "Thực hiện thủ tục pháp lý cấp quốc tịch chính thức cho các nhà phân tích và chuyên gia quản trị rủi ro tài chính nước ngoài.",
                                    "Tái cơ cấu các ngân hàng thương mại truyền thống thành các quỹ đầu tư bảo tồn hệ sinh thái tự nhiên và khí hậu.",
                                    "Ứng dụng mô hình khí tượng thủy văn để dự báo biến động thị trường chứng khoán đạt độ chính xác ngang với dự báo thời tiết.",
                                ],
                                "Khiến những cuộc khủng hoảng do quyết định của con người gây ra trông giống như thiên tai tất yếu không ai có thể ngăn chặn hay chịu trách nhiệm.",
                                "Nghĩa phê bình diễn ngôn của 'naturalize': khoác chiếc áo quy luật tự nhiên bất biến lên các sản phẩm thể chế do con người tạo ra.",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C2 U6.1] Điền động từ C2 đi với 'with' (đánh đồng, gộp nhập nhằng hai khái niệm khác bản chất làm một): 'Critics warned the prosecutor not to ___ peaceful policy dissent with unlawful obstruction.'",
                                ["conflate"],
                                "'conflate A with B' = trộn lẫn/đánh đồng hai phạm trù lẽ ra phải tách biệt.",
                                hint="Động từ 8 chữ cái bắt đầu bằng 'confl...'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u6-l2-concessive-verb-fronting-universals",
                        "title": "Bài 6.2: Đảo Động từ Nguyên mẫu Nhượng bộ (Try as they might) & Nhượng bộ Phổ quát C2",
                        "skill_focus": "grammar",
                        "objective": "Sử dụng chính xác cấu trúc Đảo động từ nhượng bộ bậc C2 ('Try as legislators might, ...', 'Search though historians did, ...') và cấu trúc Nhượng bộ phổ quát ('Be it A or B, ...', 'However + Adj/Adv + S + may V').",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Làm chủ cấu trúc hiếm và đặc trưng bậc C2: '[Bare Verb] + as / though + Subject + [may / might / will / would / did], Main Clause' ('Try as they might', 'Fail though the initial prototype did').",
                                "Vận dụng cấu trúc Nhượng bộ giả định 'Be it [A] or [B]' (= Whether it is A or B) và 'Much as / Much though + S + V' đúng thanh ghi học thuật – văn chương.",
                            ],
                            "introduction": "Ở C1 (Bài 4.2), bạn đã đảo Tính từ lên đầu câu nhượng bộ ('Impressive though the chart looks...'). Lên cấp độ C2, tiếng Anh còn cho phép đảo chính Động từ nguyên mẫu lên đầu câu đi kèm một trợ động từ khuyết thiếu hoặc 'did' ở cuối mệnh đề phụ ('Try as censors might to suppress the pamphlet, copies circulated within hours')—tạo nên cảm giác nỗ lực cực đại nhưng vẫn bất lực trước quy luật lớn hơn.",
                            "grammar": [
                                {
                                    "title": "1. Concessive Verb Fronting (Đảo Động từ Nguyên mẫu Nhượng bộ: Verb + as/though + S + Modal/did)",
                                    "formula": "[Bare Infinitive Verb] + as / though + Subject + [may / might / will / would / did] (+ complement) , [Main Clause]",
                                    "usage": "Nhấn mạnh rằng dù chủ thể có nỗ lực thực hiện hành động đó đến mức nào ('Try as they might / Search as we may / Argue though defenders will'), hoặc dù hành động đó thực sự đã diễn ra ('Stumble though the pilot did in week one'), kết quả ở mệnh đề chính vẫn đứng vững.",
                                    "examples": [
                                        "Try as spin doctors might to reframe the leak as a routine update, market trust evaporated overnight.",
                                        "Search though archivists did across three ministries, no signed authorization for the transfer surfaced.",
                                        "Disagree though constitutional scholars may on marginal clauses, all concur on judicial review.",
                                    ],
                                    "common_mistakes": [
                                        "Bỏ quên trợ động từ 'may/might/did/will' ở sau chủ ngữ: Sai 'Try as spin doctors to reframe...' -> ✓ BẮT BUỘC có modal hoặc 'did' hứng lại động từ nguyên mẫu đã đảo lên đầu ('Try as spin doctors might...')!",
                                        "Chia quá khứ cả động từ đầu câu khi có 'did': Sai 'Searched though archivists did...' -> ✓ Động từ đầu câu luôn ở dạng NGUYÊN MẪU ('Search though archivists did...')!",
                                    ],
                                },
                                {
                                    "title": "2. Formulaic Disjunctive Subjunctive ('Be it A or B') & 'However + Adj/Adv'",
                                    "formula": "Be it [Noun/Prep Phrase A] or [B] (= Whether it be/is A or B — dùng cho số ít; số nhiều dùng 'Be they A or B')  |  However + [Adj / Adv] + Subject + (may) + Verb , [Main Clause]",
                                    "usage": "'Be it... or...' cô đọng mệnh đề 'Whether a threat originates from state actors or criminal syndicates' thành cụm 6 chữ sắc gọn 'Be it from state actors or criminal syndicates'.",
                                    "examples": [
                                        "Every automated decision affecting basic rights—be it credit scoring, parole triage, or tenancy vetting—warrants human contestability.",
                                        "Be they public agencies or private contractors, operators handling genomic data must adhere to identical safeguards.",
                                        "However ingeniously a monopoly phrases its self-regulation pledge, structural incentives remain unchanged.",
                                    ],
                                    "common_mistakes": [
                                        "Dùng 'However' nối 2 mệnh đề độc lập không có dấu chấm phẩy, hoặc nhầm thứ tự từ trong 'However + Adj + S + V' (Sai: 'However the pledge is ingenious' -> ✓ 'However ingenious the pledge may be').",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Chuyển mệnh đề 'No matter how hard...' sang Verb Fronting & 'Be it... or...'",
                                "steps": [
                                    "Viết lại bằng Concessive Verb Fronting: 'Even though the oil giant lobbied fiercely to delay disclosure rules, parliament passed the bill.' -> 'Lobby though the oil giant did (hoặc Try as the oil giant might) to delay disclosure rules, parliament passed the bill.'",
                                    "Kiểm tra hòa hợp số ít/số nhiều: 'All monopolies—___ (be it / be they) digital platforms or rail cartels—resist interoperability.' -> 'be they' (vì 'monopolies / platforms / cartels' ở số nhiều!).",
                                ],
                                "worked_example": "Try as apologists might to naturalize the crash—be it through storm tropes or complex models—the audit trail points squarely to leverage caps.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu phân tích diễn ngôn sử dụng cú pháp nhượng bộ C2",
                                "task": "Viết 3 câu: (1) mở đầu bằng 'Try as [S] might to...' hoặc '[Verb-bare] though [S] did...', (2) chèn cụm '—be it A or B—' (hoặc 'be they...'), (3) mở đầu bằng 'However + [Adv/Adj] + S + may V, ...'.",
                                "self_check": [
                                    "Động từ đứng đầu câu số 1 ở dạng nguyên mẫu không '-ed/-s' và có 'might/may/did/will' đứng sau chủ ngữ.",
                                    "Chọn đúng 'be it' (số ít) vs. 'be they' (số nhiều).",
                                ],
                            },
                            "summary": [
                                "Concessive Verb Fronting ('[Bare Verb] + as/though + S + might/may/did/will') là dấu ấn cú pháp bậc C2 tạo lực tương phản kịch tính cho nỗ lực bất thành hoặc sự nhượng bộ thực tế.",
                                "'Be it A or B' (số ít) / 'Be they A or B' (số nhiều) nén gọn mệnh đề lựa chọn phổ quát với thanh ghi trang trọng cao.",
                            ],
                            "knowledge_connection": {
                                "previous": "Hoàn tất đỉnh cao cuối cùng của hệ thống mệnh đề nhượng bộ (B2 Although/Despite -> C1 Fronted Adj + though -> C2 Fronted Bare Verb + as/though & Be it/they).",
                                "next": "Đọc hiểu bài phân tích sâu sắc về Ẩn dụ Khái niệm trong Chính sách Công (Lakoff & Framing) ở Bài 6.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U6.2] Chọn câu sử dụng cấu trúc Đảo động từ nhượng bộ (Concessive Verb Fronting) ĐÚNG chuẩn ngữ pháp C2:",
                                [
                                    "Try as public-relations consultants might to rebrand the layoff as empowerment, staff morale plummeted.",
                                    "Tried as public-relations consultants might to rebrand the layoff, staff morale plummeted.",
                                    "Try although public-relations consultants to rebrand the layoff, staff morale plummeted.",
                                    "Try as public-relations consultants rebranded the layoff might, staff morale plummeted.",
                                ],
                                "Try as public-relations consultants might to rebrand the layoff as empowerment, staff morale plummeted.",
                                "Cấu trúc chuẩn: '[Bare Verb: Try] + as/though + [Subject] + [Modal/did: might] + complement, Main Clause'.",
                                "grammar_practice",
                            ),
                            _mcq(
                                "[C2 U6.2] Chọn cụm giả định lựa chọn phổ quát đúng sự hòa hợp số nhiều cho câu: 'Unchecked extractive monopolies—___ colonial trading companies or modern data brokers—invariably lobby against open standards.'",
                                ["be they", "be it", "were it", "whether be"],
                                "be they",
                                "Danh từ quy chiếu 'monopolies / companies / brokers' ở số nhiều nên thức giả định phân lựa dùng 'be they A or B' (= whether they be A or B).",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C2 U6.2] Điền động từ nguyên mẫu (6 chữ cái, nghĩa 'tìm kiếm') mở đầu câu nhượng bộ quá khứ có trợ động từ 'did': '___ though forensic accountants did through seven offshore ledgers, the missing collateral never surfaced.'",
                                ["Search", "search"],
                                "Khi có trợ động từ 'did' ở sau chủ ngữ ('forensic accountants did'), động từ đảo lên đầu câu bắt buộc giữ dạng nguyên mẫu 'Search'.",
                                hint="Động từ nguyên mẫu 6 chữ cái của 'tìm kiếm'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u6-l3-conceptual-metaphor-framing-reading",
                        "title": "Bài 6.3: Đọc sâu Phân tích Khung Ẩn dụ — Metaphors We Legislate By",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài nghiên cứu Phân tích Diễn ngôn Phê phán bậc C2 (~300 từ) chứng minh cách việc đổi khung ẩn dụ tội phạm bạo lực từ 'quái thú săn mồi' sang 'dịch bệnh lây lan' làm đảo chiều hoàn toàn lựa chọn chính sách của công chúng.",
                        "estimated_minutes": 27,
                        "content": {
                            "learning_objectives": [
                                "Hiểu thực nghiệm kinh điển của Thibodeau & Boroditsky về sức mạnh vô thức của ẩn dụ khái niệm (Conceptual Metaphors) đối với phán đoán lý tính.",
                                "Phân tích vì sao người tham gia thí nghiệm không hề nhận ra chính chữ 'beast' hay 'virus' đã lái quyết định của mình.",
                            ],
                            "introduction": "Chúng ta thường tin rằng mình suy nghĩ bằng dữ kiện thuần túy rồi mới dùng ẩn dụ để trang trí lời nói. Ngôn ngữ học nhận thức hiện đại chứng minh điều ngược lại: ẩn dụ chính là đường ray ngầm quyết định giải pháp nào trông 'hợp lý tự nhiên' và giải pháp nào bị loại khỏi tầm mắt ngay từ trước khi tranh luận bắt đầu.",
                            "reading": {
                                "title": "The Unseen Frame: How Conceptual Metaphors Pre-Select Public Policy",
                                "passage": (
                                    "Try as voters and legislators might to evaluate public problems through dispassionate statistics alone, reasoning rarely operates outside metaphorical scaffolding. "
                                    "In a landmark series of cognitive-linguistics experiments, participants read two crime reports about a fictional city containing identical numerical trends, differing solely in a single framing noun. "
                                    "Where crime was described as a 'wild beast preying on neighborhoods,' readers overwhelmingly prescribed punitive enforcement—longer prison sentences and armed patrols. "
                                    "Where the very same figures were framed as a 'virus infecting the city,' respondents pivoted toward root-cause diagnostics: youth employment, lighting, and poverty reduction.\n\n"
                                    "Most revealing, however, was what happened afterward. "
                                    "Asked to explain their choice, scarcely a single participant cited the metaphor; almost everyone pointed earnestly to the statistics—numbers that had in fact remained invariant across both groups. "
                                    "Here lies the insidious power of framing: a well-chosen trope smuggles its own remedial logic in through the back door, naturalizing one policy menu while rendering alternatives invisible.\n\n"
                                    "Recognizing this dynamic does not imply that all metaphors are equally disingenuous—be they hydrological images of 'capital flows,' biological tropes of 'contagion,' or mechanical models of 'economic overheating.' "
                                    "Abstract systems cannot be discussed without figurative analogies. "
                                    "Critical literacy at the highest level consists not in banishing metaphor—an unattainable ideal—but in interrogating its hidden presuppositions: asking what a prevailing frame illuminates, what human agency it obscures, and whose interests its 'common-sense' remedies quietly serve."
                                ),
                                "translation": (
                                    "Dẫu cử tri và các nhà lập pháp có cố gắng đến mấy để đánh giá các vấn đề công cộng thuần túy qua những con số thống kê lạnh lùng không cảm xúc, tư duy lý tính hiếm khi nào vận hành bên ngoài bộ giàn giáo ẩn dụ. "
                                    "Trong một chuỗi thí nghiệm ngôn ngữ học nhận thức mang tính cột mốc, những người tham gia đọc hai bản báo cáo tội phạm về một thành phố giả định chứa các xu hướng số liệu giống hệt nhau, chỉ khác duy nhất ở một danh từ định khung. "
                                    "Ở bản mô tả tội phạm như một 'con thú hoang rình mồi khắp khu phố', độc giả áp đảo kê đơn các biện pháp cưỡng chế trừng phạt—án tù dài hơn và tuần tra vũ trang. "
                                    "Ở bản đóng khung chính những con số y hệt ấy như một 'vi-rút đang lây nhiễm thành phố', người trả lời lại xoay hẳn sang chẩn đoán nguyên nhân gốc rễ: việc làm cho thanh niên, chiếu sáng đô thị và giảm nghèo.\n\n"
                                    "Thế nhưng tiết lộ đắt giá nhất lại nằm ở điều diễn ra ngay sau đó. "
                                    "Khi được hỏi lý do giải thích lựa chọn của mình, hầu như chẳng một người tham gia nào nhắc tới phép ẩn dụ; gần như tất cả đều chỉ tay đầy nghiêm túc vào các con số thống kê—những con số mà trên thực tế được giữ bất biến giữa cả hai nhóm. "
                                    "Chính ở đây phơi bày sức mạnh ngấm ngầm của sự định khung: một mô-típ tu từ được chọn khéo sẽ lén tuồn lô-gic giải pháp của riêng nó qua cửa sau, tự nhiên hóa một thực đơn chính sách trong khi làm các phương án khác trở nên vô hình.\n\n"
                                    "Nhận diện động lực này không hàm ý rằng mọi ẩn dụ đều thiếu trung thực như nhau—dù chúng là hình ảnh thủy văn về 'dòng chảy tư bản', mô-típ sinh học về 'sự lây lan', hay mô hình cơ học về 'nền kinh tế tăng trưởng quá nóng'. "
                                    "Các hệ thống trừu tượng không thể nào được thảo luận nếu thiếu phép loại suy hình tượng. "
                                    "Năng lực đọc phê phán ở tầng bậc cao nhất không nằm ở việc trục xuất hoàn toàn ẩn dụ—một lý tưởng bất khả đạt—mà nằm ở việc chất vấn những tiền giả định ẩn giấu của nó: đặt câu hỏi xem khung nhìn đang thống trị kia soi sáng điều gì, che khuất tác nhân con người nào, và những giải pháp nghe 'thuận lẽ thường' của nó đang âm thầm phục vụ lợi ích cho ai."
                                ),
                                "strategy_tips": [
                                    "Quan sát 3 cấu trúc cú pháp C2 đỉnh cao trong bài: (1) Concessive Verb Fronting mở màn ('Try as voters and legislators might to evaluate...'), (2) Disjunctive Subjunctive số nhiều ('—be they hydrological images..., biological tropes..., or mechanical models...'), (3) Ascending Tricolon 3 câu hỏi gián tiếp ở câu kết ('what a prevailing frame illuminates [5], what human agency it obscures [5], and whose interests its common-sense remedies quietly serve [8]').",
                                    "Nắm vững phát hiện cốt lõi ở đoạn 2: con người tưởng mình quyết định dựa trên số liệu ('invariant numbers'), nhưng chính khung ẩn dụ vô thức đã quyết định cách họ diễn giải số liệu đó.",
                                ],
                                "key_vocabulary": [
                                    {"word": "metaphorical scaffolding", "meaning": "bộ giàn giáo ẩn dụ nâng đỡ và định hình tư duy trừu tượng"},
                                    {"word": "remain invariant", "meaning": "giữ nguyên bất biến, không hề thay đổi giữa các nhóm thử nghiệm"},
                                    {"word": "smuggle (something) in through the back door", "meaning": "lén cài/tuồn một giả định hoặc hệ quả vào một cách không chính thức"},
                                    {"word": "remedial logic", "meaning": "lô-gic lựa chọn phương thuốc/giải pháp khắc phục đi kèm với cách chẩn đoán"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Truy vết 'Remedial Logic' (Lô-gic Giải pháp Kéo theo) của Khung Ẩn dụ",
                                "steps": [
                                    "Vì sao chữ 'beast' tự động kéo tư duy sang bắt nhốt/săn đuổi, còn chữ 'virus' tự động kéo tư duy sang vệ sinh môi trường/phòng dịch gốc rễ?",
                                    "Vì sao tác giả khẳng định ở đoạn 3 rằng xóa bỏ hoàn toàn ẩn dụ là 'an unattainable ideal' (chú ý cách dùng chuẩn 'unattainable' = mục tiêu không thể đạt tới, khác 'untenable'!)?",
                                ],
                                "worked_example": "Beast frame presupposes external predator -> cage/hunt; Virus frame presupposes systemic susceptibility -> prevention/hygiene. Metaphor isn't removable, so C2 readers interrogate what each frame illuminates vs. obscures.",
                            },
                            "independent_practice": {
                                "title": "Phân tích hai khung ẩn dụ cạnh tranh cho cùng một vấn đề (90–110 từ)",
                                "task": "So sánh hai cách gọi Giáo dục Đại học: (Khung 1) 'an investment / consumer marketplace' vs. (Khung 2) 'a civic gymnasium / public commons'. Viết 3–4 câu chỉ ra mỗi khung 'illuminates' điều gì và 'obscures' điều gì, mở đầu bằng 'Try as universities might...' và dùng '—be they... or...—'.",
                                "self_check": [
                                    "Dùng đúng 'Try as [S] might...'.",
                                    "Phân tích khách quan cả hai chiều chứ không bác bỏ sạch trơn phép ẩn dụ.",
                                ],
                            },
                            "summary": [
                                "Đọc phê phán bậc C2 giải mã được tầng tiền giả định vô thức của ẩn dụ khái niệm: hiểu rằng số liệu giống hệt nhau vẫn sinh ra chính sách trái ngược khi bị đặt vào hai khung hình tượng khác nhau.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết tinh trọn vẹn từ vựng Bài 6.1 (naturalize, trope, disingenuous, presupposition) và ngữ pháp Bài 6.2 (Try as... might, be they...).",
                                "next": "Luyện nghe cuộc tranh luận truyền thông chính trị bóc trần hai khung ẩn dụ đối đầu về trí tuệ nhân tạo ở Bài 6.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U6.3] Chi tiết thực nghiệm nào trong đoạn 2 chứng minh rõ nhất sức mạnh ngầm ('insidious power') của khung ẩn dụ đối với nhận thức?",
                                [
                                    "Hầu như không ai nhận ra phép ẩn dụ đã ảnh hưởng đến mình; tất cả đều tin rằng họ chọn giải pháp dựa trên các con số thống kê vốn giống hệt nhau ở cả hai nhóm.",
                                    "Nhóm đọc bản báo cáo mô tả tội phạm như 'vi-rút' thực chất đã được cung cấp bảng số liệu thống kê tỷ lệ tội phạm thấp hơn một nửa so với nhóm đọc bản 'thú hoang'.",
                                    "Tất cả những người tham gia thực nghiệm đều nhanh chóng nhận ra ngôn từ ẩn dụ thiên vị trong báo cáo nên từ chối đưa ra bất kỳ khuyến nghị chính sách nào.",
                                    "Các nhà lập pháp và chuyên gia phân tích chính sách miễn nhiễm hoàn toàn với hiệu ứng khung ẩn dụ trong khi chỉ cử tri phổ thông mới bị ảnh hưởng bởi ngôn từ.",
                                ],
                                "Hầu như không ai nhận ra phép ẩn dụ đã ảnh hưởng đến mình; tất cả đều tin rằng họ chọn giải pháp dựa trên các con số thống kê vốn giống hệt nhau ở cả hai nhóm.",
                                "Đoạn 2 chỉ rõ: 'scarcely a single participant cited the metaphor; almost everyone pointed earnestly to the statistics—numbers that had in fact remained invariant across both groups.'",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C2 U6.3] Theo đoạn 3, năng lực đọc phê phán ở trình độ cao nhất ('critical literacy at the highest level') đòi hỏi thái độ nào đối với ẩn dụ trong diễn ngôn công cộng?",
                                [
                                    "Chấp nhận rằng tư duy trừu tượng luôn cần phép loại suy, nhưng chủ động chất vấn xem mỗi khung ẩn dụ soi sáng điều gì, che khuất chủ thể nào và phục vụ lợi ích cho ai.",
                                    "Xây dựng quy chuẩn ngôn ngữ cấm tiệt mọi phép ẩn dụ trong văn bản kinh tế, pháp luật và khoa học để diễn ngôn công cộng chỉ giữ lại các định nghĩa và công thức toán học.",
                                    "Mặc định rằng mọi phép ẩn dụ quen thuộc như 'dòng chảy tư bản' hay 'kinh tế quá nóng' đều là hành vi ngụy tạo ác ý cần bị loại trừ khỏi báo chí phân tích chuyên sâu.",
                                    "Chỉ cho phép sử dụng các ẩn dụ sinh học giàu sức sống trong tranh luận chính sách công và loại bỏ hoàn toàn mọi ẩn dụ cơ học hay kỹ thuật truyền thống bị coi là lỗi thời.",
                                ],
                                "Chấp nhận rằng tư duy trừu tượng luôn cần phép loại suy, nhưng chủ động chất vấn xem mỗi khung ẩn dụ soi sáng điều gì, che khuất chủ thể nào và phục vụ lợi ích cho ai.",
                                "Đoạn 3 khẳng định xóa bỏ ẩn dụ là 'an unattainable ideal'; điều cốt lõi là 'interrogating its hidden presuppositions: asking what a prevailing frame illuminates, what human agency it obscures, and whose interests...'.",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C2 U6.3] Đúng hay Sai: Tác giả dùng từ 'unattainable' (thay vì 'untenable') trong cụm 'banishing metaphor—an unattainable ideal' vì muốn nói đó là một đích đến/lý tưởng không thể nào vươn tới được trong thực tế ngôn ngữ.",
                                True,
                                "Đúng — đây là ví dụ mẫu mực về độ chính xác từ vựng C2 từ Bài 2.1: một mục tiêu/lý tưởng không thể đạt được = 'unattainable ideal' (còn một lập luận không bảo vệ nổi = 'untenable argument').",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u6-l4-media-framing-deconstruction-listening",
                        "title": "Bài 6.4: Luyện nghe Giải phẫu Khung Truyền thông C2 — 'Arms Race' vs. 'Public Infrastructure'",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu cuộc đối thoại phân tích truyền thông bậc C2, nhận diện cách khung ẩn dụ 'cuộc chạy đua vũ trang AI' tự động hợp thức hóa việc cắt bớt kiểm định an toàn và cách khung thay thế đảo ngược ưu tiên chính sách.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Phân tích hệ quả chính sách ngầm của hai khung ẩn dụ cạnh tranh cho phát triển AI: 'geopolitical arms race' vs. 'aviation / pharmaceutical infrastructure'.",
                                "Nghe bắt cấu trúc 'Lobby though executives will...' và 'be it... or...'.",
                            ],
                            "introduction": "Khi một giám đốc công nghệ lên truyền hình cảnh báo 'Chúng ta đang trong một cuộc chạy đua vũ trang AI!', câu nói đó không chỉ miêu tả thực tại—nó đang cài sẵn một yêu cầu pháp lý: trong chạy đua vũ trang, ai đòi dừng lại kiểm tra phanh sẽ bị coi là kẻ làm chậm tốc độ quốc gia! Hãy nghe cách nhà ngôn ngữ học chính trị GS. Mercer bóc gỡ khung ngôn từ này.",
                            "listening": _c2_listening(
                                scenario="Chương trình phân tích diễn ngôn chính sách về cách truyền thông và giới vận động hành lang định khung quy định an toàn AI, với khách mời là Giáo sư Naomi Mercer.",
                                transcript=(
                                    "Host: Professor Mercer, tech executives testifying before parliament last week used the phrase 'AI arms race' twenty-seven times in two hours. Isn't that just vivid shorthand for international competition?\n"
                                    "Prof. Mercer: Hardly innocent shorthand, David. An 'arms race' trope carries a pernicious presupposition: namely, that speed of deployment trumps every other civic value, rendering pre-release safety audits unpatriotic bottlenecks. Notice who benefits from that framing. Lobby though software conglomerates will against liability rules, pleading pure shareholder interest sounds unattractive; wrapping deregulation in national-security urgency naturalizes self-monitoring as a patriotic duty.\n"
                                    "Host: Yet geopolitical competition isn't imaginary. What alternative metaphor captures the stakes without being naive?\n"
                                    "Prof. Mercer: Look at civil aviation or clinical pharmaceuticals—sectors no less globally competitive than software. Nobody frames rushing an uncertified jetliner onto runways as 'winning an aviation arms race,' because crashes destroy confidence in the entire fleet. Reframe frontier models as critical public-facing infrastructure—be it grid control, diagnostic triage, or financial clearing—and rigorous pre-flight certification ceases to look like bureaucratic drag; it becomes the very precondition for durable global leadership."
                                ),
                                transcript_vi=(
                                    "Người dẫn: Thưa Giáo sư Mercer, các giám đốc công nghệ điều trần trước quốc hội tuần trước đã dùng cụm từ 'cuộc chạy đua vũ trang AI' tới hai mươi bảy lần chỉ trong hai tiếng đồng hồ. Chẳng phải đó chỉ là cách nói tắt sinh động cho sự cạnh tranh quốc tế thôi sao?\n"
                                    "GS. Mercer: Khó mà gọi là lối nói tắt vô tư được, David à. Mô-típ 'chạy đua vũ trang' mang theo một tiền giả định độc hại: cụ thể là tốc độ tung sản phẩm phải đè bẹp mọi giá trị công dân khác, biến các cuộc kiểm toán an toàn trước phát hành thành những nút thắt thiếu lòng yêu nước. Hãy để ý xem ai hưởng lợi từ khung nhìn đó. Dẫu các tập đoàn phần mềm có vận động hành lang ráo riết đến mấy để chống lại quy tắc trách nhiệm bồi thường, việc nại ra lợi ích cổ đông thuần túy nghe chẳng mấy hấp dẫn; khoác chiếc áo cấp bách an ninh quốc gia lên việc nới lỏng quy định sẽ tự nhiên hóa cơ chế tự giám sát thành một nghĩa vụ yêu nước.\n"
                                    "Người dẫn: Thế nhưng cạnh tranh địa chính trị đâu phải chuyện tưởng tượng. Khung ẩn dụ thay thế nào nắm bắt được tính sống còn của cuộc đua mà không ngây thơ?\n"
                                    "GS. Mercer: Hãy nhìn ngành hàng không dân dụng hoặc dược phẩm lâm sàng—những lĩnh vực cạnh tranh toàn cầu chẳng kém gì phần mềm. Chẳng một ai đóng khung việc vội vã đẩy một chiếc máy bay chở khách chưa được cấp chứng nhận ra đường băng là 'chiến thắng cuộc chạy đua vũ trang hàng không' cả, bởi tai nạn sẽ hủy hoại niềm tin vào toàn bộ đội bay. Hãy định khung lại các mô hình tiên phong như hạ tầng trọng yếu phục vụ công chúng—dù đó là điều độ lưới điện, phân loại chẩn đoán y khoa hay thanh toán tài chính—và khâu chứng nhận an toàn trước chuyến bay sẽ lập tức không còn giống lực cản quan liêu nữa; nó trở thành điều kiện tiên quyết cho vị thế dẫn đầu toàn cầu bền vững."
                                ),
                                key_expressions=[
                                    "Hardly innocent shorthand (Litotes bác bỏ giả định 'chỉ là cách nói tắt vô hại')",
                                    "carries a pernicious presupposition (mang theo một tiền giả định độc hại)",
                                    "Lobby though software conglomerates will against liability rules... (Concessive Verb Fronting với 'will' chỉ thói quen/xu hướng cố hữu!)",
                                    "ceases to look like bureaucratic drag; it becomes the very precondition for... (xoay trục hoàn toàn lô-gic giải pháp nhờ đổi khung ẩn dụ)",
                                ],
                                listening_strategy="So sánh hai chuỗi nhân quả ẩn dụ: (1) 'Arms race' -> tốc độ là tối thượng -> kiểm định an toàn = lực cản thiếu yêu nước; (2) 'Civil aviation / pharmaceuticals' -> độ tin cậy là tối thượng -> chứng nhận an toàn trước chuyến bay = nền tảng của vị thế dẫn đầu bền vững.",
                            ),
                            "guided_practice": {
                                "title": "Phân tích đòn 'Reframing by Analogy' của GS. Mercer",
                                "steps": [
                                    "Vì sao GS. Mercer không phủ nhận sự tồn tại của cạnh tranh quốc tế, mà chọn ngành Hàng không Dân dụng & Dược phẩm làm khung ẩn dụ đối trọng?",
                                    "Giải thích chức năng ngữ pháp của câu 'Lobby though software conglomerates will against liability rules...'.",
                                ],
                                "worked_example": "Aviation analogy preserves global competitiveness while flipping safety certification from 'bureaucratic drag' into 'precondition for fleet trust'.",
                            },
                            "independent_practice": {
                                "title": "Luyện nói giải phẫu & đổi khung một khẩu hiệu chính sách trong 90 giây",
                                "task": "Ghi âm phần bình luận 90 giây bóc tách ẩn dụ gọi chi tiêu giáo dục/y tế dự phòng là 'a fiscal burden / drain' và đổi khung sang 'preventive infrastructure maintenance', dùng 'carries a pernicious presupposition', 'Try as... might / Argue though... will', và 'be it... or...'.",
                                "self_check": [
                                    "Động từ nguyên mẫu đứng đầu câu 'Argue though critics will...'.",
                                    "Chỉ rõ ai hưởng lợi từ khung cũ và lô-gic giải pháp thay đổi thế nào dưới khung mới.",
                                ],
                            },
                            "summary": [
                                "Phân tích diễn ngôn bậc C2 không chỉ vạch trần tiền giả định ẩn của khung thống trị mà còn kiến tạo khung loại suy chính xác hơn (civil aviation vs. arms race).",
                            ],
                            "knowledge_connection": {
                                "previous": "Ứng dụng trực tiếp lý thuyết Khung Ẩn dụ Bài 6.3 vào cuộc tranh luận công nghệ đương đại nóng bỏng nhất.",
                                "next": "Viết Bài Phân tích Diễn ngôn Phê phán (Critical Discourse Analysis Essay) khép lại Chương 3 C2 ở Bài 6.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U6.4] Theo Giáo sư Mercer, tiền giả định độc hại ('pernicious presupposition') ẩn bên trong mô-típ 'cuộc chạy đua vũ trang AI' là gì?",
                                [
                                    "Rằng tốc độ tung sản phẩm phải đứng trên mọi giá trị công dân khác, biến các cuộc kiểm định an toàn trước phát hành thành rào cản thiếu lòng yêu nước.",
                                    "Rằng toàn bộ các tập đoàn phát triển trí tuệ nhân tạo dân sự chỉ được phép cấp phép công nghệ độc quyền cho bộ quốc phòng.",
                                    "Rằng lĩnh vực công nghệ phần mềm có mức độ cạnh tranh thương mại xuyên biên giới thấp hơn nhiều so với ngành hàng không dân dụng.",
                                    "Rằng các quỹ đầu tư và cổ đông công nghệ hoàn toàn không quan tâm đến tốc độ thương mại hóa hay lợi nhuận ngắn hạn.",
                                ],
                                "Rằng tốc độ tung sản phẩm phải đứng trên mọi giá trị công dân khác, biến các cuộc kiểm định an toàn trước phát hành thành rào cản thiếu lòng yêu nước.",
                                "GS. Mercer phân tích rõ: 'that speed of deployment trumps every other civic value, rendering pre-release safety audits unpatriotic bottlenecks.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C2 U6.4] Vì sao phép loại suy với ngành hàng không dân dụng và dược phẩm của Giáo sư Mercer lại hóa giải hiệu quả lập luận 'cạnh tranh quốc tế'?",
                                [
                                    "Vì đó cũng là những ngành cạnh tranh toàn cầu khốc liệt, nhưng không ai vội đẩy máy bay chưa chứng nhận ra đường băng bởi tai nạn sẽ phá hủy niềm tin vào toàn ngành.",
                                    "Vì ngành sản xuất máy bay thương mại toàn cầu thực tế vận hành theo cơ chế tự nguyện và không chịu bất kỳ quy định kiểm định an toàn nào.",
                                    "Vì các tập đoàn dược phẩm nghiên cứu lâm sàng không bao giờ đăng ký bảo hộ bằng sáng chế quốc tế nên không có áp lực cạnh tranh.",
                                    "Vì máy bay chở khách hiện đại chỉ vận hành bằng hệ thống cơ khí thuần túy và hầu như không tích hợp phần mềm điều khiển phức tạp.",
                                ],
                                "Vì đó cũng là những ngành cạnh tranh toàn cầu khốc liệt, nhưng không ai vội đẩy máy bay chưa chứng nhận ra đường băng bởi tai nạn sẽ phá hủy niềm tin vào toàn ngành.",
                                "Bà chỉ rõ hai ngành này 'no less globally competitive than software', nơi 'pre-flight certification' là điều kiện tiên quyết của niềm tin và vị thế dẫn đầu bền vững.",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C2 U6.4] Đúng hay Sai: Cấu trúc 'Lobby though software conglomerates will against liability rules' là một câu Đảo động từ nhượng bộ chuẩn C2 dùng 'will' để chỉ xu hướng hành động cố hữu.",
                                True,
                                "Đúng — '[Bare Verb: Lobby] + though + [Subject] + will' diễn đạt sắc sảo rằng dẫu các tập đoàn chắc chắn sẽ luôn vận động hành lang theo thói quen lợi ích đó, thực tế ở mệnh đề chính vẫn không đổi.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u6-l5-critical-discourse-analysis-production",
                        "title": "Bài 6.5: Thực hành Viết & Nói C2 — Tiểu luận Phân tích Diễn ngôn Phê phán (Critical Discourse Analysis)",
                        "skill_focus": "writing",
                        "objective": "Viết Tiểu luận Phân tích Diễn ngôn Phê phán bậc C2 (270–320 từ) giải phẫu một khung ẩn dụ công cộng, bóc trần các tiền giả định tự nhiên hóa lợi ích nhóm và kiến tạo khung thay thế chuẩn xác.",
                        "estimated_minutes": 32,
                        "content": {
                            "learning_objectives": [
                                "Viết bài Critical Discourse Analysis 4 đoạn đạt tầm vóc học thuật C2: (1) Giới thiệu mô-típ ẩn dụ thống trị, (2) Giải phẫu tiền giả định & hành vi tự nhiên hóa trách nhiệm, (3) Kiểm chứng bằng chứng thực tế bác bỏ khung cũ, (4) Đề xuất khung loại suy thay thế kết bằng Chiasmus hoặc Ascending Tricolon.",
                                "Tích hợp tự nhiên Concessive Verb Fronting ('Try as... might / Claim though... will') và 'be it / be they'.",
                            ],
                            "introduction": "Bài thực hành khép lại Chương 3 đưa bạn lên đỉnh cao của phê bình ngôn ngữ – xã hội C2: bạn không còn bị cuốn vào cuộc cãi vã bên trong chiếc khung do người khác dựng sẵn, mà bước lùi lại một bước để tháo tung chính chiếc khung đó ra trước mắt độc giả.",
                            "grammar": [
                                {
                                    "title": "Tổng hợp Công cụ Phân tích Diễn ngôn & Tu từ Chương 3 C2",
                                    "formula": "1. Concessive Verb Fronting: Try as [actors] might to portray [trope] as neutral... -> 2. Disjunctive Scope: —be it [A] or [B]— -> 3. CDA Lexis: naturalize, presupposition, conflate, disingenuous, obfuscation -> 4. Rhetorical Climax: Antithesis / Ascending Tricolon / Chiasmus",
                                    "usage": "Áp dụng cho phân tích chính sách truyền thông, kinh tế chính trị, xã hội học và luật học bậc C2.",
                                    "examples": [
                                        "Claim though platform monopolies may that algorithmic feeds merely 'mirror' user taste, curation engines actively manufacture the appetites they purport to serve.",
                                    ],
                                    "common_mistakes": [
                                        "Quên trợ động từ khuyết thiếu sau chủ ngữ trong câu Verb Fronting hoặc dùng sai 'be it' cho danh từ số nhiều.",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Trình bày miệng 2 phút giải phẫu ẩn dụ 'Khai thác Dữ liệu là Dầu mỏ Mới' ('Data is the New Oil')",
                                "scenario": "Tại diễn đàn Quản trị Số, nhiều diễn giả lặp lại câu sáo ngữ 'Data is the new oil waiting to be mined'. Hãy giải phẫu những tiền giả định sai lầm và nguy hiểm của khung ẩn dụ này trong 2 phút.",
                                "sample_dialogue": [
                                    "Opening: Few corporate platitudes circulate more effortlessly than the claim that 'personal data is the new oil.' Repeat though keynote speakers will this extractive trope, the analogy is both analytically misleading and ethically pernicious.",
                                    "Deconstructing Presuppositions: Crude oil lies inert underground, belonging to nobody until a rig extracts it; framing human behavioral records—be they medical histories, location trails, or private correspondence—as unowned geological deposits naturalizes surveillance without consent. Worse still, oil is rivalrous and consumed once burned, whereas a leaked biometric database can be copied infinitely across jurisdictions.",
                                    "Alternative Frame: Treating intimate records as fiduciary trusts rather than mineral seams transforms regulatory logic overnight. Fiduciaries hold assets under strict duties of loyalty, minimization, and revocable custody. Metaphors do not merely describe digital markets; left unchallenged, they legislate who owns our lives.",
                                ],
                                "useful_phrases": [
                                    "Repeat though speakers will this [adj] trope, the analogy is both...",
                                    "Framing [human reality]—be they [A], [B], or [C]—as [metaphor] naturalizes...",
                                    "Treating [X] as [New Frame] rather than [Old Frame] transforms regulatory logic...",
                                    "Metaphors do not merely describe markets; left unchallenged, they legislate...",
                                ],
                                "pronunciation_focus": "Nhấn rõ tương phản hai danh từ định khung 'MIN-eral SEAMS' vs. 'fi-DU-ciary TRUSTS' để người nghe thấy rõ cú xoay trục pháp lý.",
                            },
                            "writing": {
                                "prompt": "Viết một Tiểu luận Phân tích Diễn ngôn Phê phán (Critical Discourse Analysis Essay, 270–320 từ) giải phẫu một ẩn dụ hoặc khẩu hiệu đang thống trị trong tranh luận về công nghệ, kinh tế, lao động hoặc môi trường (ví dụ: 'Data is the new oil', 'AI arms race', 'Market storms', hoặc 'Brain drain vs. circulation').",
                                "word_count_target": "270–320 từ",
                                "instructions": "Bắt buộc vận dụng chuẩn xác: (1) 1 câu Concessive Verb Fronting ('Try as... might / Repeat though... will / Search though... did'), (2) 1 cấu trúc 'be it... or...' (hoặc 'be they...'), (3) ít nhất 1 phép tu từ Chương 3 (Antithesis, Chiasmus, hoặc Ascending Tricolon), và (4) tối thiểu 4 từ vựng Unit 5–6 (trope, naturalize, presupposition, conflate, disingenuous, pernicious, obfuscation, platitude, incisive).",
                                "sample_answer": (
                                    "Few metaphors dominate digital-economy keynotes more persistently than the platitude that 'personal data is the new oil.' "
                                    "Insist though industry lobbyists may that the phrase is harmless shorthand for economic value, this extractive trope smuggles a pernicious set of presuppositions into privacy law.\n\n"
                                    "Geological oil lies subterranean and unauthored, awaiting whoever sinks the first drill to claim ownership. "
                                    "Conflating intimate human traces—be they clinical histories, childhood learning logs, or real-time location trails—with raw fossil deposits naturalizes unilateral corporate capture. "
                                    "Under an extraction frame, individuals cease to be rights-bearing citizens and become passive terrain to be mined; consent banners shrink into legalistic obfuscation, while privacy breaches are shrugged off as regrettable 'spills.' "
                                    "Even on purely economic terms, the analogy proves disingenuous: a barrel of oil can be burned only once, whereas a copied genomic record circulates irreversibly forever.\n\n"
                                    "Replacing extractive tropes with the legal frame of 'fiduciary custody' alters remedial policy from the ground up. "
                                    "Like physicians or trustees, data fiduciaries hold sensitive records solely on behalf of the person who generated them—bound to minimize collection, prohibit predatory resale, and submit to independent audit.\n\n"
                                    "Public policy never outgrows the vocabulary in which it is imagined. "
                                    "Where extractive metaphors license dispossession, fiduciary language restores accountability. "
                                    "We choose our analogies to explain new technologies, yet soon enough those analogies choose which rights survive them. Try as commercial strategists might to naturalize behavioral extraction through benign metaphors of 'harvesting' or 'mining' idle exhaust, intimate human records are neither unowned ore nor unclaimed rainwater. Reframing personal telemetry as a fiduciary trust—entrusted conditionally for narrow, auditable purposes—immediately exposes unilateral resale as a breach of duty rather than clever monetization. Critical discourse analysis thus turns linguistic vigilance into tangible legal protection."
                                ),
                                "rubric": [
                                    "Điểm mạnh về Chiều sâu Phân tích Diễn ngôn C2: Bóc tách cả sự sai lệch bản thể học (dầu tiêu hao một lần vs. dữ liệu sao chép vĩnh viễn) lẫn hệ quả quyền lực ('naturalizes unilateral capture', biến lỗi bảo mật thành 'spills'), rồi kiến tạo khung thay thế 'fiduciary custody' có hiệu lực pháp lý rõ ràng; cần cải thiện nếu chỉ chê ẩn dụ mà không chỉ ra cơ chế tiền giả định.",
                                    "Điểm mạnh về Cú pháp & Kiến trúc Tu từ: Kết hợp hoàn hảo Verb Fronting ('Insist though industry lobbyists may...'), Disjunctive Subjunctive ('—be they clinical histories...—'), Ascending Tricolon ('minimize collection, prohibit predatory resale, and submit to independent audit'), Antithesis và Chiasmus kết bài ('We choose our analogies..., yet soon enough those analogies choose...'); cần cải thiện nếu quên modal sau chủ ngữ hoặc sai hòa hợp 'be they'.",
                                    "Điểm mạnh về Từ vựng C2: Dùng chính xác và đắt giá 'platitude', 'extractive trope', 'pernicious... presuppositions', 'Conflating... with', 'naturalizes', 'obfuscation', 'disingenuous'.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm định sự cộng hưởng giữa Phân tích Khung và Câu Chiasmus Kết bài",
                                "steps": [
                                    "Đọc kỹ 3 câu cuối bài mẫu: Câu 1 (nguyên lý tổng quát) -> Câu 2 (Antithesis: extractive metaphors vs. fiduciary language) -> Câu 3 (Chiasmus: 'We choose our analogies..., yet those analogies choose...').",
                                    "Kiểm tra cấu trúc 'Insist though industry lobbyists may that...' ở đoạn 1 — động từ 'Insist' nguyên mẫu đứng đầu được hứng lại bởi modal 'may' sau chủ ngữ.",
                                ],
                                "worked_example": "Full C2 rhetorical mastery: syntax, lexis, and conceptual critique operate as one unified instrument.",
                            },
                            "independent_practice": {
                                "title": "Viết Tiểu luận Phân tích Diễn ngôn Phê phán 270–320 từ",
                                "task": "Chọn một khung ẩn dụ công cộng khác với bài mẫu, viết bài phân tích 270–320 từ và tự đánh giá khắt khe theo rubric C2.",
                                "self_check": [
                                    "Có đủ 1 câu Concessive Verb Fronting đúng trợ động từ và 1 cụm 'be it / be they'.",
                                    "Kết bài có ít nhất 1 Antithesis hoặc Chiasmus thực chất.",
                                ],
                            },
                            "summary": [
                                "Hoàn thành Chương 3 C2: bạn đã làm chủ nghệ thuật tu từ học, biên tập tinh chuẩn và giải phẫu khung ẩn dụ ý thức hệ ở trình độ Proficiency.",
                            ],
                            "knowledge_connection": {
                                "previous": "Hợp nhất sức mạnh biên tập (Unit 5) và giải phẫu tiền giả định ẩn dụ (Unit 6).",
                                "next": "Làm Unit 6 Assessment & Module 3 Assessment trước khi bước sang Chương 4: Văn học, Phong cách học Tự sự, Triết học Khoa học & Văn bản Phi hư cấu Phức hợp.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U6.5] Chọn câu hội tụ chuẩn xác cả Concessive Verb Fronting, Disjunctive Subjunctive và từ vựng Phân tích Diễn ngôn C2:",
                                [
                                    "Argue though apologists will that storm tropes are harmless, framing banking panics—be they liquidity freezes or leverage busts—as weather naturalizes executive recklessness.",
                                    "Argued though apologists will that storm tropes are ingenuous, framing panics—be it liquidity freezes or busts—naturalizes weather.",
                                    "Argue although industry apologists that storm troupes are harmless, conflating leverage busts to passing weather is completely ingenious.",
                                    "Try as corporate apologists rebranded liquidity panics might, dramatic weather tropes still presuppose executive prudence quite ingenuously.",
                                ],
                                "Argue though apologists will that storm tropes are harmless, framing banking panics—be they liquidity freezes or leverage busts—as weather naturalizes executive recklessness.",
                                "Chuẩn xác cả 3 điểm: 'Argue though apologists will' (Verb Fronting), '—be they... or...—' (hòa hợp số nhiều với 'banking panics'), và 'trope / naturalizes'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C2 U6.5] Điền danh từ số nhiều C2 (những tiền giả định ẩn giấu được mặc nhiên coi là thật): 'Critical discourse analysis interrogates the unstated ___ smuggled in by partisan metaphors.'",
                                ["presuppositions"],
                                "'unstated/hidden presuppositions' = những tiền giả định ẩn không được nêu ra trực tiếp.",
                                hint="Danh từ số nhiều 15 chữ cái bắt đầu bằng 'presupp...'",
                            ),
                            _order(
                                "[C2 U6.5] Sắp xếp các cụm thành câu Chiasmus kết bài chuẩn C2:",
                                ["We choose", "our analogies", "to explain technology,", "yet soon", "those analogies choose", "which rights survive."],
                                "Phép giao thoa đảo chéo 'We choose our analogies' <-> 'those analogies choose...' kết tinh luận điểm phân tích khung.",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C2 Unit 6 Assessment] Chọn phương án hoàn chỉnh đúng cấu trúc Đảo động từ nhượng bộ ở quá khứ:",
                        [
                            "Scrutinize though independent auditors did every subsidiary ledger, no corroborating invoices materialized.",
                            "Scrutinized though independent auditors did every subsidiary ledger, no invoices materialized.",
                            "Scrutinize although independent auditors every subsidiary ledger, no invoices materialized.",
                            "Scrutinize though independent auditors had every subsidiary ledger, no invoices materialized.",
                        ],
                        "Scrutinize though independent auditors did every subsidiary ledger, no corroborating invoices materialized.",
                        "Động từ nguyên mẫu 'Scrutinize' đảo lên đầu câu được hứng bởi trợ động từ quá khứ 'did' đứng ngay sau chủ ngữ.",
                    ),
                    _fill(
                        "[C2 Unit 6 Assessment] Điền tính từ C2 chỉ sự độc hại sâu sắc, ngấm ngầm phá hoại lâu dài (10 chữ cái, bắt đầu bằng 'pern...'): 'Equating dissent with disloyalty exerts a ___ chilling effect on scientific inquiry.'",
                        ["pernicious"],
                        "'exert a pernicious effect/influence on...' = gây tác động độc hại, hủy hoại sâu sắc.",
                        hint="Tính từ 10 chữ cái: pern___ous",
                    ),
                    _tf(
                        "[C2 Unit 6 Assessment] Đúng hay Sai: Hai tính từ 'ingenious' và 'disingenuous' là cặp từ trái nghĩa trực tiếp chỉ người thông minh so với người kém thông minh.",
                        False,
                        "Sai — 'ingenious' là thông minh/sáng tạo tài tình, còn 'disingenuous' là thiếu thành thật/giả vờ ngây thơ (phủ định của 'ingenuous' = hồn nhiên thật thà).",
                    ),
                    _order(
                        "[C2 Unit 6 Assessment] Sắp xếp các cụm thành câu quy chế dùng 'be it... or...' chuẩn C2:",
                        ["Every automated denial—", "be it", "in housing, credit,", "or clinical triage—", "warrants", "human contestability."],
                        "Chủ ngữ 'Every automated denial' ở số ít nên cụm chêm dùng 'be it in A, B, or C'.",
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[C2 Module 3 Assessment] Chọn câu biên tập hoàn hảo nhất ở trình độ C2 (sạch lỗi mixed metaphor, sạch tautology, đúng ngữ pháp):",
                [
                    "Try as spin doctors might to obscure the shortfall, the audit delivered an incisive verdict that rendered evasion untenable.",
                    "Tried as spin doctors might to revert back to past history, the audit ironed out the flagship's wings.",
                    "Try although spin doctors might, mistakes were experienced by a completely unanimous consensus.",
                    "Ingeniously pretending ignorance, the disingenuous troupe naturalized citizenship.",
                ],
                "Try as spin doctors might to obscure the shortfall, the audit delivered an incisive verdict that rendered evasion untenable.",
                "Kết hợp chuẩn xác Concessive Verb Fronting ('Try as... might') với từ vựng C2 tinh chuẩn ('incisive verdict', 'rendered evasion untenable').",
            ),
            _mcq(
                "[C2 Module 3 Assessment] Thủ pháp tu từ nào xuất hiện trong câu: 'Benchmarks should measure what we value, lest we value only what we can easily measure'?",
                [
                    "Chiasmus kết hợp liên từ giả định 'lest'",
                    "Mixed metaphor kết hợp câu bị động khuyết chủ thể",
                    "Tautology kết hợp đảo ngữ điều kiện loại 3",
                    "Putative 'should' chỉ sự ngạc nhiên quá khứ",
                ],
                "Chiasmus kết hợp liên từ giả định 'lest'",
                "Đảo chéo hai thành tố 'measure (A) ... value (B)' thành 'value (B) ... measure (A)' đi kèm mệnh đề phòng ngừa giả định 'lest we value'.",
            ),
            _fill(
                "[C2 Module 3 Assessment] Điền tính từ C2 (5 chữ cái, mang nghĩa 'ngắn gọn mà cô đúc sắc lẹm như châm ngôn', tránh nhầm với 'pity'): 'Her ___ one-sentence rejoinder dismantled an hour of turgid testimony.'",
                ["pithy"],
                "'a pithy rejoinder/maxim' = lời đáp trả/châm ngôn ngắn gọn mà sắc lẹm.",
                hint="Tính từ 5 chữ cái bắt đầu bằng 'pith...'",
            ),
            _tf(
                "[C2 Module 3 Assessment] Đúng hay Sai: Trong câu 'All high-stakes scoring systems—be they public algorithms or private credit bureaus—require auditable recourse', việc dùng 'be they' (thay vì 'be it') là chuẩn xác vì chủ ngữ quy chiếu ở số nhiều.",
                True,
                "Đúng — 'systems / algorithms / bureaus' đều ở số nhiều nên thức giả định lựa chọn dùng 'be they'.",
            ),
        ],
    },
    # =========================================================================
    # MODULE 4: LITERATURE, PHILOSOPHY, CULTURE & COMPLEX NON-FICTION (UNITS 7–8)
    # =========================================================================
    {
        "title": "Chương 4: Văn học, Phong cách học Tự sự, Triết học Khoa học & Phi hư cấu Phức hợp C2",
        "description": "Khẳng định bản sắc riêng biệt của CEFR C2: đọc hiểu và phê bình văn bản văn chương (giọng kể, Free Indirect Discourse, hồi tưởng u hoài, châm biếm sắc lạnh) cũng như văn bản triết học – nhận thức luận phức hợp sử dụng Resumptive & Summative Modifiers.",
        "objectives": [
            "Phân tích kỹ thuật tự sự văn chương bậc C2: Lời gián tiếp tự do (Free Indirect Discourse), sự trượt điểm nhìn (point-of-view shift) và từ vựng phê bình mỹ học (verisimilitude, elegiac, sardonic, ephemeral, dissonance, allusion).",
            "Nắm vững từ vựng nhận thức luận & triết học khoa học (falsifiable, reify, epistemic humility, heuristic, teleological, axiom) và kỹ thuật Resumptive Modifiers để điều khiển câu dài 40–50 chữ không rối mạch.",
            "Viết bài phân tích phong cách văn chương và tiểu luận triết học – văn hóa có chiều sâu tư tưởng C2.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 7: LITERARY STYLISTICS, NARRATIVE VOICE & FREE INDIRECT DISCOURSE
            # -----------------------------------------------------------------
            {
                "title": "Unit 7: Literary Stylistics, Narrative Voice & Free Indirect Discourse",
                "description": "Thẩm định văn bản văn học & tùy bút nghệ thuật: từ vựng mỹ học – phê bình và kỹ thuật Lời gián tiếp tự do (Free Indirect Discourse) từ Jane Austen đến tiểu thuyết đương đại.",
                "lessons": [
                    {
                        "slug": "en-c2-u7-l1-literary-aesthetic-criticism-vocab",
                        "title": "Bài 7.1: Từ vựng Phê bình Văn học & Mỹ học (verisimilitude, elegiac, sardonic, ephemeral, allusion, pathos)",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 6 thuật ngữ phê bình văn chương – nghệ thuật bậc C2 (verisimilitude, elegiac, sardonic, ephemeral, allusion, pathos) để gọi tên tinh tế giọng điệu và hiệu ứng thẩm mỹ của văn bản.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt chính xác sắc thái cảm xúc và thẩm mỹ của: verisimilitude, elegiac, sardonic, ephemeral, literary allusion (khác illusion!), restraint & pathos (khác bathos!).",
                                "Thoát khỏi những tính từ cảm tính nghèo nàn ('sad, realistic, funny') khi bình luận văn học, điện ảnh và tùy bút ở mức C2.",
                            ],
                            "introduction": "Theo khung tham chiếu CEFR C2, người đạt mức Tinh thông có khả năng đọc hiểu trọn vẹn các tác phẩm văn chương đương đại và cổ điển, nắm bắt được ẩn ý phong cách và sắc thái thẩm mỹ. Muốn vậy, bạn cần gọi đúng tên một nỗi buồn tiếc nuối quá vãng là 'elegiac', một nụ cười chua chát khinh bạc là 'sardonic', và sự chân thực sống động của hư cấu là 'verisimilitude'.",
                            "vocabulary": [
                                {
                                    "word": "verisimilitude",
                                    "reading": "/ˌver.ə.sɪˈmɪl.ə.tuːd/",
                                    "pos": "noun (uncountable)",
                                    "meaning": "độ chân thực sống động như đời thật (trong tác phẩm nghệ thuật/hư cấu nhờ chi tiết tinh tế)",
                                    "example": "Overheard dockyard idioms lend remarkable verisimilitude to the novel's opening chapters.",
                                    "example_vi": "Những phương ngữ bến cảng nghe lỏm được mang lại độ chân thực sống động đáng kinh ngạc cho các chương mở đầu tiểu thuyết.",
                                    "collocations": ["lend/impart verisimilitude to", "narrative verisimilitude"],
                                    "context": "Gốc Latin ('veri' = truth + 'similis' = similar): một tiểu thuyết khoa học viễn tưởng vẫn có 'verisimilitude' cao nếu tâm lý con người và chi tiết vận hành thuyết phục!",
                                    "common_mistake": "Đồng nhất với 'factual truth' (sự thật báo chí); 'verisimilitude' là vẻ chân thực thuyết phục mặt thẩm mỹ của tác phẩm.",
                                },
                                {
                                    "word": "elegiac",
                                    "reading": "/ˌel.əˈdʒaɪ.ək/",
                                    "pos": "adjective",
                                    "meaning": "mang âm hưởng trầm buồn, hoài niệm tiếc thương một thời đại hay vẻ đẹp đã qua (như khúc bi ca)",
                                    "example": "Beneath its brisk comic dialogue runs an elegiac meditation on vanishing coastal towns.",
                                    "example_vi": "Ẩn dưới lớp hội thoại hài hước lanh lẹ là một suy tưởng hoài niệm trầm buồn về những thị trấn ven biển đang phai tàn.",
                                    "collocations": ["an elegiac tone/cadence/meditation"],
                                    "context": "Tính từ của 'elegy' (/ˈel.ə.dʒi/); chú ý trọng âm dịch chuyển sang âm thứ 3 đọc là /-ˈdʒaɪ-/: /ˌel.əˈdʒaɪ.ək/!",
                                    "common_mistake": "Đọc sai thành /ˈel.ə.dʒɪk/; phải đọc /ˌel.əˈdʒaɪ.ək/.",
                                },
                                {
                                    "word": "sardonic",
                                    "reading": "/sɑːrˈdɑː.nɪk/",
                                    "pos": "adjective",
                                    "meaning": "chua chát, nhạo báng lạnh lùng đầy hoài nghi (nụ cười, giọng kể)",
                                    "example": "The narrator observes aristocratic pretension with sardonic detachment.",
                                    "example_vi": "Người kể chuyện quan sát thói trưởng giả học làm sang của giới quý tộc bằng thái độ tách biệt chua chát lạnh lùng.",
                                    "collocations": ["sardonic wit/detachment/grin"],
                                    "context": "Đậm chất cay đắng và nhìn từ trên xuống hơn 'ironic' (mỉa mai tinh tế) hay 'playful' (trêu đùa).",
                                    "common_mistake": "Dùng 'sardonic' để tả lời trêu đùa ấm áp thân thiện giữa bạn bè.",
                                },
                                {
                                    "word": "allusion",
                                    "reading": "/əˈluː.ʒən/",
                                    "pos": "noun",
                                    "meaning": "điển cố, sự ám chỉ gián tiếp khéo léo tới một tác phẩm văn học, sự kiện lịch sử hoặc thần thoại",
                                    "example": "Calling the doomed mega-project 'an Ozymandias in glass' relies on a literary allusion to Shelley.",
                                    "example_vi": "Gọi siêu dự án thất bại ấy là 'một tượng đài Ozymandias bằng kính' dựa trên phép dẫn điển cố văn học tới bài thơ của Shelley.",
                                    "collocations": ["a subtle/oblique allusion to", "allude to (verb)"],
                                    "context": "Người viết C2 không giải thích toạc móng heo điển cố — chính sự gợi mở gián tiếp tạo khoái cảm đồng sáng tạo cho người đọc!",
                                    "common_mistake": "Nhầm chính tả/phát âm với 'illusion' (/ɪˈluː.ʒən/ — ảo ảnh, ảo giác!) hoặc 'delusion' (ảo tưởng hoang tưởng).",
                                    "confusable_with": "illusion (ảo ảnh thị giác/nhận thức) & delusion (ảo tưởng sai lệch thực tại)",
                                },
                                {
                                    "word": "ephemeral",
                                    "reading": "/ɪˈfem.ɚ.əl/",
                                    "pos": "adjective",
                                    "meaning": "phù du, ngắn ngủi, chóng tàn chỉ tồn tại trong chốc lát",
                                    "example": "Great essayists distill enduring human dilemmas from ephemeral journalistic controversies.",
                                    "example_vi": "Những cây bút tùy bút lớn chưng cất nên các lưỡng nan nhân sinh bền vững từ những tranh cãi báo chí phù du.",
                                    "collocations": ["ephemeral fame/trends/beauty", "ephemera (noun plural)"],
                                    "context": "Đối lập tuyệt đẹp với 'enduring / perennial / abiding'.",
                                    "common_mistake": "Phát âm sai cụm 'ph' hoặc đặt sai trọng âm (trọng âm ở '-FEM-': /ɪˈfem.ɚ.əl/).",
                                },
                                {
                                    "word": "pathos",
                                    "reading": "/ˈpeɪ.θɑːs/",
                                    "pos": "noun (uncountable)",
                                    "meaning": "sức lay động lòng trắc ẩn và nỗi xót thương sâu thẳm (một cách chân thực, tiết chế)",
                                    "example": "Restrained detail gives the final letter genuine pathos without slipping into melodrama.",
                                    "example_vi": "Chi tiết tiết chế mang lại cho bức thư cuối sức lay động xót thương chân thực mà không trượt sang sự ủy mị sướt mướt.",
                                    "collocations": ["quiet/genuine pathos", "slip from pathos into bathos"],
                                    "context": "Phân biệt cặp thuật ngữ vàng của phê bình C2: 'pathos' (bi cảm lay động sâu sắc) vs. 'bathos' (/ˈbeɪ.θɑːs/ — sự tụt dốc kệch cỡm từ trang nghiêm xuống tầm thường ủy mị hoặc nực cười!).",
                                    "common_mistake": "Nhầm 'pathos' với 'bathos' hoặc 'pathology' (bệnh lý học).",
                                    "confusable_with": "bathos (/ˈbeɪ.θɑːs/ — sự tụt hẫng từ cao cả xuống sến súa/tầm thường)",
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân biệt hai cặp kinh điển: allusion/illusion & pathos/bathos",
                                "steps": [
                                    "Chọn từ đúng: 'The poet's oblique ___ (allusion/illusion) to Homer strips away the ___ (allusion/illusion) of imperial permanence.' -> allusion / illusion.",
                                    "Vì sao sự kiềm chế ('restraint') tạo ra 'genuine pathos', còn việc gào khóc cường điệu lại dễ rơi xuống 'bathos / melodrama'?",
                                ],
                                "worked_example": "With sardonic wit giving way to quiet pathos, the memoir lends verisimilitude to an ephemeral bohemian era through subtle elegiac allusions.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn phê bình một tác phẩm văn học hoặc điện ảnh (85–105 từ)",
                                "task": "Viết 3–4 câu nhận xét giọng điệu và nghệ thuật chi tiết của một tiểu thuyết, bài thơ hoặc bộ phim nghệ thuật bạn yêu thích, sử dụng ít nhất 4 từ trong nhóm 'verisimilitude', 'elegiac', 'sardonic', 'allusion to', 'ephemeral', 'pathos'.",
                                "self_check": [
                                    "Kiểm tra chính tả 'allusion' (bắt đầu bằng 'a') khi nói về điển cố/ám chỉ văn hóa.",
                                    "Đọc to đúng trọng âm /ˌel.əˈdʒaɪ.ək/.",
                                ],
                            },
                            "summary": [
                                "6 thuật ngữ phê bình văn chương C2: verisimilitude, elegiac, sardonic, allusion (to — khác illusion!), ephemeral (đối lập enduring), và pathos (khác bathos).",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng khả năng đọc hàm ý từ văn bản chính sách – báo chí (Chương 2–3) sang thẩm mỹ văn chương tinh tế.",
                                "next": "Khám phá kỹ thuật ngữ pháp – tự sự đặc sắc nhất của tiểu thuyết hiện đại ở Bài 7.2: Lời gián tiếp tự do (Free Indirect Discourse).",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U7.1] Chọn cặp danh từ đúng chính tả và ngữ nghĩa phê bình văn học C2: 'Through an oblique ___ to Milton, the novelist shatters the protagonist's comforting ___ of moral innocence.'",
                                [
                                    "allusion / illusion",
                                    "illusion / allusion",
                                    "delusion / verisimilitude",
                                    "bathos / pathos",
                                ],
                                "allusion / illusion",
                                "'allusion to Milton' = phép ám chỉ/dẫn điển cố tới nhà thơ Milton; 'illusion of moral innocence' = ảo tưởng/ảo ảnh êm ái về sự vô tội.",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C2 U7.1] Điền danh từ mỹ học C2 (14 chữ cái, chỉ 'độ chân thực sống động thuyết phục như đời thật' trong tác phẩm hư cấu): 'Exact regional idioms and tactile workshop details lend extraordinary ___ to the historical novel.'",
                                ["verisimilitude"],
                                "'lend verisimilitude to...' = mang lại độ chân thực sống động thuyết phục cho tác phẩm hư cấu.",
                                hint="Danh từ 14 chữ cái bắt đầu bằng 'verisim...'",
                            ),
                            _match(
                                "[C2 U7.1] Nối thuật ngữ phê bình văn học C2 với định nghĩa chính xác:",
                                {
                                    "elegiac": "trầm buồn, hoài niệm tiếc thương một vẻ đẹp hay thời đại đã qua",
                                    "sardonic": "chua chát, nhạo báng lạnh lùng đầy hoài nghi",
                                    "ephemeral": "phù du, ngắn ngủi chóng tàn",
                                    "pathos": "sức lay động lòng trắc ẩn sâu lắng và chân thực",
                                },
                                "Sử dụng chuẩn các thuật ngữ này giúp bài phân tích văn chương đạt sắc thái chuyên gia C2.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u7-l2-free-indirect-discourse-stylistics",
                        "title": "Bài 7.2: Ngữ pháp Tự sự Văn chương — Lời Gián tiếp Tự do (Free Indirect Discourse & Deictic Shift)",
                        "skill_focus": "grammar",
                        "objective": "Nhận diện và phân tích cơ chế ngữ pháp của Free Indirect Discourse (hòa trộn ngôi thứ ba quá khứ của người kể chuyện với trạng từ thời gian hiện tại 'now / tomorrow', câu hỏi trực tiếp và giọng độc thoại nội tâm của nhân vật) để đọc thấu khoảng cách châm biếm văn chương C2.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt 3 chế độ tường thuật: Direct Thought ('She thought, \"Will he resign tomorrow?\"'), Standard Reported Thought ('She wondered whether he would resign the following day'), và Free Indirect Discourse ('Would he really resign tomorrow? Surely the board owed her more than silence now.').",
                                "Giải mã hiệu ứng 'double-voiced irony' (hai giọng nói chồng lên nhau): vừa bước vào tâm trí tự bào chữa của nhân vật, vừa nghe thấy nụ cười châm biếm ngầm của tác giả!",
                            ],
                            "introduction": "Nếu áp dụng máy móc quy tắc lùi thì Reported Speech của trình độ B1, một học viên sẽ tưởng Jane Austen, Virginia Woolf hay Kazuo Ishiguro 'viết sai ngữ pháp' khi viết: 'He was certain of promotion now; tomorrow the partners would beg his pardon!' (quá khứ 'was / would' lại đi chung với 'now / tomorrow' và dấu chấm than!). Thực chất, đó là Free Indirect Discourse (FID)—tuyệt kỹ cú pháp bậc C2 tạo nên chiều sâu tâm lý và châm biếm của văn xuôi nghệ thuật.",
                            "grammar": [
                                {
                                    "title": "1. Cú pháp Của Free Indirect Discourse (FID — Lời Gián tiếp Tự do)",
                                    "formula": "Third-Person Pronouns (he/she/they) + Backshifted Past/Modal Tense (was, had, would, could)  +  [KHÔNG có 'she thought that'] + Character's Proximal Deictics (now, today, tomorrow, here) + Direct Questions / Exclamations / Epistemic Adverbs (surely, after all, of course!)",
                                    "usage": "Xóa bỏ vách ngăn 'he thought / she wondered' nặng nề, cho phép dòng trần thuật ngôi thứ ba trượt mượt mà vào ngay bên trong luồng ý thức và giọng điệu riêng của nhân vật.",
                                    "examples": [
                                        "Standard B1 Reported: Arthur told himself that he had been remarkably generous the day before and asked himself why his clerks were ungrateful then.",
                                        "C2 Free Indirect Discourse: Arthur folded the ledger. He had been remarkably generous yesterday, after all. Why were clerks so maddeningly ungrateful nowadays? Tomorrow he would set firmer boundaries.",
                                    ],
                                    "common_mistakes": [
                                        "Đọc nhầm câu FID ('He had been remarkably generous yesterday, after all.') thành lời khẳng định khách quan của TÁC GIẢ! Thực ra chữ 'after all' và 'maddeningly' báo hiệu đó là lời TỰ HUYỄN HOẶC CỦA NHÂN VẬT ARTHUR, mà tác giả đang ngầm mỉa mai!",
                                    ],
                                },
                                {
                                    "title": "2. Literary Fronting & Locative Inversion for Atmospheric Focus (Đảo ngữ Không gian Mở cảnh)",
                                    "formula": "[Prepositional Phrase of Place/Direction] + [Intransitive Verb of Position/Motion: stood, lay, hung, stretched, rose] + [Full Noun Phrase Subject] (KHÔNG mượn trợ động từ do/did!)",
                                    "usage": "Điều khiển ống kính điện ảnh trong văn miêu tả và tùy bút bậc C2: dẫn mắt người đọc từ bối cảnh không gian sang đối tượng xuất hiện cuối câu (end-focus). LƯU Ý: Nếu chủ ngữ là đại từ ('it, she, they'), KHÔNG ĐẢO động từ lên trước đại từ ('Beyond the marsh it lay', KHÔNG viết 'lay it')!",
                                    "examples": [
                                        "Beyond the shuttered shipyard stretched three miles of rusting cranes and tidal flats.",
                                        "At the center of the archive lay an uncataloged ledger bound in cracked calfskin.",
                                    ],
                                    "common_mistakes": [
                                        "Mượn 'did' sai quy tắc: Sai 'At the center did lie a ledger' -> ✓ Đảo trực tiếp động từ chính: 'At the center lay a ledger'.",
                                        "Đảo với đại từ nhân xưng: Sai 'On the desk lay it.' -> ✓ Với đại từ phải giữ S+V: 'On the desk it lay.'",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Tách 'Giọng Nhân vật Tự dối mình' khỏi 'Ánh nhìn Tác giả' trong câu FID",
                                "steps": [
                                    "Đọc đoạn ngắn: 'Clara snapped her briefcase shut. Let the junior partners whisper. Had she not single-handedly rescued the merger? Surely a minor rounding adjustment in Q3 scarcely counted.' -> Câu nào là hành động khách quan? Những câu nào là FID phơi bày sự tự bào chữa đạo đức của Clara?",
                                    "Kiểm tra Locative Inversion: sửa lỗi 'Across the courtyard did stand it.' -> với danh từ: 'Across the courtyard stood a solitary cedar.'; với đại từ: 'Across the courtyard it stood.'",
                                ],
                                "worked_example": "FID markers ('Let them whisper', 'Had she not...?', 'Surely... scarcely counted') reveal Clara's rationalizing voice inside third-person narration.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn tự sự ngắn 4 câu kết hợp Locative Inversion & Free Indirect Discourse",
                                "task": "Viết 4 câu khắc họa một vị quan chức hoặc học giả vừa nhận tin công trình của mình bị phản bác: Câu 1 dùng Locative Inversion mở cảnh; Câu 2–4 trượt sang Free Indirect Discourse (ngôi thứ ba quá khứ + 'now / tomorrow / surely / after all' + 1 câu hỏi trực tiếp).",
                                "self_check": [
                                    "KHÔNG dùng 'he thought that / she wondered whether'.",
                                    "Giữ ngôi 'he/she' và thì quá khứ ('was / had / would') ngay bên cạnh 'now / tomorrow / surely'.",
                                ],
                            },
                            "summary": [
                                "Free Indirect Discourse (ngôi 3 quá khứ + chỉ từ gần 'now/tomorrow' + dấu hiệu giọng nhân vật 'surely/after all' + câu hỏi trực tiếp không dẫn ngữ) là chìa khóa số 1 để đọc hiểu sự châm biếm tâm lý trong văn học C2.",
                                "Locative Inversion ('[Place] + [Verb] + [Full Noun Subject]') đảo trực tiếp động từ không mượn 'do/did' và không đảo khi chủ ngữ là đại từ.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp trực tiếp với từ vựng phê bình văn chương (verisimilitude, elegiac, sardonic, pathos) ở Bài 7.1.",
                                "next": "Đọc hiểu trích đoạn văn xuôi nghệ thuật bậc C2 có sự trượt giọng FID và dư âm elegiac ở Bài 7.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U7.2] Trong đoạn trích tiểu thuyết: 'Julian straightened his cuffs. The committee had been hopelessly small-minded. What could provincial engineers possibly grasp of grand aesthetic vision now? Tomorrow the ministry press office would set the record straight.' — Việc xuất hiện câu hỏi và các từ 'now / Tomorrow' bên cạnh thì quá khứ 'had been / would' là biểu hiện của kỹ thuật gì?",
                                [
                                    "Free Indirect Discourse (Lời gián tiếp tự do) — lồng trực tiếp tiếng nói tự phụ, tự bào chữa của nhân vật Julian vào mạch kể ngôi thứ ba để tạo khoảng cách châm biếm.",
                                    "Lỗi sai ngữ pháp cơ bản về quy tắc lùi thì và biến đổi trạng từ thời gian khi tác giả chuyển từ lời nói trực tiếp sang câu gián tiếp.",
                                    "Lời bình luận hoàn toàn khách quan của người kể chuyện toàn tri nhằm xác nhận với độc giả rằng các kỹ sư tỉnh lẻ quả thực thiếu tầm nhìn.",
                                    "Thức giả định quy phạm (Mandative Subjunctive) chuyên dùng trong các văn bản hành chính của bộ ngành nhằm ban hành mệnh lệnh bắt buộc.",
                                ],
                                "Free Indirect Discourse (Lời gián tiếp tự do) — lồng trực tiếp tiếng nói tự phụ, tự bào chữa của nhân vật Julian vào mạch kể ngôi thứ ba để tạo khoảng cách châm biếm.",
                                "Đây là Free Indirect Discourse kinh điển: giữ ngôi 3 ('his', 'would') nhưng giữ nguyên câu hỏi trực tiếp và chỉ từ hiện tại ('now', 'Tomorrow') của ý thức nhân vật, qua đó tác giả ngầm phơi bày sự kiêu ngạo ('grand aesthetic vision') của Julian.",
                                "grammar_practice",
                            ),
                            _mcq(
                                "[C2 U7.2] Câu nào sử dụng Đảo ngữ Không gian (Locative Inversion) ĐÚNG quy tắc văn phong C2?",
                                [
                                    "Beneath the gilded portrait hung a framed eviction notice dated 1912.",
                                    "Beneath the gilded portrait did hang a framed eviction notice dated 1912.",
                                    "Beneath the gilded portrait hung it for forty winters.",
                                    "Beneath the gilded portrait was hung it by the clerk.",
                                ],
                                "Beneath the gilded portrait hung a framed eviction notice dated 1912.",
                                "Locative Inversion đảo trực tiếp nội động từ chỉ vị trí ('hung') lên trước cụm danh từ đầy đủ ('a framed eviction notice') mà không mượn 'did' và không áp dụng cho đại từ 'it'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C2 U7.2] Điền trạng từ chỉ thái độ (6 chữ cái, nghĩa 'chắc chắn là') thường đóng vai trò tín hiệu đánh dấu giọng tự trấn an của nhân vật trong Free Indirect Discourse: '___ one unverified footnote could scarcely derail ten years of archival toil now!'",
                                ["Surely", "surely"],
                                "'Surely' đứng đầu câu trần thuật ngôi thứ ba quá khứ ('Surely one unverified footnote could scarcely derail... now!') là dấu hiệu kinh điển báo hiệu tiếng lòng tự trấn an của nhân vật.",
                                hint="Trạng từ 6 chữ cái bắt đầu bằng 'Sur...'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u7-l3-literary-prose-subtext-reading",
                        "title": "Bài 7.3: Đọc sâu Văn xuôi Nghệ thuật — The Curator's Farewell (Voice, Irony & Pathos)",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu trích đoạn văn xuôi văn chương bậc C2 (~305 từ), cảm thụ sự chuyển hóa tinh vi từ giọng tự vệ chua chát (sardonic FID) của một vị giám tuyển bảo tàng về già sang nỗi buồn hoài niệm lắng đọng (quiet pathos & elegiac tone).",
                        "estimated_minutes": 28,
                        "content": {
                            "learning_objectives": [
                                "Theo dõi bước chuyển tông (tonal modulation) giữa đoạn 1–2 (sự khinh bạc tự vệ trước ban giám đốc mới mê màn hình cảm ứng) và đoạn 3 (khoảnh khắc thành thật đối diện với tính hữu hạn phù du).",
                                "Giải mã ý nghĩa biểu tượng của chiếc đồng hồ hải đồ đồng thau ('brass marine chronometer') ở cuối đoạn trích.",
                            ],
                            "introduction": "Đọc văn chương ở trình độ C2 khác hẳn đọc báo cáo: nhân vật hiếm khi nói thẳng nỗi đau bị gạt ra bên lề của mình. Ông ta che đậy nó bằng sự mỉa mai sắc lẹm đối với thế hệ kế nhiệm—và người đọc C2 phải nhìn xuyên qua lớp áo giáp châm biếm ấy để chạm tới nỗi cô đơn nhân bản phía dưới.",
                            "reading": {
                                "title": "Literary Excerpt: Glass Cases and Touchscreens",
                                "passage": (
                                    "At the far end of Gallery Four stood the nineteenth-century marine chronometers, their mahogany boxes smelling faintly of salt oil and beeswax. "
                                    "Dr. Hollis paused beside Case Twelve, smoothing the lapel of a tweed jacket that had outlasted three museum directors. "
                                    "Tomorrow morning the 'immersive consultancy' hired by the trustees would measure the gallery for interactive projection walls.\n\n"
                                    "Interactive! As though four centuries of celestial navigation were an unpalatable vegetable requiring animated dolphins before visitors could swallow it. "
                                    "No doubt the consultants meant well, armed as they were with heat-map tablets and breathlessly ephemeral jargon about 'dwell-time stickiness.' "
                                    "Had he not doubled school attendance in the nineties without a single loudspeaker? "
                                    "Surely serious minds still came for quiet contemplation rather than carnival lighting—though even as the phrase formed, Hollis remembered Tuesday's empty benches, the rain ticking unheard against tall skylights for three unbroken hours.\n\n"
                                    "He leaned closer to the glass. Inside Case Twelve rested Harrison's replica balance spring, coiled delicate as a watchmaker's breath. "
                                    "The brass hands had outlived the empire whose ships they once guided, outlived the apprentices who polished them, and would presently outlive his own tidy catalog cards—an Ozymandias in miniature, ticking on indifferent to whoever claimed custodianship of the room. "
                                    "Removing his spectacles, Hollis switched off the display lamp and walked out without glancing back."
                                ),
                                "translation": (
                                    "Ở tận cuối Phòng trưng bày số Bốn đặt những chiếc đồng hồ hải đồ thế kỷ mười chín, hộp gỗ dái ngựa của chúng thoang thoảng mùi dầu muối và sáp ong. "
                                    "Tiến sĩ Hollis dừng bước bên Tủ kính Mười Hai, vuốt phẳng ve chiếc áo khoác vải tuýt đã bền bỉ đi qua ba đời giám đốc bảo tàng. "
                                    "Sáng ngày mai, nhóm 'tư vấn trải nghiệm nhập vai' do hội đồng tín thác thuê sẽ tới đo đạc căn phòng để lắp các bức tường chiếu tương tác.\n\n"
                                    "Tương tác ư! Cứ như thể bốn thế kỷ hàng hải định vị bằng trăng sao là một món rau khó nuốt cần phải có cá heo hoạt hình bơi lội thì khách tham quan mới nuốt trôi được vậy. "
                                    "Hẳn nhiên đám tư vấn ấy cũng có thiện ý thôi, tay lăm lăm máy tính bảng bản đồ nhiệt cùng thứ biệt ngữ phù du hổn hển về 'độ bám dính thời gian dừng chân'. "
                                    "Chẳng phải chính ông đã làm tăng gấp đôi lượng học sinh tới thăm vào thập niên chín mươi mà chẳng cần lấy một chiếc loa phóng thanh nào sao? "
                                    "Chắc chắn những tâm hồn nghiêm túc vẫn tìm đến đây vì sự chiêm nghiệm tĩnh lặng chứ đâu phải ánh đèn hội chợ—dẫu ngay khi ý nghĩ ấy vừa thành hình, Hollis chợt nhớ lại những băng ghế trống trơn hôm thứ Ba, tiếng mưa gõ chẳng ai nghe lên ô giếng trời cao vút suốt ba tiếng đồng hồ liền.\n\n"
                                    "Ông cúi sát hơn xuống mặt kính. Bên trong Tủ Mười Hai nằm yên dây tóc cân bằng bản sao của Harrison, cuộn mảnh mai như hơi thở người thợ đồng hồ. "
                                    "Đôi kim đồng thau ấy đã sống lâu hơn cả đế chế có những đoàn tàu từng nhờ chúng dẫn lối, sống lâu hơn những người thợ học việc từng đánh bóng chúng, và chẳng mấy chốc nữa cũng sẽ sống lâu hơn những tấm thẻ mục lục ngăn nắp của riêng ông—một tượng đài Ozymandias thu nhỏ, vẫn tích tắc trôi đi dửng dưng trước bất kỳ ai tự nhận quyền cai quản căn phòng này. "
                                    "Tháo cặp kính xuống, Hollis tắt ngọn đèn tủ trưng bày rồi bước ra ngoài không ngoái lại."
                                ),
                                "strategy_tips": [
                                    "Theo dõi cú trượt ngoạn mục ở đoạn 2: mở đầu bằng Free Indirect Discourse mỉa mai cay độc ('Interactive! As though...', 'No doubt... meant well', 'Had he not...?', 'Surely...') — nhưng dấu gạch ngang dài '—though even as the phrase formed, Hollis remembered Tuesday's empty benches...' làm vỡ lớp giáp tự dối mình của ông!",
                                    "Nhận diện toàn bộ mỹ học Bài 7.1 & 7.2 trong đoạn 3: điển cố văn học ('an Ozymandias in miniature' — allusion tới bài thơ của Shelley về sự phù du của quyền lực/kiêu hãnh), Ascending Tricolon ('outlived the empire..., outlived the apprentices..., and would presently outlive his own tidy catalog cards'), và hành động tắt đèn bước đi im lặng tạo 'quiet pathos' thay vì bi lụy.",
                                ],
                                "key_vocabulary": [
                                    {"word": "unpalatable", "meaning": "khó nuốt, khó chấp nhận về mặt thị hiếu hoặc tinh thần (/ʌnˈpæl.ə.tə.bəl/)"},
                                    {"word": "dwell-time stickiness", "meaning": "biệt ngữ tiếp thị chỉ khả năng giữ chân khách nán lại lâu"},
                                    {"word": "an Ozymandias in miniature", "meaning": "điển cố chỉ vật chứng nhắc nhở rằng mọi niềm kiêu hãnh sở hữu của con người rồi đều qua đi trước thời gian"},
                                    {"word": "custodianship", "meaning": "quyền và bổn phận trông coi, gìn giữ tạm thời một di sản"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Phân tích khoảnh khắc 'Vỡ Giáp Tự vệ' (Epiphanic Pivot) và Điển cố Ozymandias",
                                "steps": [
                                    "Chi tiết cụ thể nào ở cuối đoạn 2 cho người đọc biết rằng lời tự trấn an của Hollis ('Surely serious minds still came...') không còn đúng với thực tại nữa?",
                                    "Điển cố 'an Ozymandias in miniature' ở đoạn 3 giúp Hollis buông bỏ sự cay đắng như thế nào trước khi ông tắt đèn bước ra?",
                                ],
                                "worked_example": "Tuesday's three hours of empty benches puncture Hollis's sardonic FID defense -> the chronometer's indifference to empires and catalog cards alike yields elegiac acceptance and quiet pathos.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn bình giảng phong cách học (Stylistic Close Reading, 90–115 từ)",
                                "task": "Viết 3–4 câu phân tích cách tác giả đoạn trích sử dụng Free Indirect Discourse ở đoạn 2 và điển cố ở đoạn 3 để chuyển tông từ 'sardonic' sang 'elegiac pathos'.",
                                "self_check": [
                                    "Trích dẫn ngắn gọn (2–4 từ) làm bằng chứng văn bản cho mỗi nhận định.",
                                    "Dùng chính xác 'allusion to', 'Free Indirect Discourse', 'sardonic', 'elegiac / pathos'.",
                                ],
                            },
                            "summary": [
                                "Đọc văn học bậc C2 lắng nghe đồng thời tiếng nói bề mặt của nhân vật trong Free Indirect Discourse và sự thật lặng lẽ đối nghịch nằm ở chi tiết hình ảnh.",
                            ],
                            "knowledge_connection": {
                                "previous": "Hiện thực hóa sống động từ vựng mỹ học (Bài 7.1) và ngữ pháp tự sự FID / Locative Inversion (Bài 7.2).",
                                "next": "Luyện nghe buổi tọa đàm phê bình văn chương phân tích người kể chuyện không đáng tin cậy (Unreliable Narrator) ở Bài 7.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U7.3] Tác dụng nghệ thuật của các câu 'Interactive! As though four centuries of celestial navigation were an unpalatable vegetable... Had he not doubled school attendance in the nineties...?' ở đoạn 2 là gì?",
                                [
                                    "Sử dụng Free Indirect Discourse để cho người đọc nghe trực tiếp giọng độc thoại chua chát, tự vệ của Hollis trước khi ký ức về những băng ghế trống phơi bày sự thật phũ phàng.",
                                    "Khẳng định lập trường chính thức của người kể chuyện toàn tri rằng các bảo tàng lịch sử nghiêm túc không bao giờ nên mở cửa đón học sinh phổ thông.",
                                    "Chứng minh bằng chứng cứ trực tiếp rằng nhóm chuyên gia tư vấn thực sự đã đề xuất lắp đặt màn hình chiếu phim hoạt hình cá heo trong phòng đồng hồ.",
                                    "Tường thuật lại một cuộc tranh cãi gay gắt, công khai giữa Tiến sĩ Hollis và các thành viên hội đồng tín thác diễn ra ngay giữa phòng trưng bày.",
                                ],
                                "Sử dụng Free Indirect Discourse để cho người đọc nghe trực tiếp giọng độc thoại chua chát, tự vệ của Hollis trước khi ký ức về những băng ghế trống phơi bày sự thật phũ phàng.",
                                "Đoạn 2 dùng FID thể hiện lớp giáp mỉa mai ('sardonic defense') của Hollis rồi lập tức dùng ký ức về 'Tuesday's empty benches' để cho thấy chính ông cũng nhận ra thời thế đã đổi thay.",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C2 U7.3] Hình ảnh chiếc đồng hồ hải đồ được ví như 'an Ozymandias in miniature, ticking on indifferent to whoever claimed custodianship of the room' ở đoạn 3 gợi lên cảm thức gì?",
                                [
                                    "Một suy nghiệm trầm lắng, hoài niệm (elegiac) rằng cả quyền cai quản tỉ mỉ của Hollis lẫn thứ biệt ngữ thời thượng của nhóm tư vấn rồi cũng chỉ là thoáng qua trước dòng chảy bền bỉ của hiện vật và thời gian.",
                                    "Cảm giác hả hê thầm kín của Tiến sĩ Hollis khi biết chiếc đồng hồ cổ sắp ngừng chạy trước khi nhóm tư vấn kịp hoàn thiện bản thiết kế màn hình tương tác.",
                                    "Cơn phẫn nộ tột độ trước sự xâm lấn công nghệ khiến Tiến sĩ Hollis bí mật lên kế hoạch tháo dỡ chiếc đồng hồ mang về nhà riêng cất giữ lâu dài.",
                                    "Lời phê bình kỹ thuật lạnh lùng của tác giả rằng các cỗ máy cơ khí thế kỷ mười chín đã lỗi thời và chạy kém chính xác hơn nhiều so với máy tính bảng.",
                                ],
                                "Một suy nghiệm trầm lắng, hoài niệm (elegiac) rằng cả quyền cai quản tỉ mỉ của Hollis lẫn thứ biệt ngữ thời thượng của nhóm tư vấn rồi cũng chỉ là thoáng qua trước dòng chảy bền bỉ của hiện vật và thời gian.",
                                "Điển cố Ozymandias kết hợp điệp cấu trúc 'outlived the empire..., outlived the apprentices..., and would presently outlive his own tidy catalog cards' đưa nhân vật từ cay đắng lên sự buông bỏ thanh thản đầy pathos.",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C2 U7.3] Đúng hay Sai: Câu mở đầu đoạn trích ('At the far end of Gallery Four stood the nineteenth-century marine chronometers, their mahogany boxes smelling faintly of salt oil and beeswax') kết hợp cả Locative Inversion lẫn Nominative Absolute.",
                                True,
                                "Đúng — vế đầu là Locative Inversion ('At the far end... stood the... chronometers'), và vế sau dấu phẩy là Nominative Absolute miêu tả chi tiết cảm giác ('their mahogany boxes smelling faintly of...').",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u7-l4-literary-seminar-voice-listening",
                        "title": "Bài 7.4: Luyện nghe Seminar Văn học C2 — Irony, Restraint & The Unreliable Narrator",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu buổi seminar sau đại học phân tích kỹ thuật 'người kể chuyện không đáng tin cậy' (unreliable narrator) và sự kiềm chế cảm xúc trong tiểu thuyết Anh hiện đại.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Hiểu cơ chế tạo 'dramatic irony' khi người đọc nhìn thấy vết rạn đạo đức mà chính người kể chuyện đang cố dùng ngôn từ trang trọng để khỏa lấp.",
                                "Nghe bắt cách sử dụng chính xác 'pathos vs. bathos', 'verisimilitude', và 'elegiac restraint'.",
                            ],
                            "introduction": "Trong buổi seminar văn học bậc C2, sinh viên và giáo sư không kể lại cốt truyện (plot summary); họ bàn về cơ chế tạo nghĩa của hình thức—cách sự im lặng hoặc một chữ trang trọng đặt lệch chỗ tiết lộ toàn bộ bi kịch nội tâm của nhân vật.",
                            "listening": _c2_listening(
                                scenario="Buổi thảo luận chuyên đề Văn học Anh đương đại giữa Giáo sư Whitaker và nghiên cứu sinh Maya về kỹ thuật tiết chế tự sự trong tiểu thuyết của Kazuo Ishiguro.",
                                transcript=(
                                    "Prof. Whitaker: Maya, first-time readers of Ishiguro's *The Remains of the Day* sometimes complain that Stevens, the aging butler, sounds stiff and emotionally bureaucratic—even when recalling the evening his father died upstairs while he served port to aristocratic guests below. Is that stiffness a stylistic flaw?\n"
                                    "Maya: Quite the contrary—that hyper-formal idiom is the novel's central engine of pathos. Were Stevens to weep openly or announce his regret in grand romantic bursts, the scene would collapse into melodramatic bathos. Instead, he obsesses over 'dignity in keeping with one's position,' using butler protocol as an armor against grief.\n"
                                    "Prof. Whitaker: And how does the reader detect the heartbreak if the narrator himself refuses to name it?\n"
                                    "Maya: Through the tiny fractures in his reliability. A guest remarks gently that Stevens looks as though he's crying; Stevens records the comment neutrally, attributing it to 'the strain of a busy evening,' without ever confirming or denying tears. That gap between his buttoned-up prose and the unmistakable physical cue forces the reader to supply the emotion he dare not admit—creating an elegiac resonance far more haunting than explicit confession."
                                ),
                                transcript_vi=(
                                    "GS. Whitaker: Maya này, những độc giả lần đầu đọc *Tàn ngày để lại* của Ishiguro đôi khi phàn nàn rằng Stevens, người quản gia già, nghe cứng nhắc và quan liêu ngay cả về mặt cảm xúc—thậm chí khi hồi tưởng lại buổi tối cha ông qua đời trên gác trong lúc ông vẫn phục vụ rượu vang cho khách quý tộc ở tầng dưới. Sự cứng nhắc ấy có phải là khuyết điểm văn phong không?\n"
                                    "Maya: Hoàn toàn ngược lại ạ—chính lối diễn đạt cực kỳ khuôn phép ấy là động cơ trung tâm tạo nên sức lay động bi cảm của cuốn tiểu thuyết. Giá như Stevens khóc lóc công khai hay tuyên bố nỗi ân hận bằng những tràng cảm xúc lãng mạn dữ dội, cảnh truyện hẳn đã sụp đổ xuống thành sự ủy mị sến súa (bathos). Thay vào đó, ông ám ảnh với khái niệm 'phẩm cách tương xứng với vị trí của mình', dùng nghi thức quản gia làm bộ giáp che chắn trước nỗi đau.\n"
                                    "GS. Whitaker: Vậy làm thế nào người đọc nhận ra nỗi tan nát cõi lòng nếu bản thân người kể chuyện từ chối gọi tên nó?\n"
                                    "Maya: Thông qua những vết nứt nhỏ xíu trong độ tin cậy của lời kể ạ. Một vị khách nhẹ nhàng nhận xét rằng trông Stevens như thể đang khóc; Stevens ghi lại câu nói ấy một cách trung tính lạnh tanh, quy nó cho 'sự căng thẳng của một buổi tối bận rộn' mà không bao giờ xác nhận hay phủ nhận nước mắt. Chính khoảng vênh giữa thứ văn xuôi cài kín cúc của ông và dấu hiệu cơ thể không thể nhầm lẫn kia đã buộc người đọc phải tự điền vào cảm xúc mà ông không dám thú nhận—tạo nên một dư âm u hoài ám ảnh hơn gấp bội so với lời thú tội toạc móng heo."
                                ),
                                key_expressions=[
                                    "that hyper-formal idiom is the novel's central engine of pathos (ngôn ngữ cứng nhắc khuôn phép lại chính là cỗ máy tạo bi cảm!)",
                                    "collapse into melodramatic bathos (rơi tụt xuống sự ủy mị sến súa rẻ tiền)",
                                    "buttoned-up prose (ẩn dụ đắt giá: lối văn xuôi 'cài kín cúc' — kiềm chế, khép kín cảm xúc)",
                                    "forces the reader to supply the emotion he dare not admit (buộc độc giả tự lấp đầy khoảng trống cảm xúc mà nhân vật không dám thừa nhận)",
                                ],
                                listening_strategy="Tập trung vào nghịch lý thẩm mỹ Maya phân tích: Càng kiềm chế ('buttoned-up prose') -> khoảng cách giữa lời bào chữa ('strain of a busy evening') và giọt nước mắt người khách nhìn thấy càng lớn -> sức lay động ('elegiac resonance / pathos') càng sâu.",
                            ),
                            "guided_practice": {
                                "title": "Phân tích cơ chế 'Khoảng trống Tự sự' (The Unsaid Gap) bậc C2",
                                "steps": [
                                    "Vì sao nếu nhân vật Stevens tự nói 'Tôi đau đớn và ân hận vô cùng' thì cảnh truyện lại mất sức mạnh và trượt sang 'melodramatic bathos'?",
                                    "Chú ý cấu trúc động từ 'dare not admit' ở câu cuối của Maya ('dare' dùng như bán khuyết thiếu trang trọng bậc C2 đi trực tiếp với 'not + V-bare'!).",
                                ],
                                "worked_example": "Unreliable emotional understatement ('strain of a busy evening') recruits the reader's inference -> restraint generates enduring pathos.",
                            },
                            "independent_practice": {
                                "title": "Trình bày miệng phân tích một chi tiết nghệ thuật tiết chế trong 90 giây",
                                "task": "Ghi âm nhận xét 90 giây phân tích đoạn kết bài đọc 'Glass Cases and Touchscreens' (Bài 7.3 — hành động Hollis tháo kính, tắt đèn, bước đi không ngoái lại) hoặc một cảnh phim/truyện bạn chọn, dùng 'pathos vs. bathos', 'elegiac', và 'Were the narrator to..., the scene would...'.",
                                "self_check": [
                                    "Giải thích được mối quan hệ giữa hình thức câu chữ/chi tiết và hiệu ứng tâm lý nơi người đọc.",
                                    "Phát âm phân biệt rõ 'pathos' (/ˈpeɪ.θɑːs/) và 'bathos' (/ˈbeɪ.θɑːs/).",
                                ],
                            },
                            "summary": [
                                "Phê bình văn chương bậc C2 mổ xẻ cách hình thức ngôn ngữ (buttoned-up register, Free Indirect Discourse, omissions) kiến tạo nên chiều sâu bi cảm (pathos) mà lời kể trực diện không thể chạm tới.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết nối hoàn hảo với trải nghiệm đọc trực tiếp ở Bài 7.3.",
                                "next": "Viết Bài Bình giảng Phong cách Văn học & Văn hóa (Literary & Cultural Critique) ở Bài 7.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U7.4] Theo phân tích của Maya, vì sao giọng văn trang trọng cứng nhắc ('buttoned-up prose') của người quản gia Stevens không phải là lỗi văn phong mà lại là thành công nghệ thuật?",
                                [
                                    "Vì nó đóng vai trò lớp áo giáp che giấu nỗi đau, tạo khoảng vênh với dấu hiệu nước mắt khiến độc giả tự cảm nhận bi cảm (pathos) sâu sắc mà không rơi vào ủy mị (bathos).",
                                    "Vì lối hành văn lạnh lùng đó chứng minh rõ ràng rằng quản gia Stevens là người hoàn toàn vô cảm và không hề có tình thương dành cho cha mình.",
                                    "Vì thị hiếu của độc giả thế kỷ hai mươi đặc biệt yêu thích các đoạn miêu tả chi tiết nghi thức phục vụ bàn tiệc và rượu vang quý tộc Anh.",
                                    "Vì dụng ý ban đầu của tác giả là xây dựng tác phẩm như một tài liệu cẩm nang nghiệp vụ thực tế dành cho những người làm nghề quản gia.",
                                ],
                                "Vì nó đóng vai trò lớp áo giáp che giấu nỗi đau, tạo khoảng vênh với dấu hiệu nước mắt khiến độc giả tự cảm nhận bi cảm (pathos) sâu sắc mà không rơi vào ủy mị (bathos).",
                                "Maya chỉ rõ ngôn từ khuôn phép là 'armor against grief' và 'central engine of pathos', tránh sụp xuống 'melodramatic bathos'.",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C2 U7.4] Chi tiết nào giúp người đọc nhận ra nỗi đau thực sự của Stevens bất chấp lời phủ nhận gián tiếp của ông?",
                                [
                                    "Một vị khách nhận xét trông ông như đang khóc, và Stevens chỉ quy cho 'sự căng thẳng của buổi tối bận rộn' mà không xác nhận hay phủ nhận nước mắt.",
                                    "Stevens lập tức rời khỏi phòng tiệc để viết một bức thư dài năm trang thú nhận trực diện toàn bộ nỗi ân hận và đau khổ của mình.",
                                    "Stevens mất kiểm soát cảm xúc, bật khóc lớn và làm rơi vỡ chai rượu vang quý ngay giữa bàn tiệc trước sự chứng kiến của các vị khách.",
                                    "Một người kể chuyện ngôi thứ ba toàn tri bên ngoài trực tiếp xen vào mạch truyện để phân tích tường tận nỗi đau thầm kín trong lòng Stevens.",
                                ],
                                "Một vị khách nhận xét trông ông như đang khóc, và Stevens chỉ quy cho 'sự căng thẳng của buổi tối bận rộn' mà không xác nhận hay phủ nhận nước mắt.",
                                "Khoảng cách giữa nhận xét của vị khách và lời lý giải né tránh ('strain of a busy evening') phơi bày vết nứt của người kể chuyện không đáng tin cậy.",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C2 U7.4] Đúng hay Sai: Trong thuật ngữ phê bình C2, 'bathos' chỉ sự tụt dốc thẩm mỹ đáng tiếc từ cái trang nghiêm/sâu lắng xuống cái sến súa cường điệu hoặc tầm thường.",
                                True,
                                "Đúng — 'bathos' (khác với 'pathos' = sức lay động bi cảm chân thực) là sự sụp đổ giọng điệu sang ủy mị rẻ tiền hoặc nực cười ngoài ý muốn.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u7-l5-literary-stylistic-critique-production",
                        "title": "Bài 7.5: Thực hành Viết & Nói C2 — Bình giảng Phong cách Văn chương & Tùy bút Văn hóa",
                        "skill_focus": "writing",
                        "objective": "Viết Bài Phân tích Phong cách Học & Phê bình Văn hóa (260–310 từ) phân tích giọng điệu, điểm nhìn tự sự, điển cố và sự kiềm chế thẩm mỹ của một văn bản phức hợp, kèm phần trình bày seminar 2 phút.",
                        "estimated_minutes": 30,
                        "content": {
                            "learning_objectives": [
                                "Viết bài bình giảng văn học/văn hóa bậc C2 phân tích cách vận hành của hình thức (voice, FID, register, imagery, allusion) thay vì chỉ tóm tắt nội dung.",
                                "Tích hợp tự nhiên Locative Inversion hoặc Nominative Absolute, Litotes và ít nhất 4 thuật ngữ mỹ học Unit 7.",
                            ],
                            "introduction": "Bài tổng kết Unit 7 chứng minh biên độ linh hoạt thực thụ của người đạt mức C2: không chỉ viết được báo cáo tài chính hay hiến chương AI, mà còn viết được văn phê bình nhân văn tinh tế, giàu cảm thụ mỹ học và sắc sảo trong phân tích hình thức.",
                            "grammar": [
                                {
                                    "title": "Nguyên tắc Vàng Của Bình giảng Văn học C2: Form Enacts Meaning (Hình thức Kiến tạo Ý nghĩa)",
                                    "formula": "1. Tonal Thesis: Beneath [Work]'s [surface tone] runs an [elegiac/sardonic] current... -> 2. Micro-Syntactic Evidence: Quote 3–5 words + analyze FID / register gap / allusion -> 3. Counterfactual Contrast: Were the author to state [X] overtly, the passage would slip from pathos into bathos.",
                                    "usage": "Nâng bài viết từ cảm nhận chủ quan ('I felt sad reading it') lên phân tích phong cách học khách quan, thuyết phục ('Stylistic restraint recruits the reader's inference').",
                                    "examples": [
                                        "By embedding administrative clichés inside Free Indirect Discourse, the narrator exposes moral evasion without preaching.",
                                    ],
                                    "common_mistakes": [
                                        "Dành 80% bài viết để kể lại cốt truyện nhân vật làm gì từ đầu đến cuối mà quên phân tích ngôn từ, giọng kể và hình ảnh.",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Trình bày Seminar 2 phút phân tích nghệ thuật tự sự trong đoạn trích 'Glass Cases and Touchscreens'",
                                "scenario": "Bạn mở đầu phiên thảo luận văn học sau đại học bằng bài phân tích 2 phút giải thích cách tác giả đoạn trích Bài 7.3 khắc họa sự chuyển giao thế hệ mà không thiên vị rẻ tiền bên nào.",
                                "sample_dialogue": [
                                    "Opening: What makes 'Glass Cases and Touchscreens' more than a simple lament against technology is its refusal to flatter its own protagonist. At the opening of the passage stand the mahogany chronometers—objects of tactile verisimilitude anchored in salt oil and beeswax.",
                                    "Voice & FID Analysis: In paragraph two, however, Free Indirect Discourse lets us hear Dr. Hollis's sardonic armor—mocking 'animated dolphins' and ephemeral consultancy jargon—only to puncture his self-deception mid-sentence with the memory of Tuesday's empty benches.",
                                    "Aesthetic Verdict: Had the narrator lectured us on aging, the ending would have risked melodramatic bathos. Instead, the allusion to Shelley's Ozymandias universalizes the loss: the brass hands outlive empires, curators, and touchscreens alike, achieving quiet pathos through restraint.",
                                ],
                                "useful_phrases": [
                                    "What makes [Text] more than a simple [trope] is its refusal to...",
                                    "Free Indirect Discourse lets us hear [character]'s sardonic armor, only to puncture...",
                                    "Had the author stated [emotion] overtly, the ending would have risked bathos; instead, ...",
                                ],
                                "pronunciation_focus": "Đọc các từ trích dẫn ngắn ('animated dolphins', 'dwell-time stickiness', 'an Ozymandias in miniature') với sự chuyển giọng nhẹ tinh tế để phân biệt lời văn gốc và lời phân tích của bạn.",
                            },
                            "writing": {
                                "prompt": "Viết một Bài Phân tích Phong cách Văn chương / Văn hóa (Stylistic & Literary Critique, 260–310 từ) phân tích đoạn trích 'Glass Cases and Touchscreens' ở Bài 7.3 (hoặc một tác phẩm văn học tiếng Anh tiêu biểu như *The Remains of the Day*, *Mrs Dalloway*, *The Great Gatsby*).",
                                "word_count_target": "260–310 từ",
                                "instructions": "Tập trung phân tích KỸ THUẬT BIỂU ĐẠT (không kể lể cốt truyện dài dòng). Bắt buộc sử dụng chuẩn xác: (1) ít nhất 1 câu Đảo ngữ điều kiện ('Were the author to... / Had the narrator...') để đối chiếu hiệu ứng thẩm mỹ, (2) 1 câu Locative Inversion hoặc Nominative Absolute, và (3) tối thiểu 4 thuật ngữ Unit 7 (verisimilitude, elegiac, sardonic, allusion, ephemeral, pathos, bathos, Free Indirect Discourse).",
                                "sample_answer": (
                                    "Nostalgia in lesser fiction easily curdles into grievance: the noble custodian of high culture pitted against philistine modernizers. "
                                    "What elevates 'Glass Cases and Touchscreens' above that predictable trope is its disciplined command of narrative distance, moving seamlessly from sardonic defense to elegiac self-recognition.\n\n"
                                    "Sensory verisimilitude anchors the opening frame. "
                                    "At the far end of the gallery stand the nineteenth-century chronometers, their mahogany cases evoking craft durability before a single argument is voiced. "
                                    "When paragraph two slips into Free Indirect Discourse—'Interactive! As though four centuries of celestial navigation were an unpalatable vegetable'—the prose briefly adopts Dr. Hollis's barbed wit, contrasting centuries of maritime science with the consultants' ephemeral jargon. "
                                    "Yet the narrator refuses to leave Hollis's self-justification intact. "
                                    "Mid-sentence, his rhetorical confidence fractures against an unbidden memory: three hours of empty benches beneath rain-streaked skylights.\n\n"
                                    "That quiet pivot transforms caricature into genuine pathos. "
                                    "Were Hollis to rail aloud against Philistinism or weep over his retirement, the closing paragraph would collapse into melodramatic bathos. "
                                    "Instead, an oblique allusion to Shelley—calling Harrison's balance spring 'an Ozymandias in miniature'—humbles curator and consultant alike. "
                                    "Its brass hands ticking on indifferent to passing empires and tidy catalog cards, the chronometer reminds us that all human custodianship is provisional. Crucially, the narrator never steps forward to denounce the curator outright; instead, subtle shifts into Free Indirect Discourse allow his own defensive rhetorical questions to betray an unspoken dread of obsolescence. By embedding irony within syntax and pacing rather than overt moralizing, the passage enacts its central theme through form itself: institutions rarely collapse from external hostility alone, but from mistaking inherited prestige for enduring relevance."
                                ),
                                "rubric": [
                                    "Điểm mạnh về Tư duy Phê bình Phong cách C2: Toàn bộ bài viết giải phẫu CƠ CHẾ HÌNH THỨC (khoảng cách trần thuật, chi tiết khứu giác tạo verisimilitude, cú bẻ gãy Free Indirect Discourse giữa câu, điển cố Ozymandias) chứ không tóm tắt cốt truyện; cần cải thiện nếu sa vào kể lại chuyện.",
                                    "Điểm mạnh về Cú pháp Văn chương – Học thuật: Kết hợp tự nhiên Wh-cleft, Locative Inversion ('At the far end... stand...'), Nominative Absolute ('their mahogany cases evoking...', 'Its brass hands ticking on indifferent...'), và Đảo ngữ điều kiện loại 2 ('Were Hollis to rail aloud...'); cần cải thiện nếu mượn 'did' sai trong Locative Inversion.",
                                    "Điểm mạnh về Thuật ngữ Mỹ học: Dùng chính xác tuyệt đối 'sardonic defense', 'elegiac self-recognition', 'Sensory verisimilitude', 'Free Indirect Discourse', 'ephemeral jargon', 'genuine pathos', 'melodramatic bathos', 'oblique allusion'.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra sự ăn khớp giữa Trích dẫn Vi mô và Nhận định Mỹ học",
                                "steps": [
                                    "Quan sát cách bài mẫu chỉ trích dẫn đúng 1 câu ngắn rồi lập tức phân tích cú gãy giữa câu ('Mid-sentence, his rhetorical confidence fractures against an unbidden memory').",
                                    "Kiểm tra câu cuối cùng của bài mẫu: 'Its brass hands ticking on indifferent..., the chronometer reminds us...' -> Active Nominative Absolute hoàn hảo!",
                                ],
                                "worked_example": "Form analysis + counterfactual aesthetic test ('Were Hollis to..., the paragraph would collapse into bathos') = gold-standard C2 literary criticism.",
                            },
                            "independent_practice": {
                                "title": "Viết Bài Bình giảng Phong cách Học 260–310 từ",
                                "task": "Viết bài bình giảng 260–310 từ cho một tác phẩm văn chương tự chọn (hoặc trích đoạn Bài 7.3 bằng góc nhìn riêng của bạn), tự rà soát qua rubric C2.",
                                "self_check": [
                                    "Không dành quá 2 câu cho tóm tắt bối cảnh; mọi đoạn đều phân tích ngôn từ/cấu trúc/giọng kể.",
                                    "Kiểm tra chính tả 'allusion' và 'verisimilitude'.",
                                ],
                            },
                            "summary": [
                                "Hoàn thành Unit 7 C2: làm chủ ngôn ngữ phê bình mỹ học, giải mã Free Indirect Discourse và thấu cảm nghệ thuật tiết chế trong văn chương.",
                            ],
                            "knowledge_connection": {
                                "previous": "Đưa năng lực đọc hàm ý lên tầng thẩm mỹ văn học cao nhất của khung CEFR C2.",
                                "next": "Làm Unit 7 Assessment rồi bước sang Unit 8: Triết học Khoa học, Nhận thức luận & Cú pháp Resumptive Modifiers cho Câu Phức Đa tầng.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U7.5] Chọn câu phê bình văn học sử dụng ĐÚNG cả Locative Inversion, Nominative Absolute lẫn thuật ngữ mỹ học C2:",
                                [
                                    "Across the darkening harbour lay the derelict ferry, its rusted hull lending quiet pathos to the novel's elegiac close.",
                                    "Across the darkening harbour did lie it, lending melodramatic bathos to an illusion of Homer.",
                                    "Across the darkening harbour lay it quietly at anchor, its rusted steel hull was pure literary verisimilitude.",
                                    "Having rusted steadily across the darkening harbour for decades, the novelist immediately felt sardonic ephemera.",
                                ],
                                "Across the darkening harbour lay the derelict ferry, its rusted hull lending quiet pathos to the novel's elegiac close.",
                                "Vế đầu dùng chuẩn Locative Inversion ('Across... lay the derelict ferry'), vế hai dùng chuẩn Nominative Absolute ('its rusted hull lending...') kèm đúng nghĩa 'quiet pathos' và 'elegiac close'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C2 U7.5] Điền thuật ngữ mỹ học (6 chữ cái, đối lập với 'pathos', chỉ sự sụp đổ giọng điệu từ trang nghiêm xuống ủy mị rẻ tiền/kệch cỡm): 'Overwrought adjectives can easily tip a tragic farewell from genuine pathos into ___.'",
                                ["bathos"],
                                "'tip/slip from pathos into bathos' là cặp đối lập kinh điển trong phê bình văn học C2.",
                                hint="Danh từ 6 chữ cái bắt đầu bằng 'bath...'",
                            ),
                            _order(
                                "[C2 U7.5] Sắp xếp các cụm thành câu phân tích Free Indirect Discourse chuẩn C2:",
                                ["Embedding", "self-serving excuses", "inside third-person narration", "exposes hubris", "without overt", "moralizing."],
                                "Khái quát chính xác sức mạnh thẩm mỹ của Free Indirect Discourse: phơi bày sự tự phụ mà không cần người kể lên giọng rao giảng.",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C2 Unit 7 Assessment] Dấu hiệu cú pháp nào cho phép người đọc C2 nhận diện ngay một câu văn thuộc chế độ Free Indirect Discourse trong tiểu thuyết ngôi thứ ba quá khứ?",
                        [
                            "Sự kết hợp giữa ngôi thứ ba và thì lùi quá khứ ('she was / would') với chỉ từ hiện tại của nhân vật ('now / tomorrow'), từ cảm thán ('Surely / After all') hoặc câu hỏi trực tiếp không có động từ tường thuật.",
                            "Mọi dòng suy nghĩ nội tâm của nhân vật đều được đóng khung trong dấu ngoặc kép trực tiếp kèm động từ tường thuật rõ ràng như 'she said to herself'.",
                            "Toàn bộ đoạn tự sự đột ngột chuyển hẳn từ ngôi thứ ba sang ngôi thứ nhất 'I' ở thì hiện tại đơn như một trang nhật ký trực tiếp.",
                            "Việc sử dụng đồng nhất lời gián tiếp chuẩn mực với cấu trúc 'The character wondered whether...' kết hợp lùi hoàn toàn chỉ từ thời gian sang 'the following day'.",
                        ],
                        "Sự kết hợp giữa ngôi thứ ba và thì lùi quá khứ ('she was / would') với chỉ từ hiện tại của nhân vật ('now / tomorrow'), từ cảm thán ('Surely / After all') hoặc câu hỏi trực tiếp không có động từ tường thuật.",
                        "Đó chính là định nghĩa hình thức của Free Indirect Discourse tạo nên hiện tượng lưỡng thanh (double-voiced narration).",
                    ),
                    _fill(
                        "[C2 Unit 7 Assessment] Điền danh từ (8 chữ cái, bắt đầu bằng 'a', chỉ phép dẫn điển cố/ám chỉ gián tiếp tới một tác phẩm văn học hay lịch sử): 'The title contains a subtle ___ to Shakespeare's *The Tempest*.'",
                        ["allusion"],
                        "'a subtle allusion to [work]' = phép ám chỉ/điển cố văn học tinh tế (tránh nhầm với 'illusion').",
                        hint="Danh từ 8 chữ cái: allu___n",
                    ),
                    _tf(
                        "[C2 Unit 7 Assessment] Đúng hay Sai: Câu 'On the marble pedestal stood it in silence.' đúng chuẩn quy tắc Locative Inversion trong văn xuôi tiếng Anh C2.",
                        False,
                        "Sai — khi chủ ngữ là một đại từ nhân xưng ('it, he, she, they'), tiếng Anh KHÔNG cho phép đảo động từ lên trước đại từ trong Locative Inversion; phải viết 'On the marble pedestal it stood in silence.'",
                    ),
                    _order(
                        "[C2 Unit 7 Assessment] Sắp xếp các cụm thành câu bình luận mỹ học chuẩn C2:",
                        ["Great essayists", "distill", "enduring human truths", "from ephemeral", "public controversies."],
                        "Tương phản sắc nét giữa 'enduring human truths' (chân lý bền vững) và 'ephemeral public controversies' (tranh cãi phù du).",
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 8: EPISTEMOLOGY, PHILOSOPHY OF SCIENCE & RESUMPTIVE MULTI-CLAUSE PROSE
            # -----------------------------------------------------------------
            {
                "title": "Unit 8: Epistemology, Philosophy of Science & Resumptive Multi-Clause Prose",
                "description": "Từ vựng triết học nhận thức luận (reify, falsifiable, heuristic, axiom, teleological) và kỹ thuật Resumptive Modifiers làm chủ câu phức học thuật dài mà tuyệt đối trong sáng.",
                "lessons": [
                    {
                        "slug": "en-c2-u8-l1-epistemology-philosophy-vocab",
                        "title": "Bài 8.1: Từ vựng Nhận thức luận & Triết học Khoa học (reify, falsifiable, heuristic, axiom, teleological, epistemic humility)",
                        "skill_focus": "vocabulary",
                        "objective": "Vận dụng chính xác 6 khái niệm triết học – khoa học bậc C2 (reify, falsifiable, heuristic, axiom, teleological, epistemic humility) để thảo luận về giới hạn của mô hình và tri thức con người.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Hiểu sâu và sử dụng chính xác: reify / reification (vật hóa một khái niệm trừu tượng thành thực thể vật chất), falsifiable (có khả năng bị kiểm chứng bác bỏ — Karl Popper), heuristic (quy tắc ngón tay cái giúp giải quyết nhanh nhưng không bảo đảm đúng tuyệt đối), axiom / axiomatic, teleological, epistemic humility.",
                                "Phân biệt 'falsifiable' (tiêu chuẩn CỦA MỘT GIẢ THUYẾT KHOA HỌC TỐT — có thể thiết kế thí nghiệm để kiểm tra xem nó sai hay không!) với 'falsified / false' (đã bị chứng minh là sai hoặc bị làm giả!).",
                            ],
                            "introduction": "Một trong những cái bẫy từ vựng kinh điển nhất phân loại thí sinh C2 với C1 là chữ falsifiable: người chưa đạt C2 tưởng 'a falsifiable theory' là 'một lý thuyết sai/dễ bị làm giả'. Ngược lại hoàn toàn! Trong triết học khoa học của Karl Popper, falsifiable là phẩm chất bắt buộc của mọi lý thuyết khoa học chân chính: nó phải đưa ra dự báo cụ thể đến mức dữ liệu thực nghiệm CÓ THỂ bác bỏ nó nếu nó sai!",
                            "vocabulary": [
                                {
                                    "word": "reify",
                                    "reading": "/ˈriː.ə.faɪ/",
                                    "pos": "verb",
                                    "meaning": "vật hóa / thực thể hóa: nhầm lẫn đối xử với một khái niệm thống kê trừu tượng như thể nó là một vật thể hữu hình đơn nhất trong tự nhiên",
                                    "example": "Psychometricians warn against reifying an IQ score into a fixed physical substance inside the brain.",
                                    "example_vi": "Các nhà trắc lượng tâm lý cảnh báo không nên vật hóa điểm số IQ thành một thực thể vật chất cố định nằm sẵn trong não bộ.",
                                    "collocations": ["reify an abstract construct", "the fallacy of reification"],
                                    "context": "Danh từ là 'reification' (/ˌriː.ə.fəˈkeɪ.ʃən/) — khái niệm then chốt khi phê bình GDP, chỉ số IQ, hay xếp hạng đại học ở mức C2.",
                                    "common_mistake": "Đọc sai âm đầu thành /ˈreɪ-/; chuẩn phổ biến nhất là /ˈriː.ə.faɪ/ (từ Latin 'res' = vật).",
                                },
                                {
                                    "word": "falsifiable",
                                    "reading": "/ˈfɔːl.sə.faɪ.ə.bəl/",
                                    "pos": "adjective",
                                    "meaning": "có khả năng kiểm nghiệm để bác bỏ được (tiêu chuẩn phân định giả thuyết khoa học thực nghiệm với niềm tin mơ hồ không thể kiểm chứng)",
                                    "example": "A claim hedged so elastically that it explains every conceivable outcome ceases to be scientifically falsifiable.",
                                    "example_vi": "Một nhận định được rào đón co giãn đến mức giải thích xuôi được mọi kết quả có thể tưởng tượng ra thì không còn tính khả kiểm bác bỏ về mặt khoa học nữa.",
                                    "collocations": ["empirically falsifiable prediction", "Popperian falsifiability"],
                                    "context": "CỰC KỲ QUAN TRỌNG: 'falsifiable' = testable (tốt, chuẩn khoa học); còn 'falsified' = đã bị bác bỏ HOẶC bị làm giả số liệu!",
                                    "common_mistake": "Hiểu nhầm 'a falsifiable hypothesis' là giả thuyết sai lầm hoặc gian lận.",
                                    "confusable_with": "falsified (đã bị chứng minh sai / bị ngụy tạo dữ liệu)",
                                },
                                {
                                    "word": "heuristic",
                                    "reading": "/hjʊˈrɪs.tɪk/",
                                    "pos": "noun / adjective",
                                    "meaning": "quy tắc ước lượng kinh nghiệm / lối tắt tư duy thực dụng (hữu ích để ra quyết định nhanh nhưng có thể dẫn tới thiên kiến trong ca đặc biệt)",
                                    "example": "Citation counts serve as a convenient screening heuristic, yet make a perilous proxy for truth.",
                                    "example_vi": "Số lượng trích dẫn đóng vai trò một quy tắc sàng lọc nhanh tiện lợi, nhưng lại là thước đo đại diện đầy rủi ro cho chân lý.",
                                    "collocations": ["a useful heuristic", "cognitive heuristics", "heuristic shortcut"],
                                    "context": "Đối lập với 'exact algorithm' (thuật toán giải chính xác tuyệt đối).",
                                    "common_mistake": "Phát âm câm chữ 'h'; trong tiếng Anh đọc rõ âm /hjʊ-/: /hjʊˈrɪs.tɪk/.",
                                },
                                {
                                    "word": "axiomatic",
                                    "reading": "/ˌæk.si.əˈmæt.ɪk/",
                                    "pos": "adjective",
                                    "meaning": "hiển nhiên như tiên đề, được mặc nhiên thừa nhận không cần chứng minh thêm",
                                    "example": "What one era treats as axiomatic wisdom, the next often exposes as contingent historical habit.",
                                    "example_vi": "Điều mà một thời đại coi là chân lý hiển nhiên như tiên đề thì thời đại kế tiếp thường phơi bày chỉ là thói quen lịch sử ngẫu nhiên.",
                                    "collocations": ["hold it as axiomatic that...", "seemingly axiomatic"],
                                    "context": "Danh từ gốc là 'axiom' (/ˈæk.si.əm/ — tiên đề toán học/logic).",
                                    "common_mistake": "Viết sai thành 'axomatic' (thiếu chữ 'i').",
                                },
                                {
                                    "word": "teleological",
                                    "reading": "/ˌtiː.li.əˈlɑː.dʒɪ.kəl/",
                                    "pos": "adjective",
                                    "meaning": "mang tính mục đích luận: giải thích hiện tượng tự nhiên hoặc lịch sử như thể chúng luôn tiến thẳng về một đích đến định sẵn cuối cùng",
                                    "example": "Evolutionary biologists caution against teleological phrasing suggesting species 'try' to evolve future traits.",
                                    "example_vi": "Các nhà sinh học tiến hóa cảnh báo tránh lối diễn đạt mục đích luận gợi ý rằng các loài 'cố gắng' tiến hóa để đạt đặc điểm tương lai.",
                                    "collocations": ["teleological narrative/history", "teleology (noun)"],
                                    "context": "Thuật ngữ phê bình sử học và sinh học bậc C2 (bác bỏ ảo tưởng lịch sử là đường thẳng tất yếu tiến tới hiện tại).",
                                    "common_mistake": "Nhầm với 'theological' (/ˌθiː.əˈlɑː.dʒɪ.kəl/ — thuộc thần học tôn giáo!).",
                                    "confusable_with": "theological (thuộc về thần học)",
                                },
                                {
                                    "word": "epistemic humility",
                                    "reading": "/ˌep.ɪˈstem.ɪk hjuːˈmɪl.ə.ti/",
                                    "pos": "noun phrase",
                                    "meaning": "sự khiêm cung nhận thức: thái độ tự ý thức sâu sắc về giới hạn dữ liệu, mô hình và khả năng sai lầm của chính tri thức mình đang nắm giữ",
                                    "example": "Forecasting complex chaotic systems demands epistemic humility rather than technocratic bravado.",
                                    "example_vi": "Dự báo các hệ thống hỗn loạn phức tạp đòi hỏi sự khiêm cung nhận thức thay vì vẻ tự phụ kỹ trị.",
                                    "collocations": ["cultivate/exercise epistemic humility"],
                                    "context": "Phẩm chất trí tuệ cốt lõi của học giả bậc C2: biết cực nhiều nên càng biết rõ biên giới của những gì chưa biết.",
                                    "common_mistake": "Nhầm với sự thiếu tự tin yếu đuối ('timidity'); 'epistemic humility' đi đôi với phương pháp kiểm chứng cực kỳ nghiêm ngặt.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Kiểm chứng độ chuẩn xác của 'falsifiable', 'reify' và 'teleological'",
                                "steps": [
                                    "Giải thích câu: 'Astrology is unscientific not because it makes too many mistakes, but because its predictions are rarely falsifiable.' -> Vì dự báo mơ hồ kiểu 'tuần này bạn có thể gặp thử thách hoặc cơ hội' luôn đúng trong mọi tình huống nên không thể kiểm nghiệm bác bỏ!",
                                    "Phân biệt 'teleological' (mục đích luận) vs. 'theological' (thần học) và giải thích lỗi 'reifying GDP into human flourishing'.",
                                ],
                                "worked_example": "Mistaking a convenient screening heuristic for reality reifies a proxy metric, betraying a lack of epistemic humility.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn triết luận ngắn về giới hạn của các chỉ số xếp hạng (90–110 từ)",
                                "task": "Viết 3–4 câu phân tích rủi ro khi xã hội tôn sùng một chỉ số tổng hợp (như bảng xếp hạng đại học, GDP hoặc điểm tín nhiệm), sử dụng 'heuristic', 'reify', 'axiomatic', và 'epistemic humility'.",
                                "self_check": [
                                    "Dùng 'falsifiable' đúng nghĩa tích cực của phương pháp khoa học nếu đưa vào.",
                                    "Không nhầm 'teleological' với 'theological'.",
                                ],
                            },
                            "summary": [
                                "6 khái niệm nhận thức luận bậc C2: reify (vật hóa khái niệm trừu tượng), falsifiable (khả kiểm bác bỏ — tiêu chuẩn khoa học, khác falsified!), heuristic (lối tắt kinh nghiệm), axiomatic, teleological (mục đích luận, khác theological!), epistemic humility.",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng chiều sâu nhân văn từ phê bình văn chương (Unit 7) sang triết học khoa học và nhận thức luận.",
                                "next": "Học kỹ thuật Resumptive & Summative Modifiers ở Bài 8.2 để viết câu phức triết học 40–50 từ sáng rõ tuyệt đối.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U8.1] Trong triết học khoa học bậc C2, khi nhận xét 'Dr. Lin's cosmological model generates three empirically falsifiable predictions', người nói đang đánh giá mô hình đó như thế nào?",
                                [
                                    "Khen ngợi mô hình đạt chuẩn khoa học nghiêm ngặt vì đưa ra ba dự báo cụ thể có thể kiểm định thực nghiệm để chứng minh đúng hoặc bác bỏ nếu sai.",
                                    "Cáo buộc Tiến sĩ Lin đã cố tình ngụy tạo và bóp méo ba kết quả đo đạc thí nghiệm thiên văn để bảo vệ mô hình vũ trụ học của mình.",
                                    "Khẳng định dứt khoát rằng cả ba dự báo của Tiến sĩ Lin đã bị các quan sát kính thiên văn mới bác bỏ hoàn toàn từ trước khi công bố.",
                                    "Phê bình mô hình vũ trụ học đó quá trừu tượng và mơ hồ nên không có bất kỳ kính thiên văn hay thí nghiệm thực tế nào kiểm chứng được.",
                                ],
                                "Khen ngợi mô hình đạt chuẩn khoa học nghiêm ngặt vì đưa ra ba dự báo cụ thể có thể kiểm định thực nghiệm để chứng minh đúng hoặc bác bỏ nếu sai.",
                                "Theo tiêu chuẩn Popper, 'empirically falsifiable' = có khả năng đưa ra kiểm nghiệm thực tế mà nếu sai sẽ bị dữ liệu bác bỏ (đặc tính cốt lõi của giả thuyết khoa học thực thụ).",
                                "vocabulary_practice",
                            ),
                            _mcq(
                                "[C2 U8.1] Động từ 'reify' trong câu 'Policy debates often reify national GDP into an autonomous organism whose health matters more than household welfare' phê bình lỗi tư duy nào?",
                                [
                                    "Vật hóa/thực thể hóa một chỉ số thống kê trừu tượng thành như một sinh thể có thật độc lập ngoài đời.",
                                    "Tính toán thiếu thuế giá trị gia tăng trong tổng sản phẩm quốc nội.",
                                    "Từ chối sử dụng bất kỳ con số thống kê nào trong hoạch định kinh tế.",
                                    "So sánh GDP của quốc gia này với quốc gia khác theo sức mua tương đương.",
                                ],
                                "Vật hóa/thực thể hóa một chỉ số thống kê trừu tượng thành như một sinh thể có thật độc lập ngoài đời.",
                                "'reify' (reification) = biến một khái niệm hay thước đo trừu tượng do con người quy ước thành một thực thể vật chất tự thân.",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C2 U8.1] Điền danh từ/tính từ C2 (9 chữ cái, có chữ 'h' đầu đọc /hjʊ-/, chỉ 'quy tắc ngón tay cái / lối tắt ước lượng thực dụng giúp ra quyết định nhanh'): 'Journal impact factors offer a rough screening ___, never a substitute for reading the paper itself.'",
                                ["heuristic"],
                                "'a rough screening heuristic' = một quy tắc sàng lọc ước lượng nhanh theo kinh nghiệm.",
                                hint="Danh từ 9 chữ cái bắt đầu bằng 'heur...'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u8-l2-resumptive-summative-modifiers-prose",
                        "title": "Bài 8.2: Kiến trúc Câu Dài Minh triết — Resumptive & Summative Modifiers C2",
                        "skill_focus": "grammar",
                        "objective": "Làm chủ kỹ thuật Resumptive Modifiers (lặp lại danh từ/tính từ chốt sau dấu gạch ngang/dấu phẩy để mở rộng mệnh đề mà không gây mơ hồ đại từ quan hệ) nhằm viết câu học thuật 35–50 chữ trong vắt bậc C2.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt và xây dựng Resumptive Modifier (nhắc lại/biến tấu chính từ khóa vừa xuất hiện ở mệnh đề chính để dẫn dắt mệnh đề quan hệ sâu tiếp theo) với Summative Modifier (tạo danh từ khái quát mới cho cả mệnh đề).",
                                "Xóa bỏ hoàn toàn căn bệnh 'dây mơ rễ má which' ('...of X in Y, which caused Z...') làm câu phức dài bị mơ hồ tiền từ.",
                            ],
                            "introduction": "Làm thế nào các triết gia và học giả lớn viết được một câu dài bốn mươi lăm chữ mà người đọc chỉ cần lướt mắt một lần đã hiểu trọn không cần đọc lại? Bí quyết được nhà ngôn ngữ học Joseph Williams gọi là Resumptive Modifier: trước khi câu kịp trở nên nặng nề hoặc đại từ 'which' kịp gây nhầm lẫn không biết nó chỉ danh từ nào trong 3 danh từ đứng trước, người viết tạm dừng bằng dấu phẩy hoặc gạch ngang, nhắc lại đúng danh từ neo rồi mới mở tầng phân tích sâu hơn!",
                            "grammar": [
                                {
                                    "title": "1. Resumptive Modifiers (Bổ ngữ Tiếp nối Neo từ — Lặp có Chủ đích Tu từ C2)",
                                    "formula": "Ambiguous B2/C1: ... [Noun A] of [Noun B] under [Noun C], which undermined trust. (Cái gì làm xói mòn niềm tin: A, B hay C?!)  ->  Lucid C2 Resumptive: ... [Noun A] of [Noun B] under [Noun C]—a(n) [Noun A / Synonym] that undermined trust across...",
                                    "usage": "Bằng cách nhắc lại từ khóa (danh từ, tính từ hoặc cả động từ phân từ) ngay sau dấu phẩy hoặc gạch ngang dài ('—'), bạn cho bộ nhớ làm việc của người đọc một hơi nghỉ nhịp nhàng và khóa chặt 100% đối tượng đang được mở rộng!",
                                    "examples": [
                                        "Noun Resumptive: Nineteenth-century statisticians devised national income accounts as wartime mobilization tools—tools never intended to measure ecological depletion or unpaid household care.",
                                        "Adjective Resumptive: Orthodox models assumed financial markets were self-correcting—self-correcting even when opaque derivatives concentrated systemic leverage inside three clearinghouses.",
                                        "Verb/Participle Resumptive: Generations of policymakers have treated proxy metrics as reality itself, reifying statistical shorthand into binding targets—reifying them so thoroughly that gaming the indicator came to replace solving the underlying problem.",
                                    ],
                                    "common_mistakes": [
                                        "Lặp từ vụng về không mở ra tầng nghĩa sâu hơn ('tools—tools that were tools'!) -> Phần sau từ được nhắc lại BẮT BUỘC phải đào sâu, đảo chiều hoặc nêu giới hạn lịch sử bất ngờ!",
                                    ],
                                },
                                {
                                    "title": "2. Kết hợp Resumptive & Summative Modifiers để Kiểm soát Nhịp Câu Triết học Dài",
                                    "formula": "Resumptive = Echoes a specific word just used ('...tools—tools never intended...')  |  Summative = Coins a fresh Shell Noun summarizing the WHOLE preceding clause ('...—a methodological category error that...')",
                                    "usage": "Biết chọn Resumptive khi muốn xoáy sâu vào MỘT danh từ/tính từ cụ thể ở cuối mệnh đề; chọn Summative khi muốn gom TOÀN BỘ hành động của cả mệnh đề trước.",
                                    "examples": [
                                        "Summative: Central planners mistook simplified forest maps for the living forest itself—a category error that doomed monoculture timber plantations within two generations.",
                                    ],
                                    "common_mistakes": [
                                        "Dùng dấu chấm thay vì dấu gạch ngang/dấu phẩy khiến cụm Resumptive biến thành câu thiếu vị ngữ chính (sentence fragment!).",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Khử câu 'which' mơ hồ bằng Resumptive Modifier trong vắt",
                                "steps": [
                                    "Câu mơ hồ: 'The ministry replaced clinical interviews with standardized checklists for rural clinics, which ignored cultural symptom expressions.' ('which' chỉ interviews, checklists hay clinics?!).",
                                    "Chữa bằng Resumptive Modifier C2: 'The ministry replaced clinical interviews with standardized checklists for rural clinics—checklists that ignored cultural expressions of distress.' (Rõ 100% và giàu nhịp điệu!).",
                                ],
                                "worked_example": "Scientists construct simplified models to isolate causal variables—models whose elegance turns perilous the moment we reify them into reality itself.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu triết luận dài (30–45 từ/câu) bằng 3 dạng Resumptive Modifier",
                                "task": "Viết 3 câu phức sáng rõ: (1) Noun Resumptive ('...[Noun]—[Noun] that / never...'), (2) Adjective Resumptive ('...[Adj]—[Adj] enough to / even when...'), (3) Summative Modifier ('...—a category error / an epistemic trap that...').",
                                "self_check": [
                                    "Đảm bảo cụm Resumptive nối vào mệnh đề chính bằng dấu gạch ngang '—' hoặc dấu phẩy ',', không tách thành câu cụt.",
                                    "Phần mở rộng sau từ lặp phải đẩy tư tưởng lên một tầng sâu mới.",
                                ],
                            },
                            "summary": [
                                "Resumptive Modifiers (lặp lại danh từ/tính từ chốt sau dấu phẩy hoặc gạch ngang để mở nhánh mệnh đề mới) là bí quyết cấu trúc số 1 giúp câu văn triết học – học thuật bậc C2 dài mà vẫn sáng rõ không chút mơ hồ.",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp từ Summative Appositives ở C1 (Bài 9.2) lên trọn bộ đôi Resumptive & Summative Modifiers điều khiển câu phức bậc C2.",
                                "next": "Đọc hiểu tiểu luận nhận thức luận kinh điển *The Map Is Not the Territory* (Goodhart's Law & Reification) ở Bài 8.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U8.2] Câu nào dưới đây sử dụng kỹ thuật 'Resumptive Modifier' bậc C2 để xóa bỏ hoàn toàn sự mơ hồ của đại từ quan hệ và đẩy lập luận đi sâu hơn?",
                                [
                                    "Economists rely on stylized equilibrium models to isolate price signals—models never designed to capture sudden liquidity panics or institutional collapse.",
                                    "Economists rely on stylized equilibrium models to isolate price signals in markets, which cannot capture panics.",
                                    "Economists rely on stylized equilibrium models to isolate price signals. Models never designed to capture sudden liquidity panics or institutional collapse.",
                                    "Stylized equilibrium models are relied on by economists to isolate market signals, which are models that cannot capture liquidity panics.",
                                ],
                                "Economists rely on stylized equilibrium models to isolate price signals—models never designed to capture sudden liquidity panics or institutional collapse.",
                                "Nhắc lại chính xác danh từ 'models' sau dấu gạch ngang ('—models never designed to...') giúp tránh nhầm lẫn với 'price signals', không tạo câu cụt (như câu C) và mở ra giới hạn nhận thức luận sâu sắc.",
                                "grammar_practice",
                            ),
                            _mcq(
                                "[C2 U8.2] Phương án nào minh họa đúng dạng 'Adjective Resumptive Modifier' (nhắc lại tính từ để đào sâu điều kiện cực hạn)?",
                                [
                                    "A scientific hypothesis must remain vulnerable to disproof—vulnerable even when cherished institutional prestige rests upon its survival.",
                                    "A scientific hypothesis must remain vulnerable to empirical disproof, which is very vulnerable whenever institutional prestige matters.",
                                    "A scientific hypothesis stays vulnerable to disproof. Even when cherished institutional prestige rests heavily upon its survival.",
                                    "A scientific hypothesis remains vulnerable to disproof, and cherished institutional prestige is surprisingly vulnerable to survival too.",
                                ],
                                "A scientific hypothesis must remain vulnerable to disproof—vulnerable even when cherished institutional prestige rests upon its survival.",
                                "Nhắc lại tính từ 'vulnerable' ngay sau dấu gạch ngang để đưa thêm mệnh đề điều kiện khắc nghiệt nhất ('even when cherished institutional prestige...'), tạo sức nặng tu từ C2 điển hình.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C2 U8.2] Điền lại danh từ khóa thích hợp từ mệnh đề trước để tạo Noun Resumptive Modifier xóa mờ nghĩa: 'Early cartographers drew simplified tax grids across complex river deltas—___ that erased seasonal floodplain farming from official view.'",
                                ["grids"],
                                "Nhắc lại danh từ 'grids' ('—grids that erased...') giúp người đọc biết ngay thứ xóa mờ nông nghiệp mùa lũ là các 'bản lưới thuế đơn giản hóa' chứ không phải 'river deltas'.",
                                hint="Danh từ số nhiều 5 chữ cái xuất hiện trước 'across complex river deltas'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u8-l3-map-and-territory-epistemology-reading",
                        "title": "Bài 8.3: Đọc sâu Triết học Tri thức — When the Map Replaces the Territory (Goodhart & Reification)",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài tiểu luận triết học khoa học & quản trị bậc C2 (~305 từ) phân tích cách nhân loại vật hóa bản đồ thống kê thành thực tại (Alfred Korzybski, James C. Scott & Goodhart's Law).",
                        "estimated_minutes": 28,
                        "content": {
                            "learning_objectives": [
                                "Kết nối ba tư tưởng lớn của nhận thức luận hiện đại: 'The map is not the territory' (Korzybski), 'Seeing Like a State' (lâm nghiệp độc canh khoa học thế kỷ 18) và Định luật Goodhart ('When a measure becomes a target, it ceases to be a good measure').",
                                "Thưởng thức nhịp câu phức C2 trong vắt nhờ hệ thống Resumptive Modifiers.",
                            ],
                            "introduction": "Vì sao một khu rừng trồng thẳng tắp để dễ đo sản lượng gỗ lại chết hàng loạt ở thế hệ thứ hai? Vì sao biến số lượng bài báo khoa học thành chỉ tiêu thưởng lại làm giảm chất lượng khám phá? Bài đọc triết học phi hư cấu dưới đây cho thấy cả hai thảm họa đều xuất phát từ cùng một lỗi nhận thức luận: vật hóa tấm bản đồ đo lường thành chính vùng lãnh thổ sống động.",
                            "reading": {
                                "title": "Mistaking the Ledger for the Forest: Reification and Epistemic Humility",
                                "passage": (
                                    "Every empirical discipline depends on abstraction: stripping away unruly local detail so underlying patterns become legible. "
                                    "Cartographers omit blades of grass to chart coastlines; epidemiologists compress millions of immune histories into reproduction numbers—heuristics indispensable for collective action. "
                                    "Trouble begins only when institutions succumb to reification, treating their simplified map as exhaustive of the territory itself.\n\n"
                                    "Eighteenth-century Prussian fiscal foresters offered an early cautionary parable. "
                                    "Viewing mixed old-growth woodlands purely through the lens of timber revenue, state planners cleared tangled underbrush and replanted uniform rows of Norway spruce—rows thrillingly easy to count from a carriage window. "
                                    "For one rotation, yields soared. "
                                    "By the second generation, however, the plantations suffered catastrophic collapse, nicknamed *Waldsterben* (forest death). "
                                    "In eliminating everything deemed non-commercial—fungi, deadwood insects, diverse root canopies—planners had unknowingly destroyed the symbiotic nutrient web that kept the timber alive, mistaking administrative legibility for ecological health.\n\n"
                                    "Contemporary governance repeats that parable whenever a diagnostic heuristic hardens into a punitive target—a distortion formalized in Goodhart's Law. "
                                    "Hospitals penalized for four-hour emergency waits keep patients waiting inside ambulances outside the door; universities ranked on publication volume slice one substantive discovery into five thin papers. "
                                    "Epistemic humility demands that we hold every metric lightly: using indicators as falsifiable probes that invite inquiry, never as axiomatic idols before which lived judgment must bow."
                                ),
                                "translation": (
                                    "Mọi ngành khoa học thực nghiệm đều phụ thuộc vào sự trừu tượng hóa: gọt bỏ những chi tiết địa phương rậm rạp khó trị để các quy luật nền tảng trở nên có thể đọc hiểu được. "
                                    "Nhà bản đồ học lược bỏ từng ngọn cỏ để vẽ đường bờ biển; nhà dịch tễ học nén hàng triệu lịch sử miễn dịch thành hệ số lây nhiễm—những công cụ ước lượng kinh nghiệm không thể thiếu cho hành động tập thể. "
                                    "Rắc rối chỉ bắt đầu khi các định chế rơi vào bẫy vật hóa (reification), coi tấm bản đồ giản lược của mình là toàn bộ vùng lãnh thổ thực tại.\n\n"
                                    "Các nhà lâm nghiệp tài khóa nước Phổ thế kỷ mười tám đã để lại một dụ ngôn cảnh tỉnh từ rất sớm. "
                                    "Nhìn những khu rừng già hỗn giao thuần túy qua lăng kính nguồn thu gỗ thương mại, các nhà quy hoạch nhà nước đã phát quang tầng cây bụi chằng chịt và trồng lại những hàng vân sam Na Uy đều tăm tắp—những hàng cây cực kỳ dễ đếm từ khung cửa xe ngựa. "
                                    "Trong chu kỳ khai thác đầu tiên, sản lượng tăng vọt. "
                                    "Thế nhưng đến thế hệ cây thứ hai, các đồn điền ấy suy sụp thảm khốc, mang biệt danh *Waldsterben* (cái chết của rừng). "
                                    "Khi loại bỏ mọi thứ bị coi là phi thương mại—nấm cộng sinh, côn trùng gỗ mục, tầng rễ đa loài—các nhà quy hoạch đã vô tình hủy diệt mạng lưới dinh dưỡng cộng sinh vốn nuôi sống chính cây lấy gỗ, nhầm lẫn khả năng dễ thống kê hành chính với sức khỏe sinh thái.\n\n"
                                    "Quản trị đương đại lặp lại đúng dụ ngôn ấy mỗi khi một công cụ chẩn đoán ước lượng bị đông cứng thành một chỉ tiêu thưởng phạt—một sự méo mó được khái quát hóa trong Định luật Goodhart. "
                                    "Bệnh viện bị phạt vì để bệnh nhân chờ cấp cứu quá bốn giờ bèn giữ bệnh nhân nằm chờ ngay trên xe cứu thương bên ngoài cửa; trường đại học bị xếp hạng theo số lượng bài đăng bèn cắt nhỏ một khám phá thực chất thành năm bài báo mỏng tang. "
                                    "Sự khiêm cung nhận thức đòi hỏi chúng ta phải cầm giữ mọi thước đo một cách nhẹ tay: sử dụng các chỉ số như những đầu dò khả kiểm gợi mở sự tìm tòi, chứ không bao giờ như những thần tượng tiên đề mà trước đó phán đoán thực tiễn phải cúi đầu."
                                ),
                                "strategy_tips": [
                                    "Chiêm ngưỡng chuỗi Resumptive & Summative Modifiers nâng đỡ toàn bài: (1) '—heuristics indispensable for collective action' (Summative/Appositive đoạn 1), (2) '—rows thrillingly easy to count from a carriage window' (Noun Resumptive đoạn 2 kèm sắc thái châm biếm nhẹ!), (3) '—a distortion formalized in Goodhart's Law' (Summative đoạn 3).",
                                    "Hiểu rõ thông điệp cân bằng C2 của tác giả: Tác giả KHÔNG phủ nhận trừu tượng hóa hay chỉ số ('indispensable for collective action'); lỗi nằm ở chỗ biến 'diagnostic heuristic' (đầu dò chẩn đoán) thành 'punitive target / axiomatic idol'!",
                                ],
                                "key_vocabulary": [
                                    {"word": "administrative legibility", "meaning": "khả năng dễ đọc, dễ đếm, dễ quản lý từ góc nhìn sổ sách hành chính (khái niệm của James C. Scott)"},
                                    {"word": "Goodhart's Law", "meaning": "Định luật Goodhart: khi một thước đo quan sát bị biến thành chỉ tiêu thưởng phạt, nó sẽ bị lách/thao túng và mất giá trị đo lường"},
                                    {"word": "cautionary parable", "meaning": "câu chuyện dụ ngôn mang tính cảnh tỉnh sâu sắc"},
                                    {"word": "slice into thin papers (salami slicing)", "meaning": "cắt lát một nghiên cứu lớn thành nhiều bài nhỏ vụn để chạy theo chỉ tiêu số lượng"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Liên kết Dụ ngôn Rừng Vân sam Phổ với Định luật Goodhart Đương đại",
                                "steps": [
                                    "Trong dụ ngôn lâm nghiệp Phổ, thứ gì tương ứng với 'the simplified map' và thứ gì là phần 'territory' sống còn bị xóa khỏi bản đồ?",
                                    "Giải thích cặp ví dụ bệnh viện (giữ bệnh nhân trên xe cấp cứu ngoài cửa) và đại học (cắt lát bài báo) minh họa cho hành vi gì khi một 'heuristic' bị biến thành 'punitive target'?",
                                ],
                                "worked_example": "Prussian foresters optimized for countable spruce trunks while destroying invisible mycorrhizal fungi -> modern hospitals optimize the 4-hour door clock by delaying door entry.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn phân tích Định luật Goodhart trong học ngoại ngữ (90–115 từ)",
                                "task": "Áp dụng tư tưởng của bài đọc cho việc học ngôn ngữ (khi điểm thi trắc nghiệm mẹo từ một 'diagnostic heuristic' biến thành mục tiêu duy nhất, người học luyện mẹo chọn đáp án mà mất năng lực viết/nói thật), dùng 1 Resumptive Modifier, 'reify', và 'epistemic humility'.",
                                "self_check": [
                                    "Có 1 dấu gạch ngang dẫn vào Noun hoặc Adjective Resumptive Modifier.",
                                    "Giữ lập trường biện chứng: công nhận giá trị chẩn đoán của bài kiểm tra khi chưa bị tha hóa thành thần tượng duy nhất.",
                                ],
                            },
                            "summary": [
                                "Văn bản phi hư cấu triết học bậc C2 kết nối lịch sử tư tưởng, sinh thái học và quản trị công qua một trục khái niệm thống nhất (reification & Goodhart's Law) được nâng đỡ bởi Resumptive Modifiers.",
                            ],
                            "knowledge_connection": {
                                "previous": "Hội tụ trọn vẹn bộ từ vựng nhận thức luận (Bài 8.1) và cú pháp câu phức minh triết (Bài 8.2).",
                                "next": "Luyện nghe seminar triết học khoa học bàn về Falsifiability, Paradigm Shifts và giới hạn của mô hình dự báo ở Bài 8.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U8.3] Nguyên nhân sâu xa dẫn tới thảm họa 'cái chết của rừng' ('Waldsterben') ở thế hệ rừng trồng thứ hai tại Phổ theo bài đọc là gì?",
                                [
                                    "Các nhà quy hoạch đã nhầm lẫn tính dễ đếm hành chính với sức khỏe sinh thái, xóa bỏ nấm, côn trùng gỗ mục và hệ rễ đa loài vốn tạo nên mạng lưới dinh dưỡng nuôi sống cây gỗ.",
                                    "Người dân nông thôn địa phương đã lén lút chặt hạ và khai thác trái phép toàn bộ rừng cây vân sam Na Uy ngay trong chu kỳ thu hoạch đầu tiên.",
                                    "Đợt biến đổi khí hậu khắc nghiệt cuối thế kỷ mười tám tại châu Âu khiến giống cây vân sam Na Uy hoàn toàn không thể nảy mầm ngay ở thế hệ đầu tiên.",
                                    "Cơ quan lâm nghiệp nhà nước Phổ bảo thủ từ chối áp dụng các phương pháp đo đạc sản lượng gỗ thương mại và bỏ mặc rừng mọc tự nhiên.",
                                ],
                                "Các nhà quy hoạch đã nhầm lẫn tính dễ đếm hành chính với sức khỏe sinh thái, xóa bỏ nấm, côn trùng gỗ mục và hệ rễ đa loài vốn tạo nên mạng lưới dinh dưỡng nuôi sống cây gỗ.",
                                "Đoạn 2 chỉ rõ: loại bỏ mọi yếu tố bị coi là 'non-commercial' đã phá hủy 'the symbiotic nutrient web that kept the timber alive, mistaking administrative legibility for ecological health.'",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C2 U8.3] Tác giả sử dụng hai ví dụ 'giữ bệnh nhân trên xe cứu thương ngoài cửa' và 'cắt một khám phá thành năm bài báo mỏng' ở đoạn 3 để minh họa cho quy luật nào?",
                                [
                                    "Định luật Goodhart: khi một thước đo chẩn đoán bị đông cứng thành chỉ tiêu thưởng phạt, các tổ chức sẽ tối ưu hóa con số bề mặt thay vì giải quyết mục tiêu thực chất.",
                                    "Rằng mọi bệnh viện và trường đại học hiện đại đều nên bãi bỏ hoàn toàn việc thu thập dữ liệu thống kê.",
                                    "Rằng khung thời gian chờ cấp cứu bốn giờ là quá ngắn ngủi về mặt y khoa để các bác sĩ chuyên khoa hoàn tất quy trình chẩn đoán chính xác.",
                                    "Rằng việc chia nhỏ kết quả thành năm bài báo ngắn luôn mang lại giá trị đóng góp khoa học và độ tin cậy cao hơn một công trình chuyên khảo dài.",
                                ],
                                "Định luật Goodhart: khi một thước đo chẩn đoán bị đông cứng thành chỉ tiêu thưởng phạt, các tổ chức sẽ tối ưu hóa con số bề mặt thay vì giải quyết mục tiêu thực chất.",
                                "Đoạn 3 nêu rõ: 'whenever a diagnostic heuristic hardens into a punitive target—a distortion formalized in Goodhart's Law.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C2 U8.3] Đúng hay Sai: Tác giả lập luận rằng sự trừu tượng hóa thống kê và bản đồ luôn luôn độc hại nên khoa học thực nghiệm cần ghi lại từng ngọn cỏ không được lược bỏ chi tiết nào.",
                                False,
                                "Sai — đoạn 1 khẳng định rõ trừu tượng hóa là 'heuristics indispensable for collective action'; rắc rối CHỈ bắt đầu khi con người rơi vào bẫy 'reification' (coi tấm bản đồ giản lược là toàn bộ thực tại).",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u8-l4-philosophy-of-science-seminar-listening",
                        "title": "Bài 8.4: Luyện nghe Seminar Nhận thức luận C2 — Falsifiability, Auxiliary Hypotheses & Scientific Humility",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu cuộc đối thoại triết học khoa học bậc C2 giữa hai giáo sư về việc tại sao trong thực tế lịch sử khoa học, một thí nghiệm trái chiều đơn lẻ hiếm khi lật đổ ngay cả một lý thuyết lớn (Popper vs. Lakatos/Quine).",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Theo dõi một cuộc tranh luận siêu lý thuyết (meta-theoretical) tinh tế: từ tiêu chuẩn Falsifiability của Popper sang vành đai giả thuyết phụ trợ (auxiliary hypotheses — ví dụ phát hiện ra sao Hải Vương thay vì vứt bỏ định luật hấp dẫn Newton!).",
                                "Nghe bắt cấu trúc Resumptive Modifier trong diễn ngôn học thuật nói.",
                            ],
                            "introduction": "Ở cấp độ C2, bạn có thể nghe hiểu trọn vẹn một buổi tọa đàm triết học Oxford/Cambridge bàn về cách nhân loại phân biệt giữa 'bảo vệ một lý thuyết khoa học hợp lý khi thiết bị đo bị nhiễu' với 'cố chấp sửa vá một học thuyết đã phá sản để né tránh sự thật'.",
                            "listening": _c2_listening(
                                scenario="Buổi đối thoại Triết học Khoa học về tiêu chuẩn bác bỏ lý thuyết giữa Giáo sư vật lý lý thuyết Lin và Triết gia khoa học Tiến sĩ Brandt.",
                                transcript=(
                                    "Dr. Brandt: Textbook accounts of Karl Popper often present scientific falsification as an instant guillotine: deduce one prediction, observe one contrary reading, and discard the theory before lunch. Inspiring though that austerity sounds, history rarely behaves so neatly.\n"
                                    "Prof. Lin: Quite rightly, too! When nineteenth-century astronomers noticed Uranus straying from its predicted Newtonian orbit, they didn't toss Newton's laws into the bin. They questioned an auxiliary assumption—namely, that no unseen planet lay farther out—calculated where such a mass must orbit, and discovered Neptune. Had physicists abandoned core equations at the first anomalous reading, experimental noise would have paralyzed physics.\n"
                                    "Dr. Brandt: Precisely—every test weighs a core theory bundled with auxiliary assumptions. Where legitimate patience turns into dogma, however, is through ad-hoc patching: adding endless post-hoc excuses that generate zero fresh falsifiable predictions of their own. Newton's defenders predicted a specific coordinates point in the night sky—a prediction daring enough to fail. Pseudo-science, by contrast, invokes invisible shields whose only job is explaining away yesterday's miss. Epistemic humility lies in specifying upfront what accumulated anomalies would finally compel us to let a cherished paradigm go."
                                ),
                                transcript_vi=(
                                    "TS. Brandt: Các sách giáo khoa viết về Karl Popper thường trình bày phép bác bỏ khoa học như một lưỡi máy chém tức thì: suy ra một dự báo, quan sát thấy một số đo trái ngược, và vứt bỏ luôn lý thuyết ấy trước bữa trưa. Dẫu vẻ khắc kỷ ấy nghe đầy cảm hứng, lịch sử khoa học hiếm khi vận hành gọn gàng như thế.\n"
                                    "GS. Lin: Và không vội vứt bỏ như thế là hoàn toàn đúng đắn! Khi các nhà thiên văn thế kỷ mười chín nhận thấy sao Thiên Vương đi chệch khỏi quỹ đạo dự báo theo cơ học Newton, họ đã không quẳng các định luật Newton vào sọt rác. Họ đặt dấu hỏi vào một giả định phụ trợ—cụ thể là giả định không còn hành tinh vô hình nào nằm xa hơn nữa—rồi tính toán vị trí khối lượng đó phải quay, và phát hiện ra sao Hải Vương. Giá như các nhà vật lý từ bỏ phương trình cốt lõi ngay ở số đo dị thường đầu tiên, nhiễu sai số thực nghiệm hẳn đã làm tê liệt ngành vật lý.\n"
                                    "TS. Brandt: Chính xác—mọi phép kiểm nghiệm đều cân đo lý thuyết lõi đi kèm cả một gói giả định phụ trợ. Tuy nhiên, ranh giới nơi sự kiên nhẫn chính đáng biến thành giáo điều nằm ở lối chắp vá tùy tiện (ad-hoc patching): đẻ thêm vô tận lời biện hộ vuốt đuôi vốn chẳng sinh ra được lấy một dự báo mới khả kiểm nào của riêng chúng. Những người bảo vệ Newton đã dự báo một tọa độ cụ thể trên bầu trời đêm—một dự báo đủ táo bạo để có thể thất bại. Ngược lại, ngụy khoa học viện tới những tấm khiên vô hình mà công dụng duy nhất chỉ là lấp liếm cú trượt ngày hôm qua. Sự khiêm cung nhận thức nằm ở chỗ chỉ định rõ ngay từ đầu rằng mức độ tích tụ dị thường nào rốt cuộc sẽ buộc chúng ta phải buông bỏ một hệ hình yêu quý."
                                ),
                                key_expressions=[
                                    "an instant guillotine vs. an auxiliary assumption (ẩn dụ máy chém tức thì đối lập với giả định phụ trợ xung quanh lý thuyết lõi)",
                                    "ad-hoc patching / post-hoc excuses that generate zero fresh falsifiable predictions (tiêu chuẩn phân ranh giới giữa chỉnh sửa khoa học tiến bộ và chắp vá giáo điều!)",
                                    "—a prediction daring enough to fail (Noun Resumptive Modifier đúc kết tinh thần Popperian chỉ trong 6 chữ!)",
                                    "compel us to let a cherished paradigm go (buộc chúng ta buông bỏ một hệ hình lý thuyết hằng nâng niu)",
                                ],
                                listening_strategy="Nắm bắt tiêu chí phân ranh giới đỉnh cao của TS. Brandt ở lượt cuối: Khi gặp dữ liệu dị thường (anomaly), cả khoa học thật (ca sao Hải Vương) lẫn ngụy khoa học đều điều chỉnh giả định phụ, NHƯNG điều chỉnh khoa học tạo ra 'dự báo mới khả kiểm' (tọa độ hành tinh mới để chĩa kính thiên văn vào kiểm tra), còn chắp vá giáo điều chỉ giải thích vuốt đuôi ('post-hoc excuses').",
                            ),
                            "guided_practice": {
                                "title": "Giải mã ranh giới 'Progressive Revision' vs. 'Degenerating Ad-Hoc Patching' (Imre Lakatos)",
                                "steps": [
                                    "Vì sao câu chuyện phát hiện sao Hải Vương chứng minh rằng việc vứt bỏ lý thuyết ngay ở số đo bất thường đầu tiên ('instant guillotine') là sai lầm?",
                                    "Điểm gì phân biệt giả định 'có hành tinh thứ tám chưa nhìn thấy ở tọa độ X' với lời bào chữa của ngụy khoa học?",
                                ],
                                "worked_example": "Uranus anomaly -> auxiliary hypothesis predicted Neptune's exact sky coordinates ('a prediction daring enough to fail') != post-hoc unfalsifiable excuses.",
                            },
                            "independent_practice": {
                                "title": "Trình bày miệng tiêu chí phân biệt 'Điều chỉnh Chiến lược Hợp lý' và 'Bào chữa Bảo thủ' (90 giây)",
                                "task": "Áp dụng bài học sao Hải Vương vào quản trị doanh nghiệp hoặc nghiên cứu xã hội: khi một dự án trật KPI quý đầu, làm sao biết việc sửa kế hoạch phụ là 'khoa học' hay là 'ad-hoc patching' trốn tránh thất bại? Thu âm 90 giây có dùng 1 Resumptive Modifier và 'falsifiable'.",
                                "self_check": [
                                    "Nêu rõ tiêu chí: bản điều chỉnh có cam kết một dự báo/cột mốc mới có thể kiểm định thất bại được không ('a prediction daring enough to fail').",
                                    "Phát âm đúng 'auxiliary' (/ɔːɡˈzɪl.jɚ.i/) và 'paradigm' (/ˈper.ə.daɪm/).",
                                ],
                            },
                            "summary": [
                                "Tư duy nhận thức luận bậc C2 vượt qua công thức sách giáo khoa giản đơn để phân định chính xác sự kiên trì khám phá sinh ra dự báo mới khả kiểm với lối chắp vá giáo điều.",
                            ],
                            "knowledge_connection": {
                                "previous": "Bổ sung chiều sâu triết học khoa học (Popper – Quine – Lakatos) cho chủ đề Reification & Epistemic Humility ở Bài 8.3.",
                                "next": "Viết Tiểu luận Triết học – Văn hóa Phức hợp (Philosophical Non-Fiction Essay) khép lại Chương 4 C2 ở Bài 8.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U8.4] Giáo sư Lin dẫn câu chuyện phát hiện sao Hải Vương từ quỹ đạo lệch của sao Thiên Vương nhằm chứng minh luận điểm nào?",
                                [
                                    "Khi gặp một số đo dị thường, việc chất vấn giả định phụ trợ thay vì vội vứt bỏ ngay lý thuyết lõi có thể dẫn tới khám phá mới, miễn là giả định ấy tạo ra dự báo cụ thể kiểm chứng được.",
                                    "Các định luật hấp dẫn cổ điển của Newton thực chất đã bị giới thiên văn bác bỏ hoàn toàn ngay sau khi phát hiện quỹ đạo lệch của sao Thiên Vương.",
                                    "Các nhà thiên văn học chuyên nghiệp không cần kiểm tra sai số hiệu chuẩn của kính thiên văn khi gặp số đo quỹ đạo lệch khỏi tính toán lý thuyết.",
                                    "Mọi học thuyết khoa học nền tảng đã có bề dày lịch sử đều nên được bảo vệ và miễn trừ vĩnh viễn khỏi các phép kiểm nghiệm bác bỏ từ thực tế.",
                                ],
                                "Khi gặp một số đo dị thường, việc chất vấn giả định phụ trợ thay vì vội vứt bỏ ngay lý thuyết lõi có thể dẫn tới khám phá mới, miễn là giả định ấy tạo ra dự báo cụ thể kiểm chứng được.",
                                "GS. Lin chỉ rõ các nhà thiên văn đã xét lại 'auxiliary assumption' và tính ra tọa độ sao Hải Vương; nếu bỏ phương trình ngay lần nhiễu đầu tiên thì vật lý đã tê liệt.",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C2 U8.4] Theo Tiến sĩ Brandt, ranh giới phân biệt sự điều chỉnh khoa học hợp lý với lối 'chắp vá giáo điều' (dogmatic ad-hoc patching) nằm ở đâu?",
                                [
                                    "Điều chỉnh khoa học tạo ra các dự báo mới táo bạo có nguy cơ bị thực nghiệm bác bỏ, trong khi chắp vá giáo điều chỉ đẻ ra lời biện hộ vuốt đuôi không thể kiểm chứng.",
                                    "Sự điều chỉnh khoa học hợp lý luôn được nhận diện qua việc sử dụng thuật ngữ Latin và hệ phương trình toán học dày đặc hơn các lập luận ngụy khoa học.",
                                    "Hiện tượng chắp vá giáo điều bảo vệ lý thuyết cũ thực tế chỉ từng xảy ra trong thiên văn học thế kỷ mười chín và không còn xuất hiện ngày nay.",
                                    "Các nhà khoa học chân chính tuyệt đối không bao giờ chấp nhận sự tồn tại của giả định phụ trợ mà sẽ xóa bỏ lý thuyết lõi ngay sau một số đo lệch.",
                                ],
                                "Điều chỉnh khoa học tạo ra các dự báo mới táo bạo có nguy cơ bị thực nghiệm bác bỏ, trong khi chắp vá giáo điều chỉ đẻ ra lời biện hộ vuốt đuôi không thể kiểm chứng.",
                                "TS. Brandt đối lập sắc bén: 'generate zero fresh falsifiable predictions of their own' vs. 'predicted a specific coordinates point...—a prediction daring enough to fail.'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C2 U8.4] Đúng hay Sai: Cụm '—a prediction daring enough to fail' trong lời Tiến sĩ Brandt là một Noun Resumptive Modifier giúp nhấn mạnh phẩm chất khả kiểm bác bỏ của dự báo khoa học.",
                                True,
                                "Đúng — lặp lại danh từ hóa từ động từ 'predicted' ('—a prediction daring enough to fail') tạo nên điểm nhấn triết học súc tích chuẩn C2.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u8-l5-philosophical-nonfiction-essay-production",
                        "title": "Bài 8.5: Thực hành Viết & Nói C2 — Tiểu luận Triết học & Văn hóa Phức hợp (Philosophical Essay)",
                        "skill_focus": "writing",
                        "objective": "Viết Tiểu luận Triết học Phi hư cấu bậc C2 (280–330 từ) về giới hạn của các mô hình định lượng và sự khiêm cung nhận thức, điều khiển điêu luyện câu phức 35–45 chữ nhờ Resumptive & Summative Modifiers.",
                        "estimated_minutes": 32,
                        "content": {
                            "learning_objectives": [
                                "Viết văn bản triết học – nhận thức luận sâu sắc mà vẫn trong vắt ('lucid depth'): mỗi đoạn chứa ít nhất 1 câu phức nhiều tầng được neo giữ an toàn bằng Resumptive hoặc Summative Modifier.",
                                "Trình bày miệng lập luận triết học trừu tượng trong 2 phút với ví dụ ẩn dụ/dụ ngôn lịch sử sinh động.",
                            ],
                            "introduction": "Khép lại Chương 4 của C2, bạn chinh phục thể loại từng được xem là thước đo cao nhất của trí thức nhân văn và khoa học: bài tiểu luận triết học phi hư cấu (Philosophical Non-Fiction Essay)—nơi một khái niệm nhận thức luận trừu tượng trở nên sống động như có thể chạm tay vào nhờ dụ ngôn lịch sử và cú pháp neo từ sáng rõ.",
                            "grammar": [
                                {
                                    "title": "Kiến trúc Tiểu luận Triết học Phi hư cấu C2 (Abstract Thesis -> Historical Parable -> Epistemic Synthesis)",
                                    "formula": "1. Epistemic Premise + Noun Resumptive ('...models—models indispensable for X yet perilous when...') -> 2. Concrete Parable / Case ('...—a category error echoed whenever...') -> 3. Falsifiability & Epistemic Humility Close (Adjective Resumptive or Chiasmus)",
                                    "usage": "Kết hợp cái trừu tượng cao độ của triết học với tính cụ thể sắc nét của dụ ngôn thực tế (như rừng vân sam Phổ hay sao Hải Vương).",
                                    "examples": [
                                        "Metrics illuminate slices of institutional performance—slices whose partiality we forget the moment funding formulas treat the proxy as the whole.",
                                    ],
                                    "common_mistakes": [
                                        "Viết toàn danh từ trừu tượng suốt 300 từ không có lấy một hình ảnh hay trường hợp cụ thể nào để neo trí tưởng tượng người đọc.",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Phát biểu 2 phút về 'Ảo tưởng Đo lường Trí tuệ Con người bằng Một Con số Đơn nhất'",
                                "scenario": "Tại hội thảo Triết học Giáo dục, bạn trình bày quan điểm 2 phút phản biện xu hướng dùng một chỉ số tổng hợp duy nhất ('Composite Readiness Score') để xếp loại tiềm năng trọn đời của học sinh mười lăm tuổi.",
                                "sample_dialogue": [
                                    "Opening: Standardized diagnostics serve a legitimate purpose when treated as modest screening heuristics—heuristics that flag reading gaps early enough for targeted tutoring to help. Danger arises the moment ministries reify a fifteen-year-old's composite test score into an innate ceiling on intellectual potential.",
                                    "Historical & Epistemic Critique: Psychometric history offers sobering reminders of how swiftly tentative rankings harden into seemingly axiomatic hierarchies, tracking late bloomers away from rigorous inquiry before their curiosity has even awakened. Worse still, high-stakes composite scores trigger Goodhart's Law: classrooms narrow instruction around coachable test templates—templates that inflate scores while hollowing out unscripted problem-solving.",
                                    "Closing: Epistemic humility demands that assessment remain provisional and falsifiable by future growth. Tests should open diagnostic doors for learners, never brick up their horizon in advance.",
                                ],
                                "useful_phrases": [
                                    "Diagnostics serve a legitimate purpose as modest heuristics—heuristics that...",
                                    "Danger arises the moment institutions reify [proxy] into [fixed essence].",
                                    "Classrooms narrow around coachable templates—templates that inflate scores while hollowing out...",
                                    "Epistemic humility demands that assessment remain provisional...",
                                ],
                                "pronunciation_focus": "Tạm dừng đúng 0.4 giây tại dấu gạch ngang trước khi nhắc lại từ neo ('...modest screening heuristics — [pause] HEU-ristics that flag...') để người nghe cảm nhận trọn vẹn điểm tựa cú pháp.",
                            },
                            "writing": {
                                "prompt": "Viết một Tiểu luận Triết học – Nhận thức luận (Philosophical Non-Fiction Essay, 280–330 từ) bàn về mối quan hệ giữa các mô hình/chỉ số giản lược và thực tại sống động (ví dụ: xếp hạng học thuật, dự báo thuật toán, GDP và hạnh phúc, hoặc chẩn đoán tâm lý).",
                                "word_count_target": "280–330 từ",
                                "instructions": "Kết hợp chiều sâu khái niệm với ít nhất một ví dụ/dụ ngôn thực tế sắc nét. Bắt buộc sử dụng chuẩn xác: (1) tối thiểu 2 Resumptive Modifiers (lặp lại danh từ hoặc tính từ sau dấu gạch ngang/dấu phẩy để mở rộng mệnh đề không dùng ', which' mơ hồ), (2) 1 Summative Modifier, và (3) tối thiểu 4 từ vựng Unit 8 (reify/reification, falsifiable, heuristic, axiomatic, teleological, epistemic humility).",
                                "sample_answer": (
                                    "No complex society can govern itself without quantitative shorthand. "
                                    "Public health ministries compress millions of varied lives into quality-adjusted life years; universities distill years of seminar inquiry into grade-point averages—heuristics indispensable for coordinating scarce resources at scale. "
                                    "Intellectual distortion begins not with abstraction itself, but with reification: the quiet cognitive slip whereby a convenient proxy hardens into the very reality it was hired to approximate.\n\n"
                                    "Consider how algorithmic hiring platforms score 'cultural fit' and 'leadership trajectory' from five-minute video interviews. "
                                    "Trained on historical promotion records from a single corporate era, such models treat past executive mannerisms as axiomatic markers of universal competence—markers that penalize reflective introverts, regional accents, and unconventional thinkers before a human conversation ever occurs. "
                                    "Even more insidious is the closed feedback loop that follows. "
                                    "Because rejected candidates never enter the firm to prove the forecast wrong, the algorithm's core assumptions cease to be empirically falsifiable—a methodological blind spot masquerading as predictive precision.\n\n"
                                    "Escaping that loop requires resisting teleological myths of effortless technocratic perfection. "
                                    "Every statistical model remains partial—partial in the variables it can observe, and partial toward the institutional past from which its weights were drawn. "
                                    "Cultivating epistemic humility means keeping human judgment and random audit trails permanently in the loop: treating metrics as provisional flashlights that illuminate specific corners of a problem, never as sovereign mirrors of human worth. History repeatedly warns that whenever a convenient quantitative proxy is reified into an infallible target, actors swiftly optimize the indicator while hollowing out the underlying craft it was designed to measure—a distortion visible across hospital triage queues, academic citation rings, and algorithmic lending scores alike. Cultivating epistemic humility therefore means building contestability and qualitative peer judgment directly into institutional oversight before simplified numbers harden into unexamined dogma."
                                ),
                                "rubric": [
                                    "Điểm mạnh về Tầm vóc Tư tưởng & Tính Minh triết C2: Giữ lập trường biện chứng sâu sắc (bảo vệ nhu cầu trừu tượng hóa trước khi giải phẫu lỗi reification và vòng lặp tự đóng kín làm mất tính falsifiable); cần cải thiện nếu sa vào bài kích công nghệ một chiều.",
                                    "Điểm mạnh về Làm chủ Câu Phức bằng Resumptive & Summative Modifiers: Vận dụng xuất sắc Noun Resumptive ('...axiomatic markers of universal competence—markers that penalize...'), Adjective Resumptive chơi chữ hai nghĩa của 'partial' ('Every statistical model remains partial—partial in the variables..., and partial toward...'), và 2 Summative Modifiers ('—heuristics indispensable...', '—a methodological blind spot...'); cần cải thiện nếu tách nhầm thành câu cụt.",
                                    "Điểm mạnh về Từ vựng Nhận thức luận: Tích hợp chính xác 'heuristics', 'reification', 'axiomatic markers', 'empirically falsifiable', 'teleological myths', 'epistemic humility'.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Phân tích Nghệ thuật Chơi chữ Học thuật (Polysemous Resumptive) ở Đoạn 3 Bài mẫu",
                                "steps": [
                                    "Đọc kỹ câu: 'Every statistical model remains partial—partial in the variables it can observe [= chỉ thấy một phần, không đầy đủ], and partial toward the institutional past [= thiên vị nghiêng về quá khứ]!'.",
                                    "Chỉ ra lý do vì sao mô hình lọc ứng viên tự động ở đoạn 2 mất đi tính 'empirically falsifiable' (vì người bị loại không bao giờ được tuyển vào để chứng minh máy đã dự báo sai!).",
                                ],
                                "worked_example": "Closed-loop rejection destroys falsifiability + polysemous Adjective Resumptive ('partial in... and partial toward...') = C2 prose artistry.",
                            },
                            "independent_practice": {
                                "title": "Viết Tiểu luận Triết học Phi hư cấu 280–330 từ",
                                "task": "Viết bài tiểu luận 280–330 từ khám phá giới hạn của một thước đo trong ngành của bạn, đảm bảo sử dụng ít nhất 2 Resumptive Modifiers và 4 khái niệm nhận thức luận Unit 8.",
                                "self_check": [
                                    "0 đại từ ', which' mơ hồ tiền từ.",
                                    "Dùng 'falsifiable' đúng chuẩn triết học khoa học.",
                                ],
                            },
                            "summary": [
                                "Hoàn thành Chương 4 C2: bạn đã mở rộng biên độ tiếng Anh Tinh thông sang cả hai đỉnh cao nhân văn — phê bình văn chương nghệ thuật (Unit 7) và tiểu luận triết học nhận thức luận (Unit 8).",
                            ],
                            "knowledge_connection": {
                                "previous": "Hợp nhất mỹ học văn chương và triết học khoa học thành năng lực đọc – viết mọi loại văn bản phức hợp theo chuẩn định hướng CEFR C2.",
                                "next": "Làm Unit 8 Assessment & Module 4 Assessment trước khi tiến vào Chương 5: Biến hóa Đa Thanh ghi Chuyên gia (Cross-Register Agility) & Tổng kết Đỉnh cao CEFR C2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U8.5] Câu nào dưới đây kết hợp chuẩn xác cả Resumptive Modifier lẫn khái niệm 'falsifiable' của triết học khoa học bậc C2?",
                                [
                                    "Closed-loop hiring models insulate themselves from disconfirming data—data without which their predictions cease to be empirically falsifiable.",
                                    "Closed-loop hiring models generate falsifiable data, which means the data were illegally forged by applicants.",
                                    "Closed-loop hiring models rely on rigid heuristics. Automated heuristics that are never empirically falsified by theological axioms.",
                                    "Reifying epistemic humility across quarterly audits, the closed-loop hiring model remained partial, which proved empirically partial.",
                                ],
                                "Closed-loop hiring models insulate themselves from disconfirming data—data without which their predictions cease to be empirically falsifiable.",
                                "Noun Resumptive ('...disconfirming data—data without which...') xóa sạch mơ hồ và dùng chuẩn 'empirically falsifiable' (= có khả năng kiểm định bác bỏ bằng thực nghiệm).",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C2 U8.5] Điền tính từ C2 (12 chữ cái, phân biệt với 'theological' = thần học!) chỉ lối giải thích mục đích luận xem lịch sử/tiến hóa như luôn hướng thẳng về một đích đến định sẵn: 'Historians rejected the ___ myth that technological change automatically marches toward greater democracy.'",
                                ["teleological"],
                                "'teleological myth/narrative' = lối tự sự mục đích luận coi tiến trình lịch sử có đích đến tất yếu định sẵn.",
                                hint="Tính từ 12 chữ cái bắt đầu bằng 'teleol...'",
                            ),
                            _order(
                                "[C2 U8.5] Sắp xếp các cụm thành câu kết nhận thức luận chuẩn C2:",
                                ["Epistemic humility", "treats metrics", "as provisional probes—", "probes that invite inquiry", "rather than", "commanding blind deference."],
                                "Noun Resumptive ('...provisional probes—probes that invite inquiry...') tạo câu chốt vừa uyển chuyển vừa sắc bén.",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C2 Unit 8 Assessment] Chọn câu giải thích ĐÚNG nhất sự khác biệt giữa 'a falsifiable hypothesis' và 'a falsified dataset':",
                        [
                            "'A falsifiable hypothesis' là một giả thuyết đạt chuẩn khoa học vì có thể đưa ra kiểm nghiệm thực tế để bác bỏ nếu sai; còn 'a falsified dataset' là bộ dữ liệu đã bị ngụy tạo/làm giả (hoặc một mệnh đề đã bị chứng minh sai).",
                            "Cả hai cụm từ đều mang hàm ý phê phán tiêu cực nặng nề như nhau, đều chỉ các công trình mắc lỗi gian lận dữ liệu học thuật và cần bị thu hồi ngay lập tức.",
                            "'A falsifiable hypothesis' chỉ một giả thuyết đã được chứng minh là sai lầm, còn 'a falsified dataset' chỉ bộ dữ liệu đã qua kiểm chứng độc lập nên hoàn toàn đáng tin cậy.",
                            "'A falsifiable hypothesis' là thuật ngữ chuyên biệt chỉ xuất hiện trong các văn bản thần học cổ điển, còn 'a falsified dataset' chỉ dùng trong phê bình văn học hiện đại.",
                        ],
                        "'A falsifiable hypothesis' là một giả thuyết đạt chuẩn khoa học vì có thể đưa ra kiểm nghiệm thực tế để bác bỏ nếu sai; còn 'a falsified dataset' là bộ dữ liệu đã bị ngụy tạo/làm giả (hoặc một mệnh đề đã bị chứng minh sai).",
                        "Phân biệt chuẩn xác tiêu chuẩn Popperian falsifiability với hành vi ngụy tạo/bác bỏ ('falsified').",
                    ),
                    _fill(
                        "[C2 Unit 8 Assessment] Điền danh từ C2 (11 chữ cái, danh từ của 'reify') chỉ sai lầm vật hóa một thước đo trừu tượng thành thực thể có thật: 'Goodhart's Law warns against the ___ of diagnostic proxies into rigid performance idols.'",
                        ["reification"],
                        "'the reification of [abstract construct]' = sự vật hóa/thực thể hóa khái niệm trừu tượng.",
                        hint="Danh từ 11 chữ cái bắt đầu bằng 'reific...'",
                    ),
                    _tf(
                        "[C2 Unit 8 Assessment] Đúng hay Sai: Một Resumptive Modifier hợp lệ trong tiếng Anh C2 phải được gắn liền vào mệnh đề chính bằng dấu phẩy hoặc dấu gạch ngang chứ không được tách riêng thành một câu không có động từ chia thì.",
                        True,
                        "Đúng — tách cụm 'Models never intended to predict panics.' ra đứng riêng sau dấu chấm sẽ tạo lỗi câu cụt (sentence fragment); gắn bằng dấu gạch ngang '—models never intended...' mới là Resumptive Modifier chuẩn mực.",
                    ),
                    _order(
                        "[C2 Unit 8 Assessment] Sắp xếp các cụm thành câu có Adjective Resumptive Modifier chuẩn C2:",
                        ["Every proxy metric", "remains partial—", "partial in what it counts,", "and partial toward", "yesterday's orthodoxy."],
                        "Adjective Resumptive nhắc lại tính từ 'partial' để khai thác hai tầng nghĩa bổ sung cho nhau.",
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[C2 Module 4 Assessment] Trong trích đoạn văn chương ngôi thứ ba quá khứ: 'Margaret closed the piano lid. Let the critics praise flashier prodigies! Had she not preserved the conservatory's true lineage for thirty winters? Tomorrow they would realize what quiet mastery sounded like.' — Thủ pháp tự sự nào đang vận hành ở ba câu sau?",
                [
                    "Free Indirect Discourse (Lời gián tiếp tự do) hòa quyện ngôi thứ ba quá khứ với giọng độc thoại tự vệ và chỉ từ hiện tại ('Tomorrow') của nhân vật.",
                    "Mandative Subjunctive quy định các điều khoản nội quy bắt buộc dành cho nghệ sĩ biểu diễn trong phòng hòa nhạc.",
                    "Báo cáo khách quan của người kể chuyện toàn tri xác nhận các nhà phê bình sẽ xin lỗi vào ngày mai.",
                    "Lỗi pha trộn ẩn dụ không tương thích (mixed metaphor) giữa trường nghĩa âm nhạc cổ điển và hình ảnh ba mươi mùa đông.",
                ],
                "Free Indirect Discourse (Lời gián tiếp tự do) hòa quyện ngôi thứ ba quá khứ với giọng độc thoại tự vệ và chỉ từ hiện tại ('Tomorrow') của nhân vật.",
                "Câu cảm thán 'Let the critics...!', câu hỏi 'Had she not...?' và 'Tomorrow... would' không có động từ dẫn là dấu ấn không thể nhầm lẫn của Free Indirect Discourse.",
            ),
            _mcq(
                "[C2 Module 4 Assessment] Chọn câu sử dụng Resumptive Modifier và từ vựng nhận thức luận C2 chuẩn xác nhất:",
                [
                    "Planners mistook countable timber rows for living ecosystems—ecosystems whose invisible fungal networks defied simplistic ledgers.",
                    "Planners mistook countable timber rows for living ecosystems, which unexpectedly defied all theological illusions across Europe.",
                    "Mistaking uniform timber rows for resilient ecosystems. Living ecosystems whose hidden networks reified epistemic bathos.",
                    "Across the engineered forest did stand it, an axiomatic heuristic of neatly ordered and falsified spruce monocultures.",
                ],
                                "Planners mistook countable timber rows for living ecosystems—ecosystems whose invisible fungal networks defied simplistic ledgers.",
                "Noun Resumptive ('...living ecosystems—ecosystems whose...') xóa sạch mơ hồ và kết nối trực tiếp tới luận điểm nhận thức luận.",
            ),
            _fill(
                "[C2 Module 4 Assessment] Điền tính từ mỹ học C2 (7 chữ cái, đọc /ˌel.əˈdʒaɪ.ək/) mô tả âm hưởng trầm buồn, hoài niệm tiếc nuối một thế giới đang phai tàn: 'An ___ undertone pervades the memoir's final chapters on vanishing shipyards.'",
                ["elegiac"],
                "'an elegiac undertone/meditation' = âm hưởng hoài niệm trầm buồn như khúc bi ca.",
                hint="Tính từ 7 chữ cái của 'elegy': eleg___",
            ),
            _tf(
                "[C2 Module 4 Assessment] Đúng hay Sai: Thái độ 'epistemic humility' (khiêm cung nhận thức) đòi hỏi nhà khoa học sử dụng các chỉ số như những công cụ thăm dò có thể kiểm nghiệm và hiệu chỉnh, thay vì tôn sùng chúng như những tiên đề bất khả xâm phạm.",
                True,
                "Đúng — đó chính là tinh thần cốt lõi của khiêm cung nhận thức ở trình độ C2.",
            ),
        ],
    },
]
