"""English C2 Master Curriculum — Part 1 (Modules 1–2, Units 1–4, 20 full lessons).

CEFR-oriented C2 Proficiency — Modules 1 & 2:
- Module 1: Mastery of Language, Micro-Nuance & Syntactic Economy
  - Unit 1: Near-Synonym Discrimination, Semantic Prosody & Subjunctive Mastery
    (preserves legacy slug `en-c2-subjunctive-precision`)
  - Unit 2: Formal Conditional Inversion, Ellipsis & Syntactic Economy
    (preserves legacy slug `en-c2-l01-inverted-conditionals`)
- Module 2: Advanced Interpretation, Pragmatic Subtext & Multi-Source Synthesis
  - Unit 3: Irony, Understatement (Litotes) & Pragmatic Subtext
  - Unit 4: Nominative Absolute Constructions & Dialectical Tri-Source Synthesis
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


def _c2_listening(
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
        speed_hint="Nghe ở tốc độ 1.0x để cảm nhận trọn vẹn nhịp điệu tu từ, nói giảm (litotes), châm biếm nhẹ và ẩn ý bậc C2.",
    )


EN_C2_MODULES_1_2: list[dict] = [
    # =========================================================================
    # MODULE 1: MASTERY OF LANGUAGE, MICRO-NUANCE & SYNTACTIC ECONOMY (UNITS 1–2)
    # =========================================================================
    {
        "title": "Chương 1: Tinh thông Ngôn ngữ, Vi Sắc thái Từ vựng & Tính Kinh tế Cú pháp C2",
        "description": "Bước vượt ngưỡng từ C1 lên C2: kiểm soát 'semantic prosody' (hào quang sắc thái ẩn của các từ gần nghĩa), làm chủ cả Mandative lẫn Formulaic Subjunctive (lest, suffice it to say, far be it from), đảo ngữ câu điều kiện không viết tắt và phép lược bỏ – thế từ (Ellipsis & Substitution) tinh gọn như người bản xứ học thức.",
        "objectives": [
            "Phân biệt sắc thái định giá ngầm (semantic prosody & connotation) giữa các từ gần nghĩa bậc C2 (steadfast vs. intransigent, ostensible vs. apparent, insidious vs. gradual, paucity vs. shortage).",
            "Sử dụng chuẩn xác Mandative & Formulaic Subjunctive (lest + S + V-bare, suffice it to say, far be it from...), Đảo ngữ điều kiện (Should / Were ... to / Had ... not) và Ellipsis/Substitution.",
            "Viết và biên tập văn bản pháp chế – học thuật đạt độ chính xác vi mô về sắc thái và tính cô đọng tối đa.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 1: NEAR-SYNONYM DISCRIMINATION, SEMANTIC PROSODY & SUBJUNCTIVE MASTERY
            # -----------------------------------------------------------------
            {
                "title": "Unit 1: Near-Synonym Discrimination, Semantic Prosody & Subjunctive Mastery",
                "description": "Phân định vi sắc thái giữa các từ đồng nghĩa gần, hào quang ngữ nghĩa (Semantic Prosody) và toàn bộ hệ thống Thức Giả định bậc C2.",
                "lessons": [
                    {
                        "slug": "en-c2-u1-l1-semantic-prosody-near-synonyms",
                        "title": "Bài 1.1: Vi Sắc thái Từ đồng nghĩa & Semantic Prosody (intransigent, insidious, ostensible, paucity)",
                        "skill_focus": "vocabulary",
                        "objective": "Phân biệt và lựa chọn chính xác 6 mục từ C2 có hào quang định giá đặc thù (intransigent vs. steadfast, insidious, ostensible, paucity, complicit, equivocal) theo đúng thái độ tu từ của người viết.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Hiểu khái niệm 'Semantic Prosody' bậc C2: hai từ cùng chỉ một hành vi thực tế nhưng một từ ca ngợi phẩm chất ('steadfast') còn từ kia lên án sự cứng đầu ('intransigent').",
                                "Sử dụng chính xác 6 từ C2: intransigent, insidious, ostensible, paucity, complicit (in), equivocal.",
                            ],
                            "introduction": "C2 không phải là dùng từ dài để ra vẻ uyên bác, mà là không bao giờ chọn sai 'nhiệt độ đạo đức' của từ. Nếu bạn viết 'The disease was steadfast' hay 'Her loyalty was insidious', người bản xứ nhận ra ngay sự lệch tông sắc thái (semantic prosody clash), bởi 'insidious' luôn mang hàm ý xâm nhập ngầm độc hại.",
                            "vocabulary": [
                                {
                                    "word": "intransigent",
                                    "reading": "/ɪnˈtræn.zɪ.dʒənt/",
                                    "pos": "adjective",
                                    "meaning": "cứng rắn một cách cực đoan, ngoan cố từ chối mọi thỏa hiệp hợp lý",
                                    "example": "Talks collapsed when an intransigent faction vetoed even minor procedural concessions.",
                                    "example_vi": "Đàm phán đổ vỡ khi một phe cứng đầu cực đoan phủ quyết ngay cả những nhượng bộ thủ tục nhỏ nhất.",
                                    "collocations": ["remain intransigent", "intransigent stance", "sheer intransigence"],
                                    "context": "Mang sắc thái PHÊ PHÁN rõ rệt; nếu muốn khen sự kiên định nguyên tắc cao đẹp, phải dùng 'steadfast' hoặc 'resolute'.",
                                    "common_mistake": "Khen một nhà cải cách đáng kính là 'intransigent defender of justice' -> ✓ phải dùng 'steadfast/resolute defender'.",
                                    "confusable_with": "steadfast (/ˈsted.fæst/ — kiên định, vững vàng theo nghĩa ca ngợi)",
                                },
                                {
                                    "word": "insidious",
                                    "reading": "/ɪnˈsɪd.i.əs/",
                                    "pos": "adjective",
                                    "meaning": "âm ỉ, ngấm ngầm lan rộng một cách nguy hiểm khó nhận ra cho tới khi đã gây hại nặng",
                                    "example": "Lead contamination exerts an insidious effect on childhood cognitive development.",
                                    "example_vi": "Ô nhiễm chì gây ra tác động ngấm ngầm nguy hiểm đối với sự phát triển nhận thức ở trẻ nhỏ.",
                                    "collocations": ["insidious erosion/threat", "insidious onset"],
                                    "context": "Semantic prosody 100% TIÊU CỰC (bệnh tật, tham nhũng, định kiến ngầm); không bao giờ đi với kết quả tốt đẹp.",
                                    "common_mistake": "Viết 'an insidious improvement in literacy' -> SAI sắc thái; với cải thiện âm thầm hãy dùng 'gradual / unobtrusive'.",
                                },
                                {
                                    "word": "ostensible",
                                    "reading": "/ɑːˈsten.sə.bəl/",
                                    "pos": "adjective",
                                    "meaning": "được nêu ra làm lý do bề ngoài (nhưng người viết ngầm báo hiệu còn động cơ thật khác bị che giấu)",
                                    "example": "The ostensible purpose of the tariff was consumer safety, yet domestic conglomerates lobbied heavily for it.",
                                    "example_vi": "Mục đích nêu ra bề ngoài của sắc thuế là an toàn người tiêu dùng, thế nhưng các tập đoàn nội địa đã vận động hành lang ráo riết cho nó.",
                                    "collocations": ["ostensible reason/purpose", "ostensibly neutral"],
                                    "context": "Trạng từ 'ostensibly' chỉ bằng một chữ đã gieo ngay sự hoài nghi sắc sảo của người viết C2!",
                                    "common_mistake": "Nhầm với 'ostentatious' (/ˌɑː.stenˈteɪ.ʃəs/ — phô trương khoe mẽ tiền bạc/hào nhoáng!).",
                                    "confusable_with": "ostentatious (phô trương, khoe mẽ hào nhoáng)",
                                },
                                {
                                    "word": "paucity",
                                    "reading": "/ˈpɔː.sə.ti/",
                                    "pos": "noun (singular)",
                                    "meaning": "sự khan hiếm, nghèo nàn đáng thất vọng (về bằng chứng, dữ liệu đáng tin, trí tưởng tượng chính sách)",
                                    "example": "Given the paucity of longitudinal data, sweeping clinical mandates remain premature.",
                                    "example_vi": "Trước sự khan hiếm ít ỏi của dữ liệu theo chiều dọc, các quy định lâm sàng áp đặt diện rộng vẫn còn quá sớm.",
                                    "collocations": ["a paucity of corroborating evidence", "given the paucity of"],
                                    "context": "Thường đi với 'a paucity of + abstract/academic noun'; hàm ý số lượng hiện có là quá ít ỏi để thuyết phục.",
                                    "common_mistake": "Dùng ở số nhiều 'paucities' hoặc dùng cho vật vặt đời thường ('a paucity of spoons').",
                                },
                                {
                                    "word": "complicit (in)",
                                    "reading": "/kəmˈplɪs.ɪt/",
                                    "pos": "adjective",
                                    "meaning": "đồng lõa, tiếp tay (trực tiếp hoặc bằng sự im lặng làm ngơ) cho một hành vi sai trái",
                                    "example": "Auditors who overlook recurring ledger anomalies risk becoming complicit in corporate fraud.",
                                    "example_vi": "Những kiểm toán viên làm ngơ trước các bất thường sổ cái lặp đi lặp lại có nguy cơ trở thành kẻ tiếp tay cho gian lận doanh nghiệp.",
                                    "collocations": ["complicit in [wrongdoing]", "tacitly complicit"],
                                    "context": "Đi với giới từ 'in' và tân ngữ sai trái đạo đức/pháp luật (khác với 'involved in' trung tính).",
                                    "common_mistake": "Viết 'complicit with charity work' -> SAI cả giới từ lẫn hào quang ngữ nghĩa!",
                                },
                                {
                                    "word": "equivocal",
                                    "reading": "/ɪˈkwɪv.ə.kəl/",
                                    "pos": "adjective",
                                    "meaning": "nước đôi, cố tình mập mờ để né tránh cam kết rõ ràng (hoặc bằng chứng hai chiều khó phân định)",
                                    "example": "Pressed on emission targets, the minister offered a frustratingly equivocal reply.",
                                    "example_vi": "Khi bị truy vấn sát sao về chỉ tiêu phát thải, vị bộ trưởng đã đưa ra một câu trả lời nước đôi đầy bực bội.",
                                    "collocations": ["an equivocal answer/stance", "equivocate (verb)"],
                                    "context": "Gốc của trạng từ 'unequivocally' bạn đã gặp ở C1; động từ 'equivocate' = nói vòng vo nước đôi.",
                                    "common_mistake": "Nhầm với 'equivalent' (tương đương về giá trị).",
                                },
                            ],
                            "guided_practice": {
                                "title": "Kiểm định sự tương thích Semantic Prosody trong câu C2",
                                "steps": [
                                    "Chọn từ đúng hào quang sắc thái: (1) 'Despite fierce intimidation, the judges remained ___ (steadfast / intransigent) in defending constitutional due process.' -> 'steadfast' (ca ngợi).",
                                    "(2) 'The spokesperson's ___ (ostensible / ostentatious) concern for privacy masked a bid to block interoperability.' -> 'ostensible' (lý do bề ngoài che giấu động cơ khác).",
                                ],
                                "worked_example": "Ostensibly designed to simplify filing, the equivocal clause masked an insidious rollback of consumer recourse.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu phê bình sắc sảo kiểm soát Semantic Prosody",
                                "task": "Viết 3 câu phân tích một vụ bê bối quản trị hoặc tranh luận học thuật, sử dụng đúng sắc thái của 'ostensibly', 'paucity of', 'insidious', và 'complicit in'.",
                                "self_check": [
                                    "Đảm bảo 'insidious' và 'complicit in' đi với hiện tượng tiêu cực/sai trái.",
                                    "Không nhầm 'ostensible' với 'ostentatious'.",
                                ],
                            },
                            "summary": [
                                "Bậc C2 làm chủ Semantic Prosody: phân biệt rạch ròi intransigent (ngoan cố tiêu cực) vs. steadfast (kiên định tích cực), ostensible (bề ngoài che đậy, khác ostentatious), insidious (âm ỉ độc hại), paucity of, complicit in, equivocal.",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp từ việc dùng đúng nghĩa từ học thuật ở C1 lên làm chủ hào quang định giá ngầm của từ đồng nghĩa gần ở C2.",
                                "next": "Kết hợp vi sắc thái từ vựng với hệ thống Formulaic & Mandative Subjunctive nâng cao ('lest', 'suffice it to say', 'far be it from') ở Bài 1.2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U1.1] Câu nào sử dụng 'Semantic Prosody' (sắc thái định giá ngầm của từ) TỰ NHIÊN và CHÍNH XÁC nhất ở cấp độ C2?",
                                [
                                    "Ostensibly introduced to streamline customs, the directive quietly shielded domestic monopolies.",
                                    "Ostentatiously introduced to streamline customs, the directive quietly shielded domestic monopolies.",
                                    "Doctors praised the insidious recovery of the patient's immune system over six weeks.",
                                    "Human-rights advocates admired her complicit dedication to rescuing refugees.",
                                ],
                                "Ostensibly introduced to streamline customs, the directive quietly shielded domestic monopolies.",
                                "'Ostensibly' báo hiệu chính xác sự đối lập giữa lý do công bố bề ngoài và mục đích thật ('quietly shielded monopolies'); câu B nhầm sang 'ostentatiously' (phô trương), câu C & D xung đột sắc thái tiêu cực của 'insidious' và 'complicit'.",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C2 U1.1] Điền danh từ C2 (sự khan hiếm/ít ỏi đáng thất vọng về bằng chứng): 'Given the ___ of peer-reviewed replication studies, clinical guidelines remained cautious.'",
                                ["paucity"],
                                "'given the paucity of [evidence/data]' = xét sự khan hiếm ít ỏi của bằng chứng.",
                                hint="Danh từ 7 chữ cái bắt đầu bằng 'pauc...'",
                            ),
                            _match(
                                "[C2 U1.1] Nối từ vựng C2 với sắc thái ngữ nghĩa chuẩn xác:",
                                {
                                    "intransigent": "cứng đầu cực đoan, từ chối mọi thỏa hiệp hợp lý (phê phán)",
                                    "insidious": "âm ỉ lan rộng một cách độc hại khó nhận biết sớm",
                                    "equivocal": "nước đôi, cố tình mập mờ né tránh cam kết rõ ràng",
                                    "complicit in": "đồng lõa hoặc làm ngơ tiếp tay cho hành vi sai trái",
                                },
                                "Phân định chính xác hào quang sắc thái là năng lực cốt lõi phân biệt C2 với C1.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u1-l2-formulaic-subjunctive-lest-idioms",
                        "title": "Bài 1.2: Thức Giả định Cổ điển & Công thức C2 (Lest + S + V-bare, Suffice it to say, Far be it from)",
                        "skill_focus": "grammar",
                        "objective": "Làm chủ cấu trúc 'lest + S + (should) + V-bare', các quán ngữ giả định bậc C2 (suffice it to say, far be it from me to..., be that as it may, come what may) và sắc thái Mandative Subjunctive tinh vi.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Sử dụng chuẩn xác liên từ cảnh báo phòng ngừa 'lest + S + V-bare / should V-bare' (= for fear that / để tránh nguy cơ...).",
                                "Tích hợp tự nhiên các quán ngữ Formulaic Subjunctive bậc C2: 'Suffice it to say (that)...', 'Far be it from [someone] to...', 'So be it', 'Come what may'.",
                            ],
                            "introduction": "Nếu ở C1 bạn dùng Mandative Subjunctive sau các động từ quy chế ('stipulate that...'), thì ở C2 bạn làm chủ luôn lớp trầm tích tinh tế nhất của Thức Giả định trong tiếng Anh hiện đại: liên từ phòng ngừa 'lest' và các cấu trúc quán ngữ cô đọng giúp chuyển giọng văn từ phân tích khô khan sang hùng biện có chiều sâu văn hóa.",
                            "grammar": [
                                {
                                    "title": "1. Liên từ Phòng ngừa 'Lest' + Subjunctive (V-bare / should + V-bare)",
                                    "formula": "Main Clause + , + lest + Subject + V-bare (hoặc should + V-bare)  [LƯU Ý: Bản thân 'lest' ĐÃ MANG NGHĨA PHỦ ĐỊNH 'để khỏi / kẻo mà' — TUYỆT ĐỐI KHÔNG thêm 'not'!]",
                                    "usage": "Dùng trong văn viết học thuật, lịch sử, pháp lý và xã luận bậc C2 để nêu rủi ro mà hành động chính nhằm ngăn chặn.",
                                    "examples": [
                                        "Central bankers calibrated their remarks with extreme care, lest an ambiguous phrase trigger bond-market panic.",
                                        "Archival testimonies must be digitized promptly, lest fragile magnetic tapes deteriorate beyond recovery.",
                                    ],
                                    "common_mistakes": [
                                        "Chia thêm '-s' hoặc quá khứ sau 'lest': Sai 'lest an ambiguous phrase triggers / triggered panic' -> ✓ phải dùng giả định nguyên mẫu 'trigger' (hoặc 'should trigger')!",
                                        "Phủ định kép sai nghĩa: Sai 'lest the witness not forget' -> ✓ 'lest the witness forget' (= để nhân chứng khỏi quên).",
                                    ],
                                },
                                {
                                    "title": "2. Formulaic Subjunctive Expressions (Quán ngữ Giả định Cố định C2)",
                                    "formula": "Suffice it to say (that) + Clause (Chỉ cần nói ngắn gọn rằng...)  |  Far be it from [me / this committee] to + V-bare, yet/but... (Tôi chẳng dám/không hề có ý..., nhưng...)  |  Come what may (Dù có chuyện gì xảy ra đi nữa)",
                                    "usage": "'Suffice it to say' giúp cắt bỏ phần liệt kê chi tiết không cần thiết một cách sắc sảo (rhetorical compression). 'Far be it from...' là công cụ rào đón khiêm nhường – sắc lạnh (praeteritio) trước khi đưa ra một nhận xét chí mạng.",
                                    "examples": [
                                        "Without rehearsing every procurement delay, suffice it to say that oversight mechanisms proved woefully inadequate.",
                                        "Far be it from an external auditor to dictate clinical staffing, yet leaving night wards unsupervised invites disaster.",
                                    ],
                                    "common_mistakes": [
                                        "Chia sai động từ thành 'Suffices it to say' hoặc 'Far is it from me' -> đây là hóa thạch giả định, LUÔN giữ nguyên mẫu 'Suffice' và 'be'!",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Viết lại mệnh đề phòng ngừa sang 'lest' & Rút gọn bằng 'Suffice it to say'",
                                "steps": [
                                    "Chuyển sang 'lest': 'Judges sequestered the jury so that sensational headlines would not bias deliberations.' -> 'Judges sequestered the jury, lest sensational headlines bias deliberations.'",
                                    "Sửa lỗi hóa thạch giả định: 'Suffices it to say that far was it from the board to endorse fraud.' -> 'Suffice it to say that far be it from the board to endorse fraud.'",
                                ],
                                "worked_example": "Inspectors sealed the valve immediately, lest trace contaminants seep into the municipal aquifer.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu xã luận C2 sử dụng Formulaic Subjunctive",
                                "task": "Viết 3 câu: (1) dùng ', lest + chủ ngữ số ít + V-bare', (2) mở đầu bằng 'Suffice it to say that...', (3) mở đầu bằng 'Far be it from [someone] to..., yet...'.",
                                "self_check": [
                                    "Chủ ngữ số ít sau 'lest' vẫn đi với động từ nguyên mẫu không '-s' và không có 'not'.",
                                    "Giữ nguyên 'Suffice' (không '-s') và 'Far be it' (không đổi sang 'is/was').",
                                ],
                            },
                            "summary": [
                                "'lest + S + V-bare / should V-bare' mang nghĩa phòng ngừa 'kẻo mà / để tránh việc...' (không chia -s/-ed, không thêm 'not').",
                                "Các quán ngữ giả định C2 luôn bất biến ở dạng nguyên mẫu: 'Suffice it to say', 'Far be it from... to...', 'Be that as it may', 'Come what may'.",
                            ],
                            "knowledge_connection": {
                                "previous": "Đẩy hệ thống Mandative Subjunctive của C1 lên trọn vẹn phổ Thức Giả định bậc C2.",
                                "next": "Đọc hiểu bài phê bình pháp lý – hiến chế dài vận dụng các cấu trúc này ở Bài 1.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U1.2] Chọn câu sử dụng liên từ 'lest' hoàn toàn chuẩn xác về cả ngữ pháp lẫn ngữ nghĩa C2:",
                                [
                                    "The historiography committee cross-checked every diary fragment, lest later fabrications distort the archival record.",
                                    "The historiography committee cross-checked every diary fragment, lest later fabrications distorted the archival record.",
                                    "The historiography committee cross-checked every fragment, lest a fabrication does not distort the record.",
                                    "Lest the archival record distorts, every diary fragment cross-checked.",
                                ],
                                "The historiography committee cross-checked every diary fragment, lest later fabrications distort the archival record.",
                                "Sau 'lest', động từ ở thức giả định nguyên mẫu không chia ('distort'), bản thân 'lest' đã mang nghĩa 'để khỏi/kẻo' nên không dùng phủ định 'does not'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C2 U1.2] Điền động từ giả định bất biến mở đầu quán ngữ 'Chỉ cần nói ngắn gọn rằng...': '___ it to say that the merger's promised synergies failed to materialize.'",
                                ["Suffice", "suffice"],
                                "Quán ngữ Formulaic Subjunctive cố định: 'Suffice it to say (that)...' (luôn dùng 'Suffice', không thêm '-s').",
                                hint="Động từ 7 chữ cái bắt đầu bằng 'Suff...'",
                            ),
                            _order(
                                "[C2 U1.2] Sắp xếp các cụm thành câu rào đón sắc sảo chuẩn C2 với 'Far be it from':",
                                ["Far be it", "from external reviewers", "to micromanage", "curricula, yet", "baseline rigor", "remains non-negotiable."],
                                "'Far be it from [X] to [V-bare], yet...' là công thức tu từ bậc C2 giúp rào đón phạm vi thẩm quyền trước khi nhấn mạnh nguyên tắc cốt lõi.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u1-l3-constitutional-precision-reading",
                        "title": "Bài 1.3: Đọc sâu Ngôn ngữ Pháp chế & Sắc thái Quyền lực — The Architecture of Ambiguity",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài tiểu luận phân tích diễn ngôn pháp lý bậc C2 (~295 từ), phân biệt 'constructive ambiguity' trong ngoại giao với 'equivocal drafting' làm rỗng trách nhiệm giải trình.",
                        "estimated_minutes": 27,
                        "content": {
                            "learning_objectives": [
                                "Phân tích ranh giới tinh vi giữa sự mơ hồ có chủ đích để đạt đồng thuận hiệp ước và sự mập mờ nguy hiểm trong luật bảo vệ công dân.",
                                "Nhận diện tác động tu từ của 'lest', 'ostensible', 'intransigent', 'paucity', và Mandative Subjunctive trong văn bản bậc C2.",
                            ],
                            "introduction": "Ở cấp độ C2, bạn không chỉ đọc để lấy thông tin mà đọc như một nhà phê bình văn bản: vì sao một đạo luật lại cố tình chọn cụm 'reasonable endeavors' thay vì 'mandatory obligation'? Ai được hưởng lợi từ khoảng mờ ngữ nghĩa đó?",
                            "reading": {
                                "title": "Constructive Ambiguity or Statutory Evasion? Precision in Public Law",
                                "passage": (
                                    "Diplomatic historians occasionally praise 'constructive ambiguity'—the art of crafting treaty language elastic enough to let two intransigent adversaries claim domestic victory without walking out of talks. "
                                    "In multilateral ceasefires or preliminary trade communiqués, a measure of lexical elasticity may indeed keep fragile dialogue alive, lest premature specificity collapse negotiations altogether.\n\n"
                                    "Transplanted into domestic consumer or environmental statutes, however, such equivocal drafting becomes insidious. "
                                    "When a clean-water bill stipulates merely that industrial dischargers 'take all practicable steps commensurate with prevailing market conditions,' its ostensible rigor dissolves upon enforcement. "
                                    "Without rehearsing every failed prosecution of the past decade, suffice it to say that well-funded defendants routinely exploit elastic qualifiers to defer filtration upgrades indefinitely. "
                                    "Regulators left with a paucity of bright-line thresholds find themselves tacitly complicit in the very pollution the statute promised to curb.\n\n"
                                    "Rule-of-law integrity demands that legislative prose distinguish diplomacy from domestic command. "
                                    "Where fundamental health or civil rights are at stake, statutes must mandate that compliance thresholds be expressed in verifiable units and that ministerial exemptions not be granted behind closed doors. "
                                    "Clarity in law is rarely an enemy of nuance; more often, it is the sole bulwark against unaccountable discretion."
                                ),
                                "translation": (
                                    "Các sử gia ngoại giao đôi khi ca ngợi 'sự mơ hồ mang tính xây dựng'—nghệ thuật gọt giũa ngôn từ hiệp ước đủ co giãn để hai đối thủ cứng rắn cực đoan cùng có thể tuyên bố chiến thắng trước dư luận trong nước mà không bỏ ngang bàn đàm phán. "
                                    "Trong các thỏa thuận ngừng bắn đa phương hay thông cáo thương mại sơ bộ, một mức độ co giãn từ vựng quả thực có thể giữ cho đối thoại mong manh tiếp tục sống sót, kẻo sự chi tiết quá sớm làm sụp đổ hoàn toàn cuộc thương lượng.\n\n"
                                    "Thế nhưng khi bị cấy ghép sang các đạo luật bảo vệ người tiêu dùng hoặc môi trường trong nước, lối soạn thảo nước đôi như vậy lại trở nên ngấm ngầm độc hại. "
                                    "Khi một dự luật nước sạch chỉ quy định rằng các đơn vị xả thải công nghiệp 'thực hiện mọi bước khả thi tương xứng với điều kiện thị trường hiện hành', vẻ nghiêm ngặt bề ngoài của nó lập tức tan biến ngay ở khâu thực thi. "
                                    "Không cần nhắc lại từng vụ truy tố thất bại suốt thập kỷ qua, chỉ cần nói ngắn gọn rằng các bị đơn lắm tiền nhiều của thường xuyên lợi dụng những tính từ rào đón co giãn ấy để trì hoãn nâng cấp hệ thống lọc vô thời hạn. "
                                    "Các cơ quan quản lý bị bỏ lại với sự thiếu hụt trầm trọng các ngưỡng ranh giới rõ ràng rốt cuộc lại trở nên ngầm tiếp tay cho chính nạn ô nhiễm mà đạo luật hứa hẹn kiềm chế.\n\n"
                                    "Tính liêm chính của pháp quyền đòi hỏi văn xuôi lập pháp phải phân biệt rạch ròi giữa ngoại giao và mệnh lệnh quốc nội. "
                                    "Ở những nơi sức khỏe nền tảng hoặc quyền công dân bị đặt lên bàn cân, các đạo luật phải bắt buộc thể hiện ngưỡng tuân thủ bằng đơn vị đo kiểm chứng được và quy định không được phép cấp miễn trừ cấp bộ sau cánh cửa đóng kín. "
                                    "Sự minh xác trong luật pháp hiếm khi là kẻ thù của sự tinh tế; thường xuyên hơn, nó là thành trì duy nhất chống lại quyền tự quyết vô trách nhiệm."
                                ),
                                "strategy_tips": [
                                    "Phân tích cụm danh từ chuyên môn cực đắt ở đoạn 2: 'elastic qualifiers' (các từ hạn định co giãn như 'practicable', 'prevailing market conditions') vs. 'bright-line thresholds' (các ngưỡng ranh giới rạch ròi không thể cãi chày cãi cối).",
                                    "Thưởng thức câu kết mang phong cách châm ngôn triết lý pháp quyền chuẩn C2: 'Clarity in law is rarely an enemy of nuance; more often, it is the sole bulwark against unaccountable discretion.'",
                                ],
                                "key_vocabulary": [
                                    {"word": "constructive ambiguity", "meaning": "sự mơ hồ có chủ đích nhằm giữ các bên bất đồng tiếp tục đối thoại"},
                                    {"word": "elastic qualifiers", "meaning": "những từ ngữ rào đón có độ co giãn lớn dễ bị lách luật"},
                                    {"word": "bright-line thresholds", "meaning": "các ngưỡng quy định rạch ròi, định lượng rõ trắng đen"},
                                    {"word": "bulwark (against)", "meaning": "thành trì vững chắc bảo vệ chống lại (/ˈbʊl.wɚk/)"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Mổ xẻ kỹ thuật đối lập ngữ cảnh (Genre Contrast) của tác giả",
                                "steps": [
                                    "Vì sao cùng một kỹ thuật 'lexical elasticity' lại được tác giả chấp nhận ở đoạn 1 nhưng lên án là 'insidious' ở đoạn 2?",
                                    "Chỉ ra cách cụm 'take all practicable steps commensurate with prevailing market conditions' vô hiệu hóa đạo luật nước sạch trên thực tế.",
                                ],
                                "worked_example": "Treaty communiqués need face-saving elasticity to prevent walkouts; domestic enforcement statutes need bright-line thresholds to prevent endless corporate deferral.",
                            },
                            "independent_practice": {
                                "title": "Biên tập một điều khoản mơ hồ thành quy phạm C2 chặt chẽ (80–100 từ)",
                                "task": "Cho câu quy định lỏng lẻo: 'Platforms should try to remove harmful deepfakes within a reasonable timeframe if convenient.' Hãy viết 2 câu phê bình độ 'equivocal/ostensible' của nó (dùng 'lest' hoặc 'suffice it to say'), rồi viết 1 câu quy chế thay thế dùng Mandative Subjunctive với 'bright-line threshold'.",
                                "self_check": [
                                    "Dùng đúng 'lest + S + V-bare'.",
                                    "Câu quy chế thay thế có mốc thời gian/định lượng cụ thể và không chia '-s' ở động từ giả định.",
                                ],
                            },
                            "summary": [
                                "Đọc hiểu bậc C2 đánh giá ngôn ngữ đặt trong hệ sinh thái thể chế của nó: sự uyển chuyển cứu vãn một bản thông cáo ngoại giao lại chính là lỗ hổng phá hỏng một đạo luật thực thi nội địa.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết tinh vi sắc thái từ vựng Bài 1.1 và toàn bộ hệ thống Subjunctive Bài 1.2 trong văn bản luật học – chính trị.",
                                "next": "Luyện nghe phiên tranh biện soạn thảo điều ước quốc tế xoay quanh từng chữ giả định ở Bài 1.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U1.3] Vì sao tác giả cho rằng cụm 'take all practicable steps commensurate with prevailing market conditions' làm tan biến sự nghiêm ngặt bề ngoài ('ostensible rigor') của đạo luật nước sạch?",
                                [
                                    "Vì các từ hạn định co giãn ấy thiếu ngưỡng định lượng rạch ròi, cho phép doanh nghiệp viện cớ điều kiện thị trường để trì hoãn nâng cấp hệ thống lọc vô thời hạn.",
                                    "Vì cụm từ pháp lý đó cấm tuyệt đối mọi hoạt động sản xuất công nghiệp dọc các lưu vực sông bất kể nhà máy có lắp đặt thiết bị lọc hay không.",
                                    "Vì nó buộc tòa án hành chính phải tuyên án phạt tù ngay lập tức đối với mọi giám đốc nhà máy vi phạm mà không cần mở phiên điều trần xét xử.",
                                    "Vì tính từ 'commensurate' là một từ cổ đã bị loại bỏ khỏi hệ thống từ vựng lập pháp và không còn giá trị ràng buộc trong án lệ hiện đại.",
                                ],
                                "Vì các từ hạn định co giãn ấy thiếu ngưỡng định lượng rạch ròi, cho phép doanh nghiệp viện cớ điều kiện thị trường để trì hoãn nâng cấp hệ thống lọc vô thời hạn.",
                                "Đoạn 2 chỉ rõ các bị đơn lợi dụng 'elastic qualifiers to defer filtration upgrades indefinitely' do thiếu 'bright-line thresholds'.",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C2 U1.3] Tác giả chấp nhận giá trị của 'constructive ambiguity' trong bối cảnh cụ thể nào ở đoạn 1?",
                                [
                                    "Trong các thỏa thuận ngừng bắn đa phương hoặc thông cáo thương mại sơ bộ nhằm giữ cho đối thoại mong manh giữa các đối thủ cứng rắn không bị sụp đổ sớm.",
                                    "Trong các đạo luật nội địa quy định tiêu chuẩn bảo vệ người tiêu dùng, ngưỡng an toàn nguồn nước uống và trách nhiệm bồi thường môi trường.",
                                    "Trong các văn bản cấp phép miễn trừ bí mật được ban hành sau cánh cửa đóng kín của bộ ngành mà không công bố cho cơ quan lập pháp.",
                                    "Trong các báo cáo kiểm toán tài chính bắt buộc hằng năm gửi tới ủy ban chứng khoán của các tập đoàn niêm yết quy mô lớn.",
                                ],
                                "Trong các thỏa thuận ngừng bắn đa phương hoặc thông cáo thương mại sơ bộ nhằm giữ cho đối thoại mong manh giữa các đối thủ cứng rắn không bị sụp đổ sớm.",
                                "Đoạn 1 phân định rõ phạm vi hữu ích của nó: 'In multilateral ceasefires or preliminary trade communiqués... lest premature specificity collapse negotiations altogether.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C2 U1.3] Đúng hay Sai: Ở câu kết bài, tác giả lập luận rằng sự rõ ràng minh xác trong luật pháp luôn đối nghịch với sự tinh tế nên cần trao quyền tự quyết không giới hạn cho quan chức.",
                                False,
                                "Sai — câu kết khẳng định ngược lại: 'Clarity in law is rarely an enemy of nuance; more often, it is the sole bulwark against unaccountable discretion.'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u1-l4-treaty-drafting-nuance-listening",
                        "title": "Bài 1.4: Luyện nghe Soạn thảo Hiến chương C2 — Debating 'Shall', 'Should' & Subjunctive Clauses",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu cuộc đấu trí ngôn từ bậc C2 giữa hai cố vấn pháp lý khi chốt từng động từ trong điều khoản hiệp ước AI xuyên biên giới.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt hậu quả pháp lý giữa 'endeavor to notify' (nỗ lực thông báo — không chế tài) và 'stipulate that the operator notify within twenty-four hours' (nghĩa vụ bắt buộc).",
                                "Nghe bắt sắc thái mỉa mai lịch lãm trong 'Far be it from me to question their goodwill, yet...' và cấu trúc 'lest'.",
                            ],
                            "introduction": "Ở cấp độ C2 của luật quốc tế và quản trị tập đoàn, cuộc chiến lớn nhất diễn ra xung quanh một động từ đơn lẻ trong bản dự thảo: đổi 'stipulate that each state disclose' thành 'encourage states to consider disclosing' là biến một nghĩa vụ thành lời chúc xã giao.",
                            "listening": _c2_listening(
                                scenario="Phiên rà soát ngôn từ cuối cùng của Hiệp định An toàn Mô hình Tiên phong giữa Cố vấn Pháp lý Trưởng (Dr. Thorne) và Trưởng đoàn Đàm phán Thương mại (Ambassador Ren).",
                                transcript=(
                                    "Ambassador Ren: Dr. Thorne, Industry delegates remain intransigent on Article Seven. If we soften the clause so signatories 'endeavor to report severe capability anomalies in due course,' everyone signs tonight.\n"
                                    "Dr. Thorne: And what, precisely, would we be signing, Ambassador? Suffice it to say that 'endeavor in due course' is the oldest escape hatch in regulatory drafting. An ostensible reporting duty without a clock leaves frontier labs free to withhold incident logs for months.\n"
                                    "Ambassador Ren: Far be it from me to defend corporate secrecy, Arthur, yet push too hard on bright-line penalties and two major jurisdictions walk out—lest domestic courts hold their champions liable.\n"
                                    "Dr. Thorne: Then let's separate liability from disclosure rather than gutting the verb. Retain the mandative core—the treaty must stipulate that any critical containment breach be reported to the joint secretariat within forty-eight hours—while adding a safe-harbor proviso ensuring that timely self-reporting not be used as punitive evidence in civil suits. That removes their pretext for equivocation without rendering oversight toothless."
                                ),
                                transcript_vi=(
                                    "Đại sứ Ren: Tiến sĩ Thorne à, các đại biểu phía doanh nghiệp vẫn cứng rắn không nhượng bộ ở Điều Bảy. Nếu chúng ta làm mềm điều khoản thành các bên ký kết 'nỗ lực báo cáo các bất thường năng lực nghiêm trọng vào thời điểm thích hợp', tất cả sẽ đặt bút ký ngay tối nay.\n"
                                    "Tiến sĩ Thorne: Và chính xác thì chúng ta sẽ ký vào cái gì đây, thưa Đại sứ? Chỉ cần nói ngắn gọn rằng 'nỗ lực vào thời điểm thích hợp' là lối thoát hiểm lâu đời nhất trong nghề soạn thảo quy chế. Một nghĩa vụ báo cáo bề ngoài mà không có đồng hồ đếm ngược sẽ để mặc các phòng thí nghiệm tiên phong tự do giấu nhẹm nhật ký sự cố suốt hàng tháng trời.\n"
                                    "Đại sứ Ren: Tôi đâu dám bênh vực sự bưng bít của doanh nghiệp, Arthur, nhưng ép quá gắt vào các chế tài ranh giới cứng là hai quốc gia lớn sẽ bỏ khỏi bàn đàm phán ngay—vì sợ tòa án trong nước quy trách nhiệm pháp lý cho các tập đoàn mũi nhọn của họ.\n"
                                    "Tiến sĩ Thorne: Vậy hãy tách trách nhiệm bồi thường ra khỏi nghĩa vụ khai báo thay vì rút ruột động từ chính. Hãy giữ nguyên lõi giả định bắt buộc—hiệp ước phải quy định mọi sự cố rò rỉ nghiêm trọng đều phải được báo cáo lên ban thư ký liên hợp trong vòng 48 giờ—đồng thời bổ sung điều khoản vùng an toàn bảo đảm rằng việc tự giác báo cáo đúng hạn không bị dùng làm bằng chứng trừng phạt trong các vụ kiện dân sự. Cách đó tước bỏ cái cớ nói nước đôi của họ mà không biến cơ chế giám sát thành vô hiệu."
                                ),
                                key_expressions=[
                                    "'endeavor in due course' is the oldest escape hatch (phê phán sắc lẹm cụm từ co giãn dùng để lách nghĩa vụ)",
                                    "separating liability from disclosure rather than gutting the verb (giải pháp thiết kế pháp lý bậc thầy: không làm yếu động từ nghĩa vụ mà tháo gỡ nỗi sợ kiện tụng)",
                                    "a safe-harbor proviso ensuring that timely self-reporting not be used... (điều khoản vùng an toàn dùng Mandative Subjunctive phủ định bị động)",
                                    "rendering oversight toothless (biến cơ chế giám sát thành 'không răng' — bất lực vô hiệu)",
                                ],
                                listening_strategy="So sánh hai bản thảo Điều 7: (1) Bản mềm của Ren ('endeavor... in due course' -> vô hiệu) vs. (2) Bản sắc bén của Thorne (giữ cứng mốc 48 giờ 'stipulate that... breach be reported within 48h' + thêm 'safe-harbor proviso' bảo vệ người báo cáo đúng hạn).",
                            ),
                            "guided_practice": {
                                "title": "Giải mã thiết kế pháp lý 'Hard Verb + Safe-Harbor Proviso'",
                                "steps": [
                                    "Vì sao Dr. Thorne gọi cụm 'endeavor in due course' là 'an ostensible reporting duty' và 'the oldest escape hatch'?",
                                    "Điều khoản 'safe-harbor proviso' giải quyết chính xác nỗi sợ nào mà Đại sứ Ren nêu sau chữ 'lest'?",
                                ],
                                "worked_example": "Fear: 'lest domestic courts hold champions liable' -> Solution: mandatory 48h disclosure + safe-harbor rule ('that timely self-reporting not be used as punitive evidence').",
                            },
                            "independent_practice": {
                                "title": "Luyện nói bảo vệ độ chính xác của điều khoản trong 75 giây",
                                "task": "Đóng vai cố vấn pháp chế phản bác đề xuất đổi 'must encrypt customer backups within 24 hours' thành 'should endeavor to secure backups where feasible', dùng 'Suffice it to say', 'ostensible', và đề xuất 1 điều khoản Mandative Subjunctive rõ ràng.",
                                "self_check": [
                                    "Phát âm đúng trọng âm 'in-TRAN-si-gent' và 'e-QUIV-o-ca-tion'.",
                                    "Giữ nguyên mẫu 'be / not be' trong mệnh đề giả định.",
                                ],
                            },
                            "summary": [
                                "Ở bậc C2, phân tích ngôn từ gắn liền với thiết kế thể chế: không dùng từ ngữ mập mờ để mua sự đồng thuận giả tạo khi có thể tháo gỡ xung đột bằng điều khoản điều kiện minh định.",
                            ],
                            "knowledge_connection": {
                                "previous": "Trải nghiệm trực tiếp cuộc đấu trí giữa 'elastic qualifiers' và 'bright-line subjunctives' từ Bài 1.3.",
                                "next": "Tự tay soạn thảo & biên tập sắc thái điều khoản quy phạm bậc C2 ở Bài 1.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U1.4] Tiến sĩ Thorne phê phán cụm từ đề xuất 'endeavor to report... in due course' vì lý do gì?",
                                [
                                    "Đó là lối thoát hiểm kinh điển thiếu mốc thời gian ràng buộc, cho phép các phòng thí nghiệm trì hoãn cung cấp nhật ký sự cố suốt nhiều tháng.",
                                    "Cụm từ đề xuất đó áp đặt mức phạt tài chính quá nghiêm khắc khiến các phòng thí nghiệm vừa và nhỏ phải đóng cửa ngay khi xảy ra sự cố.",
                                    "Nó áp đặt thời hạn báo cáo sự cố sinh học chỉ trong vòng hai giờ đồng hồ nên hoàn toàn bất khả thi về mặt vận hành kỹ thuật thực tế.",
                                    "Động từ 'endeavor' là thuật ngữ văn chương cổ không bao giờ được phép sử dụng trong các văn kiện và công ước ngoại giao đa phương.",
                                ],
                                "Đó là lối thoát hiểm kinh điển thiếu mốc thời gian ràng buộc, cho phép các phòng thí nghiệm trì hoãn cung cấp nhật ký sự cố suốt nhiều tháng.",
                                "Dr. Thorne gọi thẳng đó là 'the oldest escape hatch in regulatory drafting... An ostensible reporting duty without a clock'.",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C2 U1.4] Giải pháp đột phá mà Tiến sĩ Thorne đưa ra để vừa giữ tính ràng buộc giám sát vừa tháo gỡ lo ngại kiện tụng của hai quốc gia lớn là gì?",
                                [
                                    "Giữ nguyên quy định bắt buộc báo cáo trong 48 giờ nhưng thêm điều khoản vùng an toàn bảo đảm việc tự báo cáo đúng hạn không bị dùng làm bằng chứng trừng phạt trong kiện tụng dân sự.",
                                    "Xóa bỏ hoàn toàn Điều Bảy về nghĩa vụ báo cáo sự cố khỏi bản dự thảo hiệp định để đổi lấy chữ ký thông qua ngay của hai nước lớn.",
                                    "Trao toàn quyền cho các tập đoàn tự đánh giá rủi ro và tự quyết định thời điểm thuận tiện nhất để thông báo sự cố cho cơ quan giám sát.",
                                    "Chuyển giao toàn bộ thẩm quyền xét xử các vụ kiện bồi thường dân sự sang hội đồng trọng tài tự quản do chính hiệp hội doanh nghiệp lập ra.",
                                ],
                                "Giữ nguyên quy định bắt buộc báo cáo trong 48 giờ nhưng thêm điều khoản vùng an toàn bảo đảm việc tự báo cáo đúng hạn không bị dùng làm bằng chứng trừng phạt trong kiện tụng dân sự.",
                                "Ông tách bạch 'liability from disclosure': giữ 'stipulate that any breach be reported within 48 hours' kèm 'safe-harbor proviso ensuring that timely self-reporting not be used as punitive evidence'.",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C2 U1.4] Đúng hay Sai: Cụm 'without rendering oversight toothless' có nghĩa là không biến cơ chế giám sát trở nên bất lực, mất hết hiệu lực thực thi.",
                                True,
                                "Đúng — ẩn dụ 'toothless' (không có răng) trong tiếng Anh pháp lý – chính sách chỉ một đạo luật/cơ quan giám sát không có thực quyền chế tài.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-subjunctive-precision",
                        "title": "Bài 1.5: Thực hành C2 — Mandative & Formulaic Subjunctive cùng Vi Sắc thái Từ vựng Pháp chế",
                        "skill_focus": "writing",
                        "objective": "Dùng chính xác thức giả định trang trọng (recommend/insist/stipulate that + S + V-bare, lest, suffice it to say) và kiểm soát semantic prosody trong Bản Phản biện & Soạn thảo Quy chế C2 (230–270 từ).",
                        "estimated_minutes": 30,
                        "content": {
                            "learning_objectives": [
                                "Kiểm soát tuyệt đối sắc thái từ đồng nghĩa gần và toàn bộ các biến thể Mandative / Formulaic Subjunctive trong văn viết quy phạm bậc C2.",
                                "Trình bày miệng phần bảo vệ ngôn từ dự thảo (Drafting Defense) trong 90 giây trước hội đồng.",
                            ],
                            "introduction": "Bài thực hành tổng hợp Unit 1 (nâng cấp toàn diện bài cốt lõi về Mandative Subjunctive & Sắc thái từ vựng C2) đặt bạn vào vai trò người chắp bút cho một hiến chương quản trị: nơi mỗi tính từ được chọn đều mang đúng sức nặng đạo đức và mỗi động từ giả định đều khóa chặt một lỗ hổng lách luật.",
                            "vocabulary": [
                                {
                                    "word": "stipulate",
                                    "reading": "/ˈstɪp.jə.leɪt/",
                                    "pos": "verb",
                                    "meaning": "quy định rõ ràng như một điều kiện bắt buộc trong hợp đồng, hiến chương hoặc đạo luật",
                                    "example": "The charter stipulates that every member institution submit audited safety logs semi-annually.",
                                    "example_vi": "Bản hiến chương quy định rõ mọi tổ chức thành viên phải nộp nhật ký an toàn có kiểm toán sáu tháng một lần.",
                                    "collocations": ["expressly stipulate that...", "stipulated threshold"],
                                    "context": "Động từ kích hoạt Mandative Subjunctive chuẩn mực nhất của văn phong pháp chế C2.",
                                    "common_mistake": "Thêm giới từ 'stipulate on that' -> dùng trực tiếp 'stipulate that + S + V-bare'.",
                                },
                                {
                                    "word": "adhere (to)",
                                    "reading": "/ədˈhɪr/",
                                    "pos": "verb",
                                    "meaning": "tuân thủ chặt chẽ, bám sát nghiêm ngặt (quy trình, hiến chương, nguyên tắc)",
                                    "example": "It is imperative that every subcontractor adhere strictly to zero-trust encryption protocols.",
                                    "example_vi": "Điều tối cần thiết là mọi nhà thầu phụ phải tuân thủ nghiêm ngặt các giao thức mã hóa không tin cậy mặc định.",
                                    "collocations": ["adhere strictly to", "strict adherence to"],
                                    "context": "Danh từ là 'adherence to' — sắc thái kỷ luật tự giác và bền bỉ hơn 'follow'.",
                                    "common_mistake": "Dùng sai giới từ 'adhere with' -> ✓ luôn đi với 'to': 'adhere to'.",
                                },
                            ],
                            "grammar": [
                                {
                                    "title": "Mandative & Formulaic Subjunctive — Tổng phổ Độ chính xác Bậc C2",
                                    "formula": "[insist / recommend / stipulate / imperative / vital] + that + S + V-bare / be + V3 / not + V-bare  |  , lest + S + V-bare  |  Suffice it to say (that)... / Far be it from X to...",
                                    "usage": "Dùng trong văn bản pháp lý, nghị quyết học thuật, hiến chương quản trị và bình luận cao cấp bậc C2.",
                                    "examples": [
                                        "The committee recommended that the framework be revised before ratification.",
                                        "It is imperative that every stakeholder adhere to the protocol, lest fragmented exemptions erode collective security.",
                                    ],
                                    "common_mistakes": [
                                        "Sai: 'It is vital that he submits...' -> ✓ Chuẩn giả định C2: 'It is vital that he submit...'",
                                        "Sai: 'lest exemptions eroded / do not erode' -> ✓ 'lest exemptions erode'.",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Bảo vệ ngôn từ dự thảo quy chế (90 giây) trước đề xuất làm mềm điều khoản kiểm toán",
                                "scenario": "Một thành viên ủy ban đề nghị thay câu 'stipulates that conflict-of-interest disclosures be published prior to voting' bằng cụm mềm mỏng 'encourages members to share relevant affiliations where appropriate'. Hãy bảo vệ bản thảo gốc.",
                                "sample_dialogue": [
                                    "Committee Member: Isn't 'stipulates that disclosures be published' overly rigid? Surely 'encourages members to share affiliations where appropriate' sounds more collegial.",
                                    "You: Far be it from me to disparage collegiality, yet 'where appropriate' reduces conflict-of-interest governance to a voluntary courtesy. Without rehearsing past procurement controversies, suffice it to say that equivocal disclosure rules invite insidious erosion of public confidence. To protect both the institution and honest members themselves, our charter must expressly stipulate that financial affiliations be declared in writing forty-eight hours prior to any vote, and that conflicted delegates recuse themselves from deliberations—lest even an ostensible appearance of bias taint the outcome.",
                                ],
                                "useful_phrases": [
                                    "Far be it from me to disparage [value], yet '[elastic phrase]' reduces governance to...",
                                    "Suffice it to say that equivocal rules invite insidious erosion of...",
                                    "Our charter must expressly stipulate that [X] be declared... and that [Y] recuse themselves, lest...",
                                ],
                                "pronunciation_focus": "Phát âm thật sắc và dứt khoát âm cuối của động từ nguyên mẫu không chia ('that a delegate re-CUSE', 'that records BE declared', 'lest bias TAINT') để làm nổi bật giọng điệu hiến chương C2.",
                            },
                            "writing": {
                                "prompt": "Viết Bản Phản biện & Đề xuất Ngôn từ Quy chế (Statutory Drafting Critique & Charter Clause, 230–270 từ) bác bỏ một dự thảo quy định mơ hồ trong lĩnh vực nghiên cứu khoa học, tài chính hoặc dữ liệu công và thay thế bằng điều khoản chuẩn C2.",
                                "word_count_target": "230–270 từ",
                                "instructions": "Bắt buộc tích hợp tự nhiên và đúng ngữ pháp: (1) ít nhất 2 mệnh đề Mandative Subjunctive (có cả khẳng định và phủ định/bị động), (2) 1 mệnh đề phòng ngừa với ', lest + S + V-bare', (3) 1 quán ngữ Formulaic Subjunctive ('Suffice it to say' hoặc 'Far be it from...'), và (4) ít nhất 4 từ vựng sắc thái Unit 1 (ostensible, insidious, paucity, equivocal, intransigent, complicit, stipulate, adhere to).",
                                "sample_answer": (
                                    "Draft Article 4 of the Research Integrity Code currently proposes that corporate-funded laboratories 'endeavor to archive Negative trial data within a commercially reasonable period.' "
                                    "Ostensibly crafted to balance intellectual property with scientific openness, such equivocal phrasing renders the mandate unenforceable in practice.\n\n"
                                    "Without cataloging every suppressed clinical dataset of the past twenty years, suffice it to say that elastic qualifiers like 'commercially reasonable' routinely allow sponsors to bury unfavorable findings indefinitely. "
                                    "This selective silence exerts an insidious distortion on medical meta-analyses: physicians left with a paucity of published null results unknowingly prescribe treatments whose efficacy is overstated. "
                                    "Universities that tolerate indefinite embargoes risk becoming tacitly complicit in skewing clinical evidence.\n\n"
                                    "Far be it from the academic senate to ignore legitimate patent filing windows, yet patent protection requires fixed clocks rather than open-ended discretion. "
                                    "We therefore recommend that Article 4 be redrafted to stipulate expressly that every registered trial upload complete summary outcomes to a public repository within twelve months of data lock, and that sponsor agreements not be permitted to include suppression clauses—lest private commercial convenience override patient safety. "
                                    "It is imperative that every affiliated institute adhere strictly to this bright-line timetable. Suffice it to say that voluntary pledges have repeatedly proved equivocal when commercial milestones loom. Should any sponsor withhold adverse safety telemetry beyond the statutory window, automatic suspension of public grant eligibility must follow—be the offending institution a flagship university hospital or a private consortium—so scientific accountability never yields to institutional expedience."
                                ),
                                "rubric": [
                                    "Điểm mạnh về Độ chính xác Vi Sắc thái (C2): Toàn bộ các từ có semantic prosody đặc thù ('Ostensibly', 'equivocal', 'insidious distortion', 'paucity of', 'tacitly complicit') khớp tuyệt đối với thái độ phê phán học thuật; cần cải thiện nếu dùng từ lệch tông hoặc sáo rỗng.",
                                    "Điểm mạnh về Làm chủ Toàn phổ Giả định: Kết hợp nhuần nhuyễn 'suffice it to say', 'Far be it from...', 'recommend that Article 4 be redrafted to stipulate... that every trial upload... and that sponsor agreements not be permitted...', ', lest... convenience override', và 'imperative that every institute adhere'; cần cải thiện nếu còn chia '-s' hoặc dùng 'do not'.",
                                    "Điểm mạnh về Lập luận Thể chế: Vừa tháo gỡ quan ngại bản quyền hợp lý (cửa sổ 12 tháng cố định) vừa khóa chặt lỗ hổng giấu dữ liệu.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm toán 6 điểm ngữ pháp Giả định trong bài mẫu C2",
                                "steps": [
                                    "Xác định toàn bộ 6 vị trí thức giả định trong bài mẫu: 'suffice it to say', 'Far be it from...', 'be redrafted', 'upload' (với chủ ngữ số ít 'every registered trial'!), 'not be permitted', 'lest... convenience override' (chủ ngữ số ít 'convenience'!), và 'every institute adhere'.",
                                    "Nhận xét vì sao chủ ngữ số ít ('every registered trial', 'convenience', 'every institute') đi kèm động từ không '-s' chính là dấu hiệu nhận diện rõ nhất của trình độ C2.",
                                ],
                                "worked_example": "Singular subject + bare verb ('every trial upload', 'lest convenience override', 'every institute adhere') = unmistakable C2 grammatical mastery.",
                            },
                            "independent_practice": {
                                "title": "Viết Bản Phản biện & Điều khoản Quy chế 230–270 từ",
                                "task": "Chọn một quy định lỏng lẻo trong quản trị doanh nghiệp, học thuật hoặc môi trường, viết bài phản biện kèm điều khoản thay thế 230–270 từ và tự đối chiếu từng điểm theo rubric C2.",
                                "self_check": [
                                    "Thử đặt chủ ngữ số ít trong mệnh đề 'stipulate that...' và 'lest...' để kiểm chứng động từ giữ nguyên mẫu không '-s'.",
                                    "Không thêm 'not' vào sau 'lest'.",
                                ],
                            },
                            "summary": [
                                "Hoàn thành Unit 1 C2: làm chủ sự tinh chuẩn của Semantic Prosody và toàn bộ phổ Mandative & Formulaic Subjunctive.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết tinh trọn vẹn từ vựng và cú pháp pháp chế – học thuật của Unit 1.",
                                "next": "Làm Unit 1 Assessment trước khi sang Unit 2: Đảo ngữ Câu điều kiện Trang trọng & Tính Kinh tế Cú pháp (Ellipsis & Substitution).",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U1.5] The board stipulated that the audit report ___ published before Friday, lest speculative rumors ___ market confidence.",
                                [
                                    "be / undermine",
                                    "is / undermined",
                                    "be / undermines",
                                    "was / do not undermine",
                                ],
                                "be / undermine",
                                "Vế 1 dùng Mandative Subjunctive bị động sau 'stipulated that' ('be published'); vế 2 dùng Subjunctive nguyên mẫu sau 'lest' ('undermine', không thêm 'not' hay '-s').",
                                "grammar_practice",
                            ),
                            _tf(
                                "[C2 U1.5] Đúng hay Sai: Câu 'It is imperative that the applicant provide verifiable references and adhere strictly to disclosure timelines.' dùng chuẩn Mandative Subjunctive bậc C2.",
                                True,
                                "Đúng — cả hai động từ 'provide' và 'adhere' đi với chủ ngữ số ít 'the applicant' đều giữ nguyên mẫu không chia '-s' theo chuẩn Mandative Subjunctive.",
                            ),
                            _fill(
                                "[C2 U1.5] Điền giới từ đúng đi kèm động từ 'adhere': 'It is vital that every regional branch adhere strictly ___ the revised liquidity reserve ratio.'",
                                ["to"],
                                "Cấu trúc cố định: 'adhere (strictly) to + Noun phrase'.",
                                hint="Giới từ 2 chữ cái",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C2 Unit 1 Assessment] Chọn câu đạt chuẩn cả Semantic Prosody lẫn Formulaic/Mandative Subjunctive bậc C2:",
                        [
                            "Suffice it to say that an equivocal ethics clause invites insidious abuse; statutes must stipulate that every exemption be publicly logged.",
                            "Suffices it to say that a steadfast virus caused an ostentatious paucity, lest regulators don't log exemptions.",
                            "Far is it from auditors to be complicit with honesty, lest transparency undermines trust.",
                            "The charter stipulated that the contractor submits logs in due course, lest penalties occurred.",
                        ],
                        "Suffice it to say that an equivocal ethics clause invites insidious abuse; statutes must stipulate that every exemption be publicly logged.",
                        "Dùng chuẩn 'Suffice it to say', đúng sắc thái 'equivocal' và 'insidious abuse', kết hợp chuẩn Mandative Subjunctive 'stipulate that every exemption be publicly logged'.",
                    ),
                    _fill(
                        "[C2 Unit 1 Assessment] Điền liên từ phòng ngừa bậc C2 (4 chữ cái, mang nghĩa 'kẻo mà / để tránh nguy cơ'): 'The archive restricted flash photography, ___ ultraviolet exposure degrade sixteenth-century pigments.'",
                        ["lest"],
                        "'lest + S + V-bare' ('lest ultraviolet exposure degrade...') diễn tả mục đích ngăn ngừa rủi ro hư hại.",
                        hint="Liên từ 4 chữ cái bắt đầu bằng 'l'",
                    ),
                    _tf(
                        "[C2 Unit 1 Assessment] Đúng hay Sai: Tính từ 'intransigent' và 'steadfast' có thể thay thế hoàn toàn cho nhau để khen ngợi lòng trung thành cao quý của một thẩm phán.",
                        False,
                        "Sai — hai từ có Semantic Prosody trái ngược nhau: 'steadfast' mang sắc thái ca ngợi sự kiên định chính trực, còn 'intransigent' mang sắc thái phê phán sự ngoan cố, bảo thủ cực đoan.",
                    ),
                    _order(
                        "[C2 Unit 1 Assessment] Sắp xếp các cụm thành câu quy phạm C2 hoàn chỉnh:",
                        ["The charter", "stipulates that", "raw genomic data", "not be retained", "beyond", "twelve months."],
                        "Mandative Subjunctive phủ định bị động chuẩn mực: 'stipulates that + S + not be + V3'.",
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 2: FORMAL CONDITIONAL INVERSION, ELLIPSIS & SYNTACTIC ECONOMY
            # -----------------------------------------------------------------
            {
                "title": "Unit 2: Formal Conditional Inversion, Ellipsis & Syntactic Economy",
                "description": "Đảo ngữ điều kiện không viết tắt (Should / Were ... to / Had ... not), lược bỏ & thế từ tinh tế (do so, if so, if not, as is often the case) tạo độ nén cú pháp C2.",
                "lessons": [
                    {
                        "slug": "en-c2-u2-l1-concision-contingency-vocab",
                        "title": "Bài 2.1: Từ vựng Dự phòng Rủi ro & Độ nén Học thuật (contingency, stipulate, untenable, succinct)",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 6 mục từ C2 về điều khoản dự phòng và tính cô đọng (unforeseen, untenable, succinct, redundant, contingency, by the same token) trong văn bản chiến lược và học thuật.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Làm chủ sắc thái và cách kết hợp từ của: unforeseen, untenable, succinct, tautological / redundant, contingency, by the same token.",
                                "Phân biệt 'redundant' trong biên tập ngôn ngữ (dư thừa lặp nghĩa) với 'redundant' trong kỹ thuật hệ thống (dự phòng an toàn!) và nhân sự Anh-Anh (dôi dư mất việc).",
                            ],
                            "introduction": "Một đặc trưng nổi bật của người đạt mức C2 là nhạy cảm với mọi từ thừa (tautology/redundancy) nhưng đồng thời nắm bắt được tính đa nghĩa theo chuyên ngành: một 'redundant phrase' trong bài viết thì cần cắt bỏ, nhưng một 'redundant braking system' trên máy bay lại là thiết kế cứu mạng!",
                            "vocabulary": [
                                {
                                    "word": "untenable",
                                    "reading": "/ʌnˈten.ə.bəl/",
                                    "pos": "adjective",
                                    "meaning": "không thể bảo vệ hay duy trì được nữa trước sự phản bác hoặc thực tế mới (lập luận, giả thuyết, vị thế)",
                                    "example": "Once baseline calibration errors came to light, the original hypothesis became scientifically untenable.",
                                    "example_vi": "Ngay khi các lỗi hiệu chuẩn cơ sở bị phơi bày, giả thuyết ban đầu trở nên không thể đứng vững về mặt khoa học.",
                                    "collocations": ["render a position untenable", "scientifically/politically untenable"],
                                    "context": "Từ phê bình lập luận cực kỳ uy lực ở C2 — mạnh hơn 'weak' nhưng hoàn toàn khách quan, không công kích cá nhân.",
                                    "common_mistake": "Nhầm với 'unattainable' (/ˌʌn.əˈteɪ.nə.bəl/ — không thể vươn tới/đạt được một mục tiêu!).",
                                    "confusable_with": "unattainable (không thể đạt tới được)",
                                },
                                {
                                    "word": "unforeseen",
                                    "reading": "/ˌʌn.fɔːrˈsiːn/",
                                    "pos": "adjective",
                                    "meaning": "bất ngờ, không thể lường trước tại thời điểm lập kế hoạch",
                                    "example": "Were unforeseen supply disruptions to arise, reserve stockpiles would bridge a ninety-day gap.",
                                    "example_vi": "Nếu những gián đoạn nguồn cung không lường trước xảy ra, kho dự trữ sẽ bù đắp được khoảng trống chín mươi ngày.",
                                    "collocations": ["unforeseen circumstances/disruptions", "barring unforeseen delays"],
                                    "context": "Khác tinh tế với 'unforeseeable' (về bản chất KHÔNG THỂ NÀO dự báo được dù cố hết sức): 'unforeseen' chỉ đơn giản là thực tế đã không được lường trước.",
                                    "common_mistake": "Viết thiếu chữ 'e' giữa thành 'unforseen' -> ✓ phải có đủ 'fore-see-n': 'unforeseen'.",
                                },
                                {
                                    "word": "succinct",
                                    "reading": "/səkˈsɪŋkt/",
                                    "pos": "adjective",
                                    "meaning": "cô đọng, súc tích: diễn đạt trọn vẹn ý sâu sắc bằng số lượng chữ ít nhất",
                                    "example": "Her succinct two-page dissent dismantled eighty pages of bureaucratic obfuscation.",
                                    "example_vi": "Bản ý kiến phản đối cô đọng dài hai trang của bà đã bóc gỡ tám mươi trang văn bản hành chính rối rắm.",
                                    "collocations": ["a succinct synthesis/appraisal", "succinctly stated"],
                                    "context": "Chú ý phát âm cụm 'cc': chữ 'c' đầu đọc /k/, chữ 'c' hai đọc /s/ -> /səkˈsɪŋkt/! Luôn là lời khen (khác 'curt/terse' = cộc lốc).",
                                    "common_mistake": "Đọc sai thành /sʌˈsɪŋkt/ hoặc đánh đồng 'succinct' (súc tích tinh tế) với 'curt' (cộc lốc thiếu lịch sự).",
                                },
                                {
                                    "word": "contingency",
                                    "reading": "/kənˈtɪn.dʒən.si/",
                                    "pos": "noun",
                                    "meaning": "tình huống bất trắc có thể xảy ra trong tương lai; hoặc quỹ/kế hoạch dự phòng cho tình huống đó",
                                    "example": "Prudent treasuries budget a ten-percent contingency buffer against currency swings.",
                                    "example_vi": "Các cơ quan ngân khố thận trọng luôn dự toán khoản đệm dự phòng 10% trước biến động tỷ giá.",
                                    "collocations": ["contingency fund/plan", "plan for every contingency"],
                                    "context": "Danh từ đếm được khi chỉ tình huống ('unforeseen contingencies') và dùng như danh từ bổ nghĩa trong 'contingency fund'.",
                                    "common_mistake": "Nhầm 'contingency' (biến cố có thể xảy ra / khoản dự phòng) với 'continuity' (tính liên tục).",
                                },
                                {
                                    "word": "tautology",
                                    "reading": "/tɔːˈtɑː.lə.dʒi/",
                                    "pos": "noun",
                                    "meaning": "lỗi lặp nghĩa dư thừa bằng từ khác (ví dụ: 'past history', 'unanimous consensus', 'future prospects')",
                                    "example": "Phrases like 'completely unanimous consensus' introduce clumsy tautology into formal prose.",
                                    "example_vi": "Những cụm như 'sự đồng thuận nhất trí hoàn toàn' đưa lỗi lặp nghĩa vụng về vào văn xuôi trang trọng.",
                                    "collocations": ["avoid tautology", "tautological phrasing"],
                                    "context": "Biên tập viên cấp C2 tự động gạch bỏ mọi tautology ('revert back' -> 'revert'; 'end result' -> 'result'; 'mutual cooperation' -> 'cooperation').",
                                    "common_mistake": "Viết 'past history', 'advance warning', 'revert back' trong văn bản học thuật C2.",
                                },
                                {
                                    "word": "by the same token",
                                    "reading": "/baɪ ðə seɪm ˈtoʊ.kən/",
                                    "pos": "idiomatic discourse marker",
                                    "meaning": "cũng theo chính logic/nguyên lý đó (dùng để suy ra hệ quả song song hoặc chiều ngược lại tương ứng)",
                                    "example": "Transparent metrics reward genuine innovators; by the same token, they swiftly expose underperforming units.",
                                    "example_vi": "Các thước đo minh bạch tưởng thưởng cho những người đổi mới thực chất; cũng theo chính logic đó, chúng nhanh chóng phơi bày các đơn vị kém hiệu quả.",
                                    "collocations": ["by the same token"],
                                    "context": "Thanh lịch và chặt chẽ về mặt suy luận hơn hẳn 'similarly' hay 'also' vì nó neo chặt vào CÙNG MỘT NGUYÊN LÝ nhân quả.",
                                    "common_mistake": "Dùng 'by the same token' để liệt kê một ý ngẫu nhiên không cùng nguyên lý logic với câu trước.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Săn lỗi Tautology & Phân biệt 'untenable' vs. 'unattainable'",
                                "steps": [
                                    "Cắt lỗi tautology trong câu: 'We must revert back to our past history of mutual cooperation to achieve a unanimous consensus.' -> 'We must revert to our history of cooperation to achieve consensus.' (cắt gọn 5 từ thừa!).",
                                    "Phân biệt: 'Zero-risk innovation is ___ (unattainable), yet claiming no safeguards work is ___ (untenable).' -> mục tiêu không thể vươn tới = unattainable; lập luận không đứng vững = untenable.",
                                ],
                                "worked_example": "Barring unforeseen contingencies, the succinct new protocol renders legacy manual checks redundant.",
                            },
                            "independent_practice": {
                                "title": "Biên tập cô đọng & Viết cặp câu 'by the same token'",
                                "task": "Viết 1 cặp câu phân tích chính sách nối với nhau bằng '; by the same token, ...' và sử dụng ít nhất 2 từ trong nhóm 'untenable', 'contingency', 'unforeseen', 'succinct'.",
                                "self_check": [
                                    "Chính tả đúng 'unforeseen' (có chữ 'e' sau 'for').",
                                    "Không có bất kỳ cụm tautology nào ('revert back', 'end result', 'past history').",
                                ],
                            },
                            "summary": [
                                "Từ vựng C2 kết hợp độ chính xác khái niệm (untenable vs. unattainable, unforeseen, contingency, by the same token) với kỷ luật cắt bỏ triệt để lỗi lặp nghĩa (tautology) để đạt văn phong succinct.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tiếp nối vi sắc thái từ vựng Unit 1 bằng kỷ luật tinh giản từ thừa bậc C2.",
                                "next": "Nối trực tiếp sang Bài 2.2: Đảo ngữ Điều kiện & Ellipsis/Substitution để nén cả mệnh đề.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U2.1] Chọn tính từ chính xác nhất (lập luận/vị thế không còn đứng vững trước bằng chứng mới — tránh nhầm với 'không thể đạt tới'): 'Newly declassified telegrams rendered the revisionist thesis historically ___.'",
                                ["untenable", "unattainable", "succinct", "tautological"],
                                "untenable",
                                "'render a thesis/position untenable' = khiến một luận điểm không còn có thể bảo vệ hay đứng vững được nữa.",
                                "vocabulary_practice",
                            ),
                            _mcq(
                                "[C2 U2.1] Câu nào dưới đây hoàn toàn SẠCH bóng lỗi lặp nghĩa dư thừa (tautology) theo chuẩn biên tập C2?",
                                [
                                    "Should talks stall, the committee will revert to last autumn's contingency framework.",
                                    "Should talks stall, the committee will revert back to its past history of mutual cooperation.",
                                    "The panel reached a completely unanimous consensus on future prospects ahead.",
                                    "Advance warning of unforeseen surprises produced an end result.",
                                ],
                                "Should talks stall, the committee will revert to last autumn's contingency framework.",
                                "Câu A súc tích tuyệt đối ('revert to', không dư 'back'); các câu B, C, D đều chứa hàng loạt lỗi tautology ('revert back', 'past history', 'mutual cooperation', 'completely unanimous consensus', 'future prospects ahead').",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C2 U2.1] Điền từ còn thiếu (5 chữ cái) hoàn thành quán ngữ nối suy luận song song cùng nguyên lý 'by the same ___': 'Strict liability deters reckless deployment; by the same ___, clear safe harbors reward early disclosure.'",
                                ["token"],
                                "Quán ngữ diễn ngôn C2: 'by the same token' (= cũng theo chính nguyên lý logic đó).",
                                hint="Danh từ 5 chữ cái bắt đầu bằng 'tok...'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-l01-inverted-conditionals",
                        "title": "Bài 2.2: Đảo ngữ Câu điều kiện Trang trọng (Should / Were ... to / Had) & Phép Lược bỏ – Thế từ C2",
                        "skill_focus": "grammar",
                        "objective": "Thay thế mệnh đề 'If' bằng đảo ngữ trang trọng (Should / Were ... to / Had ... not) và sử dụng thành thạo Ellipsis & Clausal Substitution (do so, if so, if not, as is often the case) để đạt tính kinh tế cú pháp bậc C2.",
                        "estimated_minutes": 27,
                        "content": {
                            "learning_objectives": [
                                "Vận dụng chuẩn xác 3 dạng đảo ngữ điều kiện ở cả khẳng định lẫn phủ định ('Should any discrepancy arise', 'Were funding to dry up', 'Had the board not intervened' — tuyệt đối không viết tắt 'Hadn't'!).",
                                "Nén mệnh đề lặp lại bằng Clausal Substitution & Ellipsis ('do so', 'if so / if not', 'if necessary', 'as is/was the case with...') tự nhiên, thanh thoát.",
                            ],
                            "introduction": "Tính kinh tế cú pháp (Syntactic Economy) là phẩm chất làm nên vẻ sang trọng của văn viết C2: loại bỏ chữ 'If' bằng phép đảo gọn gàng trong văn bản chính sách, và dùng hai chữ 'if so' hay 'do so' để thay thế cả một mệnh đề mười hai chữ vừa xuất hiện trước đó mà không mảy may mơ hồ.",
                            "vocabulary": [
                                {
                                    "word": "discrepancy",
                                    "reading": "/dɪˈskrep.ən.si/",
                                    "pos": "noun",
                                    "meaning": "sự sai khác, chênh lệch bất thường giữa hai nguồn số liệu hoặc lời khai lẽ ra phải khớp nhau",
                                    "example": "Should any discrepancy arise between customs manifests and warehouse logs, shipments pause automatically.",
                                    "example_vi": "Nếu phát sinh bất kỳ sự sai khác nào giữa bản lược khai hải quan và sổ kho, lô hàng sẽ tự động tạm dừng.",
                                    "collocations": ["glaring/minor discrepancy between", "reconcile discrepancies"],
                                    "context": "Chuyên biệt hơn 'difference' vì hàm ý lẽ ra hai con số phải trùng khớp.",
                                    "common_mistake": "Phát âm hoặc viết sai thành 'discrepency' -> ✓ '-ancy': 'discrepancy'.",
                                },
                                {
                                    "word": "deficit",
                                    "reading": "/ˈdef.ə.sɪt/",
                                    "pos": "noun",
                                    "meaning": "sự thâm hụt, thiếu hụt (ngân sách, thương mại, niềm tin)",
                                    "example": "Had the central bank not intervened, the liquidity deficit would have triggered cascading defaults.",
                                    "example_vi": "Giá như ngân hàng trung ương không can thiệp, khoản thiếu hụt thanh khoản hẳn đã châm ngòi cho chuỗi vỡ nợ dây chuyền.",
                                    "collocations": ["fiscal/structural deficit", "trust deficit", "narrow the deficit"],
                                    "context": "Trọng âm luôn ở âm tiết ĐẦU TIÊN: DEF-i-cit (/ˈdef.ə.sɪt/).",
                                    "common_mistake": "Nhấn nhầm trọng âm vào âm thứ hai giống 'deficient' (/dɪˈfɪʃ.ənt/).",
                                },
                            ],
                            "grammar": [
                                {
                                    "title": "1. Formal Conditional Inversion (Type 1: Should | Type 2: Were | Type 3 & Mixed: Had)",
                                    "formula": "Type 1: Should + S + (not) + V-bare  |  Type 2: Were + S + (not) + to V (hoặc Were + S + Adj/Noun)  |  Type 3 / Mixed: Had + S + (not) + V3",
                                    "usage": "'Should' diễn tả tình huống dự phòng thực tế trong điều khoản/hướng dẫn. 'Were + S + to V' làm giảm xác suất giả định, giúp đề xuất hoặc cảnh báo nghe lịch sự, thận trọng hơn. 'Had + S + V3' tạo sức nặng lịch sử/hậu kiểm. QUY TẮC SẮT C2: Dạng phủ định BẮT BUỘC tách 'not' đặt SAU chủ ngữ ('Were the bid not to succeed', 'Had they not acted'), KHÔNG BAO GIỜ viết tắt 'Weren't / Hadn't / Shouldn't' ở đầu câu!",
                                    "examples": [
                                        "Should any discrepancy arise during reconciliation, notify the audit committee immediately.",
                                        "Were major clearinghouses to adopt quantum-resistant keys tomorrow, legacy terminals would still require years to upgrade.",
                                        "Were it not for municipal land trusts, inner-city clinics would long since have been priced out.",
                                        "Had the regulator not intervened in March, the deficit would have destabilized regional lenders.",
                                    ],
                                    "common_mistakes": [
                                        "Sai: 'Hadn't the regulator intervened...' -> ✓ 'Had the regulator not intervened...'",
                                        "Sai: 'Should any discrepancy arises...' -> ✓ 'Should' là modal nên động từ sau chủ ngữ số ít vẫn phải nguyên mẫu 'arise'!",
                                        "Sai dùng 'Were' với động từ thường không có 'to': 'Were inflation accelerate...' -> ✓ 'Were inflation to accelerate...'",
                                    ],
                                },
                                {
                                    "title": "2. Clausal Substitution & Ellipsis (do so, if so / if not, as is often the case)",
                                    "formula": "Verb Phrase Substitution: do so / doing so / done so (= thực hiện chính hành động vừa nêu)  |  Conditional Pro-forms: if so (nếu đúng vậy) / if not (nếu không phải vậy)  |  Comparative Clause Compression: as is/was often the case (with X)",
                                    "usage": "Loại bỏ sự lặp lại nặng nề của cụm động từ dài ở câu trước trong khi vẫn giữ độ rõ ràng tuyệt đối của văn phong học thuật C2.",
                                    "examples": [
                                        "Firms may defer carbon reporting by one quarter, yet those choosing to do so forfeit early-compliance tax credits.",
                                        "Auditors first check whether baseline hashes match; if so, full payload decryption becomes unnecessary—if not, quarantine protocols activate at once.",
                                    ],
                                    "common_mistakes": [
                                        "Dùng 'do so' để thay cho động từ trạng thái không chủ ý (stative verbs như 'know, resemble, contain'): Sai 'The first sample contained lead, and the second did so too.' -> ✓ Với động từ trạng thái chỉ dùng 'did too', KHÔNG dùng 'did so' ('do so' chỉ thay cho hành động có chủ đích/quá trình động!).",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Chuyển đổi sang Đảo ngữ Phủ định & Nén câu bằng 'do so / if not'",
                                "steps": [
                                    "Đảo ngữ câu: 'If the oversight board had not frozen transfers, reserves would have vanished.' -> 'Had the oversight board not frozen transfers, reserves would have vanished.'",
                                    "Nén phần lặp: 'Hospitals were urged to migrate legacy servers before June, and the clinics that migrated legacy servers before June avoided the July ransomware outage.' -> '...and those that did so avoided the July ransomware outage.'",
                                ],
                                "worked_example": "Were unforeseen shortages to emerge, agencies could draw on contingency reserves; doing so, however, requires parliamentary notification within five days.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn quy trình dự phòng 4 câu đạt độ nén C2",
                                "task": "Viết 4 câu liên hoàn cho kế hoạch ứng phó khủng hoảng: Câu 1 dùng 'Should + S + V-bare'; Câu 2 dùng 'if so' hoặc 'if not'; Câu 3 dùng 'Were + S + (not) to V' + 'doing so'; Câu 4 dùng 'Had + S + not + V3'.",
                                "self_check": [
                                    "0 chữ viết tắt ('Shouldn't / Weren't / Hadn't').",
                                    "Kiểm tra 'do so / doing so' thay thế đúng cho cụm động từ hành động chứ không phải stative verb.",
                                ],
                            },
                            "summary": [
                                "Ba trụ cột đảo ngữ điều kiện C2: 'Should + S + (not) + V-bare', 'Were + S + (not) + to V' (hoặc 'Were it not for...'), và 'Had + S + (not) + V3' (không bao giờ viết tắt 'not' lên đầu câu).",
                                "'do so / doing so' chỉ thay thế động từ hành động/quá trình; 'if so / if not' nén trọn cả mệnh đề điều kiện trước đó.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp trực tiếp với từ vựng dự phòng và súc tích (contingency, unforeseen, succinct) ở Bài 2.1.",
                                "next": "Đọc hiểu văn bản phân tích chính sách tiền tệ & rủi ro hệ thống sử dụng mật độ cao Ellipsis và Đảo ngữ ở Bài 2.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U2.2] Chọn câu đảo ngữ điều kiện loại 3 phủ định chuẩn bậc C2:",
                                [
                                    "Had the regulator not intervened in time, the liquidity crisis would have cascaded across regional banks.",
                                    "Hadn't the regulator intervened in time, the liquidity crisis would have cascaded across regional banks.",
                                    "If had the regulator not intervened in time, the liquidity crisis would have cascaded.",
                                    "Did the regulator not intervene in time, the liquidity crisis would have cascaded.",
                                ],
                                "Had the regulator not intervened in time, the liquidity crisis would have cascaded across regional banks.",
                                "Trong đảo ngữ điều kiện phủ định, tuyệt đối không viết tắt 'Hadn't' ở đầu câu; 'not' phải đứng ngay sau chủ ngữ ('Had the regulator not intervened').",
                                "grammar_practice",
                            ),
                            _mcq(
                                "[C2 U2.2] ___ further archival funding to become available next fiscal year, the institute would digitize its entire colonial map collection.",
                                ["Were", "Should", "Had", "Would"],
                                "Were",
                                "Đảo ngữ điều kiện loại 2 với động từ nguyên mẫu có 'to' ('to become available') bắt buộc dùng 'Were': 'Were + S + to V'.",
                                "grammar_practice",
                            ),
                            _mcq(
                                "[C2 U2.2] Trong câu nào dưới đây cụm thế từ 'did so / doing so' được dùng ĐÚNG quy tắc ngữ pháp C2 (không vi phạm giới hạn động từ trạng thái)?",
                                [
                                    "Municipalities were advised to ring-fence transit tolls early, and those that did so weathered the budget freeze smoothly.",
                                    "The northern municipal aquifer contained trace arsenic last winter, and the southern river basin did so throughout the spring as well.",
                                    "Early macroeconomic stress models resembled simple linear regressions, and later regulatory versions did so even more closely across regions.",
                                    "Most senior treaty delegates knew the procedural statute by heart, though newly appointed junior clerks in the annex rarely did so.",
                                ],
                                "Municipalities were advised to ring-fence transit tolls early, and those that did so weathered the budget freeze smoothly.",
                                "'do so' chỉ thay thế cho cụm động từ chỉ hành động có chủ đích ('ring-fence transit tolls'); không dùng thay cho động từ trạng thái không chủ ý như 'contain', 'resemble', 'know'.",
                                "grammar_practice",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u2-l3-systemic-risk-economy-reading",
                        "title": "Bài 2.3: Đọc sâu Văn bản Độ nén Cao — Moral Hazard & The Paradox of Financial Bailouts",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài luận kinh tế chính trị bậc C2 (~295 từ), giải mã chính xác các quy chiếu lược bỏ ('doing so', 'if not', 'Were it not for') và thế lưỡng nan 'rủi ro đạo đức' (moral hazard).",
                        "estimated_minutes": 27,
                        "content": {
                            "learning_objectives": [
                                "Truy vết chính xác tiền từ (antecedent) của mọi phép thế và lược bỏ trong văn bản C2 dày đặc mà không mất dấu lập luận.",
                                "Hiểu sâu khái niệm 'time-inconsistency problem' (bất nhất theo thời gian) trong cam kết không giải cứu ngân hàng.",
                            ],
                            "introduction": "Văn bản C2 thường khiến người đọc mức B2–C1 lúng túng không phải vì một từ đơn lẻ quá lạ, mà vì độ nén cú pháp cực cao: một câu dùng 'Were authorities to do so—or, worse still, fail to stipulate equity wipeouts if forced to intervene—...' đòi hỏi người đọc giữ vững toàn bộ chuỗi quy chiếu trong bộ nhớ làm việc.",
                            "reading": {
                                "title": "The Credibility Trap: Why 'No-Bailout' Pledges Falter in Systemic Crises",
                                "passage": (
                                    "In tranquil markets, finance ministers routinely vow that over-leveraged institutions will be left to fail. "
                                    "And rightly so: were private lenders to believe that public treasuries stood ready to absorb catastrophic losses, prudent risk pricing would evaporate—the textbook distortion known as moral hazard. "
                                    "Yet history exposes a stubborn time-inconsistency trap. Had central banks not extended emergency liquidity during past clearinghouse panics, credit freezes would have devastated innocent payrolls and small manufacturers within days.\n\n"
                                    "Knowing this dynamic all too well, systemically important firms discount pre-crisis warnings as ostensible bluster. "
                                    "Can regulators refuse to intervene when an interconnected giant totters on the brink? "
                                    "If so, contagion may topple solvent neighbors; if not, rescuing the firm unconditionally validates the very recklessness that precipitated the shortfall, rendering future austerity pledges untenable.\n\n"
                                    "Escaping that binary hinges on pre-committed 'bail-in' architecture rather than rhetorical toughness. "
                                    "Should a clearing bank breach statutory capital floors, resolution charters now trigger automatic conversion of subordinated bondholders into loss-absorbing equity overnight—keeping payment rails operational while wiping out executive bonuses and shareholder stakes. "
                                    "Institutions remain free to pursue aggressive leverage in calm years, yet executives tempted to do so face certain personal dilution the moment contingency thresholds trip."
                                ),
                                "translation": (
                                    "Trong những giai đoạn thị trường yên ả, các bộ trưởng tài chính thường xuyên thề rằng những định chế vay nợ đòn bẩy quá mức sẽ bị mặc cho phá sản. "
                                    "Và tuyên bố như vậy là hoàn toàn xác đáng: giá như các bên cho vay tư nhân tin rằng ngân khố công luôn sẵn sàng gánh hộ các khoản lỗ thảm khốc, việc định giá rủi ro thận trọng sẽ bốc hơi ngay—một sự méo mó kinh điển mang tên rủi ro đạo đức (moral hazard). "
                                    "Thế nhưng lịch sử lại phơi bày một cái bẫy bất nhất theo thời gian đầy ngoan cố. Giá như các ngân hàng trung ương không bơm thanh khoản khẩn cấp trong các cơn hoảng loạn thanh toán bù trừ trước đây, tình trạng đóng băng tín dụng hẳn đã tàn phá bảng lương của người lao động vô tội và các nhà sản xuất nhỏ chỉ trong vài ngày.\n\n"
                                    "Hiểu quá rõ động lực này, các tập đoàn có tầm quan trọng hệ thống thường xem nhẹ những lời cảnh báo trước khủng hoảng như sự dọa nạt bề ngoài. "
                                    "Liệu cơ quan quản lý có thể từ chối can thiệp khi một gã khổng lồ có mạng lưới liên kết chằng chịt chao đảo bên bờ vực? "
                                    "Nếu làm vậy (từ chối can thiệp), hiệu ứng lây lan có thể kéo sập cả những ngân hàng lành mạnh lân cận; còn nếu không (tức là nhảy vào giải cứu vô điều kiện), việc cứu công ty đó lại hợp thức hóa chính sự liều lĩnh đã châm ngòi cho khoản thâm hụt, khiến mọi lời cam kết kỷ luật trong tương lai trở nên không thể đứng vững.\n\n"
                                    "Thoát khỏi thế lưỡng nan ấy phụ thuộc vào kiến trúc 'tự giải cứu nội bộ' (bail-in) được cam kết tự động từ trước chứ không phải sự cứng rắn trên đầu môi. "
                                    "Nếu một ngân hàng thanh toán vi phạm sàn vốn luật định, hiến chương xử lý hiện nay sẽ kích hoạt việc chuyển đổi tự động trái chủ thứ cấp thành vốn cổ phần chịu lỗ ngay trong đêm—giữ cho đường ray thanh toán của nền kinh tế hoạt động thông suốt trong khi xóa sổ tiền thưởng ban điều hành và phần vốn của cổ đông. "
                                    "Các định chế vẫn tự do theo đuổi đòn bẩy mạo hiểm trong những năm êm ả, song những lãnh đạo bị cám dỗ làm điều đó sẽ đối mặt với sự pha loãng tài sản cá nhân chắc chắn ngay khoảnh khắc chạm ngưỡng dự phòng."
                                ),
                                "strategy_tips": [
                                    "Giải mã chính xác 4 phép thế/lược bỏ sắc lẹm trong bài: (1) 'And rightly so' (= và việc các bộ trưởng thề như vậy là đúng), (2) 'If so' (= nếu cơ quan quản lý từ chối can thiệp), (3) 'if not' (= nếu họ không từ chối, tức là nhảy vào cứu), (4) 'tempted to do so' (= bị cám dỗ theo đuổi đòn bẩy mạo hiểm).",
                                    "Đối chiếu đủ cả 3 loại Đảo ngữ điều kiện trong cùng một văn bản: 'were private lenders to believe...' (Type 2), 'Had central banks not extended...' (Type 3 phủ định), và 'Should a clearing bank breach...' (Type 1 quy chế).",
                                ],
                                "key_vocabulary": [
                                    {"word": "moral hazard", "meaning": "rủi ro đạo đức (ỷ lại vào việc có người khác gánh hậu quả nên hành xử liều lĩnh hơn)"},
                                    {"word": "time-inconsistency trap", "meaning": "bẫy bất nhất theo thời gian (chính sách tối ưu lúc bình thường lại không thể giữ lời khi khủng hoảng nổ ra)"},
                                    {"word": "bailout vs. bail-in", "meaning": "giải cứu bằng tiền thuế công chúng (bailout) vs. buộc cổ đông/trái chủ nội bộ tự gánh lỗ để duy trì vận hành (bail-in)"},
                                    {"word": "precipitate (a shortfall/crisis)", "meaning": "châm ngòi, đẩy một biến cố xấu xảy ra sớm và đột ngột"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Truy vết các đại từ thế mệnh đề (Clausal Pro-forms) trong đoạn 2 & 3",
                                "steps": [
                                    "Xác định chính xác cụm 'If so' và 'if not' ở đoạn 2 thay thế cho mệnh đề câu hỏi nào ngay phía trước.",
                                    "Giải thích cơ chế 'bail-in' ở đoạn 3 tách bạch được 'cứu hệ thống thanh toán' khỏi 'cứu túi tiền của ban lãnh đạo và cổ đông' như thế nào.",
                                ],
                                "worked_example": "Question: 'Can regulators refuse to intervene...?' -> 'If so' = if they refuse to intervene; 'if not' = if they intervene/bail out.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn phân tích bẫy 'Moral Hazard' trong đời sống/quản trị (85–105 từ)",
                                "task": "Áp dụng mô hình bài đọc để phân tích một tình huống 'moral hazard' khác (ví dụ: gia hạn deadline liên tục hoặc bảo lãnh nợ doanh nghiệp nhà nước), bắt buộc dùng 1 câu đảo ngữ điều kiện, cặp 'If so, ...; if not, ...', và 'do so'.",
                                "self_check": [
                                    "Đảm bảo câu hỏi hoặc mệnh đề đứng ngay trước 'If so / if not' khớp logic 100% với cả hai nhánh.",
                                    "Không viết tắt 'Hadn't / Weren't'.",
                                ],
                            },
                            "summary": [
                                "Văn bản C2 đạt tốc độ lập luận cao nhờ phối hợp cả 3 tầng đảo ngữ điều kiện với hệ thống thế mệnh đề ('And rightly so', 'If so / if not', 'to do so').",
                            ],
                            "knowledge_connection": {
                                "previous": "Thấy rõ toàn bộ công cụ Bài 2.1 & 2.2 hòa quyện trong một tiểu luận kinh tế chính trị chuẩn mực.",
                                "next": "Luyện nghe phiên họp Ủy ban Ổn định Tài chính sử dụng lược bỏ và đảo ngữ ở tốc độ hội thoại chuyên gia trong Bài 2.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U2.3] Trong đoạn 2, hai chữ 'if not' ('if not, rescuing the firm unconditionally validates the very recklessness...') thay thế chính xác cho giả định nào?",
                                [
                                    "Nếu cơ quan quản lý KHÔNG thể từ chối can thiệp (tức là buộc phải nhảy vào giải cứu tập đoàn đang chao đảo).",
                                    "Nếu toàn bộ các ngân hàng thương mại nhỏ lân cận đồng loạt mất khả năng thanh toán qua đêm ngay trong tuần đầu.",
                                    "Nếu tập đoàn tài chính lớn đó chưa từng sử dụng đòn bẩy nợ ngắn hạn mạo hiểm trong suốt chu kỳ tăng trưởng trước.",
                                    "Nếu thị trường liên ngân hàng quốc tế luôn duy trì trạng thái thanh khoản yên ả vĩnh viễn mà không bao giờ gặp cú sốc.",
                                ],
                                "Nếu cơ quan quản lý KHÔNG thể từ chối can thiệp (tức là buộc phải nhảy vào giải cứu tập đoàn đang chao đảo).",
                                "Câu hỏi ngay trước đó là 'Can regulators refuse to intervene...?' -> 'If so' = nếu từ chối được; 'if not' = nếu không thể từ chối can thiệp.",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C2 U2.3] Cơ chế 'bail-in' ở đoạn 3 giải quyết cái bẫy bất nhất theo thời gian (time-inconsistency trap) bằng cách nào?",
                                [
                                    "Duy trì thông suốt hệ thống thanh toán của nền kinh tế nhưng tự động xóa thưởng lãnh đạo và chuyển trái chủ thứ cấp thành cổ phần gánh lỗ ngay khi vi phạm sàn vốn.",
                                    "Dùng ngân sách thuế của công chúng bồi thường nguyên vẹn 100% cho cổ đông lớn rồi mới tiến hành xử phạt hành chính sau năm năm.",
                                    "Đóng băng và ngừng vận hành ngay lập tức toàn bộ hệ thống thanh toán tiền lương của các doanh nghiệp vừa và nhỏ trong nền kinh tế.",
                                    "Chỉ dựa vào các tuyên bố cứng rắn mang tính răn đe của bộ trưởng tài chính trên truyền thông mà không cần cơ chế tự động trong luật.",
                                ],
                                "Duy trì thông suốt hệ thống thanh toán của nền kinh tế nhưng tự động xóa thưởng lãnh đạo và chuyển trái chủ thứ cấp thành cổ phần gánh lỗ ngay khi vi phạm sàn vốn.",
                                "Đoạn 3 nêu rõ: chuyển đổi tự động trái chủ thứ cấp thành vốn chịu lỗ trong đêm để giữ 'payment rails operational while wiping out executive bonuses and shareholder stakes'.",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C2 U2.3] Đúng hay Sai: Cụm 'tempted to do so' ở câu cuối cùng quy chiếu về hành động 'theo đuổi đòn bẩy tài chính mạo hiểm trong những năm thị trường êm ả' ('pursue aggressive leverage in calm years').",
                                True,
                                "Đúng — 'do so' thay thế chính xác cho cụm động từ hành động có chủ đích 'pursue aggressive leverage in calm years' ở mệnh đề ngay trước.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u2-l4-crisis-simulation-ellipsis-listening",
                        "title": "Bài 2.4: Luyện nghe Diễn tập Khủng hoảng C2 — Rapid Contingency & Elliptical Discourse",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu buổi diễn tập ứng phó sự cố hạ tầng cấp cao (tabletop crisis exercise), giải mã các câu trả lời lược bỏ tốc độ cao và chuỗi kịch bản đảo ngữ 'Should / Were / Had'.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Bắt kịp các cấu trúc lược bỏ tự nhiên trong đối thoại chuyên gia ('We could, in principle, yet doing so...', 'As was the case in 2021...', 'If not within twenty minutes, ...').",
                                "Phân biệt kịch bản phương án A (cắt cáp cô lập toàn vùng) và phương án B (chuyển sang chế độ chỉ đọc có xác thực ngoại tuyến).",
                            ],
                            "introduction": "Trong phòng điều hành khủng hoảng thực tế, các chuyên gia bậc C2 không bao giờ nói lại đầy đủ cả câu dài dòng của người hỏi. Họ lược bỏ toàn bộ phần động từ đã biết ('We could, though doing so carries a steep price'). Nghe hiểu C2 đòi hỏi bạn khôi phục tức thì phần bị lược bỏ đó.",
                            "listening": _c2_listening(
                                scenario="Buổi diễn tập ứng phó tấn công mạng vào hệ thống điều độ cảng biển giữa Giám đốc An ninh Thông tin (Vera) và Giám đốc Vận hành Cảng (Captain Ortiz).",
                                transcript=(
                                    "Capt. Ortiz: Vera, telemetry shows unauthorized lateral movement inside the crane-scheduling subnet. Should we sever the entire port gateway right now?\n"
                                    "Vera: We could, in principle—yet doing so abruptly would strand fourteen container vessels mid-berth and blind our safety collision sensors, as was nearly the case during the Rotterdam drill. Were crane telemetry to go dark while winds exceed thirty knots, physical hull damage would outstrip the cyber threat.\n"
                                    "Capt. Ortiz: Fair warning. Can we isolate the identity server without dropping crane sensors?\n"
                                    "Vera: Only if local programmable controllers still hold cached cryptographic certificates. Our engineers are verifying whether they do; if so, we switch terminals to offline read-only dispatch within eight minutes. If not, we execute a staged manual halt quay by quay.\n"
                                    "Capt. Ortiz: Good. Had we not rehearsed manual quay handovers last quarter, a staged halt would have been unthinkable. Keep the maritime authority briefed—barring unforeseen radio interference, tug crews stand ready to assist."
                                ),
                                transcript_vi=(
                                    "Thuyền trưởng Ortiz: Vera, dữ liệu giám sát cho thấy có di chuyển ngang trái phép bên trong mạng con lập lịch cần cẩu. Chúng ta có nên cắt đứt toàn bộ cổng kết nối mạng của cảng ngay bây giờ không?\n"
                                    "Vera: Về nguyên tắc thì có thể—nhưng làm vậy đột ngột sẽ khiến mười bốn tàu container mắc kẹt ngay giữa cầu cảng và làm mù cảm biến chống va chạm an toàn của chúng ta, giống như suýt từng xảy ra trong cuộc diễn tập ở Rotterdam. Nếu tín hiệu đo đạc cần cẩu bị tối đen trong lúc gió vượt quá ba mươi hải lý, thiệt hại vật lý lên thân tàu sẽ còn nghiêm trọng hơn mối đe dọa mạng.\n"
                                    "Thuyền trưởng Ortiz: Cảnh báo rất xác đáng. Chúng ta có thể cô lập máy chủ định danh mà không làm rớt cảm biến cần cẩu không?\n"
                                    "Vera: Chỉ khi các bộ điều khiển khả trình cục bộ vẫn còn lưu chứng chỉ mật mã trong bộ nhớ đệm. Kỹ sư của chúng ta đang kiểm tra xem chúng có còn lưu không; nếu có, ta chuyển các bến sang điều độ chỉ đọc ngoại tuyến trong vòng tám phút. Nếu không, ta thực hiện dừng thủ công theo từng cầu cảng một.\n"
                                    "Thuyền trưởng Ortiz: Tốt lắm. Giá như quý trước chúng ta không diễn tập bàn giao cầu cảng thủ công, việc dừng theo từng chặng hẳn là điều không tưởng. Hãy cập nhật liên tục cho cảng vụ hàng hải—trừ phi có nhiễu sóng vô tuyến bất ngờ không lường trước, các đội tàu lai dắt đã sẵn sàng hỗ trợ."
                                ),
                                key_expressions=[
                                    "We could, in principle—yet doing so abruptly would... (lược bỏ sau modal 'could' + thế cụm động từ bằng 'doing so')",
                                    "as was nearly the case during... (so sánh nén quy chiếu sự kiện tiền lệ)",
                                    "verifying whether they do; if so, ... If not, ... (chuỗi 3 tầng thế trợ động từ và mệnh đề điều kiện liên tiếp!)",
                                    "barring unforeseen [noun] (= trừ phi xảy ra biến cố không lường trước...)",
                                ],
                                listening_strategy="Tập trung cao độ vào lượt nói thứ hai của Vera: 'verifying whether they do [= hold cached certificates]; if so [= if they hold cached certificates], offline read-only dispatch; If not [= if they do not], staged manual halt'.",
                            ),
                            "guided_practice": {
                                "title": "Khôi phục 4 vị trí lược bỏ (Ellipsis Recovery) trong bản thoại",
                                "steps": [
                                    "Viết dạng đầy đủ không lược bỏ cho: (1) 'We could [___]', (2) 'yet doing so [___]', (3) 'verifying whether they do [___]', (4) 'if so [___]'.",
                                    "Chỉ ra 2 câu đảo ngữ điều kiện trong hội thoại ('Were crane telemetry to go dark...', 'Had we not rehearsed...').",
                                ],
                                "worked_example": "'whether they do' = whether local controllers hold cached certificates -> C2 ellipsis cuts 7 repeated words cleanly.",
                            },
                            "independent_practice": {
                                "title": "Thu âm báo cáo phương án dự phòng 75 giây có Ellipsis & Đảo ngữ",
                                "task": "Đóng vai trưởng nhóm vận hành trả lời câu hỏi 'Should we roll back the database release immediately?', dùng 'We could, in principle—yet doing so...', cặp 'if so / if not', và 'Had we not...'.",
                                "self_check": [
                                    "Đảm bảo trợ động từ lược bỏ ('whether they do / whether it has') khớp đúng thì với mệnh đề trước.",
                                    "Không viết tắt/nói tắt 'Hadn't we' trong cấu trúc đảo ngữ.",
                                ],
                            },
                            "summary": [
                                "Giao tiếp chuyên gia bậc C2 dưới áp lực thời gian đạt tốc độ và độ chính xác tối đa nhờ Ellipsis, Clausal Substitution và Đảo ngữ điều kiện.",
                            ],
                            "knowledge_connection": {
                                "previous": "Nghe trực tiếp các cơ chế nén cú pháp Bài 2.2 vận hành trong hội thoại quyết định thời gian thực.",
                                "next": "Viết Kịch bản Rủi ro & Kế hoạch Dự phòng Cô đọng (Contingency Brief) khép lại Chương 1 C2 ở Bài 2.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U2.4] Vì sao Vera phản đối việc cắt đứt đột ngột toàn bộ cổng kết nối mạng của cảng ngay lập tức?",
                                [
                                    "Vì làm vậy sẽ khiến 14 tàu mắc kẹt giữa cầu cảng và làm mù cảm biến chống va chạm trong điều kiện gió mạnh trên 30 hải lý, gây nguy cơ hư hại thân tàu lớn hơn.",
                                    "Vì cô cho rằng các cảnh báo xâm nhập bất thường trong nhật ký mạng chỉ là lỗi hiển thị cảm biến thông thường không đáng phải xử lý khẩn cấp.",
                                    "Vì toàn bộ cảng container hoàn toàn không có đội tàu lai dắt dự phòng hay bất kỳ quy trình chuyển sang vận hành thủ công nào khi mất mạng.",
                                    "Vì quy định hiện hành của cảng vụ hàng hải cấm tuyệt đối mọi phương án chuyển thiết bị điều khiển cẩu cảng sang chế độ ngoại tuyến cục bộ.",
                                ],
                                "Vì làm vậy sẽ khiến 14 tàu mắc kẹt giữa cầu cảng và làm mù cảm biến chống va chạm trong điều kiện gió mạnh trên 30 hải lý, gây nguy cơ hư hại thân tàu lớn hơn.",
                                "Vera giải thích bằng 'doing so abruptly' và đảo ngữ 'Were crane telemetry to go dark while winds exceed thirty knots, physical hull damage would outstrip the cyber threat.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C2 U2.4] Trong câu 'Our engineers are verifying whether they do; if so, we switch terminals to offline read-only dispatch', hai chữ 'they do' thay thế cho nội dung gì?",
                                [
                                    "Các bộ điều khiển khả trình cục bộ vẫn còn lưu giữ chứng chỉ mật mã trong bộ nhớ đệm.",
                                    "Các kỹ sư vận hành đã chủ động cắt đứt hoàn toàn mọi cổng kết nối mạng của toàn bộ cảng container.",
                                    "Tốc độ gió giật tại khu vực cầu cảng đã hạ nhiệt xuống an toàn dưới ngưỡng ba mươi hải lý.",
                                    "Toàn bộ mười bốn tàu container đang neo đậu đã rời khỏi khu vực cầu cảng an toàn ra ngoài phao số không.",
                                ],
                                "Các bộ điều khiển khả trình cục bộ vẫn còn lưu giữ chứng chỉ mật mã trong bộ nhớ đệm.",
                                "Câu ngay trước là 'Only if local programmable controllers still hold cached cryptographic certificates' -> 'whether they do' = whether they still hold those certificates.",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C2 U2.4] Đúng hay Sai: Cụm 'barring unforeseen radio interference' của Thuyền trưởng Ortiz mang nghĩa là 'trừ phi xảy ra nhiễu sóng vô tuyến bất ngờ không lường trước'.",
                                True,
                                "Đúng — giới từ phân từ 'barring + Noun phrase' (= except if there is / unless X occurs) là cấu trúc rào đón dự phòng rất súc tích ở trình độ C2.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u2-l5-syntactic-economy-contingency-production",
                        "title": "Bài 2.5: Thực hành Viết & Nói C2 — Bản Phân tích Dự phòng Tinh gọn (High-Economy Contingency Brief)",
                        "skill_focus": "writing",
                        "objective": "Soạn thảo Bản Phân tích Dự phòng Chiến lược (240–280 từ) và trình bày miệng 2 phút hội tụ cả 3 dạng Đảo ngữ điều kiện, hệ thống Ellipsis/Substitution và 0% lỗi lặp nghĩa (tautology).",
                        "estimated_minutes": 30,
                        "content": {
                            "learning_objectives": [
                                "Viết văn bản dự phòng chiến lược đạt mật độ thông tin C2 cao nhất: sử dụng tự nhiên 'Should...', 'Were ... to...', 'Had ... not...', 'do so / doing so', và cặp 'if so / if not'.",
                                "Tự biên tập khắt khe để đạt 0 lỗi tautology và 0 cụm giới từ đệm rườm rà.",
                            ],
                            "introduction": "Khép lại Chương 1 của C2, bạn kết hợp cả hai nửa của sự tinh thông ngôn ngữ: chọn từ đúng đến từng vi sắc thái (Unit 1) và nén cú pháp gọn đến mức không thể rút bớt một chữ thừa nào mà không mất nghĩa (Unit 2).",
                            "grammar": [
                                {
                                    "title": "Ma trận Kiểm định Tính Kinh tế Cú pháp C2 (Syntactic Economy Matrix)",
                                    "formula": "1. Open-Contingency Trigger: Should [discrepancy/shock] arise... -> 2. Branching Pro-forms: Verify whether [condition]; if so, [Path A]—if not, [Path B]. -> 3. Counterfactual Guardrail: Were [actor] to [risky move], ...; doing so would render [goal] untenable. -> 4. Historical Anchor: Had [predecessor] not [built buffer], ...",
                                    "usage": "Chuẩn mực cho các bản Risk & Contingency Annex của ngân hàng trung ương, vận hành hạ tầng trọng yếu và hội đồng quản trị.",
                                    "examples": [
                                        "Barring unforeseen regulatory vetoes, settlement cutover proceeds on schedule; should latency exceed threshold, fallback routing activates within seconds.",
                                    ],
                                    "common_mistakes": [
                                        "Lặp lại nguyên cụm động từ dài 8–10 chữ ở câu liền kề thay vì dùng 'doing so' hoặc trợ động từ thế.",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Báo cáo miệng 2 phút về Phương án Dự phòng Thanh khoản & Hạ tầng Đám mây",
                                "scenario": "Ủy ban Rủi ro yêu cầu bạn trình bày ngắn gọn trong 2 phút kế hoạch ứng phó nếu nhà cung cấp đám mây chính gặp sự cố gián đoạn vùng (regional outage).",
                                "sample_dialogue": [
                                    "Risk Chair: Walk us succinctly through what happens if our primary cloud region goes offline during end-of-month payroll clearing.",
                                    "You: Should primary regional telemetry drop for more than ninety seconds, automated health probes verify whether database write-locks have replicated cleanly to Frankfurt. If so, traffic fails over seamlessly within four minutes; if not, settlement queues switch to read-only holding mode, lest split-brain writes corrupt account ledgers. Some vendors suggest disabling cryptographic checksums during failover to shave thirty seconds off recovery. Were we to do so, however, reconciling silent ledger discrepancies afterward would become operationally untenable. Had our infrastructure team not isolated core clearing from analytics workloads last year, multi-region failover would cost triple our current contingency budget.",
                                ],
                                "useful_phrases": [
                                    "Should [metric] drop for more than [threshold], probes verify whether...",
                                    "If so, [Action A]; if not, [Action B], lest [risk] corrupt...",
                                    "Were we to do so, however, [consequence] would become untenable.",
                                    "Had our team not [past safeguard], [outcome] would cost...",
                                ],
                                "pronunciation_focus": "Tạo nhịp tương phản gọn đanh ở cặp rẽ nhánh 'IF SO, [nhịp dứt khoát] traffic fails over...; IF NOT, [nhịp trầm chắc] queues switch to holding mode'.",
                            },
                            "writing": {
                                "prompt": "Viết một Bản Phân tích Rủi ro & Kế hoạch Dự phòng (Strategic Contingency Brief, 240–280 từ) cho một hệ thống vận hành trọng yếu (tài chính, y tế, năng lượng, hàng không hoặc nền tảng dữ liệu lớn).",
                                "word_count_target": "240–280 từ",
                                "instructions": "Bắt buộc tích hợp chuẩn xác và tự nhiên: (1) đủ 3 dạng đảo ngữ điều kiện ('Should...', 'Were ... to...', 'Had ... not...'), (2) ít nhất 2 phép thế/lược bỏ ('do so / doing so', 'if so / if not', 'as was the case'), (3) 1 cấu trúc 'lest + S + V-bare' từ Unit 1, và (4) 0 lỗi tautology, kèm ít nhất 3 từ vựng Unit 2 (unforeseen, untenable, succinct, contingency, discrepancy, by the same token).",
                                "sample_answer": (
                                    "Maintaining uninterrupted cold-chain custody across regional blood banks demands succinct, pre-committed contingency protocols rather than ad-hoc crisis improvisation. "
                                    "Barring unforeseen seismic damage to fibre trunks, automated thermal sensors stream vault readings every thirty seconds.\n\n"
                                    "Should any discrepancy exceed half a degree between primary and backup probes, local controllers immediately test whether compressor coolant pressure remains within specification. "
                                    "If so, redundant secondary chillers engage in place; if not, mobile nitrogen transfer units dispatch automatically from the nearest depot, lest prolonged thermal drift render rare plasma stocks clinically unusable. "
                                    "Cost-cutting consultants recently proposed consolidating all regional reserves into a single mega-warehouse to trim standby generator leases. "
                                    "Were the health authority to do so, however, a single highway closure during monsoon flooding would sever hospital deliveries across four provinces—rendering trauma readiness untenable. "
                                    "By the same token, centralizing inventory would lengthen average emergency courier times beyond safe clinical windows.\n\n"
                                    "Distributed resilience carries modest standby overhead, yet that premium is negligible beside replacement costs. "
                                    "Had provincial directors not ring-fenced a dedicated contingency reserve after the 2021 typhoon, three coastal maternity wards would have run out of typed blood within thirty-six hours. Critics contend that maintaining parallel cold-chain depots looks costly in calm quarters; if so, they conflate operational efficiency with systemic survivability. Were regional planners to dismantle redundant staging hubs solely to flatter quarterly utilization metrics, they would render coastal triage protocols untenable at the very hour when cascading infrastructure failures strike. Prudent governance pays a modest standing premium today so clinical networks can endure tomorrow."
                                ),
                                "rubric": [
                                    "Điểm mạnh về Độ nén Cú pháp C2 (Syntactic Economy): Phối hợp liền mạch cả 3 loại đảo ngữ điều kiện ('Should any discrepancy exceed...', 'Were the health authority to do so...', 'Had provincial directors not ring-fenced...') với 'If so / if not', 'to do so' và 'lest... drift render' mà câu văn vẫn sáng rõ như pha lê; cần cải thiện nếu viết tắt 'Hadn't' hoặc dùng 'do so' cho động từ trạng thái.",
                                    "Điểm mạnh về Kỷ luật Ngôn từ (Zero Tautology): Văn phong súc tích, không một từ đệm thừa ('revert back', 'past history', 'due to the fact that'); dùng chuẩn 'Barring unforeseen...', 'untenable', 'By the same token'.",
                                    "Điểm mạnh về Logic Hệ thống: Chuỗi rẽ nhánh quyết định (decision tree) chặt chẽ, thực chất.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra chuỗi quy chiếu và kỷ luật từ vựng trong bài mẫu",
                                "steps": [
                                    "Xác nhận tiền từ của 'If so', 'if not', và 'to do so' trong đoạn 2 đều khớp 100% ngữ pháp và logic.",
                                    "Kiểm tra động từ sau 'lest' ('lest prolonged thermal drift render...'): chủ ngữ số ít 'drift' đi với nguyên mẫu 'render' không '-s'!",
                                ],
                                "worked_example": "C2 synthesis across Units 1 & 2: 'Should...' + 'If so / if not' + 'lest [singular S] render' + 'Were [S] to do so' + 'By the same token' + 'Had [S] not...'.",
                            },
                            "independent_practice": {
                                "title": "Soạn Strategic Contingency Brief 240–280 từ & Trình bày 2 phút",
                                "task": "Viết bản Contingency Brief 240–280 từ cho hệ thống chuyên môn của bạn, tự rà soát từng câu để cắt sạch từ thừa và đối chiếu rubric C2.",
                                "self_check": [
                                    "Có đủ 'Should', 'Were... to', 'Had... not' đúng quy tắc không viết tắt.",
                                    "0 lỗi tautology và có ít nhất 2 phép thế mệnh đề ('if so/if not', 'do so').",
                                ],
                            },
                            "summary": [
                                "Hoàn thành Chương 1 C2: bạn đã nắm vững nền tảng tinh chuẩn nhất của cấp độ Proficiency — vi sắc thái từ vựng, thức giả định toàn phổ, đảo ngữ điều kiện trang trọng và tính kinh tế cú pháp.",
                            ],
                            "knowledge_connection": {
                                "previous": "Hợp nhất trọn vẹn kiến thức Unit 1 và Unit 2 thành văn phong điều hành – pháp chế tinh gọn bậc C2.",
                                "next": "Làm Unit 2 Assessment & Module 1 Assessment trước khi bước sang Chương 2: Giải mã Châm biếm, Nói giảm (Litotes), Ẩn ý & Tổng hợp Biện chứng Đa nguồn.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U2.5] Chọn đoạn văn đạt chuẩn cao nhất về Đảo ngữ điều kiện, Thế mệnh đề và Tính súc tích bậc C2:",
                                [
                                    "Should latency exceed eighty milliseconds, probes check whether secondary routes remain clear; if so, traffic shifts automatically. Were operators to disable encryption during failover, doing so would render compliance untenable.",
                                    "Should latency exceeds eighty milliseconds across primary gateways, probes check whether secondary routes stay open; if so, traffic shifts. Weren't operators to maintain encryption during failover, doing so would prove unattainable.",
                                    "If should latency exceed eighty milliseconds during peak clearing, operators immediately revert back to past history protocols, and the second server contains valid keys while the third backup node does so too.",
                                    "Hadn't regional operators disabled baseline encryption, due to the fact that routing latency rose unexpectedly at this point in time, regulatory consensus regarding compliance stability would remain completely unanimous.",
                                ],
                                "Should latency exceed eighty milliseconds, probes check whether secondary routes remain clear; if so, traffic shifts automatically. Were operators to disable encryption during failover, doing so would render compliance untenable.",
                                "Câu A chuẩn xác tuyệt đối: 'Should latency exceed' (nguyên mẫu), 'if so', 'Were operators to disable', 'doing so' (thay cho hành động 'disable encryption') và 'render compliance untenable'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C2 U2.5] Điền giới từ phân từ C2 (7 chữ cái, mang nghĩa 'trừ phi xảy ra / nếu không có biến cố'): '___ unforeseen customs delays, the cryogenic spectrometer arrives on Tuesday.'",
                                ["Barring", "barring"],
                                "'Barring unforeseen [delays/circumstances]' = trừ phi xảy ra sự chậm trễ bất ngờ không lường trước.",
                                hint="Giới từ phân từ bắt đầu bằng 'Barr...'",
                            ),
                            _order(
                                "[C2 U2.5] Sắp xếp các cụm thành câu đảo ngữ điều kiện loại 3 phủ định chuẩn C2:",
                                ["Had", "provincial treasuries", "not ring-fenced", "contingency funds,", "clinics would have", "faced insolvency."],
                                "Trật tự đảo ngữ phủ định loại 3 chuẩn C2: 'Had + Subject + not + V3'.",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C2 Unit 2 Assessment] Chọn câu hoàn chỉnh đúng chuẩn Đảo ngữ điều kiện loại 2 phủ định bậc C2:",
                        [
                            "Were the consortium not to secure grid priority this year, the hydrogen plant would prove commercially untenable.",
                            "Weren't the consortium to secure grid priority this year, the hydrogen plant would prove untenable.",
                            "Were the consortium not secure grid priority this year, the hydrogen plant would prove unattainable.",
                            "Should the consortium not secured grid priority, the hydrogen plant would prove untenable.",
                        ],
                        "Were the consortium not to secure grid priority this year, the hydrogen plant would prove commercially untenable.",
                        "Đảo ngữ loại 2 phủ định đặt 'not' sau chủ ngữ kèm 'to-infinitive': 'Were + S + not + to V'.",
                    ),
                    _fill(
                        "[C2 Unit 2 Assessment] Điền cụm thế 2 từ thay thế cho cụm động từ hành động vừa nêu ('renegotiate debt covenants early'): 'Several carriers sought to renegotiate debt covenants early, and those that ___ ___ survived the rate hike.'",
                        ["did so"],
                        "Quá khứ của 'do so' ('did so') thay thế gọn gàng toàn bộ cụm động từ hành động 'renegotiate debt covenants early'.",
                        hint="Trợ động từ quá khứ + so (2 từ)",
                    ),
                    _tf(
                        "[C2 Unit 2 Assessment] Đúng hay Sai: Cụm 'revert back to a completely unanimous consensus' được khuyến khích trong văn viết C2 vì dùng nhiều từ nhấn mạnh.",
                        False,
                        "Sai — câu mắc tới hai lỗi lặp nghĩa dư thừa (tautology): 'revert' vốn đã có nghĩa là quay trở lại (dư 'back'), và 'unanimous' vốn đã là tuyệt đối 100% đồng thuận (dư 'completely' và lặp nghĩa với 'consensus').",
                    ),
                    _order(
                        "[C2 Unit 2 Assessment] Sắp xếp các cụm thành câu suy luận song song chuẩn C2:",
                        ["Open audits", "reward diligent teams;", "by the same token,", "they swiftly expose", "chronic negligence."],
                        "'by the same token' kết nối hai hệ quả xuất phát từ cùng một cơ chế minh bạch.",
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[C2 Module 1 Assessment] Chọn phương án đúng cho câu: 'Little ___ that a technical footnote in Annex B would reshape national competition law.'",
                [
                    "did the drafters realize",
                    "the drafters realized",
                    "realized the drafters",
                    "hadn't the drafters realized",
                ],
                "did the drafters realize",
                "'Little' mang nghĩa phủ định đứng đầu câu kích hoạt đảo ngữ quá khứ đơn: 'Little + did + S + V-bare'.",
            ),
            _mcq(
                "[C2 Module 1 Assessment] Chọn câu kết hợp đúng cả Mandative Subjunctive lẫn liên từ phòng ngừa 'lest':",
                [
                    "The charter stipulates that every member state submit audited metrics, lest selective reporting erode treaty credibility.",
                    "The charter stipulates that every member state submits audited metrics, lest selective reporting erodes credibility.",
                    "The charter stipulates that every member state submit metrics, lest selective reporting does not erode credibility.",
                    "Suffices it to say that every member state submits metrics, lest credibility eroded.",
                ],
                "The charter stipulates that every member state submit audited metrics, lest selective reporting erode treaty credibility.",
                "Cả hai động từ sau 'stipulates that' ('submit') và sau 'lest' ('erode') đều dùng nguyên mẫu không '-s' với chủ ngữ số ít, không thêm 'not' sau 'lest'.",
            ),
            _fill(
                "[C2 Module 1 Assessment] Điền từ đúng (trạng từ của 'ostensible') báo hiệu khoảng cách giữa lý do công bố bề mặt và thực chất: '___ designed to protect small savers, the fee cap quietly subsidized dominant clearing banks.'",
                ["Ostensibly", "ostensibly"],
                "'Ostensibly' = xét theo lý do nêu ra bề ngoài (ngầm báo hiệu thực tế đi theo hướng khác).",
                hint="Trạng từ 10 chữ cái bắt đầu bằng 'Ostens...'",
            ),
            _tf(
                "[C2 Module 1 Assessment] Đúng hay Sai: Câu 'Had the oversight committee been alerted earlier, the accounting discrepancy would have been contained.' dùng chuẩn xác đảo ngữ điều kiện loại 3 bị động.",
                True,
                "Đúng — 'Had + S + been + V3' là cấu trúc đảo ngữ điều kiện loại 3 ở thể bị động hoàn toàn chuẩn mực.",
            ),
        ],
    },
    # =========================================================================
    # MODULE 2: ADVANCED INTERPRETATION, PRAGMATIC SUBTEXT & MULTI-SOURCE SYNTHESIS (UNITS 3–4)
    # =========================================================================
    {
        "title": "Chương 2: Giải mã Hàm ý Sâu, Châm biếm – Nói giảm (Litotes) & Tổng hợp Biện chứng C2",
        "description": "Phát triển năng lực đặc trưng nhất phân biệt C2 với C1: nhận diện châm biếm khô (dry irony), phép nói giảm phủ định kép (Litotes: 'not entirely devoid of', 'hardly an unmitigated triumph'), khen nhạt để chê sâu (damning with faint praise), mệnh đề tuyệt đối (Nominative Absolutes) và tổng hợp biện chứng từ ba hệ tư tưởng xung đột.",
        "objectives": [
            "Giải mã và sử dụng tinh tế phép Nói giảm Litotes, châm biếm trí tuệ (dry irony) và từ vựng phê bình sắc thái (unmitigated, devoid of, pedestrian, veneer, double-edged, damning with faint praise).",
            "Làm chủ cấu trúc Mệnh đề Phân từ Tuyệt đối (Nominative Absolute Constructions: 'The archival embargo having expired, ...', 'Other variables held constant, ...') để đạt độ nén học thuật C2.",
            "Tổng hợp biện chứng ba nguồn tài liệu/hệ quy chiếu xung đột thành một luận điểm vượt gộp (dialectical synthesis).",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 3: IRONY, UNDERSTATEMENT (LITOTES) & PRAGMATIC SUBTEXT
            # -----------------------------------------------------------------
            {
                "title": "Unit 3: Irony, Understatement (Litotes) & Pragmatic Subtext",
                "description": "Nghệ thuật nói giảm phủ định kép (Litotes), châm biếm tinh tế kiểu Anh–Mỹ học thuật và đọc thấu lời chê ẩn dưới vỏ bọc khen xã giao.",
                "lessons": [
                    {
                        "slug": "en-c2-u3-l1-irony-litotes-subtext-vocab",
                        "title": "Bài 3.1: Từ vựng Phê bình Tinh tế, Khen Nhạt để Chê Sâu & Nói giảm C2",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng và giải mã chính xác 6 từ/cụm từ sắc thái C2 (unmitigated, devoid of, pedestrian, veneer, damning with faint praise, charitably) trong văn bản bình luận và phê bình.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Nhận diện ngay ý nghĩa thật đằng sau các cụm phê bình gián tiếp bậc C2: 'hardly an unmitigated success', 'not entirely devoid of merit', 'pedestrian prose', 'a thin veneer of', 'damn with faint praise', 'to put it charitably'.",
                                "Tránh bẫy hiểu theo nghĩa đen tích cực khi gặp giọng văn mỉa mai tiết chế (dry ironic understatement).",
                            ],
                            "introduction": "Người đọc C1 có thể hiểu một lời phê bình ngoại giao lịch sự; nhưng chỉ người đọc C2 mới mỉm cười nhận ra độ sắc lạnh khi một nhà phê bình viết: 'The white paper's typography, at least, is admirable' — một đòn 'damning with faint praise' (khen một chi tiết vụn vặt để ngầm kết án toàn bộ nội dung là thảm họa!).",
                            "vocabulary": [
                                {
                                    "word": "unmitigated",
                                    "reading": "/ʌnˈmɪt.ə.ɡeɪ.tɪd/",
                                    "pos": "adjective",
                                    "meaning": "hoàn toàn, tuyệt đối không có điểm nào vớt vát giảm nhẹ (thường đi với danh từ tiêu cực: disaster, catastrophe; hoặc trong phủ định nói giảm: 'hardly an unmitigated triumph')",
                                    "example": "Deregulating commuter rail fares without competition safeguards proved an unmitigated fiasco.",
                                    "example_vi": "Việc thả nổi giá vé tàu ngoại ô mà không có chốt bảo vệ cạnh tranh đã trở thành một thất bại toàn diện không gì bào chữa nổi.",
                                    "collocations": ["an unmitigated disaster/fiasco", "hardly an unmitigated triumph (litotes!)"],
                                    "context": "Khi viết 'The summit was hardly an unmitigated triumph', nghĩa thực chất là hội nghị đó thất bại nặng nề!",
                                    "common_mistake": "Hiểu nhầm 'hardly an unmitigated triumph' là 'gần đạt thắng lợi lớn' -> thực chất là phép nói giảm châm biếm!",
                                },
                                {
                                    "word": "devoid (of)",
                                    "reading": "/dɪˈvɔɪd/",
                                    "pos": "adjective (predicative)",
                                    "meaning": "hoàn toàn trống rỗng, thiếu vắng sạch bóng (một phẩm chất cần có)",
                                    "example": "The glossy sustainability brochure was virtually devoid of auditable emissions baselines.",
                                    "example_vi": "Cuốn ấn phẩm phát triển bền vững bóng bẩy ấy gần như trống rỗng không có lấy một mốc phát thải cơ sở nào kiểm toán được.",
                                    "collocations": ["entirely/virtually devoid of", "not altogether devoid of charm (litotes)"],
                                    "context": "Trong Litotes C2: 'not entirely devoid of insight' = có lác đác đôi chút ý hay (khen rất dè sẻn!).",
                                    "common_mistake": "Đặt trước danh từ kiểu 'a devoid report' -> ✓ 'devoid' chỉ đứng sau danh từ hoặc sau động từ nối ('a report devoid of data').",
                                },
                                {
                                    "word": "pedestrian",
                                    "reading": "/pəˈdes.tri.ən/",
                                    "pos": "adjective (figurative C2 sense)",
                                    "meaning": "tầm thường, nhạt nhẽo, thiếu trí tưởng tượng và chiều sâu sáng tạo",
                                    "example": "For all its grand title, the monograph offers a remarkably pedestrian restatement of textbook truisms.",
                                    "example_vi": "Bất chấp nhan đề kêu như chuông, chuyên khảo ấy chỉ đưa ra một bản nhắc lại nhạt nhẽo tầm thường những lẽ hiển nhiên trong sách giáo khoa.",
                                    "collocations": ["pedestrian prose/analysis", "a pedestrian adaptation"],
                                    "context": "Nghĩa đen A2 là 'người đi bộ'; nghĩa tính từ phê bình C2 là 'đi bộ lạch bạch dưới đất — chẳng có chút bay bổng trí tuệ nào'!",
                                    "common_mistake": "Đọc bài phê bình sách thấy 'pedestrian analysis' lại dịch thành 'phân tích giao thông người đi bộ'!",
                                },
                                {
                                    "word": "veneer",
                                    "reading": "/vəˈnɪr/",
                                    "pos": "noun",
                                    "meaning": "lớp vỏ hào nhoáng mỏng tang bên ngoài che đậy thực chất yếu kém/trái ngược bên trong",
                                    "example": "A thin veneer of consultative workshops masked a decision already finalized behind closed doors.",
                                    "example_vi": "Một lớp vỏ mỏng các buổi hội thảo tham vấn chỉ nhằm che đậy một quyết định vốn đã được chốt xong sau cánh cửa đóng kín.",
                                    "collocations": ["a thin/glossy veneer of", "strip away the veneer"],
                                    "context": "Ẩn dụ từ lớp gỗ dán mỏng phủ ngoài gỗ tạp — cực kỳ sắc sảo khi bóc trần hình thức bề nổi.",
                                    "common_mistake": "Dùng 'veneer' để khen nền tảng vững chắc ('a solid veneer of rigor' -> mâu thuẫn hình ảnh!).",
                                },
                                {
                                    "word": "damn with faint praise",
                                    "reading": "/dæm wɪð feɪnt preɪz/",
                                    "pos": "idiom",
                                    "meaning": "chê ngầm sâu cay bằng cách chỉ khen lấy lệ một chi tiết nhỏ nhặt không quan trọng",
                                    "example": "Calling a symphony 'mercifully punctual' is a textbook way to damn it with faint praise.",
                                    "example_vi": "Khen một bản giao hưởng là 'may sao kết thúc đúng giờ' là cách kinh điển để chê sâu cay bằng lời khen nhạt.",
                                    "collocations": ["damn [work/candidate] with faint praise"],
                                    "context": "Khái niệm chìa khóa để giải mã thư giới thiệu, bài điểm sách và bình luận văn hóa Anh–Mỹ ở mức C2.",
                                    "common_mistake": "Đọc thư nhận xét ứng viên chỉ khen 'always dresses neatly' mà không nhận ra người viết đang ngầm cảnh báo năng lực chuyên môn yếu!",
                                },
                                {
                                    "word": "charitably (to put it charitably)",
                                    "reading": "/ˈtʃer.ə.tə.bli/",
                                    "pos": "adverb / discourse phrase",
                                    "meaning": "nói một cách nhân từ/rộng lượng hết mức rồi đấy (dùng chêm vào để báo hiệu thực tế còn tệ hơn chữ vừa dùng!)",
                                    "example": "The vendor's latency projections were, to put it charitably, optimistic.",
                                    "example_vi": "Các dự báo độ trễ của nhà cung cấp, nói một cách rộng lượng hết mức, là quá lạc quan (hàm ý thật: phi thực tế / phóng đại!).",
                                    "collocations": ["to put it charitably / mildly", "a charitable interpretation"],
                                    "context": "Khi tác giả C2 viết 'to put it charitably, optimistic', chữ 'optimistic' mang hàm ý châm biếm = ảo tưởng!",
                                    "common_mistake": "Hiểu 'charitably' ở đây là quyên góp từ thiện tài chính.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Giải mã nhiệt độ thật sau lời khen nhạt & nói giảm C2",
                                "steps": [
                                    "Dịch hàm ý thật của câu: 'The candidate's three-hundred-page thesis is, to put it charitably, unhurried—and its bibliography is undeniably alphabetical.' -> Luận án lê thê buồn tẻ và ngoài việc xếp danh mục tài liệu đúng thứ tự ABC ra thì chẳng có đóng góp học thuật nào ('damning with faint praise')!",
                                    "Kiểm tra vị trí ngữ pháp của 'devoid': sửa 'a devoid-of-nuance speech' -> 'a speech wholly devoid of nuance'.",
                                ],
                                "worked_example": "Stripped of its econometric veneer, the forecast offered a pedestrian extrapolation that proved, to put it charitably, ill-timed.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu phê bình tiết chế kiểu C2 (không dùng một tính từ chửi bới thô thiển nào)",
                                "task": "Viết 3 câu nhận xét một báo cáo hoặc bộ phim tệ bằng giọng văn châm biếm trí tuệ C2: (1) dùng 'hardly an unmitigated...', (2) dùng 'a thin veneer of' + 'pedestrian', (3) dùng ', to put it charitably, ...'.",
                                "self_check": [
                                    "Đảm bảo 'devoid of' đứng sau danh từ hoặc sau 'be'.",
                                    "Giữ giọng văn điềm tĩnh, lịch lãm — độ sắc đến từ sự kiềm chế chứ không phải từ ngữ nặng nề.",
                                ],
                            },
                            "summary": [
                                "Từ vựng hàm ý C2 (unmitigated, devoid of, pedestrian [nghĩa bóng: tầm thường], veneer, damn with faint praise, to put it charitably) mở khóa tầng nghĩa châm biếm tiết chế của văn hóa học thuật Anh–Mỹ.",
                            ],
                            "knowledge_connection": {
                                "previous": "Đưa năng lực đọc hàm ý ngoại giao ở C1 lên tầng thẩm định phong cách châm biếm và phê bình văn hóa C2.",
                                "next": "Hệ thống hóa cơ chế ngữ pháp – ngữ dụng của Phép Nói giảm Phủ định kép (Litotes) & Irony Markers ở Bài 3.2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U3.1] Khi một nhà điểm sách viết: 'For all its mathematical veneer, the chapter delivers a thoroughly pedestrian account of market panics', nhận định thực sự của tác giả là gì?",
                                [
                                    "Dù khoác lớp vỏ công thức toán học hào nhoáng bên ngoài, chương sách chỉ đưa ra một bài mô tả tầm thường, nhạt nhẽo thiếu chiều sâu.",
                                    "Chương sách phân tích xuất sắc tác động của khủng hoảng thị trường đối với người đi bộ trên phố.",
                                    "Các công thức toán học tinh vi trong chương sách đã kiến tạo nên một đột phá lý thuyết vững chắc, vượt xa lối phân tích kinh tế học truyền thống.",
                                    "Chương sách bị phê bình vì hoàn toàn thiếu vắng bất kỳ công thức toán học hay mô hình định lượng nào để minh họa cho lập luận về khủng hoảng.",
                                ],
                                "Dù khoác lớp vỏ công thức toán học hào nhoáng bên ngoài, chương sách chỉ đưa ra một bài mô tả tầm thường, nhạt nhẽo thiếu chiều sâu.",
                                "'veneer' = lớp vỏ bề nổi che đậy bên ngoài; 'pedestrian' (nghĩa bóng C2) = tầm thường, thiếu sáng tạo.",
                                "vocabulary_practice",
                            ),
                            _mcq(
                                "[C2 U3.1] Câu nào dưới đây là ví dụ điển hình nhất của thủ pháp 'damning with faint praise' (khen nhạt chi tiết phụ để chê sâu toàn cục)?",
                                [
                                    "Asked to evaluate the keynote's groundbreaking claims, the chair remarked only that the slides used an exceptionally legible font.",
                                    "The chair praised the keynote as a rigorous, empirically grounded synthesis of three decades of archival work.",
                                    "The chair unequivocally refuted the keynote's statistical baseline using census records.",
                                    "The chair commended both the originality of the hypothesis and the robustness of the sensitivity checks.",
                                ],
                                "Asked to evaluate the keynote's groundbreaking claims, the chair remarked only that the slides used an exceptionally legible font.",
                                "Khi được hỏi về giá trị học thuật đột phá mà chỉ khen 'phông chữ trên slide dễ đọc', người nói đang ngầm bác bỏ hoàn toàn giá trị nội dung.",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C2 U3.1] Điền tính từ vị ngữ đi với 'of' (hoàn toàn trống rỗng / thiếu vắng): 'Stripped of promotional jargon, the white paper proved virtually ___ of testable hypotheses.'",
                                ["devoid"],
                                "'virtually devoid of [X]' = gần như hoàn toàn trống rỗng, không có lấy [X].",
                                hint="Tính từ 6 chữ cái bắt đầu bằng 'dev...'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u3-l2-litotes-understatement-pragmatics",
                        "title": "Bài 3.2: Ngữ pháp & Ngữ dụng Phép Nói giảm Phủ định kép (Litotes & Calibrated Understatement)",
                        "skill_focus": "grammar",
                        "objective": "Phân tích và vận dụng chính xác Phép Litotes (not un-, hardly devoid of, scarcely inconspicuous, less than candid) cùng thanh từ định hướng mỉa mai (so-called, purported, air-quote framing) ở trình độ C2.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt rõ Litotes tinh tế bậc C2 ('not uncommon', 'hardly unprecedented', 'less than transparent') với lỗi phủ định kép sai ngữ pháp ('didn't see nothing').",
                                "Đo đúng thang bậc hàm ý của 'less than + positive adj' (= khá tệ!) vs. 'not un- + adj' (khẳng định có chừng mực, thận trọng).",
                            ],
                            "introduction": "Vì sao học giả C2 viết 'Such side effects are not uncommon' thay vì viết 'common', hoặc viết 'His testimony was less than candid' thay vì 'He lied'? Trong trường hợp một, 'not uncommon' chính xác hơn 'common' vì nó bác bỏ giả định 'hiếm gặp' mà không phóng đại thành 'đa số'! Trong trường hợp hai, 'less than candid' buộc tội thiếu trung thực bằng phong thái đĩnh đạc không thể bị bắt bẻ là phỉ báng cảm tính.",
                            "grammar": [
                                {
                                    "title": "1. Phép Litotes (Negating the Opposite: not un-Adj / hardly / scarcely / not without)",
                                    "formula": "not + un-/in-/im-[Adj] (e.g., not implausible, not insignificant, not unsympathetic)  |  not without + Noun (not without merit / risk)  |  hardly / scarcely + [extreme Adj/Noun] (hardly an isolated slip)",
                                    "usage": "Litotes KHÔNG đơn thuần bằng dấu cộng (+): (a) Với từ trung tính/tích cực ('not implausible', 'not without merit'), nó biểu đạt sự công nhận THẬN TRỌNG, dè dặt (yếu hơn 'plausible/excellent', mạnh hơn 'impossible'); (b) Với 'hardly / scarcely + positive extreme' ('hardly reassuring', 'scarcely a triumph'), nó mang nghĩa PHÊ PHÁN MẠNH (= rất đáng lo ngại / thất bại!).",
                                    "examples": [
                                        "The committee was not unsympathetic to rural hospitals, yet statutory caps left little room for waivers.",
                                        "A thirty-percent margin error is hardly a trivial rounding discrepancy.",
                                        "The proposal is not without merit, provided its governance loopholes are sealed.",
                                    ],
                                    "common_mistakes": [
                                        "Ghép 3–4 tầng phủ định gây rối não ('It is not impossible that he was not unaware...') -> Litotes chuẩn C2 chỉ dùng ĐÚNG 2 cực phủ định ('not unaware' = thực chất biết rất rõ!) để tạo điểm nhấn sắc lạnh, không lạm dụng quá 1–2 lần mỗi trang.",
                                    ],
                                },
                                {
                                    "title": "2. 'Less than + Positive Adjective' & Epistemic Distancing Modifiers (purported, self-styled, putative)",
                                    "formula": "less than + [candid / forthcoming / transparent / stellar / convincing] (= thiếu trung thực / rất kém thuyết phục!)  |  purported / alleged / self-styled / would-be + Noun (tạo khoảng cách hoài nghi với danh xưng tự nhận)",
                                    "usage": "'less than + Adj tích cực' là cấu trúc nói giảm phê phán cực kỳ phổ biến trong báo cáo điều tra và bình duyệt C2. 'purported' (= cái được tự nhận là) và 'self-styled' (= tự phong) bác bỏ tính chính danh chỉ bằng một tính từ đứng trước.",
                                    "examples": [
                                        "Internal emails suggest executives were less than forthcoming about battery degradation rates.",
                                        "Independent tests failed to replicate the purported efficiency gains of the self-styled 'quantum' optimizer.",
                                    ],
                                    "common_mistakes": [
                                        "Dùng 'less than' trước tính từ tiêu cực ('less than terrible') khi muốn chê — 'less than' đi với tính từ TÍCH CỰC ('less than stellar / less than rigorous') mới tạo hiệu ứng phê phán sắc lạnh!",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Định vị chính xác hàm ý của 3 mẫu Litotes",
                                "steps": [
                                    "Giải mã nghĩa thật: (1) 'The witness was not unaware of the offshore account.' -> Nhân chứng BIẾT RÕ về tài khoản đó (nhấn mạnh trách nhiệm không thể chối cãi!).",
                                    "(2) 'Compliance monitoring proved less than rigorous.' -> Khâu giám sát tuân thủ rất LỎNG LẺO, yếu kém.",
                                ],
                                "worked_example": "The purported cost savings proved hardly reassuring once auditors uncovered a less than transparent fee structure.",
                            },
                            "independent_practice": {
                                "title": "Chuyển đổi 3 câu phê bình thô sang phong thái Litotes & Distancing C2",
                                "task": "Viết lại 3 câu suồng sã sang thanh ghi điều tra C2: (1) 'He knew about the bug!' -> dùng 'not unaware of'; (2) 'Their openness was fake and weak.' -> dùng 'less than forthcoming/transparent'; (3) 'The fake 'revolutionary' chip had some small good ideas.' -> dùng 'purported' và 'not without merit'.",
                                "self_check": [
                                    "Không dùng quá 2 yếu tố phủ định trong cùng một cụm Litotes.",
                                    "Đặt tính từ tích cực sau 'less than' ('less than candid/rigorous').",
                                ],
                            },
                            "summary": [
                                "Litotes bậc C2 phân tách tinh vi: 'not un-[Adj] / not without [N]' tạo sự khẳng định dè dặt (hoặc nhấn mạnh 'not unaware' = biết rất rõ), trong khi 'hardly [positive]' và 'less than [positive Adj]' truyền tải sự phê phán nghiêm khắc dưới vẻ điềm tĩnh.",
                                "'purported' và 'self-styled' tạo khoảng cách hoài nghi học thuật ngay ở cấp độ cụm danh từ.",
                            ],
                            "knowledge_connection": {
                                "previous": "Cung cấp bộ khung ngữ pháp cho toàn bộ từ vựng phê bình gián tiếp ở Bài 3.1.",
                                "next": "Thực chiến giải mã bài tiểu luận văn hóa – truyền thông đậm chất châm biếm tiết chế ở Bài 3.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U3.2] Trong biên bản điều tra C2, câu 'Senior managers were not unaware of the valve corrosion, yet their disclosure to regulators remained less than forthcoming' truyền tải ý nghĩa thực chất nào?",
                                [
                                    "Các quản lý cấp cao thực ra biết rõ về tình trạng ăn mòn van, nhưng lại thiếu trung thực và giấu giếm khi báo cáo với cơ quan quản lý.",
                                    "Các quản lý cấp cao hoàn toàn không biết gì về sự cố ăn mòn van nên báo cáo rất cởi mở.",
                                    "Cơ quan quản lý an toàn công nghiệp đã khen ngợi ban giám đốc vì gửi bản báo cáo ngắn gọn, súc tích và sớm hơn kỳ hạn dự kiến.",
                                    "Mức độ ăn mòn kỹ thuật của các van áp suất thấp hơn nhiều so với ngưỡng pháp lý bắt buộc phải báo cáo cho cơ quan thanh tra.",
                                ],
                                "Các quản lý cấp cao thực ra biết rõ về tình trạng ăn mòn van, nhưng lại thiếu trung thực và giấu giếm khi báo cáo với cơ quan quản lý.",
                                "'not unaware of' (Litotes) = biết rất rõ, không thể lấy cớ vô tình; 'less than forthcoming' = không cởi mở/thiếu minh bạch trung thực.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C2 U3.2] Điền tính từ phân từ C2 (9 chữ cái, mang nghĩa 'được họ tự tuyên bố là như vậy — nhưng người viết hoài nghi chưa kiểm chứng'): 'Independent chemists found zero active enzymes in the ___ miracle supplement.'",
                                ["purported"],
                                "'the purported [X]' tạo khoảng cách hoài nghi khách quan đối với một tuyên bố chưa được chứng minh.",
                                hint="Tính từ bắt đầu bằng 'purport...'",
                            ),
                            _order(
                                "[C2 U3.2] Sắp xếp các cụm thành câu nhận định Litotes cân bằng chuẩn C2:",
                                ["The proposal", "is not without", "theoretical merit,", "yet its timeline", "remains scarcely", "credible."],
                                "Phối hợp hai tầng Litotes: 'not without theoretical merit' (công nhận dè dặt) và 'scarcely credible' (bác bỏ tính khả thi của tiến độ).",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u3-l3-satirical-cultural-essay-reading",
                        "title": "Bài 3.3: Đọc sâu Tiểu luận Châm biếm Trí tuệ — The Rebranding of Corporate Mediocrity",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài tiểu luận phê bình văn hóa doanh nghiệp bậc C2 (~295 từ) sử dụng giọng châm biếm khô (dry irony), phép tương phản giữa khẩu hiệu khoa trương và thực tại tầm thường.",
                        "estimated_minutes": 27,
                        "content": {
                            "learning_objectives": [
                                "Nhận biết giọng điệu mỉa mai tinh tế (ironic register juxtaposition) khi tác giả cố tình đặt ngôn ngữ cao siêu cạnh những phiền toái đời thường.",
                                "Tách bạch điều tác giả giả vờ tán thưởng trên bề mặt với mục tiêu phê phán thực sự bên dưới.",
                            ],
                            "introduction": "Một cột mốc phân định C2 rõ rệt trong các kỳ thi Cambridge C2 Proficiency hay đọc hiểu báo chí *The New Yorker / Financial Times Weekend* là văn bản châm biếm không hề có dấu chấm than hay lời chê trực diện: tác giả giữ vẻ mặt hoàn toàn nghiêm trang trong khi dựng lên sự kệch cỡm của ngôn ngữ đánh bóng thương hiệu.",
                            "reading": {
                                "title": "Thought Leaders in the Waiting Room: Notes on Performative Innovation",
                                "passage": (
                                    "Rarely in commercial history has so much heroic vocabulary been mobilized on behalf of such pedestrian transactions. "
                                    "One no longer buys a kettle or renews commuter rail insurance; one enters an 'ecosystem,' co-creates a 'frictionless journey,' and aligns with a 'purpose-driven mobility partner.' "
                                    "Were customer experience commensurate with the grandeur of press releases, modern life would resemble an unbroken renaissance.\n\n"
                                    "Reality, to put it charitably, has proved less than cooperative. "
                                    "Behind a glossy veneer of 'human-centric agility,' callers attempting to dispute an erroneous utility bill still navigate forty-minute automated labyrinths expressly engineered to exhaust mortal patience. "
                                    "The purported chatbot concierge—not altogether devoid of grammatical politeness—cheerfully apologizes for one's frustration while offering three links irrelevant to the invoice at hand. "
                                    "To call such encounters 'hardly an unmitigated triumph of service design' would be to damn them with undue generosity.\n\n"
                                    "What makes grandiose corporate prose insidious is not merely aesthetic inflation, but institutional self-deception. "
                                    "When executive dashboards rechristen staffing cuts as 'right-sized empowerment' and service bottlenecks as 'digital self-reliance,' boards insulate themselves from operational truth. "
                                    "Organizations confident in the caliber of their craft seldom need cathedral rhetoric to sell a working kettle."
                                ),
                                "translation": (
                                    "Hiếm khi nào trong lịch sử thương mại lại có nhiều từ vựng hào hùng đến thế được huy động chỉ để phục vụ cho những giao dịch đời thường nhạt nhẽo đến vậy. "
                                    "Người ta không còn mua một chiếc ấm đun nước hay gia hạn bảo hiểm tàu ngoại ô nữa; người ta bước vào một 'hệ sinh thái', đồng kiến tạo một 'hành trình không điểm nghẽn', và đồng hành cùng một 'đối tác di chuyển giàu sứ mệnh'. "
                                    "Giá như trải nghiệm khách hàng tương xứng với sự vĩ đại của các thông cáo báo chí, đời sống hiện đại hẳn đã giống như một thời kỳ Phục hưng bất tận.\n\n"
                                    "Thực tại, nói một cách nhân từ hết mức, lại tỏ ra chẳng mấy hợp tác. "
                                    "Đằng sau lớp vỏ bóng bẩy của 'sự linh hoạt lấy con người làm trung tâm', những người gọi điện cố khiếu nại một hóa đơn tiền điện sai sót vẫn phải mò mẫm qua mê cung tự động kéo dài bốn mươi phút được thiết kế cốt để vắt kiệt sự kiên nhẫn của người phàm. "
                                    "Vị quản gia ảo tự xưng—dẫu chẳng phải hoàn toàn thiếu phép lịch sự ngữ pháp—vẫn vui vẻ xin lỗi vì sự bức xúc của khách hàng trong khi gửi kèm ba đường dẫn chẳng ăn nhập gì tới tờ hóa đơn đang bàn. "
                                    "Gọi những cuộc chạm trán ấy là 'chưa hẳn một thắng lợi trọn vẹn của thiết kế dịch vụ' vẫn còn là một lời đánh giá quá hào phóng.\n\n"
                                    "Điều khiến thứ văn xuôi doanh nghiệp khoa trương trở nên ngấm ngầm nguy hại không chỉ là sự lạm phát thẩm mỹ, mà là sự tự lừa dối chính mình về mặt thể chế. "
                                    "Khi các bảng báo cáo điều hành đặt tên mới cho việc cắt giảm nhân sự là 'trao quyền tinh gọn' và gọi các điểm nghẽn dịch vụ là 'tự chủ số', hội đồng quản trị đang tự cách ly mình khỏi sự thật vận hành. "
                                    "Những tổ chức thực sự tự tin vào đẳng cấp tay nghề của mình hiếm khi cần đến ngôn từ thánh đường chỉ để bán một chiếc ấm đun nước dùng tốt."
                                ),
                                "strategy_tips": [
                                    "Thưởng thức thủ pháp châm biếm 'bathos / incongruous register' (đặt từ vựng vĩ đại như 'heroic, unbroken renaissance, mortal patience, cathedral rhetoric' cạnh vật nhỏ nhặt 'a working kettle, erroneous utility bill').",
                                    "Xem đoạn 2 đẩy Litotes lên tầng châm biếm kép: khen chatbot 'not altogether devoid of grammatical politeness' (= chỉ được mỗi cái nói câu xin lỗi đúng ngữ pháp, còn lại vô dụng — damning with faint praise!).",
                                ],
                                "key_vocabulary": [
                                    {"word": "aesthetic inflation", "meaning": "sự lạm phát ngôn từ màu mè bề ngoài"},
                                    {"word": "rechristen (A as B)", "meaning": "đặt lại một cái tên mỹ miều mới để che đậy bản chất cũ"},
                                    {"word": "cathedral rhetoric", "meaning": "lối hùng biện trang nghiêm vĩ đại như thánh đường (dùng mỉa mai sự khoa trương không đúng chỗ)"},
                                    {"word": "mortal patience", "meaning": "sự kiên nhẫn hữu hạn của con người trần thế (lối nói cường điệu hóm hỉnh)"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Phân tích bước chuyển từ Châm biếm Hài hước sang Luận điểm Nghiêm túc",
                                "steps": [
                                    "Giải thích hiệu ứng mỉa mai của câu: 'The purported chatbot concierge—not altogether devoid of grammatical politeness—cheerfully apologizes... while offering three irrelevant links.'",
                                    "Ở đoạn 3, tác giả chuyển từ châm biếm bề mặt sang chỉ ra tác hại quản trị sâu xa nào của việc dùng uyển ngữ đánh bóng ('rechristening staffing cuts')?",
                                ],
                                "worked_example": "Irony exposes gap between 'purpose-driven' jargon and 40-minute phone mazes -> serious thesis: euphemistic rebranding blinds boards to operational reality.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn bình luận châm biếm tiết chế C2 (85–105 từ)",
                                "task": "Viết 3–4 câu bình luận về thói quen dùng biệt ngữ khoa trương trong một lĩnh vực quen thuộc (họp hành, tuyển dụng, bất động sản), dùng 1 cấu trúc 'to put it charitably / less than...' và 1 ẩn dụ tương phản thanh ghi như 'cathedral rhetoric / working kettle'.",
                                "self_check": [
                                    "Tuyệt đối không dùng dấu chấm than (!) hay từ ngữ thô lỗ; để chính sự đối lập hình ảnh tạo nên tiếng cười trí tuệ.",
                                    "Câu cuối chốt lại một nhận định quản trị/xã hội sâu sắc.",
                                ],
                            },
                            "summary": [
                                "Châm biếm bậc C2 vận hành bằng độ chênh thanh ghi (register incongruity), nói giảm Litotes và khen nhạt chi tiết phụ để phơi bày sự tự lừa dối thể chế.",
                            ],
                            "knowledge_connection": {
                                "previous": "Hội tụ toàn bộ từ vựng Bài 3.1 và cơ chế Litotes Bài 3.2 trong một tiểu luận mang phong cách tạp chí trí thức lớn.",
                                "next": "Luyện nghe cuộc phỏng vấn phê bình văn hóa đầy ẩn ý, giọng mỉa mai nhẹ và khen nhạt ở Bài 3.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U3.3] Khi tác giả nhận xét chiếc chatbot là 'not altogether devoid of grammatical politeness', mục đích tu từ thực sự của cụm này là gì?",
                                [
                                    "Chê ngầm sâu cay rằng ngoài việc nói lời xin lỗi đúng ngữ pháp máy móc, chatbot hoàn toàn vô dụng trong việc giải quyết hóa đơn sai sót.",
                                    "Ca ngợi bước đột phá ấn tượng của trí tuệ nhân tạo trong việc nâng cao phép lịch sự và sự đồng cảm của dịch vụ chăm sóc khách hàng.",
                                    "Khuyến nghị người tiêu dùng nên giữ thái độ lịch sự và chuẩn mực ngữ pháp hơn khi nhắn tin khiếu nại với các hệ thống tự động.",
                                    "Chứng minh rằng lỗi câu chữ và thiếu phép lịch sự trong giao tiếp là nguyên nhân trực tiếp gây ra sai sót trong hóa đơn tiền điện.",
                                ],
                                "Chê ngầm sâu cay rằng ngoài việc nói lời xin lỗi đúng ngữ pháp máy móc, chatbot hoàn toàn vô dụng trong việc giải quyết hóa đơn sai sót.",
                                "Đây là sự kết hợp giữa Litotes ('not altogether devoid of...') và 'damning with faint praise' — chỉ khen phép lịch sự câu chữ để làm bật sự bất lực giải quyết vấn đề.",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C2 U3.3] Theo đoạn 3, tác hại nghiêm trọng nhất của thứ ngôn ngữ doanh nghiệp khoa trương ('grandiose corporate prose') đối với chính tổ chức đó là gì?",
                                [
                                    "Nó dẫn tới sự tự lừa dối thể chế, khiến hội đồng quản trị tự cách ly khỏi sự thật vận hành khi gọi cắt giảm nhân sự và điểm nghẽn bằng mỹ từ.",
                                    "Nó làm phình to đáng kể chi phí biên tập, dịch thuật và in ấn các tập thông cáo báo chí hằng quý của doanh nghiệp.",
                                    "Nó đánh lừa người tiêu dùng phổ thông mua quá nhiều thiết bị gia dụng thông minh vượt xa nhu cầu sử dụng hằng ngày.",
                                    "Nó vô tình vi phạm trực tiếp luật bảo hộ quyền sở hữu trí tuệ và khẩu hiệu thương hiệu của các tập đoàn đối thủ cùng ngành.",
                                ],
                                "Nó dẫn tới sự tự lừa dối thể chế, khiến hội đồng quản trị tự cách ly khỏi sự thật vận hành khi gọi cắt giảm nhân sự và điểm nghẽn bằng mỹ từ.",
                                "Đoạn 3 chỉ rõ: 'institutional self-deception... boards insulate themselves from operational truth.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C2 U3.3] Đúng hay Sai: Cụm 'cathedral rhetoric to sell a working kettle' ở câu kết là lời khuyên các hãng gia dụng nên thuê kiến trúc sư nhà thờ để viết quảng cáo.",
                                False,
                                "Sai — đây là ẩn dụ tương phản thanh ghi (register contrast) châm biếm sự khoa trương quá lố: sản phẩm thực chất tốt thì không cần ngôn từ vĩ đại sáo rỗng.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u3-l4-understated-review-dialogue-listening",
                        "title": "Bài 3.4: Luyện nghe Phê bình Ngầm & Giọng Châm biếm Khô — Decoding British/Academic Understatement",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu buổi điểm sách và phê bình triển lãm bậc C2, giải mã chính xác thái độ đánh giá thật đằng sau những câu nói giảm kiểu Anh ('brave', 'ambitious in scale', 'leaves something to be desired').",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Giải mã từ điển ngầm của giới học thuật/ngoại giao Anh–Mỹ: khi 'a brave structural choice' = một quyết định liều lĩnh thất bại, và 'leaves something to be desired' = rất đáng thất vọng.",
                                "Phân biệt lời khen thực tâm có dẫn chứng cụ thể với lời khen nhạt chuyển nhịp sang phê bình.",
                            ],
                            "introduction": "Trong môi trường học thuật và hội đồng chuyên môn quốc tế (đặc biệt tại Anh và Khối Thịnh vượng chung), một giáo sư nói 'That is a remarkably courageous hypothesis, though the archival grounding leaves a little to be desired' thực chất vừa bác bỏ hoàn toàn luận văn của bạn! Hãy rèn đôi tai C2 để không bao giờ đọc sai tín hiệu này.",
                            "listening": _c2_listening(
                                scenario="Chương trình phát thanh phê bình học thuật & văn hóa, nơi hai nhà bình luận (Clara và Julian) đánh giá cuốn sách lịch sử kinh tế mới xuất bản của một cựu bộ trưởng.",
                                transcript=(
                                    "Clara: Julian, the former minister's six-hundred-page memoir on the currency crisis has been billed by his publisher as 'an unflinching masterclass in statecraft.' Did you come away equally dazzled?\n"
                                    "Julian: The binding is exceptionally sturdy, Clara, and at six hundred pages it will prop open even the heaviest study door. As historiography, however, its relationship with archival reality is, to put it charitably, selective.\n"
                                    "Clara: Selective in what sense? He does devote three chapters to the emergency weekend negotiations.\n"
                                    "Julian: He does indeed—and attempting to narrate a sovereign debt bailout without once mentioning one's own deregulation bill eighteen months prior is certainly a brave structural choice. Whenever contemporary treasury minutes contradict his recollection, the prose retreats into soaring homilies about 'market storms,' as though balance-sheet leverage were a meteorological accident. The chapters on back-channel diplomacy are not entirely devoid of anecdotal color, I'll grant him that, yet rigor on causal accountability leaves a great deal to be desired.\n"
                                    "Clara: Hardly the definitive post-mortem, then.\n"
                                    "Julian: Let us say future historians will treasure it less as an objective chronicle than as an unwitting case study in political self-exoneration."
                                ),
                                transcript_vi=(
                                    "Clara: Julian này, cuốn hồi ký dày sáu trăm trang của vị cựu bộ trưởng về cuộc khủng hoảng tiền tệ được nhà xuất bản quảng bá là 'một kiệt tác bậc thầy không né tránh về nghệ thuật trị quốc'. Đọc xong ông có choáng ngợp như vậy không?\n"
                                    "Julian: Gáy sách đóng cực kỳ chắc chắn đấy Clara, và với độ dày sáu trăm trang thì nó đủ sức chèn giữ ngay cả cánh cửa phòng làm việc nặng nhất. Tuy nhiên, xét như một công trình sử học, mối quan hệ giữa cuốn sách với thực tế lưu trữ, nói một cách nhân từ hết mức, là khá có chọn lọc.\n"
                                    "Clara: Có chọn lọc theo nghĩa nào? Ông ấy quả có dành hẳn ba chương cho các cuộc đàm phán khẩn cấp dịp cuối tuần đó mà.\n"
                                    "Julian: Quả đúng vậy—và việc cố gắng kể lại một vụ giải cứu nợ công mà không một lần nhắc tới chính dự luật nới lỏng quy định do mình bảo trợ mười tám tháng trước đó chắc chắn là một 'lựa chọn bố cục dũng cảm'. Mỗi khi biên bản bộ tài chính đương thời mâu thuẫn với trí nhớ của ông ấy, văn xuôi lại rút lui vào những bài thuyết giáo bay bổng về 'những cơn bão thị trường', cứ như thể đòn bẩy bảng cân đối kế toán là một tai nạn thời tiết tự nhiên vậy. Các chương viết về ngoại giao hậu trường không phải hoàn toàn thiếu màu sắc giai thoại, tôi công nhận điểm đó, nhưng độ nghiêm cẩn về trách nhiệm nhân quả thì còn quá nhiều điều đáng bàn.\n"
                                    "Clara: Vậy khó mà gọi là bản tổng kết hậu kiểm chuẩn mực cuối cùng được nhỉ.\n"
                                    "Julian: Cứ cho là các sử gia tương lai sẽ trân quý cuốn sách không phải như một biên niên sử khách quan, mà như một ca nghiên cứu vô tình tự bộc lộ nghệ thuật tự rửa tội chính trị."
                                ),
                                key_expressions=[
                                    "The binding is exceptionally sturdy... prop open the heaviest door (đòn damning with faint praise hóm hỉnh mở đầu)",
                                    "a brave structural choice (châm biếm kiểu Anh: 'dũng cảm' = liều lĩnh lờ đi sự thật rành rành)",
                                    "leaves a great deal to be desired (uyển ngữ phê bình = rất yếu kém, thiếu sót nghiêm trọng)",
                                    "treasure it less as [A] than as an unwitting case study in [B] (cấu trúc lật nghĩa châm biếm kết bài đỉnh cao bậc C2)",
                                ],
                                listening_strategy="Đừng tin một chữ khen bề mặt nào của Julian trước khi xét ngữ cảnh: 'sturdy binding' = chỉ dùng chặn cửa; 'brave choice' = lờ đi trách nhiệm bản thân; 'treasure it' = có giá trị như bằng chứng tự bào chữa vô thức ('unwitting self-exoneration')!",
                            ),
                            "guided_practice": {
                                "title": "Giải phẫu 4 lớp châm biếm & ẩn dụ né trách nhiệm trong bài nghe",
                                "steps": [
                                    "Vì sao Julian mỉa mai cách vị cựu bộ trưởng gọi cuộc khủng hoảng là 'market storms' ('as though balance-sheet leverage were a meteorological accident')?",
                                    "Trong cả cuốn sách 600 trang, điểm duy nhất Julian công nhận một cách dè dặt bằng Litotes là gì?",
                                ],
                                "worked_example": "Weather metaphor ('market storms') naturalizes human policy failure -> Julian concedes minor 'anecdotal color' while devastating its historical integrity.",
                            },
                            "independent_practice": {
                                "title": "Luyện nói điểm sách/báo cáo sắc sảo với ngữ điệu điềm tĩnh (75 giây)",
                                "task": "Thu âm đoạn nhận xét 75 giây về một báo cáo thường niên chỉ toàn tô hồng thành tích và đổ lỗi cho 'bối cảnh vĩ mô', sử dụng 'to put it charitably', 'not entirely devoid of', và 'leaves a great deal to be desired'.",
                                "self_check": [
                                    "Ngữ điệu điềm đạm, hơi chùng nhịp trước cụm 'to put it charitably, selective' để làm bật chất dry wit.",
                                    "Không dùng từ mắng mỏ trực diện ('stupid / liar').",
                                ],
                            },
                            "summary": [
                                "Nghe hiểu bậc C2 bắt trọn tầng nghĩa đảo ngược của dry wit, khen nhạt ('sturdy binding'), tính từ ngoại giao ('brave / selective') và Litotes ('not entirely devoid of...').",
                            ],
                            "knowledge_connection": {
                                "previous": "Luyện tai nhận diện trực tiếp các cơ chế châm biếm và nói giảm đã đọc ở Bài 3.3.",
                                "next": "Viết Bài Điểm sách / Phê bình Diễn ngôn Sắc thái C2 ở Bài 3.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U3.4] Khi Julian gọi việc vị cựu bộ trưởng không hề nhắc tới dự luật nới lỏng quy định của chính mình là 'a brave structural choice', hàm ý thực sự của ông là gì?",
                                [
                                    "Châm biếm sự né tránh trắng trợn trách nhiệm cá nhân đối với nguyên nhân châm ngòi khủng hoảng.",
                                    "Ca ngợi lòng dũng cảm đổi mới phong cách viết hồi ký lịch sử.",
                                    "Đồng tình rằng dự luật mười tám tháng trước hoàn toàn không liên quan đến nợ công.",
                                    "Khuyên các sử gia trẻ nên học theo cách rút gọn bố cục sáu trăm trang này.",
                                ],
                                "Châm biếm sự né tránh trắng trợn trách nhiệm cá nhân đối với nguyên nhân châm ngòi khủng hoảng.",
                                "Trong lối nói giảm châm biếm học thuật Anh ('ironic understatement'), gọi việc lờ đi dự luật do chính mình bảo trợ là 'a brave choice' là lời mỉa mai sắc lạnh về sự trốn tránh trách nhiệm.",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C2 U3.4] Julian phê bình ẩn dụ 'market storms' (những cơn bão thị trường) trong cuốn hồi ký vì lý do gì?",
                                [
                                    "Vì ẩn dụ thời tiết biến sai lầm chính sách đòn bẩy tài chính do con người gây ra thành một tai nạn thiên nhiên không ai có lỗi.",
                                    "Vì cuốn hồi ký thiếu hoàn toàn các biểu đồ khí tượng học so sánh lượng mưa và thiệt hại thiên tai trong giai đoạn khủng hoảng.",
                                    "Vì vị cựu bộ trưởng bị phát hiện đã sao chép nguyên văn cụm ẩn dụ này từ báo cáo thường niên của bộ tài chính mà không trích nguồn.",
                                    "Vì phép ẩn dụ hai từ đó quá ngắn gọn, khô khan và thiếu sức biểu cảm văn chương so với tiêu chuẩn hồi ký chính trị cao cấp.",
                                ],
                                "Vì ẩn dụ thời tiết biến sai lầm chính sách đòn bẩy tài chính do con người gây ra thành một tai nạn thiên nhiên không ai có lỗi.",
                                "Julian chỉ rõ: 'as though balance-sheet leverage were a meteorological accident' — ẩn dụ thiên nhiên dùng để rũ bỏ trách nhiệm nhân quả.",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C2 U3.4] Đúng hay Sai: Ở câu kết, Julian khẳng định các sử gia tương lai sẽ trân trọng cuốn sách như một biên niên sử khách quan chuẩn mực về cuộc khủng hoảng.",
                                False,
                                "Sai — ông kết luận mỉa mai rằng họ sẽ xem nó không phải như biên niên sử khách quan ('less as an objective chronicle') mà như một ca nghiên cứu vô tình tự phơi bày lối tự rửa tội chính trị ('an unwitting case study in political self-exoneration').",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u3-l5-critical-review-subtext-production",
                        "title": "Bài 3.5: Thực hành Viết & Nói C2 — Bài Điểm sách / Phê bình Văn bản Tinh tế (Nuanced Critical Review)",
                        "skill_focus": "writing",
                        "objective": "Viết Bài Phê bình Chuyên khảo / Báo cáo Công chúng (240–280 từ) và trình bày miệng 2 phút vận dụng điêu luyện Litotes, Calibrated Understatement và phân tích ẩn ý mà vẫn giữ chuẩn mực trí thức đĩnh đạc.",
                        "estimated_minutes": 30,
                        "content": {
                            "learning_objectives": [
                                "Điều tiết giọng văn phê bình bậc C2: kết hợp sự công nhận công bằng những điểm sáng giới hạn ('not entirely devoid of...') với nhát cắt phân tích chính xác vào lớp vỏ mỹ từ ('glossy veneer', 'less than rigorous').",
                                "Biết tiết chế châm biếm đúng mực: sắc sảo, lịch lãm, dựa trên chứng cứ văn bản chứ không sa vào công kích rẻ tiền.",
                            ],
                            "introduction": "Viết phê bình ở mức C2 là nghệ thuật cầm dao mổ phẫu thuật thay vì cầm búa tạ: khi bạn công nhận điểm mạnh nhỏ của tác phẩm một cách hào hiệp trước khi chỉ ra lỗ hổng nền tảng bằng một câu Litotes tiết chế, lập luận của bạn trở nên không thể chối cãi.",
                            "grammar": [
                                {
                                    "title": "Cân bằng Nhịp Điệu Phê bình Bậc C2 (Measured Concession -> Litotes Pivot -> Structural Verdict)",
                                    "formula": "1. Measured Credit: As an introductory survey, [Work] is not without [limited virtue]... -> 2. Understated Pivot: Its causal architecture, however, proves—to put it charitably—less than [rigorous/convincing]... -> 3. Precision Verdict: Stripped of its [veneer], the thesis mistakes [A] for [B].",
                                    "usage": "Chuẩn mực của các bài Book Review trên *Times Literary Supplement*, *Nature*, và *Foreign Affairs*.",
                                    "examples": [
                                        "As a chronicle of boardroom personalities, the volume is not without narrative verve; as an explanation of systemic risk, it leaves a great deal to be desired.",
                                    ],
                                    "common_mistakes": [
                                        "Lạm dụng mỉa mai ở tất cả mọi câu khiến bài viết mất tính nghiêm túc học thuật (chỉ cần 2–3 điểm nhấn understatement đắt giá trên nền phân tích chứng cứ sắc bén!).",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Nhận xét miệng 2 phút đánh giá một Bản Báo cáo Bền vững Doanh nghiệp (Corporate ESG Report)",
                                "scenario": "Trong buổi tọa đàm đầu tư có trách nhiệm, bạn được mời nhận xét một báo cáo ESG dày 120 trang in ảnh rừng nhiệt đới tuyệt đẹp nhưng lại bỏ qua toàn bộ phát thải chuỗi cung ứng tầng 3 (Scope 3 emissions).",
                                "sample_dialogue": [
                                    "Moderator: What did our audit panel make of the conglomerate's flagship sustainability report?",
                                    "You: Visually, at least, the production values are impeccable, and the chapters detailing cafeteria composting are not altogether devoid of charm. As an accounting of climate exposure, however, the document is—to put it charitably—selective. Omitting Scope-Three supplier emissions, which represent eighty-five percent of a retailer's carbon footprint, is a brave methodological choice, yet hardly a reassuring one for institutional investors. Stripped of its photographic veneer, the report's baseline targets prove less than transparent, leaving independent verification a great deal to be desired.",
                                ],
                                "useful_phrases": [
                                    "As an accounting of [X], however, the document is—to put it charitably—selective.",
                                    "The chapters on [minor detail] are not altogether devoid of [merit], yet...",
                                    "Stripped of its [adj] veneer, the baseline proves less than [rigorous/transparent].",
                                ],
                                "pronunciation_focus": "Hạ nhẹ cao độ và chêm khoảng nghỉ 0.4 giây ở hai bên cụm chêm '—to put it charitably—' để người nghe cảm nhận trọn vẹn sắc thái đánh giá tinh tế.",
                            },
                            "writing": {
                                "prompt": "Viết một Bài Phê bình Chuyên khảo hoặc Báo cáo Công bố (Critical Review Essay, 240–280 từ) đánh giá một cuốn sách phi hư cấu, báo cáo ngành hoặc chiến dịch chính sách có khoảng cách lớn giữa tham vọng quảng bá và chất lượng lập luận thực chất.",
                                "word_count_target": "240–280 từ",
                                "instructions": "Giữ giọng văn trí thức điềm tĩnh, lịch lãm (0 dấu chấm than, 0 từ công kích thô tục). Bắt buộc sử dụng chuẩn xác: (1) ít nhất 2 cấu trúc Litotes / Understatement ('not without / not devoid of', 'hardly...', 'less than + positive adj'), (2) cụm ', to put it charitably,' hoặc 'purported', và (3) tối thiểu 3 từ vựng Unit 3 (veneer, pedestrian, unmitigated, devoid of, damn with faint praise).",
                                "sample_answer": (
                                    "Billed by its sponsors as a 'paradigm-shifting blueprint for twenty-first-century schooling,' the foundation's latest monograph arrives wrapped in formidable technocratic confidence. "
                                    "As a compendium of classroom anecdotes from twelve pilot academies, the volume is not entirely devoid of human warmth; several teacher interviews capture the daily friction of hybrid instruction with welcome candor.\n\n"
                                    "Once the prose turns from storytelling to causal prescription, however, its empirical grounding proves—to put it charitably—less than robust. "
                                    "Beneath a glossy veneer of neuroscience terminology, the authors advance a remarkably pedestrian thesis: namely, that replacing subject-specialist teachers with self-paced tablet playlists raises standardized test scores at half the municipal cost. "
                                    "That the purported efficiency gains come exclusively from a nine-week trial of high-achieving magnet students—with struggling readers quietly excluded from the denominator—is treated in a single footnote. "
                                    "Even sympathetic reviewers would struggle to call such sampling 'an unmitigated triumph of transparency.'\n\n"
                                    "What ultimately renders the blueprint untenable is its conflation of engagement clicks with conceptual understanding. "
                                    "To praise the software's colorful badges while ignoring stagnant long-form writing scores is to damn the reform with faint praise indeed. "
                                    "Education ministers seeking durable literacy gains will find richer guidance in conventional longitudinal pedagogy than in silicon slogans. To be fair, the report is not altogether devoid of welcome admissions: its methodological appendix quietly concedes that high-turnover classrooms derived scarcely any measurable benefit from automated dashboards. Yet burying that decisive caveat beneath forty pages of celebratory graphics proves, to put it charitably, less than candid. Serious school reform demands transparent accounting of institutional constraints rather than curated pilot highlights."
                                ),
                                "rubric": [
                                    "Điểm mạnh về Kiểm soát Giọng điệu & Hàm ý C2: Giữ phong thái điểm đạm của một tờ điểm sách học thuật hàng đầu—ghi nhận công bằng điểm sáng nhỏ ('not entirely devoid of human warmth') trước khi bóc trần lỗi loại trừ mẫu ở chú thích cuối trang; cần cải thiện nếu sa vào mỉa mai lố hoặc chửi bới cảm tính.",
                                    "Điểm mạnh về Kỹ thuật Litotes & Distancing: Phối hợp tự nhiên 'not entirely devoid of', '—to put it charitably—less than robust', 'purported efficiency gains', 'unmitigated triumph', 'damn... with faint praise'; cần cải thiện nếu dùng 'less than' với tính từ tiêu cực hoặc sai vị trí 'devoid of'.",
                                    "Điểm mạnh về Sắc thái Từ vựng: Dùng đắt giá 'glossy veneer of neuroscience terminology', 'remarkably pedestrian thesis', 'renders the blueprint untenable'.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Mổ xẻ sự cân bằng giữa 'Bằng chứng Cứng' và 'Giọng văn Tiết chế'",
                                "steps": [
                                    "Vì sao câu châm biếm ở đoạn 2 của bài mẫu lại thuyết phục đến vậy? (Gợi ý: vì nó đi kèm bằng chứng phương pháp luận cụ thể — 'struggling readers quietly excluded from the denominator in a single footnote'!).",
                                    "Đối chiếu câu mở đoạn 1 ('not entirely devoid of human warmth') với câu mở đoạn 2 ('less than robust') để thấy bước chuyển trục mượt mà.",
                                ],
                                "worked_example": "Irony without evidence sounds petty; understated irony anchored in a concrete methodological flaw ('excluded from the denominator') is devastatingly authoritative.",
                            },
                            "independent_practice": {
                                "title": "Viết Critical Review Essay 240–280 từ",
                                "task": "Chọn một báo cáo xu hướng, chiến dịch thương hiệu hoặc cuốn sách chuyên ngành bạn từng đọc, viết bài phê bình 240–280 từ theo đúng chuẩn mực tiết chế C2 và tự đánh giá qua rubric.",
                                "self_check": [
                                    "Mọi nhận xét nói giảm ('less than...', 'hardly...') đều được neo vào một bằng chứng cụ thể.",
                                    "0 dấu chấm than, 0 lỗi tautology.",
                                ],
                            },
                            "summary": [
                                "Hoàn thành Unit 3 C2: làm chủ nghệ thuật đọc và viết hàm ý, nói giảm Litotes và phê bình tiết chế—một trong những đỉnh cao phong cách rõ nét nhất của trình độ C2.",
                            ],
                            "knowledge_connection": {
                                "previous": "Đưa sự tinh chuẩn từ vựng – cú pháp của Chương 1 vào nghệ thuật điều khiển giọng điệu (tone & subtext).",
                                "next": "Làm Unit 3 Assessment rồi bước sang Unit 4: Mệnh đề Phân từ Tuyệt đối (Nominative Absolutes) & Tổng hợp Biện chứng Ba Hệ quy chiếu.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U3.5] Chọn câu phê bình đạt chuẩn Litotes và vị trí tính từ 'devoid of' bậc C2:",
                                [
                                    "While not altogether devoid of narrative charm, the memoir offers a less than candid account of the regulatory collapse.",
                                    "While not altogether a devoid memoir of charm, it offers a less than terrible account of the collapse.",
                                    "The memoir was unmitigatedly devoid from charm, to put it charitably honest.",
                                    "Hardly devoid without charm, the purported collapse was pedestrianly walking.",
                                ],
                                "While not altogether devoid of narrative charm, the memoir offers a less than candid account of the regulatory collapse.",
                                "'not altogether devoid of + Noun' đứng đúng vị trí vị ngữ/rút gọn và 'less than + positive adjective (candid)' tạo sắc thái phê bình chuẩn xác.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C2 U3.5] Điền danh từ C2 (lớp vỏ hào nhoáng mỏng bên ngoài che đậy thực chất kém bên trong): 'Beneath a thin ___ of participatory consultation, key zoning decisions had already been locked in.'",
                                ["veneer"],
                                "'a thin/glossy veneer of [X]' = lớp vỏ bề ngoài mỏng tang che đậy thực chất khác.",
                                hint="Danh từ 6 chữ cái bắt đầu bằng 'ven...'",
                            ),
                            _order(
                                "[C2 U3.5] Sắp xếp các cụm thành câu nhận xét nói giảm tiết chế chuẩn C2:",
                                ["The agency's", "cost projections", "proved,", "to put it charitably,", "less than", "rigorous."],
                                "Cụm chêm ', to put it charitably,' kết hợp 'less than rigorous' tạo lời phê bình sắc lạnh mà lịch thiệp.",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C2 Unit 3 Assessment] Trong thư nhận xét học thuật bậc C2, câu 'Dr. Finch's dataset is not inconsiderable, though his causal inferences remain hardly unimpeachable' có nghĩa chính xác là gì?",
                        [
                            "Bộ dữ liệu của Tiến sĩ Finch có quy mô khá đáng kể, nhưng các suy luận nhân quả của ông vẫn còn nhiều điểm có thể bị chất vấn/bắt lỗi.",
                            "Bộ dữ liệu của Tiến sĩ Finch quá nhỏ bé, nhưng suy luận nhân quả của ông hoàn toàn không thể chê trách.",
                            "Tiến sĩ Finch thực chất không thu thập bất kỳ bộ dữ liệu thực địa nào và đang đối mặt với quy trình kỷ luật học thuật từ hội đồng.",
                            "Cả quy mô bộ dữ liệu khảo sát lẫn toàn bộ các suy luận nhân quả trong công trình của Tiến sĩ Finch đều đạt mức hoàn hảo tuyệt đối không thể phản bác.",
                        ],
                        "Bộ dữ liệu của Tiến sĩ Finch có quy mô khá đáng kể, nhưng các suy luận nhân quả của ông vẫn còn nhiều điểm có thể bị chất vấn/bắt lỗi.",
                        "Hai phép Litotes đối lập: 'not inconsiderable' (= khá lớn/đáng kể) vs. 'hardly unimpeachable' (= khó mà gọi là không có tì vết -> tức là có lỗ hổng đáng chất vấn!).",
                    ),
                    _fill(
                        "[C2 Unit 3 Assessment] Điền tính từ nghĩa bóng C2 (10 chữ cái, nghĩa đen là 'người đi bộ', nghĩa bóng phê bình là 'tầm thường, nhạt nhẽo thiếu sáng tạo'): 'Critics lamented that a groundbreaking archival discovery had been buried in ___ prose.'",
                        ["pedestrian"],
                        "'pedestrian prose/analysis' = lối viết/phân tích tầm thường, đều đều thiếu chiều sâu sáng tạo.",
                        hint="Tính từ 10 chữ cái bắt đầu bằng 'pedest...'",
                    ),
                    _tf(
                        "[C2 Unit 3 Assessment] Đúng hay Sai: Cấu trúc 'less than + tính từ' dùng để phê bình tinh tế ở trình độ C2 phải đi kèm một tính từ mang nghĩa TÍCH CỰC (như 'less than candid', 'less than stellar', 'less than forthcoming').",
                        True,
                        "Đúng — phép nói giảm 'less than + positive adjective' hạ bệ phẩm chất tích cực đó một cách sắc lạnh (= không trung thực / rất kém ấn tượng).",
                    ),
                    _order(
                        "[C2 Unit 3 Assessment] Sắp xếp các cụm thành câu định nghĩa thành ngữ phê bình C2:",
                        ["Praising only", "a report's font size", "damns", "its substance", "with faint praise."],
                        "Thành ngữ 'damn [something] with faint praise' = chê ngầm toàn bộ giá trị cốt lõi bằng cách chỉ khen một chi tiết nhỏ nhặt.",
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 4: NOMINATIVE ABSOLUTE CONSTRUCTIONS & DIALECTICAL TRI-SOURCE SYNTHESIS
            # -----------------------------------------------------------------
            {
                "title": "Unit 4: Nominative Absolute Constructions & Dialectical Tri-Source Synthesis",
                "description": "Cấu trúc Phân từ Tuyệt đối không cần 'With' (Nominative Absolutes) và phương pháp Tổng hợp Biện chứng vượt gộp từ ba trường phái lý thuyết xung đột.",
                "lessons": [
                    {
                        "slug": "en-c2-u4-l1-dialectical-synthesis-vocab",
                        "title": "Bài 4.1: Từ vựng Tổng hợp Biện chứng & Chuyển dịch Mô hình (tenet, orthodoxy, antithesis, subsume, myopia, incommensurable)",
                        "skill_focus": "vocabulary",
                        "objective": "Vận dụng chính xác 6 mục từ học thuật – triết học bậc C2 (tenet, orthodoxy, antithesis, subsume, myopia, incommensurable) khi phân tích xung đột giữa các trường phái tư tưởng.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Nắm vững nghĩa và sắc thái học thuật C2 của: central tenet, prevailing orthodoxy, stark antithesis, subsume (under/into), institutional myopia, incommensurable.",
                                "Phân biệt 'incommensurable' (không có cùng đơn vị/hệ quy chiếu chung để đo đếm trực tiếp với nhau — triết học khoa học!) với 'disproportionate' (mất cân đối tỷ lệ).",
                            ],
                            "introduction": "Ở C1 (Unit 9), bạn đã giải hòa hai nghiên cứu thực nghiệm bằng một biến số điều tiết. Ở C2, bạn đối diện với bài toán trí tuệ cao hơn: khi ba trường phái (ví dụ: kinh tế học thị trường tự do, nhà nước quy hoạch tập trung và tự quản cộng đồng) xuất phát từ những giá trị không cùng thước đo ('incommensurable values'), làm sao tổng hợp vượt gộp ('subsume') mà không san phẳng chiều sâu của chúng?",
                            "vocabulary": [
                                {
                                    "word": "tenet",
                                    "reading": "/ˈten.ɪt/",
                                    "pos": "noun",
                                    "meaning": "nguyên lý tín điều cốt lõi làm nền móng cho một học thuyết hoặc trường phái",
                                    "example": "A foundational tenet of classical jurisprudence is that no party may judge its own cause.",
                                    "example_vi": "Một nguyên lý nền tảng của luật học cổ điển là không bên nào được phép tự xét xử vụ việc của chính mình.",
                                    "collocations": ["central/foundational tenet of", "challenge core tenets"],
                                    "context": "Chú ý chính tả đối xứng 't-e-n-e-t' — đừng nhầm với 'tenant' (/ˈten.ənt/ — người thuê nhà!).",
                                    "common_mistake": "Viết nhầm 'core tenants of democracy' (những người thuê nhà của nền dân chủ!) -> ✓ phải là 'core tenets'!",
                                    "confusable_with": "tenant (người thuê nhà / thuê mặt bằng)",
                                },
                                {
                                    "word": "orthodoxy",
                                    "reading": "/ˈɔːr.θə.dɑːk.si/",
                                    "pos": "noun",
                                    "meaning": "học thuyết/quan điểm chính thống đang thống trị và ít bị chất vấn trong một giai đoạn",
                                    "example": "Empirical anomalies eventually overturned three decades of monetary orthodoxy.",
                                    "example_vi": "Những dị thường thực nghiệm rốt cuộc đã lật đổ ba thập kỷ học thuyết tiền tệ chính thống.",
                                    "collocations": ["prevailing/entrenched orthodoxy", "challenge conventional orthodoxy"],
                                    "context": "Khi gọi một lý thuyết là 'prevailing orthodoxy', học giả C2 ngầm báo hiệu nó đã trở nên cứng nhắc và sắp được đặt lên bàn mổ phản biện.",
                                    "common_mistake": "Chỉ hiểu hẹp trong tôn giáo; trong tiếng Anh học thuật C2, 'economic/medical/pedagogical orthodoxy' cực kỳ phổ biến.",
                                },
                                {
                                    "word": "antithesis",
                                    "reading": "/ænˈtɪθ.ə.sɪs/",
                                    "pos": "noun (plural: antitheses /ænˈtɪθ.ə.siːz/)",
                                    "meaning": "sự đối cực hoàn toàn; hoặc phản đề trong bộ ba biện chứng (thesis – antithesis – synthesis)",
                                    "example": "Opaque algorithmic black boxes represent the very antithesis of accountable public administration.",
                                    "example_vi": "Những hộp đen thuật toán mù mờ đại diện cho sự đối cực hoàn toàn của nền hành chính công có trách nhiệm giải trình.",
                                    "collocations": ["the very/exact antithesis of", "dialectical antithesis"],
                                    "context": "Số nhiều đổi '-is' thành '-es': 'antitheses' (giống 'hypothesis -> hypotheses', 'synthesis -> syntheses').",
                                    "common_mistake": "Dùng giới từ 'antithesis to' khi chỉ bản chất đối cực -> chuẩn nhất là 'the very antithesis OF [X]'.",
                                },
                                {
                                    "word": "subsume",
                                    "reading": "/səbˈsuːm/",
                                    "pos": "verb",
                                    "meaning": "bao hàm, thu nạp (một trường hợp riêng hoặc lý thuyết hẹp) vào trong một khung lý thuyết/phạm trù tổng quát hơn",
                                    "example": "Einstein's general relativity did not simply discard Newtonian mechanics; it subsumed Newton's laws as a low-velocity limiting case.",
                                    "example_vi": "Thuyết tương đối rộng của Einstein không đơn giản vứt bỏ cơ học Newton; nó thu nạp các định luật Newton như một trường hợp giới hạn ở vận tốc thấp.",
                                    "collocations": ["subsume A under/into B", "be subsumed within"],
                                    "context": "Động từ đỉnh cao của tư duy tổng hợp biện chứng C2: vượt lên bằng cách bao chứa hợp lý phần đúng của mô hình cũ!",
                                    "common_mistake": "Nhầm 'subsume' (bao hàm vào khung lớn hơn) với 'consume' hoặc 'assume'.",
                                },
                                {
                                    "word": "myopia",
                                    "reading": "/maɪˈoʊ.pi.ə/",
                                    "pos": "noun (uncountable)",
                                    "meaning": "tầm nhìn hạn hẹp, thiển cận ngắn hạn (nghĩa bóng từ bệnh cận thị)",
                                    "example": "Quarterly earnings pressure fosters strategic myopia, starving basic research of patient capital.",
                                    "example_vi": "Áp lực lợi nhuận hằng quý nuôi dưỡng sự thiển cận chiến lược, làm cạn kiệt nguồn vốn kiên nhẫn dành cho nghiên cứu cơ bản.",
                                    "collocations": ["strategic/institutional myopia", "short-term myopia", "myopic (adj)"],
                                    "context": "Tính từ là 'myopic' (/maɪˈɑː.pɪk/) — nâng cấp học thuật sắc bén của 'short-sighted'.",
                                    "common_mistake": "Thêm mạo từ 'a myopia' -> không đếm được: 'strategic myopia' hoặc 'a myopic policy'.",
                                },
                                {
                                    "word": "incommensurable",
                                    "reading": "/ˌɪn.kəˈmen.sɚ.ə.bəl/",
                                    "pos": "adjective",
                                    "meaning": "không cùng hệ quy chiếu hay thước đo chung để có thể quy đổi trực tiếp ra một con số duy nhất",
                                    "example": "Sacred indigenous heritage sites and hydroelectric megawatts represent incommensurable forms of value.",
                                    "example_vi": "Các di sản thiêng liêng của cộng đồng bản địa và số megawatt thủy điện đại diện cho những dạng giá trị không thể quy đổi chung trên một thước đo tiền tệ.",
                                    "collocations": ["incommensurable values/paradigms", "mutually incommensurable"],
                                    "context": "Thuật ngữ triết học đạo đức & khoa học (Thomas Kuhn, Isaiah Berlin) đánh dấu đẳng cấp tư duy C2 thực thụ.",
                                    "common_mistake": "Nhầm 'incommensurable' (không cùng bản chất thước đo để so sánh) với 'disproportionate' (cùng thước đo nhưng lệch tỷ lệ).",
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân biệt 'incommensurable' vs. 'disproportionate' và 'tenet' vs. 'tenant'",
                                "steps": [
                                    "Kiểm tra chính tả & nghĩa: 'Falsifiability remains a central ___ (tenet/tenant) of empirical science.' -> 'tenet'.",
                                    "Vì sao Einstein 'subsumed' chứ không chỉ 'refuted' cơ học cổ điển Newton? -> Vì ở tốc độ đời thường, công thức Newton vẫn cho kết quả cực kỳ chính xác như một trường hợp riêng nằm trong thuyết tương đối.",
                                ],
                                "worked_example": "Treating ecological survival and quarterly ad clicks as tradable metrics betrays a myopic failure to recognize incommensurable values.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn phân tích xung đột hệ giá trị 85–105 từ",
                                "task": "Viết 3–4 câu phân tích một cuộc tranh luận chính sách nơi phân tích chi phí – lợi ích thuần tiền tệ gặp giới hạn, sử dụng 'prevailing orthodoxy', 'incommensurable', 'strategic myopia', và 'subsume' (hoặc 'tenet').",
                                "self_check": [
                                    "Viết đúng 'tenet' (không phải 'tenant') và số nhiều 'antitheses' nếu dùng.",
                                    "Không dùng mạo từ 'a' trước 'myopia'.",
                                ],
                            },
                            "summary": [
                                "6 khái niệm trụ cột của tổng hợp biện chứng C2: tenet (khác tenant!), orthodoxy, antithesis (of), subsume (under/into), myopia / myopic, và incommensurable (khác disproportionate).",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng từ phê bình một văn bản đơn lẻ (Unit 3) sang đối thoại giữa các trường phái lý thuyết.",
                                "next": "Học cấu trúc Mệnh đề Phân từ Tuyệt đối không cần 'With' (Nominative Absolutes) để cô đọng bối cảnh lập luận ở Bài 4.2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U4.1] Chọn từ chính xác nhất về cả chính tả lẫn ngữ nghĩa triết học khoa học C2: 'Open peer scrutiny remains a foundational ___ of modern scientific inquiry.'",
                                ["tenet", "tenant", "veneer", "tautology"],
                                "tenet",
                                "'a foundational tenet of...' = một nguyên lý cốt lõi làm nền móng cho nghiên cứu khoa học (tránh lỗi chính tả rất phổ biến viết nhầm thành 'tenant' = người thuê nhà!).",
                                "vocabulary_practice",
                            ),
                            _mcq(
                                "[C2 U4.1] Tính từ 'incommensurable' trong câu 'Human dignity and algorithmic ad revenue are fundamentally incommensurable' diễn đạt ý gì?",
                                [
                                    "Hai phạm trù đó không có chung một thước đo định lượng để có thể đem quy đổi hay đánh đổi trực tiếp lấy nhau.",
                                    "Doanh thu từ quảng cáo thuật toán hiện nhỏ hơn một chút so với ngân sách đầu tư cho quyền riêng tư trong quý vừa qua.",
                                    "Hai phạm trù nhân phẩm và doanh thu quảng cáo thực chất hoàn toàn đồng nhất và có thể quy đổi ngang giá bằng một công thức toán học.",
                                    "Các thuật toán phân phối quảng cáo cá nhân hóa chưa hoàn tất thủ tục kiểm toán độc lập đúng thời hạn quy định hằng quý.",
                                ],
                                "Hai phạm trù đó không có chung một thước đo định lượng để có thể đem quy đổi hay đánh đổi trực tiếp lấy nhau.",
                                "'incommensurable' (triết học đạo đức & khoa học C2) = không tồn tại đơn vị đo lường chung để quy đổi ngang hàng.",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C2 U4.1] Điền động từ C2 (8 chữ cái, chia quá khứ đơn từ động từ gốc 7 chữ cái mang nghĩa 'thu nạp/bao hàm một mô hình hẹp hơn vào trong một khung lý thuyết tổng quát hơn'): 'The unified governance framework ___ three fragmented regional charters under a single appellate standard.'",
                                ["subsumed", "subsumes"],
                                "'subsume A under B' = bao hàm/thu nạp các quy chế rời vào trong một khung chuẩn tổng quát hơn.",
                                hint="Động từ bắt đầu bằng 'subsum...'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u4-l2-nominative-absolute-constructions",
                        "title": "Bài 4.2: Cấu trúc Phân từ Tuyệt đối Không Giới từ (Nominative Absolute Constructions)",
                        "skill_focus": "grammar",
                        "objective": "Sử dụng thành thạo cấu trúc Nominative Absolute ('The embargo having expired, ...', 'All other variables held constant, ...', 'Each faction clinging to its orthodoxy, ...') đúng thanh ghi học thuật – văn chương C2.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Xây dựng cấu trúc Nominative Absolute gồm [Danh từ chủ thể riêng + Phân từ V-ing / V3 / having V3 / Tính từ / Cụm giới từ] không cần từ nối 'With' hay 'Because'.",
                                "Phân biệt chuẩn xác Nominative Absolute (CÓ chủ ngữ riêng đứng trước phân từ -> hoàn toàn đúng ngữ pháp!) với Dangling Participle (KHÔNG có chủ ngữ riêng mà lại lệch chủ ngữ mệnh đề chính -> lỗi nặng!).",
                            ],
                            "introduction": "Ở C1 (Bài 3.2), bạn đã dùng 'With + Noun + Participle' khi hai vế khác chủ ngữ. Lên cấp độ C2, văn xuôi lịch sử, pháp lý và triết học tiến thêm một nấc tinh giản nữa: bỏ luôn cả giới từ 'With', tạo thành Nominative Absolute — một mệnh đề độc lập tuyệt đẹp có chủ ngữ riêng đi trực tiếp với phân từ ('The archival embargo having expired, historians finally examined the cabinet minutes').",
                            "grammar": [
                                {
                                    "title": "1. Nominative Absolute Constructions (Active, Passive & Perfect Absolutes)",
                                    "formula": "[Noun Phrase 1] + [V-ing / V3 / having + V3 / having been + V3 / Adj / Prep Phrase] , [Subject 2 + Main Finite Verb]",
                                    "usage": "Diễn đạt nguyên nhân nền tảng, trình tự hoàn tất của bối cảnh, hoặc chi tiết miêu tả song hành với độ cô đọng trang trọng bậc C2. Cực kỳ phổ biến trong các cụm chuẩn mực khoa học – pháp lý: 'All other variables held constant (ceteris paribus), ...', 'Weather/Funding permitting, ...', 'The quorum having been established, ...', 'That caveat noted, ...'.",
                                    "examples": [
                                        "The fifty-year archival embargo having finally expired, historians reconstructed the cabinet's secret deliberations.",
                                        "All confounding demographic variables held constant, childhood lead reduction still accounted for a marked drop in truancy.",
                                        "Two rounds of mediation having collapsed, the dispute moved to binding international arbitration.",
                                        "Its fiscal buffers depleted by protracted subsidies, the municipality turned to compact transit reform.",
                                    ],
                                    "common_mistakes": [
                                        "Chèn động từ chia thì vào cụm tuyệt đối: Sai 'The embargo had expired, historians reconstructed...' (lỗi comma splice nối hai câu độc lập bằng dấu phẩy!) -> ✓ Phải dùng phân từ 'having expired'!",
                                        "Nhầm với Dangling Participle: 'Having expired, historians reconstructed...' là SAI (vì thiếu chủ ngữ 'The embargo'); thêm chủ ngữ riêng 'The embargo having expired,' biến câu thành Nominative Absolute chuẩn C2 100%!",
                                    ],
                                },
                                {
                                    "title": "2. Kiểm soát Thanh ghi & Mật độ (Register & Density Control at C2)",
                                    "formula": "Formal Prose / Historiography / Academic Synthesis: YES (1–2 per essay)  |  Casual Email / Rapid Chat: NO (sounds overly literary)",
                                    "usage": "Sự tinh thông C2 nằm ở chỗ biết cấu trúc này thuộc về văn viết trang trọng, diễn văn học thuật và phân tích chuyên sâu. Các cụm cố định ngắn như 'That said,', 'All things considered,', 'Other things being equal,', 'Time permitting,' thì dùng tự nhiên ở cả văn nói lẫn văn viết.",
                                    "examples": [
                                        "That caveat duly noted, the convergence across three independent datasets remains striking.",
                                    ],
                                    "common_mistakes": [
                                        "Ghép 3 cụm Nominative Absolute liên tiếp trong một câu gây ngạt thở nhịp đọc.",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Chuyển đổi mệnh đề trạng ngữ dài sang Nominative Absolute súc tích",
                                "steps": [
                                    "Chuyển câu: 'After the ceasefire protocol had been ratified by both parliaments, cross-border rail freight resumed.' -> 'The ceasefire protocol having been ratified by both parliaments, cross-border rail freight resumed.'",
                                    "Giải thích vì sao câu 'The sensor array calibrated, trials began.' ĐÚNG ngữ pháp C2 trong khi 'Calibrated, trials began.' lại SAI! -> Vì câu 1 có chủ ngữ riêng 'The sensor array' đứng trực tiếp trước 'calibrated' (Nominative Absolute), còn câu 2 để 'Calibrated' treo lơ lửng gắn nhầm vào 'trials'.",
                                ],
                                "worked_example": "Its core tenets rendered untenable by new telemetry, the prevailing orthodoxy yielded to a hybrid model.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu phân tích học thuật dùng 3 dạng Nominative Absolute",
                                "task": "Viết 3 câu: (1) dùng '[Noun] + having (been) V3, ...' (trình tự hoàn tất), (2) dùng 'All other variables held constant, ...' hoặc 'That caveat noted, ...', (3) dùng 'Its [noun] + V3 by..., [Main Subject] + V...'.",
                                "self_check": [
                                    "Đảm bảo trong cụm tuyệt đối KHÔNG có động từ chia thì (was/were/had + V3 riêng lẻ không có -ing) để tránh lỗi comma splice.",
                                    "Chủ ngữ của cụm tuyệt đối khác với chủ ngữ mệnh đề chính và rõ nghĩa.",
                                ],
                            },
                            "summary": [
                                "Nominative Absolute ('[Subject 1] + [Participle], [Subject 2] + [Finite Verb]') là công cụ nén bối cảnh – nguyên nhân tinh tế bậc C2 không cần liên từ hay giới từ 'With'.",
                                "Luôn phân biệt rạch ròi giữa Nominative Absolute (có chủ ngữ riêng, không động từ chia thì) với lỗi Comma Splice và lỗi Dangling Participle.",
                            ],
                            "knowledge_connection": {
                                "previous": "Hoàn tất chuỗi tiến hóa mệnh đề phân từ xuyên suốt 3 cấp độ: B2 (Participle cơ bản) -> C1 (Having been V3 & With-absolutes) -> C2 (Nominative Absolutes không giới từ).",
                                "next": "Đọc hiểu bài tiểu luận tổng hợp biện chứng 3 trường phái quản trị tài nguyên chung (Elinor Ostrom & The Commons) ở Bài 4.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U4.2] Chọn câu sử dụng cấu trúc Nominative Absolute ĐÚNG chuẩn ngữ pháp C2 (không mắc lỗi comma splice hay phân từ treo):",
                                [
                                    "The fifty-year secrecy statute having expired, legal historians finally inspected the unredacted tribunal notes.",
                                    "The fifty-year secrecy statute had expired, legal historians finally inspected the unredacted tribunal notes.",
                                    "Having expired after fifty years, legal historians finally inspected the unredacted tribunal notes.",
                                    "The fifty-year secrecy statute was expired, so that legal historians inspecting the notes.",
                                ],
                                "The fifty-year secrecy statute having expired, legal historians finally inspected the unredacted tribunal notes.",
                                "Câu A dùng chuẩn Perfect Nominative Absolute ('The... statute having expired,') với chủ ngữ riêng và phân từ 'having expired'; câu B mắc lỗi comma splice ('had expired,'), câu C mắc lỗi dangling participle.",
                                "grammar_practice",
                            ),
                            _mcq(
                                "[C2 U4.2] Cụm tuyệt đối chuẩn mực nào tương đương chính xác với nguyên lý khoa học 'ceteris paribus' (giữ nguyên không đổi tất cả các biến số khác)?",
                                [
                                    "All other variables held constant,",
                                    "All other variables held constantly,",
                                    "All other variables hold constant,",
                                    "Held constant all other variables were,",
                                ],
                                "All other variables held constant,",
                                "Passive Nominative Absolute cố định trong kinh tế lượng và khoa học thực nghiệm C2: 'All other variables held constant,' (= Với mọi biến số khác được giữ cố định).",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C2 U4.2] Điền phân từ hoàn thành bị động (2 từ) để tạo cụm Nominative Absolute chuẩn xác: 'Quorum ___ ___ established, the constitutional commission proceeded to vote on Article Twelve.'",
                                ["having been"],
                                "'Quorum having been established,' (= Sau khi túc số hợp lệ đã được xác lập) là cấu trúc biên bản nghị sự trang trọng bậc C2.",
                                hint="having + phân từ của 'be' (2 từ)",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u4-l3-dialectical-commons-synthesis-reading",
                        "title": "Bài 4.3: Đọc sâu Tổng hợp Biện chứng Ba Trường phái — Beyond Leviathan and Privatization",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài tổng luận học thuật bậc C2 (~300 từ) đối chiếu ba hệ tư tưởng quản trị tài nguyên chung (Garrett Hardin's Central State, Free-Market Privatization, và Elinor Ostrom's Polycentric Commons), nhận diện cách mô hình thứ ba vượt gộp ('subsumes') hai cực cũ.",
                        "estimated_minutes": 28,
                        "content": {
                            "learning_objectives": [
                                "Phân tích kiến trúc biện chứng Thesis (Nhà nước tập quyền) – Antithesis (Tư nhân hóa tuyệt đối) – Synthesis (Quản trị đa tâm Ostrom).",
                                "Hiểu vì sao cả hai học thuyết chính thống ('twin orthodoxies') đều mắc chung một giả định sai lầm từ gốc.",
                            ],
                            "introduction": "Nếu tổng hợp C1 tìm biến số điều tiết giữa hai nghiên cứu thực nghiệm, thì tổng hợp biện chứng C2 đi sâu tới tận giả định triết học ngầm mà cả hai phe đối địch đang cùng chia sẻ mà không tự biết—từ đó mở ra hệ quy chiếu thứ ba vượt lên trên cuộc cãi vã cũ.",
                            "reading": {
                                "title": "Polycentric Stewardship: How Elinor Ostrom Transcended a False Binary",
                                "passage": (
                                    "For decades following Garrett Hardin's 1968 essay on 'The Tragedy of the Commons,' environmental policy remained trapped between two rival orthodoxies. "
                                    "Centralization theorists contended that resource users, left to their own devices, inevitably deplete shared pastures and fisheries; coercive state quotas therefore stood as the sole bulwark against ecological ruin. "
                                    "Free-market critics championed the stark antithesis: bureaucratic ministries, starved of local price signals, misallocate permits, leaving parcel-by-parcel privatization as the only viable path to conservation.\n\n"
                                    "Fiercely though these camps clashed, their debate rested on a shared, unexamined premise—namely, that communities directly dependent on a resource are incapable of crafting enforceable rules themselves. "
                                    "Hundreds of field audits across Swiss alpine meadows, Japanese mountain forests, and Spanish irrigation tribunals having been compiled, political economist Elinor Ostrom rendered that shared premise empirically untenable. "
                                    "Self-governing commons frequently endured for centuries without either absentee landlords or distant ministry decrees, provided boundaries were clear, monitoring remained locally accountable, and sanctions were graduated rather than draconian.\n\n"
                                    "Crucially, Ostrom's 'polycentric' synthesis did not romanticize isolated villages as infallible; rather, it subsumed valid insights from both predecessors within a nested institutional ecology. "
                                    "Local user associations excel at fine-grained monitoring, courts supply impartial recourse when elite capture threatens fairness, and national agencies provide satellite data beyond municipal reach—each governance layer compensating for the institutional myopia of the others."
                                ),
                                "translation": (
                                    "Suốt nhiều thập kỷ sau bài tiểu luận năm 1968 của Garrett Hardin về 'Bi kịch của Tài nguyên chung', chính sách môi trường bị giam hãm giữa hai học thuyết chính thống kình địch nhau. "
                                    "Các nhà lý thuyết tập quyền lập luận rằng những người khai thác tài nguyên, nếu bị bỏ mặc tự xoay xở, tất yếu sẽ vắt kiệt đồng cỏ và ngư trường chung; do đó, hạn ngạch cưỡng chế của nhà nước đứng như thành trì duy nhất chống lại sự sụp đổ sinh thái. "
                                    "Giới phê bình thị trường tự do lại cổ vũ cực đối lập gay gắt: các bộ ngành quan liêu, vốn đói thông tin tín hiệu giá địa phương, luôn phân bổ giấy phép sai lệch, khiến việc tư nhân hóa chia nhỏ từng lô trở thành con đường khả thi duy nhất để bảo tồn.\n\n"
                                    "Dẫu hai phe xung đột dữ dội đến đâu, cuộc tranh cãi của họ thực chất cùng dựa trên một tiền đề chung chưa từng được kiểm chứng—cụ thể là những cộng đồng sống phụ thuộc trực tiếp vào nguồn tài nguyên không có khả năng tự thiết kế ra các quy tắc có hiệu lực thực thi. "
                                    "Sau khi hàng trăm cuộc kiểm toán thực địa trên các đồng cỏ núi cao Thụy Sĩ, rừng núi Nhật Bản và tòa án thủy lợi Tây Ban Nha được tập hợp hoàn tất, nhà kinh tế chính trị Elinor Ostrom đã khiến tiền đề chung ấy trở nên không thể đứng vững về mặt thực nghiệm. "
                                    "Các cộng đồng tự quản tài nguyên chung thường trường tồn suốt hàng thế kỷ mà chẳng cần địa chủ vắng mặt hay sắc lệnh bộ ngành xa xôi, miễn là ranh giới khai thác rõ ràng, khâu giám sát chịu trách nhiệm giải trình tại chỗ, và chế tài xử phạt tăng dần theo mức độ thay vì hà khắc cực đoan ngay từ đầu.\n\n"
                                    "Điều then chốt là tổng hợp 'đa tâm' (polycentric) của Ostrom không hề lãng mạn hóa các ngôi làng biệt lập như những thực thể không bao giờ sai lầm; trái lại, bà thu nạp những hạt nhân hợp lý từ cả hai trường phái tiền nhiệm vào trong một hệ sinh thái thể chế lồng ghép nhiều tầng. "
                                    "Hiệp hội người dùng địa phương vượt trội ở khâu giám sát chi tiết, tòa án cung cấp kênh phân xử công tâm khi nguy cơ thao túng bởi nhóm đặc quyền đe dọa sự công bằng, còn cơ quan quốc gia cung cấp dữ liệu vệ tinh vượt tầm với cấp xã—mỗi tầng quản trị bù đắp chính xác cho sự thiển cận thể chế của các tầng còn lại."
                                ),
                                "strategy_tips": [
                                    "Chiêm ngưỡng cấu trúc Dialectical Synthesis bậc C2 chuẩn mực: Đoạn 1 dựng Thesis (State Leviathan) vs. Antithesis (Pure Privatization); Đoạn 2 vạch trần 'shared, unexamined premise' của cả hai phe + dùng Perfect Passive Nominative Absolute ('Hundreds of field audits... having been compiled,'); Đoạn 3 trình bày Polycentric Synthesis 'subsuming' ưu thế của cả địa phương, tòa án và nhà nước!",
                                    "Chú ý cụm Nominative Absolute ngắn ở câu cuối: '—each governance layer compensating for the institutional myopia of the others.'",
                                ],
                                "key_vocabulary": [
                                    {"word": "left to their own devices", "meaning": "được/bị để mặc tự xoay xở không có sự can thiệp bên ngoài"},
                                    {"word": "graduated sanctions (vs. draconian)", "meaning": "chế tài xử phạt chia bậc tăng dần hợp lý (đối lập với hà khắc tàn nhẫn ngay lần đầu)"},
                                    {"word": "polycentric / nested institutional ecology", "meaning": "hệ sinh thái thể chế đa tâm, lồng ghép phối hợp nhiều tầng thẩm quyền"},
                                    {"word": "elite capture", "meaning": "hiện tượng nhóm quyền lực/giàu có thao túng thiết chế chung vì lợi ích riêng"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Giải phẫu bước nhảy biện chứng C2 (Tìm Tiền đề Ẩn Chung của Hai Phe Đối nghịch)",
                                "steps": [
                                    "Tiền đề ngầm chung nào mà cả phe Nhà nước Tập quyền lẫn phe Tư nhân hóa Tuyệt đối đều mặc nhiên tin là đúng?",
                                    "Vì sao mô hình 'polycentric' của Ostrom vẫn giữ vai trò cho tòa án và cơ quan quốc gia thay vì giao 100% quyền lực cho làng xã biệt lập?",
                                ],
                                "worked_example": "Both rival orthodoxies assumed local users were helpless atoms -> Ostrom disproved that premise empirically while subsuming local monitoring, judicial recourse against elite capture, and national macro-data.",
                            },
                            "independent_practice": {
                                "title": "Viết câu tổng hợp biện chứng kèm Nominative Absolute cuối câu (85–105 từ)",
                                "task": "Viết 3 câu tổng hợp cuộc tranh luận ba chiều về Quản trị Internet / Bản quyền Tri thức Mở (Nhà nước kiểm duyệt cứng vs. Độc quyền nền tảng tư nhân vs. Giao thức tiêu chuẩn mở đa bên), dùng 'stark antithesis', 'subsume', và kết thúc bằng 1 cụm Nominative Absolute (', each layer compensating for...').",
                                "self_check": [
                                    "Cụm Nominative Absolute cuối câu dùng V-ing ('compensating / checking'), không dùng động từ chia thì.",
                                    "Chỉ ra được tiền đề hạn hẹp chung mà hai cực đầu tiên mắc phải.",
                                ],
                            },
                            "summary": [
                                "Tổng hợp biện chứng bậc C2 vượt lên trên hai cực đối lập bằng cách bóc trần tiền đề sai chung của chúng và thu nạp ('subsume') điểm mạnh từng tầng vào một kiến trúc lồng ghép ('polycentric synthesis').",
                            ],
                            "knowledge_connection": {
                                "previous": "Hội tụ xuất sắc toàn bộ từ vựng Bài 4.1 (orthodoxy, antithesis, untenable, subsume, myopia) và Nominative Absolutes Bài 4.2.",
                                "next": "Luyện nghe tọa đàm học thuật đối chiếu ba hệ quy chiếu về định giá hệ sinh thái (Ecological Valuation) ở Bài 4.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U4.3] Tiền đề ngầm chung ('shared, unexamined premise') mà cả phe Tập quyền Nhà nước lẫn phe Tư nhân hóa Thị trường cùng mặc định trước nghiên cứu của Elinor Ostrom là gì?",
                                [
                                    "Rằng các cộng đồng sống phụ thuộc trực tiếp vào nguồn tài nguyên không có khả năng tự xây dựng và thực thi các quy tắc quản lý chung.",
                                    "Rằng dữ liệu vệ tinh quốc gia luôn chính xác hơn kiến thức canh tác của người dân bản địa.",
                                    "Rằng các hình phạt hà khắc cực đoan ngay từ lần vi phạm đầu tiên luôn giúp bảo vệ rừng tốt nhất.",
                                    "Rằng tòa án thủy lợi truyền thống tại Tây Ban Nha thực chất là một hình mẫu tư nhân hóa cổ phần hoàn chỉnh nhất châu Âu.",
                                ],
                                "Rằng các cộng đồng sống phụ thuộc trực tiếp vào nguồn tài nguyên không có khả năng tự xây dựng và thực thi các quy tắc quản lý chung.",
                                "Đoạn 2 chỉ rõ: 'their debate rested on a shared, unexamined premise—namely, that communities directly dependent on a resource are incapable of crafting enforceable rules themselves.'",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C2 U4.3] Mô hình tổng hợp 'đa tâm' (polycentric synthesis) của Ostrom thể hiện hành động 'subsumed valid insights from both predecessors' như thế nào ở đoạn 3?",
                                [
                                    "Kết hợp giám sát chi tiết của hiệp hội địa phương với kênh phân xử tòa án chống thao túng đặc quyền và dữ liệu vĩ mô từ cơ quan quốc gia để các tầng bù đắp sự thiển cận cho nhau.",
                                    "Giải thể hoàn toàn hệ thống tòa án và cơ quan giám sát quốc gia để trao toàn quyền quản trị biệt lập cho từng cộng đồng làng xã tự trị.",
                                    "Tiến hành bán đấu giá quyền sở hữu toàn bộ đồng cỏ vùng núi Thụy Sĩ và rừng cộng đồng Nhật Bản cho các tập đoàn khai thác đa quốc gia.",
                                    "Áp đặt một khung hạn ngạch khai thác cứng nhắc giống hệt nhau từ bộ ngành trung ương xuống tất cả các hệ sinh thái địa phương bất kể điều kiện tự nhiên.",
                                ],
                                "Kết hợp giám sát chi tiết của hiệp hội địa phương với kênh phân xử tòa án chống thao túng đặc quyền và dữ liệu vĩ mô từ cơ quan quốc gia để các tầng bù đắp sự thiển cận cho nhau.",
                                "Đoạn 3 phân tích rõ ba tầng lồng ghép (local associations + impartial courts against elite capture + national satellite agencies) bù trừ 'institutional myopia' cho nhau.",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C2 U4.3] Đúng hay Sai: Cấu trúc 'Hundreds of field audits... having been compiled, political economist Elinor Ostrom rendered that shared premise empirically untenable' là một câu Nominative Absolute hoàn thành bị động chuẩn ngữ pháp C2.",
                                True,
                                "Đúng — cụm danh từ chủ thể riêng 'Hundreds of field audits...' đi kèm phân từ 'having been compiled' đóng vai trò Perfect Passive Nominative Absolute nén trọn bối cảnh chứng cứ trước mệnh đề chính.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u4-l4-tri-paradigm-symposium-listening",
                        "title": "Bài 4.4: Luyện nghe Hội thảo Ba Trường phái — Pricing Nature or Protecting Sacred Thresholds?",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu phiên đối thoại triết học – kinh tế môi trường bậc C2 giữa ba học giả, theo dõi cách diễn giả thứ ba dung hòa sự xung đột giữa 'định giá vốn tự nhiên' và 'giá trị nội tại bất khả quy đổi'.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt chính xác lập trường của 3 diễn giả: Kinh tế gia Tân cổ điển (định giá tiền tệ dịch vụ hệ sinh thái), Nhà Đạo đức Sinh thái (phản đối thương mại hóa các giá trị incommensurable), và Nhà Thiết kế Thể chế (mô hình hai tầng: ranh giới sinh thái bất khả xâm phạm + định giá chi phí phục hồi bên trong biên độ an toàn).",
                                "Nghe bắt cấu trúc Nominative Absolute trong lời nói học thuật ('Those biophysical boundaries locked in first, ...').",
                            ],
                            "introduction": "Bài nghe C2 này mô phỏng một phiên tranh luận đỉnh cao tại đại học nghiên cứu: không ai nói sai hay ngớ ngẩn—cả ba diễn giả đều có lập luận sắc bén, và bạn phải nắm được cách diễn giả thứ ba kiến tạo tầng tổng hợp vượt gộp.",
                            "listening": _c2_listening(
                                scenario="Hội thảo Liên ngành về Chính sách Đa dạng Sinh học giữa GS. Vance (Kinh tế học), GS. Rao (Triết học Môi trường) và TS. Lindqvist (Luật & Thể chế Khí hậu).",
                                transcript=(
                                    "Prof. Vance: Until wetlands and mangrove forests appear on treasury balance sheets in hard currency, finance ministries will treat them as free land. Pricing flood-protection and carbon services isn't cynicism—it's the only language capital allocation understands.\n"
                                    "Prof. Rao: Yet reducing an ancient primary forest to a carbon-offset price tag exemplifies moral myopia, Julian. Biodiversity and indigenous cultural continuity are fundamentally incommensurable with bond yields. Once a wetland is priced at ten million dollars, any developer offering twelve million claims an automatic licence to pave it over.\n"
                                    "Dr. Lindqvist: Notice how both positions expose half of the institutional puzzle. Leave ecosystems unpriced—as orthodoxy long did—and cost-benefit spreadsheets silently assign them a value of zero. Treat market pricing as sovereign, however, and irreversible extinction thresholds become purchasable commodities.\n"
                                    "A two-tier constitutional architecture subsumes both concerns. Non-negotiable biophysical boundaries and sacred heritage zones are ring-fenced by statute first—no offset cheque can buy a permit there. Those ecological floors locked in by law, secondary degraded land within development zones can then carry steep restoration levies so builders internalize hydrological costs."
                                ),
                                transcript_vi=(
                                    "GS. Vance: Chừng nào vùng đất ngập nước và rừng ngập mặn còn chưa xuất hiện trên bảng cân đối của bộ tài chính bằng tiền tệ cụ thể, các bộ tài chính sẽ còn coi chúng là đất miễn phí. Định giá dịch vụ chống lũ và hấp thụ carbon không phải là sự thực dụng lạnh lùng—đó là thứ ngôn ngữ duy nhất mà khâu phân bổ vốn hiểu được.\n"
                                    "GS. Rao: Thế nhưng việc quy giản một khu rừng nguyên sinh cổ đại thành chiếc nhãn giá tín chỉ carbon lại là biểu hiện điển hình của sự thiển cận đạo đức, Julian à. Đa dạng sinh học và mạch văn hóa liên tục của cộng đồng bản địa về bản chất không thể đo chung thước đo với lợi suất trái phiếu. Một khi đầm lầy được định giá mười triệu đô la, bất kỳ chủ đầu tư nào trả mười hai triệu đều nghiễm nhiên đòi giấy phép bê tông hóa nó.\n"
                                    "TS. Lindqvist: Hãy để ý cách cả hai lập trường vừa phơi bày mỗi bên một nửa mảnh ghép thể chế. Cứ để hệ sinh thái không có giá—như quan điểm chính thống từng làm suốt thời gian dài—thì các bảng tính chi phí – lợi ích sẽ âm thầm gán cho chúng giá trị bằng không. Nhưng nếu coi định giá thị trường là tối thượng, các ngưỡng tuyệt chủng không thể đảo ngược lại biến thành món hàng có thể bỏ tiền ra mua.\n"
                                    "Một kiến trúc hiến định hai tầng sẽ thu nạp trọn vẹn cả hai mối lo ấy. Các ranh giới sinh – lý không thể thương lượng và vùng di sản thiêng liêng được khoanh vùng bảo vệ cứng bằng luật trước tiên—không tờ séc đền bù nào mua nổi giấy phép ở đó. Sau khi những ngưỡng sàn sinh thái ấy đã được khóa chặt bằng luật, vùng đất thứ sinh đã thoái hóa bên trong khu phát triển khi ấy mới áp phí phục hồi thật cao để nhà thầu buộc phải tính chi phí thủy văn vào giá thành."
                                ),
                                key_expressions=[
                                    "silently assign them a value of zero vs. irreversible thresholds become purchasable commodities (cặp phê bình cân xứng hai cực của TS. Lindqvist)",
                                    "are fundamentally incommensurable with bond yields (không cùng hệ quy chiếu giá trị với lợi suất trái phiếu)",
                                    "A two-tier constitutional architecture subsumes both concerns (câu tuyên bố tổng hợp biện chứng)",
                                    "Those ecological floors locked in by law, secondary degraded land can then... (Passive Nominative Absolute đóng vai trò điều kiện trình tự!)",
                                ],
                                listening_strategy="Ghi nhanh 3 vị trí: Vance (Thesis: Price it or it's treated as $0) -> Rao (Antithesis: Price it and a richer buyer can legally destroy the irreplaceable) -> Lindqvist (Synthesis: Statutory ring-fence for irreplaceable thresholds FIRST; steep restoration pricing ONLY on non-critical secondary land).",
                            ),
                            "guided_practice": {
                                "title": "Tái dựng phép tổng hợp hai tầng (Lexicographic / Two-Tier Ordering) của TS. Lindqvist",
                                "steps": [
                                    "Điểm chí mạng nào trong lập luận của GS. Rao khiến việc định giá thị trường thuần túy trở nên nguy hiểm ('$10M vs. $12M')?",
                                    "Cụm Nominative Absolute 'Those ecological floors locked in by law,' đảm bảo trình tự ưu tiên nào giữa Luật pháp và Công cụ Giá?",
                                ],
                                "worked_example": "Law sets inviolable floors first (handling incommensurability); pricing operates only above the floor on secondary land (preventing the '$0 default').",
                            },
                            "independent_practice": {
                                "title": "Trình bày miệng tổng hợp biện chứng 3 góc nhìn trong 90 giây",
                                "task": "Thu âm phần tổng hợp 90 giây của riêng bạn về cuộc tranh luận 'Bằng đại học truyền thống vs. Chứng chỉ kỹ năng ngắn hạn của doanh nghiệp vs. Kiến trúc giáo dục hai tầng', dùng 'incommensurable / orthodoxy', 'subsume', và 1 cụm Nominative Absolute.",
                                "self_check": [
                                    "Chỉ ra được hạt nhân hợp lý VÀ điểm mù ('myopia') của cả hai quan điểm đầu tiên.",
                                    "Dùng đúng cụm tuyệt đối '[Noun] + locked in / established, [Main Clause]'.",
                                ],
                            },
                            "summary": [
                                "Nghe tổng hợp bậc C2 nắm bắt trọn vẹn tam giác biện chứng giữa Kinh tế học định lượng, Đạo đức học giá trị bất khả quy đổi và Thiết kế thể chế phân tầng.",
                            ],
                            "knowledge_connection": {
                                "previous": "Củng cố phương pháp tổng hợp biện chứng từ Bài 4.3 sang đối thoại đa học giả trực tiếp.",
                                "next": "Viết Tiểu luận Tổng hợp Biện chứng Ba Nguồn (Dialectical Synthesis Essay) khép lại Chương 2 C2 ở Bài 4.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U4.4] Mối nguy cốt lõi mà Giáo sư Rao chỉ ra khi gán một mức giá tiền tệ cụ thể (ví dụ: 10 triệu USD) cho một khu rừng nguyên sinh hay đầm lầy cổ là gì?",
                                [
                                    "Nó biến các ngưỡng sinh thái và văn hóa bất khả quy đổi thành món hàng có thể mua đứt hợp pháp hễ chủ đầu tư trả giá cao hơn (ví dụ: 12 triệu USD).",
                                    "Bộ tài chính sẽ đặt mức thuế môi trường quá thấp khiến các doanh nghiệp du lịch sinh thái địa phương không đủ kinh phí bảo tồn.",
                                    "Các viện nghiên cứu hiện thiếu siêu máy tính chuyên dụng để đo chính xác trữ lượng carbon tích lũy trong các khu rừng ngập mặn cổ.",
                                    "Cộng đồng cư dân địa phương sẽ lập tức từ chối tham gia các chương trình trồng phục hồi rừng mới tại những vùng đất thứ sinh đã thoái hóa.",
                                ],
                                "Nó biến các ngưỡng sinh thái và văn hóa bất khả quy đổi thành món hàng có thể mua đứt hợp pháp hễ chủ đầu tư trả giá cao hơn (ví dụ: 12 triệu USD).",
                                "GS. Rao cảnh báo rõ: 'incommensurable with bond yields. Once a wetland is priced at ten million dollars, any developer offering twelve million claims an automatic licence to pave it over.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C2 U4.4] Kiến trúc hai tầng của Tiến sĩ Lindqvist giải quyết đồng thời nỗi lo của cả GS. Vance lẫn GS. Rao như thế nào?",
                                [
                                    "Khoanh vùng bất khả xâm phạm bằng luật trước tiên cho các ngưỡng sinh thái/di sản không thể thay thế, sau đó mới áp phí phục hồi cao lên đất thứ sinh đã thoái hóa trong vùng phát triển để tránh bị coi là miễn phí.",
                                    "Cấm tuyệt đối việc áp dụng mọi công cụ kinh tế và phí phục hồi môi trường trên toàn lãnh thổ quốc gia, bất kể đất đó là rừng nguyên sinh hay đất đã thoái hóa.",
                                    "Cho phép các chủ đầu tư tự do mua bán giấy phép san lấp rừng nguyên sinh và vùng di sản miễn là mức phí đền bù cao gấp đôi giá trị đất thị trường.",
                                    "Chuyển giao hoàn toàn quyền định giá đầm lầy ven biển và quyền cấp phép chuyển đổi mục đích sử dụng đất cho các ngân hàng đầu tư thương mại tự quyết.",
                                ],
                                "Khoanh vùng bất khả xâm phạm bằng luật trước tiên cho các ngưỡng sinh thái/di sản không thể thay thế, sau đó mới áp phí phục hồi cao lên đất thứ sinh đã thoái hóa trong vùng phát triển để tránh bị coi là miễn phí.",
                                "TS. Lindqvist dùng Nominative Absolute chốt trình tự: 'Non-negotiable biophysical boundaries... are ring-fenced by statute first... Those ecological floors locked in by law, secondary degraded land... can then carry steep restoration levies.'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C2 U4.4] Đúng hay Sai: Theo Tiến sĩ Lindqvist, nếu cứ để hệ sinh thái hoàn toàn không có giá trong mọi khâu quy hoạch, các bảng tính chi phí – lợi ích sẽ mặc định gán cho chúng giá trị vô hạn.",
                                False,
                                "Sai — bà chỉ rõ nếu để không có giá hoàn toàn ở mọi nơi, 'cost-benefit spreadsheets silently assign them a value of zero' (âm thầm gán giá trị bằng không).",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u4-l5-dialectical-synthesis-essay-production",
                        "title": "Bài 4.5: Thực hành Viết & Nói C2 — Tiểu luận Tổng hợp Biện chứng (Dialectical Synthesis Essay)",
                        "skill_focus": "writing",
                        "objective": "Viết Tiểu luận Tổng hợp Biện chứng bậc C2 (260–310 từ) vượt gộp hai học thuyết đối cực bằng kiến trúc thể chế đa tầng, tích hợp tự nhiên Nominative Absolutes, Litotes và từ vựng triết học – chính sách C2.",
                        "estimated_minutes": 32,
                        "content": {
                            "learning_objectives": [
                                "Triển khai cấu trúc biện chứng 3–4 đoạn bậc C2: (1) Dựng Thesis vs. Antithesis sắc nét, (2) Phơi bày tiền đề hạn hẹp hoặc điểm mù ('myopia') chung của cả hai phe, (3) Kiến tạo mô hình Synthesis 'subsuming' hạt nhân hợp lý của từng phía kèm Nominative Absolute.",
                                "Trình bày miệng phần lập luận vượt gộp trong 2 phút với phong thái học giả điềm tĩnh.",
                            ],
                            "introduction": "Đây là cột mốc đánh dấu sự khác biệt đẳng cấp giữa bài viết C1 và C2: thay vì chỉ đứng ở giữa nói 'cần cân bằng cả hai bên một chút', bài luận biện chứng C2 thiết kế lại thứ tự ưu tiên hoặc cấu trúc phân tầng khiến cuộc xung đột cũ được hóa giải ở một bình diện tư duy cao hơn.",
                            "grammar": [
                                {
                                    "title": "Khung Cú pháp Biện chứng C2 (Orthodoxy Clash -> Shared Premise Critique -> Subsuming Synthesis)",
                                    "formula": "1. Rival Orthodoxies: Proponents of [A] contend...; champions of the stark antithesis counter... -> 2. Unmasking Shared Blindness: Fiercely though they clash, both camps share a myopic premise... -> 3. Nominative Absolute + Subsuming Architecture: [Foundational floor] locked in by statute, [flexible mechanism] can then operate without threatening incommensurable values.",
                                    "usage": "Áp dụng xuất sắc cho các đề luận triết học chính sách, quản trị AI, giáo dục đại học, bản quyền sáng tạo và sinh thái học ở mức C2.",
                                    "examples": [
                                        "Core safety floors locked in by treaty, competitive sandboxes can then flourish without triggering a race to the bottom.",
                                    ],
                                    "common_mistakes": [
                                        "Kết bài bằng khẩu hiệu trung dung mơ hồ ('We simply need a balanced mix of both') mà không chỉ rõ cơ chế tầng nào đi trước, tầng nào đi sau.",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Trình bày tổng hợp biện chứng 2 phút về Quyền Sở hữu Trí tuệ Thuốc Thiết yếu (Patents vs. Open Access)",
                                "scenario": "Tại hội nghị Y tế Toàn cầu, hai phe tranh cãi kịch liệt: giữ độc quyền bằng sáng chế 20 năm tuyệt đối để nuôi R&D hay xóa bỏ hoàn toàn bản quyền dược phẩm. Hãy trình bày kiến trúc vượt gộp trong 2 phút.",
                                "sample_dialogue": [
                                    "Opening (Thesis vs. Antithesis): Debate over life-saving antimicrobial drugs remains deadlocked between two entrenched orthodoxies. Pharmaceutical boards contend that twenty-year patent exclusivity is the sole engine capable of recouping billion-dollar trial failures. Global health advocates champion the stark antithesis, arguing that monopoly pricing leaves low-income clinics devoid of essential medicines.",
                                    "Shared Myopia: Fiercely though these camps clash, both share a myopic assumption: namely, that innovation rewards must remain tied to unit sales volume. For antibiotics—which doctors must prescribe sparingly lest resistance spread—volume-linked patents fail investors and poor patients alike.",
                                    "Dialectical Synthesis: A delinked prize-and-licensing architecture subsumes both imperatives. Public health coalitions award milestone buyout prizes commensurate with verified clinical efficacy; those R&D outlays recouped upfront, generic manufacturers immediately gain royalty-free licenses across low- and middle-income countries.",
                                ],
                                "useful_phrases": [
                                    "Debate over [X] remains deadlocked between two entrenched orthodoxies...",
                                    "Fiercely though these camps clash, both share a myopic assumption: namely, that...",
                                    "A two-tier / delinked architecture subsumes both imperatives...",
                                    "Those [foundational conditions] secured upfront, [mechanism B] can then...",
                                ],
                                "pronunciation_focus": "Nhấn trọng âm rõ nét vào bộ ba khái niệm đối xứng: 'entrenched OR-thodoxies' -> 'stark an-TI-thesis' -> 'sub-SUMES both im-PE-ratives'.",
                            },
                            "writing": {
                                "prompt": "Viết một Tiểu luận Tổng hợp Biện chứng (Dialectical Synthesis Essay, 260–310 từ) giải quyết một cuộc đối đầu lâu năm giữa hai trường phái tư tưởng trong quản trị đô thị, sở hữu trí tuệ y sinh, bảo tồn sinh thái hoặc tự do học thuật.",
                                "word_count_target": "260–310 từ",
                                "instructions": "Bắt buộc sử dụng chuẩn xác: (1) ít nhất 2 cụm Nominative Absolute không dùng 'With' (ví dụ: '[Noun] having been V3,' hoặc '[Noun] locked in / held constant,'), (2) ít nhất 1 cấu trúc Litotes / Understatement từ Unit 3 ('not devoid of', 'hardly...', 'less than...'), và (3) tối thiểu 4 từ vựng Unit 4 (tenet, orthodoxy, antithesis, subsume, myopia/myopic, incommensurable).",
                                "sample_answer": (
                                    "Debate over the preservation of historic city centers has long oscillated between two rival orthodoxies. "
                                    "Heritage purists hold as an inviolable tenet that every nineteenth-century facade must remain frozen in amber, lest modern alterations erode cultural memory. "
                                    "Market-led urbanists advance the stark antithesis: cities being living economies rather than open-air museums, heritage overlays merely choke housing supply and price out younger generations.\n\n"
                                    "Irreconcilable though these camps appear, both suffer from a subtle architectural myopia—conflating cultural continuity with static physical replication. "
                                    "Total preservation ordinances are hardly an unmitigated triumph for civic life when soaring rents empty historic quarters of actual residents, leaving behind a picturesque veneer of souvenir shops devoid of neighborhood schools. "
                                    "Conversely, wholesale demolition treats civic identity and floor-area ratios as freely tradable metrics, ignoring values that are fundamentally incommensurable.\n\n"
                                    "Adaptive-reuse zoning subsumes the legitimate core of both traditions within a tiered spatial grammar. "
                                    "Landmark civic monuments and street-level artisanal arcades having been strictly protected by statute, Mid-block industrial courtyards and aging interiors are unlocked for energy-efficient mid-rise apartments. "
                                    "Streetscape scale and public memory thus preserved intact, dense mixed-income housing can expand overhead without severing a city's historical lineage. Strict preservationists and deregulatory developers fiercely contest zoning maps, yet both remain captive to a false dichotomy that treats urban continuity and housing abundance as mutually exclusive tenets. Ground-floor masonry facades and neighborhood courtyards having been safeguarded through binding design covenants, adaptive vertical infill can absorb demographic growth gracefully. By subsuming heritage stewardship and affordability within one coherent municipal code, cities escape both nostalgic architectural stagnation and unchecked speculative erasure of living neighborhood communities."
                                ),
                                "rubric": [
                                    "Điểm mạnh về Tư duy Biện chứng C2: Không dừng ở lời khuyên thỏa hiệp chung chung, mà vạch đúng tiền đề sai chung ('conflating cultural continuity with static physical replication') để thiết kế mô hình vượt gộp ('adaptive-reuse zoning subsumes...'); cần cải thiện nếu vẫn viết kiểu liệt kê ưu/nhược điểm B2.",
                                    "Điểm mạnh về Cú pháp Nominative Absolute & Litotes: Vận dụng điêu luyện 3 cụm Nominative Absolute ('cities being living economies...', 'Landmark civic monuments... having been strictly protected...', 'Streetscape scale... thus preserved intact,') cùng Litotes ('hardly an unmitigated triumph', 'devoid of') và 'lest... alterations erode'; cần cải thiện nếu mắc lỗi comma splice.",
                                    "Điểm mạnh về Độ chính xác Từ vựng Triết học – Học thuật: Kết hợp tự nhiên 'rival orthodoxies', 'inviolable tenet', 'stark antithesis', 'architectural myopia', 'picturesque veneer', 'incommensurable', 'subsumes'.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm định 3 cụm Nominative Absolute trong bài luận mẫu C2",
                                "steps": [
                                    "Tìm 3 cụm Nominative Absolute trong bài mẫu: (1) 'cities being living economies rather than open-air museums,' (Active/Copular Absolute), (2) 'Landmark civic monuments... having been strictly protected by statute,' (Perfect Passive Absolute), (3) 'Streetscape scale and public memory thus preserved intact,' (Past Participle Absolute).",
                                    "Kiểm tra xem có cụm nào bị chèn nhầm động từ chia thì ('were/had') gây lỗi comma splice không -> 0 lỗi!",
                                ],
                                "worked_example": "Three varied Nominative Absolutes + Litotes + 'lest' + full dialectical arc = benchmark CEFR C2 analytical prose.",
                            },
                            "independent_practice": {
                                "title": "Viết Tiểu luận Tổng hợp Biện chứng 260–310 từ",
                                "task": "Chọn một cặp học thuyết đối lập trong lĩnh vực bạn quan tâm, viết bài luận biện chứng 260–310 từ và tự chấm chi tiết từng tiêu chí theo rubric C2.",
                                "self_check": [
                                    "Có ít nhất 2 cụm Nominative Absolute đúng ngữ pháp (không động từ chia thì).",
                                    "Viết đúng chính tả 'tenet' và 'incommensurable'.",
                                ],
                            },
                            "summary": [
                                "Hoàn thành Chương 2 C2: bạn đã chinh phục hai đỉnh cao phân biệt rõ nhất C2 với C1 — giải mã châm biếm/nói giảm Litotes và kiến tạo tổng hợp biện chứng kèm Nominative Absolutes.",
                            ],
                            "knowledge_connection": {
                                "previous": "Hợp nhất trọn vẹn sức mạnh phân tích hàm ý (Unit 3) và tổng hợp triết học – thể chế (Unit 4).",
                                "next": "Làm Unit 4 Assessment & Module 2 Assessment trước khi bước sang Chương 3: Nghệ thuật Tu từ Học, Nhịp điệu Hùng biện & Phân tích Diễn ngôn Phê phán.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U4.5] Chọn câu kết hợp chuẩn xác Nominative Absolute và động từ biện chứng 'subsume' bậc C2:",
                                [
                                    "Inviolable ecological floors having been locked in by statute, the tiered framework subsumes market restoration incentives without endangering primary habitats.",
                                    "Inviolable ecological floors had been locked in by statute, the tiered framework subsumes market incentives.",
                                    "Having been locked in by constitutional statute, the tiered municipal framework immediately subsumes inviolable ecological floors across every zone.",
                                    "Inviolable ecological floors locked in by statutory zoning rules, so that secondary market tenants can smoothly subsume structural institutional myopia.",
                                ],
                                "Inviolable ecological floors having been locked in by statute, the tiered framework subsumes market restoration incentives without endangering primary habitats.",
                                "Câu A dùng chuẩn Perfect Passive Nominative Absolute ('Inviolable ecological floors having been locked in by statute,') với chủ ngữ riêng, nối mượt vào mệnh đề chính dùng 'subsumes'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C2 U4.5] Điền danh từ C2 chỉ 'nguyên lý cốt lõi của một học thuyết' (5 chữ cái, đối xứng, tránh nhầm với 'người thuê nhà'): 'Judicial independence stands as a non-negotiable ___ of constitutional governance.'",
                                ["tenet"],
                                "'a non-negotiable/foundational tenet of...' = nguyên lý cốt lõi không thể nhân nhượng.",
                                hint="Danh từ 5 chữ cái: t-e-n-e-t",
                            ),
                            _order(
                                "[C2 U4.5] Sắp xếp các cụm thành câu có Nominative Absolute chỉ điều kiện tiền đề đã khóa chặt:",
                                ["Core patent outlays", "recouped upfront,", "generic clinics", "gain immediate", "royalty-free access."],
                                "Past Participle Nominative Absolute ('Core patent outlays recouped upfront,') nén trọn điều kiện hoàn vốn thành bàn đạp cho mệnh đề chính.",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C2 Unit 4 Assessment] Chọn câu sử dụng Nominative Absolute chuẩn xác (KHÔNG mắc lỗi comma splice và KHÔNG mắc lỗi dangling participle):",
                        [
                            "All confounding socioeconomic variables held constant, early bilingual exposure correlated with stronger executive control.",
                            "All confounding socioeconomic variables were held constant, early bilingual exposure correlated with stronger executive control.",
                            "Held constant across four cohorts, researchers confirmed stronger executive control.",
                            "With confounding variables held constantly, stronger executive tenants emerged.",
                        ],
                        "All confounding socioeconomic variables held constant, early bilingual exposure correlated with stronger executive control.",
                        "'All confounding socioeconomic variables held constant,' là Passive Nominative Absolute chuẩn mực; câu B mắc lỗi comma splice ('were held'), câu C mắc lỗi dangling participle.",
                    ),
                    _fill(
                        "[C2 Unit 4 Assessment] Điền danh từ C2 (sự đối cực hoàn toàn — đi trong cụm 'the very ___ of'): 'Secretive retroactive decrees represent the very ___ of predictable rule of law.'",
                        ["antithesis"],
                        "'the very antithesis of [X]' = sự đối cực hoàn toàn của [X].",
                        hint="Danh từ 10 chữ cái bắt đầu bằng 'antith...'",
                    ),
                    _tf(
                        "[C2 Unit 4 Assessment] Đúng hay Sai: Động từ 'subsume' trong tổng hợp học thuật C2 có nghĩa là vứt bỏ hoàn toàn mọi lý thuyết trước đó mà không giữ lại bất kỳ yếu tố nào.",
                        False,
                        "Sai — 'subsume' có nghĩa là bao hàm, thu nạp phần hợp lý hoặc trường hợp riêng của các mô hình trước vào trong một khung lý thuyết rộng lớn và tổng quát hơn.",
                    ),
                    _order(
                        "[C2 Unit 4 Assessment] Sắp xếp các cụm thành câu hoàn chỉnh với Perfect Nominative Absolute:",
                        ["Two mediation rounds", "having collapsed,", "both signatories", "referred the dispute", "to binding arbitration."],
                        "'Two mediation rounds having collapsed,' là Perfect Nominative Absolute diễn tả nguyên nhân/trình tự đã hoàn tất.",
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[C2 Module 2 Assessment] Khi một bài bình duyệt C2 viết: 'The monograph's archival bibliography is not inconsiderable, though its causal claims remain—to put it charitably—less than airtight', đánh giá thực sự của người viết là gì?",
                [
                    "Danh mục tài liệu lưu trữ khá dày dặn đáng ghi nhận, nhưng các lập luận nhân quả còn nhiều lỗ hổng thiếu chặt chẽ.",
                    "Danh mục tài liệu lưu trữ còn quá sơ sài thiếu nguồn sơ cấp, trong khi chuỗi lập luận nhân quả lại chặt chẽ và thuyết phục hoàn hảo.",
                    "Cả hệ thống danh mục tài liệu lưu trữ lẫn khung lập luận nhân quả của cuốn chuyên khảo đều đạt mức xuất sắc không có bất kỳ tì vết nào.",
                    "Tác giả đã dùng toàn bộ doanh thu xuất bản cuốn chuyên khảo để tài trợ nhân đạo cho các thư viện lưu trữ lịch sử địa phương.",
                ],
                "Danh mục tài liệu lưu trữ khá dày dặn đáng ghi nhận, nhưng các lập luận nhân quả còn nhiều lỗ hổng thiếu chặt chẽ.",
                "'not inconsiderable' (Litotes) = khá đáng kể; '—to put it charitably—less than airtight' = còn lỏng lẻo, nhiều kẽ hở.",
            ),
            _mcq(
                "[C2 Module 2 Assessment] Chọn câu sử dụng đúng Nominative Absolute bậc C2:",
                [
                    "The statutory embargo having lifted at midnight, journalists immediately cross-examined the unredacted annexes.",
                    "The statutory embargo had lifted at midnight, journalists immediately cross-examined the annexes.",
                    "Having lifted at midnight, journalists immediately cross-examined the statutory embargo.",
                    "The statutory embargo lifting was midnight, journalists cross-examined annexes.",
                ],
                "The statutory embargo having lifted at midnight, journalists immediately cross-examined the unredacted annexes.",
                "Chủ ngữ riêng 'The statutory embargo' đi kèm phân từ hoàn thành 'having lifted' tạo thành Nominative Absolute hoàn hảo.",
            ),
            _fill(
                "[C2 Module 2 Assessment] Điền danh từ không đếm được C2 (nghĩa bóng từ tật cận thị, chỉ tầm nhìn hạn hẹp thiển cận ngắn hạn): 'Obsession with weekly share fluctuations breeds strategic ___ across R&D divisions.'",
                ["myopia"],
                "'strategic/institutional myopia' = sự thiển cận, tầm nhìn ngắn hạn về mặt chiến lược.",
                hint="Danh từ 6 chữ cái bắt đầu bằng 'myop...'",
            ),
            _tf(
                "[C2 Module 2 Assessment] Đúng hay Sai: Hai giá trị được gọi là 'incommensurable' khi chúng không thể quy đổi trực tiếp ra cùng một thước đo định lượng chung (chẳng hạn giá trị di sản thiêng liêng và lợi suất trái phiếu ngắn hạn).",
                True,
                "Đúng — 'incommensurable' chỉ các giá trị hoặc hệ hình không có đơn vị đo lường chung để đánh đổi ngang giá trực tiếp.",
            ),
        ],
    },
]
