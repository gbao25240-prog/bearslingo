"""English C1 Master Curriculum — Part 1 (Modules 1–2, Units 1–4, 20 full lessons).

CEFR-oriented C1 Advanced — Modules 1 & 2:
- Module 1: Advanced Communication, Emphasis & Pragmatic Nuance
  - Unit 1: Register Shifting, Diplomatic Hedging & Negative Inversion
    (preserves legacy slug `en-c1-negative-inversion`)
  - Unit 2: Information Focus, Clefting & Implicit Stance
    (preserves legacy slug `en-c1-l01-cleft-sentences-emphasis`)
- Module 2: Critical Thinking, Epistemic Caution & Complex Argumentation
  - Unit 3: Epistemic Modality, Participle Clauses & Academic Caution
    (preserves legacy slug `en-c1-l02-participle-clauses-hedging`)
  - Unit 4: Evaluating Methodology, Causal Fallacies & Counter-Evidence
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


def _c1_listening(
    scenario: str,
    transcript: str,
    transcript_vi: str,
    key_expressions: list[str],
    listening_strategy: str,
) -> dict:
    return _b1_listening(
        scenario=scenario,
        transcript=transcript,
        transcript_vi=transcript_vi,
        key_expressions=key_expressions,
        listening_strategy=listening_strategy,
        speed_hint="Nghe ở tốc độ tự nhiên 1.0x để nắm lập trường ẩn ý và tín hiệu chuyển ý bậc C1; dùng 0.9x khi cần bóc tách cấu trúc rào đón (hedging).",
    )


EN_C1_MODULES_1_2: list[dict] = [
    # =========================================================================
    # MODULE 1: ADVANCED COMMUNICATION, EMPHASIS & PRAGMATIC NUANCE (UNITS 1–2)
    # =========================================================================
    {
        "title": "Chương 1: Giao tiếp Chuyên sâu, Cấu trúc Nhấn mạnh & Sắc thái Ngữ dụng C1",
        "description": "Làm chủ khả năng điều chỉnh thanh ghi (register), nói giảm ngoại giao, đảo ngữ phủ định nhấn mạnh (Negative & Restrictive Inversion), câu chẻ (Cleft Sentences) và nhận diện hàm ý trong giao tiếp chuyên môn – học thuật định hướng CEFR C1.",
        "objectives": [
            "Chuyển đổi linh hoạt thanh ghi và sắc thái ngoại giao trong đàm phán, phản biện chuyên nghiệp bằng collocations và idioms chuẩn C1.",
            "Vận dụng chính xác Đảo ngữ phủ định/giới hạn (Not only, Seldom, Under no circumstances, No sooner... than, Only after...) và Câu chẻ (It-cleft, Wh-cleft, All-cleft).",
            "Nhận diện thái độ, hàm ý (implicature) và rào đón lịch sự trong văn bản và hội thoại chuyên sâu.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 1: REGISTER SHIFTING, DIPLOMATIC HEDGING & NEGATIVE INVERSION
            # -----------------------------------------------------------------
            {
                "title": "Unit 1: Register Shifting, Diplomatic Hedging & Negative Inversion",
                "description": "Từ vựng ngoại giao – sắc thái thanh ghi và hệ thống đảo ngữ phủ định/giới hạn tạo sức nặng tu từ bậc C1.",
                "lessons": [
                    {
                        "slug": "en-c1-u1-l1-diplomatic-nuance-vocab",
                        "title": "Bài 1.1: Sắc thái Ngoại giao, Idioms Công sở & Điều chỉnh Thanh ghi (Register)",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chuẩn xác 6 cụm từ vựng/idioms C1 về giao tiếp tinh tế (tactful, candid, reservations, read between the lines, walk a fine line, unequivocally) đúng ngữ cảnh trang trọng.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt sắc thái và thanh ghi của 6 mục từ/cụm thành ngữ C1: candid, reservations, unequivocally, tactful, walk a fine line, read between the lines.",
                                "Chuyển đổi lời phê bình trực diện sang ngôn ngữ ngoại giao chuyên nghiệp mà vẫn giữ nguyên thông điệp cốt lõi.",
                            ],
                            "introduction": "Ở cấp độ C1, rào cản không còn là 'nói cho người khác hiểu ý chính', mà là nói sao cho đúng mức độ tinh tế của bối cảnh: khi nào cần thẳng thắn xây dựng (candid), khi nào cần bày tỏ dè dặt khéo léo (voice reservations) thay vì bác bỏ thô bạo.",
                            "vocabulary": [
                                {
                                    "word": "candid",
                                    "reading": "/ˈkæn.dɪd/",
                                    "pos": "adjective",
                                    "meaning": "thẳng thắn, bộc trực nhưng mang tính xây dựng và trung thực",
                                    "example": "To be entirely candid, the current rollout schedule leaves almost no margin for testing.",
                                    "example_vi": "Thành thật thẳng thắn mà nói, lịch triển khai hiện tại hầu như không chừa biên độ nào cho khâu kiểm thử.",
                                    "collocations": ["a candid assessment", "candid feedback", "to be entirely candid"],
                                    "context": "Sắc thái tích cực, chuyên nghiệp hơn 'blunt' (thẳng thừng dễ gây mất lòng).",
                                    "common_mistake": "Đánh đồng 'candid' với 'rude/blunt'; 'candid' ca ngợi sự trung thực cởi mở.",
                                    "confusable_with": "blunt (/blʌnt/ — thẳng thừng, thiếu khéo léo)",
                                },
                                {
                                    "word": "reservations",
                                    "reading": "/ˌrez.ɚˈveɪ.ʃənz/",
                                    "pos": "noun (plural)",
                                    "meaning": "sự dè dặt, băn khoăn, chưa hoàn toàn đồng thuận về một kế hoạch",
                                    "example": "Several board members expressed grave reservations about acquiring an unprofitable rival.",
                                    "example_vi": "Nhiều thành viên hội đồng quản trị bày tỏ sự băn khoăn sâu sắc về việc mua lại một đối thủ chưa có lãi.",
                                    "collocations": ["express/voice reservations", "have serious reservations about", "without reservation"],
                                    "context": "Nghĩa bóng C1 luôn dùng số nhiều ('have reservations') trừ cụm 'endorse without reservation' (ủng hộ hoàn toàn).",
                                    "common_mistake": "Dùng số ít 'I have a reservation about your idea' (dễ bị hiểu thành đặt bàn nhà hàng!).",
                                },
                                {
                                    "word": "unequivocally",
                                    "reading": "/ˌʌn.ɪˈkwɪv.ə.kəl.i/",
                                    "pos": "adverb",
                                    "meaning": "một cách dứt khoát, rõ ràng, không mảy may mơ hồ",
                                    "example": "The audit committee unequivocally rejected any attempt to defer safety upgrades.",
                                    "example_vi": "Ủy ban kiểm toán đã dứt khoát bác bỏ mọi ý định trì hoãn nâng cấp an toàn.",
                                    "collocations": ["state unequivocally", "unequivocally condemn/reject", "unequivocal support"],
                                    "context": "Dùng trong tuyên bố chính thức, pháp lý hoặc học thuật khi muốn khóa chặt mọi cách hiểu nước đôi.",
                                    "common_mistake": "Đọc sai trọng âm; trọng âm chính rơi vào âm '-QUIV-': /ˌʌn.ɪˈkwɪv.ə.kəl.i/.",
                                },
                                {
                                    "word": "walk a fine line (between A and B)",
                                    "reading": "/wɔːk ə faɪn laɪn/",
                                    "pos": "idiom",
                                    "meaning": "cân bằng khéo léo giữa hai thái cực rất dễ trượt sang sai lầm",
                                    "example": "Central banks must walk a fine line between curbing inflation and stalling job growth.",
                                    "example_vi": "Các ngân hàng trung ương phải cân bằng khéo léo giữa kiềm chế lạm phát và làm đình trệ tăng trưởng việc làm.",
                                    "collocations": ["walk/tread a fine line between...", "a fine line between confidence and arrogance"],
                                    "context": "Thành ngữ chuẩn mực dùng được cả trong báo chí kinh tế, học thuật và thuyết trình điều hành.",
                                    "common_mistake": "Dùng giới từ 'with' thay vì 'between A and B'.",
                                },
                                {
                                    "word": "read between the lines",
                                    "reading": "/riːd bɪˈtwiːn ðə laɪnz/",
                                    "pos": "idiom",
                                    "meaning": "hiểu được hàm ý ẩn sau những lời nói/văn bản ngoại giao",
                                    "example": "Reading between the lines of the minister's statement, observers sensed an imminent policy U-turn.",
                                    "example_vi": "Đọc hiểu hàm ý sau tuyên bố của bộ trưởng, giới quan sát nhận thấy một cú đảo chiều chính sách sắp diễn ra.",
                                    "collocations": ["read between the lines", "subtle subtext"],
                                    "context": "Mô tả năng lực cốt lõi bậc C1: giải mã ngữ dụng (pragmatic decoding).",
                                    "common_mistake": "Quên '-s' ở 'lines' ('read between the line' -> SAI).",
                                },
                                {
                                    "word": "tactful",
                                    "reading": "/ˈtækt.fəl/",
                                    "pos": "adjective",
                                    "meaning": "khéo xử, tế nhị, biết giữ thể diện cho người nghe khi xử lý vấn đề nhạy cảm",
                                    "example": "A tactful moderator redirects tangential remarks without humiliating the speaker.",
                                    "example_vi": "Một người điều phối tế nhị biết hướng lại các phát biểu lạc đề mà không làm diễn giả bẽ mặt.",
                                    "collocations": ["a tactful reminder", "handle a dispute tactfully", "tact and diplomacy"],
                                    "context": "Phân biệt 'tactful' (tế nhị trong ứng xử xã hội) với 'tactical' (mang tính chiến thuật!).",
                                    "common_mistake": "Nhầm 'tactful' (tế nhị) với 'tactical' (/ˈtæk.tɪ.kəl/ — thuộc chiến thuật).",
                                    "confusable_with": "tactical (thuộc về chiến thuật ngắn hạn)",
                                },
                            ],
                            "grammar": [
                                {
                                    "title": "Mẫu câu Giảm nhẹ Ngoại giao (Diplomatic Softening Patterns)",
                                    "formula": "I take your point on X; that said, I still have reservations regarding Y. | With all due respect, X may warrant closer scrutiny.",
                                    "usage": "Giữ không khí hợp tác chuyên nghiệp khi phản đối đề xuất của cấp trên hoặc đối tác ở trình độ C1.",
                                    "examples": [
                                        "Direct/Blunt: Your cost estimate is completely unrealistic. -> C1 Diplomatic: To be candid, I have some reservations about whether the current cost projection accounts for peak logistics fees.",
                                    ],
                                    "common_mistakes": [
                                        "Dùng 'With all due respect' rồi ngay sau đó công kích cá nhân khiến câu mang giọng mỉa mai thù địch.",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "Chuyển đổi nhận xét gay gắt sang thanh ghi ngoại giao C1",
                                "steps": [
                                    "Đọc câu gốc suồng sã: 'Your vendor choice is bad and everyone can see the contract is risky.'",
                                    "Viết lại bằng 'express reservations' và 'walk a fine line' để phù hợp biên bản họp hội đồng.",
                                ],
                                "worked_example": "Several stakeholders voiced reservations about the vendor contract, noting that we must walk a fine line between cost cutting and service reliability.",
                            },
                            "independent_practice": {
                                "title": "Soạn email phản hồi đề xuất nhạy cảm (70–90 từ)",
                                "task": "Viết một đoạn phản hồi ngắn (3–4 câu) gửi trưởng dự án khi bạn thấy tiến độ quá gấp, sử dụng ít nhất 3 mục từ: 'candid', 'reservations', và 'walk a fine line'.",
                                "self_check": [
                                    "Dùng 'reservations' ở dạng số nhiều.",
                                    "Giữ giọng điệu hợp tác, tập trung vào rủi ro hệ thống thay vì đổ lỗi cá nhân.",
                                ],
                            },
                            "summary": [
                                "Kiểm soát thanh ghi C1 đòi hỏi phân biệt sắc thái tinh vi: candid vs. blunt, tactful vs. tactical, have reservations (số nhiều).",
                                "Thành ngữ học thuật – công sở như 'walk a fine line between A and B' và 'read between the lines' tăng độ tự nhiên và sức biểu đạt.",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp từ kiểm soát văn phong trang trọng cơ bản ở B2 lên điều tiết sắc thái ngoại giao và hàm ý C1.",
                                "next": "Kết hợp vốn từ sắc thái C1 với cấu trúc Đảo ngữ phủ định nhấn mạnh ở Bài 1.2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U1.1] Chọn từ đúng nhất về mặt sắc thái và chính tả cho biên bản họp: 'While praising the team's creativity, the director voiced serious ___ about the unverified revenue assumptions.'",
                                ["reservations", "preservations", "tactics", "bluntness"],
                                "reservations",
                                "Collocation chuẩn C1: 'voice/express serious reservations about...' = bày tỏ sự dè dặt/băn khoăn có cơ sở.",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C1 U1.1] Điền tính từ đúng (khéo léo, tế nhị — tránh nhầm với 'chiến thuật'): 'Sending a private note rather than correcting him on stage was a remarkably ___ decision.'",
                                ["tactful"],
                                "'tactful' = tế nhị, khéo xử giữ thể diện cho người khác (khác với 'tactical' = chiến thuật).",
                                hint="Tính từ 7 chữ cái bắt đầu bằng 'tact...'",
                            ),
                            _match(
                                "[C1 U1.1] Nối từ/thành ngữ C1 với ý nghĩa ngữ dụng chính xác:",
                                {
                                    "candid": "thẳng thắn, trung thực trên tinh thần xây dựng",
                                    "unequivocally": "một cách dứt khoát, không mảy may nước đôi",
                                    "walk a fine line": "cân bằng khéo léo giữa hai thái cực dễ sai lầm",
                                    "read between the lines": "nhận ra hàm ý ẩn sau phát ngôn bề mặt",
                                },
                                "Nắm chuẩn sắc thái ngữ dụng giúp diễn đạt và đọc hiểu chính xác ở cấp độ C1.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-negative-inversion",
                        "title": "Bài 1.2: Đảo ngữ Phủ định & Giới hạn (Negative & Restrictive Inversion)",
                        "skill_focus": "grammar",
                        "objective": "Áp dụng chuẩn xác đảo ngữ trợ động từ với trạng từ phủ định/giới hạn (Not only, Seldom, Rarely, Under no circumstances, No sooner... than, Only after...) trong diễn văn và viết học thuật C1.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Chia đúng trợ động từ đảo ngữ ngay sau Not only, Seldom, Rarely, Little, Under no circumstances, In no way.",
                                "Phân biệt vị trí đảo ngữ trong các cụm 'Only after / Only when / Not until + [Mệnh đề phụ không đảo], + [Trợ động từ + S + V ở mệnh đề chính]'.",
                                "Kết hợp chuẩn các cặp tương liên 'No sooner + had + S + V3 + than...' và 'Hardly/Scarcely + had + S + V3 + when...'.",
                            ],
                            "introduction": "Đảo ngữ phủ định (Negative Inversion) là dấu ấn tu từ tiêu biểu của trình độ C1: bằng cách đưa trạng ngữ phủ định hoặc giới hạn lên đầu câu và đảo trợ động từ lên trước chủ ngữ, người viết tạo điểm nhấn hùng biện sắc bén. Tuy nhiên, lạm dụng quá dày hoặc đảo nhầm mệnh đề trong câu 'Only after...' lại là lỗi rất dễ lộ.",
                            "vocabulary": [
                                {
                                    "word": "retention",
                                    "reading": "/rɪˈten.ʃən/",
                                    "pos": "noun",
                                    "meaning": "khả năng giữ chân (nhân sự/học viên) hoặc lưu giữ thông tin",
                                    "example": "Not only did the mentorship scheme cut costs, but it also boosted staff retention.",
                                    "example_vi": "Chương trình cố vấn không chỉ cắt giảm chi phí mà còn nâng cao tỷ lệ giữ chân nhân sự.",
                                    "collocations": ["employee retention", "data retention policy"],
                                    "context": "Thuật ngữ quản trị và giáo dục cốt lõi ở bậc C1.",
                                    "common_mistake": "Nhầm với 'attention' hoặc dùng giới từ sai ('retention of talent').",
                                },
                                {
                                    "word": "precedent",
                                    "reading": "/ˈpres.ə.dənt/",
                                    "pos": "noun",
                                    "meaning": "tiền lệ (vụ việc/quyết định trước làm chuẩn cho sau này)",
                                    "example": "Seldom has a single court ruling set such a far-reaching legal precedent.",
                                    "example_vi": "Hiếm khi một phán quyết đơn lẻ của tòa án lại thiết lập một tiền lệ pháp lý sâu rộng đến vậy.",
                                    "collocations": ["set a dangerous precedent", "without precedent"],
                                    "context": "Chú ý phân biệt chính tả/phát âm với 'president' (/ˈprez.ɪ.dənt/).",
                                    "common_mistake": "Viết nhầm 'precedent' (tiền lệ, âm /s/) thành 'president' (tổng thống/chủ tịch, âm /z/).",
                                },
                            ],
                            "grammar": [
                                {
                                    "title": "1. Đảo ngữ trực tiếp ngay đầu câu (Negative & Restrictive Adverbials)",
                                    "formula": "Not only / Seldom / Rarely / Never before / Little / Under no circumstances / At no point + Auxiliary + Subject + Main Verb",
                                    "usage": "Dùng tiết chế (1–2 lần trong một bài luận hoặc bài phát biểu) để nhấn mạnh tính hiếm gặp, mức độ nghiêm ngặt hoặc tác động kép.",
                                    "examples": [
                                        "Not only did the policy cut operational costs, but it also improved staff retention.",
                                        "Seldom have epidemiologists observed such rapid cross-border transmission.",
                                        "Under no circumstances should confidential clinical records be transmitted over unencrypted channels.",
                                        "Little did the founders anticipate that an internal tool would reshape global logistics.",
                                    ],
                                    "common_mistakes": [
                                        "Sai: 'Not only she won, but...' -> ✓ 'Not only did she win, but...'",
                                        "Sai: 'Under no circumstances they must share...' -> ✓ 'Under no circumstances must/should they share...'",
                                    ],
                                },
                                {
                                    "title": "2. Đảo ngữ Trì hoãn (Only after / Only when / Not until) & Cặp Thời gian Tức thì (No sooner... than)",
                                    "formula": "Only after / Only when / Not until + [S1 + V1 (KHÔNG ĐẢO)] + [Aux + S2 + V2 (ĐẢO Ở MỆNH ĐỀ CHÍNH)]  |  No sooner + had + S + V3 + than + S + V2(past)",
                                    "usage": "'Only after/when/Not until' trì hoãn phép đảo sang mệnh đề chính. 'No sooner... than' (KHÔNG đi với 'when') diễn tả hai sự kiện nối tiếp nhau tức thì.",
                                    "examples": [
                                        "Only after the external audit was published did the board acknowledge the accounting flaw.",
                                        "Not until the third trial concluded were researchers confident enough to release the vaccine.",
                                        "No sooner had the keynote ended than journalists surrounded the podium.",
                                    ],
                                    "common_mistakes": [
                                        "Đảo sai mệnh đề: Sai 'Only after did the audit finish, the board acted.' -> ✓ 'Only after the audit finished did the board act.'",
                                        "Ghép sai cặp: Sai 'No sooner had we arrived when it rained.' -> ✓ 'No sooner ... than' (còn 'Hardly/Scarcely ... when').",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Xác định vị trí trợ động từ trong câu đảo ngữ C1",
                                "steps": [
                                    "Viết lại với 'Not only': 'The reform simplified tax filing and reduced compliance fraud.' -> 'Not only did the reform simplify tax filing, but it also reduced compliance fraud.'",
                                    "Viết lại với 'Only when': 'The team noticed the memory leak only when traffic tripled.' -> 'Only when traffic tripled did the team notice the memory leak.'",
                                ],
                                "worked_example": "No sooner had the embargo been lifted than regional exports surged by forty percent.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu mở đầu báo cáo điều hành bằng Đảo ngữ C1",
                                "task": "Viết 3 câu trang trọng: (1) dùng 'Seldom have/has...', (2) dùng 'Under no circumstances should...', (3) dùng 'Only after [mệnh đề] did...'.",
                                "self_check": [
                                    "Động từ chính sau 'did' phải trở về nguyên mẫu không chia.",
                                    "Trong câu 'Only after...', mệnh đề phụ đứng đầu giữ nguyên trật tự S+V, chỉ đảo ở mệnh đề chính.",
                                ],
                            },
                            "summary": [
                                "Trạng ngữ phủ định đứng đầu câu (Not only, Seldom, Little, Under no circumstances) kéo theo đảo trợ động từ ngay lập tức.",
                                "Với Only after / Only when / Not until + mệnh đề, phép đảo chỉ diễn ra ở mệnh đề chính đứng sau.",
                                "Ghi nhớ cặp chuẩn: 'No sooner + had + S + V3 + than' vs. 'Hardly/Scarcely + had + S + V3 + when'.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp với từ vựng thanh ghi trang trọng ở Bài 1.1 để tạo sức nặng hùng biện.",
                                "next": "Nhận diện tác dụng tu từ của đảo ngữ và hàm ý ngoại giao trong bài đọc phân tích ở Bài 1.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U1.2] Chọn phương án đúng ngữ pháp cho câu đảo ngữ nhấn mạnh: 'Not only ___ the quarterly deadline, but the engineering team also eliminated three legacy bottlenecks.'",
                                ["did they meet", "they met", "they did meet", "met they"],
                                "did they meet",
                                "Sau 'Not only' đứng đầu câu ở thì quá khứ đơn, phải đảo trợ động từ 'did' lên trước chủ ngữ và đưa động từ về nguyên mẫu: 'did they meet'.",
                                "grammar_practice",
                            ),
                            _mcq(
                                "[C1 U1.2] Chọn câu sử dụng cấu trúc 'Only after' ĐÚNG vị trí đảo ngữ:",
                                [
                                    "Only after the raw telemetry was cross-checked did the analysts publish their conclusion.",
                                    "Only after was the raw telemetry cross-checked, the analysts published their conclusion.",
                                    "Only after the raw telemetry was cross-checked the analysts did publish their conclusion.",
                                    "Only after did the raw telemetry cross-check, did the analysts publish their conclusion.",
                                ],
                                "Only after the raw telemetry was cross-checked did the analysts publish their conclusion.",
                                "Mệnh đề phụ theo sau 'Only after' giữ nguyên S+V ('the raw telemetry was cross-checked'), phép đảo diễn ra ở mệnh đề chính ('did the analysts publish').",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C1 U1.2] Điền liên từ đúng hoàn thành cặp đảo ngữ thời gian: 'No sooner had the merger been announced ___ antitrust regulators opened a formal inquiry.'",
                                ["than"],
                                "Cấu trúc cố định: 'No sooner + had + S + V3 + than + Clause' (so sánh phân biệt với 'Hardly/Scarcely ... when').",
                                hint="Liên từ 4 chữ cái đi cố định với 'No sooner'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u1-l3-pragmatic-subtext-reading",
                        "title": "Bài 1.3: Đọc sâu Hàm ý & Sắc thái Quyền lực — The Art of the Diplomatic Memo",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài phân tích dài bậc C1 (~265 từ), giải mã hàm ý rào đón (hedged critique), cấu trúc đảo ngữ tu từ và khoảng cách giữa ngôn từ bề mặt với ý định thực sự.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Phân tích cách các nhà lãnh đạo và chuyên gia chính sách dùng uyển ngữ (euphemism) và rào đón (hedging) để truyền tải thông điệp cứng rắn mà vẫn giữ thể diện.",
                                "Suy luận chính xác thái độ và cảnh báo ngầm của tác giả đối với văn hóa giao tiếp quá vòng vo.",
                            ],
                            "introduction": "Văn bản C1 hiếm khi phơi bày toàn bộ ý nghĩa trên bề mặt chữ nghĩa. Khi một thông cáo viết rằng một sáng kiến 'warrants further calibration before broader deployment', người đọc C1 hiểu ngay dự án đó đang bị phanh lại. Bài đọc dưới đây mổ xẻ cả sức mạnh lẫn mặt trái của ngôn ngữ ngoại giao nơi công sở.",
                            "reading": {
                                "title": "Saying 'No' Without Saying It: Decoding High-Context Corporate Diplomacy",
                                "passage": (
                                    "Seldom do senior executives announce a strategic reversal in blunt, unadorned prose. "
                                    "Instead, institutional memos routinely rely on calibrated understatement: a troubled acquisition is described as 'facing near-term integration headwinds,' while an unworkable proposal is praised as 'ambitious, though premature given current resource constraints.' "
                                    "To seasoned insiders able to read between the lines, such phrasing conveys an unmistakable verdict without inflicting public loss of face.\n\n"
                                    "Yet diplomatic indirection walks a perilous fine line. Used judiciously, tactful hedging lowers defensiveness and preserves coalition-building across rival departments. "
                                    "Only when stakeholders feel their expertise has been respected are they willing to revise entrenched positions. "
                                    "Beyond a certain threshold, however, habitual euphemism corrodes operational clarity. "
                                    "Junior engineers or regional partners unfamiliar with boardroom subtext may take tentative encouragement at face value, investing months in initiatives that leadership had quietly written off.\n\n"
                                    "The mark of advanced communicative competence is therefore neither relentless bluntness nor impenetrable politeness, but situational calibration. "
                                    "Effective leaders pair interpersonal tact with unmistakable action signals: they acknowledge competing priorities candidly, voice reservations with concrete evidence, and state unequivocally which milestones must be met before funding continues."
                                ),
                                "translation": (
                                    "Hiếm khi các lãnh đạo cấp cao công bố một cú đảo chiều chiến lược bằng thứ văn xuôi thẳng thừng, trần trụi. "
                                    "Thay vào đó, các bản ghi nhớ nội bộ thường xuyên dựa vào lối nói giảm được cân chỉnh kỹ: một thương vụ sáp nhập gặp rắc rối được mô tả là 'đang đối mặt với lực cản hội nhập ngắn hạn', trong khi một đề xuất bất khả thi lại được khen là 'giàu tham vọng, dù còn hơi sớm so với giới hạn nguồn lực hiện tại'. "
                                    "Với những người trong cuộc dày dạn biết đọc hiểu hàm ý, lối diễn đạt ấy truyền tải một phán quyết không thể nhầm lẫn mà không gây mất thể diện công khai.\n\n"
                                    "Thế nhưng sự vòng vo ngoại giao luôn bước đi trên một ranh giới mong manh đầy rủi ro. Khi được dùng đúng mực, lối rào đón tế nhị giúp giảm tâm lý phòng thủ và duy trì khả năng xây dựng liên minh giữa các phòng ban cạnh tranh. "
                                    "Chỉ khi các bên liên quan cảm thấy chuyên môn của họ được tôn trọng thì họ mới sẵn lòng điều chỉnh những lập trường đã bám rễ. "
                                    "Tuy nhiên, vượt quá một ngưỡng nhất định, thói quen dùng uyển ngữ sẽ ăn mòn sự minh bạch vận hành. "
                                    "Các kỹ sư trẻ hoặc đối tác khu vực chưa quen với hàm ý phòng họp có thể hiểu lời khích lệ xã giao theo đúng nghĩa đen, để rồi đổ hàng tháng trời vào những sáng kiến mà ban lãnh đạo thực chất đã âm thầm gạch bỏ.\n\n"
                                    "Do đó, dấu ấn của năng lực giao tiếp bậc cao không nằm ở sự thẳng thừng không khoan nhượng hay vẻ lịch sự tối nghĩa, mà ở khả năng hiệu chỉnh theo tình huống. "
                                    "Những nhà lãnh đạo hiệu quả kết hợp sự tế nhị trong quan hệ với các tín hiệu hành động rõ ràng: họ thẳng thắn ghi nhận các ưu tiên đối lập, nêu băn khoăn kèm bằng chứng cụ thể, và khẳng định dứt khoát cột mốc nào phải đạt được trước khi ngân sách tiếp tục được giải ngân."
                                ),
                                "strategy_tips": [
                                    "Chú ý 2 cấu trúc đảo ngữ tạo điểm nhấn lập luận trong bài: 'Seldom do senior executives announce...' (mở đoạn 1) và 'Only when stakeholders feel... are they willing...' (đoạn 2).",
                                    "Phân biệt ví dụ minh họa của tác giả ('near-term integration headwinds') với luận điểm cốt lõi ở đoạn 3 ('situational calibration').",
                                ],
                                "key_vocabulary": [
                                    {"word": "calibrated understatement", "meaning": "lối nói giảm được cân chỉnh có chủ đích"},
                                    {"word": "integration headwinds", "meaning": "lực cản / khó khăn trong quá trình sáp nhập"},
                                    {"word": "entrenched positions", "meaning": "những lập trường cố hữu, bám rễ sâu"},
                                    {"word": "take (something) at face value", "meaning": "hiểu/tin nguyên theo nghĩa bề mặt mà không xét hàm ý"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Giải mã uyển ngữ & xác định rủi ro truyền thông",
                                "steps": [
                                    "Giải thích hàm ý thực sự đằng sau cụm 'ambitious, though premature given current resource constraints' trong đoạn 1.",
                                    "Chỉ ra hậu quả cụ thể ở đoạn 2 khi nhân sự trẻ hoặc đối tác khu vực 'take tentative encouragement at face value'.",
                                ],
                                "worked_example": "Surface praise ('ambitious') cushions the rejection, while 'premature given resource constraints' is the actual veto.",
                            },
                            "independent_practice": {
                                "title": "Viết phản biện ngắn 75–95 từ về văn hóa uyển ngữ",
                                "task": "Viết 1 đoạn phân tích ngắn (3–4 câu) trả lời câu hỏi: Khi nào ngôn ngữ ngoại giao giúp ích và khi nào nó trở nên nguy hiểm trong quản lý dự án? Sử dụng ít nhất 1 câu đảo ngữ ('Seldom...' hoặc 'Only when...').",
                                "self_check": [
                                    "Thể hiện đúng tư duy 'situational calibration' thay vì chọn một cực đoan.",
                                    "Đặt đúng trợ động từ đảo ngữ ở mệnh đề chính.",
                                ],
                            },
                            "summary": [
                                "Ngôn ngữ ngoại giao bậc C1 sử dụng nói giảm (understatement) để bảo toàn thể diện nhưng có nguy cơ gây hiểu lầm nếu thiếu tín hiệu hành động cụ thể.",
                                "Thành ngữ quan trọng trong đọc hiểu hàm ý: 'take something at face value' vs. 'read between the lines', 'write off an initiative'.",
                            ],
                            "knowledge_connection": {
                                "previous": "Vận dụng trực tiếp từ vựng sắc thái (Bài 1.1) và đảo ngữ (Bài 1.2) trong văn bản phân tích dài.",
                                "next": "Luyện nghe nhận diện hàm ý, giọng điệu dè dặt và rào đón trong cuộc họp chiến lược ở Bài 1.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U1.3] Trong đoạn 1, cụm 'ambitious, though premature given current resource constraints' thực chất truyền tải thông điệp ngầm nào?",
                                [
                                    "Đề xuất này bị từ chối triển khai ở thời điểm hiện tại một cách lịch sự để giữ thể diện.",
                                    "Ban lãnh đạo đã phê duyệt ngân sách khẩn cấp vì đề xuất giàu tham vọng.",
                                    "Dự án chỉ cần bổ sung thêm một nhân sự trẻ là có thể triển khai ngay.",
                                    "Người viết hoàn toàn không hiểu giới hạn nguồn lực của tổ chức.",
                                ],
                                "Đề xuất này bị từ chối triển khai ở thời điểm hiện tại một cách lịch sự để giữ thể diện.",
                                "Đoạn 1 chỉ rõ đây là 'calibrated understatement' đối với 'an unworkable proposal' nhằm đưa ra phán quyết từ chối mà không làm mất mặt công khai.",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C1 U1.3] Theo đoạn 2, rủi ro lớn nhất của việc lạm dụng uyển ngữ (habitual euphemism) vượt quá ngưỡng hợp lý là gì?",
                                [
                                    "Những người chưa quen hàm ý có thể hiểu lời khích lệ xã giao theo nghĩa đen và lãng phí nguồn lực vào dự án đã bị ngầm loại bỏ.",
                                    "Các giám đốc điều hành cấp cao sẽ lập tức bị đình chỉ công tác vì sử dụng câu chữ ngoại giao quá dài dòng trong biên bản.",
                                    "Các phòng ban có lợi ích đối lập sẽ hợp tác vượt quá phạm vi ủy quyền và làm chậm tiến độ phê duyệt dự án.",
                                    "Nó khiến mọi biên bản họp chiến lược trở nên quá gay gắt, trực diện và dễ làm tổn thương tinh thần hợp tác giữa các nhóm.",
                                ],
                                "Những người chưa quen hàm ý có thể hiểu lời khích lệ xã giao theo nghĩa đen và lãng phí nguồn lực vào dự án đã bị ngầm loại bỏ.",
                                "Câu cuối đoạn 2 nêu rõ: nhân sự trẻ hoặc đối tác vùng 'may take tentative encouragement at face value, investing months in initiatives that leadership had quietly written off.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C1 U1.3] Đúng hay Sai: Tác giả kết luận rằng nhà lãnh đạo bậc cao nên loại bỏ hoàn toàn sự tế nhị ngoại giao và luôn phê bình thẳng thừng mọi lúc.",
                                False,
                                "Sai — đoạn 3 khẳng định năng lực C1 không phải 'relentless bluntness' mà là 'situational calibration': kết hợp sự tế nhị trong quan hệ với tín hiệu hành động và cột mốc dứt khoát.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u1-l4-executive-briefing-implicature-listening",
                        "title": "Bài 1.4: Luyện nghe Hàm ý & Thái độ Người nói — Cross-Border Launch Review",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu cuộc họp rà soát chiến lược cấp điều hành C1, nhận diện sự bất đồng ẩn sau lời khen ngoại giao, cấu trúc đảo ngữ trong lời nói và điều kiện phê duyệt thực chất.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Bắt chính xác tín hiệu bảo lưu quan điểm (hedged dissent) khi người nói dùng 'I wouldn't go so far as to say...', 'Admirable though that timeline is...'.",
                                "Xác định điều kiện tiên quyết mà Giám đốc Rủi ro (CRO) đặt ra trước khi cho phép mở rộng sang thị trường mới.",
                            ],
                            "introduction": "Trong các cuộc họp điều hành quốc tế ở trình độ C1, sự phản đối hiếm khi bắt đầu bằng chữ 'No'. Khi ai đó nói 'I'd be hesitant to sign off until...', thực chất đó là một quyền phủ quyết có điều kiện. Hãy lắng nghe kỹ khoảng cách giữa lời khen mở đầu và điều kiện ràng buộc ở cuối câu.",
                            "listening": _c1_listening(
                                scenario="Cuộc họp rà soát kế hoạch ra mắt nền tảng thanh toán tại khu vực Đông Âu giữa Giám đốc Tăng trưởng (Marcus) và Giám đốc Quản trị Rủi ro (helen).",
                                transcript=(
                                    "Marcus: Given last quarter's user growth, Helen, we're poised to launch across all three markets simultaneously on May first. Delaying now would hand first-mover advantage to our competitors.\n"
                                    "Helen: Your team's momentum is undeniable, Marcus, and under normal circumstances I'd be the first to champion an accelerated rollout. That said, I have serious reservations about treating all three jurisdictions as interchangeable.\n"
                                    "Marcus: Are you suggesting our compliance audit fell short?\n"
                                    "Helen: I wouldn't go so far as to call it defective, but seldom does a preliminary external review capture local data-residency nuances. Only after our fraud-detection thresholds have been stress-tested against live regional traffic can we credibly guarantee regulatory compliance.\n"
                                    "Marcus: So we freeze the entire May launch?\n"
                                    "Helen: Not at all. Walk a fine line here: launch a capped pilot in Warsaw on May first, gather four weeks of audited telemetry, and scale to the remaining two markets in June—provided anomaly rates stay below zero point two percent."
                                ),
                                transcript_vi=(
                                    "Marcus: Với đà tăng trưởng người dùng quý trước, Helen à, chúng ta đã sẵn sàng ra mắt đồng loạt ở cả ba thị trường vào ngày 1 tháng 5. Trì hoãn lúc này sẽ dâng lợi thế người đi đầu cho đối thủ.\n"
                                    "Helen: Đà tiến của nhóm anh là không thể phủ nhận, Marcus, và trong điều kiện bình thường tôi sẽ là người đầu tiên ủng hộ lịch triển khai tăng tốc. Tuy vậy, tôi có những băn khoăn nghiêm túc về việc coi cả ba khu vực pháp lý là giống hệt nhau.\n"
                                    "Marcus: Ý chị là đợt kiểm toán tuân thủ của chúng tôi chưa đạt yêu cầu sao?\n"
                                    "Helen: Tôi sẽ không đi xa đến mức gọi nó là thiếu sót, nhưng hiếm khi một đợt rà soát sơ bộ bên ngoài nắm hết được các sắc thái lưu trữ dữ liệu nội địa. Chỉ sau khi các ngưỡng phát hiện gian lận được kiểm thử chịu tải trên lưu lượng thực tế tại khu vực, chúng ta mới có thể cam kết tuân thủ pháp lý một cách đáng tin cậy.\n"
                                    "Marcus: Vậy là chúng ta đóng băng toàn bộ đợt ra mắt tháng Năm?\n"
                                    "Helen: Hoàn toàn không. Hãy giữ thế cân bằng khéo léo ở đây: ra mắt bản thí điểm giới hạn quy mô tại Warsaw vào ngày 1 tháng 5, thu thập dữ liệu giám sát có kiểm toán trong bốn tuần, rồi mở rộng sang hai thị trường còn lại vào tháng Sáu—với điều kiện tỷ lệ bất thường duy trì dưới 0,2%."
                                ),
                                key_expressions=[
                                    "under normal circumstances I'd be the first to champion... That said, ... (công thức ghi nhận trước khi phản biện)",
                                    "I wouldn't go so far as to call it... (cách bác bỏ cáo buộc cực đoan và định khung lại mức độ vấn đề)",
                                    "seldom does a preliminary review capture... / Only after... can we... (đảo ngữ nhấn mạnh rủi ro)",
                                    "a capped pilot ... provided anomaly rates stay below 0.2% (giải pháp thí điểm kèm ngưỡng định lượng)",
                                ],
                                listening_strategy="Tập trung vào các bước chuyển sau 'That said' và 'I wouldn't go so far as to...'. Đừng bị đánh lừa bởi lời khen mở đầu của Helen — hãy ghi chính xác 3 điều kiện thực thi ở lượt nói cuối.",
                            ),
                            "guided_practice": {
                                "title": "Phân tích chiến thuật phản biện giữ thể diện của Helen",
                                "steps": [
                                    "Khi Marcus hỏi mang tính phòng thủ 'Are you suggesting our compliance audit fell short?', Helen đã dùng cụm nào để hạ nhiệt nhưng vẫn giữ vững yêu cầu kỹ thuật?",
                                    "Tóm tắt 3 tham số cụ thể trong phương án thỏa hiệp cuối cùng của Helen (địa điểm, thời gian, ngưỡng số liệu).",
                                ],
                                "worked_example": "Helen softens the label ('wouldn't go so far as to call it defective') while insisting on live stress-testing -> capped Warsaw pilot on May 1, <0.2% anomaly threshold.",
                            },
                            "independent_practice": {
                                "title": "Luyện nói phản hồi câu hỏi phòng thủ (60 giây)",
                                "task": "Đóng vai trưởng bộ phận QA trả lời khi đồng nghiệp hỏi gắt: 'Are you saying my code isn't ready for production?' — sử dụng 'I wouldn't go so far as to say...' và 'Only after ... can we ...'.",
                                "self_check": [
                                    "Tránh trả lời 'Yes/No' cộc lốc; chuyển trọng tâm từ phán xét cá nhân sang tiêu chuẩn kiểm chứng.",
                                    "Dùng đúng đảo ngữ 'can we' sau mệnh đề 'Only after...'.",
                                ],
                            },
                            "summary": [
                                "Trong hội thoại điều hành C1, 'I wouldn't go so far as to...' giúp từ chối cách diễn giải cực đoan mà không rút lại cảnh báo chuyên môn.",
                                "Nghe hiểu C1 đòi hỏi bắt đồng thời sắc thái thái độ (dè dặt có căn cứ) và điều kiện ràng buộc định lượng.",
                            ],
                            "knowledge_connection": {
                                "previous": "Chuyển hóa khả năng đọc hàm ý từ văn bản viết (Bài 1.3) sang xử lý ngữ điệu và phản biện thời gian thực.",
                                "next": "Tích hợp toàn bộ Unit 1 vào nhiệm vụ Nói điều hành và Viết bản ghi nhớ chiến lược ở Bài 1.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U1.4] Khi nói 'I wouldn't go so far as to call it defective, but seldom does a preliminary external review capture local data-residency nuances', thái độ thực chất của Helen là gì?",
                                [
                                    "Khéo léo tránh chê bai trực diện nhóm của Marcus nhưng khẳng định bản rà soát sơ bộ chưa đủ sâu để đảm bảo an toàn pháp lý.",
                                    "Hoàn toàn hài lòng với bản rà soát tuân thủ sơ bộ và đồng ý phát hành đồng loạt cổng thanh toán tại cả ba thị trường.",
                                    "Cho rằng đơn vị kiểm toán pháp lý bên ngoài đã cố tình che giấu sai phạm và cần phải chấm dứt hợp đồng ngay lập tức.",
                                    "Muốn hủy bỏ vĩnh viễn kế hoạch mở rộng sang thị trường Đông Âu bất kể kết quả kiểm thử hệ thống tiếp theo ra sao.",
                                ],
                                "Khéo léo tránh chê bai trực diện nhóm của Marcus nhưng khẳng định bản rà soát sơ bộ chưa đủ sâu để đảm bảo an toàn pháp lý.",
                                "Helen dùng cấu trúc giảm nhẹ ngoại giao để giữ thể diện cho đồng nghiệp nhưng dùng đảo ngữ 'seldom does...' và 'Only after...' để giữ nguyên yêu cầu kiểm thử thực tế.",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C1 U1.4] Phương án triển khai nào được Helen đề xuất thay cho việc ra mắt đồng loạt ngày 1/5?",
                                [
                                    "Chạy thí điểm giới hạn tại Warsaw từ 1/5 trong 4 tuần, sau đó mở rộng sang 2 thị trường còn lại vào tháng 6 nếu tỷ lệ bất thường dưới 0,2%.",
                                    "Đóng băng toàn bộ lộ trình hiện đại hóa trong suốt sáu tháng để tuyển chọn một công ty tư vấn luật dữ liệu mới tại châu Âu.",
                                    "Vẫn phát hành đồng loạt tại cả ba thị trường đúng ngày 1/5 nhưng tạm tắt toàn bộ lớp lọc phát hiện gian lận tự động trong tuần đầu.",
                                    "Chỉ triển khai đồng loạt tại hai thị trường nhỏ hơn ngay ngày 1/5 và trì hoãn vô thời hạn lịch ra mắt tại Warsaw.",
                                ],
                                "Chạy thí điểm giới hạn tại Warsaw từ 1/5 trong 4 tuần, sau đó mở rộng sang 2 thị trường còn lại vào tháng 6 nếu tỷ lệ bất thường dưới 0,2%.",
                                "Lượt cuối của Helen nêu rõ: 'launch a capped pilot in Warsaw on May first, gather four weeks of audited telemetry, and scale... in June—provided anomaly rates stay below zero point two percent.'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C1 U1.4] Đúng hay Sai: Marcus ban đầu đề xuất triển khai tuần tự từng quốc gia một trong vòng ba quý để tránh rủi ro.",
                                False,
                                "Sai — Marcus ban đầu muốn ra mắt đồng loạt cả ba thị trường vào ngày 1/5 ('launch across all three markets simultaneously on May first') để giành lợi thế đi đầu.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u1-l5-diplomatic-pushback-memo-production",
                        "title": "Bài 1.5: Thực hành Nói & Viết C1 — Phản biện Ngoại giao & Bản Ghi nhớ Điều chỉnh Lộ trình",
                        "skill_focus": "writing",
                        "objective": "Trình bày miệng lượt phản biện ngoại giao 90 giây và viết Bản ghi nhớ điều hành (Executive Memo 180–220 từ) kết hợp điều chỉnh thanh ghi, từ vựng sắc thái và đảo ngữ nhấn mạnh C1.",
                        "estimated_minutes": 28,
                        "content": {
                            "learning_objectives": [
                                "Thực hiện lượt phản biện nói chuyên nghiệp giữ thể diện đối tác mà vẫn khóa chặt điều kiện an toàn/chất lượng.",
                                "Viết Executive Memo (180–220 từ) đúng chuẩn thanh ghi điều hành C1, tích hợp tự nhiên ít nhất 1 cấu trúc đảo ngữ phủ định/giới hạn và 3 cụm từ vựng Unit 1.",
                            ],
                            "introduction": "Ở bài khép lại Unit 1, bạn đóng vai trò cố vấn cấp cao: vừa phải thuyết phục ban giám đốc điều chỉnh một kế hoạch mạo hiểm bằng lời nói, vừa phải soạn thảo bản ghi nhớ chính thức để lưu hồ sơ quyết định mà không gây chia rẽ nội bộ.",
                            "grammar": [
                                {
                                    "title": "Khung Cấu trúc Executive Memo Chuẩn C1 (4 Phần Súc tích)",
                                    "formula": "1. Context & Shared Goal -> 2. Candid Risk Appraisal (voiced reservations + data) -> 3. Emphatic Guardrail (Negative/Restrictive Inversion) -> 4. Actionable Phased Recommendation",
                                    "usage": "Đảm bảo bản ghi nhớ lãnh đạo có tính thuyết phục, đi thẳng vào quyết định cần phê duyệt trong chưa đầy 1 trang.",
                                    "examples": [
                                        "Under no circumstances should customer migration proceed before rollback scripts are verified.",
                                        "Only after Phase 1 achieves 99.9% uptime will Phase 2 onboarding commence.",
                                    ],
                                    "common_mistakes": [
                                        "Nhồi nhét 4–5 câu đảo ngữ liên tiếp trong một đoạn ngắn khiến văn phong trở nên kịch tính giả tạo (chỉ dùng 1–2 câu ở đúng điểm chốt!).",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Phản biện lịch trình chuyển đổi hệ thống trong cuộc họp Ban điều hành",
                                "scenario": "Giám đốc Thương mại muốn cắt bớt giai đoạn chạy song song (parallel run) để kịp chiến dịch khuyến mãi lớn. Bạn có 90 giây để phản biện ngoại giao và đề xuất lộ trình thay thế.",
                                "sample_dialogue": [
                                    "VP of Sales: Cutting the two-week parallel run lets us deploy the new checkout engine right before the holiday flash sale.",
                                    "You: I completely appreciate the commercial urgency, and under normal circumstances I'd back an earlier cutover. To be candid, however, our engineering leads have serious reservations about bypassing parallel validation right before peak traffic. Rarely does a major billing migration succeed without uncovering edge-case settlement bugs. Rather than risking checkout outages during our biggest sale, let's keep legacy billing stable through the campaign and run the parallel cutover immediately afterward.",
                                ],
                                "useful_phrases": [
                                    "I completely appreciate the commercial urgency; to be candid, however, ...",
                                    "We have well-founded reservations about bypassing ...",
                                    "Rarely does a migration of this scale proceed without ...",
                                    "Only after ... has been verified should we ...",
                                ],
                                "pronunciation_focus": "Nhấn trọng âm rõ vào trợ động từ đảo ngữ ('RARE-ly DOES a migration...', 'UNDER NO CIR-cumstances SHOULD we...') kèm nhịp hạ giọng điềm tĩnh để tạo uy tín chuyên môn thay vì cảm giác gay gắt.",
                            },
                            "writing": {
                                "prompt": "Viết một Bản ghi nhớ điều hành (Executive Memo, 180–220 từ) gửi Ban Giám đốc kiến nghị điều chỉnh lộ trình triển khai một dự án công nghệ hoặc chính sách nội bộ đang bị ép tiến độ quá gấp.",
                                "word_count_target": "180–220 từ",
                                "instructions": "Sử dụng thanh ghi trang trọng – ngoại giao C1. Bắt buộc lồng ghép tự nhiên: (1) ít nhất 1 câu đảo ngữ phủ định hoặc giới hạn (Seldom / Under no circumstances / Only after / Not only), (2) ít nhất 3 từ/cụm từ Unit 1 (candid, reservations, unequivocally, walk a fine line, tactful), và (3) một giải pháp phân kỳ khả thi.",
                                "sample_answer": (
                                    "MEMORANDUM — Subject: Phased Rollout Recommendation for Enterprise CRM Migration\n\n"
                                    "While the project team shares leadership's commitment to modernizing client workflows this quarter, a candid review of Friday's stress test indicates that an immediate company-wide cutover carries disproportionate operational risk. "
                                    "Several regional directors have voiced well-founded reservations regarding data synchronization between legacy invoicing and the new portal.\n\n"
                                    "Seldom does an enterprise migration of twelve thousand active accounts succeed without a controlled parallel phase. "
                                    "To walk a fine line between maintaining commercial momentum and safeguarding billing accuracy, we recommend a two-stage transition. "
                                    "Stage One will onboard two domestic divisions on April 15 alongside dedicated engineering support. "
                                    "Under no circumstances should international client accounts be migrated until automated reconciliation achieves 99.8% accuracy across ten consecutive business days.\n\n"
                                    "Only after these benchmarks are unequivocally met will Stage Two expand across all remaining regions on May 12, ensuring modernization proceeds without disrupting quarterly revenue. Furthermore, scheduling a joint retrospective on May 5 will allow finance, operations, and regional managers to reconcile lingering reconciliation discrepancies candidly before full cutover. Should any latency spike recur during the capped pilot, engineering will retain immediate rollback authority so customer billing integrity remains unequivocally protected."
                                ),
                                "rubric": [
                                    "Điểm mạnh chuẩn C1 về Thanh ghi & Ngữ dụng: Giữ giọng điệu khách quan, tôn trọng mục tiêu chung trước khi nêu rủi ro; cần cải thiện nếu dùng từ suồng sã ('super risky', 'bad idea') hoặc đổ lỗi cá nhân.",
                                    "Điểm mạnh về Cấu trúc Nhấn mạnh: Dùng đúng ngữ pháp 1–2 câu đảo ngữ ở vị trí chốt chặn rủi ro; cần cải thiện nếu đảo nhầm mệnh đề phụ trong 'Only after' hoặc lạm dụng đảo ngữ ở mọi câu.",
                                    "Điểm mạnh về Từ vựng & Lập luận: Dùng chính xác collocations ('voice well-founded reservations', 'walk a fine line between A and B', 'unequivocally met') kèm ngưỡng định lượng rõ ràng.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm định mật độ đảo ngữ và thanh ghi trong bài mẫu",
                                "steps": [
                                    "Xác định 3 câu đảo ngữ trong bài mẫu ('Seldom does...', 'Under no circumstances should...', 'Only after... will...') và nhận xét chức năng tu từ của từng câu.",
                                    "Đối chiếu cách bài mẫu định lượng hóa điều kiện ('99.8% accuracy across ten consecutive business days') thay vì viết mơ hồ 'until it works well'.",
                                ],
                                "worked_example": "Guardrail sentence: 'Under no circumstances should international accounts be migrated until...' -> sets an unambiguous governance boundary.",
                            },
                            "independent_practice": {
                                "title": "Soạn Memo của riêng bạn & Thuyết trình tóm tắt 90 giây",
                                "task": "Viết hoàn chỉnh Memo 180–220 từ cho bối cảnh công việc/học thuật của bạn, tự đánh giá điểm mạnh và điểm cần cải thiện theo 3 mục rubric, sau đó nói tóm tắt không nhìn giấy trong 90 giây.",
                                "self_check": [
                                    "Độ dài 180–220 từ, không dùng văn nói thân mật hoặc viết tắt ('don't', 'can't') trong văn bản Memo chính thức.",
                                    "Kiểm tra sự hòa hợp chủ – vị trong câu đảo ngữ ('Seldom does an enterprise migration...').",
                                ],
                            },
                            "summary": [
                                "Hoàn tất Unit 1: kết hợp hài hòa từ vựng sắc thái ngoại giao, đọc – nghe hàm ý và đảo ngữ nhấn mạnh đúng liều lượng.",
                                "Trong văn bản trang trọng C1, hạn chế viết tắt trợ động từ và luôn gắn bảo lưu (reservations) với lộ trình thay thế có tiêu chí đo lường.",
                            ],
                            "knowledge_connection": {
                                "previous": "Hội tụ đầy đủ kỹ năng từ Bài 1.1 đến Bài 1.4 thành sản phẩm giao tiếp điều hành thực tế.",
                                "next": "Hoàn thành Unit 1 Assessment trước khi sang Unit 2: Điều hướng trọng tâm thông tin bằng Câu chẻ (Clefting) & Lập trường ẩn ý.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U1.5] Câu nào đạt chuẩn thanh ghi Executive Memo bậc C1 nhất khi đề xuất hoãn lịch phát hành?",
                                [
                                    "While we share the urgency of Q2 targets, candid stress-test findings warrant a two-week parallel run before full deployment.",
                                    "Launching the billing portal next Monday is a completely reckless idea because our servers will definitely crash under load.",
                                    "With all due respect, anyone on the leadership committee who approved this launch schedule clearly knows nothing about software.",
                                    "Maybe we could sort of wait a couple of extra weeks if regional stakeholders don't really mind pushing the rollout back a bit.",
                                ],
                                "While we share the urgency of Q2 targets, candid stress-test findings warrant a two-week parallel run before full deployment.",
                                "Câu A cân bằng hoàn hảo giữa ghi nhận mục tiêu chung, đánh giá thẳng thắn dựa trên bằng chứng ('candid stress-test findings') và đề xuất cụ thể.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C1 U1.5] Điền trợ động từ đúng để hoàn chỉnh câu đảo ngữ giới hạn ở mệnh đề chính: 'Only after automated reconciliation achieves 99.8% accuracy ___ Stage Two expand globally.'",
                                ["will"],
                                "Mệnh đề phụ 'Only after ... achieves ...' ở hiện tại chỉ tương lai -> mệnh đề chính đảo trợ động từ 'will' lên trước chủ ngữ 'Stage Two'.",
                                hint="Trợ động từ tương lai (4 chữ cái)",
                            ),
                            _order(
                                "[C1 U1.5] Sắp xếp các cụm thành câu quy tắc an toàn chuẩn C1:",
                                ["Under no circumstances", "should", "unverified patches", "be deployed", "during peak hours."],
                                "'Under no circumstances + should + S + be + V3' tạo ranh giới quản trị dứt khoát và chuẩn xác.",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C1 Unit 1 Assessment] Chọn câu đảo ngữ hoàn toàn chính xác về ngữ pháp C1:",
                        [
                            "Hardly had the panel published its interim report when industry lobbyists requested an exemption.",
                            "Hardly the panel had published its interim report than industry lobbyists requested an exemption.",
                            "No sooner had the panel published its interim report when industry lobbyists requested an exemption.",
                            "Only when had the panel published its interim report did industry lobbyists request an exemption.",
                        ],
                        "Hardly had the panel published its interim report when industry lobbyists requested an exemption.",
                        "'Hardly + had + S + V3 + when + Clause' là cặp đảo ngữ chuẩn xác ('No sooner' phải đi với 'than'; 'Only when' không đảo ở mệnh đề phụ).",
                    ),
                    _fill(
                        "[C1 Unit 1 Assessment] Điền danh từ số nhiều chuẩn collocation C1: 'Several committee members voiced grave ___ about outsourcing clinical data storage.'",
                        ["reservations"],
                        "'voice/express grave reservations about...' = bày tỏ sự băn khoăn, dè dặt sâu sắc.",
                        hint="Danh từ số nhiều bắt đầu bằng 'reserv...'",
                    ),
                    _tf(
                        "[C1 Unit 1 Assessment] Đúng hay Sai: Thành ngữ 'take tentative encouragement at face value' có nghĩa là đọc thấu hàm ý từ chối ẩn phía sau lời khen xã giao.",
                        False,
                        "Sai — 'take something at face value' là tin/hiểu nguyên theo nghĩa đen bề mặt (ngược lại với 'read between the lines').",
                    ),
                    _order(
                        "[C1 Unit 1 Assessment] Sắp xếp các cụm từ thành câu đảo ngữ đúng chuẩn:",
                        ["Not until", "independent benchmarks", "were verified", "did the ministry", "authorize", "full funding."],
                        "Sau 'Not until + mệnh đề phụ (S+V không đảo)', phép đảo diễn ra ở mệnh đề chính: 'did the ministry authorize'.",
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 2: INFORMATION FOCUS, CLEFTING & IMPLICIT STANCE
            # -----------------------------------------------------------------
            {
                "title": "Unit 2: Information Focus, Clefting & Implicit Stance",
                "description": "Điều hướng sự chú ý của người đọc/nghe bằng từ vựng biểu đạt lập trường và hệ thống Câu chẻ nâng cao (It-cleft, Wh-cleft, All-cleft, Inferential cleft).",
                "lessons": [
                    {
                        "slug": "en-c1-u2-l1-stance-discourse-vocab",
                        "title": "Bài 2.1: Từ vựng Biểu đạt Lập trường, Điểm nhấn & Hệ quả Ngầm (Stance & Focus)",
                        "skill_focus": "vocabulary",
                        "objective": "Vận dụng chính xác 6 từ/cụm từ học thuật – chuyên môn C1 (catalyst, underscore, paramount, contentious, hinge on, by implication) để định vị trọng tâm lập luận.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Sử dụng tự nhiên 6 mục từ vựng định hướng lập trường C1: catalyst, underscore, paramount, contentious, hinge on, by implication.",
                                "Kết hợp đúng giới từ và cấu trúc tân ngữ theo sau ('hinge on whether...', 'of paramount importance', 'catalyst for reform').",
                            ],
                            "introduction": "Người sử dụng tiếng Anh ở mức C1 không rải thông tin dàn trải như nhau. Họ dùng các động từ và cụm từ định vị trọng tâm như 'underscore' (làm nổi bật), 'hinge on' (xoay quanh nút thắt quyết định) và 'by implication' (theo hệ quả ngầm hiểu) để dẫn dắt tư duy người nghe.",
                            "vocabulary": [
                                {
                                    "word": "catalyst",
                                    "reading": "/ˈkæt.əl.ɪst/",
                                    "pos": "noun",
                                    "meaning": "chất xúc tác, nhân tố châm ngòi thúc đẩy thay đổi nhanh chóng",
                                    "example": "What truly acted as a catalyst for grid modernization was the winter blackout.",
                                    "example_vi": "Điều thực sự đóng vai trò chất xúc tác cho việc hiện đại hóa lưới điện chính là đợt mất điện mùa đông.",
                                    "collocations": ["act/serve as a catalyst for", "primary catalyst"],
                                    "context": "Đi với giới từ 'for' ('a catalyst for change').",
                                    "common_mistake": "Dùng sai giới từ 'catalyst to change' -> ✓ 'catalyst for change'.",
                                },
                                {
                                    "word": "underscore",
                                    "reading": "/ˌʌn.dɚˈskɔːr/",
                                    "pos": "verb",
                                    "meaning": "nhấn mạnh, làm nổi bật tầm quan trọng thiết yếu của một thực tế",
                                    "example": "Recent supply disruptions underscore the vulnerability of single-source procurement.",
                                    "example_vi": "Những gián đoạn nguồn cung gần đây làm nổi bật sự mong manh của mô hình mua sắm từ một nguồn duy nhất.",
                                    "collocations": ["underscore the need for", "underscore the importance/urgency of"],
                                    "context": "Trang trọng và sắc bén hơn 'show' hay 'highlight' trong văn viết chính sách và học thuật.",
                                    "common_mistake": "Nhầm nghĩa với 'underestimate' (đánh giá thấp) — 'underscore' là gạch chân để NHẤN MẠNH!",
                                    "confusable_with": "underestimate (/ˌʌn.dɚˈes.tə.meɪt/ — đánh giá thấp)",
                                },
                                {
                                    "word": "paramount",
                                    "reading": "/ˈper.ə.maʊnt/",
                                    "pos": "adjective",
                                    "meaning": "tối quan trọng, đặt lên hàng đầu trên mọi yếu tố khác",
                                    "example": "Maintaining cryptographic integrity is of paramount importance in digital banking.",
                                    "example_vi": "Duy trì tính toàn vẹn mật mã có tầm quan trọng tối thượng trong ngân hàng số.",
                                    "collocations": ["of paramount importance", "paramount concern/priority"],
                                    "context": "Tính từ tuyệt đối: rất hay dùng trong cấu trúc 'be of paramount importance' hoặc 'Patient safety is paramount'.",
                                    "common_mistake": "Viết 'very paramount' hoặc 'more paramount' (tính từ tuyệt đối không đi với 'very/more').",
                                },
                                {
                                    "word": "hinge on / upon",
                                    "reading": "/hɪndʒ ɑːn/",
                                    "pos": "phrasal verb",
                                    "meaning": "phụ thuộc hoàn toàn vào (một điều kiện then chốt duy nhất)",
                                    "example": "The viability of the treaty hinges on whether independent inspectors gain timely access.",
                                    "example_vi": "Tính khả thi của hiệp ước phụ thuộc hoàn toàn vào việc các thanh sát viên độc lập có được tiếp cận kịp thời hay không.",
                                    "collocations": ["hinge on whether...", "everything hinges on..."],
                                    "context": "Hình ảnh bản lề cửa (hinge): cả cánh cửa xoay quanh một chốt quyết định.",
                                    "common_mistake": "Chia thiếu '-s' với chủ ngữ số ít trừu tượng ('The success of the plan hinge on...' -> 'hinges on').",
                                },
                                {
                                    "word": "contentious",
                                    "reading": "/kənˈten.ʃəs/",
                                    "pos": "adjective",
                                    "meaning": "gây tranh cãi gay gắt, khó đạt đồng thuận",
                                    "example": "Allocating water rights across upstream and downstream provinces remains deeply contentious.",
                                    "example_vi": "Việc phân bổ quyền khai thác nước giữa các tỉnh thượng nguồn và hạ nguồn vẫn gây tranh cãi gay gắt.",
                                    "collocations": ["a deeply contentious issue", "contentious clause", "bone of contention"],
                                    "context": "Thanh lịch và chuẩn học thuật hơn 'arguable' hay 'controversial' khi nói về điều khoản cụ thể.",
                                    "common_mistake": "Nhầm 'contentious' (gây tranh cãi) với 'conscientious' (/ˌkɑːn.ʃiˈen.ʃəs/ — tận tâm, chu đáo!).",
                                    "confusable_with": "conscientious (tận tâm, tỉ mỉ có lương tâm nghề nghiệp)",
                                },
                                {
                                    "word": "by implication",
                                    "reading": "/baɪ ˌɪm.plɪˈkeɪ.ʃən/",
                                    "pos": "idiomatic phrase",
                                    "meaning": "theo hệ quả ngầm hiểu (dù không phát biểu trực tiếp thành lời)",
                                    "example": "By omitting domestic subsidies from the agenda, the chair ruled out near-term tariff relief by implication.",
                                    "example_vi": "Bằng việc gạt trợ cấp nội địa khỏi chương trình nghị sự, chủ tọa đã ngầm loại trừ khả năng giảm thuế quan trong ngắn hạn.",
                                    "collocations": ["by implication", "far-reaching implications"],
                                    "context": "Công cụ tuyệt vời để phân tích điều văn bản KHÔNG nói ra trực tiếp.",
                                    "common_mistake": "Thêm mạo từ 'by the implication' -> cụm cố định không có mạo từ: 'by implication'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân biệt cặp từ dễ nhầm nghĩa ở bậc C1",
                                "steps": [
                                    "Phân biệt 'underscore' vs. 'underestimate': Điền từ đúng vào 'These failures ___ the urgency of independent audits.' -> 'underscore'.",
                                    "Phân biệt 'contentious' vs. 'conscientious': 'A ___ researcher verifies every citation before tackling a ___ policy debate.' -> conscientious / contentious.",
                                ],
                                "worked_example": "The entire agreement hinges on one contentious clause whose revision is of paramount importance.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn định vị trọng tâm vấn đề (3–4 câu)",
                                "task": "Viết 3–4 câu giới thiệu một thách thức chiến lược trong ngành của bạn, sử dụng 'underscore', 'hinge on' và 'of paramount importance'.",
                                "self_check": [
                                    "Không dùng 'very' trước 'paramount'.",
                                    "Dùng đúng 'catalyst for' nếu kết hợp thêm từ 'catalyst'.",
                                ],
                            },
                            "summary": [
                                "6 mục từ định vị lập trường C1: catalyst (for), underscore (nhấn mạnh, khác underestimate!), paramount (không đi với very), hinge on, contentious (khác conscientious), by implication.",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng khả năng điều tiết sắc thái từ Unit 1 sang đánh dấu trọng tâm thông tin học thuật.",
                                "next": "Kết hợp trực tiếp với ngữ pháp Câu chẻ (It-cleft, Wh-cleft, All-cleft) ở Bài 2.2 để tạo tiêu điểm cú pháp.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U2.1] Chọn động từ đúng (tránh nhầm với 'đánh giá thấp'): 'The hospital outage ___ the urgent need for redundant backup generators.'",
                                ["underscored", "underestimated", "undermined", "underwent"],
                                "underscored",
                                "'underscore' = nhấn mạnh, làm nổi bật sự cấp thiết (ngược hẳn với 'underestimate' = đánh giá thấp).",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C1 U2.1] Điền giới từ đúng sau 'hinges': 'Long-term adoption ___ on whether frontline teachers receive practical coaching.'",
                                ["on", "upon"],
                                "Phrasal verb chuẩn: 'hinge on / upon' = phụ thuộc then chốt vào.",
                                hint="Giới từ chỉ điểm tựa (2 chữ cái)",
                            ),
                            _mcq(
                                "[C1 U2.1] Chọn cặp tính từ đúng theo thứ tự cho câu: 'Thanks to our ___ archivist, even the most ___ territorial records were cataloged neutrally.'",
                                [
                                    "conscientious / contentious",
                                    "contentious / conscientious",
                                    "very paramount / candid",
                                    "tactical / unequivocal",
                                ],
                                "conscientious / contentious",
                                "'conscientious' = tận tâm, tỉ mỉ (chỉ người lưu trữ); 'contentious' = gây tranh cãi gay gắt (chỉ hồ sơ lãnh thổ).",
                                "vocabulary_practice",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-l01-cleft-sentences-emphasis",
                        "title": "Bài 2.2: Câu chẻ Nhấn mạnh Trọng tâm (It-cleft, Wh-cleft & All-cleft)",
                        "skill_focus": "grammar",
                        "objective": "Sử dụng linh hoạt cấu trúc 'It is/was ... that/who', 'What ... is/was' (kèm động từ nguyên mẫu), và 'All (that) ... is' để điều hướng tiêu điểm thông tin và bác bỏ ngộ nhận bậc C1.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Tách câu đơn/phức thành It-cleft ('It was X, rather than Y, that...') để đính chính nguyên nhân hoặc chủ thể.",
                                "Xây dựng Pseudo-cleft ('What + S + V + is/was...') kể cả khi nhấn mạnh một hành động ('What the board did was (to) defer...').",
                                "Sử dụng All-cleft và danh từ mở đầu ('The reason why...', 'The last thing we need is...') mà không lặp đại từ thừa.",
                            ],
                            "introduction": "Trong giao tiếp C1, Câu chẻ (Clefting) không phải là trò trang trí câu cho dài hơn, mà là công cụ quản trị thông tin (information packaging): nó đóng khung thông tin đã biết làm nền để chiếu thẳng luồng sáng vào phần thông tin mới hoặc phần đính chính một hiểu lầm trước đó.",
                            "vocabulary": [
                                {
                                    "word": "bottleneck",
                                    "reading": "/ˈbɑː.təl.nek/",
                                    "pos": "noun",
                                    "meaning": "nút thắt cổ chai làm nghẽn toàn bộ tiến độ hệ thống",
                                    "example": "It was legacy customs clearance, rather than port capacity, that created the bottleneck.",
                                    "example_vi": "Chính thủ tục thông quan cũ kỹ, chứ không phải công suất cảng, mới là thứ tạo ra nút thắt cổ chai.",
                                    "collocations": ["eliminate a bottleneck", "systemic bottleneck"],
                                    "context": "Thường đứng ở vị trí tiêu điểm (focus) của câu chẻ để chỉ rõ nguyên nhân gốc.",
                                    "common_mistake": "Nhầm nguyên nhân bề mặt với 'systemic bottleneck'.",
                                },
                                {
                                    "word": "misconception",
                                    "reading": "/ˌmɪs.kənˈsep.ʃən/",
                                    "pos": "noun",
                                    "meaning": "quan niệm sai lầm phổ biến do thiếu hiểu biết đầy đủ",
                                    "example": "A common misconception is that encryption alone prevents credential theft.",
                                    "example_vi": "Một ngộ nhận phổ biến là chỉ riêng mã hóa đã ngăn được việc đánh cắp thông tin đăng nhập.",
                                    "collocations": ["dispel a misconception", "widespread misconception"],
                                    "context": "Câu chẻ 'It is not X, but Y, that...' là cấu trúc số 1 để 'dispel a misconception'.",
                                    "common_mistake": "Dùng giới từ 'misconception of' thay vì 'misconception about + topic' hoặc 'misconception that + clause'.",
                                },
                            ],
                            "grammar": [
                                {
                                    "title": "1. It-clefts (Đính chính & Tương phản: It is/was [Focus] that/who...)",
                                    "formula": "It + is/was + [Focused Noun / Prep Phrase / Adverbial Clause] + that (hoặc who cho người) + remaining clause",
                                    "usage": "Đặc biệt hiệu quả khi đi kèm cụm đối lập 'rather than / not Y' để bác bỏ giả định sai của người nghe. Động từ 'be' ở đầu câu luôn chia số ít ('It is/was'), nhưng động từ sau 'who/that' hòa hợp với danh từ được nhấn mạnh!",
                                    "examples": [
                                        "It was fragmented communication, rather than budget cuts, that stalled the product launch.",
                                        "It is only when incentives align across departments that cross-functional teams thrive.",
                                        "It is frontline nurses who bear the brunt of administrative duplication.",
                                    ],
                                    "common_mistakes": [
                                        "Sai dùng 'where/when' bừa bãi trong It-cleft trang trọng: 'It was in 2022 when...' -> ✓ Chuẩn học thuật C1 ưu tiên 'that': 'It was in 2022 that the treaty took effect.'",
                                    ],
                                },
                                {
                                    "title": "2. Wh-clefts (Pseudo-clefts) & All-clefts (Đặt nền kỳ vọng -> Chốt trọng tâm)",
                                    "formula": "What + S + V + is/was + [Noun phrase / that-clause]  |  What + S + do/did + is/was + (to) V-bare  |  All (that) + S + V + is/was + (to) V-bare",
                                    "usage": "Tạo nhịp chờ (suspense) trong thuyết trình và mở đoạn lập luận. Khi mệnh đề 'What' có động từ 'do/did/does', phần sau 'is/was' dùng động từ nguyên mẫu có hoặc không có 'to'.",
                                    "examples": [
                                        "What the audit revealed was a systemic billing gap across three subsidiaries.",
                                        "What the regulator did next was (to) suspend automated trading for forty-eight hours.",
                                        "All the researchers are asking for is transparent access to anonymized trial logs.",
                                    ],
                                    "common_mistakes": [
                                        "Lỗi lặp đại từ thừa: Sai 'What the audit revealed it was a gap.' -> ✓ 'What the audit revealed was a gap.'",
                                        "Đảo ngữ nhầm như câu hỏi: Sai 'What did the audit reveal was...' -> ✓ 'What the audit revealed was...'",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Đính chính ngộ nhận bằng It-cleft & Mở đoạn bằng Wh-cleft",
                                "steps": [
                                    "Dùng It-cleft đính chính: Ngộ nhận = thiếu vốn làm dự án thất bại; Sự thật = thiếu kiểm chứng nhu cầu khách hàng. -> 'It was insufficient customer validation, rather than a lack of capital, that derailed the venture.'",
                                    "Dùng Wh-cleft nhấn mạnh hành động: 'The central bank tightened liquidity requirements.' -> 'What the central bank did was tighten liquidity requirements.'",
                                ],
                                "worked_example": "What truly distinguishes C1 prose is deliberate control over information focus.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu chẻ điều hướng lập luận thuyết trình",
                                "task": "Viết 3 câu cho bài mở đầu thuyết trình chuyên môn: (1) It-cleft có 'rather than', (2) Wh-cleft nhấn mạnh hành động với 'did was', (3) All-cleft thu hẹp yêu cầu cốt lõi.",
                                "self_check": [
                                    "Tuyệt đối không chèn đại từ 'it' trước 'is/was' trong câu Wh-cleft.",
                                    "Kiểm tra sự hòa hợp chủ – vị sau 'who/that' trong It-cleft.",
                                ],
                            },
                            "summary": [
                                "It-cleft ('It is/was X, rather than Y, that...') dùng để chiếu sáng điểm đính chính hoặc tương phản.",
                                "Wh-cleft ('What S + V + is/was...') và All-cleft ('All S + V + is/was...') tạo nhịp mở đầu sắc nét, không lặp đại từ 'it' và dùng '(to) V-bare' sau 'do/did + be'.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp với từ vựng lập trường (catalyst, underscore, hinge on) ở Bài 2.1.",
                                "next": "Quan sát cách tác giả báo chí học thuật phối hợp Câu chẻ và Đảo ngữ để dẫn dắt mạch đọc ở Bài 2.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U2.2] Chọn câu chẻ (Wh-cleft) đúng ngữ pháp và tự nhiên nhất ở trình độ C1:",
                                [
                                    "What the external audit revealed was a systemic billing discrepancy.",
                                    "What the external audit revealed it was a systemic billing discrepancy.",
                                    "What did the external audit reveal was a systemic billing discrepancy.",
                                    "That the external audit revealed was a systemic billing discrepancy.",
                                ],
                                "What the external audit revealed was a systemic billing discrepancy.",
                                "Mệnh đề danh ngữ 'What the external audit revealed' trực tiếp làm chủ ngữ cho 'was', không đảo trợ động từ và không lặp 'it'.",
                                "grammar_practice",
                            ),
                            _order(
                                "[C1 U2.2] Sắp xếp các từ/cụm từ thành câu chẻ It-cleft đính chính nguyên nhân:",
                                ["It was", "opaque governance,", "rather than", "market volatility,", "that triggered", "the crisis."],
                                "Cấu trúc It-cleft tương phản: 'It was X, rather than Y, that + V'.",
                            ),
                            _fill(
                                "[C1 U2.2] Điền đại từ mở đầu câu chẻ Wh-cleft: '___ truly distinguishes this policy proposal is its built-in accountability mechanism.'",
                                ["What", "what"],
                                "Dùng 'What' (= The thing that) mở đầu mệnh đề danh ngữ làm chủ ngữ của câu chẻ Wh-cleft.",
                                hint="Từ hỏi 4 chữ cái đóng vai trò đại từ quan hệ gộp",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u2-l3-implicit-stance-longform-reading",
                        "title": "Bài 2.3: Đọc sâu Lập trường Ẩn & Cấu trúc Nhấn mạnh — Rethinking Productivity Metrics",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài tiểu luận phê bình quản trị bậc C1 (~270 từ), bóc tách cách tác giả dùng Câu chẻ để lật ngược giả định phổ biến và suy luận hệ quả ngầm (by implication).",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Nhận diện kỹ thuật rhetorical reframing (lật ngược khung nhìn) bằng cặp 'common misconception -> It is not X, but Y, that...'.",
                                "Suy luận chính xác điều tác giả ngầm phê phán về phần mềm giám sát thao tác bàn phím nơi công sở.",
                            ],
                            "introduction": "Các bài viết phân tích xuất sắc ở bậc C1 thường bắt đầu từ một niềm tin quen thuộc của số đông, sau đó dùng Câu chẻ để xoay trục nhận thức sang nguyên nhân hệ thống sâu hơn. Hãy theo dõi cách tác giả định nghĩa lại khái niệm 'năng suất lao động tri thức'.",
                            "reading": {
                                "title": "The Illusion of Visible Busyness in Knowledge Work",
                                "passage": (
                                    "A widespread misconception among anxious managers is that productivity in hybrid organizations hinges on visible digital activity—instant chat replies, packed calendars, and continuous keystroke logs. "
                                    "Yet empirical studies of software engineering and legal research teams underscore a striking paradox: the departments generating the highest volume of real-time messages often deliver the fewest high-impact breakthroughs.\n\n"
                                    "It is cognitive fragmentation, rather than employee apathy, that erodes complex problem-solving. "
                                    "Every unscheduled ping forces specialists to abandon deep mental models and reassemble context minutes later—a hidden switching tax that compounds across an eight-hour day. "
                                    "What surveillance-heavy dashboards actually measure, by implication, is performative responsiveness: workers swiftly learn to prioritize rapid, superficial tasks that register neatly on activity charts while deferring thorny architectural work.\n\n"
                                    "Reversing this dynamic requires rethinking managerial trust. What high-performing teams need most is neither intrusive monitoring nor unstructured laissez-faire autonomy, but protected blocks of uninterrupted focus paired with transparent outcome reviews. "
                                    "When evaluation shifts from hours logged online to the rigor and durability of deliverables, superficial busyness loses its currency."
                                ),
                                "translation": (
                                    "Một ngộ nhận phổ biến ở những nhà quản lý hay lo âu là năng suất trong các tổ chức làm việc kết hợp phụ thuộc hoàn toàn vào hoạt động số nhìn thấy được—phản hồi tin nhắn tức thì, lịch họp dày đặc và nhật ký gõ phím liên tục. "
                                    "Thế nhưng các nghiên cứu thực nghiệm trên các nhóm kỹ thuật phần mềm và nghiên cứu pháp lý lại làm nổi bật một nghịch lý đáng chú ý: những bộ phận tạo ra lượng tin nhắn thời gian thực lớn nhất thường mang lại ít đột phá có tầm ảnh hưởng cao nhất.\n\n"
                                    "Chính sự phân mảnh nhận thức, chứ không phải thái độ thờ ơ của nhân viên, mới là thứ bào mòn năng lực giải quyết vấn đề phức tạp. "
                                    "Mỗi thông báo bất chợt buộc các chuyên gia phải rời bỏ mô hình tư duy sâu và ghép nối lại ngữ cảnh vài phút sau đó—một thứ 'thuế chuyển đổi' vô hình tích tụ suốt ngày làm việc tám tiếng. "
                                    "Theo hệ quả ngầm hiểu, thứ mà các bảng điều khiển giám sát dày đặc thực sự đo lường chỉ là sự phản hồi mang tính trình diễn: người lao động nhanh chóng học cách ưu tiên các đầu việc bề nổi, chớp nhoáng để hiển thị đẹp trên biểu đồ hoạt động trong khi trì hoãn những công việc kiến trúc hóc búa.\n\n"
                                    "Đảo ngược động lực này đòi hỏi phải tư duy lại về niềm tin quản trị. Điều các đội ngũ hiệu suất cao cần nhất không phải sự giám sát xâm phạm mà cũng chẳng phải quyền tự chủ buông lỏng vô tổ chức, mà là những khung giờ tập trung không bị ngắt quãng được bảo vệ cùng các buổi nghiệm thu đầu ra minh bạch. "
                                    "Khi việc đánh giá chuyển từ số giờ trực tuyến sang độ chặt chẽ và bền vững của sản phẩm bàn giao, sự bận rộn bề nổi sẽ mất đi giá trị của nó."
                                ),
                                "strategy_tips": [
                                    "Gạch chân 3 câu chẻ trụ cột định hình toàn bài: (1) 'It is cognitive fragmentation, rather than employee apathy, that erodes...', (2) 'What surveillance-heavy dashboards actually measure... is performative responsiveness', (3) 'What high-performing teams need most is neither... nor..., but...'.",
                                    "Chú ý cụm 'loses its currency' ở câu kết — 'currency' ở đây mang nghĩa bóng C1 là 'giá trị được ưa chuộng/sức nặng trao đổi', không phải tiền tệ!",
                                ],
                                "key_vocabulary": [
                                    {"word": "cognitive fragmentation", "meaning": "sự phân mảnh nhận thức do bị ngắt quãng liên tục"},
                                    {"word": "performative responsiveness", "meaning": "sự phản hồi mang tính trình diễn bề nổi để đối phó chỉ số"},
                                    {"word": "laissez-faire autonomy", "meaning": "quyền tự chủ buông lỏng, thiếu định hướng"},
                                    {"word": "lose its currency", "meaning": "mất đi giá trị / không còn được coi trọng"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Bóc tách mạch lập luận 3 bước bằng Câu chẻ",
                                "steps": [
                                    "Chỉ ra cách đoạn 2 dùng It-cleft để bác bỏ giả thuyết 'nhân viên lười biếng/thờ ơ' (employee apathy).",
                                    "Giải thích cụm 'performative responsiveness' dẫn đến hành vi sai lệch cụ thể nào ở người lao động.",
                                ],
                                "worked_example": "Dashboards reward visible pings -> workers optimize for superficial tasks ('performative responsiveness') at the expense of deep architectural problem-solving.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn lật ngược một ngộ nhận trong học tập ngoại ngữ (80–100 từ)",
                                "task": "Áp dụng mô hình của bài đọc để bác bỏ một ngộ nhận học ngôn ngữ (ví dụ: học thuộc danh sách từ rời rạc = giỏi giao tiếp), dùng 1 câu 'It is X, rather than Y, that...' và 1 câu 'What learners actually need is...'.",
                                "self_check": [
                                    "Nêu rõ cơ chế nhân quả vì sao ngộ nhận đó thất bại.",
                                    "Đề xuất giải pháp cân bằng ('neither A nor B, but C').",
                                ],
                            },
                            "summary": [
                                "Sự kết hợp giữa It-cleft (bác bỏ nguyên nhân giả) và Wh-cleft (chốt bản chất & giải pháp) tạo nên khung lập luận sắc bén bậc C1.",
                                "Từ vựng đa nghĩa bậc C1: 'currency' = sự lưu hành/giá trị được coi trọng; 'switching tax' = chi phí ẩn khi chuyển ngữ cảnh tư duy.",
                            ],
                            "knowledge_connection": {
                                "previous": "Thấy rõ sức mạnh thực chiến của Câu chẻ (Bài 2.2) và từ vựng lập trường (Bài 2.1) trong tiểu luận chuyên sâu.",
                                "next": "Luyện nghe tọa đàm chính sách sử dụng Clefting để đính chính số liệu trực tiếp ở Bài 2.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U2.3] Theo tác giả, hệ quả ngoài ý muốn (by implication) của các bảng điều khiển giám sát hoạt động dày đặc là gì?",
                                [
                                    "Nhân viên ưu tiên các việc vặt phản hồi nhanh để đẹp chỉ số và trì hoãn các bài toán chuyên sâu khó khăn.",
                                    "Nhân viên hoàn toàn ngừng sử dụng công cụ nhắn tin nội bộ.",
                                    "Các nhóm pháp lý và phần mềm tạo ra nhiều đột phá kiến trúc hơn nhờ áp lực giám sát.",
                                    "Nhà quản lý không còn cần tổ chức bất kỳ buổi đánh giá kết quả đầu ra nào.",
                                ],
                                "Nhân viên ưu tiên các việc vặt phản hồi nhanh để đẹp chỉ số và trì hoãn các bài toán chuyên sâu khó khăn.",
                                "Đoạn 2 phân tích rõ 'performative responsiveness': ưu tiên việc nhanh, nông để hiện lên biểu đồ trong khi trì hoãn 'thorny architectural work'.",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C1 U2.3] Cụm 'loses its currency' ở câu cuối cùng mang nghĩa nào phù hợp nhất trong ngữ cảnh bài đọc?",
                                [
                                    "Mất đi giá trị và không còn được coi là thước đo được ưa chuộng.",
                                    "Gây ra biến động tỷ giá ngoại tệ cho doanh nghiệp.",
                                    "Khiến nhân viên bị cắt giảm lương thưởng bằng tiền mặt.",
                                    "Trở thành tiêu chuẩn bắt buộc duy nhất trong hợp đồng lao động.",
                                ],
                                "Mất đi giá trị và không còn được coi là thước đo được ưa chuộng.",
                                "Nghĩa bóng học thuật của 'currency' là mức độ được công nhận/coi trọng xã hội (social/institutional value).",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C1 U2.3] Đúng hay Sai: Giải pháp tác giả ủng hộ ở đoạn 3 là trao quyền tự chủ buông lỏng hoàn toàn (unstructured laissez-faire autonomy) không cần rà soát kết quả.",
                                False,
                                "Sai — tác giả bác bỏ cả hai thái cực ('neither intrusive monitoring nor unstructured laissez-faire autonomy') để chọn khung giờ tập trung kết hợp nghiệm thu đầu ra minh bạch.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u2-l4-panel-reframing-listening",
                        "title": "Bài 2.4: Luyện nghe Tọa đàm Chuyên gia — Reframing Urban Housing Shortages",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu cuộc thảo luận chuyên gia C1, nhận diện cách diễn giả dùng Câu chẻ để định khung lại nguyên nhân gốc rễ (reframing) và phân biệt quan điểm đồng thuận một phần.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Nhận diện tín hiệu định khung lại vấn đề trong tranh luận nói: 'What tends to get overlooked is...', 'It isn't a shortage of land per se that..., it's...'.",
                                "Theo dõi mạch phản hồi qua lại giữa nhà kinh tế đô thị và đại diện chính quyền địa phương.",
                            ],
                            "introduction": "Trong các buổi tọa đàm chuyên môn cấp C1, diễn giả giỏi không tranh cãi trên mặt bằng giả định yếu của người hỏi; họ dùng Câu chẻ để xoay câu hỏi sang biến số quyết định hơn ('What tends to get overlooked in that framing is...').",
                            "listening": _c1_listening(
                                scenario="Tọa đàm phát thanh về khủng hoảng giá nhà đô thị giữa nhà kinh tế học đô thị Dr. Lin và Ủy viên Quy hoạch Thành phố Thomas.",
                                transcript=(
                                    "Host: Dr. Lin, critics often argue that our city simply ran out of buildable land. Does geography explain why rents jumped thirty percent in four years?\n"
                                    "Dr. Lin: Geography plays a role along the harbour, certainly. Yet it isn't physical land scarcity per se that has choked supply—it's fragmented single-storey zoning around our transit stations. What our spatial audit underscored is that over sixty percent of plots within a ten-minute walk of metro lines legally prohibit mid-rise apartments.\n"
                                    "Thomas: I'd agree that transit-corridor zoning is overdue for reform, Dr. Lin. Where I part company with purely deregulation-driven models, however, is on infrastructure capacity. All upzoning achieves without parallel investment in water mains, schools, and commuter rail frequency is neighborhood gridlock—which, by implication, fuels resident backlash against future housing.\n"
                                    "Dr. Lin: And on that point we're actually aligned. What makes transit-oriented density politically durable is pairing automatic mid-rise approvals directly with dedicated infrastructure levies, so residents witness better amenities alongside new homes."
                                ),
                                transcript_vi=(
                                    "Người dẫn: Thưa Tiến sĩ Lin, giới phê bình thường cho rằng thành phố của chúng ta đơn giản là đã cạn quỹ đất xây dựng. Yếu tố địa lý có giải thích được việc giá thuê nhà tăng vọt 30% trong bốn năm qua không?\n"
                                    "Tiến sĩ Lin: Yếu tố địa lý chắc chắn có tác động dọc khu vực cảng. Tuy nhiên, tự thân sự khan hiếm đất tự nhiên không phải là thứ bóp nghẹt nguồn cung—mà chính là quy hoạch phân khu thấp tầng manh mún quanh các nhà ga giao thông công cộng. Điều mà cuộc kiểm toán không gian của chúng tôi làm nổi bật là hơn 60% lô đất trong bán kính mười phút đi bộ từ tuyến metro hiện cấm xây chung cư tầm trung về mặt pháp lý.\n"
                                    "Thomas: Tôi đồng ý rằng quy hoạch dọc hành lang giao thông đã quá hạn cần cải cách, thưa Tiến sĩ Lin. Tuy nhiên, điểm tôi không đồng tình với các mô hình chỉ thuần túy nới lỏng quy định nằm ở năng lực hạ tầng. Tất cả những gì việc nâng tầng cao tạo ra nếu thiếu đầu tư song song vào đường ống nước, trường học và tần suất tàu điện chỉ là cảnh ùn tắc khu dân cư—điều mà theo hệ quả ngầm sẽ thổi bùng phản ứng chống đối của cư dân với các dự án nhà ở tương lai.\n"
                                    "Tiến sĩ Lin: Và ở điểm đó thực ra chúng ta hoàn toàn đồng thuận. Điều khiến mô hình nén đô thị quanh giao thông công cộng bền vững về mặt chính trị chính là gắn việc phê duyệt chung cư tầm trung trực tiếp với phí phát triển hạ tầng chuyên biệt, để cư dân thấy tiện ích tốt lên song hành cùng nhà mới."
                                ),
                                key_expressions=[
                                    "it isn't X per se that..., it's Y (cấu trúc It-cleft bác bỏ nguyên nhân bề mặt để chỉ nguyên nhân thể chế)",
                                    "Where I part company with [model] is on... (cách nêu điểm bất đồng học thuật rất thanh lịch bậc C1)",
                                    "All [action] achieves without [condition] is... (All-cleft cảnh báo hệ quả phiến diện)",
                                    "politically durable (bền vững, nhận được sự ủng hộ lâu dài về mặt chính sách)",
                                ],
                                listening_strategy="Lắng nghe các cụm Câu chẻ mở đầu mệnh đề ('it isn't...', 'What our spatial audit underscored is...', 'Where I part company...', 'All upzoning achieves...'). Mỗi câu chẻ đánh dấu đúng một luận điểm cốt lõi.",
                            ),
                            "guided_practice": {
                                "title": "Tách điểm đồng thuận và điểm phân kỳ giữa hai diễn giả",
                                "steps": [
                                    "Xác định con số thực nghiệm Dr. Lin đưa ra để bác bỏ giả thuyết 'hết sạch đất xây dựng'.",
                                    "Giải thích cụm 'Where I part company with...' của Thomas: ông bổ sung điều kiện tiên quyết nào để tránh 'resident backlash'?",
                                ],
                                "worked_example": "Dr. Lin blames restrictive metro-area zoning (60% of plots prohibit mid-rise); Thomas accepts zoning reform but insists on parallel infrastructure investment.",
                            },
                            "independent_practice": {
                                "title": "Thực hành nói định khung lại câu hỏi trong 60 giây",
                                "task": "Ghi âm câu trả lời 60 giây cho câu hỏi: 'Is lack of student motivation the main reason online courses have low completion rates?' — dùng 'It isn't X per se that..., it's...' và 'What makes ... durable is...'.",
                                "self_check": [
                                    "Dùng đúng trạng từ Latin học thuật 'per se' (/ˌpɝː ˈseɪ/ = tự thân nó).",
                                    "Không lặp đại từ thừa trong câu Wh-cleft.",
                                ],
                            },
                            "summary": [
                                "Cấu trúc 'It isn't X per se that..., it's Y' và 'Where I part company with X is on Y' là hai công cụ tranh luận học thuật đẳng cấp C1.",
                                "All-cleft ('All X achieves without Y is Z') giúp cảnh báo sắc bén về giải pháp một chiều.",
                            ],
                            "knowledge_connection": {
                                "previous": "Nghe trực tiếp các mẫu Clefting từ Bài 2.2 vận hành sống động trong tranh luận chính sách.",
                                "next": "Vận dụng kỹ thuật Reframing & Clefting vào bài Thuyết trình và Bình luận Chính sách ở Bài 2.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U2.4] Theo Tiến sĩ Lin, nguyên nhân cốt lõi hạn chế nguồn cung nhà ở đô thị là gì?",
                                [
                                    "Quy định phân khu cấm xây chung cư tầm trung trên hơn 60% lô đất quanh các trạm metro.",
                                    "Thành phố hoàn toàn không còn quỹ đất trống nào gần các tuyến giao thông.",
                                    "Người dân từ chối sử dụng hệ thống tàu điện ngầm của thành phố.",
                                    "Chi phí xây dựng đường ống nước cao gấp ba lần chi phí xây trường học.",
                                ],
                                "Quy định phân khu cấm xây chung cư tầm trung trên hơn 60% lô đất quanh các trạm metro.",
                                "Dr. Lin dùng It-cleft và Wh-cleft khẳng định rõ: 'it's fragmented single-storey zoning... over sixty percent of plots within a ten-minute walk of metro lines legally prohibit mid-rise apartments.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C1 U2.4] Khi Thomas nói 'Where I part company with purely deregulation-driven models, however, is on infrastructure capacity', ông đang thể hiện thái độ gì?",
                                [
                                    "Đồng tình một phần với cải cách quy hoạch nhưng tách biệt quan điểm ở chỗ bắt buộc phải đầu tư hạ tầng đi kèm.",
                                    "Bác bỏ hoàn toàn độ tin cậy của toàn bộ số liệu kiểm toán quy hoạch không gian mà Tiến sĩ Lin vừa trình bày.",
                                    "Tuyên bố rút khỏi ủy ban quy hoạch đô thị vì không đồng tình với phương án cấp phép mật độ cao của thành phố.",
                                    "Ủng hộ việc miễn trừ toàn bộ nghĩa vụ đóng góp phí hạ tầng cho các chủ đầu tư bất động sản dọc tuyến tàu.",
                                ],
                                "Đồng tình một phần với cải cách quy hoạch nhưng tách biệt quan điểm ở chỗ bắt buộc phải đầu tư hạ tầng đi kèm.",
                                "'Where I part company with X is on Y' = điểm tôi không còn đi chung quan điểm với X chính là ở vấn đề Y.",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C1 U2.4] Đúng hay Sai: Cuối cuộc trao đổi, Tiến sĩ Lin đồng thuận rằng việc phê duyệt chung cư tầm trung nên đi đôi với nguồn thu phí đầu tư hạ tầng chuyên biệt.",
                                True,
                                "Đúng — Dr. Lin kết luận 'on that point we're actually aligned' và ủng hộ gắn phê duyệt nhà tầm trung với 'dedicated infrastructure levies'.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u2-l5-reframing-commentary-production",
                        "title": "Bài 2.5: Thực hành Nói & Viết C1 — Lật ngược Giả định & Viết Bài Bình luận Định khung lại Vấn đề",
                        "skill_focus": "speaking",
                        "objective": "Trình bày bài nói mở đầu định khung lại vấn đề (Reframing Pitch 90 giây) và viết bài bình luận phân tích (Analytical Commentary 200–240 từ) vận dụng thành thạo hệ thống Câu chẻ và từ vựng lập trường C1.",
                        "estimated_minutes": 28,
                        "content": {
                            "learning_objectives": [
                                "Mở đầu bài phát biểu chuyên môn bằng kỹ thuật Misconception -> Cleft Pivot -> Balanced Solution.",
                                "Viết đoạn bình luận 200–240 từ đạt độ mạch lạc cao, phối hợp tự nhiên It-cleft, Wh-cleft/All-cleft và từ vựng định vị trọng tâm.",
                            ],
                            "introduction": "Bài thực hành cuối Unit 2 giúp bạn biến kỹ thuật Câu chẻ thành phản xạ diễn đạt tự nhiên: thay vì liệt kê ý đều đều, bạn biết cách thu hút trọn sự chú ý của hội đồng hoặc độc giả ngay từ ba câu đầu tiên.",
                            "grammar": [
                                {
                                    "title": "Công thức 3 Bước 'Reframing Opening' trong Thuyết trình & Tiểu luận C1",
                                    "formula": "Step 1 (Surface Myth): A common misconception is that... -> Step 2 (It-cleft Pivot): Yet it is X, rather than Y, that... -> Step 3 (Wh-cleft Thesis): What sustainable reform hinges on is...",
                                    "usage": "Thiết lập uy tín trí tuệ ngay đoạn mở bài, giúp người nghe thấy rõ chiều sâu phân tích vượt khỏi cách nhìn bề mặt.",
                                    "examples": [
                                        "A widespread assumption is that talent attrition stems solely from salary gaps. Yet it is stagnant career progression, rather than base pay alone, that drives senior specialists away. What retention truly hinges on is transparent technical leadership tracks.",
                                    ],
                                    "common_mistakes": [
                                        "Dùng 3 câu Wh-cleft liên tiếp cùng mẫu 'What... is...' gây đơn điệu nhịp điệu (nên phối hợp 1 It-cleft + 1 Wh-cleft).",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Bài nói 90 giây định khung lại nguyên nhân nhân sự giỏi nghỉ việc (Talent Attrition)",
                                "scenario": "Trong buổi họp chiến lược nhân sự, nhiều quản lý cho rằng nhân viên rời đi chỉ vì đối thủ trả lương cao hơn 10%. Hãy định khung lại cuộc thảo luận dựa trên khảo sát nghỉ việc (exit interviews).",
                                "sample_dialogue": [
                                    "HR Director: Exit surveys are in, and before we assume we simply need across-the-board pay hikes, let's look closer at the data.",
                                    "You: Exactly. While competitive compensation remains essential, it isn't base salary per se that prompted our senior engineers to leave—it's chronic scope creep and unclear decision rights. What eighteen months of exit interviews underscore is that top performers tolerated demanding sprints when priorities stayed coherent. All a ten-percent counteroffer achieves without fixing cross-team bottlenecks is a six-month delay before the same frustration resurfaces. What retention hinges on this year is pairing targeted market adjustments with protected engineering ownership.",
                                ],
                                "useful_phrases": [
                                    "It isn't [surface factor] per se that..., it's [structural cause].",
                                    "What our data underscore is that...",
                                    "All [short-term fix] achieves without [structural change] is...",
                                    "Where our strategy must shift is toward...",
                                ],
                                "pronunciation_focus": "Đặt trọng âm tương phản (contrastive stress) rõ rệt lên hai vế của It-cleft: 'it isn't BASE SAL-ary per se... it's CHRO-nic SCOPE CREEP' để người nghe bắt ngay trục xoay lập luận.",
                            },
                            "writing": {
                                "prompt": "Viết một Bài bình luận phân tích (Analytical Commentary, 200–240 từ) định khung lại một vấn đề đang bị hiểu phiến diện trong giáo dục, công nghệ hoặc quản trị đô thị.",
                                "word_count_target": "200–240 từ",
                                "instructions": "Triển khai 3 đoạn súc tích (Mở bài nêu ngộ nhận + xoay trục bằng It-cleft; Thân bài phân tích cơ chế + hệ quả ngầm; Kết bài chốt giải pháp bằng Wh-cleft). Sử dụng ít nhất 3 từ vựng Unit 2 (underscore, hinge on, paramount, catalyst, contentious, by implication).",
                                "sample_answer": (
                                    "Public debate over declining reading endurance among university students frequently blames smartphones as an irresistible distraction. "
                                    "Convenient though that explanation sounds, it is curriculum fragmentation, rather than screen time per se, that has reshaped how undergraduates engage with complex ideas.\n\n"
                                    "Over the past decade, reading lists in many foundational courses have quietly shifted from whole monographs to isolated five-page excerpts tailored to weekly quizzes. "
                                    "Recent faculty surveys underscore an unintended consequence: when assessments reward rapid extraction of bulleted facts, deep interpretive patience loses its academic incentive. "
                                    "By implication, students who skim are not displaying intellectual apathy; they are adapting rationally to an assessment architecture that rarely requires sustained synthesis. "
                                    "All banning laptops in lecture halls achieves without redesigning coursework is temporary compliance.\n\n"
                                    "Restoring analytical stamina is of paramount importance for graduate research and civic judgment alike. "
                                    "What meaningful reform hinges on is assigning fewer, richer primary texts while grading students on how persuasively they trace an author's argument across an entire work. What employers and universities genuinely prize is not superficial recall of isolated quotations, but the intellectual stamina required to interrogate evidence, weigh competing interpretations, and sustain a coherent line of reasoning under scrutiny. Only by redesigning assessment around deep sustained reading can schools restore genuine analytical rigor."
                                ),
                                "rubric": [
                                    "Điểm mạnh về Tư duy & Định khung (C1): Vượt qua cách giải thích bề nổi để chỉ ra cơ chế hệ thống thuyết phục; cần cải thiện nếu chỉ liệt kê ưu/nhược điểm kiểu B1–B2 mà không có trục xoay lập luận.",
                                    "Điểm mạnh về Quản trị Tiêu điểm Cú pháp: Phối hợp nhịp nhàng It-cleft, All-cleft và Wh-cleft đúng ngữ pháp; cần cải thiện nếu lặp đại từ 'it' thừa hoặc đặt dấu câu sai.",
                                    "Điểm mạnh về Độ chính xác Từ vựng: Vận dụng chuẩn xác 'underscore', 'by implication', 'of paramount importance', 'hinge on'.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Phân tích kỹ thuật Contrastive Focus trong bài bình luận mẫu",
                                "steps": [
                                    "Chỉ ra câu It-cleft ở cuối đoạn 1, câu All-cleft ở cuối đoạn 2 và câu Wh-cleft ở cuối đoạn 3.",
                                    "Nhận xét cách cụm 'Convenient though that explanation sounds...' tạo bước nhượng bộ mượt mà trước khi tung câu It-cleft.",
                                ],
                                "worked_example": "Concessive setup ('Convenient though...') + It-cleft pivot ('it is curriculum fragmentation, rather than screen time per se, that...').",
                            },
                            "independent_practice": {
                                "title": "Viết bài bình luận 200–240 từ & Thu âm bản Pitch 90 giây",
                                "task": "Chọn 1 ngộ nhận trong lĩnh vực chuyên môn của bạn, viết bài bình luận 200–240 từ theo khung 3 đoạn, tự rà soát điểm mạnh/điểm cần sửa theo rubric rồi trình bày miệng trong 90 giây.",
                                "self_check": [
                                    "Có đủ ít nhất 1 It-cleft và 1 Wh-cleft/All-cleft không lỗi cú pháp.",
                                    "Sử dụng tối thiểu 3 từ vựng Unit 2 đúng giới từ và collocation.",
                                ],
                            },
                            "summary": [
                                "Khép lại Chương 1: bạn đã làm chủ bộ đôi công cụ nhấn mạnh mạnh nhất của C1 — Đảo ngữ phủ định/giới hạn (Unit 1) và Câu chẻ điều hướng trọng tâm (Unit 2).",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp trọn vẹn kiến thức Unit 1 và Unit 2 thành năng lực thuyết trình và bình luận chuyên sâu.",
                                "next": "Làm Unit 2 Assessment & Module 1 Assessment trước khi sang Chương 2: Tư duy Phản biện, Rào đón Nhận thức luận & Lập luận Phức hợp.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U2.5] Chọn câu All-cleft đúng cấu trúc và tự nhiên nhất để cảnh báo về một giải pháp ngắn hạn:",
                                [
                                    "All an across-the-board fee hike achieves without service upgrades is faster customer churn.",
                                    "All what an across-the-board fee hike achieves it is faster customer churn.",
                                    "All does an across-the-board fee hike achieve is faster customer churn.",
                                    "All that an across-the-board fee hike achieves are faster customer churn.",
                                ],
                                "All an across-the-board fee hike achieves without service upgrades is faster customer churn.",
                                "Cấu trúc All-cleft chuẩn: 'All (that) + S + V + is/was + Noun phrase' (không dùng 'All what', không lặp 'it').",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C1 U2.5] Điền cụm 2 từ mang nghĩa 'theo hệ quả ngầm hiểu' (không có mạo từ): '___ ___, freezing hiring during expansion increases workload on existing staff.'",
                                ["By implication", "by implication"],
                                "Cụm trạng ngữ học thuật cố định: 'By implication' (không chèn 'the').",
                                hint="By + danh từ bắt đầu bằng 'implic...'",
                            ),
                            _order(
                                "[C1 U2.5] Sắp xếp các cụm thành câu kết luận dùng Wh-cleft chuẩn C1:",
                                ["What", "durable reform", "hinges on", "is", "transparent accountability", "across departments."],
                                "Wh-cleft kết hợp phrasal verb 'hinges on' tạo câu chốt lập luận gọn và giàu sức nặng.",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C1 Unit 2 Assessment] Chọn phương án đúng ngữ pháp và sắc thái học thuật C1:",
                        [
                            "It was delayed regulatory guidance, rather than technical complexity per se, that postponed the trial.",
                            "It was delayed regulatory guidance, rather than technical complexity per se, who postponed the trial.",
                            "What postponed the trial it was delayed regulatory guidance rather than complexity.",
                            "Maintaining data privacy is of very paramount importance during clinical trials.",
                        ],
                        "It was delayed regulatory guidance, rather than technical complexity per se, that postponed the trial.",
                        "It-cleft chỉ sự vật dùng 'that' (không dùng 'who'), Wh-cleft không lặp 'it', và 'paramount' là tính từ tuyệt đối không đi với 'very'.",
                    ),
                    _fill(
                        "[C1 Unit 2 Assessment] Điền động từ nguyên mẫu phù hợp sau Wh-cleft có 'did was': 'What the emergency task force did first was ___ (isolate) the compromised server cluster.'",
                        ["isolate", "to isolate"],
                        "Sau 'What + S + do/did + is/was', động từ theo sau ở dạng nguyên mẫu không 'to' hoặc có 'to' ('isolate' / 'to isolate').",
                        hint="Động từ nguyên mẫu trong ngoặc",
                    ),
                    _tf(
                        "[C1 Unit 2 Assessment] Đúng hay Sai: Động từ 'underscore' trong tiếng Anh học thuật mang nghĩa là đánh giá thấp tầm quan trọng của một rủi ro.",
                        False,
                        "Sai — 'underscore' nghĩa là gạch chân để NHẤN MẠNH/làm nổi bật tầm quan trọng (tránh nhầm với 'underestimate').",
                    ),
                    _order(
                        "[C1 Unit 2 Assessment] Sắp xếp các cụm từ thành câu hoàn chỉnh:",
                        ["What", "the longitudinal study", "underscored", "was", "the resilience", "of bilingual learners."],
                        "Wh-cleft chuẩn mực với mệnh đề danh ngữ 'What the longitudinal study underscored' làm chủ ngữ.",
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[C1 Module 1 Assessment] Chọn câu kết hợp đúng Đảo ngữ giới hạn ở mệnh đề chính:",
                [
                    "Only when independent auditors reviewed the ledger did the discrepancy come to light.",
                    "Only when did independent auditors review the ledger, the discrepancy came to light.",
                    "No sooner had independent auditors reviewed the ledger when the discrepancy came to light.",
                    "Seldom independent auditors have uncovered such a subtle discrepancy.",
                ],
                "Only when independent auditors reviewed the ledger did the discrepancy come to light.",
                "'Only when + [S+V không đảo] + [did + S + V-bare]' là cấu trúc đảo ngữ trì hoãn chuẩn xác.",
            ),
            _mcq(
                "[C1 Module 1 Assessment] Chọn từ vựng đúng nhất cho ngữ cảnh: 'Allocating carbon credits across heavy industries remains a deeply ___ issue at international summits.'",
                ["contentious", "conscientious", "tactful", "candid"],
                "contentious",
                "'a deeply contentious issue' = một vấn đề gây tranh cãi gay gắt, khó đạt đồng thuận.",
            ),
            _fill(
                "[C1 Module 1 Assessment] Điền đại từ đúng mở đầu câu chẻ: '___ the committee did next was commission an independent environmental impact review.'",
                ["What", "what"],
                "Wh-cleft nhấn mạnh hành động: 'What + S + did + was + V-bare'.",
                hint="Đại từ 4 chữ cái mở đầu Pseudo-cleft",
            ),
            _tf(
                "[C1 Module 1 Assessment] Đúng hay Sai: Câu 'Under no circumstances confidential client keys should be stored in plain text.' đúng chuẩn đảo ngữ C1.",
                False,
                "Sai — sau 'Under no circumstances' đứng đầu câu bắt buộc phải đảo trợ động từ 'should' lên trước chủ ngữ: 'Under no circumstances should confidential client keys be stored...'.",
            ),
        ],
    },
    # =========================================================================
    # MODULE 2: CRITICAL THINKING, EPISTEMIC CAUTION & COMPLEX ARGUMENTATION (UNITS 3–4)
    # =========================================================================
    {
        "title": "Chương 2: Tư duy Phản biện, Rào đón Nhận thức luận & Lập luận Phức hợp",
        "description": "Phát triển năng lực phân tích học thuật bậc C1: đánh giá độ tin cậy của bằng chứng bằng Epistemic Modality & Multi-layered Hedging, rút gọn mệnh đề bằng Phân từ nâng cao (Having been V3, With + N + V-ing/V3) và phản biện phương pháp luận.",
        "objectives": [
            "Sử dụng chính xác từ vựng đánh giá bằng chứng (plausible, tenuous, empirical, caveat, corroborate, extrapolate) và liên từ nhượng bộ học thuật (Notwithstanding, Be that as it may, For all).",
            "Làm chủ hệ thống Mệnh đề phân từ hoàn thành/bị động (Having been V3) và cấu trúc tuyệt đối với 'With' mà không mắc lỗi phân từ treo.",
            "Phân tích giới hạn phương pháp luận trong nghiên cứu và viết bài phê bình chứng cứ đạt chuẩn học thuật C1.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 3: EPISTEMIC MODALITY, PARTICIPLE CLAUSES & ACADEMIC CAUTION
            # -----------------------------------------------------------------
            {
                "title": "Unit 3: Epistemic Modality, Participle Clauses & Academic Caution",
                "description": "Từ vựng định chuẩn độ chắc chắn khoa học, Mệnh đề phân từ hoàn thành/bị động và hệ thống Hedging đa tầng trong viết nghiên cứu C1.",
                "lessons": [
                    {
                        "slug": "en-c1-u3-l1-epistemic-evidence-vocab",
                        "title": "Bài 3.1: Từ vựng Đánh giá Độ tin cậy Bằng chứng & Giới hạn Nghiên cứu (Epistemic Stance)",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 6 mục từ học thuật C1 (plausible, tenuous, caveat, extrapolate, empirical, inconclusive) để phân tầng mức độ chắc chắn của nhận định khoa học.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt chính xác sắc thái mạnh – yếu của bằng chứng: empirical / plausible vs. tenuous / inconclusive.",
                                "Sử dụng đúng cấu trúc giới từ của 'extrapolate from A to B' và 'enter/add an important caveat'.",
                            ],
                            "introduction": "Trong diễn ngôn học thuật C1, không phải bằng chứng nào cũng có trọng lượng ngang nhau. Một học giả giỏi biết gọi tên một giả thuyết hợp lý là 'plausible', một mối liên hệ mong manh thiếu căn cứ là 'tenuous', và luôn đính kèm lưu ý giới hạn ('caveat') trước khi ngoại suy ('extrapolate') kết quả.",
                            "vocabulary": [
                                {
                                    "word": "plausible",
                                    "reading": "/ˈplɔː.zə.bəl/",
                                    "pos": "adjective",
                                    "meaning": "hợp lý, đáng tin về mặt logic (dù có thể vẫn cần kiểm chứng thêm)",
                                    "example": "Seasonal shifts in indoor ventilation offer a plausible explanation for the winter spike.",
                                    "example_vi": "Sự thay đổi thông gió trong nhà theo mùa mang lại một lời giải thích hợp lý cho đợt tăng vọt mùa đông.",
                                    "collocations": ["a plausible hypothesis/explanation", "seem entirely plausible", "implausible"],
                                    "context": "Khác với 'proven' (đã chứng minh xong): 'plausible' khẳng định giả thuyết có cơ sở logic đáng xét nghiệm nghiêm túc.",
                                    "common_mistake": "Viết sai phản nghĩa thành 'unplausible' -> ✓ phản nghĩa chuẩn là 'implausible'.",
                                },
                                {
                                    "word": "tenuous",
                                    "reading": "/ˈten.ju.əs/",
                                    "pos": "adjective",
                                    "meaning": "mong manh, lỏng lẻo, thiếu cơ sở vững chắc (mối liên hệ/lập luận)",
                                    "example": "At best, the study establishes only a tenuous link between Birth Month and career earnings.",
                                    "example_vi": "Cùng lắm thì nghiên cứu này chỉ thiết lập được một mối liên hệ rất mong manh giữa tháng sinh và thu nhập sự nghiệp.",
                                    "collocations": ["a tenuous link/connection", "tenuous grasp of", "tenuous evidence"],
                                    "context": "Từ phê bình cực kỳ thanh lịch trong bình duyệt học thuật (peer review) thay vì chê 'very weak'.",
                                    "common_mistake": "Nhầm 'tenuous' (mong manh, lỏng lẻo) với 'tenacious' (/təˈneɪ.ʃəs/ — kiên cường, bền bỉ bám trụ!).",
                                    "confusable_with": "tenacious (kiên trì, bền bỉ không bỏ cuộc)",
                                },
                                {
                                    "word": "caveat",
                                    "reading": "/ˈkæv.i.æt/",
                                    "pos": "noun",
                                    "meaning": "lưu ý giới hạn, điều khoản cảnh báo cần tính đến trước khi áp dụng kết luận",
                                    "example": "The forecast looks promising, with one crucial caveat: energy prices must remain stable.",
                                    "example_vi": "Dự báo trông đầy hứa hẹn, kèm một lưu ý giới hạn then chốt: giá năng lượng phải duy trì ổn định.",
                                    "collocations": ["an important/major caveat", "with the caveat that...", "enter a caveat"],
                                    "context": "Gốc Latin ('let a person beware'), tần suất xuất hiện rất cao trong báo cáo kinh tế, y sinh và chính sách C1.",
                                    "common_mistake": "Phát âm câm chữ 't' ở cuối như tiếng Pháp; trong tiếng Anh phát âm rõ âm /æt/: /ˈkæv.i.æt/.",
                                },
                                {
                                    "word": "extrapolate",
                                    "reading": "/ɪkˈstræp.ə.leɪt/",
                                    "pos": "verb",
                                    "meaning": "ngoại suy, suy rộng quy luật từ tập dữ liệu đã biết sang phạm vi lớn hơn/tương lai",
                                    "example": "It would be rash to extrapolate national voting trends from a single university town.",
                                    "example_vi": "Sẽ rất vội vàng nếu ngoại suy xu hướng bầu cử toàn quốc chỉ từ một thị trấn đại học đơn lẻ.",
                                    "collocations": ["extrapolate from X to Y", "cautious extrapolation"],
                                    "context": "Thường đi kèm lời cảnh báo phương pháp luận khi mẫu khảo sát nhỏ hoặc lệch.",
                                    "common_mistake": "Dùng nhầm 'interpolate' (nội suy giá trị nằm GIỮA hai mốc đã biết) khi muốn nói suy rộng ra NGOÀI phạm vi mẫu.",
                                },
                                {
                                    "word": "empirical",
                                    "reading": "/ɪmˈpɪr.ɪ.kəl/",
                                    "pos": "adjective",
                                    "meaning": "thực nghiệm, dựa trên quan sát và đo lường thực tế chứ không chỉ suy đoán lý thuyết",
                                    "example": "Claims about class-size reform must be grounded in longitudinal empirical evidence.",
                                    "example_vi": "Các nhận định về cải cách sĩ số lớp học phải được đặt trên nền tảng bằng chứng thực nghiệm dài hạn.",
                                    "collocations": ["empirical evidence/data", "empirical inquiry", "empirically testable"],
                                    "context": "Đối lập trực tiếp với 'purely theoretical' hoặc 'anecdotal'.",
                                    "common_mistake": "Nhầm chính tả/nghĩa với 'imperial' (/ɪmˈpɪr.i.əl/ — thuộc về đế chế!).",
                                    "confusable_with": "imperial (thuộc về hoàng đế / đế quốc)",
                                },
                                {
                                    "word": "inconclusive",
                                    "reading": "/ˌɪn.kənˈkluː.sɪv/",
                                    "pos": "adjective",
                                    "meaning": "chưa thể ngã ngũ, chưa đủ sức đi đến kết luận dứt khoát",
                                    "example": "Because sample attrition exceeded forty percent, the trial results remained inconclusive.",
                                    "example_vi": "Vì tỷ lệ rơi rụng mẫu vượt quá 40%, kết quả thử nghiệm vẫn chưa thể đưa ra kết luận dứt khoát.",
                                    "collocations": ["remain inconclusive", "inconclusive findings/data"],
                                    "context": "Giúp người viết báo cáo trung thực về giới hạn dữ liệu thay vì ép ra kết luận gượng ép.",
                                    "common_mistake": "Dùng 'unconclusive' -> ✓ tiền tố đúng là 'in-': 'inconclusive'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Chọn từ định chuẩn mức độ bằng chứng chính xác",
                                "steps": [
                                    "Xếp thang độ tin cậy từ cao xuống thấp cho 3 cụm: 'robust empirical evidence' > 'a plausible preliminary hypothesis' > 'a tenuous and inconclusive correlation'.",
                                    "Sửa lỗi từ dễ nhầm: 'Researchers maintained a tenuous commitment to imperial data.' -> 'tenacious commitment to empirical data.'",
                                ],
                                "worked_example": "While the mechanism sounds plausible in theory, empirical trials remain inconclusive—an important caveat before extrapolating to clinical practice.",
                            },
                            "independent_practice": {
                                "title": "Viết nhận xét bình duyệt (Peer-Review Note) 3–4 câu",
                                "task": "Viết đoạn nhận xét ngắn đánh giá một khảo sát nhỏ (ví dụ: khảo sát 30 người dùng về thói quen đọc sách), sử dụng 'tenuous' hoặc 'inconclusive', 'caveat', và 'extrapolate from'.",
                                "self_check": [
                                    "Kiểm tra tiền tố đúng: 'implausible', 'inconclusive'.",
                                    "Dùng đúng giới từ 'extrapolate [trend] from [small sample]'.",
                                ],
                            },
                            "summary": [
                                "Bộ từ vựng nhận thức luận C1 (empirical, plausible, tenuous, inconclusive, caveat, extrapolate) cho phép cân đong chính xác sức nặng của mọi luận cứ khoa học.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tiếp nối tư duy phản biện cơ bản ở B2 (bias, substantiate) lên tầng phân tích phương pháp luận nghiên cứu C1.",
                                "next": "Kết hợp ngay với Mệnh đề phân từ hoàn thành/bị động và Hedging đa tầng ở Bài 3.2 & Bài 3.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U3.1] Chọn tính từ chính xác nhất phê bình một mối liên hệ thiếu căn cứ: 'Given the tiny sample size, the alleged connection between coffee brand and coding speed is ___ at best.'",
                                ["tenuous", "tenacious", "empirical", "unequivocal"],
                                "tenuous",
                                "'a tenuous connection/link' = mối liên hệ mong manh, lỏng lẻo, thiếu cơ sở vững chắc.",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C1 U3.1] Điền danh từ học thuật (lưu ý giới hạn quan trọng): 'We endorse the projections, with one major ___: rural broadband rollout must stay on schedule.'",
                                ["caveat"],
                                "'with one major/important caveat' = kèm theo một lưu ý giới hạn quan trọng.",
                                hint="Danh từ gốc Latin 6 chữ cái bắt đầu bằng 'cav...'",
                            ),
                            _match(
                                "[C1 U3.1] Nối từ học thuật C1 với định nghĩa chính xác:",
                                {
                                    "empirical": "dựa trên quan sát và dữ liệu đo lường thực nghiệm",
                                    "extrapolate": "ngoại suy xu hướng từ mẫu đã biết sang phạm vi rộng hơn",
                                    "plausible": "hợp lý về mặt logic, đáng được xem xét nghiêm túc",
                                    "inconclusive": "chưa đủ bằng chứng để đi tới kết luận dứt khoát",
                                },
                                "Phân biệt chuẩn xác các thuật ngữ đánh giá chứng cứ giúp viết tổng quan tài liệu và báo cáo C1 chuẩn xác.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u3-l2-advanced-participle-epistemic-hedging",
                        "title": "Bài 3.2: Phân từ Hoàn thành Bị động (Having been V3), Cấu trúc 'With' & Hedging Đa tầng",
                        "skill_focus": "grammar",
                        "objective": "Vận dụng chính xác Mệnh đề phân từ hoàn thành bị động ('Having been V3'), cụm tuyệt đối 'With + Noun + V-ing/V3' và kỹ thuật Compound Hedging trong văn phong học thuật C1.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt rõ 4 dạng phân từ rút gọn: V-ing (chủ động đồng thời), V3 (bị động), Having + V3 (chủ động hoàn tất trước), và Having been + V3 (bị động hoàn tất trước).",
                                "Giải quyết triệt để bài toán khác chủ ngữ bằng cấu trúc 'With + Noun + V-ing / V3' thay vì để lỗi dangling participle.",
                                "Kết hợp Compound Hedging ('appear to suggest', 'may well reflect', 'cannot be ruled out') đúng mực độ khoa học.",
                            ],
                            "introduction": "Ở cấp độ B2, bạn đã làm quen với 'Having analyzed...' và 'Driven by...'. Lên cấp độ C1, bạn cần xử lý những quan hệ thời gian – thể bị động tinh vi hơn ('Having been peer-reviewed across three clinics, the protocol...') và biết cách giữ hai chủ ngữ riêng biệt bằng cấu trúc 'With + N + participle' khi hai mệnh đề không cùng chủ thể.",
                            "grammar": [
                                {
                                    "title": "1. Perfect Passive Participle (Having been + V3) vs. Past Participle (V3)",
                                    "formula": "Having been + V3, S + V (nhấn mạnh hành động bị động ĐÃ HOÀN TẤT XONG trước hành động chính) | With + Noun + V-ing (chủ động) / V3 (bị động), S2 + V2 (khi KHÁC chủ ngữ)",
                                    "usage": "Dùng 'Having been + V3' khi cần nhấn mạnh trình tự hoàn tất của quy trình kiểm định/xử lý trước bước tiếp theo. Dùng 'With + Noun + V-ing/V3' để nén thông tin bối cảnh khi hai vế có hai chủ ngữ khác nhau mà hoàn toàn chuẩn ngữ pháp!",
                                    "examples": [
                                        "Having been thoroughly vetted by independent cryptographers, the protocol entered public beta.",
                                        "With reservoir levels falling below thirty percent, municipal authorities rationed agricultural irrigation.",
                                        "With key archival records destroyed in the fire, historians reconstructed the timeline from customs ledgers.",
                                    ],
                                    "common_mistakes": [
                                        "Sai (dangling): 'Having been vetted by cryptographers, users downloaded the app.' -> ✓ Chủ ngữ sau dấu phẩy phải là 'the app/protocol', không phải 'users'!",
                                        "Sai: 'With interest rates rose rapidly, borrowing slowed.' -> ✓ Trong cụm 'With + N + ...' KHÔNG dùng động từ chia thì ('rose'), phải dùng phân từ 'rising'!",
                                    ],
                                },
                                {
                                    "title": "2. Multi-Layered Epistemic Hedging (Rào đón Nhận thức luận C1)",
                                    "formula": "Modal + Epistemic Verb (may appear to indicate / would seem to suggest) | Impersonal It-clause (It cannot be ruled out that... / There is reason to doubt whether...) | Scope Limiter (insofar as / to the extent that)",
                                    "usage": "Bảo vệ tính chính xác khoa học khi dữ liệu mới ở mức tương quan hoặc chịu ảnh hưởng biến nhiễu (confounding variables).",
                                    "examples": [
                                        "Preliminary telemetry would seem to indicate a modest decline in latency, insofar as peak traffic remained below seasonal highs.",
                                        "While correlation is evident, reverse causality cannot entirely be ruled out.",
                                    ],
                                    "common_mistakes": [
                                        "Chồng 4 lớp rào đón vô nghĩa ('It might possibly perhaps seem to maybe suggest...') làm câu yếu ớt, mù mờ — chuẩn C1 dùng tối đa 2 lớp bổ trợ nhau (1 động từ/modal + 1 giới hạn phạm vi 'insofar as').",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Chữa lỗi phân từ khác chủ ngữ bằng cấu trúc 'With + N + Participle'",
                                "steps": [
                                    "Câu lỗi chủ ngữ treo: 'Falling below replacement level, economists warned of pension deficits.' (Các nhà kinh tế không rơi xuống dưới mức sinh thay thế!).",
                                    "Chữa sang cấu trúc C1 gọn đẹp không cần viết lại cả mệnh đề 'Because': 'With fertility rates falling below replacement level, economists warned of long-term pension deficits.'",
                                ],
                                "worked_example": "Having been anonymized at the hospital level, patient records could be analyzed without breaching privacy statutes.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu báo cáo nghiên cứu nén thông tin bậc C1",
                                "task": "Viết 3 câu: (1) Mở đầu bằng 'Having been + V3, ...', (2) Mở đầu bằng 'With + Noun + V-ing/V3, ...', (3) Dùng 'cannot be ruled out' hoặc 'insofar as' để giới hạn phạm vi kết luận.",
                                "self_check": [
                                    "Sau 'With + Noun' chỉ dùng 'V-ing' hoặc 'V3' (tuyệt đối không dùng động từ chia thì quá khứ/hiện tại).",
                                    "Kiểm tra chủ ngữ ngay sau 'Having been + V3,' phải là đối tượng chịu tác động.",
                                ],
                            },
                            "summary": [
                                "'Having been + V3' diễn đạt hành động bị động hoàn tất trước mệnh đề chính (bắt buộc đồng chủ ngữ).",
                                "'With + Noun + V-ing / V3' cho phép nén mệnh đề nguyên nhân/bối cảnh khác chủ ngữ một cách súc tích và chuẩn học thuật.",
                                "Epistemic hedging C1 kết hợp động từ nhận thức ('would seem to suggest', 'cannot be ruled out') với giới hạn phạm vi ('insofar as').",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp trực tiếp từ Participle Clauses cơ bản ở B2 lên dạng hoàn thành bị động và cụm tuyệt đối khác chủ ngữ.",
                                "next": "Đọc hiểu bài phê bình phương pháp luận khoa học sử dụng dày đặc các cấu trúc này ở Bài 3.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U3.2] Chọn phương án hoàn thành đúng câu phân từ hoàn thành bị động: '___ across four independent laboratories, the assay was finally approved for diagnostic use.'",
                                [
                                    "Having been validated",
                                    "Having validated",
                                    "Being have validated",
                                    "Validating",
                                ],
                                "Having been validated",
                                "Chủ ngữ 'the assay' (xét nghiệm) ĐƯỢC kiểm chứng xong trước khi được phê duyệt -> Perfect Passive Participle: 'Having been validated'.",
                                "grammar_practice",
                            ),
                            _mcq(
                                "[C1 U3.2] Chọn câu dùng cấu trúc 'With + Noun + Participle' ĐÚNG ngữ pháp C1:",
                                [
                                    "With Freight tariffs rising sharply, regional exporters diversified their shipping routes.",
                                    "With freight tariffs rose sharply, regional exporters diversified their shipping routes.",
                                    "Having risen sharply, regional exporters diversified their freight tariffs.",
                                    "With freight tariffs were rising sharply, regional exporters diversified their routes.",
                                ],
                                "With Freight tariffs rising sharply, regional exporters diversified their shipping routes.",
                                "Trong cụm tuyệt đối 'With + Noun + Participle', khi danh từ chủ động thực hiện hành động, ta dùng V-ing ('rising'), không dùng động từ chia thì ('rose' / 'were rising').",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C1 U3.2] Điền liên từ giới hạn phạm vi học thuật (1 từ, đồng nghĩa 'to the extent that'): 'The simulation is informative ___ as its baseline assumptions mirror real commuter behavior.'",
                                ["insofar"],
                                "'insofar as' (= trong chừng mực mà...) là cụm giới hạn phạm vi lập luận chuẩn mực bậc C1.",
                                hint="Từ ghép 7 chữ cái: in + so + far",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u3-l3-replication-crisis-reading",
                        "title": "Bài 3.3: Đọc sâu Phê bình Khoa học — Why Promising Pilot Studies Fail at Scale",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài phân tích phương pháp luận bậc C1 (~275 từ), nhận diện hiện tượng lệch quy mô (voltage drop), thiên kiến xuất bản (publication bias) và cách tác giả rào đón khuyến nghị.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Phân tích 3 nguyên nhân hệ thống khiến một nghiên cứu thí điểm thành công lại suy giảm hiệu quả khi nhân rộng đại trà.",
                                "Giải mã cách tác giả cân bằng giữa phê bình nghiêm khắc và sự bảo vệ giá trị của thử nghiệm thực nghiệm.",
                            ],
                            "introduction": "Một kỹ năng cốt lõi của người học C1 trong môi trường đại học và hoạch định chiến lược là đọc một báo cáo 'thành công vang dội ở quy mô thí điểm' với con mắt tỉnh táo: điều kiện nào trong phòng thí nghiệm sẽ biến mất khi triển khai ra toàn xã hội?",
                            "reading": {
                                "title": "The Scale-Up Paradox: Why Gold-Standard Pilots Falter in the Real World",
                                "passage": (
                                    "Few disappointments frustrate policymakers more predictably than what implementation scientists term 'voltage drop'—the tendency for interventions that deliver dramatic gains in small randomized pilots to yield tenuous or inconclusive results once rolled out nationwide. "
                                    "Having been tested under intensely supervised conditions with volunteer practitioners, an educational tutoring model may appear poised for transformative impact, only for its effect size to shrink by two-thirds at scale.\n\n"
                                    "Three structural mechanisms help account for this erosion. First, early trials routinely suffer from site-selection bias: pioneering schools or clinics boast unusually cohesive leadership that cannot safely be extrapolated to under-resourced districts. "
                                    "Second, with original researchers closely monitoring fidelity during the pilot, subtle implementation drift is corrected immediately—a luxury rarely affordable across ten thousand classrooms. "
                                    "Third, general-equilibrium effects emerge only at macro scale: training fifty jobseekers in a niche certificate boosts their hiring odds, whereas training fifty thousand simultaneously saturates local employer demand.\n\n"
                                    "None of these caveats, however, warrants abandoning empirical pilots altogether. "
                                    "Rather, funding agencies must redesign Phase-Two trials to mirror messy real-world constraints from the outset—testing programs with representative staff, routine budgets, and transparent reporting of null results insofar as replication is to guide public expenditure."
                                ),
                                "translation": (
                                    "Ít nỗi thất vọng nào làm các nhà hoạch định chính sách nản lòng một cách dễ đoán hơn hiện tượng mà giới khoa học thực thi gọi là 'sụt áp' (voltage drop)—xu hướng các biện pháp can thiệp từng mang lại kết quả ngoạn mục trong các thí điểm ngẫu nhiên quy mô nhỏ lại chỉ cho kết quả mong manh hoặc chưa ngã ngũ khi triển khai trên toàn quốc. "
                                    "Sau khi được kiểm nghiệm dưới điều kiện giám sát chặt chẽ cùng đội ngũ thực hành tình nguyện, một mô hình phụ đạo giáo dục có vẻ như đã sẵn sàng tạo tác động đột phá, để rồi mức độ hiệu quả của nó co lại mất hai phần ba khi mở rộng quy mô.\n\n"
                                    "Ba cơ chế cấu trúc giúp lý giải sự bào mòn này. Thứ nhất, các thử nghiệm ban đầu thường mắc thiên kiến chọn điểm thí điểm: những trường học hoặc phòng khám tiên phong sở hữu đội ngũ lãnh đạo gắn kết khác thường—điều không thể ngoại suy an toàn sang các địa bàn thiếu thốn nguồn lực. "
                                    "Thứ hai, nhờ nhóm nghiên cứu gốc giám sát sát sao độ tuân thủ quy trình trong giai đoạn thí điểm, mọi độ lệch thực thi nhỏ đều được chỉnh sửa tức thì—một sự xa xỉ hiếm khi kham nổi trên mười nghìn lớp học. "
                                    "Thứ ba, hiệu ứng cân bằng tổng thể chỉ xuất hiện ở quy mô vĩ mô: đào tạo năm mươi người tìm việc ở một chứng chỉ ngách giúp tăng cơ hội trúng tuyển của họ, trong khi đào tạo năm mươi nghìn người cùng lúc lại làm bão hòa nhu cầu tuyển dụng tại địa phương.\n\n"
                                    "Tuy nhiên, không một lưu ý giới hạn nào trong số này biện minh cho việc từ bỏ hoàn toàn các thí điểm thực nghiệm. "
                                    "Thay vào đó, các cơ quan tài trợ phải thiết kế lại thử nghiệm Giai đoạn Hai sao cho phản ánh đúng những ràng buộc lộn xộn của thực tế ngay từ đầu—kiểm nghiệm chương trình với nhân sự đại diện, ngân sách thường lệ và công bố minh bạch cả các kết quả bằng không trong chừng mực việc tái lập nghiên cứu còn đóng vai trò dẫn đường cho chi tiêu công."
                                ),
                                "strategy_tips": [
                                    "Quan sát cách đoạn 2 phân rã một hiện tượng phức tạp thành 3 cơ chế độc lập: (1) site-selection bias, (2) implementation drift vs. fidelity monitoring, (3) macro general-equilibrium saturation.",
                                    "Để ý cụm 'null results' ở cuối bài (= kết quả nghiên cứu cho thấy không có tác động có ý nghĩa thống kê — việc giấu các kết quả này gây ra thiên kiến xuất bản).",
                                ],
                                "key_vocabulary": [
                                    {"word": "voltage drop (in policy)", "meaning": "hiện tượng sụt giảm hiệu quả khi nhân rộng chương trình từ thí điểm ra đại trà"},
                                    {"word": "implementation drift", "meaning": "sự trượt/lệch dần khỏi quy trình chuẩn trong quá trình thực thi thực tế"},
                                    {"word": "general-equilibrium effects", "meaning": "hiệu ứng cân bằng tổng thể (tác động chéo khi áp dụng ở quy mô toàn thị trường)"},
                                    {"word": "null results", "meaning": "kết quả thử nghiệm không ghi nhận khác biệt/hiệu quả đáng kể"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Giải thích ẩn dụ học thuật & cơ chế bão hòa vĩ mô",
                                "steps": [
                                    "Vì sao ví dụ '50 người tìm việc vs. 50.000 người tìm việc' chứng minh rằng thí điểm nhỏ không thể phát hiện 'general-equilibrium effects'?",
                                    "Xác định 2 cấu trúc ngữ pháp Bài 3.2 xuất hiện trong bài ('Having been tested...', 'with original researchers closely monitoring...').",
                                ],
                                "worked_example": "At micro scale (n=50), labor demand is fixed; at macro scale (n=50,000), supply alters market equilibrium and saturates vacancies.",
                            },
                            "independent_practice": {
                                "title": "Tóm tắt phê bình phương pháp luận (80–100 từ)",
                                "task": "Viết đoạn tóm tắt 3–4 câu giải thích hiện tượng 'voltage drop' và khuyến nghị thiết kế thử nghiệm Giai đoạn 2 của tác giả bằng lời văn của riêng bạn.",
                                "self_check": [
                                    "Không chép nguyên câu từ bài đọc; dùng từ đồng nghĩa học thuật và ít nhất 1 cấu trúc phân từ.",
                                    "Giữ đúng kết luận cân bằng ở đoạn 3 (cải tiến thiết kế thí điểm chứ không bãi bỏ thí điểm).",
                                ],
                            },
                            "summary": [
                                "Đọc phê bình nghiên cứu bậc C1 đòi hỏi nhận diện thiên kiến chọn mẫu (site-selection bias), độ trượt thực thi (implementation drift) và hiệu ứng bão hòa quy mô lớn.",
                            ],
                            "knowledge_connection": {
                                "previous": "Ứng dụng trọn bộ từ vựng chứng cứ (Bài 3.1) và phân từ nâng cao (Bài 3.2) vào văn bản khoa học xã hội.",
                                "next": "Luyện nghe buổi bình duyệt học thuật (peer-review symposium) tranh luận về độ tin cậy dữ liệu ở Bài 3.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U3.3] Thuật ngữ 'voltage drop' trong bài đọc dùng để chỉ hiện tượng nào?",
                                [
                                    "Sự suy giảm mạnh hiệu quả của một biện pháp can thiệp khi chuyển từ thí điểm nhỏ có giám sát chặt sang triển khai đại trà.",
                                    "Sự cố mất điện lưới kéo dài làm gián đoạn việc thu thập hồ sơ thực nghiệm tại các phòng khám tham gia dự án đại trà.",
                                    "Việc nhóm nghiên cứu ban đầu từ chối công bố dữ liệu thô của giai đoạn thí điểm đầu tiên do lo ngại phản biện từ đồng nghiệp.",
                                    "Sự cắt giảm đột ngột nguồn tài trợ của chính quyền ngay trước khi đợt thử nghiệm ngẫu nhiên quy mô nhỏ kịp triển khai.",
                                ],
                                "Sự suy giảm mạnh hiệu quả của một biện pháp can thiệp khi chuyển từ thí điểm nhỏ có giám sát chặt sang triển khai đại trà.",
                                "Đoạn 1 định nghĩa trực tiếp: 'the tendency for interventions that deliver dramatic gains in small randomized pilots to yield tenuous or inconclusive results once rolled out nationwide.'",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C1 U3.3] Ví dụ đào tạo 50 người tìm việc so với 50.000 người cùng lúc minh họa cho cơ chế nào?",
                                [
                                    "Hiệu ứng cân bằng tổng thể làm bão hòa nhu cầu tuyển dụng khi quy mô tăng lên mức vĩ mô.",
                                    "Thiên kiến chọn lựa địa điểm ở các trường học tiên phong.",
                                    "Sự thiếu hụt đội ngũ giáo viên tình nguyện trong giai đoạn đầu.",
                                    "Lỗi nhập liệu thống kê khi báo cáo kết quả bằng không (null results).",
                                ],
                                "Hiệu ứng cân bằng tổng thể làm bão hòa nhu cầu tuyển dụng khi quy mô tăng lên mức vĩ mô.",
                                "Đoạn 2 nêu rõ đây là cơ chế thứ ba ('general-equilibrium effects emerge only at macro scale... saturates local employer demand').",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C1 U3.3] Đúng hay Sai: Tác giả kết luận rằng vì các chương trình thí điểm luôn bị suy giảm hiệu quả nên chính phủ nên ngừng tài trợ cho nghiên cứu thí điểm thực nghiệm.",
                                False,
                                "Sai — đoạn 3 khẳng định rõ 'None of these caveats, however, warrants abandoning empirical pilots altogether' và đề xuất thiết kế lại thử nghiệm Giai đoạn 2 sát thực tế hơn.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u3-l4-research-symposium-hedging-listening",
                        "title": "Bài 3.4: Luyện nghe Hội thảo Bình duyệt — Critiquing Longitudinal Study Claims",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu phiên bình duyệt nghiên cứu C1, phân biệt lời khẳng định có rào đón thận trọng của tác giả với chỉ trích về biến nhiễu (confounding variables) của người phản biện.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Bắt chính xác mức độ chắc chắn (epistemic commitment) của người nói qua 'stops well short of claiming...', 'cannot entirely be ruled out'.",
                                "Hiểu cách nhà nghiên cứu thừa nhận giới hạn (caveat) mà vẫn bảo vệ đóng góp thực chất của công trình.",
                            ],
                            "introduction": "Tại một hội nghị khoa học cấp C1, người trình bày giỏi không bao giờ tuyên bố nghiên cứu của mình 'chứng minh tuyệt đối mọi thứ' (vì nói vậy sẽ bị hội đồng phản biện bác bỏ ngay). Ngược lại, họ rào đón ranh giới kết luận rất khéo để bảo vệ phần lõi vững chắc nhất.",
                            "listening": _c1_listening(
                                scenario="Phiên bình duyệt tại Hội nghị Y tế Công cộng về nghiên cứu dài hạn mối liên hệ giữa không gian xanh đô thị và chi phí điều trị tim mạch.",
                                transcript=(
                                    "Reviewer (Prof. Alvarez): Dr. Cho, while your ten-year dataset covering forty districts is impressive, isn't there a glaring confounding variable here? Affluent residents disproportionately move into leafy neighborhoods, so attributing lower cardiac admissions directly to tree canopy seems tenuous.\n"
                                    "Dr. Cho: That's a fair methodological challenge, Professor, and our paper stops well short of claiming a simple one-way causal link. Having been matched across income deciles and baseline clinic access, however, our cohort still exhibited a fourteen-percent reduction in hypertension visits within two years of municipal park upgrades—among households that did not relocate.\n"
                                    "Reviewer: Interesting. Restricting the analysis to non-movers certainly tightens the inference. Even so, self-reported physical activity logs are notoriously noisy.\n"
                                    "Dr. Cho: Agreed—which is why we entered an explicit caveat on the mechanism. Whether the benefit stems primarily from brisk walking, cooler nighttime microclimates, or reduced traffic particulates remains inconclusive. What the empirical record does substantiate is that neighborhood greening yields measurable hospital savings even in middle- and lower-income wards."
                                ),
                                transcript_vi=(
                                    "Người phản biện (GS. Alvarez): Thưa Tiến sĩ Cho, dù bộ dữ liệu mười năm bao phủ bốn mươi quận của bà rất ấn tượng, chẳng phải ở đây có một biến nhiễu rành rành sao? Cư dân khá giả thường chuyển đến các khu phố nhiều cây xanh với tỷ lệ vượt trội, nên việc quy số ca nhập viện tim mạch thấp hơn trực tiếp cho độ phủ tán cây có vẻ khá mong manh.\n"
                                    "Tiến sĩ Cho: Đó là một chất vấn phương pháp luận xác đáng, thưa Giáo sư, và bài báo của chúng tôi hoàn toàn không đi xa tới mức khẳng định một quan hệ nhân quả một chiều đơn giản. Tuy nhiên, sau khi đã được đối sánh đồng bộ theo nhóm mười phần trăm thu nhập và khả năng tiếp cận phòng khám ban đầu, nhóm đối tượng theo dõi của chúng tôi vẫn ghi nhận mức giảm 14% số lượt khám tăng huyết áp trong vòng hai năm sau khi công viên khu phố được nâng cấp—tính riêng trên các hộ gia đình không hề chuyển chỗ ở.\n"
                                    "Người phản biện: Thú vị đấy. Việc giới hạn phân tích vào nhóm cư dân không chuyển nhà chắc chắn làm suy luận chặt chẽ hơn. Dù vậy, nhật ký vận động thể chất tự khai báo vốn nổi tiếng là nhiều nhiễu sai số.\n"
                                    "Tiến sĩ Cho: Tôi đồng ý—đó chính là lý do chúng tôi đã đưa vào một lưu ý giới hạn rõ ràng về cơ chế tác động. Việc lợi ích này bắt nguồn chủ yếu từ thói quen đi bộ nhanh, vi khí hậu ban đêm mát hơn hay giảm bụi mịn giao thông hiện vẫn chưa thể kết luận dứt khoát. Điều mà hồ sơ thực nghiệm thực sự chứng minh được là việc xanh hóa khu dân cư mang lại khoản tiết kiệm chi phí bệnh viện đo lường được ngay cả ở các phường thu nhập trung bình và thấp."
                                ),
                                key_expressions=[
                                    "a glaring confounding variable (một biến nhiễu/biến gây nhầm lẫn rõ rệt)",
                                    "our paper stops well short of claiming... (bài báo của chúng tôi dừng lại rất xa trước việc tuyên bố quá đà rằng...)",
                                    "Having been matched across income deciles... (phân từ hoàn thành bị động mô tả bước kiểm soát thống kê)",
                                    "entered an explicit caveat on the mechanism (đưa vào một lưu ý giới hạn rõ ràng về cơ chế)",
                                ],
                                listening_strategy="Phân biệt rõ 2 tầng trong câu trả lời cuối của Dr. Cho: (1) Điều gì bà thừa nhận là 'remains inconclusive' (cơ chế chính xác), và (2) Điều gì bà khẳng định dữ liệu thực nghiệm ĐÃ chứng minh ('What the empirical record does substantiate...').",
                            ),
                            "guided_practice": {
                                "title": "Tách bạch 'Phần thừa nhận giới hạn' và 'Phần bảo vệ cốt lõi'",
                                "steps": [
                                    "Bằng cách nào Dr. Cho hóa giải nghi ngờ 'người giàu tự chọn chuyển đến khu nhiều cây xanh' của GS. Alvarez?",
                                    "Vì sao việc thừa nhận cơ chế chi tiết 'remains inconclusive' lại làm tăng chứ không làm giảm độ tin cậy của kết luận cuối cùng?",
                                ],
                                "worked_example": "By tracking non-movers matched by income deciles, Dr. Cho neutralizes residential sorting bias while honestly hedging the exact biological pathway.",
                            },
                            "independent_practice": {
                                "title": "Luyện nói bảo vệ báo cáo trước câu hỏi về biến nhiễu (60–75 giây)",
                                "task": "Thu âm phần trả lời 60–75 giây khi người phản biện hỏi: 'Didn't your training cohort perform better simply because volunteers were already more motivated?' — dùng 'stops well short of claiming...' và 'Having been matched...'.",
                                "self_check": [
                                    "Phát âm rõ /ˈkæv.i.æt/ và /ɪmˈpɪr.ɪ.kəl/.",
                                    "Dùng trợ động từ nhấn mạnh 'does substantiate' ở câu chốt giống Dr. Cho.",
                                ],
                            },
                            "summary": [
                                "Cụm 'stop well short of claiming...' là lá chắn nhận thức luận cực mạnh giúp nhà nghiên cứu C1 tránh bẫy khái quát hóa quá mức.",
                                "Trợ động từ nhấn mạnh ('What the empirical record DOES substantiate is...') tạo tương phản sắc nét với phần đã rào đón trước đó.",
                            ],
                            "knowledge_connection": {
                                "previous": "Lắng nghe trực tiếp từ vựng chứng cứ và cấu trúc 'Having been V3' vận hành trong hỏi – đáp học thuật.",
                                "next": "Viết bài bình duyệt học thuật kết hợp Participle Clauses & Epistemic Hedging ở Bài 3.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U3.4] Tiến sĩ Cho đã kiểm soát biến nhiễu 'cư dân khá giả tự chuyển đến khu nhiều cây' bằng thiết kế phân tích nào?",
                                [
                                    "Đối sánh theo phân nhóm thu nhập/tiếp cận y tế và đo lường riêng trên các hộ gia đình không chuyển chỗ ở sau khi công viên nâng cấp.",
                                    "Chỉ thu thập phiếu khảo sát từ nhóm cư dân thu nhập cao vừa chuyển vào sinh sống quanh khu công viên trung tâm mới nâng cấp.",
                                    "Loại bỏ hoàn toàn hồ sơ thăm khám bệnh viện mười năm và chỉ dựa vào nhật ký đi bộ hằng ngày do cư dân tự ghi chép.",
                                    "Chỉ theo dõi chỉ số huyết áp tại một quận duy nhất trong hai tuần cao điểm mùa hè trước khi công bố kết luận tổng quát.",
                                ],
                                "Đối sánh theo phân nhóm thu nhập/tiếp cận y tế và đo lường riêng trên các hộ gia đình không chuyển chỗ ở sau khi công viên nâng cấp.",
                                "Dr. Cho nêu rõ: 'Having been matched across income deciles and baseline clinic access... among households that did not relocate.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C1 U3.4] Yếu tố nào được Tiến sĩ Cho thẳng thắn thừa nhận là vẫn 'inconclusive' (chưa ngã ngũ)?",
                                [
                                    "Tỷ trọng đóng góp chính xác giữa việc đi bộ, nhiệt độ đêm mát hơn hay giảm bụi mịn trong cơ chế tạo ra lợi ích sức khỏe.",
                                    "Việc liệu số lượt khám tăng huyết áp có giảm ở các phường thu nhập trung bình và thấp hay không.",
                                    "Tổng số lượng quận nội đô và ngoại ô được đưa vào bộ dữ liệu y tế mười năm của nhóm nghiên cứu thực địa.",
                                    "Việc liệu nhật ký đi bộ tự khai báo của cư dân có đạt độ chính xác tuyệt đối không sai số đo lường nào hay không.",
                                ],
                                "Tỷ trọng đóng góp chính xác giữa việc đi bộ, nhiệt độ đêm mát hơn hay giảm bụi mịn trong cơ chế tạo ra lợi ích sức khỏe.",
                                "Bà nói rõ: 'Whether the benefit stems primarily from brisk walking, cooler nighttime microclimates, or reduced traffic particulates remains inconclusive.'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C1 U3.4] Đúng hay Sai: Cụm 'our paper stops well short of claiming a simple one-way causal link' có nghĩa là bài báo khẳng định chắc chắn mối quan hệ nhân quả một chiều tuyệt đối.",
                                False,
                                "Sai — 'stop well short of doing X' có nghĩa là dừng lại rất xa trước X (tức là KHÔNG tuyên bố quá đà như vậy).",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-l02-participle-clauses-hedging",
                        "title": "Bài 3.5: Thực hành Viết & Nói Học thuật C1 — Mệnh đề Phân từ & Hedging trong Đánh giá Nghiên cứu",
                        "skill_focus": "writing",
                        "objective": "Rút gọn mệnh đề trạng ngữ bằng V-ing/V3/Having been V3 đồng chủ ngữ, dùng Epistemic Hedging chuẩn xác trong đoạn tổng thuật phê bình nghiên cứu (190–230 từ) và trình bày miệng 90 giây.",
                        "estimated_minutes": 28,
                        "content": {
                            "learning_objectives": [
                                "Viết đoạn đánh giá nghiên cứu (Critical Research Appraisal, 190–230 từ) không mắc lỗi dangling participle và không khẳng định vượt quá dữ liệu.",
                                "Trình bày tóm tắt miệng 90 giây phân tầng rõ: (1) Thiết kế & Phát hiện sơ bộ, (2) Giới hạn phương pháp luận (caveats), (3) Khuyến nghị thận trọng.",
                            ],
                            "introduction": "Bài thực hành tổng hợp Unit 3 (đồng thời nâng cấp toàn diện bài học cốt lõi về Participle Clauses & Academic Hedging) rèn cho bạn phong cách viết nghiên cứu chuẩn quốc tế: câu văn cô đọng nhờ phân từ, lập luận chặt chẽ nhờ rào đón đúng mức.",
                            "vocabulary": [
                                {
                                    "word": "preliminary",
                                    "reading": "/prɪˈlɪm.ə.ner.i/",
                                    "pos": "adjective",
                                    "meaning": "sơ bộ, bước đầu (cần nghiên cứu sâu hơn để xác nhận)",
                                    "example": "Preliminary evidence suggests a moderate correlation between sleep regularity and exam recall.",
                                    "example_vi": "Bằng chứng sơ bộ gợi ý mối tương quan vừa phải giữa độ đều đặn giấc ngủ và khả năng nhớ bài thi.",
                                    "collocations": ["preliminary findings/evidence", "preliminary inquiry"],
                                    "context": "Từ khóa mở đầu hoàn hảo khi báo cáo kết quả giai đoạn đầu.",
                                    "common_mistake": "Kết hợp mâu thuẫn 'Preliminary evidence proves beyond doubt...' (sơ bộ thì không thể chứng minh tuyệt đối!).",
                                },
                                {
                                    "word": "confounding",
                                    "reading": "/kənˈfaʊn.dɪŋ/",
                                    "pos": "adjective",
                                    "meaning": "gây nhiễu, làm lẫn lộn nguyên nhân thực sự trong thống kê",
                                    "example": "Unmeasured household tutoring acted as a confounding factor in the literacy study.",
                                    "example_vi": "Việc học thêm tại nhà không được đo lường đã đóng vai trò nhân tố gây nhiễu trong nghiên cứu năng lực đọc viết.",
                                    "collocations": ["confounding variable/factor", "control for confounding effects"],
                                    "context": "Thuật ngữ chuẩn mực trong phân tích dữ liệu và kinh tế lượng C1.",
                                    "common_mistake": "Nhầm với 'confusing' (gây bối rối cảm xúc thông thường).",
                                },
                            ],
                            "grammar": [
                                {
                                    "title": "Hệ thống Kiểm soát Dangling Participle & Academic Hedging C1",
                                    "formula": "V-ing / V3 / Having + V3 / Having been + V3, S (đồng chủ thể) + V  |  With + N1 + V-ing/V3, S2 + V  |  Hedging: appear to indicate / may well reflect / insofar as",
                                    "usage": "Nén mệnh đề phương pháp ('After the survey was translated and validated -> Having been translated and validated, the survey...') đồng thời giữ lập luận chính xác về mặt nhận thức luận.",
                                    "examples": [
                                        "Having reviewed the transcripts, the committee issued three guarded recommendations.",
                                        "Designed for low-bandwidth regions, the learning platform loads in under two seconds.",
                                        "The data appear to indicate a gradual shift in commuter habits, insofar as fuel prices remained elevated.",
                                    ],
                                    "common_mistakes": [
                                        "Sai (Dangling participle): 'Having analyzed the dataset, a clear pattern emerged.' -> ✓ 'Having analyzed the dataset, the researchers identified a clear pattern.'",
                                        "Sai (Overclaiming): 'This small survey proves remote learning destroys focus everywhere.' -> ✓ 'These preliminary findings suggest remote formats may reduce sustained focus among younger cohorts.'",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Trình bày miệng 90 giây đánh giá một báo cáo thử nghiệm EdTech",
                                "scenario": "Hội đồng học thuật hỏi ý kiến bạn về một báo cáo của nhà cung cấp tuyên bố ứng dụng học từ vựng mới của họ 'tăng gấp đôi điểm thi cho mọi sinh viên' dựa trên khảo sát 60 tình nguyện viên trong 3 tuần.",
                                "sample_dialogue": [
                                    "Dean: The vendor's white paper claims their app doubles vocabulary retention across the board. Should we sign a three-year campus license?",
                                    "You: I'd urge caution before committing to a multi-year contract. Conducted over just three weeks with sixty self-selected volunteers, the vendor's pilot stops well short of demonstrating durable campus-wide gains. With highly motivated students opting into the trial voluntarily, selection bias cannot entirely be ruled out. While the interface offers a plausible boost to short-term recall, long-term retention remains inconclusive. What I recommend is running an independent semester-long pilot across two mandatory foundation courses—with one clear caveat in the contract tying renewal to audited exam outcomes.",
                                ],
                                "useful_phrases": [
                                    "Conducted over just [duration] with [sample], the study stops well short of...",
                                    "With [group] opting in voluntarily, selection bias cannot be ruled out.",
                                    "While [X] offers a plausible boost to..., [Y] remains inconclusive.",
                                ],
                                "pronunciation_focus": "Ngắt nhịp rõ ở dấu phẩy kết thúc cụm phân từ đầu câu ('Conducted over just three weeks with sixty volunteers, [pause] the vendor's pilot...') để người nghe phân tách rõ bối cảnh phương pháp và nhận định chính.",
                            },
                            "writing": {
                                "prompt": "Viết một đoạn Đánh giá Phê bình Nghiên cứu (Critical Research Appraisal, 190–230 từ) nhận xét một nghiên cứu thí điểm về giáo dục, y tế hoặc năng suất làm việc có kết quả ban đầu tích cực nhưng tồn tại giới hạn mẫu và thời gian theo dõi.",
                                "word_count_target": "190–230 từ",
                                "instructions": "Sử dụng ít nhất: (1) 2 mệnh đề phân từ (V3 / Having + V3 / Having been + V3) đồng chủ ngữ chuẩn xác, (2) 1 cấu trúc 'With + Noun + V-ing/V3', (3) 2 biểu đạt Epistemic Hedging (appear to suggest, cannot be ruled out, insofar as, stops short of) và (4) 3 từ vựng Unit 3 (preliminary, plausible, caveat, extrapolate, tenuous, inconclusive).",
                                "sample_answer": (
                                    "Having been conducted across four metropolitan high schools over a six-week term, the ministry's pilot study on AI-assisted essay feedback reports encouraging gains in drafting speed. "
                                    "Students assigned to the automated coaching tool submitted revisions thirty percent faster than peers in the control group. "
                                    "Taken at face value, these preliminary findings appear to suggest that automated hints could substantially ease teacher grading workloads.\n\n"
                                    "Several methodological caveats, however, caution against extrapolating these gains nationwide. "
                                    "Recruited from top-tier magnet programs, participating teachers already possessed strong digital pedagogy skills that may not reflect under-resourced rural districts. "
                                    "Furthermore, with final essays graded solely on structural mechanics rather than argumentative depth, a confounding trade-off between speed and critical originality cannot entirely be ruled out. "
                                    "Whether faster drafting translates into durable analytical competence therefore remains inconclusive.\n\n"
                                    "While automated feedback offers a plausible complement to classroom instruction, policy adoption should proceed incrementally—insofar as Phase-Two trials verify long-term learning across diverse student cohorts. Having already observed uneven retention between self-directed undergraduates and struggling freshmen, administrators would be wise to treat early engagement gains as provisional rather than conclusive. Transparent quarterly reporting on comprehension durability—not merely platform click rates—should therefore remain a prerequisite for any broader institutional rollout."
                                ),
                                "rubric": [
                                    "Điểm mạnh về Cú pháp Phân từ C1: Mọi mệnh đề phân từ ('Having been conducted...', 'Recruited from...') đều khớp 100% với chủ ngữ mệnh đề chính và dùng chuẩn 'With + N + V3'; cần cải thiện ngay nếu còn bất kỳ lỗi dangling participle nào.",
                                    "Điểm mạnh về Rào đón Khoa học (Hedging): Phân tách rạch ròi giữa dữ liệu quan sát được và suy luận còn bỏ ngỏ; cần cải thiện nếu dùng từ tuyệt đối ('proves', 'obviously', 'never') hoặc chồng quá nhiều từ rào đón rườm rà.",
                                    "Điểm mạnh về Lập luận Phương pháp luận: Chỉ ra cụ thể biến nhiễu/giới hạn mẫu và đề xuất điều kiện kiểm chứng tiếp theo hợp lý.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra đồng chủ ngữ trên cả 3 cụm phân từ của bài mẫu",
                                "steps": [
                                    "Kiểm tra câu 1 đoạn 1: 'Having been conducted..., the ministry's pilot study...' -> chủ ngữ là 'pilot study' (được tiến hành) -> ĐÚNG.",
                                    "Kiểm tra câu 2 đoạn 2: 'Recruited from..., participating teachers...' -> chủ ngữ là 'participating teachers' (được tuyển chọn) -> ĐÚNG. Câu 3 đoạn 2: 'with final essays graded...' -> cụm tuyệt đối có chủ ngữ riêng 'final essays' -> ĐÚNG.",
                                ],
                                "worked_example": "Zero dangling modifiers + balanced epistemic hedging ('appear to suggest', 'cannot entirely be ruled out', 'insofar as').",
                            },
                            "independent_practice": {
                                "title": "Viết bài bình duyệt 190–230 từ & Tự kiểm lỗi phân từ treo",
                                "task": "Viết bài đánh giá 190–230 từ cho một báo cáo thực tế trong ngành của bạn, sau đó gạch chân từng mệnh đề phân từ để kiểm chứng chủ ngữ ngay sau dấu phẩy và đối chiếu rubric.",
                                "self_check": [
                                    "0 lỗi dangling participle.",
                                    "Có ít nhất 3 từ vựng nhận thức luận của Unit 3 dùng đúng ngữ cảnh.",
                                ],
                            },
                            "summary": [
                                "Hoàn thành Unit 3: tích hợp nhuần nhuyễn từ vựng đánh giá chứng cứ, phân từ nâng cao không lỗi chủ ngữ treo và hệ thống hedging học thuật chuẩn C1.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp các kỹ năng từ Bài 3.1 đến Bài 3.4 vào định dạng viết bình duyệt học thuật.",
                                "next": "Làm Unit 3 Assessment trước khi bước sang Unit 4: Ngụy biện Nhân quả, Liên từ Nhượng bộ Cấp cao (Notwithstanding / For all) & Phản chứng.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U3.5] Chọn câu KHÔNG mắc lỗi phân từ treo (dangling participle):",
                                [
                                    "Having analyzed the longitudinal dataset, the researchers identified a seasonal pattern.",
                                    "Having analyzed the longitudinal dataset, a clear seasonal pattern emerged.",
                                    "Walking through the clinical ward, the noise levels startled the auditor.",
                                    "Written in dense legalese, readers struggled to interpret the statute.",
                                ],
                                "Having analyzed the longitudinal dataset, the researchers identified a clear pattern." if False else "Having analyzed the longitudinal dataset, the researchers identified a seasonal pattern.",
                                "Chủ ngữ của mệnh đề chính ('the researchers') phải chính là chủ thể thực hiện hành động 'Having analyzed'.",
                                "grammar_practice",
                            ),
                            _mcq(
                                "[C1 U3.5] Câu nào sử dụng academic hedging phù hợp nhất cho báo cáo nghiên cứu bậc C1?",
                                [
                                    "Preliminary findings suggest that asynchronous modules may reduce sustained focus among younger cohorts.",
                                    "Asynchronous remote learning always destroys every single student's sustained concentration from the very first week.",
                                    "Everybody in higher education obviously knows that recorded online classes fail completely across all age groups.",
                                    "It might possibly maybe perhaps seem to somewhat reduce focus a little bit.",
                                ],
                                "Preliminary findings suggest that asynchronous modules may reduce sustained focus among younger cohorts.",
                                "Kết hợp chuẩn mực 'Preliminary findings suggest', modal 'may' và giới hạn phạm vi 'among younger cohorts' — khách quan mà không rườm rà.",
                                "multiple_choice",
                            ),
                            _fill(
                                "[C1 U3.5] Chia dạng phân từ đúng của 'Design' để mở đầu câu bị động rút gọn: '___ for low-bandwidth rural clinics, the diagnostic portal loads in under two seconds.'",
                                ["Designed"],
                                "Chủ ngữ 'the diagnostic portal' mang nghĩa bị động ('Được thiết kế cho...') -> dùng quá khứ phân từ 'Designed'.",
                                hint="Quá khứ phân từ (V3) viết hoa chữ đầu của 'design'",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C1 Unit 3 Assessment] Chọn câu hoàn chỉnh đúng ngữ pháp và lô-gic học thuật C1:",
                        [
                            "Having been calibrated against satellite sensors, the coastal buoys provided reliable tide forecasts.",
                            "Having calibrated against satellite sensors, the coastal buoys provided reliable tide forecasts.",
                            "With tide forecasts were reliable, the coastal buoys calibrated satellite sensors.",
                            "Having been calibrated against satellite sensors, meteorologists trusted the coastal buoys.",
                        ],
                        "Having been calibrated against satellite sensors, the coastal buoys provided reliable tide forecasts.",
                        "Phao đo biển ('the coastal buoys') ĐƯỢC hiệu chuẩn xong trước đó -> cần bị động 'Having been calibrated' và chủ ngữ sau dấu phẩy phải chính là 'the coastal buoys'.",
                    ),
                    _fill(
                        "[C1 Unit 3 Assessment] Điền động từ học thuật (ngoại suy từ mẫu nhỏ ra phạm vi rộng): 'Analysts warned against attempting to ___ national consumer sentiment from a three-day urban poll.'",
                        ["extrapolate"],
                        "'extrapolate X from Y' = ngoại suy xu hướng lớn từ tập dữ liệu giới hạn.",
                        hint="Động từ 11 chữ cái bắt đầu bằng 'extrap...'",
                    ),
                    _tf(
                        "[C1 Unit 3 Assessment] Đúng hay Sai: Cụm 'With enrolment figures declining for three consecutive years, the faculty merged two overlapping seminars.' hoàn toàn chuẩn ngữ pháp C1 dù hai vế có chủ ngữ khác nhau.",
                        True,
                        "Đúng — cấu trúc tuyệt đối 'With + Noun + V-ing' được thiết kế chính xác để nêu bối cảnh/nguyên nhân có chủ thể riêng mà không gây lỗi dangling participle.",
                    ),
                    _order(
                        "[C1 Unit 3 Assessment] Sắp xếp các cụm thành câu rào đón khoa học chuẩn C1:",
                        ["Reverse causality", "cannot entirely", "be ruled out", "given the short", "observation window."],
                        "'cannot entirely be ruled out' = không thể loại trừ hoàn toàn (cấu trúc hedging học thuật tiêu biểu).",
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 4: EVALUATING METHODOLOGY, CAUSAL FALLACIES & COUNTER-EVIDENCE
            # -----------------------------------------------------------------
            {
                "title": "Unit 4: Evaluating Methodology, Causal Fallacies & Counter-Evidence",
                "description": "Từ vựng mổ xẻ lỗ hổng lập luận và các cấu trúc nhượng bộ – đối lập bậc cao (Notwithstanding, For all, Be that as it may, Much less).",
                "lessons": [
                    {
                        "slug": "en-c1-u4-l1-methodology-critique-vocab",
                        "title": "Bài 4.1: Từ vựng Phản biện Phương pháp luận & Phản chứng (Methodological Rigor)",
                        "skill_focus": "vocabulary",
                        "objective": "Vận dụng chính xác 6 từ/cụm từ phê bình học thuật C1 (spurious, refute, skew, counterintuitive, anomaly, robustness) đúng ngữ cảnh phân tích.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Sử dụng chuẩn xác 6 mục từ vựng phê bình lập luận C1: spurious, counterintuitive, skew, refute, anomaly, robustness.",
                                "Phân biệt rõ 'refute' (bác bỏ bằng bằng chứng chứng minh sai) với 'deny/reject' (chỉ phủ nhận hoặc từ chối không kèm chứng minh).",
                            ],
                            "introduction": "Khi phản biện một báo cáo ở trình độ C1, việc chỉ ra một tương quan là giả tạo ('spurious correlation') hay tập mẫu bị làm lệch ('skewed sample') tạo sức thuyết phục gấp bội so với những nhận xét chung chung như 'the numbers are wrong'.",
                            "vocabulary": [
                                {
                                    "word": "spurious",
                                    "reading": "/ˈspjʊr.i.əs/",
                                    "pos": "adjective",
                                    "meaning": "giả tạo, bề ngoài có vẻ liên quan nhưng thực chất không có quan hệ nhân quả hay giá trị thật",
                                    "example": "Ice-cream sales and drowning rates show a classic spurious correlation driven by summer heat.",
                                    "example_vi": "Doanh số kem và tỷ lệ đuối nước cho thấy một tương quan giả tạo kinh điển vốn do nắng nóng mùa hè tạo ra.",
                                    "collocations": ["spurious correlation", "spurious reasoning/argument"],
                                    "context": "Thuật ngữ vàng trong thống kê, kinh tế học và tranh luận chính sách C1.",
                                    "common_mistake": "Nhầm với 'curious' hoặc phát âm sai âm đầu /spjʊr-/.",
                                },
                                {
                                    "word": "refute",
                                    "reading": "/rɪˈfjuːt/",
                                    "pos": "verb",
                                    "meaning": "bác bỏ hoàn toàn (một luận điểm) bằng cách chứng minh nó sai bằng bằng chứng",
                                    "example": "Archival payroll records decisively refuted the claim that wages had stagnated prior to 2018.",
                                    "example_vi": "Hồ sơ bảng lương lưu trữ đã bác bỏ dứt khoát nhận định rằng tiền lương bị đình trệ trước năm 2018.",
                                    "collocations": ["decisively refute a claim", "irrefutable evidence"],
                                    "context": "Trong tiếng Anh học thuật chuẩn C1–C2, 'refute' đòi hỏi CÓ BẰNG CHỨNG chứng minh sai; nếu chỉ nói 'tôi không làm' mà không có chứng cứ thì dùng 'deny' hoặc 'rebut/dispute'.",
                                    "common_mistake": "Dùng 'The suspect refuted the accusation without offering any alibi' -> ✓ phải dùng 'denied'!",
                                    "confusable_with": "deny (phủ nhận, chưa chắc có bằng chứng chứng minh sai)",
                                },
                                {
                                    "word": "skew",
                                    "reading": "/skjuː/",
                                    "pos": "verb / noun",
                                    "meaning": "làm lệch, bóp méo (phân phối thống kê, kết quả khảo sát, góc nhìn)",
                                    "example": "A handful of billionaire households can severely skew a district's mean income upward.",
                                    "example_vi": "Chỉ một vài hộ gia đình tỷ phú cũng có thể kéo lệch đáng kể mức thu nhập trung bình cộng của cả quận lên cao.",
                                    "collocations": ["skew the results/distribution", "heavily skewed toward"],
                                    "context": "Giải thích lý do chuyên gia C1 thường đối chiếu 'median' (trung vị) thay vì chỉ nhìn 'mean' (trung bình cộng).",
                                    "common_mistake": "Dùng giới từ 'skewed into' thay vì 'skewed toward + group/direction'.",
                                },
                                {
                                    "word": "counterintuitive",
                                    "reading": "/ˌkaʊn.tɚ.ɪnˈtuː.ɪ.tɪv/",
                                    "pos": "adjective",
                                    "meaning": "ngược với trực giác thông thường (nhưng lại đúng trên thực tế)",
                                    "example": "Adding highway lanes yields a counterintuitive outcome: congestion often returns within three years.",
                                    "example_vi": "Mở thêm làn cao tốc mang lại một kết quả ngược trực giác: ùn tắc thường quay trở lại chỉ trong vòng ba năm.",
                                    "collocations": ["a counterintuitive finding", "seemingly counterintuitive"],
                                    "context": "Khác với 'illogical' (phi logic): một hiện tượng 'counterintuitive' hoàn toàn có logic khoa học, chỉ trái với cảm tính ban đầu.",
                                    "common_mistake": "Đánh đồng 'counterintuitive' với 'wrong/absurd'.",
                                },
                                {
                                    "word": "anomaly",
                                    "reading": "/əˈnɑː.mə.li/",
                                    "pos": "noun",
                                    "meaning": "điểm dị thường, hiện tượng chệch khỏi quy luật chung",
                                    "example": "Rather than dismissing the April dip as a statistical anomaly, engineers traced it to a sensor fault.",
                                    "example_vi": "Thay vì gạt bỏ cú sụt giảm tháng Tư như một dị thường thống kê, các kỹ sư đã lần ra nguyên nhân từ lỗi cảm biến.",
                                    "collocations": ["statistical anomaly", "anomalous reading"],
                                    "context": "Tính từ là 'anomalous' (/əˈnɑː.mə.ləs/).",
                                    "common_mistake": "Phát âm sai trọng âm; trọng âm rơi vào âm thứ 2: a-NOM-a-ly.",
                                },
                                {
                                    "word": "robustness",
                                    "reading": "/roʊˈbʌst.nəs/",
                                    "pos": "noun",
                                    "meaning": "độ vững chắc, khả năng giữ nguyên tính đúng đắn của mô hình/hệ thống dưới nhiều biến động",
                                    "example": "Sensitivity checks confirmed the robustness of our estimates across five alternative models.",
                                    "example_vi": "Các phép kiểm tra độ nhạy đã xác nhận độ vững chắc của ước lượng qua năm mô hình thay thế.",
                                    "collocations": ["robustness check", "methodological robustness"],
                                    "context": "Tiêu chuẩn đánh giá chất lượng mô hình nghiên cứu và kỹ thuật hệ thống ở bậc C1.",
                                    "common_mistake": "Dùng 'strengthness' (từ không tồn tại) thay vì 'robustness'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân biệt 'refute' vs. 'deny' và 'counterintuitive' vs. 'spurious'",
                                "steps": [
                                    "Chọn động từ chuẩn học thuật: (1) 'DNA tests ___ the prosecutor's theory.' -> refuted (có bằng chứng chứng minh sai). (2) 'The spokesperson ___ rumors of a resignation.' -> denied.",
                                    "Giải thích vì sao hiện tượng 'mở thêm làn đường lại gây tắc đường' (induced demand) là 'counterintuitive' chứ không phải 'spurious'.",
                                ],
                                "worked_example": "Outlier salaries skewed the mean, creating a spurious impression of broad prosperity that median tax records quickly refuted.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu phân tích sai lệch thống kê",
                                "task": "Viết 3 câu giải thích vì sao một bảng xếp hạng hoặc thống kê truyền thông dễ gây hiểu nhầm, sử dụng 'skew', 'spurious', và 'refute' (hoặc 'counterintuitive').",
                                "self_check": [
                                    "Chỉ dùng 'refute' khi chủ ngữ đưa ra bằng chứng bác bỏ thực chất.",
                                    "Dùng đúng 'skewed toward' khi nói về mẫu bị lệch về một nhóm.",
                                ],
                            },
                            "summary": [
                                "6 từ vựng phê bình phương pháp luận C1: spurious (tương quan giả), refute (bác bỏ bằng chứng cứ, khác deny), skew (làm lệch phân phối), counterintuitive (ngược trực giác nhưng có thật), anomaly, robustness.",
                            ],
                            "knowledge_connection": {
                                "previous": "Bổ sung sắc bén cho nhóm từ nhận thức luận ở Bài 3.1 để hoàn thiện bộ công cụ phân tích chứng cứ.",
                                "next": "Ghép nối với các cấu trúc Nhượng bộ & Phủ định tăng cấp C1 (Notwithstanding, For all, Be that as it may, Much less) ở Bài 4.2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U4.1] Chọn động từ đúng chuẩn học thuật C1 (bác bỏ dứt khoát bằng bằng chứng thực tế): 'Controlled wind-tunnel measurements ___ the manufacturer's claim regarding drag reduction.'",
                                ["refuted", "denied", "declined", "abstained"],
                                "refuted",
                                "'refute' = chứng minh một nhận định là sai bằng bằng chứng thực nghiệm cụ thể ('wind-tunnel measurements').",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C1 U4.1] Điền tính từ chỉ mối tương quan giả tạo (không có quan hệ nhân quả thật): 'Treating coincidental market trends as cause and effect leads to ___ conclusions.'",
                                ["spurious"],
                                "'spurious correlation/conclusions' = mối tương quan hoặc kết luận giả tạo, thiếu căn cứ nhân quả.",
                                hint="Tính từ 8 chữ cái bắt đầu bằng 'spur...'",
                            ),
                            _mcq(
                                "[C1 U4.1] Hiện tượng nào dưới đây được mô tả chính xác nhất bằng tính từ 'counterintuitive'?",
                                [
                                    "Một kết quả đi ngược dự đoán cảm tính ban đầu nhưng hoàn toàn giải thích được bằng cơ chế thực nghiệm.",
                                    "Một sai sót số học đơn thuần trong bảng thống kê tài chính phát sinh do lỗi nhập liệu hoặc đánh máy.",
                                    "Một tin đồn truyền thông vô căn cứ đã bị toàn bộ các phòng thí nghiệm độc lập bác bỏ ngay khi kiểm chứng.",
                                    "Một khảo sát thị trường nhỏ lẻ chỉ phỏng vấn đúng hai thành viên trong cùng một hộ gia đình rồi khái quát hóa.",
                                ],
                                "Một kết quả đi ngược dự đoán cảm tính ban đầu nhưng hoàn toàn giải thích được bằng cơ chế thực nghiệm.",
                                "'counterintuitive' = trái với trực giác thông thường nhưng lại có cơ sở thực tế (khác với 'illogical' hay 'false').",
                                "vocabulary_practice",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u4-l2-advanced-concession-escalation-patterns",
                        "title": "Bài 4.2: Liên từ Nhượng bộ & Tăng cấp C1 (Notwithstanding, For all, Be that as it may, Much less)",
                        "skill_focus": "grammar",
                        "objective": "Sử dụng chuẩn xác các cấu trúc nhượng bộ trang trọng ('Notwithstanding', 'For all + Noun', 'Be that as it may', 'Adj/Adv + as/though + S + V') và phủ định tăng cấp ('much less / still less') ở trình độ C1.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Vận dụng đúng 'Notwithstanding + Noun phrase' (đứng trước hoặc đứng SAU cụm danh từ!) và 'For all + Noun phrase' (= Despite).",
                                "Đảo tính từ/trạng từ lên đầu mệnh đề nhượng bộ: 'Compelling though the anecdote may seem, ...' (phân biệt rõ với 'Although'!).",
                                "Sử dụng 'much less / still less / let alone' để tăng cấp lập luận phủ định một cách sắc bén.",
                            ],
                            "introduction": "Nếu ở B2 bạn đã làm chủ 'Although' và 'Despite', thì ở C1 bạn mở rộng biên độ phong cách sang những cấu trúc giàu nhịp điệu học thuật và báo chí cao cấp: đảo tính từ lên trước 'though/as', dùng 'Notwithstanding' trong văn bản chính sách, và bồi thêm đòn phủ định tăng cấp bằng 'much less'.",
                            "grammar": [
                                {
                                    "title": "1. Nhượng bộ Bậc cao: Fronted Adjective + as/though, Notwithstanding, For all & Be that as it may",
                                    "formula": "Adj/Adv + as / though + S + V, S + V  |  Notwithstanding + Noun phrase (hoặc Noun phrase + notwithstanding)  |  For all + Noun phrase (= Despite)  |  Clause 1. Be that as it may, Clause 2.",
                                    "usage": "'Fronted Adj + though/as' đặt ngay phẩm chất được thừa nhận lên chữ đầu tiên của câu để tạo tương phản mạnh. 'Notwithstanding' dùng trong pháp lý/học thuật (đặc biệt có thể đứng SAU danh từ: 'These caveats notwithstanding, ...'). 'For all' dùng rất tự nhiên trong xã luận ('For all its elegance, the model fails...'). 'Be that as it may' (= Dù điều đó có đúng đi nữa) chuyển đoạn cực kỳ lịch lãm.",
                                    "examples": [
                                        "Plausible though the hypothesis sounded, subsequent trials failed to replicate it.",
                                        "These methodological caveats notwithstanding, the dataset remains the most comprehensive to date.",
                                        "For all its rhetorical polish, the white paper omits baseline cost comparisons.",
                                        "Early adopters love the prototype. Be that as it may, unit economics remain unsustainable.",
                                    ],
                                    "common_mistakes": [
                                        "Sai: 'Plausible although the hypothesis sounded...' -> ✓ Cấu trúc đảo tính từ lên đầu CHỈ đi với 'though' hoặc 'as', TUYỆT ĐỐI KHÔNG dùng 'although'!",
                                        "Sai: 'For all it was expensive...' -> ✓ 'For all' là cụm giới từ, phải đi với cụm danh từ ('For all its cost / For all the expense...').",
                                    ],
                                },
                                {
                                    "title": "2. Phủ định Tăng cấp (Negative Escalation: much less / still less / let alone)",
                                    "formula": "Negative Clause (cannot even do A), much less / still less / let alone + [do B — việc còn khó/xa vời hơn A]",
                                    "usage": "Nhấn mạnh rằng ngay cả yêu cầu cơ bản A còn chưa đạt được, huống hồ là yêu cầu cao hơn B. Giữ song song từ loại giữa A và B!",
                                    "examples": [
                                        "The sensor could scarcely detect major tremors, much less isolate micro-vibrations.",
                                        "Few municipalities possess audited emissions baselines, still less enforceable reduction Mechanisms.",
                                    ],
                                    "common_mistakes": [
                                        "Đặt ngược thứ tự tăng cấp (đặt việc khó trước, việc dễ sau 'much less') làm gãy logic câu.",
                                        "Dùng 'much less' sau một mệnh đề khẳng định thuần túy không có yếu tố phủ định/hạn chế ('few, scarcely, rarely, not').",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Biến đổi câu nhượng bộ B2 sang 3 phong cách C1",
                                "steps": [
                                    "Câu gốc B2: 'Although the correlation looks striking, it is statistically spurious.' -> Chuyển sang Fronted Adj: 'Striking though the correlation looks, it is statistically spurious.'",
                                    "Câu gốc B2: 'Despite these limitations, the archive is invaluable.' -> Chuyển sang post-positioned Notwithstanding: 'These limitations notwithstanding, the archive is invaluable.'",
                                ],
                                "worked_example": "For all its media acclaim, the app could barely parse standard prose, much less evaluate academic argumentation.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu phản biện sắc bén dùng cấu trúc C1",
                                "task": "Viết 3 câu đánh giá một sản phẩm hoặc chính sách: (1) dùng 'Adj + though + S + V', (2) dùng '... notwithstanding,' hoặc 'For all its...', (3) dùng 'much less' sau mệnh đề phủ định.",
                                "self_check": [
                                    "Không bao giờ đặt 'although' sau tính từ đảo lên đầu câu.",
                                    "Đảm bảo vế sau 'much less' song song cấu trúc ngữ pháp và có mức độ khó/cao hơn vế trước.",
                                ],
                            },
                            "summary": [
                                "Đảo tính từ nhượng bộ chỉ dùng 'Adj + as/though + S + V' (không dùng 'although').",
                                "'Notwithstanding' linh hoạt đứng trước hoặc sau cụm danh từ; 'For all + Noun phrase' tương đương 'Despite' với sắc thái bình luận sắc sảo.",
                                "'much less / still less' bồi thêm tầng phủ định cho yêu cầu cao hơn sau một mệnh đề phủ định/hạn chế.",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp hệ thống nhượng bộ từ Unit 9 của B2 (Although/Despite/Albeit) lên tầng tu từ học thuật C1.",
                                "next": "Đọc hiểu bài phân tích về bẫy dữ liệu lớn (Big Data Hubris) vận dụng trực tiếp các cấu trúc này ở Bài 4.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U4.2] Chọn câu đảo tính từ nhượng bộ ĐÚNG chuẩn ngữ pháp C1:",
                                [
                                    "Counterintuitive though the traffic findings may appear, three independent cities replicated them.",
                                    "Counterintuitive although the traffic findings may appear, three independent cities replicated them.",
                                    "Counterintuitive despite the traffic findings may appear, three independent cities replicated them.",
                                    "Though counterintuitive may appear the traffic findings, three cities replicated them.",
                                ],
                                "Counterintuitive though the traffic findings may appear, three independent cities replicated them.",
                                "Khi đảo tính từ lên đầu mệnh đề nhượng bộ, chỉ được dùng 'though' hoặc 'as' ('Counterintuitive though/as S + V'), không dùng 'although' hay 'despite'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C1 U4.2] Điền giới từ trang trọng (15 chữ cái, có thể đứng SAU cụm danh từ để mang nghĩa 'Bất chấp những lưu ý này'): 'These methodological caveats ___, the longitudinal cohort offers rare insights.'",
                                ["notwithstanding"],
                                "'These caveats notwithstanding' (= Notwithstanding these caveats) là cấu trúc nhượng bộ hậu vị đặc trưng của văn viết C1–C2.",
                                hint="Từ ghép bắt đầu bằng 'notwith...'",
                            ),
                            _order(
                                "[C1 U4.2] Sắp xếp các cụm thành câu phủ định tăng cấp chuẩn logic với 'much less':",
                                ["The prototype", "could scarcely", "transcribe clean audio,", "much less", "handle overlapping", "accents."],
                                "Mệnh đề đầu có trạng từ hạn chế 'scarcely' (việc dễ: chép lời âm thanh sạch), theo sau là 'much less' + việc khó hơn ('handle overlapping accents').",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u4-l3-big-data-fallacies-reading",
                        "title": "Bài 4.3: Đọc sâu Phản biện Dữ liệu — The Fallacy of 'Big Data Speaks for Itself'",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài tiểu luận học thuật C1 (~275 từ) phê bình ảo tưởng 'dữ liệu lớn không cần giả thuyết', giải mã lập luận xoay quanh survivorship bias và sampling skew.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt rõ 'kích thước mẫu lớn (N lớn)' với 'tính đại diện của mẫu (representativeness)' trong lập luận thống kê.",
                                "Phân tích ví dụ thực tế về ứng dụng báo ổ gà bằng smartphone để chỉ ra cơ chế làm lệch phân bổ ngân sách công.",
                            ],
                            "introduction": "Nhiều người lầm tưởng rằng một bộ dữ liệu có mười triệu dòng tự động đáng tin hơn một khảo sát có hai nghìn người. Bài đọc C1 dưới đây chứng minh điều ngược lại: khi kênh thu thập bị lệch, việc nhân quy mô dữ liệu lên hàng triệu lần chỉ phóng đại sai số dưới lớp vỏ hào nhoáng của độ chính xác thập phân.",
                            "reading": {
                                "title": "Millions of Rows, Still Blind: Why Volume Cannot Rescue a Skewed Sample",
                                "passage": (
                                    "For all the enthusiasm surrounding municipal 'smart-city' dashboards, bigger datasets do not automatically yield truer diagnostics. "
                                    "A persistent fallacy in contemporary analytics is the belief that sheer volume—millions of passive sensor pings—renders traditional sampling theory obsolete. "
                                    "Impressive though ten-million-row tables look in executive briefings, big data can amplify systemic blind spots whenever data generation itself is unevenly distributed.\n\n"
                                    "Consider a metropolitan transport agency that deployed a smartphone accelerometer app to detect potholes automatically as motorists drove across town. "
                                    "Within weeks, millions of vibration alerts poured in, prompting officials to hail an objective map of road decay. "
                                    "What the dashboard actually mapped, however, was smartphone ownership and commuter car routes: younger, wealthier districts generated dense clusters of alerts, whereas older neighborhoods reliant on buses and older handsets barely registered. "
                                    "Allocating repair crews strictly by alert volume would have skewed maintenance budgets toward already well-served avenues.\n\n"
                                    "Dataset size, these technological advances notwithstanding, never substitutes for causal and demographic scrutiny. "
                                    "A well-designed random audit of two thousand road segments decisively refuted the app's rankings, uncovering severe structural wear along under-reported bus corridors. "
                                    "Raw telemetry can scarcely describe who is missing from the frame, much less correct for its own omissions without human methodological oversight."
                                ),
                                "translation": (
                                    "Bất chấp mọi sự hào hứng xoay quanh các bảng điều khiển 'đô thị thông minh', những bộ dữ liệu lớn hơn không tự động mang lại chẩn đoán xác thực hơn. "
                                    "Một ngụy biện dai dẳng trong phân tích hiện đại là niềm tin rằng riêng khối lượng khổng lồ—hàng triệu tín hiệu cảm biến thụ động—đã khiến lý thuyết chọn mẫu truyền thống trở nên lỗi thời. "
                                    "Dù những bảng dữ liệu mười triệu dòng trông rất ấn tượng trong các buổi báo cáo điều hành, dữ liệu lớn vẫn có thể khuếch đại những điểm mù hệ thống bất cứ khi nào bản thân quá trình sinh dữ liệu phân bổ không đồng đều.\n\n"
                                    "Hãy xét một cơ quan giao thông đô thị triển khai ứng dụng gia tốc kế trên điện thoại thông minh để tự động phát hiện ổ gà khi tài xế lái xe qua thành phố. "
                                    "Chỉ trong vài tuần, hàng triệu cảnh báo rung chấn đổ về, khiến giới chức ca ngợi một bản đồ khách quan về sự xuống cấp mặt đường. "
                                    "Tuy nhiên, thứ mà bảng điều khiển thực sự vẽ ra lại là tỷ lệ sở hữu điện thoại đời mới và lộ trình đi ô tô cá nhân: các quận trẻ và khá giả hơn tạo ra những cụm cảnh báo dày đặc, trong khi các khu dân cư lớn tuổi phụ thuộc vào xe buýt và điện thoại đời cũ hầu như không xuất hiện. "
                                    "Việc phân bổ đội duy tu thuần túy theo số lượng cảnh báo hẳn đã làm lệch ngân sách bảo trì về phía những đại lộ vốn đã được phục vụ tốt.\n\n"
                                    "Quy mô bộ dữ liệu, bất chấp những tiến bộ công nghệ này, không bao giờ thay thế được sự thẩm định nhân quả và nhân khẩu học. "
                                    "Một cuộc kiểm toán ngẫu nhiên được thiết kế bài bản trên hai nghìn đoạn đường đã bác bỏ dứt khoát bảng xếp hạng của ứng dụng, phát hiện hư hại kết cấu nghiêm trọng dọc các tuyến hành lang xe buýt ít được báo cáo. "
                                    "Dữ liệu đo đạc thô hầu như chẳng thể mô tả ai đang vắng mặt khỏi khung hình, huống hồ là tự hiệu chỉnh những thiếu sót của chính nó nếu thiếu sự giám sát phương pháp luận của con người."
                                ),
                                "strategy_tips": [
                                    "Quan sát 4 cấu trúc ngữ pháp Bài 4.2 hội tụ tự nhiên trong bài: 'For all the enthusiasm...', 'Impressive though ten-million-row tables look...', 'these technological advances notwithstanding', và 'can scarcely describe..., much less correct...'.",
                                    "So sánh trực tiếp 'ten million passive alerts' (N cực lớn nhưng lệch mẫu) với 'random audit of two thousand road segments' (N nhỏ hơn nhưng lấy mẫu ngẫu nhiên đại diện).",
                                ],
                                "key_vocabulary": [
                                    {"word": "sheer volume", "meaning": "riêng khối lượng khổng lồ tự thân nó"},
                                    {"word": "systemic blind spots", "meaning": "những điểm mù mang tính hệ thống"},
                                    {"word": "reliant on", "meaning": "phụ thuộc vào"},
                                    {"word": "methodological oversight", "meaning": "sự giám sát về mặt phương pháp luận (chú ý 'oversight' đa nghĩa: sự giám sát HOẶC sự sơ suất bỏ sót tùy ngữ cảnh!)"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Phân tích từ đa nghĩa C1 ('oversight') & cơ chế lệch mẫu",
                                "steps": [
                                    "Giải thích nghĩa của từ 'oversight' trong cụm 'human methodological oversight' ở câu cuối (sự giám sát) so với trong câu 'Leaving out bus routes was a costly oversight' (sự sơ suất bỏ sót — contronym!).",
                                    "Tóm tắt vì sao khảo sát ngẫu nhiên 2.000 đoạn đường lại 'refuted' được bản đồ từ hàng triệu cảnh báo.",
                                ],
                                "worked_example": "Passive app data suffered from selection skew (car + smartphone owners); randomized physical inspection restored representativeness.",
                            },
                            "independent_practice": {
                                "title": "Phát hiện điểm mù dữ liệu trong bối cảnh quen thuộc (75–95 từ)",
                                "task": "Viết 3–4 câu chỉ ra điểm mù mẫu tương tự khi một công ty chỉ dựa vào đánh giá 1 sao / 5 sao tự nguyện trên mạng để cải tiến sản phẩm, dùng 'For all...' và 'much less'.",
                                "self_check": [
                                    "Dùng đúng 'For all + cụm danh từ'.",
                                    "Giải thích rõ nhóm người dùng nào bị vắng mặt khỏi dữ liệu thu thập thụ động.",
                                ],
                            },
                            "summary": [
                                "Khối lượng dữ liệu lớn không thể bù đắp cho độ lệch chọn mẫu (sampling skew); kiểm định ngẫu nhiên có thiết kế chặt chẽ có thể bác bỏ ('refute') bảng xếp hạng từ dữ liệu thụ động.",
                                "Lưu ý từ tự đối nghĩa (contronym) bậc C1: 'oversight' vừa có nghĩa là sự giám sát quản lý, vừa có nghĩa là sự sơ suất bỏ quên tùy văn cảnh.",
                            ],
                            "knowledge_connection": {
                                "previous": "Thấy rõ toàn bộ từ vựng Bài 4.1 và cấu trúc nhượng bộ/tăng cấp Bài 4.2 vận hành trong bài luận phân tích dữ liệu.",
                                "next": "Luyện nghe cuộc tranh luận ủy ban chiến lược bóc tách tương quan giả tạo ở Bài 4.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U4.3] Lỗi phương pháp luận cốt lõi của bản đồ phát hiện ổ gà qua ứng dụng điện thoại trong bài đọc là gì?",
                                [
                                    "Quá trình sinh dữ liệu phụ thuộc vào việc sở hữu smartphone mới và đi ô tô cá nhân, khiến các tuyến xe buýt ở khu dân cư lớn tuổi bị bỏ sót.",
                                    "Cảm biến gia tốc kế tích hợp trên điện thoại thông minh hoàn toàn không đủ độ nhạy để ghi nhận rung chấn mặt đường thực tế.",
                                    "Tổng số cảnh báo rung chấn thu về quá thấp (dưới hai nghìn tín hiệu toàn thành phố) nên không đạt độ tin cậy thống kê tối thiểu.",
                                    "Các đội kỹ thuật duy tu đường bộ bảo thủ từ chối sử dụng bản đồ số mới và chỉ sửa đường theo báo cáo giấy cũ.",
                                ],
                                "Quá trình sinh dữ liệu phụ thuộc vào việc sở hữu smartphone mới và đi ô tô cá nhân, khiến các tuyến xe buýt ở khu dân cư lớn tuổi bị bỏ sót.",
                                "Đoạn 2 chỉ rõ: bảng điều khiển thực chất phản ánh 'smartphone ownership and commuter car routes', làm chìm khu vực đi xe buýt và dùng máy cũ.",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C1 U4.3] Trong cụm 'without human methodological oversight' ở cuối bài, danh từ 'oversight' mang nghĩa nào?",
                                [
                                    "Sự giám sát, kiểm soát về mặt phương pháp luận.",
                                    "Một lỗi sơ suất vô tình bỏ quên dữ liệu.",
                                    "Sự phóng đại số liệu quá mức thực tế.",
                                    "Chi phí vận hành hệ thống máy chủ đám mây.",
                                ],
                                "Sự giám sát, kiểm soát về mặt phương pháp luận.",
                                "Trong cụm 'human methodological oversight' (không có mạo từ 'an'), 'oversight' mang nghĩa không đếm được là sự giám sát/thẩm định quản trị.",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C1 U4.3] Đúng hay Sai: Bài đọc chứng minh rằng một cuộc kiểm toán lấy mẫu ngẫu nhiên 2.000 đoạn đường đã xác nhận hoàn toàn thứ tự ưu tiên của ứng dụng triệu dòng dữ liệu.",
                                False,
                                "Sai — cuộc kiểm toán ngẫu nhiên 2.000 đoạn đường đã BÁC BỎ dứt khoát ('decisively refuted') xếp hạng của ứng dụng và phát hiện hư hại nặng dọc các hành lang xe buýt bị thiếu báo cáo.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u4-l4-causal-fallacy-debate-listening",
                        "title": "Bài 4.4: Luyện nghe Phản biện Nhân quả — Dissecting Corporate Productivity Claims",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu cuộc tranh luận phân tích nhân quả cấp C1, nhận diện cách người nói bóc tách thiên kiến tự chọn (self-selection) và bác bỏ tương quan giả bằng cấu trúc nhượng bộ nâng cao.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Nhận diện tức thì bước chuyển ý 'Be that as it may' và 'Compelling though that chart looks' trong hội thoại tốc độ tự nhiên.",
                                "Phân biệt dữ liệu quan sát thô với thiết kế đối chứng có phân nhóm ngẫu nhiên.",
                            ],
                            "introduction": "Trong các cuộc họp đánh giá hiệu quả chiến dịch hoặc chính sách nhân sự, biểu đồ tương quan đẹp mắt thường được trình chiếu để xin mở rộng ngân sách. Hãy nghe cách Chuyên gia Phân tích Trưởng (Nadia) mổ xẻ lỗ hổng nhân quả trong báo cáo của Trưởng phòng Đào tạo (Liam) một cách sắc sảo và lịch thiệp.",
                            "listening": _c1_listening(
                                scenario="Cuộc họp Hội đồng Đầu tư Nội bộ thẩm định đề xuất bắt buộc toàn công ty học chương trình chứng chỉ lãnh đạo buổi tối.",
                                transcript=(
                                    "Liam: The numbers speak for themselves, Nadia. Employees who completed our optional evening leadership certificate last year were promoted at twice the company average. Making the program mandatory across all six divisions is a clear win.\n"
                                    "Nadia: Compelling though that chart looks on a slide, Liam, treating it as proof that the evening classes caused those promotions is a textbook leap. Staff who voluntarily sacrifice Tuesday nights for extra coursework are already our most ambitious high performers—and often had manager sponsorship before enrolling.\n"
                                    "Liam: Even if motivation played a part, participant satisfaction averaged four point eight out of five.\n"
                                    "Nadia: Be that as it may, high satisfaction scores among eager volunteers tell us very little about how overworked shift supervisors will react when attendance becomes compulsory. For all the program's strengths, forcing reluctant staff into evening seminars could scarcely replicate those promotion rates, much less improve morale.\n"
                                    "Liam: Fair point. What would constitute a robust test, then?\n"
                                    "Nadia: Offer paid daytime study hours and compare matched cohorts across two comparable regions over six months. If project delivery metrics—not just survey smiles—improve relative to the control group, we'll have solid grounds to scale."
                                ),
                                transcript_vi=(
                                    "Liam: Những con số đã tự nói lên tất cả rồi, Nadia. Những nhân viên hoàn thành chứng chỉ lãnh đạo buổi tối tự chọn năm ngoái có tỷ lệ thăng chức cao gấp đôi mức trung bình toàn công ty. Biến chương trình này thành bắt buộc cho cả sáu khối rõ ràng là bước đi thắng lợi.\n"
                                    "Nadia: Dù biểu đồ đó trông rất thuyết phục trên slide, Liam à, việc coi nó là bằng chứng cho thấy lớp học buổi tối tạo ra các đợt thăng chức ấy là một bước nhảy kết luận điển hình. Những nhân sự tự nguyện hy sinh tối thứ Ba để học thêm vốn đã là nhóm xuất sắc giàu tham vọng nhất của chúng ta—và thường đã có sự bảo trợ của quản lý từ trước khi ghi danh.\n"
                                    "Liam: Kể cả khi động lực cá nhân đóng một phần vai trò, điểm hài lòng của học viên vẫn đạt trung bình 4,8 trên 5.\n"
                                    "Nadia: Dù điều đó có đúng đi nữa, điểm hài lòng cao ở những người tình nguyện hào hứng chẳng cho chúng ta biết mấy về cách các giám sát viên ca kíp đang quá tải sẽ phản ứng khi việc đi học trở thành cưỡng bức. Bất chấp những điểm mạnh của chương trình, việc ép nhân sự miễn cưỡng vào các buổi hội thảo tối hầu như chẳng thể tái lập tỷ lệ thăng chức kia, huống hồ là cải thiện tinh thần làm việc.\n"
                                    "Liam: Hợp lý đấy. Vậy thiết kế nào mới tạo thành một phép kiểm nghiệm vững chắc?\n"
                                    "Nadia: Hãy cấp giờ học ban ngày có hưởng lương và so sánh các nhóm đối sánh tương đương giữa hai khu vực tương đồng trong sáu tháng. Nếu các chỉ số bàn giao dự án—chứ không chỉ điểm khảo sát hài lòng—cải thiện so với nhóm đối chứng, chúng ta sẽ có cơ sở vững chắc để nhân rộng."
                                ),
                                key_expressions=[
                                    "The numbers speak for themselves vs. a textbook leap (đối đầu giữa niềm tin số liệu thô và bước nhảy nhân quả thiếu căn cứ)",
                                    "Compelling though that chart looks... (nhượng bộ đảo tính từ lịch thiệp mở đầu lời phản biện)",
                                    "Be that as it may, ... (Dù điều đó có đúng đi nữa — công nhận điểm 4.8/5 rồi chỉ ra nó không trả lời đúng câu hỏi chính)",
                                    "could scarcely replicate..., much less improve morale (phủ định tăng cấp sắc bén)",
                                ],
                                listening_strategy="Chú ý cách Nadia không hề phủ nhận con số 'gấp đôi tỷ lệ thăng chức' hay '4.8/5 hài lòng' của Liam — thay vào đó, cô bóc tách ý nghĩa nhân quả của từng con số.",
                            ),
                            "guided_practice": {
                                "title": "Giải phẫu 2 lỗ hổng nhân quả Nadia chỉ ra",
                                "steps": [
                                    "Lỗ hổng 1 (Self-selection & prior sponsorship): Vì sao tỷ lệ thăng chức gấp đôi không chứng minh lớp buổi tối là nguyên nhân?",
                                    "Lỗ hổng 2 (Satisfaction metric mismatch): Vì sao điểm hài lòng 4.8/5 không dự báo được hiệu quả khi chuyển từ tự nguyện sang bắt buộc?",
                                ],
                                "worked_example": "Nadia concedes both raw stats ('Compelling though...', 'Be that as it may') while refuting the leap from voluntary correlation to mandatory causation.",
                            },
                            "independent_practice": {
                                "title": "Luyện nói phản biện biểu đồ tương quan trong 75 giây",
                                "task": "Ghi âm lời phản biện 75 giây cho nhận định: 'Students who sit in the front row get 25% higher grades, so assigning everyone randomly to front-row rotations will raise class averages by 25%.' Dùng 'Compelling though...', 'Be that as it may', và 'much less'.",
                                "self_check": [
                                    "Không dùng 'although' sau tính từ đảo 'Compelling'.",
                                    "Đề xuất được cách thử nghiệm đối chứng công bằng ở câu kết.",
                                ],
                            },
                            "summary": [
                                "Phản biện bậc C1 công nhận số liệu bề mặt ('Be that as it may') nhưng bác bỏ suy diễn nhân quả sai lầm do thiên kiến tự chọn (self-selection bias).",
                            ],
                            "knowledge_connection": {
                                "previous": "Nghe trực tiếp các cấu trúc Bài 4.2 ('Compelling though...', 'Be that as it may', 'For all...', 'much less') trong đối thoại thẩm định đầu tư.",
                                "next": "Viết bài Phản biện Đề xuất Chiến lược (Methodological & Strategic Critique) hoàn chỉnh ở Bài 4.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U4.4] Lý do chính khiến Nadia bác bỏ kết luận 'lớp học tối làm tăng gấp đôi tỷ lệ thăng chức' là gì?",
                                [
                                    "Nhóm tự nguyện đi học buổi tối vốn đã là những nhân sự giàu tham vọng và thường có sự bảo trợ của quản lý từ trước.",
                                    "Liam đã tính sai công thức chia tỷ lệ thăng chức trung bình của toàn khối vận hành khi lập bảng báo cáo quý.",
                                    "Điểm khảo sát mức độ hài lòng của học viên sau khi kết thúc khóa học chứng chỉ buổi tối thấp hơn mức chuẩn.",
                                    "Chương trình đào tạo chứng chỉ nội bộ thực tế chưa từng được triển khai thí điểm tại bất kỳ phòng ban nào trong công ty.",
                                ],
                                "Nhóm tự nguyện đi học buổi tối vốn đã là những nhân sự giàu tham vọng và thường có sự bảo trợ của quản lý từ trước.",
                                "Nadia chỉ rõ thiên kiến tự chọn: 'Staff who voluntarily sacrifice Tuesday nights... are already our most ambitious high performers—and often had manager sponsorship before enrolling.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C1 U4.4] Thiết kế thử nghiệm nào được Nadia đề xuất để đánh giá độ vững chắc thực sự của chương trình?",
                                [
                                    "Cấp giờ học ban ngày có lương và so sánh các nhóm đối sánh tương đương với nhóm đối chứng trong 6 tháng dựa trên chỉ số bàn giao dự án.",
                                    "Bắt buộc toàn bộ giám sát viên đang làm việc theo ca luân phiên phải đăng ký lớp học tối thứ Ba ngay từ quý tới.",
                                    "Chỉ phát thêm bảng hỏi tự đánh giá mức độ hài lòng cho nhóm nhân sự đã tự nguyện tham gia khóa chứng chỉ buổi tối.",
                                    "Đình chỉ vĩnh viễn toàn bộ ngân sách đào tạo kỹ năng lãnh đạo nội bộ để chuyển sang tuyển dụng quản lý từ bên ngoài.",
                                ],
                                "Cấp giờ học ban ngày có lương và so sánh các nhóm đối sánh tương đương với nhóm đối chứng trong 6 tháng dựa trên chỉ số bàn giao dự án.",
                                "Lượt cuối Nadia đề xuất rõ: 'Offer paid daytime study hours and compare matched cohorts across two comparable regions over six months' đo bằng 'project delivery metrics'.",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C1 U4.4] Đúng hay Sai: Khi nói 'Be that as it may', Nadia đang thừa nhận con số hài lòng 4,8/5 có thể đúng nhưng khẳng định nó không chứng minh việc ép học bắt buộc sẽ hiệu quả.",
                                True,
                                "Đúng — 'Be that as it may' công nhận dữ kiện vừa nêu của người đối thoại rồi lập tức chỉ ra dữ kiện đó không làm thay đổi kết luận phản biện.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u4-l5-methodological-critique-production",
                        "title": "Bài 4.5: Thực hành Viết & Nói C1 — Bài Phản biện Bằng chứng & Thẩm định Đề xuất (Evidence Critique)",
                        "skill_focus": "writing",
                        "objective": "Viết bài Thẩm định & Phản biện Bằng chứng (210–250 từ) và trình bày miệng 90 giây chỉ ra tương quan giả, độ lệch mẫu và thiết kế kiểm chứng thay thế bằng ngữ pháp nhượng bộ – tăng cấp C1.",
                        "estimated_minutes": 28,
                        "content": {
                            "learning_objectives": [
                                "Xây dựng bài viết thẩm định đề xuất 3 đoạn chặt chẽ: Công nhận sức hấp dẫn bề mặt -> Giải phẫu lỗ hổng nhân quả/mẫu -> Đề xuất thiết kế kiểm chứng vững chắc (robust test).",
                                "Vận dụng chính xác ít nhất 2 cấu trúc nhượng bộ bậc cao (Fronted Adj + though/as, Notwithstanding, For all, Be that as it may) và 1 cấu trúc phủ định tăng cấp (much less / still less).",
                            ],
                            "introduction": "Khép lại Chương 2, bạn thực hành kỹ năng được đánh giá rất cao ở cả kỳ thi học thuật bậc C1 lẫn công việc tư vấn/quản lý: mổ xẻ một đề xuất dựa trên số liệu tương quan thiếu chặt chẽ và chuyển hóa nó thành một kế hoạch kiểm chứng thực nghiệm bài bản.",
                            "grammar": [
                                {
                                    "title": "Mô hình 3 Nhịp Phản biện Học thuật C1 (Concede Appeal -> Expose Flaw -> Redesign Proof)",
                                    "formula": "1. [Adj] though [claim/data] may appear, ... -> 2. For all its [surface strength], the analysis overlooks [skew/spurious link]; raw figures can scarcely [A], much less [B]. -> 3. These caveats notwithstanding, a controlled comparison can...",
                                    "usage": "Giúp bài phê bình sắc bén, giàu tính xây dựng thay vì chỉ chê bai phá bỏ.",
                                    "examples": [
                                        "Attractive though the vendor's ROI chart appears, survivorship bias skews every case study cited.",
                                    ],
                                    "common_mistakes": [
                                        "Chỉ bác bỏ mà không nêu tiêu chí chứng cứ nào sẽ thuyết phục được bạn ('what would constitute robust evidence').",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Thẩm định miệng 90 giây đối với đề xuất cắt giảm không gian thư viện yên tĩnh",
                                "scenario": "Ban quản lý cơ sở vật chất đề xuất chuyển 70% khu đọc yên tĩnh thành quán cà phê làm việc nhóm vì 'lượng quẹt thẻ vào khu cà phê cao gấp ba lần khu đọc yên tĩnh trong khung giờ 12h–13h'. Bạn có 90 giây phản biện trước hội đồng trường.",
                                "sample_dialogue": [
                                    "Facilities Chair: Foot-traffic sensors between noon and one p.m. show triple the entries at the café lounge, so converting quiet reading halls makes obvious sense.",
                                    "You: Persuasive though midday turnstile counts look at first glance, extrapolating full-day library demand from a one-hour lunch window is deeply misleading. A single student grabbing coffee may trigger the café gate three times in forty minutes, whereas an honours researcher working uninterrupted in the quiet hall registers just one entry over six hours. Entry counts, in short, skew heavily toward brief turnover rather than productive study hours. Be that as it may, collaborative space does matter. Rather than gutting quiet halls, we should measure seat-occupancy duration across the entire exam semester before reallocating floor space.",
                                ],
                                "useful_phrases": [
                                    "Persuasive though [metric] looks at first glance, extrapolating ... from ... is misleading.",
                                    "[Metric] skews heavily toward [X] rather than [Y].",
                                    "Be that as it may, ... Rather than [extreme action], we should measure ...",
                                ],
                                "pronunciation_focus": "Nhấn rõ tương phản ngữ nghĩa giữa 'TURN-stile COUNTS' (số lượt qua cửa) và 'seat-OC-cupancy du-RA-tion' (thời lượng ngồi học thực tế) để làm bật lỗi đo sai biến số.",
                            },
                            "writing": {
                                "prompt": "Viết một bài Thẩm định Bằng chứng (Methodological & Policy Critique, 210–250 từ) phản biện một đề xuất chính sách hoặc kinh doanh đang dựa trên số liệu tương quan giả hoặc mẫu khảo sát bị lệch.",
                                "word_count_target": "210–250 từ",
                                "instructions": "Bạn có thể chọn tình huống doanh nghiệp, đô thị hoặc giáo dục. Bắt buộc sử dụng đúng ngữ pháp: (1) 1 câu đảo tính từ 'Adj + though/as + S + V', (2) 1 câu có 'notwithstanding' hoặc 'For all + Noun phrase', (3) 1 câu phủ định tăng cấp với 'much less / still less', và (4) ít nhất 3 từ vựng Unit 4 (spurious, skew, refute, counterintuitive, anomaly, robustness).",
                                "sample_answer": (
                                    "Enticing though the marketing agency's proposal appears, reallocating eighty percent of our outreach budget to midnight social-media ads rests on a spurious reading of last month's click data. "
                                    "The agency highlights that ads served after eleven p.m. generated twice the click-through rate of daytime campaigns, concluding that late-night browsers are our most profitable segment.\n\n"
                                    "For all the rhetorical confidence of that presentation, click volume alone severely skews conversion economics. "
                                    "Audit logs from our billing platform decisively refute the assumption that nocturnal clicks translate into sustained subscriptions: accidental mobile taps and brief curiosity visits peaked after midnight, whereas ninety-day customer retention among late-night sign-ups fell forty percent below the daytime median. "
                                    "Raw click counts can scarcely distinguish genuine purchasing intent from idle scrolling, much less predict long-term subscriber value.\n\n"
                                    "These analytical flaws notwithstanding, discarding evening channels altogether would be premature. "
                                    "A counterintuitive niche—shift-working healthcare professionals—did exhibit strong retention in preliminary cohorts. "
                                    "To test robustness properly, we should cap midnight spend at fifteen percent for six weeks and evaluate net revenue per retained subscriber rather than surface clicks. Concurrently, analysts should run a randomized holdout across two comparable metropolitan markets to isolate genuine incremental demand from routine seasonal purchasing. Impressive though headline conversion dashboards may appear, disciplined causal attribution remains indispensable before committing annual marketing capital to overnight ad inventory."
                                ),
                                "rubric": [
                                    "Điểm mạnh về Tư duy Phản biện C1: Bóc tách sắc bén khoảng cách giữa chỉ số bề mặt (proxy metric) và kết quả thực chất (true outcome), đồng thời đề xuất phép thử độ vững chắc (robustness test); cần cải thiện nếu chỉ phản đối cảm tính.",
                                    "Điểm mạnh về Cú pháp Nhượng bộ & Tăng cấp: Dùng chuẩn 'Enticing though...', 'For all...', 'scarcely... much less...', và 'These flaws notwithstanding'; cần cải thiện nếu dùng 'Enticing although' hoặc đặt sai thứ tự sau 'much less'.",
                                    "Điểm mạnh về Từ vựng Phương pháp luận: Kết hợp tự nhiên 'spurious', 'skews', 'decisively refute', 'counterintuitive', 'robustness'.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Đối chiếu 4 cấu trúc mục tiêu trong bài mẫu",
                                "steps": [
                                    "Xác định vị trí của 'Enticing though...', 'For all the rhetorical confidence...', 'can scarcely distinguish..., much less predict...', và 'These analytical flaws notwithstanding'.",
                                    "Chỉ ra chỉ số thay thế mà tác giả đề xuất ở câu cuối để đo đúng giá trị thật ('net revenue per retained subscriber').",
                                ],
                                "worked_example": "Proxy metric flaw: raw nocturnal clicks != retained revenue -> refuted by 90-day billing retention logs.",
                            },
                            "independent_practice": {
                                "title": "Hoàn thành bài Thẩm định Bằng chứng 210–250 từ",
                                "task": "Viết bài thẩm định 210–250 từ cho một đề xuất có số liệu lệch mẫu trong thực tế công việc/học tập của bạn, tự chấm điểm mạnh và điểm cần cải thiện theo rubric.",
                                "self_check": [
                                    "Kiểm tra đủ 3 cấu trúc ngữ pháp mục tiêu và ít nhất 3 từ vựng Unit 4.",
                                    "Đảm bảo từ 'refute' đi kèm bằng chứng cụ thể.",
                                ],
                            },
                            "summary": [
                                "Hoàn thành Chương 2: bạn đã nắm vững bộ công cụ phân tích nhận thức luận, mệnh đề phân từ hoàn thành/tuyệt đối và cấu trúc nhượng bộ – tăng cấp bậc C1.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết tinh toàn bộ kiến thức Unit 3 và Unit 4 thành năng lực thẩm định bằng chứng độc lập.",
                                "next": "Hoàn thành Unit 4 Assessment & Module 2 Assessment trước khi bước sang Chương 3: Diễn ngôn Học thuật, Danh từ hóa & Đề xuất Điều hành.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U4.5] Chọn câu hoàn chỉnh đúng cả ngữ pháp nhượng bộ C1 lẫn ngữ nghĩa phương pháp luận:",
                                [
                                    "Impressive though raw click totals look, selection bias severely skews the underlying conversion rate.",
                                    "Impressive although raw click totals look, selection bias severely skews the underlying conversion rate.",
                                    "For all raw click totals look impressive, selection bias denies the conversion rate.",
                                    "Raw click totals can predict annual retention, much less measure daily clicks.",
                                ],
                                "Impressive though raw click totals look, selection bias severely skews the underlying conversion rate.",
                                "Đảo tính từ dùng 'though' (không dùng 'although'), 'For all' không đi trực tiếp với mệnh đề, và 'much less' phải tăng cấp từ dễ lên khó sau mệnh đề phủ định.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C1 U4.5] Điền từ còn thiếu (4 chữ cái) hoàn thành cụm chuyển đoạn nhượng bộ trang trọng: 'Be ___ as it may, high volunteer satisfaction does not guarantee mandatory compliance.'",
                                ["that"],
                                "Cụm cố định: 'Be that as it may' (= Dù điều đó có thể đúng đi chăng nữa).",
                                hint="Đại từ chỉ định số ít (4 chữ cái)",
                            ),
                            _order(
                                "[C1 U4.5] Sắp xếp các cụm thành câu kết hợp 'notwithstanding' hậu vị chuẩn C1:",
                                ["These sampling", "limitations", "notwithstanding,", "the archive", "warrants", "careful preservation."],
                                "Cụm 'These sampling limitations notwithstanding,' đặt 'notwithstanding' ngay sau cụm danh từ rất thanh lịch ở bậc C1.",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C1 Unit 4 Assessment] Chọn câu sử dụng 'much less' ĐÚNG logic và ngữ pháp C1:",
                        [
                            "The draft report barely defines its baseline variables, much less establishes causal robustness.",
                            "The draft report establishes causal robustness, much less defines its baseline variables.",
                            "The draft report clearly defines every baseline variable, much less establishes causal robustness.",
                            "For all the draft report defines variables, much less it establishes robustness.",
                        ],
                        "The draft report barely defines its baseline variables, much less establishes causal robustness.",
                        "Mệnh đề đầu mang nghĩa hạn chế/phủ định ('barely defines' — việc cơ bản), theo sau là 'much less' + yêu cầu khó hơn nhiều ('establishes causal robustness').",
                    ),
                    _fill(
                        "[C1 Unit 4 Assessment] Điền động từ đúng (làm lệch kết quả thống kê): 'Excluding part-time workers from the survey will inevitably ___ average wage estimates upward.'",
                        ["skew"],
                        "'skew estimates/results upward' = kéo lệch kết quả ước lượng thống kê về một phía.",
                        hint="Động từ 4 chữ cái bắt đầu bằng 'sk...'",
                    ),
                    _tf(
                        "[C1 Unit 4 Assessment] Đúng hay Sai: Câu 'Persuasive although the keynote was, delegates questioned its budget assumptions.' đúng chuẩn cấu trúc đảo tính từ C1.",
                        False,
                        "Sai — khi đảo tính từ ('Persuasive') lên đầu mệnh đề nhượng bộ, chỉ được dùng 'though' hoặc 'as' ('Persuasive though/as the keynote was...'), tuyệt đối không dùng 'although'.",
                    ),
                    _order(
                        "[C1 Unit 4 Assessment] Sắp xếp thành câu nhượng bộ chuẩn với 'For all':",
                        ["For all", "its technical elegance,", "the algorithm", "failed", "independent", "robustness checks."],
                        "'For all + Noun phrase' (= Mặc dù có toàn bộ...) tạo sắc thái phê bình súc tích chuẩn C1.",
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[C1 Module 2 Assessment] Chọn phương án hoàn chỉnh đúng câu phân từ bị động: '___ by rising energy costs, several manufacturers accelerated heat-recovery retrofits.'",
                ["Prompted", "Prompting", "Having prompt", "To prompting"],
                "Prompted",
                "Chủ ngữ 'several manufacturers' chịu tác động thúc đẩy ('Được thúc đẩy bởi...') -> dùng quá khứ phân từ 'Prompted'.",
            ),
            _mcq(
                "[C1 Module 2 Assessment] Chọn từ đúng nhất cho câu: 'Randomized audit logs decisively ___ the vendor's claim of zero downtime.'",
                ["refuted", "denied", "extrapolated", "skewed"],
                "refuted",
                "Có bằng chứng kiểm toán thực tế chứng minh tuyên bố kia là sai -> dùng 'refuted'.",
            ),
            _fill(
                "[C1 Module 2 Assessment] Điền giới từ phù hợp cho cấu trúc tuyệt đối khác chủ ngữ: '___ sample attrition exceeding forty percent, the clinical findings remained inconclusive.'",
                ["With", "with"],
                "Cấu trúc tuyệt đối 'With + Noun + V-ing' diễn tả nguyên nhân/bối cảnh có chủ thể riêng mà không gây lỗi phân từ treo.",
                hint="Giới từ 4 chữ cái mở đầu cụm tuyệt đối",
            ),
            _tf(
                "[C1 Module 2 Assessment] Đúng hay Sai: Một mối tương quan 'spurious' là mối tương quan đã được kiểm chứng nhân quả chặt chẽ qua nhiều mô hình độ nhạy.",
                False,
                "Sai — 'spurious correlation' là tương quan giả tạo (hai biến cùng biến thiên do trùng hợp hoặc do biến thứ ba, không có quan hệ nhân quả thật).",
            ),
        ],
    },
]
