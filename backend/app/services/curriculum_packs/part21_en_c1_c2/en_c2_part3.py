"""English C2 Master Curriculum — Part 3 (Module 5, Units 9–10, 10 full lessons + Final Assessment).

CEFR-oriented C2 Proficiency — Module 5:
- Module 5: Expert Communication, Cross-Register Agility & CEFR C2 Mastery Capstone
  - Unit 9: Cross-Register Agility — Translating Specialist Discourse Across Audiences
  - Unit 10: Dialectical Critique, Viva Voce Defense & CEFR C2 Mastery Capstone
- `EN_C2_FINAL_ASSESSMENT`: 12 rigorous C2 Mastery items spanning all 10 C2 Units & 4 skills.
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

EN_C2_MODULE_5: list[dict] = [
    # =========================================================================
    # MODULE 5: EXPERT COMMUNICATION, CROSS-REGISTER AGILITY & C2 CAPSTONE (UNITS 9–10)
    # =========================================================================
    {
        "title": "Chương 5: Biến hóa Đa Thanh ghi Chuyên gia, Bảo vệ Học thuật Viva Voce & Tổng kết CEFR C2",
        "description": "Đỉnh cao tinh thông ngôn ngữ theo định hướng CEFR C2: khả năng chuyển dịch tức thì cùng một luận điểm chuyên môn phức tạp qua nhiều thanh ghi đối tượng (pháp chế chuyên sâu, tiểu luận trí thức công chúng, đối thoại hội đồng) mà không đánh mất độ chính xác hay tỏ vẻ kẻ cả, tiến tới Tiểu luận Biện chứng & Bảo vệ Vấn đáp Capstone C2.",
        "objectives": [
            "Điều chỉnh mật độ danh từ hóa, độ dài mệnh đề và hệ thống loại suy linh hoạt theo từng đối tượng tiếp nhận (Cross-Register Modulation) mà không làm sai lệch bản chất khoa học.",
            "Vận dụng chuẩn xác các thuật ngữ luận chiến học thuật cấp cao (trenchant, lacuna, non sequitur, sine qua non, tour de force, esoteric, patronizing) và kỹ thuật phối nhịp câu dài – câu ngắn (Periodic-to-Pithy Cadence).",
            "Hoàn thành Tiểu luận Tổng hợp Biện chứng – Tu từ Capstone C2 (330–390 từ), bảo vệ vấn đáp Viva Voce 3 phút và đạt >= 70% kỳ kiểm tra Tổng kết CEFR C2.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 9: CROSS-REGISTER AGILITY — TRANSLATING SPECIALIST DISCOURSE ACROSS AUDIENCES
            # -----------------------------------------------------------------
            {
                "title": "Unit 9: Cross-Register Agility — Translating Specialist Discourse Across Audiences",
                "description": "Nghệ thuật giải mật kiến thức chuyên sâu (esoteric -> lucid vernacular) mà không hạ thấp trí tuệ người nghe (non-patronizing precision).",
                "lessons": [
                    {
                        "slug": "en-c2-u9-l1-register-calibration-idioms-vocab",
                        "title": "Bài 9.1: Từ vựng Điều tiết Thanh ghi & Truyền thông Chuyên gia (esoteric, demystify, patronizing, vernacular, distill, accessible)",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 6 mục từ bậc C2 về truyền thông liên đối tượng (esoteric, demystify, patronizing, vernacular, distill, simplistic vs. accessible) đúng sắc thái chuyên gia.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt ranh giới vàng của chuyên gia C2: 'demystify & distill esoteric concepts' (giải mã và chưng cất tinh tủy trong sáng) vs. 'patronizing oversimplification' (đơn giản hóa kiểu kẻ cả bề trên làm sai lệch bản chất).",
                                "Sử dụng chuẩn xác: esoteric, demystify, patronizing, vernacular, distill, accessible (vs. simplistic!).",
                            ],
                            "introduction": "Nhiều người mới lên C1 chỉ biết một chiều: biến câu bình thường thành câu học thuật thật kêu. Nhưng dấu ấn đích thực của bậc C2 là khả năng đi hai chiều tự do: vừa viết được điều khoản kỹ thuật cho chuyên gia đầu ngành, vừa bước ra giải thích chính cơ chế đó cho công chúng phổ thông bằng ngôn ngữ trong trẻo mà không bao giờ mang giọng kẻ cả ('patronizing') hay làm méo mó khoa học ('simplistic').",
                            "vocabulary": [
                                {
                                    "word": "esoteric",
                                    "reading": "/ˌes.əˈter.ɪk/",
                                    "pos": "adjective",
                                    "meaning": "thâm sâu bí hiểm, chỉ một nhóm nhỏ chuyên gia nội bộ mới hiểu được",
                                    "example": "Left in esoteric actuarial notation, pension solvency risks rarely register with voters.",
                                    "example_vi": "Nếu cứ để nguyên dưới dạng ký hiệu định phí bảo hiểm chuyên sâu bí hiểm, các rủi ro thanh khoản hưu trí hiếm khi nào chạm tới nhận thức của cử tri.",
                                    "collocations": ["esoteric jargon/debates", "seemingly esoteric"],
                                    "context": "Trung tính hơn 'turgid': một công thức vật lý lượng tử tự thân nó là 'esoteric' (chuyên biệt hẹp), chưa chắc do người viết dở.",
                                    "common_mistake": "Nhầm với 'exotic' (kỳ lạ ngoại lai).",
                                },
                                {
                                    "word": "demystify",
                                    "reading": "/diːˈmɪs.tə.faɪ/",
                                    "pos": "verb",
                                    "meaning": "giải mã sự bí ẩn, làm cho một chủ đề phức tạp trở nên dễ hiểu và bớt đáng sợ mà vẫn giữ đúng bản chất",
                                    "example": "Great science communicators demystify statistical uncertainty without promising false certainty.",
                                    "example_vi": "Những nhà truyền thông khoa học lớn giải mã độ bất định thống kê cho dễ hiểu mà không hề hứa hẹn sự chắc chắn giả tạo.",
                                    "collocations": ["demystify complex regulation", "demystification (noun)"],
                                    "context": "Đối cực trực tiếp của 'obfuscate / mystify'!",
                                    "common_mistake": "Thêm giới từ 'demystify about AI' -> ngoại động từ trực tiếp: 'demystify AI'.",
                                },
                                {
                                    "word": "patronizing",
                                    "reading": "/ˈpeɪ.trə.naɪ.zɪŋ/",
                                    "pos": "adjective",
                                    "meaning": "mang thái độ bề trên, kẻ cả (tỏ ra tử tế giải thích nhưng ngầm coi thường trí tuệ người nghe)",
                                    "example": "Patients resent patronizing reassurances that brush aside legitimate side-effect questions.",
                                    "example_vi": "Bệnh nhân rất ác cảm với những lời trấn an kiểu bề trên gạt phắt đi các câu hỏi chính đáng về tác dụng phụ.",
                                    "collocations": ["a patronizing tone", "sound patronizing", "condescending and patronizing"],
                                    "context": "Cái bẫy lớn nhất khi chuyên gia nói chuyện với người ngoại đạo: dùng ẩn dụ trẻ con quá lố khiến giọng văn trở nên 'patronizing'!",
                                    "common_mistake": "Nhầm với danh từ 'patron' (nhà bảo trợ nghệ thuật / khách quen — mang nghĩa tốt!).",
                                },
                                {
                                    "word": "distill",
                                    "reading": "/dɪˈstɪl/",
                                    "pos": "verb",
                                    "meaning": "chưng cất, gạn lọc lấy phần tinh túy cốt lõi nhất từ một khối dữ liệu hoặc lý thuyết đồ sộ",
                                    "example": "The briefing distills four hundred pages of appellate jurisprudence into three operational principles.",
                                    "example_vi": "Bản tóm lược chưng cất bốn trăm trang án lệ phúc thẩm thành ba nguyên tắc vận hành cốt lõi.",
                                    "collocations": ["distill [mass] into [essence]", "finely distilled insight"],
                                    "context": "Sâu sắc hơn 'shorten': 'shorten' chỉ là cắt ngắn, còn 'distill' giữ nguyên nồng độ tinh chất cao nhất!",
                                    "common_mistake": "Dùng sai giới từ 'distill from X to Y' khi thiếu tân ngữ -> chuẩn là 'distill [bulk X] into [core Y]' hoặc 'distill [essence Y] from [bulk X]'.",
                                },
                                {
                                    "word": "vernacular",
                                    "reading": "/vɚˈnæk.jə.lɚ/",
                                    "pos": "noun / adjective",
                                    "meaning": "ngôn ngữ đời thường bản địa của công chúng (hoặc ngôn ngữ riêng của một cộng đồng nghề nghiệp)",
                                    "example": "Translating bond-yield inversions into everyday vernacular requires concrete mortgage analogies.",
                                    "example_vi": "Chuyển ngữ hiện tượng đảo ngược đường cong lợi suất trái phiếu sang ngôn ngữ đời thường đòi hỏi những phép loại suy khoản vay mua nhà cụ thể.",
                                    "collocations": ["everyday/popular vernacular", "in the vernacular"],
                                    "context": "Từ lịch lãm bậc C2 thay cho 'normal people's words'.",
                                    "common_mistake": "Dùng 'vernacular' như đồng nghĩa của 'vulgar slang' (tiếng lóng thô tục); 'vernacular' là tiếng nói tự nhiên đời sống của cộng đồng.",
                                },
                                {
                                    "word": "simplistic (vs. simple / accessible)",
                                    "reading": "/sɪmˈplɪs.tɪk/",
                                    "pos": "adjective",
                                    "meaning": "đơn giản hóa quá mức đến độ sai lệch, bỏ sót các biến số thiết yếu (LUÔN MANG SẮC THÁI PHÊ PHÁN!)",
                                    "example": "Accessible exposition clarifies reality; simplistic slogans distort it.",
                                    "example_vi": "Lời trình bày dễ tiếp cận giúp làm sáng tỏ thực tại; còn khẩu hiệu đơn giản hóa thô thiển lại bóp méo thực tại.",
                                    "collocations": ["overly/dangerously simplistic", "a simplistic caricature"],
                                    "context": "Cặp Semantic Prosody sống còn bậc C2: 'simple / lucid / accessible' = lời KHEN; 'simplistic' = lời CHÊ (tương đương 'reductive')!",
                                    "common_mistake": "Viết lời khen 'The professor gave a wonderfully simplistic lecture!' (Vô tình chê bài giảng của giáo sư nông cạn ngây ngô!).",
                                    "confusable_with": "simple / accessible (giản dị, sáng rõ dễ tiếp cận — lời khen)",
                                },
                            ],
                            "guided_practice": {
                                "title": "Tránh tai nạn Semantic Prosody giữa 'simple / accessible' và 'simplistic'",
                                "steps": [
                                    "Sửa câu khen bị hớ: 'Her book offers a simplistic, patronizing guide for lay readers.' -> 'Her book distills esoteric monetary theory into lucid, accessible prose without ever sounding patronizing.'",
                                    "Kiểm tra cấu trúc 'distill': 'distill 300 pages INTO 3 rules' vs. 'distill 3 rules FROM 300 pages'.",
                                ],
                                "worked_example": "Demystifying esoteric science requires distilling mechanisms into crisp vernacular—accessible to lay citizens, never patronizing or simplistic.",
                            },
                            "independent_practice": {
                                "title": "Viết tuyên ngôn 3 câu về Truyền thông Chuyên gia có Trách nhiệm",
                                "task": "Viết 3 câu định nghĩa thế nào là một chuyên gia tư vấn/bác sĩ/nhà khoa học giao tiếp giỏi với công chúng, bắt buộc dùng 'esoteric', 'demystify' hoặc 'distill', 'patronizing', và cặp đối lập 'accessible vs. simplistic'.",
                                "self_check": [
                                    "Đảm bảo 'simplistic' chỉ dùng cho chiều phê phán.",
                                    "Đúng giới từ 'distill A into B'.",
                                ],
                            },
                            "summary": [
                                "Chuyên gia bậc C2 làm chủ nghệ thuật giải mã tri thức: demystify & distill esoteric concepts into lucid vernacular — accessible without being simplistic or patronizing.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp hiểu biết về Semantic Prosody (Unit 1) với triết lý minh triết 'lucid precision' (Unit 5).",
                                "next": "Học cơ chế Ngữ pháp Điều biến Thanh ghi (Syntactic Register Modulation) qua 3 đối tượng ở Bài 9.2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U9.1] Câu nào sử dụng tính từ 'simplistic' ĐÚNG chuẩn Semantic Prosody của tiếng Anh C2?",
                                [
                                    "While the primer is admirably accessible to non-lawyers, it avoids simplistic formulas that ignore statutory exceptions.",
                                    "Students praised the Nobel laureate for her wonderfully simplistic and patronizing explanation of black holes.",
                                    "Our engineering team designed a simplistic, rock-solid failover protocol with zero flaws.",
                                    "To make the contract clearer, counsel rewrote it in esoteric, simplistic clarity.",
                                ],
                                "While the primer is admirably accessible to non-lawyers, it avoids simplistic formulas that ignore statutory exceptions.",
                                "'accessible' là lời khen (dễ tiếp cận, sáng rõ), còn 'simplistic' LUÔN mang nghĩa phê phán (= đơn giản hóa nông cạn làm sai bản chất).",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C2 U9.1] Điền động từ C2 (9 chữ cái, trái nghĩa với 'obfuscate/mystify', mang nghĩa 'giải mã cho dễ hiểu mà vẫn đúng bản chất'): 'Interactive court guides help ___ appellate procedures for self-represented litigants.'",
                                ["demystify"],
                                "'demystify [complex system]' = xóa bỏ vẻ bí hiểm khó hiểu của một quy trình chuyên môn.",
                                hint="Động từ 9 chữ cái bắt đầu bằng 'demyst...'",
                            ),
                            _match(
                                "[C2 U9.1] Nối từ vựng điều tiết thanh ghi C2 với định nghĩa chính xác:",
                                {
                                    "esoteric": "chuyên sâu bí hiểm, chỉ giới chuyên môn hẹp mới nắm được",
                                    "patronizing": "mang giọng điệu kẻ cả bề trên, ngầm coi thường trí tuệ người nghe",
                                    "distill": "chưng cất, gạn lọc lấy tinh chất cốt lõi từ khối tài liệu đồ sộ",
                                    "vernacular": "ngôn ngữ đời thường tự nhiên của cộng đồng công chúng",
                                },
                                "Bốn khái niệm nền tảng giúp đánh giá và điều khiển hoạt động chuyển dịch thanh ghi bậc C2.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u9-l2-cross-register-syntactic-modulation",
                        "title": "Bài 9.2: Cơ chế Ngữ pháp Chuyển dịch Thanh ghi — Điều biến Mật độ Danh từ & Tác nhân",
                        "skill_focus": "grammar",
                        "objective": "Điều biến có chủ đích 4 tham số cú pháp (Lexical Density, Nominalization vs. Verb Clauses, Impersonal Subjunctive vs. Concrete Analogy, Sentence Length Cadence) để dịch cùng một mệnh đề chuyên môn sang 3 thanh ghi C2 khác nhau.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Nắm vững quy tắc chuyển đổi giữa 3 thanh ghi đỉnh cao C2: (1) Statutory / Specialist Peer Register (mật độ danh từ cao, Mandative Subjunctive, điều kiện đảo ngữ nén), (2) Public Intellectual Editorial Register (động từ chủ động giàu hình tượng, Resumptive Modifiers, Antithesis), và (3) High-Stakes Oral Consultation Register (câu ngắn – vừa đan xen, chủ ngữ con người trực diện 'we/you', rẽ nhánh 'if so / if not').",
                                "Bảo toàn 100% điều kiện biên và độ chính xác sự thật qua cả ba bản dịch nội ngữ (intralingual translation).",
                            ],
                            "introduction": "Nhà ngôn ngữ học Michael Halliday chỉ ra rằng sự khác biệt giữa một bài báo khoa học chuyên sâu và một bài thuyết trình công chúng xuất sắc không nằm ở chỗ 'bỏ bớt sự thật', mà nằm ở tỷ lệ đóng gói ngữ pháp (grammatical metaphor): văn bản chuyên gia nén quá trình vào Cụm Danh từ ('post-administration anaphylactic latency'), còn diễn ngôn công chúng mở khóa nó trở lại thành Mệnh đề Động từ có chủ thể ('how many minutes after a shot a severe allergic reaction can appear')!",
                            "grammar": [
                                {
                                    "title": "1. Intralingual Unpacking & Repacking (Nén Danh từ <-> Mở Mệnh đề Động từ C2)",
                                    "formula": "Specialist Packing (High Nominal Density): [Complex Noun Phrase Subject] + [Relational Verb: entails / necessitates / correlates with] + [Nominalized Object]  <->  Public Unpacking (High Clausal Clarity): When [Human Actor] + [Active Verb], [Concrete Mechanism] + [Modal + Consequence]—unless [Safeguard Clause].",
                                    "usage": "Khi viết cho đồng nghiệp chuyên ngành/luật sư, nén danh từ giúp truyền tải định nghĩa chuẩn trong 1 dòng. Khi viết/nói cho bệnh nhân, cử tri hoặc hội đồng đa ngành, 'mở gói' (unpacking) cụm danh từ 6 từ thành mệnh đề 'When / How / Unless' giúp người nghe nắm trọn cơ chế nhân quả ngay lần nghe đầu tiên.",
                                    "examples": [
                                        "Register 1 (Statutory/Clinical Protocol): Protocol 6 stipulates that post-infusion observation not be terminated prior to thirty minutes, lest delayed biphasic anaphylaxis compromise airway patency.",
                                        "Register 2 (Public Intellectual Essay): Because a second wave of severe allergy can flare up quietly half an hour after treatment—a rebound known as biphasic anaphylaxis—clinics keep patients under watchful care long after initial symptoms fade.",
                                        "Register 3 (Clinician-to-Patient Consultation): Even after your breathing feels normal, we ask you to rest here for thirty minutes. Very occasionally, an allergic reaction rebounds in a quiet second wave; staying nearby ensures we can treat it instantly if it does.",
                                    ],
                                    "common_mistakes": [
                                        "Hạ thanh ghi sai cách thành văn nói cẩu thả mất thông tin ('Just wait a bit cuz allergies are weird' -> đánh mất mốc 30 phút và cơ chế sóng thứ hai!).",
                                        "Giữ nguyên văn phong Register 1 đọc cho bệnh nhân đang lo lắng khiến người nghe hoảng sợ hoặc không hiểu lý do phải chờ.",
                                    ],
                                },
                                {
                                    "title": "2. Điều chỉnh Khoảng cách Ngôi & Tình thái (Pronoun & Modality Calibration)",
                                    "formula": "Statutory: Third-person impersonal + Mandative ('that the operator notify...')  |  Public Essay: Inclusive 'we / citizens' + Epistemic/Rhetorical framing  |  Oral Advisory: Direct 'you / our team' + Reassuring conditional pro-forms ('if it does / should that happen')",
                                    "usage": "Chuyển đổi ngôi xưng và tình thái đồng bộ với cú pháp để tạo sự thấu cảm đúng vai giao tiếp mà vẫn chuẩn mực.",
                                    "examples": [
                                        "Notice 'if it does' in Register 3 above: C2 verbal substitution sounds natural and calm in spoken consultation while retaining complete logical precision.",
                                    ],
                                    "common_mistakes": [
                                        "Trộn lẫn thanh ghi nửa vời (Register Clash): mở câu bằng 'Hey folks,' rồi kết câu bằng 'lest biphasic anaphylaxis compromise patency'!",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Đối chiếu Bảo toàn Sự thật (Invariance Check) qua 3 Thanh ghi",
                                "steps": [
                                    "Kiểm tra cả 3 câu ví dụ (Register 1, 2, 3) ở trên: cả 3 bản có giữ nguyên đủ 3 dữ kiện cốt lõi (1: mốc chờ 30 phút, 2: nguy cơ phản ứng dị ứng đợt hai xuất hiện muộn, 3: mục đích can thiệp kịp thời) không? -> CÓ 100%!",
                                    "Chỉ ra lỗi Register Clash trong câu: 'Pursuant to statutory liquidity mandates, banks kinda went broke.' -> Sửa đồng nhất về Register 2.",
                                ],
                                "worked_example": "Same truth, three tailored syntactic costumes: Nominalized Subjunctive (Law) <-> Resumptive Active Prose (Essay) <-> Direct Clausal Empathy (Consultation).",
                            },
                            "independent_practice": {
                                "title": "Dịch nội ngữ 1 quy tắc chuyên môn sang 3 Thanh ghi C2",
                                "task": "Chọn 1 nguyên lý kỹ thuật/tài chính/y khoa (ví dụ: xác thực hai yếu tố chống đánh cắp phiên đăng nhập, hoặc kháng kháng sinh khi bỏ liều giữa chừng), viết đúng 3 phiên bản (1 câu Luật/Chuyên gia, 1 câu Báo chí Trí thức, 1–2 câu Tư vấn Trực tiếp).",
                                "self_check": [
                                    "Cả 3 bản giữ nguyên chính xác cơ chế nhân quả (0% sai lệch khoa học).",
                                    "0 lỗi Register Clash (không pha tiếng lóng vào bản chuyên gia, không bê thuật ngữ sống sượng không giải thích vào bản tư vấn).",
                                ],
                            },
                            "summary": [
                                "Đỉnh cao linh hoạt bậc C2 là dịch nội ngữ (intralingual translation): nén thành danh từ hóa/giả định cho giới chuyên môn và mở khóa thành mệnh đề động từ sáng rõ cho công chúng mà bảo toàn 100% chân lý khoa học.",
                            ],
                            "knowledge_connection": {
                                "previous": "Đưa bộ từ vựng điều tiết thanh ghi ở Bài 9.1 vào quy trình biến đổi cú pháp hệ thống.",
                                "next": "Đọc bộ văn bản tam liên (Tri-Register Triptych) về công nghệ chỉnh sửa gen và an toàn sinh học ở Bài 9.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U9.2] Khi chuyển câu chuyên môn 'Sub-therapeutic antibiotic termination selects for resistant surviving pathogens' sang thanh ghi tư vấn bệnh nhân chuẩn C2 (sáng rõ, tôn trọng, không kẻ cả và giữ nguyên cơ chế khoa học), phương án nào tốt nhất?",
                                [
                                    "Stopping antibiotics early once you feel better leaves the hardiest bacteria alive to multiply, making a relapse far harder to treat—so finishing the full course is essential.",
                                    "Just take all your little pills like a good patient because doctors always know best and sneaky bacteria are super mean bugs that come right back!",
                                    "Pursuant to hospital antimicrobial stewardship guidelines, any premature sub-therapeutic termination on your part remains clinically untenable and non-compliant.",
                                    "Antibiotics sometimes stop working well over time, so you might want to finish most of the prescription bottle whenever it feels reasonably convenient for you.",
                                ],
                                "Stopping antibiotics early once you feel better leaves the hardiest bacteria alive to multiply, making a relapse far harder to treat—so finishing the full course is essential.",
                                "Câu A mở gói danh từ hóa thành cơ chế nhân quả dễ hiểu ('leaves the hardiest bacteria alive to multiply'), tôn trọng trí tuệ bệnh nhân (không kẻ cả trẻ con như câu B, không cứng nhắc kệch cỡm như câu C, không làm mất độ chính xác như câu D).",
                                "grammar_practice",
                            ),
                            _mcq(
                                "[C2 U9.2] Lỗi phong cách nào xuất hiện trong câu: 'Pursuant to Article 19 of the sovereign clearing charter, defaulting brokers basically got totally wiped out'?",
                                [
                                    "Register clash (Xung đột thanh ghi gay gắt giữa cụm mở đầu pháp chế cực trang trọng và cụm vị ngữ tiếng lóng suồng sã).",
                                    "Dangling participle (Lỗi phân từ treo mở đầu câu không khớp với chủ ngữ thực hiện hành động ở mệnh đề chính phía sau).",
                                    "Double negative (Lỗi dùng hai yếu tố phủ định chồng chéo trong cùng một mệnh đề làm sai lệch nghĩa phủ định chuẩn).",
                                    "Missing finite verb (Lỗi câu mảnh thiếu động từ chính được chia thì tương ứng với chủ ngữ pháp chế đứng đầu câu).",
                                ],
                                "Register clash (Xung đột thanh ghi gay gắt giữa cụm mở đầu pháp chế cực trang trọng và cụm vị ngữ tiếng lóng suồng sã).",
                                "Ghép 'Pursuant to Article 19 of the sovereign clearing charter' (thanh ghi hiến chương C2) với 'basically got totally wiped out' (văn nói suồng sã) gây gãy thanh ghi nghiêm trọng.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C2 U9.2] Điền động từ C2 (8 chữ cái, chia ngôi thứ 3 số ít từ động từ gốc 7 chữ cái ở Bài 9.1) mô tả hành động 'chưng cất/gạn lọc khối văn bản chuyên môn dày thành nguyên lý cốt lõi sáng rõ': 'The patient leaflet ___ eighty pages of oncology trial data into four lucid questions.'",
                                ["distills", "distilled"],
                                "'distill(s) [bulk] into [core]' = chưng cất khối tài liệu chuyên sâu thành cốt lõi tinh gọn.",
                                hint="Động từ bắt đầu bằng 'distill...'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u9-l3-tri-register-triptych-reading",
                        "title": "Bài 9.3: Đọc sâu Đối chiếu Ba Thanh ghi — One Algorithmic Grid Fault, Three Voices",
                        "skill_focus": "reading",
                        "objective": "Đọc và đối chiếu bộ ba văn bản bậc C2 (~300 từ) viết về cùng một sự cố điều độ lưới điện tái tạo dưới 3 thanh ghi (Biên bản Kỹ thuật Pháp quy, Xã luận Báo chí Trí thức, và Thông cáo Hội đồng Đô thị gửi Cư dân).",
                        "estimated_minutes": 27,
                        "content": {
                            "learning_objectives": [
                                "So sánh mật độ từ vựng, cấu trúc mệnh đề và chiến lược xây dựng lòng tin giữa ba thể loại diễn ngôn C2.",
                                "Xác minh cách cả ba văn bản giữ nguyên 100% chuỗi nhân quả kỹ thuật dù thay đổi hoàn toàn diện mạo câu chữ.",
                            ],
                            "introduction": "Bài đọc độc đáo này đặt ba văn bản C2 song song nhau như ba bức tranh tam liên (triptych) cùng khắc họa một sự kiện kỹ thuật duy nhất. Hãy quan sát cách một cây bút bậc thầy thay đổi 'trang phục cú pháp' cho từng khán phòng mà không sai lệch một ly sự thật.",
                            "reading": {
                                "title": "A Study in Register Agility: The April Grid Frequency Dip",
                                "passage": (
                                    "Text A — Regulatory Incident Filing (Specialist Peer Register):\n"
                                    "Inverter telemetry having confirmed a 0.6-hertz frequency excursion following cloud-induced photovoltaic ramping, legacy relay settings prematurely tripped three regional interconnectors. "
                                    "Commission Order 12C stipulates that distributed solar inverters be reprogrammed with ride-through damping curves prior to June 1, lest synchronized disconnections cascade into wider load shedding.\n\n"
                                    "Text B — Public Intellectual Column (Educated General Register):\n"
                                    "April's forty-minute blackout owed nothing to a shortage of clean energy and everything to twentieth-century tripwires governing a twenty-first-century grid. "
                                    "When fast-moving storm clouds dimmed solar rooftops across the valley, older safety relays mistook a brief voltage wobble for a catastrophic fault—disconnecting three healthy power lines in an excess of mechanical caution. "
                                    "Updating inverter software so panels 'ride through' fleeting dips, rather than stampeding offline together, turns brittle green grids resilient.\n\n"
                                    "Text C — Municipal Utility Notice to Households (Civic Consultation Register):\n"
                                    "Why did power go out for forty minutes on Tuesday afternoon, and how are we preventing a repeat? "
                                    "Sudden cloud cover briefly lowered rooftop solar output; older protective switches reacted too sensitively and shut off three main lines to guard equipment. "
                                    "At no point was the grid short of electricity. "
                                    "Over the next six weeks, our engineers are updating inverter software remotely—at zero cost to homeowners—so local panels stay smoothly connected during brief weather swings."
                                ),
                                "translation": (
                                    "Văn bản A — Hồ sơ Báo cáo Sự cố Pháp quy (Thanh ghi Chuyên gia Đồng cấp):\n"
                                    "Sau khi dữ liệu đo đạc biến tần xác nhận độ lệch tần số 0,6 hertz tiếp sau cú sụt giảm công suất quang điện do mây che, thông số rơ-le thế hệ cũ đã ngắt sớm ba tuyến liên kết vùng. "
                                    "Lệnh 12C của Ủy ban quy định các bộ biến tần điện mặt trời phân tán phải được lập trình lại đường cong giảm chấn vượt sụt áp trước ngày 1 tháng 6, kẻo các pha ngắt kết nối đồng loạt lan truyền thành cắt điện phụ tải diện rộng.\n\n"
                                    "Văn bản B — Chuyên mục Báo chí Trí thức (Thanh ghi Độc giả Phổ thông Có Học thức):\n"
                                    "Sự cố mất điện bốn mươi phút hồi tháng Tư chẳng hề bắt nguồn từ sự thiếu hụt năng lượng sạch, mà hoàn toàn do những sợi dây bẫy thế kỷ hai mươi đang điều khiển lưới điện thế kỷ hai mươi mốt. "
                                    "Khi mây dông di chuyển nhanh làm dịu nắng trên các mái nhà điện mặt trời khắp thung lũng, các rơ-le an toàn đời cũ đã nhầm một nhịp chao đảo điện áp thoáng qua với sự cố nghiêm trọng—ngắt luôn ba đường dây khỏe mạnh vì sự cẩn trọng cơ học thái quá. "
                                    "Cập nhật phần mềm biến tần để tấm pin 'vượt êm' qua những nhịp sụt ngắn, thay vì giẫm đạp lên nhau ngắt mạng cùng lúc, sẽ biến lưới điện xanh giòn dễ vỡ thành dẻo dai bền bỉ.\n\n"
                                    "Văn bản C — Thông báo Điện lực Đô thị gửi Hộ Gia đình (Thanh ghi Giao tiếp Công dân):\n"
                                    "Vì sao điện bị mất bốn mươi phút vào chiều thứ Ba, và chúng tôi đang làm gì để ngăn sự cố lặp lại? "
                                    "Mây dày đột ngột đã làm giảm nhanh sản lượng điện mặt trời áp mái; các công tắc bảo vệ đời cũ phản ứng quá nhạy nên đã ngắt ba tuyến dây chính để bảo vệ thiết bị. "
                                    "Lưới điện hoàn toàn không lúc nào bị thiếu nguồn điện. "
                                    "Trong sáu tuần tới, kỹ sư của chúng tôi sẽ cập nhật phần mềm biến tần từ xa—hoàn toàn miễn phí cho chủ nhà—để các tấm pin duy trì kết nối êm ái qua những biến động thời tiết ngắn."
                                ),
                                "strategy_tips": [
                                    "So sánh cách 3 văn bản diễn đạt CÙNG MỘT KHÁI NIỆM KỸ THUẬT ('ride-through damping curves / lest synchronized disconnections cascade'): Text A dùng Nominative Absolute + Mandative Subjunctive + 'lest'; Text B dùng Antithesis thế kỷ 20/21 + ẩn dụ sinh động ('excess of mechanical caution', 'stampeding offline together'); Text C mở đầu bằng câu hỏi trực tiếp của người dân, đảo ngữ trấn an ('At no point was the grid short...') và thông tin thiết thực ('at zero cost to homeowners').",
                                    "Để ý Text C hoàn toàn KHÔNG hề 'patronizing' hay 'simplistic': nó vẫn giải thích trung thực nguyên nhân rơ-le quá nhạy chứ không nói dối hay đổ lỗi cho thời tiết!",
                                ],
                                "key_vocabulary": [
                                    {"word": "frequency excursion / load shedding", "meaning": "độ lệch tần số khỏi ngưỡng chuẩn / sa thải phụ tải (cắt điện luân phiên bảo vệ lưới)"},
                                    {"word": "ride-through capability", "meaning": "khả năng duy trì bám lưới vượt qua nhịp sụt áp/tần số thoáng qua"},
                                    {"word": "an excess of mechanical caution", "meaning": "sự cẩn trọng máy móc thái quá (cách diễn đạt giàu hình ảnh của Text B)"},
                                    {"word": "stampeding offline together", "meaning": "ẩn dụ sinh động chỉ hàng loạt biến tần hoảng loạn ngắt mạng đồng loạt"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Lập bảng đối chiếu Cú pháp & Nhu cầu Người đọc của Text A, B, C",
                                "steps": [
                                    "Vì sao chi tiết '0.6-hertz frequency excursion' bắt buộc có ở Text A nhưng lại được chuyển thành 'a brief voltage/frequency wobble' ở Text B và lược bỏ số hertz ở Text C?",
                                    "Ngược lại, chi tiết 'at zero cost to homeowners' ở Text C vì sao lại tối quan trọng với hộ gia đình nhưng không cần nằm trong Text A?",
                                ],
                                "worked_example": "Register agility = matching information granularity and syntactic packaging to what each audience must DECIDE or DO next.",
                            },
                            "independent_practice": {
                                "title": "Thử tài chuyển dịch Text A sang Text B/C cho một lĩnh vực khác (90–110 từ)",
                                "task": "Cho câu pháp quy y tế (Text A): 'Guideline 4B stipulates that pediatric antipyretic dosing be calculated strictly by kilogram body mass rather than chronological age, lest age-band approximations induce hepatotoxicity.' Hãy viết bản Text C (2–3 câu hướng dẫn phụ huynh tại nhà thuốc) sáng rõ, ân cần, không kẻ cả và giữ nguyên 100% cảnh báo an toàn gan.",
                                "self_check": [
                                    "Giải thích rõ vì sao tính liều thuốc hạ sốt theo cân nặng an toàn hơn theo tuổi (trẻ cùng tuổi có thể nặng nhẹ rất khác nhau -> tránh quá liều hại gan).",
                                    "Không dùng từ 'hepatotoxicity' sống sượng mà không dịch sang 'liver damage / strain on the liver'.",
                                ],
                            },
                            "summary": [
                                "Sự tinh thông thanh ghi bậc C2 lựa chọn độ chi tiết thông số, mật độ danh từ hóa và ẩn dụ dựa trên quyết định thực tiễn của từng nhóm độc giả mà không đánh đổi tính trung thực nhân quả.",
                            ],
                            "knowledge_connection": {
                                "previous": "Minh họa toàn diện lý thuyết Unpacking & Register Modulation của Bài 9.1–9.2.",
                                "next": "Luyện nghe một Chuyên gia Dịch tễ Trưởng chuyển đổi thanh ghi trực tiếp ngay trong cùng một buổi họp báo ở Bài 9.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U9.3] Cả ba văn bản A, B và C—dù khác biệt hoàn toàn về thanh ghi và cấu trúc câu—đều thống nhất bảo toàn nguyên nhân kỹ thuật cốt lõi nào của sự cố mất điện?",
                                [
                                    "Mây che đột ngột làm giảm nhanh điện mặt trời, khiến các rơ-le bảo vệ đời cũ phản ứng quá nhạy và tự ngắt sớm ba đường dây liên kết dù tổng nguồn điện không thiếu.",
                                    "Khu vực thung lũng bị thiếu hụt nghiêm trọng tổng công suất phát điện năng lượng sạch suốt sáu tuần mùa xuân do thời tiết âm u kéo dài bất thường.",
                                    "Các hộ gia đình lắp đặt điện mặt trời áp mái đồng loạt từ chối đóng phí nâng cấp phần mềm biến tần từ xa theo lệnh điều độ của thành phố.",
                                    "Một cơn giông sét mạnh đánh gãy đổ hoàn toàn ba tuyến cáp truyền tải cao thế liên vùng khiến toàn bộ mạng lưới buộc phải ngừng vận hành khẩn cấp.",
                                ],
                                "Mây che đột ngột làm giảm nhanh điện mặt trời, khiến các rơ-le bảo vệ đời cũ phản ứng quá nhạy và tự ngắt sớm ba đường dây liên kết dù tổng nguồn điện không thiếu.",
                                "Tính bất biến của sự thật khoa học được bảo toàn 100% qua cả 3 thanh ghi (prematurely tripped relays / excess of mechanical caution / switches reacted too sensitively).",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C2 U9.3] Thủ pháp tu từ nào giúp Văn bản B (Chuyên mục Báo chí Trí thức) truyền tải khái niệm kỹ thuật khô khan một cách hấp dẫn và sắc sảo cho độc giả phổ thông có học thức?",
                                [
                                    "Phép đối ngẫu Antithesis ('owed nothing to... and everything to twentieth-century tripwires governing a twenty-first-century grid') kết hợp ẩn dụ sinh động ('stampeding offline together').",
                                    "Liệt kê chi tiết toàn bộ thông số biên độ tần số và mã lệnh điều khiển đường cong giảm chấn của bộ biến tần bằng hệ ký hiệu kỹ thuật thuần túy.",
                                    "Sử dụng dày đặc tiếng lóng đời thường tuổi thiếu niên kèm lời trấn an giản lược để bỏ qua hoàn toàn cơ chế hoạt động của các rơ-le bảo vệ.",
                                    "Viết toàn bộ cột báo bằng chuỗi câu bị động khuyết chủ thể và cụm danh từ hóa pháp quy nhằm làm mờ đi nguyên nhân kỹ thuật của sự cố mất điện.",
                                ],
                                "Phép đối ngẫu Antithesis ('owed nothing to... and everything to twentieth-century tripwires governing a twenty-first-century grid') kết hợp ẩn dụ sinh động ('stampeding offline together').",
                                "Text B dùng Antithesis sắc nét và hình ảnh hóa hành vi ngắt đồng loạt ('stampeding offline together') giúp độc giả nắm ngay bản chất vật lý của lưới điện.",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C2 U9.3] Đúng hay Sai: Văn bản C (Thông báo gửi hộ gia đình) là một ví dụ của lối viết 'simplistic and patronizing' vì đã che giấu sự thật về lỗi công tắc bảo vệ.",
                                False,
                                "Sai — Văn bản C là mẫu mực của 'accessible, non-patronizing clarity': giải thích trung thực cơ chế công tắc quá nhạy, khẳng định rõ lưới không thiếu điện ('At no point was the grid short...') và nêu rõ hành động khắc phục miễn phí cho dân.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u9-l4-audience-shifting-briefing-listening",
                        "title": "Bài 9.4: Luyện nghe Chuyển đổi Thanh ghi Tức thì — Peer Inquiry vs. Public Broadcast",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu cách một nhà khoa học trưởng bậc C2 trả lời câu hỏi chuyên sâu bằng thuật ngữ chuẩn xác với đồng nghiệp ủy ban, rồi lập tức chuyển sang thanh ghi đời thường trong sáng khi phóng viên truyền hình xin lời giải thích cho người dân.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Nhận diện sự chuyển pha tức thì về cú pháp và từ vựng giữa hai lượt trả lời liên tiếp của cùng một diễn giả.",
                                "Học cách dùng phép loại suy đời sống ('like testing city soup from one ladle at the water plant') mà vẫn đi kèm giới hạn khoa học trung thực.",
                            ],
                            "introduction": "Trong thực tế lãnh đạo chuyên môn, bạn thường ngồi trước một căn phòng hỗn hợp gồm cả nhà khoa học thẩm định lẫn phóng viên đại chúng. Năng lực chuyển mã thanh ghi (code-switching across registers) ngay giữa hai câu hỏi liên tiếp là minh chứng sống động nhất của trình độ C2.",
                            "listening": _c2_listening(
                                scenario="Họp báo công bố Hệ thống Giám sát Dịch tễ Nước thải Đô thị, nơi Tiến sĩ trưởng dự án (Dr. Linnea Holm) lần lượt trả lời một giáo sư vi sinh học và một phóng viên truyền hình địa phương.",
                                transcript=(
                                    "Prof. Patel (Advisory Scientist): Dr. Holm, heavy autumn rainfall dilutes municipal sewage lines. How have you prevented stormwater dilution from skewing viral RNA trendlines downward?\n"
                                    "Dr. Holm: Good afternoon, Vikram. Raw viral copy counts are normalized continuously against endogenous human fecal biomarkers—specifically pepper mild mottle virus—alongside flow-meter telemetry. Flow anomalies having been factored out mathematically, our seven-day rolling ratio reflects shedding per capita rather than pipe volume.\n"
                                    "TV Reporter: Dr. Holm, for viewers watching at home tonight—does this mean the city is testing individual houses, and how can dirty drain water warn hospitals before clinic tests do?\n"
                                    "Dr. Holm: Let me reassure everyone watching: at no point do we sample individual homes or identify any person. Samples are drawn only at main district treatment plants—think of it as tasting a single ladle from a neighborhood pot to check community spice levels. Because infected people shed harmless viral fragments days before feeling feverish enough to visit a clinic, rising plant signals give local hospitals a five-day head start to ready pediatric beds without intruding on anyone's privacy."
                                ),
                                transcript_vi=(
                                    "GS. Patel (Nhà khoa học Cố vấn): Thưa Tiến sĩ Holm, mưa lớn mùa thu làm loãng các đường cống thoát nước đô thị. Bà đã ngăn hiện tượng pha loãng do nước mưa làm lệch giảm đường xu hướng RNA vi-rút bằng cách nào?\n"
                                    "TS. Holm: Chào buổi chiều, Vikram. Số lượng bản sao vi-rút thô được chuẩn hóa liên tục theo các chỉ dấu sinh học nội sinh trong chất thải người—cụ thể là vi-rút đốm nhẹ ớt chuông—kết hợp cùng dữ liệu lưu lượng kế. Sau khi biến thiên lưu lượng đã được loại trừ về mặt toán học, tỷ số trượt bảy ngày của chúng tôi phản ánh lượng đào thải tính trên đầu người chứ không phụ thuộc thể tích nước trong ống.\n"
                                    "Phóng viên Truyền hình: Thưa Tiến sĩ Holm, dành cho khán giả đang xem truyền hình tối nay—điều này có nghĩa là thành phố đang xét nghiệm từng ngôi nhà riêng lẻ không, và làm sao nước cống lại cảnh báo được cho bệnh viện sớm hơn cả xét nghiệm tại phòng khám?\n"
                                    "TS. Holm: Xin được trấn an mọi khán giả đang theo dõi: không có bất kỳ thời điểm nào chúng tôi lấy mẫu từng hộ gia đình hay định danh bất kỳ cá nhân nào. Mẫu chỉ được lấy tại các nhà máy xử lý nước chính cấp quận—hãy hình dung nó giống như nếm một muôi nhỏ từ nồi súp chung của cả khu phố để biết độ đậm nhạt chung vậy. Bởi người nhiễm bệnh đã đào thải các mảnh vi-rút vô hại từ nhiều ngày trước khi thấy sốt đủ nặng để đi khám, tín hiệu tăng lên tại nhà máy giúp bệnh viện địa phương có lợi thế biết trước năm ngày để chuẩn bị giường nhi khoa mà không xâm phạm quyền riêng tư của bất kỳ ai."
                                ),
                                key_expressions=[
                                    "normalized continuously against endogenous biomarkers... Flow anomalies having been factored out... (Thanh ghi Khoa học Đồng cấp: bị động chuẩn xác + Nominative Absolute)",
                                    "at no point do we sample individual homes (Thanh ghi Công chúng: Đảo ngữ phủ định nhấn mạnh trấn an quyền riêng tư ngay câu đầu!)",
                                    "think of it as tasting a single ladle from a neighborhood pot (Phép loại suy đời thường giải mã 'pooled district sampling' không chút kẻ cả)",
                                    "give local hospitals a five-day head start to ready pediatric beds (Mở gói danh từ hóa thành lợi ích hành động cụ thể gần gũi)",
                                ],
                                listening_strategy="Quan sát cách Dr. Holm trả lời đúng câu hỏi riêng của từng đối tượng: với GS. Patel, bà nêu tên chính xác biomarker chuẩn hóa và Nominative Absolute; với khán giả truyền hình, bà trấn an nỗi sợ bị theo dõi nhà riêng trước tiên rồi mới giải thích cơ chế cảnh báo sớm 5 ngày.",
                            ),
                            "guided_practice": {
                                "title": "Phân tích kỹ thuật 'Empathy First, Analogy Second, Mechanism Third' khi nói trước công chúng",
                                "steps": [
                                    "Vì sao Dr. Holm dùng câu đảo ngữ 'at no point do we sample individual homes' làm câu ĐẦU TIÊN khi trả lời phóng viên truyền hình?",
                                    "Trong lượt trả lời chuyên gia cho GS. Patel, cụm Nominative Absolute nào đã nén gọn toàn bộ bước xử lý thống kê?",
                                ],
                                "worked_example": "Peer turn: 'Flow anomalies having been factored out mathematically,...' vs. Public turn: privacy reassurance -> ladle analogy -> 5-day hospital head start.",
                            },
                            "independent_practice": {
                                "title": "Thu âm đóng vai Chuyên gia Trả lời 2 Câu hỏi Liên tiếp (90 giây)",
                                "task": "Chọn một cải tiến chuyên môn (ví dụ: mã hóa đầu cuối tin nhắn hoặc hệ thống phanh tự động khẩn cấp), ghi âm 45 giây trả lời kỹ sư thẩm định (dùng 1 Nominative Absolute hoặc Mandative Subjunctive) nối tiếp 45 giây giải thích cho người tiêu dùng phổ thông (sáng rõ, dùng 1 phép loại suy tự nhiên, không patronizing).",
                                "self_check": [
                                    "Sự chuyển đổi giọng điệu giữa hai nửa 45 giây rõ nét nhưng cả hai đều đĩnh đạc, chuẩn xác.",
                                    "Không dùng thuật ngữ esoteric không giải thích ở nửa thứ hai.",
                                ],
                            },
                            "summary": [
                                "Chuyên gia bậc C2 không chỉ có một giọng văn 'cao siêu' duy nhất, mà sở hữu năng lực điều chỉnh thanh ghi tức thời theo nhu cầu nhận thức và mối bận tâm của người nghe.",
                            ],
                            "knowledge_connection": {
                                "previous": "Trải nghiệm bằng âm thanh sự linh hoạt đa thanh ghi đã phân tích ở Bài 9.2–9.3.",
                                "next": "Thực hành viết Hồ sơ Song Thanh ghi (Dual-Register Transformation Portfolio) ở Bài 9.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U9.4] Tiến sĩ Holm đã xử lý bài toán 'nước mưa mùa thu làm loãng mẫu nước thải' như thế nào trong câu trả lời chuyên môn cho Giáo sư Patel?",
                                [
                                    "Chuẩn hóa liên tục số lượng bản sao vi-rút theo chỉ dấu sinh học nội sinh của người (pepper mild mottle virus) kết hợp dữ liệu lưu lượng kế để phản ánh mức đào thải trên đầu người.",
                                    "Tạm ngừng toàn bộ hoạt động thu thập và phân tích mẫu giám sát dịch tễ nước thải trong suốt ba tháng mưa mùa thu để chờ nồng độ tự ổn định trở lại.",
                                    "Chuyển sang lắp đặt thiết bị lấy mẫu độc lập tại đường ống thoát nước riêng biệt của từng hộ gia đình nhằm loại trừ hoàn toàn lượng nước mưa mặt đường.",
                                    "Áp dụng hệ số nhân đôi cố định cho mọi kết quả xét nghiệm PCR trong phòng thí nghiệm mỗi khi trạm khí tượng ghi nhận lượng mưa vượt mức trung bình.",
                                ],
                                "Chuẩn hóa liên tục số lượng bản sao vi-rút theo chỉ dấu sinh học nội sinh của người (pepper mild mottle virus) kết hợp dữ liệu lưu lượng kế để phản ánh mức đào thải trên đầu người.",
                                "Lượt 1 nêu rõ: 'normalized continuously against endogenous human fecal biomarkers... alongside flow-meter telemetry. Flow anomalies having been factored out... reflects shedding per capita'.",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C2 U9.4] Điểm xuất sắc về mặt ngữ dụng bậc C2 trong lượt trả lời phóng viên truyền hình của Tiến sĩ Holm là gì?",
                                [
                                    "Trấn an dứt khoát mối lo quyền riêng tư ngay câu đầu ('at no point do we sample individual homes'), dùng phép loại suy nồi súp khu phố dễ hiểu và giải thích rõ lợi ích cảnh báo sớm 5 ngày cho bệnh viện.",
                                    "Đọc nguyên văn thuật ngữ 'endogenous pepper mild mottle virus normalization' kèm phương trình hiệu chuẩn lưu lượng để chứng minh uy tín khoa học trước khán giả truyền hình.",
                                    "Lịch sự từ chối giải thích cơ chế lấy mẫu vì cho rằng công chúng phổ thông chưa có đủ nền tảng vi sinh học môi trường để hiểu chính xác các ngưỡng thống kê.",
                                    "Trấn an người xem bằng lời hứa hẹn rằng hệ thống giám sát nước thải đô thị sẽ sớm thay thế hoàn toàn công tác xét nghiệm lâm sàng tại các bệnh viện địa phương.",
                                ],
                                "Trấn an dứt khoát mối lo quyền riêng tư ngay câu đầu ('at no point do we sample individual homes'), dùng phép loại suy nồi súp khu phố dễ hiểu và giải thích rõ lợi ích cảnh báo sớm 5 ngày cho bệnh viện.",
                                "Bà giải mã ('demystifies') quy trình vào ngôn ngữ gần gũi ('accessible vernacular') mà vẫn tôn trọng người nghe và giữ trọn độ chính xác nhân quả.",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C2 U9.4] Đúng hay Sai: Giám sát nước thải cảnh báo sớm được cho bệnh viện vì người nhiễm bệnh đã đào thải các mảnh vi-rút từ nhiều ngày trước khi có triệu chứng sốt đủ nặng để đi khám tại phòng khám.",
                                True,
                                "Đúng — TS. Holm giải thích rõ cơ chế thời gian này ở câu cuối cùng.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u9-l5-dual-register-transformation-production",
                        "title": "Bài 9.5: Thực hành Viết & Nói C2 — Hồ sơ Chuyển dịch Song Thanh ghi (Dual-Register Portfolio)",
                        "skill_focus": "writing",
                        "objective": "Soạn thảo Hồ sơ Song Thanh ghi bậc C2 (260–320 từ) trình bày CÙNG MỘT chính sách/cơ chế phức tạp dưới hai phiên bản hoàn chỉnh (Bản Điều khoản Kỹ thuật – Pháp chế & Bản Xã luận Công chúng Minh triết) kèm phần chuyển giọng miệng 2 phút.",
                        "estimated_minutes": 32,
                        "content": {
                            "learning_objectives": [
                                "Chứng minh khả năng kiểm soát thanh ghi chủ động ở mức C2: Bản 1 (110–130 từ) đạt chuẩn pháp chế/học thuật nén chặt (Mandative Subjunctive, Nominative Absolute, 'lest', từ chuyên sâu); Bản 2 (150–190 từ) chưng cất chính nội dung đó thành tiểu luận công chúng cuốn hút, giàu hình ảnh (Antithesis, Resumptive Modifier, accessible vernacular) không chút kẻ cả hay sai lệch.",
                                "Không mắc bất kỳ lỗi Register Clash nào giữa hai văn bản.",
                            ],
                            "introduction": "Bài tổng kết Unit 9 là bài tập trứ danh trong đào tạo biên tập viên cao cấp và cố vấn chính sách bậc C2: khi đặt hai văn bản của bạn cạnh nhau, giám khảo phải thấy hai giọng nói hoàn toàn phù hợp với hai khán phòng khác nhau, nhưng cùng tỏa ra một trí tuệ sắc bén và nhất quán về sự thật.",
                            "grammar": [
                                {
                                    "title": "Bảng Đối xứng Cú pháp Cho Hồ sơ Song Thanh ghi C2",
                                    "formula": "Brief A (Specialist Charter): Nominalized density + Nominative Absolute + Mandative Subjunctive + 'lest' / Conditional Inversion  |  Brief B (Public Editorial): Concrete human actors + Unpacked active clauses + Resumptive Modifier + Antithesis/Analogy",
                                    "usage": "Rèn luyện cơ bắp linh hoạt tối đa để không bao giờ bị 'mắc kẹt' trong một giọng văn duy nhất.",
                                    "examples": [
                                        "Charter: '...lest asymmetric thermal degradation compromise containment.' <-> Editorial: '...so one overheating cell cannot trigger a chain reaction across its neighbors.'",
                                    ],
                                    "common_mistakes": [
                                        "Ở Bản B lỡ tay làm rơi mất điều kiện giới hạn quan trọng đã nêu ở Bản A (lỗi 'simplistic distortion').",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Trình bày miệng 2 phút chuyển pha giữa Hội đồng Thẩm định Kỹ thuật và Phiên Họp Khu dân cư",
                                "scenario": "Bạn trình bày 60 giây trước Hội đồng Kỹ thuật về quy định bắt buộc lắp van ngắt áp suất thông minh trên đường ống nước cũ, sau đó chuyển ngay sang 60 giây giải thích cho cư dân khu phố hiểu vì sao có 2 giờ ngắt nước ban đêm mà hóa đơn nước không tăng.",
                                "sample_dialogue": [
                                    "Part 1 — To the Engineering Board: Acoustic telemetry having pinpointed micro-fractures along thirty kilometers of cast-iron mains, Section 8 stipulates that automated pressure-reducing valves be installed at every district junction prior to winter freeze. Should nocturnal demand drop below baseline, dynamic throttling prevents surge-induced pipe bursts—halving non-revenue water loss within eighteen months.",
                                    "Part 2 — To Neighborhood Residents: Why are utility crews working at the corner junction this Thursday night? Late at night, when households turn off taps, water pressure inside older iron pipes quietly builds up—much like pinching the end of a garden hose—causing winter leaks that waste treated water. Installing smart pressure valves during a two-hour midnight pause lets the system ease off automatically overnight. Because saving leaked water pays for the valves themselves, household water rates remain completely unchanged.",
                                ],
                                "useful_phrases": [
                                    "[Telemetry] having pinpointed..., Section X stipulates that [measure] be installed..., lest...",
                                    "Think of it / Much like [everyday physical analogy]...",
                                    "Because [efficiency mechanism] pays for the upgrade itself, household rates remain unchanged.",
                                ],
                                "pronunciation_focus": "Chuyển đổi nhịp độ có ý thức: ở Phần 1 dùng nhịp điệu đĩnh đạc, ngắt cụm danh từ kỹ thuật sắc gọn; sang Phần 2 mở giọng ấm áp, nhấn rõ câu hỏi mở đầu và phép loại suy ('much like pinching a garden hose').",
                            },
                            "writing": {
                                "prompt": "Viết Hồ sơ Song Thanh ghi (Dual-Register Portfolio, tổng 260–320 từ) về cùng một biện pháp bảo vệ an toàn dữ liệu, y tế dự phòng, tài chính cá nhân hoặc hạ tầng đô thị: (1) Specialist Statutory/Technical Note (110–130 từ) dành cho hội đồng chuyên môn; (2) Lucid Public Explainer (150–190 từ) dành cho độc giả phổ thông.",
                                "word_count_target": "260–320 từ",
                                "instructions": "Cả hai bản phải truyền tải CÙNG MỘT CƠ CHẾ & ĐIỀU KIỆN SỰ THẬT. Bản 1 dùng Nominative Absolute + Mandative Subjunctive / 'lest' / Đảo ngữ điều kiện. Bản 2 mở gói danh từ hóa thành động từ chủ động, có 1 phép loại suy hoặc Antithesis, 1 Resumptive Modifier, tuyệt đối không patronizing hay simplistic. Sử dụng ít nhất 3 từ vựng Unit 9 trong phần dẫn hoặc nội dung.",
                                "sample_answer": (
                                    "1. Specialist Regulatory Brief (For the Financial Stability Secretariat):\n"
                                    "Instant-payment fraud having surged across real-time retail rails, Directive 19A stipulates that receiving institutions impose a mandatory four-hour cooling-off hold on first-time transfers exceeding five thousand dollars to unverified payees, lest irreversible push-payment velocity preclude asset recovery. "
                                    "Should biometric behavioural telemetry flag anomalous session cadence—such as scripted keystroke intervals during an active voice call—clearing nodes must freeze settlement immediately and initiate out-of-band human verification. "
                                    "Compliance burdens remain negligible beside systemic reimbursement liabilities.\n\n"
                                    "2. Public Editorial Explainer (For Newspaper Readers & Account Holders):\n"
                                    "Speed is a wonderful servant in digital banking, yet a perilous master when scammers are on the line. "
                                    "Traditional wire transfers moved slowly enough that a defrauded pensioner calling the bank an hour later could often halt the money in transit; instant payment apps, by contrast, settle irrevocably in seconds. "
                                    "To demystify next month's security update without esoteric banking jargon: routine transfers to family, landlords, and familiar shops will still clear instantaneously. "
                                    "Only when you send a large sum—over five thousand dollars—to a brand-new recipient for the very first time will your bank distil risk by pausing delivery for four hours—a protective breathing space that lets fraud teams intervene if a caller is pressuring you. "
                                    "Far from a patronizing restriction on your money, that brief pause acts like a seatbelt locking only during sudden braking, leaving everyday driving completely effortless. Crucially, neither version distorts the underlying security guarantee: the statutory text specifies exact cryptographic thresholds for regulators, while the public explainer translates those identical safeguards into vivid everyday intuition without a trace of condescension."
                                ),
                                "rubric": [
                                    "Điểm mạnh về Biên độ Biến hóa Thanh ghi C2: Hai văn bản mang hai diện mạo cú pháp tách bạch hoàn toàn phù hợp từng đối tượng mà giữ nguyên 100% thông số sự thật (mốc >$5.000, người nhận mới lần đầu, tạm giữ 4 giờ, thanh toán quen thuộc không bị ảnh hưởng); cần cải thiện nếu bị lẫn giọng (Register Clash) hoặc rơi rớt điều kiện.",
                                    "Điểm mạnh về Cú pháp Tinh thông: Bản 1 dùng chuẩn Nominative Absolute ('Instant-payment fraud having surged...'), Mandative Subjunctive ('stipulates that... institutions impose'), 'lest... velocity preclude' và 'Should... telemetry flag'; Bản 2 dùng Antithesis ('wonderful servant... perilous master'), đảo ngữ 'Only when...', Summative/Resumptive Modifier ('—a protective breathing space that...') và loại suy dây an toàn cực kỳ sáng rõ.",
                                    "Điểm mạnh về Thái độ Giao tiếp: Giải mã ('demystify') vấn đề bằng ngôn ngữ tôn trọng người đọc ('Far from a patronizing restriction...').",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm chứng Bảo toàn Thông số & Sự Đối lập Cú pháp giữa Bản 1 và Bản 2",
                                "steps": [
                                    "Đối chiếu cụm 'irreversible push-payment velocity preclude asset recovery' ở Bản 1 đã được 'mở gói' (unpacked) thành câu chuyện so sánh chuyển khoản cũ vs. app tức thì ở Bản 2 mượt mà ra sao.",
                                    "Vì sao phép loại suy 'seatbelt locking only during sudden braking' lại hóa giải hoàn toàn tâm lý khó chịu của khách hàng?",
                                ],
                                "worked_example": "Seatbelt analogy explains selective friction (> $5,000 first-time payee only) intuitively without losing technical accuracy.",
                            },
                            "independent_practice": {
                                "title": "Soạn Hồ sơ Song Thanh ghi 260–320 từ của riêng bạn",
                                "task": "Chọn một quy chế kỹ thuật trong lĩnh vực bạn am hiểu nhất, viết Bản 1 (Chuyên gia) và Bản 2 (Công chúng) tổng 260–320 từ, rồi đọc thành tiếng cả hai bản để kiểm nghiệm sự chuyển giọng.",
                                "self_check": [
                                    "Kiểm tra chéo: mọi con số/điều kiện ở Bản 1 đều hiện diện chính xác dưới dạng dễ hiểu ở Bản 2.",
                                    "0 lỗi Register Clash.",
                                ],
                            },
                            "summary": [
                                "Hoàn thành Unit 9 C2: sở hữu sự linh hoạt đa thanh ghi của một chuyên gia bậc thầy—uyên bác trước đồng cấp, trong sáng và nhân bản trước công chúng.",
                            ],
                            "knowledge_connection": {
                                "previous": "Huy động toàn bộ kho tàng cú pháp từ Unit 1 đến Unit 8 vào bài toán điều biến đối tượng.",
                                "next": "Làm Unit 9 Assessment rồi bước vào Unit 10 — Đỉnh cao cuối cùng của toàn bộ hệ thống tiếng Anh BEARLINGO: Bảo vệ Học thuật Viva Voce & Capstone CEFR C2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U9.5] Khi dịch nội ngữ một điều khoản chuyên môn sang bài giải thích cho công chúng ở trình độ C2, nguyên tắc nào dưới đây là ĐÚNG nhất?",
                                [
                                    "Mở gói các cụm danh từ hóa dày đặc thành mệnh đề động từ chủ động kèm phép loại suy chính xác, đồng thời bảo toàn nguyên vẹn các điều kiện biên của sự thật khoa học.",
                                    "Lược bỏ toàn bộ các điều kiện biên, cơ chế nhân quả và con số định lượng để bản giải thích trở nên thật ngắn gọn và mơ hồ, tránh làm người đọc cảm thấy quá tải.",
                                    "Chuyển sang giọng điệu dỗ dành kiểu bề trên ('patronizing') cùng những khẩu hiệu đơn giản hóa thô thiển ('simplistic') để thuyết phục công chúng làm theo nhanh hơn.",
                                    "Giữ nguyên vẹn toàn bộ các cụm danh từ hóa pháp chế và ký hiệu chuyên môn bí hiểm ('esoteric') nhưng chêm thêm nhiều từ lóng đường phố để tạo cảm giác gần gũi.",
                                ],
                                "Mở gói các cụm danh từ hóa dày đặc thành mệnh đề động từ chủ động kèm phép loại suy chính xác, đồng thời bảo toàn nguyên vẹn các điều kiện biên của sự thật khoa học.",
                                "Đó chính là cốt lõi của Cross-Register Agility bậc C2: 'accessible and lucid without ever becoming simplistic or patronizing'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C2 U9.5] Điền tính từ C2 (11 chữ cái, mang nghĩa 'bề trên, kẻ cả, ngầm coi thường trí tuệ người nghe'): 'Effective public health briefings clarify complex risks without ever sounding ___ toward ordinary citizens.'",
                                ["patronizing"],
                                "'without ever sounding patronizing' = không bao giờ mang giọng điệu kẻ cả bề trên.",
                                hint="Tính từ 11 chữ cái bắt đầu bằng 'patron...'",
                            ),
                            _order(
                                "[C2 U9.5] Sắp xếp các cụm thành câu Antithesis định nghĩa truyền thông chuyên gia chuẩn C2:",
                                ["Accessible prose", "clarifies", "complex reality;", "simplistic slogans", "merely distort", "it."],
                                "Phân định đanh thép hai cực Semantic Prosody: 'Accessible prose clarifies' vs. 'simplistic slogans distort'.",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C2 Unit 9 Assessment] Chọn câu hoàn toàn KHÔNG mắc lỗi xung đột thanh ghi (Register Clash) và đạt độ chuẩn xác C2:",
                        [
                            "Telemetry anomalies having been verified, the operator initiated staged load shedding to prevent a wider grid cascade.",
                            "Telemetry anomalies having been verified, the grid guys kinda pulled the plug big time.",
                            "Hey neighbors, pursuant to Directive 12C, lest your domestic photovoltaic inverter suffer excursion, chill out.",
                            "The professor's simplistic mastery of quantum field theory impressed every physicist in the auditorium.",
                        ],
                        "Telemetry anomalies having been verified, the operator initiated staged load shedding to prevent a wider grid cascade.",
                        "Câu A duy trì thanh ghi kỹ thuật – pháp quy nhất quán từ đầu đến cuối; B & C mắc lỗi Register Clash nặng, câu D dùng sai semantic prosody của 'simplistic'.",
                    ),
                    _fill(
                        "[C2 Unit 9 Assessment] Điền tính từ C2 (8 chữ cái, chỉ kiến thức/thuật ngữ chuyên biệt thâm sâu chỉ nhóm nhỏ người trong ngành mới hiểu): 'Left trapped in ___ legal Latin, consumer rights rarely empower ordinary tenants.'",
                        ["esoteric"],
                        "'esoteric jargon/Latin' = ngôn ngữ chuyên sâu bí hiểm chỉ giới hẹp mới hiểu.",
                        hint="Tính từ 8 chữ cái bắt đầu bằng 'esot...'",
                    ),
                    _tf(
                        "[C2 Unit 9 Assessment] Đúng hay Sai: Quá trình 'unpacking grammatical metaphor' khi viết cho công chúng là chuyển các cụm danh từ hóa trừu tượng dày đặc trở lại thành các mệnh đề có chủ thể và động từ hành động rõ ràng.",
                        True,
                        "Đúng — đó là kỹ thuật ngôn ngữ học chức năng cốt lõi giúp văn bản công chúng bậc C2 sáng rõ mà không mất chiều sâu nhân quả.",
                    ),
                    _order(
                        "[C2 Unit 9 Assessment] Sắp xếp các cụm thành câu nhận định về truyền thông khoa học chuẩn C2:",
                        ["Master communicators", "distill", "esoteric findings", "into lucid vernacular", "without sounding", "patronizing."],
                        "Hội tụ trọn vẹn 4 từ khóa cốt lõi của Unit 9: distill, esoteric, vernacular, patronizing.",
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 10: DIALECTICAL CRITIQUE, VIVA VOCE DEFENSE & CEFR C2 MASTERY CAPSTONE
            # -----------------------------------------------------------------
            {
                "title": "Unit 10: Dialectical Critique, Viva Voce Defense & CEFR C2 Mastery Capstone",
                "description": "Đỉnh cao tổng kết toàn bộ chương trình tiếng Anh BEARLINGO (A1 → C2): thuật ngữ luận chiến học giả, điều phối nhịp thở câu dài – câu ngắn (Periodic-to-Pithy Cadence), bảo vệ vấn đáp Viva Voce và Tiểu luận Tổng hợp Biện chứng C2.",
                "lessons": [
                    {
                        "slug": "en-c2-u10-l1-scholarly-polemic-viva-vocab",
                        "title": "Bài 10.1: Từ vựng Luận chiến Học giả & Bảo vệ Luận án Viva Voce (lacuna, non sequitur, sine qua non, trenchant, crux, tour de force)",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác và tiết chế 6 thuật ngữ học giả & quán ngữ Latin/Pháp quốc tế bậc C2 (lacuna, non sequitur, sine qua non, trenchant, crux, tour de force) trong phê bình chuyên sâu và bảo vệ học thuật.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Làm chủ nghĩa, phát âm chuẩn và thanh ghi của: empirical/archival lacuna, logical non sequitur, sine qua non, trenchant critique, the crux of the matter, analytical tour de force.",
                                "Biết quy tắc tiết chế C2: các cụm Latin/Pháp đã nhập tịch tiếng Anh học thuật chỉ tỏa sáng khi đặt đúng điểm huyệt lập luận (tối đa 1–2 cụm trong một bài viết).",
                            ],
                            "introduction": "Trong các buổi bảo vệ luận án tiến sĩ (Viva Voce), phán quyết tòa tối cao hay tạp chí học thuật đỉnh cao bằng tiếng Anh, một số thuật ngữ gốc cổ điển đã trở thành công cụ không thể thay thế vì độ nén khái niệm tuyệt đối của chúng: chỉ hai chữ *non sequitur* đã vạch trần một kết luận không hề suy ra được từ tiền đề trước đó!",
                            "vocabulary": [
                                {
                                    "word": "lacuna",
                                    "reading": "/ləˈkuː.nə/",
                                    "pos": "noun (pl. lacunae / lacunas)",
                                    "meaning": "khoảng trống, lỗ hổng bỏ khuyết đáng kể trong tài liệu lưu trữ, hệ thống pháp luật hoặc văn bản học thuật",
                                    "example": "Her dissertation fills a glaring lacuna in comparative studies of maritime arbitration.",
                                    "example_vi": "Luận án của bà lấp đầy một khoảng trống bỏ khuyết rõ rệt trong các nghiên cứu so sánh về trọng tài hàng hải.",
                                    "collocations": ["fill a glaring/critical lacuna", "statutory/archival lacunae"],
                                    "context": "Chuyên biệt và sang trọng hơn 'gap' khi chỉ lỗ hổng tri thức trong văn liệu hoặc điều luật bị bỏ sót.",
                                    "common_mistake": "Dùng cho lỗ thủng vật lý thông thường ('a lacuna in my sock' -> SAI thanh ghi!).",
                                },
                                {
                                    "word": "non sequitur",
                                    "reading": "/ˌnɑːn ˈsek.wɪ.tɚ/",
                                    "pos": "noun",
                                    "meaning": "bước nhảy suy luận phi logic: kết luận hoàn toàn không ăn nhập hoặc không thể suy ra từ các tiền đề đứng trước (Latin: 'it does not follow')",
                                    "example": "Concluding that open data invites cyberattacks because one unpatched server failed is a textbook non sequitur.",
                                    "example_vi": "Kết luận rằng dữ liệu mở mời gọi tấn công mạng chỉ vì một máy chủ chưa vá lỗi bị sập là một suy luận đứt gãy phi logic điển hình.",
                                    "collocations": ["a glaring/logical non sequitur"],
                                    "context": "Vũ khí sắc lẹm trong Viva Voce để chỉ ra chỗ đứt gãy giữa bằng chứng và kết luận.",
                                    "common_mistake": "Viết sai chính tả đuôi '-tur' thành '-tor' ('non sequitor' -> SAI, phải là 'non sequitur'!).",
                                },
                                {
                                    "word": "sine qua non",
                                    "reading": "/ˌsɪn.eɪ kwɑː ˈnoʊn/",
                                    "pos": "noun (singular)",
                                    "meaning": "điều kiện tiên quyết sống còn không thể thiếu (Latin: 'without which, not')",
                                    "example": "Independent judicial review remains the sine qua non of constitutional government.",
                                    "example_vi": "Quyền tài phán rà soát độc lập của tòa án vẫn là điều kiện tiên quyết sống còn của nhà nước hợp hiến.",
                                    "collocations": ["the sine qua non of [X]", "an indispensable sine qua non (tránh 'indispensable' vì dễ lặp nghĩa -> chỉ cần 'the sine qua non of')"],
                                    "context": "Bản thân 'sine qua non' ĐÃ LÀ 'điều kiện không thể thiếu', nên đừng viết thừa 'an essential indispensable sine qua non' (tautology!).",
                                    "common_mistake": "Viết 'an indispensable sine qua non' gây lỗi lặp nghĩa.",
                                },
                                {
                                    "word": "trenchant",
                                    "reading": "/ˈtren.tʃənt/",
                                    "pos": "adjective",
                                    "meaning": "sắc lẹm, đanh thép, đi thẳng vào trọng tâm không chút nể nang vòng vo (phê bình, phân tích)",
                                    "example": "Even defenders of the treaty acknowledged the force of her trenchant critique.",
                                    "example_vi": "Ngay cả những người bảo vệ hiệp ước cũng phải thừa nhận sức nặng từ bài phê bình sắc lẹm đanh thép của bà.",
                                    "collocations": ["a trenchant critique/observation/commentary"],
                                    "context": "Gốc Pháp cổ ('cutting'): vừa có độ sắc trí tuệ của 'incisive' vừa thêm sức mạnh dứt khoát mạnh mẽ của giọng văn.",
                                    "common_mistake": "Nhầm với 'entrenched' (/ɪnˈtrentʃt/ — bám rễ sâu cố hữu!).",
                                    "confusable_with": "entrenched (bám rễ sâu khó thay đổi)",
                                },
                                {
                                    "word": "crux",
                                    "reading": "/krʌks/",
                                    "pos": "noun",
                                    "meaning": "điểm mấu chốt quyết định nhất, nút thắt cốt tử của một bài toán hay cuộc tranh luận",
                                    "example": "Here lies the crux of the dilemma: who bears liability when autonomous agents collude?",
                                    "example_vi": "Điểm mấu chốt cốt tử của thế lưỡng nan nằm chính ở đây: ai gánh trách nhiệm pháp lý khi các tác nhân tự trị thông đồng với nhau?",
                                    "collocations": ["the crux of the matter/argument/dilemma"],
                                    "context": "Ngắn, đanh (1 âm tiết!) — cực kỳ hiệu quả để thu toàn bộ sự chú ý của hội đồng vào câu hỏi trung tâm.",
                                    "common_mistake": "Nhầm với 'crutch' (/krʌtʃ/ — chiếc nạng chống / sự ỷ lại!).",
                                },
                                {
                                    "word": "tour de force",
                                    "reading": "/ˌtʊr də ˈfɔːrs/",
                                    "pos": "noun (plural: tours de force)",
                                    "meaning": "tuyệt tác / màn trình diễn đỉnh cao thể hiện kỹ nghệ và trí tuệ bậc thầy",
                                    "example": "Combining archival paleography with genomic dating, the monograph is a methodological tour de force.",
                                    "example_vi": "Kết hợp cổ tự học lưu trữ với định tuổi hệ gen, cuốn chuyên khảo là một tuyệt tác bậc thầy về phương pháp luận.",
                                    "collocations": ["an analytical/intellectual tour de force"],
                                    "context": "Lời khen tối thượng (dùng hết sức chọn lọc!) trong bình duyệt học thuật và nghệ thuật C2.",
                                    "common_mistake": "Số nhiều thêm '-s' sai chỗ ('tour de forces') -> chuẩn Pháp–Anh học thuật là 'tours de force' (dù ít khi cần dùng số nhiều).",
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân biệt 'trenchant' vs. 'entrenched' và Tránh Tautology với 'sine qua non'",
                                "steps": [
                                    "Điền cặp từ đúng: 'It took a ___ (trenchant / entrenched) audit to dislodge three decades of ___ (trenchant / entrenched) bureaucratic orthodoxy.' -> trenchant (phê bình sắc lẹm) / entrenched (bám rễ cố hữu).",
                                    "Sửa lỗi tautology: 'Reproducibility is an essential, indispensable sine qua non of chemistry.' -> 'Reproducibility is the sine qua non of experimental chemistry.'",
                                ],
                                "worked_example": "At the crux of her trenchant review lies a simple point: filling that archival lacuna exposes the old thesis as a non sequitur.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn nhận xét bảo vệ luận án Viva Voce (85–105 từ)",
                                "task": "Viết 3–4 câu đóng vai giám khảo nhận xét một công trình nghiên cứu xuất sắc đã lấp được khoảng trống tri thức và bác bỏ suy luận sai trước đó, sử dụng 'lacuna', 'the crux of', 'non sequitur', và 'trenchant' (hoặc 'sine qua non').",
                                "self_check": [
                                    "Chính tả đúng 'non sequitur' (đuôi '-tur').",
                                    "Không thêm 'essential / indispensable' trước 'sine qua non'.",
                                ],
                            },
                            "summary": [
                                "6 thuật ngữ luận chiến & thẩm định đỉnh cao C2: lacuna (lỗ hổng văn liệu/pháp lý), non sequitur (suy luận đứt gãy, đuôi -tur), sine qua non (điều kiện sống còn, không kèm indispensable), trenchant (khác entrenched!), the crux of, tour de force.",
                            ],
                            "knowledge_connection": {
                                "previous": "Hoàn thiện mảnh ghép từ vựng cuối cùng của bậc C2 cho đối thoại học giả cấp cao nhất.",
                                "next": "Học kỹ thuật Điều phối Nhịp điệu Toàn bài (Periodic-to-Pithy Cadence Architecture) ở Bài 10.2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U10.1] Chọn cặp tính từ đúng theo thứ tự cho câu: 'Her ___ dissent dismantled the ___ complacency of the regulatory board.'",
                                [
                                    "trenchant / entrenched",
                                    "entrenched / trenchant",
                                    "patronizing / lucid",
                                    "simplistic / incisive",
                                ],
                                "trenchant / entrenched",
                                "'trenchant dissent' = bản ý kiến phản bác sắc lẹm, đanh thép; 'entrenched complacency' = sự tự mãn đã bám rễ sâu cố hữu.",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C2 U10.1] Điền thuật ngữ logic học Latin (2 từ, chú ý đuôi '-tur') chỉ một kết luận không hề suy ra được từ tiền đề trước đó: 'Arguing that cryptography should be weakened because criminals also use roads is a glaring ___ ___.'",
                                ["non sequitur"],
                                "'a glaring/logical non sequitur' (= it does not follow) chỉ bước nhảy kết luận đứt gãy phi logic.",
                                hint="2 từ Latin: non seq___tur",
                            ),
                            _match(
                                "[C2 U10.1] Nối thuật ngữ học giả C2 với định nghĩa chính xác:",
                                {
                                    "lacuna": "khoảng trống bỏ khuyết trong văn liệu nghiên cứu hoặc hệ thống luật",
                                    "sine qua non": "điều kiện tiên quyết sống còn không thể thiếu",
                                    "the crux of": "điểm mấu chốt cốt tử quyết định toàn bộ vấn đề",
                                    "tour de force": "công trình/màn trình diễn đỉnh cao thể hiện tài nghệ bậc thầy",
                                },
                                "Sử dụng đúng chỗ và tiết chế các thuật ngữ này tạo nên dấu ấn học thuật chuẩn C2.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u10-l2-architectural-mastery-longform-cohesion",
                        "title": "Bài 10.2: Nhạc tính Văn xuôi C2 — Phối nhịp Câu Chu kỳ Dài (Periodic Sentence) & Câu Phán quyết Ngắn (Pithy Verdict)",
                        "skill_focus": "grammar",
                        "objective": "Điều phối nhịp thở vĩ mô của bài luận C2 bằng cách luân phiên có chủ đích giữa Câu chu kỳ đa mệnh đề (Periodic Sentence 30–45 chữ xây lực căng) và Câu đơn đanh gọn (6–10 chữ hạ búa phán quyết).",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Thiết kế Periodic Sentence (trì hoãn mệnh đề chính đến cuối câu sau chuỗi Nominative Absolute / Concessive / Conditional để tích tụ lực căng tư duy) rồi lập tức nối bằng một Short Declarative Verdict (6–10 từ) tạo hiệu ứng tương phản âm điệu tuyệt đối.",
                                "Tránh căn bệnh 'monotonous syntactic length' (viết 12 câu câu nào cũng dài 28–32 chữ đều tăm tắp gây buồn ngủ).",
                            ],
                            "introduction": "Nếu đọc bài viết của một thí sinh C1 giỏi, bạn thấy câu nào cũng dài ~25–30 chữ rất đều đặn. Nhưng khi mở trang văn của một bậc thầy C2, bạn nghe thấy nhạc tính hô hấp (syntactic breathing): một câu chu kỳ dài 40 chữ cuồn cuộn dựng bối cảnh và rào đón mọi phản biện, rồi bất ngờ—một câu 6 chữ rơi xuống sắc lạnh như nhát búa thẩm phán! Chính sự biến thiên độ dài có chủ đích ấy làm nên hồn cốt của văn xuôi Mastery.",
                            "grammar": [
                                {
                                    "title": "1. Periodic Sentence -> Pithy Verdict Contrast (Nhịp Tích lực & Nhịp Hạ búa C2)",
                                    "formula": "Sentence A (32–45 words, Periodic Build): [Concessive / Absolute / Conditional Subordinates building tension...] , [Main Clause Climax].  +  Sentence B (5–9 words, Pithy Verdict): [Crisp Declarative Punch].",
                                    "usage": "Câu dài (Sentence A) chứng minh tầm bao quát trí tuệ khi ôm trọn các điều kiện phức tạp; câu ngắn liền sau (Sentence B) đóng đinh kết luận vào trí nhớ người đọc. Tương phản 40 chữ -> 6 chữ tạo lực va đập tu từ mạnh gấp bội so với hai câu 23 chữ!",
                                    "examples": [
                                        "Periodic (39 words) + Pithy Verdict (6 words): Archive embargoes having lifted across three ministries, and try as surviving officials might to attribute food shortages to autumn frost, contemporary rail manifests prove grain sat rotting inside speculative depots. Scarcity was engineered, not suffered.",
                                        "Periodic (35 words) + Pithy Verdict (7 words): Were universities to replace unscripted oral defenses with automated rubric checklists merely to trim grading budgets, credentials might indeed proliferate faster across brochures. Intellectual independence would quietly evaporate.",
                                    ],
                                    "common_mistakes": [
                                        "Viết toàn câu cụt 6 chữ liên tiếp (nghe vụn vặt, cụt lủn như điện tín) HOẶC viết 8 câu 42 chữ liên tiếp không một nhịp nghỉ ngắn (gây kiệt sức bộ nhớ người đọc).",
                                    ],
                                },
                                {
                                    "title": "2. Pre-emptive Counter-Objection Weaving (Đan Phản biện Ngăn chặn Ngay Giữa Thân câu)",
                                    "formula": "[Main Subject] — [notwithstanding / for all / granted parenthetical concession] — [Decisive Predicate]",
                                    "usage": "Ở C2, bạn không nhất thiết phải dành nguyên một đoạn công thức 'On the other hand, critics say...' kiểu B2; bạn có thể hóa giải luôn một phản biện phụ ngay trong cặp dấu gạch ngang giữa chủ ngữ và động từ chính!",
                                    "examples": [
                                        "Polycentric commons governance—for all its initial negotiation friction and jurisdictional complexity—outperforms distant central quotas across century-long ecological audits.",
                                    ],
                                    "common_mistakes": [
                                        "Nhét mệnh đề chêm giữa hai dấu gạch ngang dài tới 25 chữ làm người đọc quên mất chủ ngữ đứng đầu câu là gì (giới hạn cụm chêm ở 6–12 chữ!).",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Thực hành Nhịp Tương phản 38-Chữ -> 6-Chữ",
                                "steps": [
                                    "Đọc to cặp câu mẫu: '...contemporary rail manifests prove grain sat rotting inside speculative depots. Scarcity was engineered, not suffered.' — cảm nhận sức nặng của 5 chữ cuối ('Scarcity was engineered, not suffered' — kèm Antithesis!).",
                                    "Kiểm tra độ dài cụm chêm giữa gạch ngang: 'Mandatory counterfactual explanations—onerous though compliance engineers initially find them—remain the sine qua non of contestable AI.' (7 chữ chêm -> cực kỳ gọn và mượt!).",
                                ],
                                "worked_example": "40-word periodic build + 6-word antithetical verdict + 8-word parenthetical pre-emption = C2 prose symphony.",
                            },
                            "independent_practice": {
                                "title": "Chạm khắc 2 Cặp câu 'Periodic Build + Pithy Verdict'",
                                "task": "Viết 2 cặp câu (mỗi cặp đúng 2 câu: Câu 1 dài 30–42 từ dùng Nominative Absolute hoặc Đảo ngữ/Verb Fronting; Câu 2 chỉ dài 5–9 từ chốt phán quyết đanh gọn) về chủ đề Tri thức, Pháp quyền hoặc Công nghệ.",
                                "self_check": [
                                    "Đếm số từ thực tế: Câu 1 >= 30 từ (không rối mạch), Câu 2 <= 9 từ (có đầy đủ S + V, không phải câu cụt vô nghĩa).",
                                    "Thử chèn 1 cụm nhượng bộ 6–10 từ giữa cặp gạch ngang '—...—' ở một câu khác.",
                                ],
                            },
                            "summary": [
                                "Làm chủ văn xuôi bậc C2 là làm chủ nhịp độ biến thiên độ dài câu: tích tụ độ phức tạp trong câu chu kỳ 35–40 từ rồi chốt hạ bằng phán quyết 6–8 từ sắc lạnh.",
                                "Đan nhượng bộ ngắn (6–12 từ) giữa cặp gạch ngang ngay sau chủ ngữ giúp hóa giải phản biện phụ mà không làm đứt đà tiến của lập luận chính.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp toàn bộ kho cấu trúc câu C1–C2 dưới bàn tay chỉ huy nhịp điệu của người viết trưởng thành.",
                                "next": "Đọc thưởng thức và phân tích Tiểu luận Mẫu Đỉnh cao C2 về Hạ tầng Nhận thức Chung trong Kỷ nguyên Truyền thông Tổng hợp ở Bài 10.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U10.2] Cặp câu nào dưới đây minh họa xuất sắc nhất kỹ thuật phối nhịp 'Periodic Build -> Pithy Verdict' bậc C2?",
                                [
                                    "Three decades of longitudinal health records having been cross-checked against neighborhood canopy maps, and control cohorts matched across every income decile, the clinical verdict stood beyond serious dispute. Shade functioned as preventive medicine.",
                                    "Shade functioned as preventive medicine across dense urban neighborhoods. Mature trees are useful for summer comfort. Public parks stay green all year. Local residents walk there daily. Regional hospitals eventually save money on admissions.",
                                    "Three decades of longitudinal hospital records were checked and household income was matched and urban tree canopies were mapped and emergency clinics saved money and summer heatwaves dropped steadily across outer municipal wards.",
                                    "Having cross-checked three decades of longitudinal health records against municipal canopy maps across every income decile. Urban shade functioning quietly as preventive medicine without ever completing either finite main clause.",
                                ],
                                "Three decades of longitudinal health records having been cross-checked against neighborhood canopy maps, and control cohorts matched across every income decile, the clinical verdict stood beyond serious dispute. Shade functioned as preventive medicine.",
                                "Câu 1 dài 31 từ dùng hai cụm Nominative Absolute tích tụ toàn bộ sức nặng bằng chứng trước mệnh đề chính, rồi lập tức hạ búa bằng câu phán quyết 5 từ giàu sức gợi ('Shade functioned as preventive medicine.').",
                                "grammar_practice",
                            ),
                            _mcq(
                                "[C2 U10.2] Câu nào chèn cụm phản biện ngăn chặn giữa cặp dấu gạch ngang ('parenthetical pre-emption') gọn gàng và chuẩn ngữ pháp C2 nhất?",
                                [
                                    "Independent clinical replication—costly though multi-site trials undeniably prove—remains the sine qua non of trustworthy medicine.",
                                    "Independent clinical replication—costly although multi-site trials undeniably prove and furthermore many sponsors complain for years in long meetings—are good.",
                                    "Independent clinical replication—which it is costly—remain an indispensable essential sine qua non.",
                                    "Independent clinical replication—having been costly—scientists trust medicine.",
                                ],
                                "Independent clinical replication—costly though multi-site trials undeniably prove—remains the sine qua non of trustworthy medicine.",
                                "Cụm nhượng bộ đảo tính từ 6 chữ ('—costly though multi-site trials undeniably prove—') chêm gọn giữa chủ ngữ số ít 'Independent clinical replication' và động từ số ít 'remains', đi kèm đúng 'the sine qua non of'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C2 U10.2] Điền danh từ 4 chữ cái (từ Bài 10.1, đi trong cụm 'the ___ of the dilemma') để mở câu ngắn chốt trọng tâm sau một câu dài: 'Here lies the ___ of the dilemma: convenience scales faster than verification.'",
                                ["crux"],
                                "'the crux of the dilemma/matter' = điểm mấu chốt cốt tử của thế lưỡng nan.",
                                hint="Danh từ 4 chữ cái bắt đầu bằng 'cr...'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u10-l3-capstone-essay-civilization-reading",
                        "title": "Bài 10.3: Đọc sâu Tiểu luận Đỉnh cao C2 — Epistemic Commons in an Age of Synthetic Media",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu trọn vẹn bài tiểu luận tổng hợp bậc C2 (~315 từ) hội tụ mọi kỹ thuật tinh hoa của toàn khóa học, phân tích luận điểm 'liar's dividend' (cổ tức của kẻ nói dối) trong kỷ nguyên nội dung tổng hợp.",
                        "estimated_minutes": 28,
                        "content": {
                            "learning_objectives": [
                                "Hiểu khái niệm sâu sắc của học giả luật Chesney & Citron — 'the liar's dividend': mối nguy lớn nhất của deepfakes không chỉ là khiến người ta tin điều giả, mà là trao cho kẻ có quyền lực cái cớ chối bỏ bằng chứng THẬT ('Đó chỉ là AI ghép thôi!').",
                                "Nhận diện sự hòa quyện tự nhiên của toàn bộ kỹ thuật C2 trong một văn bản mẫu mực trước khi viết bài Capstone cuối khóa.",
                            ],
                            "introduction": "Bài đọc cuối cùng của toàn bộ chương trình tiếng Anh BEARLINGO đặt ra một câu hỏi văn minh lớn của thế kỷ 21: điều gì xảy ra với nền dân chủ và tòa án khi chi phí sản xuất lời nói dối như thật giảm về gần bằng không? Hãy đọc chậm để cảm nhận cả chiều sâu tư tưởng lẫn nhạc tính câu chữ bậc C2.",
                            "reading": {
                                "title": "The Liar's Dividend: Safeguarding the Epistemic Commons",
                                "passage": (
                                    "Public anxiety over generative media has understandably fixated on credulity: the fear that fabricated audio or video will trick citizens into believing falsehoods. "
                                    "Real though that hazard is during fast-breaking crises, fixating solely on gullibility misdiagnoses the deeper institutional threat. "
                                    "Corrosive skepticism cuts deeper than naive belief.\n\n"
                                    "Legal scholars call this inverse dynamic 'the liar's dividend.' "
                                    "Synthetic forgeries having become effortless to invoke in the public imagination, officials or executives caught on authentic recordings need no longer refute the evidence; they need merely shrug and insinuate fabrication. "
                                    "Once everything can plausibly be dismissed as synthetic, authentic journalism and courtroom exhibits lose their evidentiary anchor—a perverse symmetry whereby the proliferation of fakes shields genuine wrongdoing from accountability. "
                                    "Try as fact-checkers might to debunk individual clips after they go viral, forensic post-mortems rarely travel half as fast as the initial insinuation.\n\n"
                                    "Defending our shared epistemic commons—that fragile civic floor without which citizens cannot even agree on what occurred yesterday—therefore requires shifting from downstream debunking to upstream provenance. "
                                    "Hardware-level cryptographic signing at the moment a camera shutter closes, paired with statutory rules stipulating that provenance chains not be stripped by social platforms, restores a verifiable baseline—not to outlaw satire or artistic fiction, lest heavy-handed censorship cure the disease by killing free expression, but to distinguish documented witness from synthetic invention. "
                                    "Societies survive policy disagreements; they seldom survive the collapse of shared reality."
                                ),
                                "translation": (
                                    "Nỗi âu lo của công chúng trước truyền thông tạo sinh dễ hiểu là thường xoáy chặt vào sự cả tin: nỗi sợ rằng âm thanh hay hình ảnh ngụy tạo sẽ đánh lừa công dân tin vào điều giả dối. "
                                    "Dẫu mối nguy ấy là có thật trong các cuộc khủng hoảng dồn dập, việc chỉ chăm chăm nhìn vào sự nhẹ dạ lại chẩn đoán sai mối đe dọa thể chế sâu xa hơn. "
                                    "Chủ nghĩa hoài nghi ăn mòn còn cứa sâu hơn cả niềm tin ngây thơ.\n\n"
                                    "Các học giả pháp lý gọi động lực đảo ngược này là 'cổ tức của kẻ nói dối' (the liar's dividend). "
                                    "Khi hàng giả tổng hợp đã trở nên quá dễ viện dẫn trong trí tưởng tượng công chúng, các quan chức hay giám đốc bị ghi âm/ghi hình trên những bản thu xác thực chẳng còn cần phải bác bỏ bằng chứng nữa; họ chỉ việc nhún vai và bóng gió rằng đó là đồ cắt ghép. "
                                    "Một khi mọi thứ đều có vẻ hợp lý để bị gạt phắt đi như sản phẩm nhân tạo, báo chí chân chính và vật chứng trước tòa sẽ đánh mất mỏ neo chứng cứ của mình—một sự đối xứng trớ trêu mà theo đó sự sinh sôi của đồ giả lại che chắn cho hành vi sai trái có thật khỏi trách nhiệm giải trình. "
                                    "Dẫu đội ngũ kiểm chứng tin tức có nỗ lực đến mấy để bóc trần từng đoạn clip sau khi chúng đã lan truyền, các bản giám định hậu kiểm hiếm khi nào chạy nhanh bằng một nửa lời bóng gió ban đầu.\n\n"
                                    "Vì thế, việc bảo vệ tài nguyên nhận thức chung của chúng ta—tầng sàn công dân mong manh mà nếu thiếu nó xã hội thậm chí chẳng thể đồng thuận nổi hôm qua chuyện gì đã xảy ra—đòi hỏi phải dịch chuyển từ khâu bóc gỡ ở hạ nguồn sang chứng thực nguồn gốc ngay từ thượng nguồn. "
                                    "Chữ ký mật mã cấp phần cứng ngay khoảnh khắc màn trập máy ảnh đóng lại, kết hợp với các đạo luật quy định nền tảng mạng xã hội không được phép lột bỏ chuỗi chứng thực xuất xứ, sẽ khôi phục lại mốc kiểm chứng cơ sở—không phải để cấm đoán châm biếm hay hư cấu nghệ thuật, kẻo sự kiểm duyệt thô bạo lại chữa bệnh bằng cách giết chết quyền tự do biểu đạt, mà để phân định rõ lời chứng có ghi nhận với sản phẩm hư cấu tổng hợp. "
                                    "Các xã hội có thể sống sót qua những bất đồng chính sách; nhưng hiếm khi sống sót nổi qua sự sụp đổ của thực tại chung."
                                ),
                                "strategy_tips": [
                                    "Thưởng thức nhạc tính Periodic-to-Pithy ở đoạn 1 & kết bài: Câu 2 đoạn 1 mở mệnh đề nhượng bộ rồi hạ ngay câu 3 chỉ 7 từ ('Corrosive skepticism cuts deeper than naive belief.'); đoạn 3 sau câu chu kỳ dài 63 từ tuyệt đẹp lại kết bằng câu Antithesis 13 từ sắc lạnh ('Societies survive policy disagreements; they seldom survive the collapse of shared reality.').",
                                    "Đếm các kỹ thuật C2 vận hành mượt mà không một vết gợn: 'Real though that hazard is...', 'Synthetic forgeries having become effortless...' (Nominative Absolute), '—a perverse symmetry whereby...' (Summative Modifier), 'Try as fact-checkers might...' (Verb Fronting), '—that fragile civic floor without which...' (Resumptive/Appositive), 'stipulating that provenance chains not be stripped' (Mandative Subjunctive), 'lest heavy-handed censorship cure...' (Subjunctive lest).",
                                ],
                                "key_vocabulary": [
                                    {"word": "the liar's dividend", "meaning": "lợi thế bất chính mà kẻ nói dối thu được khi sự phổ biến của đồ giả cho phép họ phủ nhận cả bằng chứng thật"},
                                    {"word": "credulity / gullibility", "meaning": "sự nhẹ dạ, cả tin thiếu suy xét"},
                                    {"word": "epistemic commons", "meaning": "nền tảng sự thật và tri thức chung mà một cộng đồng dựa vào để tranh luận hợp lý"},
                                    {"word": "upstream provenance", "meaning": "chứng thực nguồn gốc xuất xứ ngay từ khâu tạo lập ban đầu"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Phân tích nghịch lý 'The Liar's Dividend' và Giải pháp Thượng nguồn",
                                "steps": [
                                    "Giải thích bằng lời của bạn vì sao sự lan tràn của video giả lại mang lại 'cổ tức' (lợi ích) cho một kẻ tham nhũng bị quay được trên một video hoàn toàn THẬT?",
                                    "Vì sao tác giả phải rào đón cụm '—not to outlaw satire or artistic fiction, lest heavy-handed censorship cure the disease by killing free expression—' trong đoạn 3?",
                                ],
                                "worked_example": "Widespread fakes create universal plausible deniability for authentic evidence -> cryptographic capture-time provenance distinguishes real witness from synthetic art without censoring satire.",
                            },
                            "independent_practice": {
                                "title": "Phân tích nhạc tính và kiến trúc của đoạn 3 (95–120 từ)",
                                "task": "Viết một đoạn bình luận phong cách 3–4 câu chỉ ra cách đoạn 3 của bài đọc kết hợp câu chu kỳ dài có rào đón 'lest' với câu kết Antithesis ngắn để vừa chặt chẽ về mặt pháp lý vừa vang vọng về mặt tu từ.",
                                "self_check": [
                                    "Trích dẫn chính xác cụm ngắn minh họa.",
                                    "Dùng ít nhất 2 thuật ngữ từ Unit 10 ('the crux of', 'sine qua non', 'trenchant', 'Periodic-to-Pithy').",
                                ],
                            },
                            "summary": [
                                "Bài đọc mẫu mực tổng hợp toàn bộ tinh hoa C2: lập luận nghịch lý sâu sắc ('the liar's dividend'), rào đón hiến định ('lest...') và nhạc tính tương phản giữa câu chu kỳ đa tầng với câu kết châm ngôn đanh thép.",
                            ],
                            "knowledge_connection": {
                                "previous": "Hiện thực hóa hoàn hảo kỹ thuật phối nhịp Periodic-to-Pithy của Bài 10.2.",
                                "next": "Luyện nghe phiên Bảo vệ Vấn đáp Viva Voce cấp cao trước hai giám khảo phản biện sắc lẹm ở Bài 10.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U10.3] Thuật ngữ 'the liar's dividend' trong đoạn 2 mô tả cơ chế nguy hiểm nào của kỷ nguyên truyền thông tổng hợp?",
                                [
                                    "Khi công chúng biết đồ giả tràn lan, những kẻ làm sai bị bắt quả tang trên băng ghi âm/ghi hình THẬT có thể dễ dàng chối tội chỉ bằng cách bóng gió rằng bằng chứng đó là do AI cắt ghép.",
                                    "Các doanh nghiệp phát triển phần mềm phát hiện video giả tạo thu được khoản lợi nhuận và cổ tức đột biến trên thị trường công nghệ mỗi khi xảy ra bê bối truyền thông lớn.",
                                    "Công dân trong kỷ nguyên truyền thông tạo sinh trở nên quá nhẹ dạ đến mức tin tưởng tuyệt đối vào mọi đoạn ghi âm chưa kiểm chứng do các cơ quan chức năng công bố.",
                                    "Hệ thống tòa án buộc phải mở rộng quy tắc tố tụng để chấp nhận cả những đoạn phim mô phỏng nghệ thuật làm vật chứng bổ trợ trong các phiên xét xử hình sự phức tạp.",
                                ],
                                "Khi công chúng biết đồ giả tràn lan, những kẻ làm sai bị bắt quả tang trên băng ghi âm/ghi hình THẬT có thể dễ dàng chối tội chỉ bằng cách bóng gió rằng bằng chứng đó là do AI cắt ghép.",
                                "Đoạn 2 giải thích rõ: 'officials or executives caught on authentic recordings need no longer refute the evidence; they need merely shrug and insinuate fabrication... the proliferation of fakes shields genuine wrongdoing'.",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C2 U10.3] Giải pháp cấu trúc mà tác giả đề xuất ở đoạn 3 nhằm bảo vệ 'epistemic commons' mà không bóp nghẹt tự do nghệ thuật/châm biếm là gì?",
                                [
                                    "Ký mật mã phần cứng chứng thực nguồn gốc ngay khoảnh khắc chụp/ghi hình kèm luật cấm mạng xã hội xóa chuỗi xuất xứ, nhằm phân biệt lời chứng thực tế với sản phẩm tổng hợp chứ không cấm hư cấu.",
                                    "Tập trung toàn bộ ngân sách công vào việc mở rộng đội ngũ kiểm chứng tin tức độc lập để giám định và bóc gỡ từng đoạn video giả sau khi chúng đã lan truyền trên mạng xã hội.",
                                    "Ban hành lệnh cấm toàn diện đối với các công cụ đồ họa tạo sinh, video mô phỏng và tác phẩm châm biếm trực tuyến nhằm loại bỏ tận gốc nguồn phát tán nội dung tổng hợp.",
                                    "Sửa đổi luật tố tụng để loại bỏ hoàn toàn băng ghi âm và hình ảnh kỹ thuật số khỏi danh mục vật chứng hợp lệ tại các phiên tòa nhằm tránh rủi ro sai lệch giám định.",
                                ],
                                "Ký mật mã phần cứng chứng thực nguồn gốc ngay khoảnh khắc chụp/ghi hình kèm luật cấm mạng xã hội xóa chuỗi xuất xứ, nhằm phân biệt lời chứng thực tế với sản phẩm tổng hợp chứ không cấm hư cấu.",
                                "Đoạn 3 nêu rõ: dịch chuyển sang 'upstream provenance' (chữ ký mật mã phần cứng + luật cấm lột metadata xuất xứ) 'not to outlaw satire..., lest heavy-handed censorship cure the disease by killing free expression, but to distinguish documented witness from synthetic invention.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C2 U10.3] Đúng hay Sai: Câu ngắn 7 từ 'Corrosive skepticism cuts deeper than naive belief.' đặt ngay sau các câu dài mở đoạn 1 là kỹ thuật chuyển nhịp 'Pithy Verdict' dùng để chốt luận điểm xoay trục của toàn bài.",
                                True,
                                "Đúng — câu ngắn đanh thép đặt sau câu nhượng bộ dài giúp đóng đinh luận điểm nghịch lý của bài vào tâm trí người đọc.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u10-l4-doctoral-policy-viva-defense-listening",
                        "title": "Bài 10.4: Luyện nghe Bảo vệ Luận án Viva Voce C2 — Defending Provenance Against Privacy & Access Critiques",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu phiên chất vấn Viva Voce bậc C2, theo dõi cách nghiên cứu sinh bảo vệ đề xuất 'chứng thực mật mã thượng nguồn' trước hai đòn phản biện sắc lẹm về quyền ẩn danh của người tố giác (whistleblowers) và khoảng cách thiết bị toàn cầu.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Phân tích kỹ thuật Viva Defense C2: không phủ nhận lỗ hổng giám khảo chỉ ra ('You've put your finger on a genuine lacuna if...'), mà phân tách 'device authenticity' khỏi 'personal identity' bằng zero-knowledge proofs!",
                                "Nghe bắt trọn vẹn 'sine qua non', 'non sequitur', 'the crux of', và Nominative Absolute trong tranh biện trực tiếp.",
                            ],
                            "introduction": "Trong một buổi Viva Voce bậc C2, giám khảo không hỏi những câu có sẵn trong sách; họ ấn ngón tay thẳng vào chỗ căng thẳng nhất trong chính giải pháp của bạn ('Nếu bắt máy ảnh ký mật mã, chẳng phải nhà báo điều tra và người tố giác ẩn danh sẽ bị lộ danh tính sao?'). Hãy nghe màn ứng đối trí tuệ bậc thầy dưới đây.",
                            "listening": _c2_listening(
                                scenario="Phiên bảo vệ chuyên khảo Tiến sĩ Luật & Công nghệ (Viva Voce) của ứng viên Elena Vance trước hai giám khảo phản biện: GS. Sterling và GS. Osei.",
                                transcript=(
                                    "Prof. Sterling (Examiner 1): Ms. Vance, your chapter on capture-time cryptographic provenance is an analytical tour de force. Yet let me press on a troubling lacuna. Were hardware signatures to become the sine qua non of courtroom and journalistic credibility, wouldn't human-rights whistleblowers filming abuses be exposed the instant their device key appeared online?\n"
                                    "Elena Vance: You've put your finger on the crux of the privacy objection, Professor, and equating cryptographic provenance with named identity surveillance would indeed be disastrous. Fortunately, that equation is a technical non sequitur. Zero-knowledge attestation separates 'what' from 'who': a camera enclave can prove mathematically that pixels were captured by an unedited physical optical sensor within a rough time window—every device serial number and GPS coordinate having been stripped irrevocably beforehand. Authenticity of capture requires zero disclosure of the photographer.\n"
                                    "Prof. Osei (Examiner 2): Trenchant distinction, Elena. Even so, billions of citizens in developing economies use older phones lacking secure hardware enclaves. Won't provenance norms disenfranchise citizen witnesses across the Global South?\n"
                                    "Elena Vance: They certainly would, were cryptographic signing treated as an exclusive admissibility gate. My chapter therefore stipulates an asymmetric evidentiary rule: cryptographic provenance grants positive proof of capture, yet its absence must never trigger automatic dismissal—corroborating metadata, multi-angle witness accounts, and open-source geolocation remaining co-equal avenues of proof during a decade-long hardware transition."
                                ),
                                transcript_vi=(
                                    "GS. Sterling (Giám khảo 1): Cô Vance, chương viết của cô về chứng thực nguồn gốc mật mã ngay tại thời điểm ghi hình là một công trình phân tích bậc thầy. Tuy nhiên, hãy để tôi truy vấn sâu vào một khoảng trống đáng lo ngại. Giá như chữ ký phần cứng trở thành điều kiện tiên quyết sống còn của độ tin cậy tại tòa án và báo chí, chẳng phải những người tố giác nhân quyền quay phim các vụ lạm quyền sẽ bị lộ danh tính ngay khoảnh khắc khóa thiết bị của họ xuất hiện trên mạng sao?\n"
                                    "Elena Vance: Giáo sư đã chạm đúng điểm mấu chốt cốt tử của phản biện về quyền riêng tư, và việc đánh đồng chứng thực nguồn gốc mật mã với giám sát định danh cá nhân quả thực sẽ là thảm họa. May mắn thay, phép đánh đồng đó là một suy luận phi logic về mặt kỹ thuật (non sequitur). Chứng thực không tiết lộ tri thức (Zero-knowledge attestation) tách bạch chữ 'cái gì' khỏi chữ 'ai': chip bảo mật máy ảnh có thể chứng minh bằng toán học rằng các điểm ảnh được thu nhận bởi một cảm biến quang học vật lý chưa qua cắt ghép trong một khung thời gian tương đối—sau khi mọi số sê-ri thiết bị và tọa độ GPS đã được lột bỏ không thể khôi phục từ trước. Tính xác thực của hành vi ghi hình không đòi hỏi tiết lộ bất kỳ thông tin nào về người chụp.\n"
                                    "GS. Osei (Giám khảo 2): Một sự phân tách rất sắc lẹm, Elena. Dẫu vậy, hàng tỷ công dân ở các nền kinh tế đang phát triển vẫn dùng điện thoại đời cũ không có chip bảo mật phần cứng. Liệu quy chuẩn chứng thực nguồn gốc có tước mất tiếng nói của các nhân chứng công dân ở Nam Bán cầu không?\n"
                                    "Elena Vance: Chắc chắn điều đó sẽ xảy ra nếu chữ ký mật mã bị biến thành cánh cổng điều kiện duy nhất để được chấp nhận làm bằng chứng. Vì thế, chương luận án của tôi quy định rõ một quy tắc chứng cứ bất đối xứng: chữ ký nguồn gốc mang lại bằng chứng xác nhận dương tính, song sự vắng mặt của nó không bao giờ được dẫn tới việc bác bỏ tự động—dữ liệu phụ trợ đối chứng, lời khai nhân chứng đa góc quay và định vị nguồn mở vẫn duy trì vai trò các kênh chứng minh bình đẳng trong suốt thập kỷ chuyển giao phần cứng."
                                ),
                                key_expressions=[
                                    "You've put your finger on the crux of... (cách ghi nhận câu hỏi hóc búa của giám khảo đầy tự tin và tôn trọng bậc C2)",
                                    "Fortunately, that equation is a technical non sequitur (vạch rõ vì sao nỗi sợ không tất yếu suy ra từ cơ chế kỹ thuật)",
                                    "every device serial number... having been stripped irrevocably beforehand (Perfect Passive Nominative Absolute nén quy trình bảo vệ ẩn danh)",
                                    "They certainly would, were cryptographic signing treated as... (Ellipsis + Đảo ngữ điều kiện loại 2 cực kỳ tự nhiên trong tranh biện nói!)",
                                ],
                                listening_strategy="Theo dõi cách Elena hóa giải trọn vẹn cả 2 đòn công kích: (1) Đòn Quyền ẩn danh -> hóa giải bằng Zero-knowledge attestation (chứng minh cảm biến quang học thật mà xóa sạch serial/GPS); (2) Đòn Bất bình đẳng thiết bị Nam Bán cầu -> hóa giải bằng Asymmetric Evidentiary Rule (có chữ ký = bằng chứng dương tính; chưa có chữ ký = KHÔNG bị loại tự động, vẫn xét qua đa nguồn truyền thống).",
                            ),
                            "guided_practice": {
                                "title": "Giải phẫu 2 Tuyệt chiêu Ứng đối Viva Voce của Elena Vance",
                                "steps": [
                                    "Chú ý câu mở đầu lượt trả lời thứ 2 của Elena: 'They certainly would [= disenfranchise citizen witnesses], were cryptographic signing treated as an exclusive admissibility gate.' — thấy sự kết hợp giữa Ellipsis + Conditional Inversion tạo độ đĩnh đạc tuyệt đối!",
                                    "Giải thích thế nào là 'asymmetric evidentiary rule' (quy tắc chứng cứ bất đối xứng: đủ để khẳng định thật, nhưng thiếu không có nghĩa là giả!).",
                                ],
                                "worked_example": "Validate examiner's crux -> expose non sequitur or boundary condition via elliptical inversion ('They certainly would, were X treated as...') -> present institutional safeguard.",
                            },
                            "independent_practice": {
                                "title": "Luyện nói Bảo vệ Luận điểm Viva Voce 2 phút trước 2 câu hỏi sắc nhọn",
                                "task": "Chọn luận điểm từ một bài viết C2 trước của bạn, tự đặt 1 câu hỏi tấn công về quyền riêng tư/chi phí và 1 câu hỏi tấn công về công bằng tiếp cận, sau đó thu âm 2 phút trả lời dùng 'You've put your finger on the crux of...', 'non sequitur' (hoặc 'lacuna'), và 'It certainly would, were...'.",
                                "self_check": [
                                    "Ngữ điệu đĩnh đạc của một học giả đồng cấp, không bối rối xin lỗi cũng không gắt gỏng.",
                                    "Có ít nhất 1 câu kết hợp Ellipsis với Đảo ngữ điều kiện.",
                                ],
                            },
                            "summary": [
                                "Viva Voce bậc C2 là cuộc đối thoại trí tuệ đỉnh cao: lắng nghe thấu đáo điểm mấu chốt ('crux / lacuna') của giám khảo, bóc tách các suy luận chưa tất yếu ('non sequitur') và bảo vệ luận án bằng thiết kế quy tắc tinh tế.",
                            ],
                            "knowledge_connection": {
                                "previous": "Đào sâu và hoàn thiện chính giải pháp của bài đọc 'The Liar's Dividend' (Bài 10.3) qua lăng kính phản biện đa chiều.",
                                "next": "Bước vào Bài 10.5 — BÀI CAPSTONE CUỐI CÙNG CỦA TOÀN BỘ CHƯƠNG TRÌNH TIẾNG ANH BEARLINGO (CEFR C2 Mastery Capstone).",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U10.4] Elena Vance giải thích vì sao việc đánh đồng 'chứng thực nguồn gốc mật mã' với 'làm lộ danh tính người tố giác' là một 'technical non sequitur' bằng cơ chế nào?",
                                [
                                    "Chứng thực không tiết lộ tri thức (zero-knowledge attestation) cho phép chứng minh điểm ảnh thu từ cảm biến quang học thật chưa cắt ghép sau khi đã lột bỏ vĩnh viễn số sê-ri thiết bị và tọa độ GPS.",
                                    "Tất cả nhà báo điều tra và người tố giác vi phạm nhân quyền sẽ được tổ chức giám sát độc lập cấp riêng thiết bị ghi hình vệ tinh mã hóa ẩn danh hoàn toàn miễn phí.",
                                    "Hệ thống tòa án và cơ quan báo chí chỉ áp dụng quy trình kiểm tra chữ ký mật mã cho tài liệu trong phòng họp kín, không bao giờ kiểm tra video quay ngoài thực địa.",
                                    "Mọi số sê-ri máy ảnh và tọa độ GPS gốc vẫn được đính kèm trong tệp tin nhưng chỉ gửi riêng cho các tập đoàn mạng xã hội lưu giữ bảo mật theo thỏa thuận nội bộ.",
                                ],
                                "Chứng thực không tiết lộ tri thức (zero-knowledge attestation) cho phép chứng minh điểm ảnh thu từ cảm biến quang học thật chưa cắt ghép sau khi đã lột bỏ vĩnh viễn số sê-ri thiết bị và tọa độ GPS.",
                                "Elena tách rõ 'what' khỏi 'who': chứng minh cảm biến vật lý thật trong khi 'every device serial number and GPS coordinate having been stripped irrevocably beforehand.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C2 U10.4] Để ngăn nguy cơ tước mất tiếng nói của công dân dùng điện thoại đời cũ ở các nước đang phát triển, Elena thiết kế quy tắc pháp lý nào?",
                                [
                                    "Quy tắc chứng cứ bất đối xứng: chữ ký mật mã mang lại bằng chứng xác thực dương tính, nhưng việc thiếu chữ ký không bao giờ dẫn tới bác bỏ tự động—các kênh đối chứng đa góc quay và định vị nguồn mở vẫn có giá trị chứng minh ngang hàng.",
                                    "Trì hoãn vô thời hạn việc triển khai chữ ký nguồn gốc mật mã trên toàn cầu trong ít nhất năm mươi năm nữa cho tới khi mọi thiết bị di động cũ bị loại bỏ hoàn toàn.",
                                    "Áp dụng cơ chế lọc kỹ thuật thống nhất chỉ cho phép hình ảnh và video xuất phát từ điện thoại có chip bảo mật đời mới được đăng tải lên các nền tảng tin tức công cộng.",
                                    "Yêu cầu các chính phủ trợ cấp bắt buộc mọi công dân tại các nền kinh tế đang phát triển phải đổi sang điện thoại tích hợp chip phần cứng mới trong vòng mười hai tháng.",
                                ],
                                "Quy tắc chứng cứ bất đối xứng: chữ ký mật mã mang lại bằng chứng xác thực dương tính, nhưng việc thiếu chữ ký không bao giờ dẫn tới bác bỏ tự động—các kênh đối chứng đa góc quay và định vị nguồn mở vẫn có giá trị chứng minh ngang hàng.",
                                "Lượt cuối Elena nêu rõ 'asymmetric evidentiary rule': 'cryptographic provenance grants positive proof..., yet its absence must never trigger automatic dismissal...'.",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C2 U10.4] Đúng hay Sai: Câu mở đầu của Elena 'They certainly would, were cryptographic signing treated as an exclusive admissibility gate' sử dụng phép lược bỏ sau modal 'would' kết hợp đảo ngữ câu điều kiện loại 2.",
                                True,
                                "Đúng — 'They certainly would [disenfranchise citizen witnesses]' lược bỏ toàn bộ cụm động từ đã biết, nối thẳng vào đảo ngữ giả định 'were cryptographic signing treated as...'.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c2-u10-l5-cefr-c2-mastery-capstone",
                        "title": "Bài 10.5: Capstone CEFR C2 — Tiểu luận Tổng hợp Biện chứng – Tu từ & Bảo vệ Viva Voce Đỉnh cao",
                        "skill_focus": "writing",
                        "objective": "Hoàn thành Tiểu luận Tổng hợp Biện chứng & Phân tích Diễn ngôn chuẩn định hướng CEFR C2 (330–390 từ) cùng phiên Bảo vệ Viva Voce 3 phút—kết tinh toàn bộ nghệ thuật ngôn từ, tư duy biện chứng và nhạc tính văn xuôi của bậc Tinh thông.",
                        "estimated_minutes": 35,
                        "content": {
                            "learning_objectives": [
                                "Sáng tác một tiểu luận C2 hoàn chỉnh (330–390 từ) đạt sự thống nhất giữa tầm vóc tư tưởng (tổng hợp biện chứng vượt trên hai học thuyết đối cực + phê bình khung ẩn dụ/nhận thức luận) và nghệ thuật biểu đạt (Semantic Prosody, Subjunctive/'lest', Ellipsis & Inverted Conditionals, Litotes, Nominative Absolutes, Resumptive Modifiers, Periodic-to-Pithy Cadence & Chiasmus/Antithesis).",
                                "Thực hiện bài Bảo vệ Viva Voce 3 phút tự tin tháo gỡ hai chất vấn sắc nhọn ở cấp độ chuyên gia.",
                            ],
                            "introduction": "Chào mừng bạn đến với cột mốc cuối cùng của hành trình 300 bài học tiếng Anh chuẩn định hướng CEFR A1 → C2 trên BEARLINGO! Ở đỉnh cao C2 này, kỹ thuật không còn lộ ra như những công thức ngữ pháp rời rạc: mọi phép đảo ngữ, mỗi chữ 'lest', mỗi nhịp dừng Resumptive Modifier hay câu ngắn 6 chữ hạ búa đều phục vụ tự nhiên cho một tư duy sáng trong, nhân bản và sâu sắc.",
                            "grammar": [
                                {
                                    "title": "Bản Giao hưởng Cú pháp – Phong cách Của Một Tiểu luận Capstone CEFR C2",
                                    "formula": "1. Framing & Tonal Hook (Reframing an orthodoxy / Conceptual Metaphor critique + Pithy Verdict) -> 2. Dialectical Unmasking (Exposing the shared blind spot of rival camps + Litotes & Semantic Prosody) -> 3. Multi-Tiered Synthesis (Nominative Absolute + Resumptive Modifier + Subjunctive/'lest' safeguards) -> 4. Resonant Close (Periodic build -> Antithesis or Chiasmus)",
                                    "usage": "Chuẩn mực thẩm định cao nhất dành cho tiểu luận học giả, bài bình luận chính sách xuất sắc và diễn văn trí thức quốc tế.",
                                    "examples": [
                                        "Expertise without democratic contestability hardens into technocracy; populism without empirical guardrails dissolves into demagoguery.",
                                    ],
                                    "common_mistakes": [
                                        "Cố nhồi mọi từ hiếm vào cùng một câu làm đứt mạch 'lucid precision' — hãy nhớ: sự trong sáng minh triết ('lucidity') luôn là vương miện của C2!",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Bảo vệ Viva Voce Capstone C2 (3 phút): Chuyên môn Kỹ trị và Trách nhiệm Dân chủ trong Khủng hoảng Phức hợp",
                                "scenario": "Bạn trình bày luận điểm cốt lõi (90 giây) và trả lời chất vấn Viva Voce (90 giây) về thế lưỡng nan: trong khủng hoảng khí hậu/dịch tễ, xã hội nên trao toàn quyền cho hội đồng chuyên gia độc lập hay đưa mọi quyết định ra trưng cầu ý dân?",
                                "sample_dialogue": [
                                    "Thesis Statement: Contemporary governance seems trapped between two mirrored pathologies: uncritical technocracy, which treats value-laden trade-offs as esoteric engineering equations, and cynical populism, which dismisses empirical consensus as elite obfuscation. Fiercely though these camps clash, both conflate two distinct questions—namely, 'What are the physical facts?' and 'Which social costs ought we to bear?'",
                                    "Examiner Challenge: Doesn't inviting lay citizens into technical trade-offs inevitably yield simplistic, short-term myopia?",
                                    "Viva Defense: It certainly would, were public participation reduced to unbriefed opinion polls. Randomly selected citizens' assemblies—briefed over weeks by competing scientists whose models remain open to cross-examination—tell a remarkably different story. Empirical uncertainty having been distilled into lucid vernacular without patronizing spin, lay panels consistently endorse longer-term climate safeguards than election-bound politicians dare propose. Science maps the causal terrain; democratic deliberation chooses the destination. Confuse the two, and both expertise and legitimacy erode together.",
                                ],
                                "useful_phrases": [
                                    "Fiercely though these camps clash, both conflate two distinct questions: namely, ...",
                                    "It certainly would, were [process] reduced to [flawed version].",
                                    "[Complex input] having been distilled into lucid vernacular without patronizing spin, ...",
                                    "Science maps the causal terrain; democratic deliberation chooses the destination.",
                                ],
                                "pronunciation_focus": "Điều khiển toàn bộ dải động lực giọng nói (prosodic dynamics): thư thái và sắc sảo khi phân tích hai cực, nhanh gọn quyết đoán ở câu Ellipsis ('It certainly would, were...'), và lắng sâu đầy uy lực ở câu đối ngẫu kết thúc.",
                            },
                            "writing": {
                                "prompt": "Viết Tiểu luận Tổng hợp Biện chứng & Tu từ Capstone C2 (330–390 từ) cho đề tài: 'In an era of complex technological and ecological crises, how should societies reconcile specialist scientific authority with democratic accountability?' (hoặc đề tài tương đương về Tự động hóa Trí thức & Phẩm giá Tư duy Con người).",
                                "word_count_target": "330–390 từ",
                                "instructions": "Triển khai 4 đoạn hoàn chỉnh. Bắt buộc vận dụng tự nhiên, trong sáng và chuẩn xác tối thiểu 6 dấu ấn C2: (1) Semantic Prosody tinh chuẩn (ostensible, insidious, paucity, myopia, untenable, incommensurable...), (2) Mandative/Formulaic Subjunctive hoặc 'lest', (3) Đảo ngữ điều kiện hoặc Concessive Verb Fronting + Ellipsis ('do so / if so'), (4) Litotes / Calibrated Understatement, (5) Nominative Absolute, (6) Resumptive Modifier + Nhịp Periodic-to-Pithy / Chiasmus.",
                                "sample_answer": (
                                    "Whenever societies confront systemic crises—be they pandemic waves, grid decarbonization, or frontier AI governance—public debate swiftly polarizes between two entrenched orthodoxies. "
                                    "Technocratic purists contend that complex risk modeling exceeds lay comprehension, leaving insulated expert commissions as the sole bulwark against short-term electoral myopia. "
                                    "Populist critics champion the stark antithesis, dismissing scientific consensus itself as a glossy veneer for unaccountable administrative power.\n\n"
                                    "Fiercely though these camps clash, both rest on a pernicious conflation—treating empirical forecasting and normative value choice as though they were a single act. "
                                    "They are not. "
                                    "Epidemiologists and climate physicists can estimate with falsifiable rigor how rapidly an aquifer depletes under current extraction; yet deciding how painful conservation quotas ought to be shared between smallholder farms and semiconductor fabs involves fundamentally incommensurable civic values. "
                                    "Try as technocrats might to subsume ethical trade-offs under neutral cost-benefit spreadsheets, reifying political choices into 'pure science' proves anything but stabilizing. "
                                    "Citizens denied a voice in the trade-offs soon reject the underlying data as well—an insidious backlash whereby overreaching expertise undermines its own authority.\n\n"
                                    "Escaping that deadlock demands institutional division of labor rather than simplistic deference or reflexive distrust. "
                                    "Independent research bodies having mapped the physical constraints and uncertainty bands first—their raw models open to trenchant peer replication, lest groupthink go unchallenged—deliberative citizens' assemblies and elected parliaments must then weigh competing social priorities in plain daylight. "
                                    "Constitutional charters should expressly stipulate that emergency decrees disclose both the empirical heuristics relied upon and the normative assumptions chosen, and that dissent not be suppressed behind closed advisory doors.\n\n"
                                    "Epistemic humility is the sine qua non of durable self-government. "
                                    "Where insulated technocracy breeds alienation, unmoored populism courts catastrophe. "
                                    "Science illuminates what is possible, yet democracy must answer for what is just—and societies remain free only when neither usurps the province of the other. In practice, that constitutional balance requires citizens who respect empirical rigor without surrendering moral agency, alongside specialists who communicate uncertainty candidly without mistaking technical credentials for sovereign political authority."
                                ),
                                "rubric": [
                                    "Điểm mạnh về Tư tưởng Biện chứng & Nhận thức luận C2: Tách bạch sắc lẹm hai bình diện ('empirical forecasting' vs. 'incommensurable normative choices') để giải thích vì sao kỹ trị vượt quyền lại tự hủy hoại uy tín dữ liệu, từ đó kiến tạo phân công thể chế hai pha chặt chẽ; cần cải thiện nếu lập luận trung dung mờ nhạt.",
                                    "Điểm mạnh về Nhạc tính & Kiến trúc Câu C2: Phối nhịp bậc thầy—từ câu phân tích 28 từ hạ xuống câu phán quyết 3 từ đanh gọn ('They are not.'), từ câu chu kỳ dài có Nominative Absolute + cụm chêm '—their raw models open to trenchant peer replication, lest groupthink go unchallenged—' tiến tới kết bài gồm câu tuyên ngôn 'sine qua non', Antithesis và đối xứng triết học.",
                                    "Điểm mạnh về Độ Tinh khiết Từ vựng & Ngữ pháp: 0 lỗi tautology, 0 mixed metaphor, 0 dangling participle; toàn bộ Subjunctive ('be they', 'lest groupthink go', 'stipulate that... decrees disclose... and that dissent not be suppressed'), Verb Fronting ('Try as technocrats might'), Resumptive/Summative ('—an insidious backlash whereby...') đạt độ chuẩn xác tuyệt đối.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Tổng duyệt 8 Dấu ấn C2 Hội tụ trong Tiểu luận Mẫu Capstone",
                                "steps": [
                                    "Định vị câu ngắn 3 từ ở đoạn 2 ('They are not.') đặt ngay sau câu 24 từ — cảm nhận lực phanh nhịp đọc tức thì!",
                                    "Kiểm tra đoạn 3: Nominative Absolute ('Independent research bodies having mapped...') + cụm chêm có 'lest' ('—their raw models open..., lest groupthink go unchallenged—') + chuỗi Mandative Subjunctive kép ('stipulate that... decrees disclose... and that dissent not be suppressed').",
                                ],
                                "worked_example": "Complete harmony of thought, structure, prosody, and micro-grammatical precision = CEFR-oriented C2 Mastery.",
                            },
                            "independent_practice": {
                                "title": "Sáng tác Tiểu luận Capstone C2 (330–390 từ) & Bảo vệ Viva Voce 3 phút",
                                "task": "Viết bài Tiểu luận Capstone C2 (330–390 từ) bằng trọn vẹn tâm huyết và kỹ nghệ bạn đã tích lũy, tự kiểm định khắt khe qua từng dòng rubric, sau đó thực hiện buổi Bảo vệ Viva Voce 3 phút.",
                                "self_check": [
                                    "Độ dài 330–390 từ, có ít nhất 1 cặp Periodic-to-Pithy tương phản độ dài câu rõ rệt.",
                                    "Tích hợp tự nhiên >= 6 dấu ấn cú pháp & từ vựng C2 mà văn phong vẫn 'lucid' (trong vắt, tự nhiên, không phô trương nặng nề).",
                                ],
                            },
                            "summary": [
                                "Chúc mừng bạn đã hoàn thành trọn vẹn 50 bài học của Giáo trình Mẫu English C2 (Proficiency) — khép lại chuỗi 300 bài học tiếng Anh toàn diện A1 → C2 của BEARLINGO! Hãy hoàn thành Unit 10 Assessment, Module 5 Assessment và Final Assessment CEFR C2 (12 câu) để xác lập cột mốc Tinh thông.",
                            ],
                            "knowledge_connection": {
                                "previous": "Hội tụ toàn bộ chiều sâu ngôn ngữ, tu từ, văn chương, triết học và đa thanh ghi từ Unit 1 đến Unit 10 của C2.",
                                "next": "Hoàn thành kỳ Kiểm tra Tổng kết CEFR C2 (Final Assessment — 12 câu đa kỹ năng) với mục tiêu đạt >= 70%.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C2 U10.5] Chọn đoạn trích hội tụ chuẩn xác nhất cả Nominative Absolute, Subjunctive với 'lest', Mandative Subjunctive phủ định và từ vựng học giả C2:",
                                [
                                    "Physical constraints having been mapped—models remaining open to replication, lest groupthink go unchallenged—charters stipulate that dissent not be suppressed.",
                                    "Physical constraints had been mapped—models open, lest groupthink goes unchallenged—charters stipulate that dissent don't be suppressed.",
                                    "Having mapped physical constraints, charters stipulate an indispensable essential sine qua non, lest groupthink does not go.",
                                    "Try although technocrats reify data, dissent was experienced suboptimally by a non sequitor.",
                                ],
                                "Physical constraints having been mapped—models remaining open to replication, lest groupthink go unchallenged—charters stipulate that dissent not be suppressed.",
                                "Chuẩn xác tuyệt đối trên cả 4 cấu trúc: 'constraints having been mapped' (Nominative Absolute), 'lest groupthink go' (Subjunctive sau lest), và 'stipulate that dissent not be suppressed' (Mandative Subjunctive phủ định bị động).",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C2 U10.5] Điền thuật ngữ Latin học thuật (3 từ, mang nghĩa 'điều kiện tiên quyết sống còn không thể thiếu' — không kèm 'indispensable'): 'Independent judicial recourse remains the ___ ___ ___ of accountable algorithmic governance.'",
                                ["sine qua non"],
                                "'the sine qua non of [X]' = điều kiện tiên quyết sống còn mà thiếu nó thì [X] không thể tồn tại.",
                                hint="3 từ Latin: s___ q___ n___",
                            ),
                            _order(
                                "[C2 U10.5] Sắp xếp các cụm thành câu kết đối ngẫu chuẩn mực của Tiểu luận Capstone C2:",
                                ["Where insulated technocracy", "breeds alienation,", "unmoored populism", "courts", "systemic catastrophe."],
                                "Phép đối ngẫu Antithesis 2 vế cân xứng từng từ loại ('insulated technocracy / breeds / alienation' <-> 'unmoored populism / courts / systemic catastrophe').",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C2 Unit 10 Assessment] Chọn câu hoàn toàn tránh được lỗi Tautology khi sử dụng thuật ngữ 'sine qua non' và đúng chính tả 'non sequitur':",
                        [
                            "Open data custody is the sine qua non of replication; claiming otherwise from a single breach is a non sequitur.",
                            "Open data custody is an essential, indispensable sine qua non; claiming otherwise is a non sequitor.",
                            "Open data custody fills a lacuna in my coat pocket and is a simplistic tour de forces.",
                            "Entrenched critiques dislodged trenchant bureaucratic habits via non sequitors.",
                        ],
                        "Open data custody is the sine qua non of replication; claiming otherwise from a single breach is a non sequitur.",
                        "Dùng gọn 'the sine qua non of' (không lặp nghĩa 'essential, indispensable') và viết đúng chính tả 'non sequitur' (đuôi '-tur').",
                    ),
                    _fill(
                        "[C2 Unit 10 Assessment] Điền danh từ gốc Latin (6 chữ cái, chỉ 'khoảng trống / lỗ hổng bỏ khuyết trong văn liệu học thuật hoặc đạo luật'): 'Comparative archival research filled a long-standing ___ in early maritime labor history.'",
                        ["lacuna"],
                        "'fill a long-standing/glaring lacuna in...' = lấp đầy một khoảng trống tri thức/văn liệu.",
                        hint="Danh từ 6 chữ cái bắt đầu bằng 'lac...'",
                    ),
                    _tf(
                        "[C2 Unit 10 Assessment] Đúng hay Sai: Trong kỹ thuật phối nhịp văn xuôi C2, việc đặt một câu phán quyết ngắn đanh gọn (5–8 từ) ngay sau một câu chu kỳ phức hợp dài (35–40 từ) giúp tạo tương phản âm điệu và khắc sâu luận điểm.",
                        True,
                        "Đúng — kỹ thuật 'Periodic-to-Pithy Cadence' biến sự thay đổi độ dài câu thành công cụ tu từ mạnh mẽ, tránh sự đều đều đơn điệu.",
                    ),
                    _order(
                        "[C2 Unit 10 Assessment] Sắp xếp các cụm thành câu ứng đối Viva Voce kết hợp Ellipsis và Đảo ngữ điều kiện loại 2:",
                        ["Such norms", "certainly would exclude", "citizen witnesses,", "were cryptographic signing", "made an exclusive", "admissibility gate."],
                        "Cấu trúc 'would..., were [Subject] + V3' thể hiện phong thái phản biện học giả tự nhiên và chặt chẽ bậc C2.",
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[C2 Module 5 Assessment] Chọn phương án nhận xét ĐÚNG nhất về sự khác biệt giữa 'accessible prose' và 'simplistic prose' ở trình độ C2:",
                [
                    "'Accessible prose' chưng cất cơ chế phức tạp thành ngôn ngữ sáng rõ mà bảo toàn đầy đủ điều kiện sự thật; 'simplistic prose' cắt xén thô thiển các biến số quan trọng làm bóp méo bản chất.",
                    "Cả 'accessible prose' lẫn 'simplistic prose' đều là những cách khen ngợi tích cực dành cho các nhà truyền thông khoa học viết ngắn gọn dễ hiểu cho đại chúng.",
                    "'Simplistic prose' thường chèn dày đặc các thuật ngữ chuyên ngành bí hiểm ('esoteric') và cụm danh từ hóa pháp chế nặng nề hơn hẳn so với 'accessible prose'.",
                    "'Accessible prose' luôn đòi hỏi chuyên gia sử dụng giọng điệu dỗ dành bề trên ('patronizing') và lược bỏ các ngoại lệ thống kê để tránh làm công chúng hoang mang.",
                ],
                "'Accessible prose' chưng cất cơ chế phức tạp thành ngôn ngữ sáng rõ mà bảo toàn đầy đủ điều kiện sự thật; 'simplistic prose' cắt xén thô thiển các biến số quan trọng làm bóp méo bản chất.",
                "Phân biệt chuẩn xác cặp Semantic Prosody cốt lõi của truyền thông chuyên gia C2.",
            ),
            _mcq(
                "[C2 Module 5 Assessment] Trong bài đọc 'The Liar's Dividend', vì sao sự tràn lan của deepfakes lại có lợi cho một kẻ tham nhũng bị ghi âm trên băng THẬT?",
                [
                    "Vì sự hoài nghi phổ biến cho phép kẻ đó dễ dàng chối bỏ bằng chứng xác thực chỉ bằng cách bóng gió rằng đoạn băng là sản phẩm cắt ghép nhân tạo.",
                    "Vì các mô hình AI tạo sinh hiện đại có thể tự động xâm nhập và xóa sạch mọi bản ghi âm gốc lưu trữ trên hệ thống máy chủ chứng cứ của tòa án.",
                    "Vì công chúng trong kỷ nguyên số luôn nhẹ dạ tin tưởng tuyệt đối vào mọi đoạn ghi âm chưa kiểm chứng miễn là chúng được chia sẻ rộng rãi trên mạng xã hội.",
                    "Vì quy trình gắn chữ ký mật mã phần cứng ngay tại thời điểm ghi hình đã vô tình làm lộ danh tính cá nhân của thẩm phán và nhân chứng trước phiên xử.",
                ],
                "Vì sự hoài nghi phổ biến cho phép kẻ đó dễ dàng chối bỏ bằng chứng xác thực chỉ bằng cách bóng gió rằng đoạn băng là sản phẩm cắt ghép nhân tạo.",
                "Đó chính là nghịch lý 'cổ tức của kẻ nói dối': đồ giả tràn lan tạo lá chắn chối tội cho hành vi sai trái có thật.",
            ),
            _fill(
                "[C2 Module 5 Assessment] Điền tính từ C2 (9 chữ cái, bắt đầu bằng 'trench...', mang nghĩa 'sắc lẹm, đanh thép đi thẳng vào trọng tâm', phân biệt với 'entrenched'): 'Her ___ cross-examination exposed the causal gap in the defense's econometrics.'",
                ["trenchant"],
                "'trenchant cross-examination/critique' = màn chất vấn/phê bình sắc lẹm đanh thép.",
                hint="Tính từ 9 chữ cái: trench___",
            ),
            _tf(
                "[C2 Module 5 Assessment] Đúng hay Sai: Chèn một mệnh đề nhượng bộ ngắn 6–10 từ giữa cặp dấu gạch ngang ngay sau chủ ngữ ('Polycentric governance—for all its initial friction—outperforms distant quotas') là kỹ thuật C2 hợp lệ để hóa giải phản biện phụ mà không làm đứt mạch chính.",
                True,
                "Đúng — kỹ thuật 'parenthetical pre-emption' giúp bài viết C2 xử lý phản biện gọn gàng, thanh thoát không cần công thức chuyển đoạn nặng nề.",
            ),
        ],
    }
]


EN_C2_FINAL_ASSESSMENT: list[dict] = [
    # Q1 — Unit 1: Semantic Prosody & Formulaic/Mandative Subjunctive + Lest
    _mcq(
        "[C2 Final Q1 — Unit 1] Chọn câu chuẩn xác tuyệt đối cả về Semantic Prosody lẫn Thức Giả định sau 'stipulate that' và 'lest':",
        [
            "Ostensibly drafted to streamline appeals, the equivocal clause risked insidious abuse; parliament therefore stipulated that every ministerial waiver be published within forty-eight hours, lest private discretion erode statutory rigor.",
            "Ostentatiously drafted to streamline routine appeals, the equivocal clause encouraged benign oversight; parliament therefore stipulated that every ministerial waiver is published within forty-eight hours, lest private discretion erodes statutory rigor.",
            "Suffices it to say that an insidious reform brought steadfast paucity to the charter; parliament therefore stipulated that every ministerial waiver will be published within forty-eight hours, lest private discretion does not erode statutory rigor.",
            "Far was it from parliament to remain complicit with equivocal drafts; legislators therefore stipulated that every ministerial waiver submits full public logs within forty-eight hours, lest private discretion was eroding statutory rigor.",
        ],
        "Ostensibly drafted to streamline appeals, the equivocal clause risked insidious abuse; parliament therefore stipulated that every ministerial waiver be published within forty-eight hours, lest private discretion erode statutory rigor.",
        "Chuẩn xác cả 5 điểm C2: 'Ostensibly', 'equivocal', 'insidious abuse', 'stipulated that every... waiver be published' (Mandative Subjunctive) và 'lest private discretion erode' (Subjunctive không '-s', không 'not').",
        "grammar_practice",
    ),
    # Q2 — Unit 2: Formal Conditional Inversion & Verbal Substitution (do so)
    _mcq(
        "[C2 Final Q2 — Unit 2] Chọn câu kết hợp đúng Đảo ngữ câu điều kiện phủ định và phép thế 'do so / doing so' bậc C2:",
        [
            "Had the clearinghouse not isolated legacy ledgers last autumn, regional banks would have faced cascading defaults; operators tempted to defer isolation today risk rendering contingency plans untenable.",
            "Hadn't the clearinghouse isolated legacy ledgers last autumn, regional banks would have faced cascading defaults; the second ledger contained reporting errors and the third did so too.",
            "Weren't the clearinghouse to isolate legacy ledgers this autumn, regional banks would face cascading defaults; operators reverting back to past history risk rendering plans unattainable.",
            "Should any accounting discrepancy arises during quarterly clearing, regional operators doing so risk reverting back immediately to past practices and rendering contingency plans untenable.",
        ],
        "Had the clearinghouse not isolated legacy ledgers last autumn, regional banks would have faced cascading defaults; operators tempted to defer isolation today risk rendering contingency plans untenable.",
        "Đảo ngữ loại 3 phủ định chuẩn ('Had + Subject + not + V3', không viết tắt 'Hadn't') kết hợp chuẩn 'rendering contingency plans untenable'; câu B dùng sai 'did so' cho stative verb 'contained' và viết tắt 'Hadn't'.",
        "grammar_practice",
    ),
    # Q3 — Unit 3: Litotes, Understatement & Pragmatic Subtext
    _mcq(
        "[C2 Final Q3 — Unit 3] Khi một báo cáo thẩm định C2 nhận xét: 'While not altogether devoid of anecdotal color, the former governor's account of the liquidity rescue proves—to put it charitably—less than forthcoming on pre-crisis leverage approvals', người viết đang truyền tải đánh giá gì?",
        [
            "Cuốn hồi ký có đôi chút chi tiết giai thoại sinh động, nhưng đã che giấu và thiếu trung thực nghiêm trọng về việc phê duyệt đòn bẩy nợ trước khủng hoảng.",
            "Cựu thống đốc đã công khai đầy đủ, minh bạch và với tinh thần khoan dung đáng khen ngợi toàn bộ hồ sơ phê duyệt đòn bẩy nợ trước khi khủng hoảng thanh khoản bùng phát.",
            "Cuốn hồi ký hoàn toàn khô khan không có lấy một chi tiết giai thoại sinh động nào, nhưng phần công bố số liệu phê duyệt đòn bẩy trước khủng hoảng lại rất trung thực.",
            "Người viết đánh giá cao độ minh bạch của hồ sơ đòn bẩy nợ nhưng khuyên cựu thống đốc nên bổ sung thêm nhiều giai thoại hậu trường thú vị hơn trong lần tái bản tới.",
        ],
        "Cuốn hồi ký có đôi chút chi tiết giai thoại sinh động, nhưng đã che giấu và thiếu trung thực nghiêm trọng về việc phê duyệt đòn bẩy nợ trước khủng hoảng.",
        "Litotes 'not altogether devoid of anecdotal color' công nhận dè sẻn phần phụ, trước khi cụm '—to put it charitably—less than forthcoming' giáng đòn phê phán sự thiếu trung thực về trách nhiệm chính.",
        "reading_comprehension",
    ),
    # Q4 — Unit 4: Nominative Absolute Constructions
    _mcq(
        "[C2 Final Q4 — Unit 4] Chọn câu sử dụng cấu trúc Nominative Absolute chuẩn ngữ pháp C2 (không mắc lỗi comma splice hay dangling participle):",
        [
            "Inviolable biophysical thresholds having been ring-fenced by statute, secondary development zones could then internalize restoration costs without endangering primary wetlands.",
            "Inviolable biophysical thresholds had been ring-fenced by regional statute, secondary development zones could then internalize restoration costs without endangering wetlands.",
            "Having been ring-fenced strictly by regional statute, municipal developers could then internalize restoration costs across secondary zones without endangering primary wetlands.",
            "Inviolable biophysical thresholds were ring-fenced by statute, incommensurable tenants having subsumed secondary development zones without internalizing restoration costs.",
        ],
        "Inviolable biophysical thresholds having been ring-fenced by statute, secondary development zones could then internalize restoration costs without endangering primary wetlands.",
        "Chủ ngữ riêng 'Inviolable biophysical thresholds' đi cùng phân từ hoàn thành bị động 'having been ring-fenced' tạo thành Perfect Passive Nominative Absolute nén trọn điều kiện tầng 1.",
        "grammar_practice",
    ),
    # Q5 — Unit 4: Philosophical Lexis (tenet vs. tenant, subsume, incommensurable)
    _fill(
        "[C2 Final Q5 — Unit 4] Điền động từ C2 (8 chữ cái, chia ngôi thứ 3 số ít từ động từ gốc 7 chữ cái mang nghĩa 'thu nạp/bao hàm các hạt nhân hợp lý của những mô hình hẹp trước đó vào một kiến trúc tổng quát hơn'): 'Ostrom's polycentric framework ___ valid insights from both local stewardship and judicial oversight.'",
        ["subsumes", "subsumed"],
        "'subsume(s) A within/into B' = thu nạp, bao hàm trường hợp riêng vào hệ thống lý thuyết vượt gộp.",
        hint="Động từ bắt đầu bằng 'subsum...'",
    ),
    # Q6 — Unit 5: Rhetoric (Chiasmus & Precision Editing)
    _mcq(
        "[C2 Final Q6 — Unit 5] Câu nào dưới đây kết hợp phép đảo chéo Chiasmus với độ trong sáng tu từ chuẩn C2?",
        [
            "Institutions first shape the vocabulary of public inquiry, and in time that vocabulary shapes what institutions dare to justify.",
            "Once institutions iron out the bottlenecks of vocabulary, their flagship treatise will spread its wings and take root.",
            "Due to the fact that past history was turgid, grammatical obfuscations were experienced suboptimally.",
            "Institutions shape vocabulary, collect annual reports, and meetings.",
        ],
        "Institutions first shape the vocabulary of public inquiry, and in time that vocabulary shapes what institutions dare to justify.",
        "Đảo chéo chính xác 'Institutions (A) -> shape -> vocabulary (B)' thành 'that vocabulary (B) -> shapes -> what institutions... (A)' không một từ thừa hay lỗi trộn ẩn dụ.",
        "grammar_practice",
    ),
    # Q7 — Unit 6: Concessive Verb Fronting & Disjunctive Subjunctive
    _mcq(
        "[C2 Final Q7 — Unit 6] Chọn câu sử dụng ĐÚNG cả Concessive Verb Fronting lẫn thức giả định phân lựa số nhiều 'be they':",
        [
            "Insist though platform lobbyists may that extractive metaphors are harmless, framing intimate human records—be they medical histories or location trails—as unowned oil naturalizes unilateral capture.",
            "Insisted though platform lobbyists may that extractive metaphors are ingenuous, framing intimate human records—be it medical histories or location trails—naturalizes unilateral oil capture.",
            "Insist although platform lobbyists may that extractive metaphors remain harmless, conflating intimate human records—be they medical histories or location trails—are fundamentally ingenious.",
            "Try as platform lobbyists naturalized extractive oil metaphors might, framing intimate human troupes—be it medical histories or location trails—presuppose effortless unilateral capture.",
        ],
        "Insist though platform lobbyists may that extractive metaphors are harmless, framing intimate human records—be they medical histories or location trails—as unowned oil naturalizes unilateral capture.",
        "Động từ nguyên mẫu 'Insist' đảo lên đầu câu được hứng bởi modal 'may' sau chủ ngữ, đi kèm '—be they... or...—' hòa hợp số nhiều với 'intimate human records'.",
        "grammar_practice",
    ),
    # Q8 — Unit 7: Literary Stylistics & Free Indirect Discourse
    _tf(
        "[C2 Final Q8 — Unit 7] Đúng hay Sai: Trong văn xuôi tự sự ngôi thứ ba quá khứ, câu 'Had he not doubled museum attendance without a single touchscreen? Surely serious minds still came for quiet contemplation now!' là ví dụ của Free Indirect Discourse giúp phơi bày giọng tự vệ của nhân vật mà không cần cụm 'he thought to himself'.",
        True,
        "Đúng — sự pha trộn ngôi thứ ba quá khứ ('Had he not doubled...?', 'came') với câu hỏi trực tiếp, trạng từ 'Surely' và chỉ từ hiện tại 'now!' là dấu ấn kinh điển của Free Indirect Discourse.",
    ),
    # Q9 — Unit 8: Epistemology (Falsifiable & Resumptive Modifiers)
    _mcq(
        "[C2 Final Q9 — Unit 8] Chọn câu kết hợp chuẩn xác Resumptive Modifier với nghĩa chuẩn triết học khoa học của 'falsifiable':",
        [
            "Astronomers derived a specific sky coordinate for the unseen planet—a coordinate precise enough to render their auxiliary hypothesis empirically falsifiable.",
            "Astronomers derived a specific sky coordinate inside the mountain observatory, a forged calculation that rendered their auxiliary hypothesis an intentionally falsifiable fraud.",
            "Astronomers derived a specific sky coordinate for the unseen planet. A coordinate precise enough to reify their theological heuristics beyond any empirical refutation.",
            "Reifying epistemic humility across the observatory, the sky coordinate proved empirically falsifiable precisely because the senior astronomers fabricated their orbital tables.",
        ],
        "Astronomers derived a specific sky coordinate for the unseen planet—a coordinate precise enough to render their auxiliary hypothesis empirically falsifiable.",
        "Noun Resumptive ('...a specific sky coordinate...—a coordinate precise enough to...') xóa mọi mơ hồ và dùng 'empirically falsifiable' đúng nghĩa tích cực của phương pháp khoa học Popperian.",
        "vocabulary_practice",
    ),
    # Q10 — Unit 9: Cross-Register Agility & Semantic Prosody
    _fill(
        "[C2 Final Q10 — Unit 9] Điền tính từ mang sắc thái PHÊ PHÁN ở bậc C2 (10 chữ cái, phân biệt với 'simple / accessible' là lời khen) chỉ lối đơn giản hóa nông cạn làm bóp méo thực tại: 'Accessible science writing clarifies complexity without resorting to ___ slogans.'",
        ["simplistic"],
        "'simplistic slogans' = những khẩu hiệu đơn giản hóa thô thiển, nông cạn (trái ngược hẳn với 'accessible / simple clarity').",
        hint="Tính từ 10 chữ cái bắt đầu bằng 'simpl...'",
    ),
    # Q11 — Unit 10: Periodic-to-Pithy Cadence & Scholarly Lexis
    _order(
        "[C2 Final Q11 — Unit 10] Sắp xếp các cụm thành câu tổng kết nhận thức luận có cụm chêm nhượng bộ chuẩn C2:",
        ["Cryptographic provenance—", "complex though", "hardware transition", "undeniably proves—", "remains crucial to", "evidentiary trust."],
        "Cụm chêm đảo tính từ '—complex though hardware transition undeniably proves—' đứng gọn giữa chủ ngữ số ít và động từ 'remains'.",
    ),
    # Q12 — Integrated C2 Synthesis & Subtext Reading Comprehension
    _mcq(
        "[C2 Final Q12 — Đọc hiểu Tổng hợp C2] Đọc đoạn văn C2 sau và chọn phân tích chính xác nhất: 'Try as institutional rankings might to compress scholarly excellence into a single composite score, proxy metrics remain serviceable servants yet disastrous sovereigns. Citation counts and grant totals—heuristics not altogether devoid of diagnostic utility when used alongside peer reading—turn pernicious the moment funding formulas reify them into the very definition of intellectual worth. Laboratories soon optimize what is swiftly countable at the expense of refractory problems that take a decade to mature. Science advances not when researchers bow before axiomatic league tables, but when metrics remain humble probes subordinated to open, falsifiable inquiry.' — Luận điểm và nghệ thuật biểu đạt cốt lõi của đoạn trích là gì?",
        [
            "Tác giả dùng Verb Fronting, Litotes và phê bình vật hóa (reification) để chỉ ra rằng các chỉ số trích dẫn có ích hạn chế như công cụ tham khảo bổ trợ, nhưng sẽ bóp méo khoa học dài hạn ngay khi bị biến thành mục tiêu thống trị thay cho sự thẩm định mở khả kiểm.",
            "Tác giả dùng lối lập luận phủ định tuyệt đối để yêu cầu các trường đại học xóa bỏ hoàn toàn mọi số liệu trích dẫn và thống kê tài trợ vì cho rằng chúng hoàn toàn vô dụng trong đánh giá học thuật.",
            "Tác giả ca ngợi các bảng xếp hạng tổng hợp là thước đo định lượng tiên đề hoàn hảo duy nhất giúp các phòng thí nghiệm tối ưu hóa ngân sách và giải quyết những bài toán kéo dài một thập kỷ.",
            "Tác giả khẳng định rằng chỉ những công trình nghiên cứu thực nghiệm kéo dài đúng một thập kỷ mới mang tính ngụy tạo ('falsifiable'), còn các bài báo ngắn hạn đều đáng tin cậy về mặt khoa học.",
        ],
        "Tác giả dùng Verb Fronting, Litotes và phê bình vật hóa (reification) để chỉ ra rằng các chỉ số trích dẫn có ích hạn chế như công cụ tham khảo bổ trợ, nhưng sẽ bóp méo khoa học dài hạn ngay khi bị biến thành mục tiêu thống trị thay cho sự thẩm định mở khả kiểm.",
        "Đoạn văn tổng hợp biện chứng: ghi nhận giới hạn hữu ích qua Litotes ('not altogether devoid of diagnostic utility when used alongside peer reading') rồi phê bình sự vật hóa ('reify them into the very definition of worth') khiến nghiên cứu khó dài hạn ('refractory problems') bị hy sinh.",
        "reading_comprehension",
    ),
]
