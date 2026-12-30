"""English C1 Master Curriculum — Part 2 (Modules 3–4, Units 5–8, 20 full lessons).

CEFR-oriented C1 Advanced — Modules 3 & 4:
- Module 3: Academic & Executive Discourse
  - Unit 5: Nominalization, Shell Nouns & Cross-Paragraph Cohesion
    (preserves legacy slug `en-c1-l03-nominalization-cohesion`)
  - Unit 6: Executive Proposals, Complex Prepositions & Stakeholder Persuasion
- Module 4: Society, Emerging Technology & Global Governance
  - Unit 7: Algorithmic Governance, Bioethics & Institutional Trust
  - Unit 8: Geoeconomics, Demographic Shifts & Urban Resilience
"""

from __future__ import annotations

from app.services.curriculum_packs.part19_en_master.en_a1_part1 import (
    _fill,
    _match,
    _mcq,
    _order,
    _tf,
)
from app.services.curriculum_packs.part21_en_c1_c2.en_c1_part1 import _c1_listening

EN_C1_MODULES_3_4: list[dict] = [
    # =========================================================================
    # MODULE 3: ACADEMIC & EXECUTIVE DISCOURSE (UNITS 5–6)
    # =========================================================================
    {
        "title": "Chương 3: Diễn ngôn Học thuật, Liên kết Văn bản & Đề xuất Điều hành C1",
        "description": "Làm chủ mật độ từ vựng học thuật (lexical density), danh từ hóa kết hợp danh từ vỏ (Shell Nouns) để nối mạch Given–New giữa các đoạn văn, cụm giới từ phức chuyên ngành và kỹ năng viết đề xuất điều hành thuyết phục.",
        "objectives": [
            "Sử dụng chính xác danh từ hóa (Nominalization) kết hợp Shell Nouns ('this disparity', 'such proliferation', 'this trajectory') để tạo liên kết văn bản sâu không cần lạm dụng từ nối máy móc.",
            "Vận dụng chuẩn xác hệ thống cụm giới từ phức và tính từ điều kiện bậc C1 (in light of, at the expense of, commensurate with, contingent on, pursuant to).",
            "Soạn thảo Tóm lược Chính sách và Đề xuất Điều hành (Executive Proposal) mạch lạc, giàu sức thuyết phục.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 5: NOMINALIZATION, SHELL NOUNS & CROSS-PARAGRAPH COHESION
            # -----------------------------------------------------------------
            {
                "title": "Unit 5: Nominalization, Shell Nouns & Cross-Paragraph Cohesion",
                "description": "Từ vựng khái quát hóa học thuật (Shell Nouns), kỹ thuật Given-to-New Cohesion và đọc – viết văn bản mật độ thông tin cao.",
                "lessons": [
                    {
                        "slug": "en-c1-u5-l1-shell-nouns-cohesion-vocab",
                        "title": "Bài 5.1: Danh từ Khái quát (Shell Nouns) & Động từ Học thuật C1",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 6 mục từ học thuật C1 (proliferation, disparity, trajectory, exacerbate, reconcile, dichotomy) để đóng gói mệnh đề trước đó thành chủ ngữ súc tích cho câu tiếp theo.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Nắm vững 6 từ lõi liên kết học thuật C1: proliferation, disparity, trajectory, exacerbate, reconcile, dichotomy.",
                                "Ghép 'This/Such + [Shell Noun]' ('This disparity', 'Such rapid proliferation', 'This false dichotomy') để gom toàn bộ ý câu trước mà không gây mơ hồ như khi chỉ viết 'This'.",
                            ],
                            "introduction": "Ở cấp độ B1–B2, người viết thường nối câu bằng 'Moreover, Furthermore, First, Second'. Ở cấp độ C1, các học giả và chuyên gia hiếm khi lạm dụng từ nối cơ học; thay vào đó, họ đóng gói toàn bộ sự kiện ở câu A vào một 'Shell Noun' (danh từ vỏ khái quát) làm điểm xuất phát cho câu B.",
                            "vocabulary": [
                                {
                                    "word": "proliferation",
                                    "reading": "/prəˌlɪf.əˈreɪ.ʃən/",
                                    "pos": "noun",
                                    "meaning": "sự sinh sôi, lan rộng nhanh chóng về số lượng (công cụ, quy định, thiết bị, dữ liệu)",
                                    "example": "Unchecked SaaS subscriptions doubled IT spend; this proliferation also fragmented security audits.",
                                    "example_vi": "Các gói phần mềm đăng ký không kiểm soát làm tăng gấp đôi chi phí CNTT; sự lan rộng nhanh chóng này cũng làm phân mảnh khâu kiểm toán bảo mật.",
                                    "collocations": ["rapid proliferation of", "curb the proliferation of"],
                                    "context": "Động từ là 'proliferate' (/prəˈlɪf.ə.reɪt/ — nội động từ, không có tân ngữ trực tiếp!).",
                                    "common_mistake": "Dùng sai ngoại động từ 'proliferate fake news' -> ✓ 'Fake news proliferated' hoặc 'fuel the proliferation of fake news'.",
                                },
                                {
                                    "word": "disparity",
                                    "reading": "/dɪˈsper.ə.ti/",
                                    "pos": "noun",
                                    "meaning": "sự chênh lệch, bất bình đẳng đáng kể (về thu nhập, cơ hội, tiếp cận y tế)",
                                    "example": "Urban clinics employ four times as many specialists per capita as rural ones—a disparity that telehealth alone cannot erase.",
                                    "example_vi": "Phòng khám đô thị có số bác sĩ chuyên khoa trên đầu người gấp bốn lần nông thôn—một sự chênh lệch mà riêng khám bệnh từ xa không thể xóa nhòa.",
                                    "collocations": ["stark/growing disparity between", "bridge/narrow the disparity", "regional disparities"],
                                    "context": "Trang trọng và khách quan hơn 'big gap' trong báo cáo xã hội và kinh tế.",
                                    "common_mistake": "Dùng giới từ 'disparity with' thay vì 'disparity between A and B' hoặc 'disparity in + domain'.",
                                },
                                {
                                    "word": "exacerbate",
                                    "reading": "/ɪɡˈzæs.ɚ.beɪt/",
                                    "pos": "verb",
                                    "meaning": "làm trầm trọng thêm (một vấn đề, khủng hoảng, sự thiếu hụt vốn đã xấu sẵn)",
                                    "example": "Prolonged drought exacerbated existing groundwater depletion across the basin.",
                                    "example_vi": "Hạn hán kéo dài đã làm trầm trọng thêm tình trạng cạn kiệt nước ngầm vốn có trên toàn lưu vực.",
                                    "collocations": ["exacerbate a shortage/crisis", "further exacerbated by"],
                                    "context": "Chỉ dùng với tân ngữ mang nghĩa TIÊU CỰC (crisis, inequality, tension).",
                                    "common_mistake": "Nhầm với 'exaggerate' (/ɪɡˈzædʒ.ə.reɪt/ — phóng đại bằng lời nói!). 'Exacerbate' làm tình hình thực tế tệ hơn.",
                                    "confusable_with": "exaggerate (phóng đại lời nói, thổi phồng)",
                                },
                                {
                                    "word": "reconcile",
                                    "reading": "/ˈrek.ən.saɪl/",
                                    "pos": "verb",
                                    "meaning": "dung hòa, làm cho hai mục tiêu/số liệu tưởng chừng mâu thuẫn có thể song hành hợp lý",
                                    "example": "Policymakers struggle to reconcile rapid industrial decarbonization with affordable household electricity.",
                                    "example_vi": "Các nhà hoạch định chính sách chật vật dung hòa giữa giảm phát thải công nghiệp nhanh với giá điện sinh hoạt hợp túi tiền.",
                                    "collocations": ["reconcile A with B", "difficult to reconcile"],
                                    "context": "Trong kế toán còn mang nghĩa 'đối soát sổ sách' ('reconcile accounts').",
                                    "common_mistake": "Dùng sai giới từ 'reconcile A and B to' -> cấu trúc chuẩn là 'reconcile A with B'.",
                                },
                                {
                                    "word": "dichotomy",
                                    "reading": "/daɪˈkɑː.tə.mi/",
                                    "pos": "noun",
                                    "meaning": "sự phân đôi đối lập tách bạch giữa hai phạm trù",
                                    "example": "Framing education as pure theory versus job training creates a false dichotomy.",
                                    "example_vi": "Đặt giáo dục vào thế đối lập giữa lý thuyết thuần túy với đào tạo nghề sẽ tạo ra một sự phân đôi giả tạo.",
                                    "collocations": ["a false dichotomy", "stark dichotomy between"],
                                    "context": "Phát âm âm đầu là /daɪ-/ (không đọc /dɪ-/) và âm 'ch' đọc là /k/!",
                                    "common_mistake": "Phát âm sai 'ch' thành /tʃ/; phải đọc /daɪˈkɑː.tə.mi/.",
                                },
                                {
                                    "word": "trajectory",
                                    "reading": "/trəˈdʒek.tɚ.i/",
                                    "pos": "noun",
                                    "meaning": "quỹ đạo phát triển, chiều hướng tiến triển theo thời gian",
                                    "example": "Without pension reform, municipal debt will remain on an unsustainable trajectory.",
                                    "example_vi": "Nếu không cải cách lương hưu, nợ đô thị sẽ tiếp tục nằm trên quỹ đạo thiếu bền vững.",
                                    "collocations": ["upward/downward trajectory", "alter the trajectory of", "growth trajectory"],
                                    "context": "Giàu tính hình tượng động học hơn từ 'trend' thông thường.",
                                    "common_mistake": "Dùng giới từ 'in a trajectory' thay vì 'on a(n) [adj] trajectory'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Khử đại từ 'This' mơ hồ bằng Shell Noun chính xác",
                                "steps": [
                                    "Câu chưa đạt C1 (naked 'This'): 'Rural broadband speeds lag far behind urban fiber networks. This widens educational inequality.'",
                                    "Nâng cấp C1 bằng Shell Noun + động từ C1: 'Rural broadband speeds lag far behind urban fiber networks. This infrastructural disparity exacerbates educational inequality.'",
                                ],
                                "worked_example": "Treating privacy and security as mutually exclusive sets up a false dichotomy that modern cryptography helps reconcile.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 cặp câu liên kết bằng Shell Nouns",
                                "task": "Viết 3 cặp câu (mỗi cặp 2 câu): Câu 1 nêu một thực trạng cụ thể; Câu 2 mở đầu bằng 'This disparity / Such proliferation / This trajectory' kết hợp 'exacerbate' hoặc 'reconcile A with B'.",
                                "self_check": [
                                    "Tuyệt đối không để chữ 'This' đứng một mình làm chủ ngữ không kèm danh từ.",
                                    "Kiểm tra cặp dễ nhầm 'exacerbate' (làm trầm trọng) vs. 'exaggerate' (thổi phồng).",
                                ],
                            },
                            "summary": [
                                "6 mục từ tạo độ kết dính học thuật C1: proliferation, disparity, trajectory, dichotomy (Shell Nouns) cùng động từ exacerbate và reconcile (A with B).",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp từ danh từ hóa cơ bản ở cuối B2 lên kỹ thuật đóng gói diễn ngôn liên đoạn bằng Shell Nouns.",
                                "next": "Luyện sâu cấu trúc Nominalization Chains & Thematic Progression (Given -> New) ở Bài 5.2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U5.1] Chọn động từ đúng (tránh nhầm với 'phóng đại lời nói'): 'Supply-chain bottlenecks ___ the hospital's existing shortage of surgical consumables.'",
                                ["exacerbated", "exaggerated", "reconciled", "proliferated"],
                                "exacerbated",
                                "'exacerbate a shortage/crisis' = làm cho tình trạng thiếu hụt thực tế trở nên trầm trọng hơn (khác với 'exaggerate' = nói phóng đại).",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C1 U5.1] Điền danh từ C1 (sự phân đôi đối lập giả tạo — đọc âm /k/): 'Pitting economic rigor against environmental stewardship creates a false ___.'",
                                ["dichotomy"],
                                "Collocation học thuật kinh điển: 'create/present a false dichotomy' (= đặt ra sự phân đôi đối lập giả tạo).",
                                hint="Danh từ 9 chữ cái bắt đầu bằng 'dichot...'",
                            ),
                            _match(
                                "[C1 U5.1] Nối từ học thuật C1 với collocation/ý nghĩa chuẩn xác:",
                                {
                                    "proliferation": "sự lan rộng, tăng nhanh về số lượng",
                                    "disparity": "sự chênh lệch, bất bình đẳng đáng kể giữa hai nhóm",
                                    "reconcile": "dung hòa hai mục tiêu tưởng như xung đột (đi với 'with')",
                                    "trajectory": "quỹ đạo, chiều hướng tiến triển theo thời gian (đi với 'on')",
                                },
                                "Sử dụng chuẩn collocations và giới từ đi kèm là thước đo cốt lõi của từ vựng C1.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u5-l2-thematic-progression-nominalization",
                        "title": "Bài 5.2: Mạch Thông tin Given-to-New & Cân bằng Danh từ hóa (Balanced Nominalization)",
                        "skill_focus": "grammar",
                        "objective": "Thiết kế mạch liên kết Given-to-New mượt mà giữa các câu bằng Danh từ hóa có kiểm soát, tránh bệnh văn phong quan liêu nặng nề ('zombie nouns').",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Biến phần thông tin mới (New/Rheme) ở cuối câu 1 thành cụm danh từ hóa làm chủ đề đã biết (Given/Theme) ở đầu câu 2.",
                                "Phân biệt 'Productive Nominalization' (nén mệnh đề trước để nối mạch và làm chủ ngữ cho động từ phân tích sắc bén) với 'Zombie Nominalization' (lạm dụng 'make an implementation of' dài dòng vô ích).",
                            ],
                            "introduction": "Vì sao một bài báo trên *The Economist* hay tạp chí khoa học đọc cực kỳ trôi chảy dù không hề có chữ 'Firstly, Secondly, Moreover'? Bí mật nằm ở quy luật Given-to-New: cuối câu trước mở ra ý mới, đầu câu sau danh từ hóa chính ý đó làm bàn đạp để đẩy lập luận tiến thêm một nấc.",
                            "grammar": [
                                {
                                    "title": "1. Given-to-New Thematic Progression via Nominalization",
                                    "formula": "Sentence 1: [Subject] + [Verb: introduces Idea X]. -> Sentence 2: [This/Such + Nominalized X (Given Theme)] + [Strong Analytical Verb] + [New Consequence Y].",
                                    "usage": "Tạo mạch liên kết nội tại (organic cohesion) chặt gấp nhiều lần việc dán liên từ 'Furthermore' vào hai câu rời rạc.",
                                    "examples": [
                                        "Disconnected: Regional banks tightened credit for small exporters. Furthermore, inventory orders fell across three ports. -> C1 Given-to-New: Regional banks abruptly tightened credit for small exporters. This contraction in working capital triggered a sharp drop in inventory orders across three ports.",
                                        "Clause -> Noun Phrase Subject: 'Because the committee failed to verify the baseline figures, approval stalled.' -> 'The committee's failure to verify the baseline figures delayed final approval.'",
                                    ],
                                    "common_mistakes": [
                                        "Bệnh 'Zombie Nouns' (danh từ hóa rỗng + động từ yếu): Sai 'The implementation of the optimization of routing was carried out by the team.' -> ✓ Giữ động từ sắc nét khi không cần nối mạch: 'The team optimized routing' HOẶC nối mạch có mục đích: 'Rapid route optimization cut fuel burn by twelve percent.'",
                                    ],
                                },
                                {
                                    "title": "2. Cấu trúc Danh từ hóa Sở hữu & Giới từ (Possessive / Prepositional Nominalization)",
                                    "formula": "[Possessive / Determiner] + [De-verbal/De-adjectival Noun] + [to-infinitive / of-phrase / over-phrase] + [Analytical Verb: stem from / underscore / precipitate / hinge on]",
                                    "usage": "Nén gọn cả một mệnh đề nguyên nhân hoặc nhượng bộ thành cụm chủ ngữ hoặc tân ngữ giới từ.",
                                    "examples": [
                                        "Public reluctance to adopt digital health IDs stems largely from unresolved data-sharing concerns.",
                                        "Growing uncertainty over semiconductor tariffs prompted manufacturers to diversify assembly hubs.",
                                    ],
                                    "common_mistakes": [
                                        "Sai giới từ đi sau danh từ hóa: 'reluctance of adopting' -> ✓ 'reluctance to adopt'; 'uncertainty of tariffs' -> ✓ 'uncertainty over/surrounding tariffs'.",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Khâu mạch Given-to-New & Cắt bỏ Zombie Nouns",
                                "steps": [
                                    "Khâu 2 câu rời thành mạch Given-to-New: 'Municipal hospitals digitized triage records in 2024. Triage wait times dropped by eighteen minutes.' -> 'Municipal hospitals digitized triage records in 2024. This transition to electronic intake cut triage wait times by eighteen minutes.'",
                                    "Cắt bỏ Zombie Nouns: 'An assessment of the feasibility of expansion was made by the board.' -> 'The board assessed whether expansion was feasible.'",
                                ],
                                "worked_example": "Clause: 'Because commuters resisted congestion fees...' -> Nominalized Theme: 'Commuter resistance to congestion fees softened once bus frequency doubled.'",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn phân tích 4 câu nối mạch Given-to-New không dùng 'Moreover/Furthermore'",
                                "task": "Viết một đoạn 4 câu phân tích chuỗi nhân quả (A dẫn đến B, B dẫn đến C, C đòi hỏi giải pháp D) hoàn toàn nhờ kỹ thuật đóng gói danh từ hóa cuối câu trước lên đầu câu sau.",
                                "self_check": [
                                    "Không dùng 'Firstly, Secondly, Moreover, Furthermore'.",
                                    "Mỗi cụm danh từ hóa đều đi với một động từ chính mạnh ('triggered', 'exacerbated', 'underscored', 'prompted'), không đi với 'was done / was made'.",
                                ],
                            },
                            "summary": [
                                "Danh từ hóa bậc C1 phục vụ liên kết Given-to-New: gom ý mới cuối câu trước thành chủ ngữ gọn ở đầu câu sau.",
                                "Tránh danh từ hóa rỗng đi kèm động từ bị động yếu ('make an evaluation of' -> 'evaluate').",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp trực tiếp với bộ Shell Nouns ở Bài 5.1.",
                                "next": "Đọc hiểu văn bản học thuật dày đặc Nominalization & Cohesion ở Bài 5.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U5.2] Phương án nào nối tiếp câu 'Several flagship journals now mandate open code repositories.' theo đúng mạch Given-to-New chuẩn học thuật C1 nhất?",
                                [
                                    "This push toward computational transparency has sharply accelerated error detection across empirical economics.",
                                    "Moreover, error detection across empirical economics is getting much faster and open code is kept inside repositories.",
                                    "An acceleration of the detection of statistical errors across empirical economics was noticeably made by this requirement.",
                                    "Furthermore, flagship journals mandate open repositories and independent economists check calculation errors much quicker too.",
                                ],
                                "This push toward computational transparency has sharply accelerated error detection across empirical economics.",
                                "Đóng gói trọn hành động ở câu trước thành cụm danh từ 'This push toward computational transparency' (Given) rồi kết hợp động từ mạnh 'has sharply accelerated' + thông tin mới (New).",
                                "grammar_practice",
                            ),
                            _mcq(
                                "[C1 U5.2] Câu nào tránh được lỗi 'Zombie Nouns' (danh từ hóa rườm rà vô ích) mà vẫn giữ văn phong chuyên nghiệp C1?",
                                [
                                    "The treasury revised its inflation forecast after energy imports surged.",
                                    "A revision of the forecast of inflation was performed by the treasury subsequent to a surge.",
                                    "The making of an inflation forecast revision happened by the treasury.",
                                    "Inflation forecasting underwent a revision-performing process at the treasury.",
                                ],
                                "The treasury revised its inflation forecast after energy imports surged.",
                                "Khi không cần nén ý câu trước để nối mạch, dùng chủ ngữ rõ ràng + động từ hành động sắc nét ('revised', 'surged') luôn vượt trội hơn chuỗi danh từ hóa 'of... of...' nặng nề.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C1 U5.2] Điền giới từ đúng sau danh từ hóa 'reluctance': 'Public reluctance ___ share biometric data stems from past security breaches.'",
                                ["to"],
                                "Danh từ hóa từ 'reluctant to V' giữ nguyên cấu trúc to-infinitive: 'reluctance to share'.",
                                hint="Giới từ nguyên mẫu (2 chữ cái)",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-l03-nominalization-cohesion",
                        "title": "Bài 5.3: Đọc sâu Danh từ hóa & Liên kết Học thuật — Generative Tools & Analytical Rigor",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài tổng luận học thuật C1 (~265 từ), giải mã mạng lưới danh từ hóa – Shell Nouns liên kết xuyên đoạn và xác định lập trường tích hợp có kiểm soát của tác giả.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Lần theo chuỗi quy chiếu Given-to-New qua 3 đoạn văn học thuật có mật độ khái niệm cao.",
                                "Hiểu rõ sắc thái của 'contested', 'cognitive offloading' và sự khác biệt giữa 'automation as a substitute' với 'structured pedagogical integration'.",
                            ],
                            "introduction": "Bài đọc cốt lõi của Unit 5 minh họa cách một bài báo giáo dục đại học bậc C1 duy trì mạch lập luận chặt chẽ như đan lưới: mỗi đoạn mới mở đầu bằng cách định danh lại chính xác sự căng thẳng vừa nêu ở đoạn trước.",
                            "vocabulary": [
                                {
                                    "word": "implementation",
                                    "reading": "/ˌɪm.plə.menˈteɪ.ʃən/",
                                    "pos": "noun",
                                    "meaning": "sự triển khai thực thi (chính sách, khung chương trình, hệ thống)",
                                    "example": "Rapid implementation required cross-departmental alignment on assessment standards.",
                                    "example_vi": "Việc triển khai nhanh đòi hỏi sự đồng bộ liên phòng ban về các tiêu chuẩn đánh giá.",
                                    "collocations": ["phased implementation", "implementation fidelity"],
                                    "context": "Danh từ hóa từ 'implement' dùng rất hiệu quả khi bàn về khoảng cách giữa chính sách và thực thi.",
                                    "common_mistake": "Viết rườm rà 'do the implementation of X' khi chỉ cần viết 'implement X'.",
                                },
                                {
                                    "word": "contested",
                                    "reading": "/kənˈtes.tɪd/",
                                    "pos": "adjective",
                                    "meaning": "còn đang tranh cãi sôi nổi, chưa có sự đồng thuận ngã ngũ",
                                    "example": "The long-term cognitive impact of automated drafting remains fiercely contested.",
                                    "example_vi": "Tác động nhận thức dài hạn của việc soạn thảo tự động vẫn đang được tranh luận gay gắt.",
                                    "collocations": ["remain contested", "hotly contested territory/claim"],
                                    "context": "Từ học thuật chuẩn để mô tả một lĩnh vực nghiên cứu đang có nhiều luồng bằng chứng đối lập.",
                                    "common_mistake": "Hiểu nhầm 'contested' là 'bị cấm hợp pháp' (nghĩa đúng là đang được tranh luận/tranh chấp).",
                                },
                            ],
                            "reading": {
                                "title": "Cognitive Offloading or Analytical Scaffold? Generative Tools in Higher Education",
                                "passage": (
                                    "While the rapid proliferation of generative drafting tools has streamlined routine administrative correspondence, its broader pedagogical impact across higher education remains fiercely contested. "
                                    "Proponents celebrate unprecedented gains in linguistic fluency for non-native scholars; critics warn that premature reliance on automated synthesis encourages 'cognitive offloading,' whereby learners bypass the productive struggle through which conceptual mastery actually forms.\n\n"
                                    "This apparent dichotomy between technological efficiency and intellectual rigor, however, obscures a more decisive variable: instructional design. "
                                    "Empirical classroom audits reveal that learning erosion occurs primarily when automation is treated as a wholesale substitute for early-stage reasoning. "
                                    "Students who delegate outlining and source evaluation to software struggle markedly during oral defenses. "
                                    "Conversely, cohorts required to draft an independent thesis before critiquing machine-generated counterarguments demonstrate sharper meta-cognitive awareness.\n\n"
                                    "The policy challenge, therefore, lies in reconciling open technological access with verifiable analytical depth. "
                                    "Rather than resorting to unenforceable bans that exacerbate disparities between transparent and covert users, universities increasingly advocate structured integration. "
                                    "Such implementation pairs explicit disclosure norms with viva-style oral assessments that reward genuine synthesis over surface stylistic polish."
                                ),
                                "translation": (
                                    "Mặc dù sự lan rộng nhanh chóng của các công cụ soạn thảo tạo sinh đã giúp tinh gọn thư từ hành chính thường lệ, tác động sư phạm sâu rộng hơn của chúng trong giáo dục đại học vẫn đang được tranh luận gay gắt. "
                                    "Những người ủng hộ ca ngợi bước tiến chưa từng có về độ trôi chảy ngôn ngữ cho các học giả không phải người bản xứ; giới phê bình lại cảnh báo rằng sự phụ thuộc quá sớm vào khâu tổng hợp tự động sẽ khuyến khích hiện tượng 'phó mặc nhận thức', theo đó người học bỏ qua quá trình vật lộn tư duy hữu ích vốn là nơi năng lực làm chủ khái niệm thực sự hình thành.\n\n"
                                    "Tuy nhiên, sự phân đôi bề ngoài này giữa hiệu suất công nghệ và tính chặt chẽ trí tuệ đã che khuất một biến số mang tính quyết định hơn: thiết kế sư phạm. "
                                    "Các cuộc kiểm toán thực nghiệm tại lớp học cho thấy sự xói mòn năng lực học tập xảy ra chủ yếu khi tự động hóa bị coi là vật thay thế trọn gói cho tư duy giai đoạn đầu. "
                                    "Những sinh viên giao phó việc lập dàn ý và thẩm định nguồn tài liệu cho phần mềm tỏ ra lúng túng rõ rệt trong các buổi bảo vệ vấn đáp. "
                                    "Ngược lại, các nhóm sinh viên buộc phải tự phác thảo luận điểm độc lập trước khi phê bình các phản biện do máy sinh ra lại thể hiện nhận thức siêu nhận thức sắc bén hơn.\n\n"
                                    "Do đó, thách thức chính sách nằm ở việc dung hòa khả năng tiếp cận công nghệ mở với chiều sâu phân tích có thể kiểm chứng được. "
                                    "Thay vì viện đến những lệnh cấm không thể thực thi vốn chỉ làm trầm trọng thêm sự bất bình đẳng giữa người dùng minh bạch và người dùng lén lút, các trường đại học ngày càng ủng hộ hướng tích hợp có cấu trúc. "
                                    "Cách triển khai như vậy kết hợp quy chuẩn khai báo rõ ràng với hình thức đánh giá vấn đáp trực tiếp nhằm tôn vinh năng lực tổng hợp thực chất thay vì vẻ bóng bẩy câu chữ bề mặt."
                                ),
                                "strategy_tips": [
                                    "Theo dõi 2 cây cầu Shell Noun nối đoạn cực đẹp: Đầu đoạn 2 dùng 'This apparent dichotomy between technological efficiency and intellectual rigor' gom trọn hai phe ở đoạn 1; câu cuối đoạn 3 dùng 'Such implementation' gom trọn cụm 'structured integration'.",
                                    "Phân biệt 2 cách dùng công cụ ở đoạn 2: giao phó lập dàn ý từ đầu (gây xói mòn tư duy) vs. tự viết luận điểm trước rồi phản biện bản nháp của máy (tăng tư duy phản biện).",
                                ],
                                "key_vocabulary": [
                                    {"word": "cognitive offloading", "meaning": "hiện tượng phó mặc/chuyển giao gánh nặng tư duy cho công cụ bên ngoài"},
                                    {"word": "productive struggle", "meaning": "quá trình trăn trở tư duy hữu ích giúp hình thành năng lực sâu"},
                                    {"word": "wholesale substitute", "meaning": "vật thay thế trọn gói hoàn toàn"},
                                    {"word": "viva-style oral assessments", "meaning": "đánh giá vấn đáp bảo vệ trực tiếp"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Truy vết chuỗi liên kết danh từ hóa xuyên đoạn",
                                "steps": [
                                    "Chỉ ra 2 danh từ hóa làm chủ ngữ ở đoạn 2 & 3 và giải thích vì sao tác giả phản đối 'unenforceable bans'.",
                                    "Đối chiếu hệ quả giữa hai nhóm sinh viên trong đoạn 2 khi bước vào buổi bảo vệ vấn đáp ('oral defenses').",
                                ],
                                "worked_example": "Unenforceable bans exacerbate disparity (honest vs. covert users) -> structured integration + oral defenses restores verifiable rigor.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn phản hồi học thuật 80–100 từ nối tiếp bài đọc",
                                "task": "Viết 1 đoạn 3–4 câu mở đầu bằng một Shell Noun ('This shift toward viva-style assessment...' hoặc 'Such structured integration...') để bàn về tính khả thi của thi vấn đáp ở các lớp đại học đông sinh viên.",
                                "self_check": [
                                    "Câu mở đầu nối mượt với ý cuối bài đọc bằng 'This/Such + Noun phrase'.",
                                    "Có ít nhất 2 từ vựng học thuật Unit 5 (reconcile, disparity, implementation, proliferation).",
                                ],
                            },
                            "summary": [
                                "Văn bản C1 dùng Shell Nouns ('This apparent dichotomy', 'Such implementation') để khâu các đoạn văn đối lập thành một tổng hợp biện chứng chặt chẽ.",
                            ],
                            "knowledge_connection": {
                                "previous": "Hiện thực hóa toàn bộ lý thuyết Shell Nouns (Bài 5.1) và Given-to-New Nominalization (Bài 5.2).",
                                "next": "Luyện nghe bài giảng chuyên đề đại học theo dõi các biển báo diễn ngôn (discourse signposts) ở Bài 5.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U5.3] Tính từ 'contested' trong câu mở đầu bài đọc gần nghĩa nhất với phương án nào?",
                                [
                                    "actively debated without consensus",
                                    "universally accepted by faculty",
                                    "completely abandoned in practice",
                                    "legally prohibited nationwide",
                                ],
                                "actively debated without consensus",
                                "'remains fiercely contested' = vẫn đang được tranh luận sôi nổi, chưa có đồng thuận chung.",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C1 U5.3] Câu nào danh từ hóa tự nhiên và chuẩn học thuật C1 nhất từ câu 'The team failed to verify the baseline figures, which delayed final approval'?",
                                [
                                    "The team's failure to verify the baseline figures delayed final approval.",
                                    "The failing of team verify baseline figures made a delay of approval.",
                                    "Verification failure of team was a delay for final approval.",
                                    "Because failing to verify figures, final approval underwent delay.",
                                ],
                                "The team's failure to verify the baseline figures delayed final approval.",
                                "Chuyển mệnh đề 'The team failed to verify...' thành cụm danh từ sở hữu gọn 'The team's failure to verify...' đi kèm động từ mạnh 'delayed'.",
                                "grammar_practice",
                            ),
                            _mcq(
                                "[C1 U5.3] Theo đoạn 3, vì sao tác giả phản đối việc áp đặt các lệnh cấm tuyệt đối không thể kiểm soát ('unenforceable bans')?",
                                [
                                    "Vì chúng làm trầm trọng thêm sự bất bình đẳng giữa người tuân thủ minh bạch và người sử dụng lén lút.",
                                    "Vì các công cụ tạo sinh không thể viết được thư từ hành chính thường lệ.",
                                    "Vì sinh viên luôn đạt điểm cao hơn trong thi vấn đáp khi giao toàn bộ dàn ý cho phần mềm.",
                                    "Vì các trường đại học muốn bỏ hoàn toàn việc kiểm tra năng lực tổng hợp.",
                                ],
                                "Vì chúng làm trầm trọng thêm sự bất bình đẳng giữa người tuân thủ minh bạch và người sử dụng lén lút.",
                                "Đoạn 3 nêu rõ: 'unenforceable bans that exacerbate disparities between transparent and covert users'.",
                                "reading_comprehension",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u5-l4-academic-lecture-cohesion-listening",
                        "title": "Bài 5.4: Luyện nghe Bài giảng Chuyên đề C1 — Tracing Macro-Cohesion in Policy Lectures",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu bài giảng học thuật C1 có mật độ danh từ hóa cao, theo dõi cách giảng viên đóng gói lập luận qua các Shell Nouns ('this asymmetry', 'that dual mandate') để nắm cấu trúc toàn bài.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Nhận diện cách người giảng dùng cụm chỉ định 'This information asymmetry' và 'Such regulatory fragmentation' để chuyển sang hệ quả tiếp theo.",
                                "Tóm tắt chính xác nghịch lý trong chia sẻ dữ liệu y tế xuyên biên giới và giải pháp kiến trúc liên bang (federated analytics).",
                            ],
                            "introduction": "Khi nghe bài giảng đại học hoặc báo cáo viện nghiên cứu bằng tiếng Anh C1, người học dễ bị hụt hơi nếu cố dịch từng danh từ dài. Bí quyết là bắt các 'mốc neo Shell Noun' ở đầu mỗi nhịp nói—chúng cho bạn biết giảng viên vừa gom toàn bộ 30 giây trước thành khái niệm gì.",
                            "listening": _c1_listening(
                                scenario="Trích đoạn bài giảng chuyên đề Sau đại học về Quản trị Dữ liệu Y sinh Quốc tế của Giáo sư Nair.",
                                transcript=(
                                    "Prof. Nair: Let's examine why rare-disease clinical breakthroughs remain frustratingly slow despite digitized hospital records. Individual research centers often guard patient datasets fiercely to comply with national privacy statutes and protect publication priority. Understandable though those institutional incentives are, this fragmentation leaves each hospital with cohorts too small to detect subtle genetic markers.\n"
                                    "Student: Couldn't WHO or a regional consortium simply pool all anonymized records into one central repository?\n"
                                    "Prof. Nair: In theory, yes; in practice, genomic sequences are almost impossible to anonymize irreversibly. Cross-referencing a handful of rare markers against public genealogy databases can re-identify individuals. This re-identification risk explains public reluctance to endorse centralized medical lakes.\n"
                                    "How, then, do we reconcile strict patient confidentiality with statistical power? Increasingly, consortia turn to federated analytics: rather than moving raw patient files across borders, researchers send audited algorithms to run locally inside each hospital's firewall and aggregate only the encrypted mathematical weights. Such an architecture preserves local custody while unlocking multi-continent sample sizes."
                                ),
                                transcript_vi=(
                                    "GS. Nair: Hãy xem xét vì sao các đột phá lâm sàng về bệnh hiếm vẫn diễn ra chậm chạp đáng tiếc bất chấp hồ sơ bệnh viện đã được số hóa. Từng trung tâm nghiên cứu thường bảo vệ dữ liệu bệnh nhân rất chặt để tuân thủ luật quyền riêng tư quốc gia và giữ quyền ưu tiên công bố khoa học. Dù những động lực thể chế ấy hoàn toàn dễ hiểu, sự phân mảnh này khiến mỗi bệnh viện chỉ có các nhóm mẫu quá nhỏ để phát hiện những dấu ấn di truyền tinh vi.\n"
                                    "Sinh viên: Chẳng lẽ WHO hoặc một liên minh khu vực không thể đơn giản là gom toàn bộ hồ sơ đã ẩn danh vào một kho lưu trữ tập trung duy nhất sao?\n"
                                    "GS. Nair: Về lý thuyết thì có thể; nhưng trên thực tế, chuỗi hệ gen gần như không thể ẩn danh một cách không thể đảo ngược. Việc đối chiếu chéo một vài dấu ấn hiếm với các cơ sở dữ liệu phả hệ công khai có thể định danh lại từng cá nhân. Rủi ro tái định danh này lý giải sự dè dặt của công chúng trong việc ủng hộ các kho hồ sơ y tế tập trung.\n"
                                    "Vậy làm thế nào chúng ta dung hòa được tính bảo mật nghiêm ngặt của bệnh nhân với độ mạnh thống kê? Ngày càng nhiều liên minh chuyển sang phân tích liên bang (federated analytics): thay vì chuyển file bệnh nhân thô qua biên giới, các nhà nghiên cứu gửi thuật toán đã kiểm định tới chạy cục bộ ngay bên trong tường lửa của từng bệnh viện và chỉ tổng hợp các trọng số toán học đã mã hóa. Một kiến trúc như vậy vừa giữ nguyên quyền lưu giữ tại chỗ vừa mở khóa được cỡ mẫu xuyên lục địa."
                                ),
                                key_expressions=[
                                    "this fragmentation leaves each hospital with... (Shell Noun gom nguyên nhân thành hệ quả cỡ mẫu nhỏ)",
                                    "This re-identification risk explains public reluctance to... (Shell Noun nối rủi ro kỹ thuật với thái độ xã hội)",
                                    "reconcile strict patient confidentiality with statistical power (câu hỏi trung tâm đặt hai mục tiêu xung đột)",
                                    "Such an architecture preserves local custody while unlocking... (Shell Noun tổng kết giải pháp federated analytics)",
                                ],
                                listening_strategy="Ghi chú 3 mốc Shell Noun nối ý của GS. Nair: (1) 'this fragmentation' -> mẫu quá nhỏ; (2) 'This re-identification risk' -> không thể gom kho tập trung; (3) 'Such an architecture' (federated analytics) -> thuật toán đến dữ liệu thay vì dữ liệu đi xa.",
                            ),
                            "guided_practice": {
                                "title": "Vẽ sơ đồ chuỗi lập luận 3 mắt xích từ bài giảng",
                                "steps": [
                                    "Giải thích vì sao giải pháp 'ẩn danh hóa rồi gom vào một kho trung tâm' của sinh viên thất bại đối với dữ liệu hệ gen (genomic sequences).",
                                    "Tóm tắt cơ chế 'federated analytics' giúp 'reconcile A with B' như thế nào.",
                                ],
                                "worked_example": "Centralized anonymization fails due to genomic re-identification -> Federated analytics sends audited code to local firewalls, aggregating only encrypted weights.",
                            },
                            "independent_practice": {
                                "title": "Tóm tắt miệng bài giảng trong 60 giây dùng 2 Shell Nouns",
                                "task": "Đóng vai sinh viên trình bày lại nội dung cốt lõi bài giảng của GS. Nair trong 60 giây cho bạn cùng nhóm, bắt buộc dùng 'This fragmentation', 'reconcile ... with ...', và 'Such an architecture'.",
                                "self_check": [
                                    "Giải thích đúng chiều di chuyển: thuật toán chạy cục bộ, dữ liệu thô không rời bệnh viện.",
                                    "Nối câu mượt mà không cần lạm dụng 'and then / moreover'.",
                                ],
                            },
                            "summary": [
                                "Nghe bài giảng học thuật C1 hiệu quả nhờ bắt các mỏ neo Shell Noun ('this fragmentation', 'this re-identification risk', 'such an architecture') nối kết vấn đề – rào cản – giải pháp.",
                            ],
                            "knowledge_connection": {
                                "previous": "Trải nghiệm kỹ thuật Given-to-New Cohesion trong diễn ngôn nói học thuật.",
                                "next": "Tự tay viết Tóm lược Tổng hợp Chính sách (Policy Synthesis Brief) mật độ thông tin cao ở Bài 5.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U5.4] Theo Giáo sư Nair, vì sao việc gom dữ liệu hệ gen đã ẩn danh vào một kho tập trung duy nhất vẫn tiềm ẩn rủi ro lớn?",
                                [
                                    "Vì chuỗi hệ gen rất khó ẩn danh vĩnh viễn và có thể bị tái định danh khi đối chiếu chéo với cơ sở dữ liệu phả hệ công khai.",
                                    "Vì phần lớn các trung tâm y tế vẫn lưu trữ hồ sơ bệnh nhân bệnh hiếm trên giấy và chưa chuyển sang hệ thống số hóa.",
                                    "Vì các thuật toán phân tích mã hóa hiện đại không tương thích kỹ thuật để vận hành bên trong tường lửa bảo mật của bệnh viện.",
                                    "Vì việc tăng cỡ mẫu bệnh nhân lên quá lớn sẽ làm nhiễu và giảm khả năng phát hiện các dấu ấn di truyền hiếm gặp.",
                                ],
                                "Vì chuỗi hệ gen rất khó ẩn danh vĩnh viễn và có thể bị tái định danh khi đối chiếu chéo với cơ sở dữ liệu phả hệ công khai.",
                                "GS. Nair giải thích: 'genomic sequences are almost impossible to anonymize irreversibly. Cross-referencing a handful of rare markers... can re-identify individuals.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C1 U5.4] Mô hình 'federated analytics' giải quyết bài toán bảo mật và cỡ mẫu bằng cơ chế nào?",
                                [
                                    "Giữ nguyên hồ sơ bệnh nhân tại bệnh viện, gửi thuật toán đã kiểm toán đến chạy cục bộ và chỉ tổng hợp các trọng số toán học đã mã hóa.",
                                    "Xóa bỏ toàn bộ thông tin dấu ấn di truyền hiếm gặp trước khi tải nguyên bản hồ sơ bệnh nhân lên kho lưu trữ đám mây công cộng.",
                                    "Chỉ cấp phép độc quyền cho duy nhất một bệnh viện tuyến trung ương tại mỗi châu lục được tiếp cận dữ liệu bệnh hiếm.",
                                    "Yêu cầu toàn bộ bệnh nhân ký văn bản từ bỏ hoàn toàn quyền bảo mật hồ sơ y tế cá nhân để đổi lấy việc được điều trị.",
                                ],
                                "Giữ nguyên hồ sơ bệnh nhân tại bệnh viện, gửi thuật toán đã kiểm toán đến chạy cục bộ và chỉ tổng hợp các trọng số toán học đã mã hóa.",
                                "Bài giảng nêu rõ: 'researchers send audited algorithms to run locally inside each hospital's firewall and aggregate only the encrypted mathematical weights.'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C1 U5.4] Đúng hay Sai: Sự phân mảnh dữ liệu giữa các viện nghiên cứu khiến từng bệnh viện chỉ có các nhóm mẫu quá nhỏ để phát hiện dấu ấn di truyền tinh vi của bệnh hiếm.",
                                True,
                                "Đúng — GS. Nair chỉ rõ: 'this fragmentation leaves each hospital with cohorts too small to detect subtle genetic markers.'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u5-l5-cohesive-policy-brief-production",
                        "title": "Bài 5.5: Thực hành Viết & Nói C1 — Viết Bản Tóm lược Tổng hợp Mạch lạc (Cohesive Policy Brief)",
                        "skill_focus": "writing",
                        "objective": "Viết Bản Tóm lược Tổng hợp (Policy Synthesis Brief, 200–240 từ) và trình bày miệng 90 giây đạt độ kết dính Given-to-New tự nhiên bằng Nominalization và Shell Nouns mà không phụ thuộc từ nối cơ học.",
                        "estimated_minutes": 28,
                        "content": {
                            "learning_objectives": [
                                "Viết văn bản chính sách 200–240 từ không dùng các từ nối liệt kê máy móc ('Firstly, Secondly, Moreover, Furthermore'), thay bằng tối thiểu 3 cầu nối Shell Noun / Nominalization.",
                                "Trình bày tóm tắt điều hành 90 giây nêu bật thế lưỡng nan ('reconciling A with B') và kiến trúc giải pháp.",
                            ],
                            "introduction": "Thử thách thực hành cuối Unit 5 là bài kiểm tra độ trưởng thành văn phong C1 rõ nét nhất: hãy viết một bản tóm lược 3 đoạn sắc gọn mà người đọc cảm nhận dòng chảy tất yếu từ câu đầu tới câu cuối hoàn toàn nhờ liên kết ngữ nghĩa Given-to-New.",
                            "grammar": [
                                {
                                    "title": "Checklist Liên kết Văn bản Không Từ nối Máy móc (Zero-Crutch Cohesion C1)",
                                    "formula": "Paragraph 1 (Problem & Tension) -> Bridge 1: 'This disparity / Such fragmentation...' -> Paragraph 2 (Why False Dichotomies Fail) -> Bridge 2: 'Reconciling [A] with [B] therefore requires...' -> Paragraph 3 (Targeted Architecture)",
                                    "usage": "Chuẩn mực văn phong của các báo cáo OECD, World Bank và tạp chí học thuật quốc tế.",
                                    "examples": [
                                        "Reconciling open scientific collaboration with export-control compliance requires tiered repository access.",
                                    ],
                                    "common_mistakes": [
                                        "Viết đại từ 'This' trơ trọi đầu đoạn 2 ('This is a big problem.') thay vì định danh chính xác ('This regulatory disparity...').",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Báo cáo miệng 90 giây về cách dung hòa minh bạch lương với bảo mật cá nhân",
                                "scenario": "Ban nhân sự đang tranh cãi gay gắt giữa hai phe: công khai toàn bộ bảng lương từng cá nhân hoặc giữ bí mật tuyệt đối. Hãy đề xuất mô hình dung hòa trong 90 giây.",
                                "sample_dialogue": [
                                    "Chair: We seem stuck between total salary secrecy and publishing every employee's exact paycheck.",
                                    "You: Framing the debate as complete secrecy versus radical exposure sets up a false dichotomy. Opaque pay bargaining has clearly exacerbated gender and tenure disparities across comparable roles. Publishing named individual salaries, however, breeds interpersonal friction and privacy reluctance. How we reconcile equitable transparency with individual privacy is through audited salary bands: every role lists an explicit compensation range and objective promotion criteria, while independent annual audits verify parity across cohorts. Such a framework eliminates hidden pay gaps without exposing personal financial records.",
                                ],
                                "useful_phrases": [
                                    "Framing the debate as [A] versus [B] sets up a false dichotomy.",
                                    "This opacity/fragmentation has exacerbated disparities across...",
                                    "How we reconcile [A] with [B] is through...",
                                    "Such a framework eliminates ... without exposing ...",
                                ],
                                "pronunciation_focus": "Nhấn rõ danh từ vỏ đi sau 'This / Such' ('THIS dis-PA-rity', 'SUCH a FRAME-work') để người nghe nhận ra ngay bạn đang gói lại ý vừa trình bày.",
                            },
                            "writing": {
                                "prompt": "Viết một Bản Tóm lược Tổng hợp Chính sách (Policy Synthesis Brief, 200–240 từ) đề xuất giải pháp dung hòa hai mục tiêu đang xung đột trong y tế, giáo dục, đô thị hoặc quản trị dữ liệu.",
                                "word_count_target": "200–240 từ",
                                "instructions": "KHÔNG sử dụng các từ 'Firstly, Secondly, Moreover, Furthermore, Besides'. Bắt buộc sử dụng ít nhất: (1) 3 cầu nối 'This/Such + Shell Noun' hoặc cụm danh từ hóa Given-to-New, (2) cấu trúc 'reconcile A with B', và (3) 3 từ vựng Unit 5 (proliferation, disparity, exacerbate, dichotomy, trajectory).",
                                "sample_answer": (
                                    "Rapid expansion of short-term tourist rentals has injected vital income into historic coastal towns while simultaneously shrinking long-term housing stock for nurses, teachers, and service workers. "
                                    "This growing housing disparity threatens the very municipal workforce on which year-round tourism depends.\n\n"
                                    "Public hearings frequently pit outright rental bans against unrestricted market freedom—a false dichotomy that serves neither residents nor small property owners. "
                                    "Blanket prohibitions tend to push listings onto unmonitored informal channels and devastate family-run guesthouses, whereas unchecked proliferation of investor-owned holiday apartments hollows out neighborhood schools. "
                                    "Continuing on that unregulated trajectory would exacerbate seasonal labor shortages across essential public services.\n\n"
                                    "Reconciling tourism vitality with community livability requires differentiated licensing rather than blunt bans. "
                                    "Municipalities can permit primary residents to host guests up to ninety nights annually while capping commercial multi-unit conversions in transit-linked residential zones and dedicating lodging levies to workforce housing. "
                                    "Such targeted calibration preserves local household income while restoring stable rental supply for full-time residents. Crucially, this balanced regulatory framework avoids the unintended displacement caused by blanket prohibitions while generating a predictable revenue stream for municipal transit and affordable housing maintenance. Coupled with automated registration audits that flag unlicensed commercial operators early, the policy reconciles hospitality vitality with long-term neighborhood cohesion and civic accountability."
                                ),
                                "rubric": [
                                    "Điểm mạnh về Liên kết Given-to-New (C1): Các câu và đoạn gắn kết tự nhiên qua Shell Nouns ('This growing housing disparity', 'a false dichotomy', 'that unregulated trajectory', 'Such targeted calibration') mà không cần từ nối liệt kê cơ học; cần cải thiện nếu còn dùng 'This' trơ trọi hoặc 'Moreover/Firstly'.",
                                    "Điểm mạnh về Danh từ hóa Cân bằng: Cụm danh từ hóa súc tích đi cùng động từ sắc bén ('threatens', 'hollows out', 'preserves'); cần cải thiện nếu mắc lỗi zombie nouns dài dòng.",
                                    "Điểm mạnh về Tư duy Tổng hợp: Bác bỏ lưỡng phân cực đoan và đưa ra cơ chế phân tầng khả thi.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm chứng 'Zero-Crutch Cohesion' trong bài mẫu",
                                "steps": [
                                    "Đếm số lần xuất hiện của 'Firstly/Moreover/Furthermore' trong bài mẫu (= 0 lần!) và gạch chân 5 cụm danh từ nối mạch thay thế chúng.",
                                    "Phân tích cách cụm 'Reconciling tourism vitality with community livability' ở đầu đoạn 3 gom cả hai vế của đoạn 1–2 để mở ra giải pháp.",
                                ],
                                "worked_example": "End of S1: '...shrinking long-term housing stock...' -> Start of S2: 'This growing housing disparity threatens...'",
                            },
                            "independent_practice": {
                                "title": "Viết Policy Synthesis Brief 200–240 từ không từ nối liệt kê",
                                "task": "Chọn 1 bài toán chính sách hai chiều (ví dụ: AI trong tuyển dụng, giao thông phát thải thấp, hoặc dữ liệu y tế), viết bản tóm lược 200–240 từ không dùng từ nối cơ học và tự đánh giá theo rubric.",
                                "self_check": [
                                    "Ctrl+F xác nhận 0 từ 'Firstly / Secondly / Moreover / Furthermore / Besides'.",
                                    "Có ít nhất 3 cầu nối 'This/Such/That + Noun' rõ nghĩa.",
                                ],
                            },
                            "summary": [
                                "Hoàn thành Unit 5: làm chủ nghệ thuật liên kết văn bản ngầm (organic cohesion) bằng Shell Nouns và Nominalization chuẩn học thuật C1.",
                            ],
                            "knowledge_connection": {
                                "previous": "Đưa năng lực đọc liên kết ở Bài 5.3–5.4 thành kỹ năng viết chính sách tinh gọn.",
                                "next": "Làm Unit 5 Assessment rồi bước sang Unit 6: Cụm Giới từ Phức Chuyên ngành & Đề xuất Thuyết phục Các bên Liên quan.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U5.5] Câu thứ hai nào dưới đây tạo liên kết Given-to-New chuẩn C1 nhất ngay sau câu: 'Suburban sprawl has forced commuters onto congested ring roads while starving rail lines of fare revenue.'?",
                                [
                                    "This spatial imbalance exacerbates both peak-hour emissions and municipal transit deficits.",
                                    "This urban pattern is very bad for commuters and furthermore municipal buses and trains are slow too.",
                                    "Secondly, an exacerbation of peak-hour emissions and rail deficits is happening every morning by commuters.",
                                    "Moreover, suburban people drive private cars onto ring roads and regional trains lose fare money every year.",
                                ],
                                "This spatial imbalance exacerbates both peak-hour emissions and municipal transit deficits.",
                                "'This spatial imbalance' đóng gói chính xác hai hiện tượng đối nghịch ở câu trước làm chủ ngữ cho động từ mạnh 'exacerbates'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C1 U5.5] Điền giới từ đúng đi kèm động từ 'reconcile': 'The new charter seeks to reconcile academic freedom ___ rigorous data-security protocols.'",
                                ["with"],
                                "Cấu trúc chuẩn: 'reconcile A with B' = dung hòa A với B.",
                                hint="Giới từ 4 chữ cái",
                            ),
                            _order(
                                "[C1 U5.5] Sắp xếp các cụm thành câu mở đầu đoạn giải pháp chuẩn C1:",
                                ["Reconciling", "grid reliability", "with rapid decarbonization", "requires", "regional battery", "storage."],
                                "Danh động từ 'Reconciling A with B' làm chủ ngữ khái quát hóa trực tiếp bài toán chính sách.",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C1 Unit 5 Assessment] Chọn phương án hoàn chỉnh đúng ngữ nghĩa và collocation C1: 'Unregulated payday lending did not merely reflect household distress; it actively ___ debt traps across low-income wards.'",
                        ["exacerbated", "exaggerated", "reconciled", "proliferated"],
                        "exacerbated",
                        "'exacerbate debt traps' = làm trầm trọng thêm bẫy nợ (ngoại động từ đi với tân ngữ tiêu cực; 'proliferate' là nội động từ, 'exaggerate' là phóng đại lời nói).",
                    ),
                    _fill(
                        "[C1 Unit 5 Assessment] Điền danh từ C1 phù hợp sau 'This' để đóng gói câu trước ('Three provinces adopted incompatible charging plugs.'): 'This technical ___ slowed electric-freight adoption along the corridor.'",
                        ["fragmentation", "disparity"],
                        "Cả 'fragmentation' (sự phân mảnh thiếu đồng bộ) hoặc 'disparity' (sự chênh lệch/khác biệt) đều đóng vai trò Shell Noun chuẩn xác.",
                        hint="Danh từ bắt đầu bằng 'frag...' (sự phân mảnh)",
                    ),
                    _tf(
                        "[C1 Unit 5 Assessment] Đúng hay Sai: Trong văn viết học thuật C1, việc biến mọi động từ thành cụm danh từ dài kèm bị động ('The carrying out of an investigation of...') luôn được coi là phong cách tốt hơn động từ chủ động rõ ràng.",
                        False,
                        "Sai — đó là lỗi lạm dụng 'zombie nouns' làm câu nặng nề; C1 chỉ danh từ hóa có mục đích để nén thông tin nối mạch Given-to-New hoặc gọi tên khái niệm trừu tượng.",
                    ),
                    _order(
                        "[C1 Unit 5 Assessment] Sắp xếp thành câu phê bình tư duy nhị nguyên chuẩn C1:",
                        ["Pitting", "research excellence", "against teaching quality", "sets up", "a false", "dichotomy."],
                        "'Pitting A against B sets up a false dichotomy' là mẫu câu học thuật sắc bén để bác bỏ lối tư duy một mất một còn.",
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 6: EXECUTIVE PROPOSALS, COMPLEX PREPOSITIONS & STAKEHOLDER PERSUASION
            # -----------------------------------------------------------------
            {
                "title": "Unit 6: Executive Proposals, Complex Prepositions & Stakeholder Persuasion",
                "description": "Hệ thống cụm giới từ phức – tính từ điều kiện cấp điều hành (in light of, at the expense of, commensurate with, contingent on) và nghệ thuật viết đề xuất đầu tư C1.",
                "lessons": [
                    {
                        "slug": "en-c1-u6-l1-executive-proposal-vocab",
                        "title": "Bài 6.1: Từ vựng & Cụm điều kiện Cấp điều hành (commensurate, contingent, at the expense of)",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 6 mục từ/cụm từ điều hành – hợp đồng C1 (commensurate with, contingent on, at the expense of, spearhead, viable, trade-off) trong đề xuất chiến lược.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Nắm vững nghĩa, sắc thái và giới từ cố định của: commensurate with, contingent on/upon, at the expense of, spearhead, economically viable, inherent trade-off.",
                                "Diễn đạt điều kiện giải ngân, tương quan chi phí – lợi ích và sự đánh đổi chiến lược bằng ngôn ngữ điều hành chuẩn C1.",
                            ],
                            "introduction": "Khi trình bày một đề xuất ngân sách hay hợp tác ở cấp độ C1, người ra quyết định luôn tìm kiếm 3 yếu tố: Lợi ích có tương xứng với rủi ro không ('commensurate with')? Giải ngân gắn với điều kiện ràng buộc nào ('contingent on')? Và mục tiêu này có đang đạt được bằng cái giá hy sinh chất lượng khác không ('at the expense of')?",
                            "vocabulary": [
                                {
                                    "word": "commensurate (with)",
                                    "reading": "/kəˈmen.sɚ.ət/",
                                    "pos": "adjective",
                                    "meaning": "tương xứng, cân xứng về quy mô hoặc mức độ (lương thưởng, rủi ro, hình phạt, lợi tức)",
                                    "example": "Equity incentives must be commensurate with measurable long-term value creation.",
                                    "example_vi": "Các gói thưởng cổ phần phải tương xứng với giá trị dài hạn đo lường được tạo ra.",
                                    "collocations": ["salary commensurate with experience", "returns commensurate with risk"],
                                    "context": "Luôn đi với giới từ 'with' (hoặc 'to', nhưng 'with' phổ biến nhất trong kinh doanh/pháp lý).",
                                    "common_mistake": "Dùng sai giới từ 'commensurate for experience' -> ✓ 'commensurate with experience'.",
                                },
                                {
                                    "word": "contingent (on / upon)",
                                    "reading": "/kənˈtɪn.dʒənt/",
                                    "pos": "adjective",
                                    "meaning": "phụ thuộc vào điều kiện tiên quyết (chỉ xảy ra nếu điều kiện kia được đáp ứng)",
                                    "example": "Phase-Two funding remains strictly contingent on independent security certification.",
                                    "example_vi": "Khoản tài trợ Giai đoạn Hai phụ thuộc nghiêm ngặt vào điều kiện đạt chứng nhận bảo mật độc lập.",
                                    "collocations": ["strictly contingent on", "contingent approval", "contingency plan"],
                                    "context": "Trang trọng và mang tính ràng buộc hợp đồng cao hơn 'depending on'.",
                                    "common_mistake": "Nhầm tính từ 'contingent on' với danh từ 'a contingent of delegates' (một đoàn đại biểu).",
                                },
                                {
                                    "word": "at the expense of",
                                    "reading": "/æt ði ɪkˈspens əv/",
                                    "pos": "prepositional idiom",
                                    "meaning": "đánh đổi bằng sự thiệt hại/hy sinh của (một giá trị hoặc nhóm khác)",
                                    "example": "Short-term margin expansion must never come at the expense of clinical safety.",
                                    "example_vi": "Việc mở rộng biên lợi nhuận ngắn hạn không bao giờ được đánh đổi bằng sự an toàn lâm sàng.",
                                    "collocations": ["come at the expense of", "pursue speed at the expense of rigor"],
                                    "context": "Cụm từ số 1 để cảnh báo hệ quả đánh đổi mất cân bằng trong quản trị.",
                                    "common_mistake": "Viết số nhiều 'at the expenses of' -> ✓ luôn dùng số ít 'at the expense of'.",
                                },
                                {
                                    "word": "spearhead",
                                    "reading": "/ˈspɪr.hed/",
                                    "pos": "verb / noun",
                                    "meaning": "đi đầu dẫn dắt, chủ trì mũi nhọn (một cuộc cải cách, sáng kiến chiến lược)",
                                    "example": "Dr. Vance spearheaded the cross-border grid interconnectivity initiative.",
                                    "example_vi": "Tiến sĩ Vance đã chủ trì dẫn dắt sáng kiến kết nối lưới điện xuyên biên giới.",
                                    "collocations": ["spearhead an initiative/reform", "spearhead the transition"],
                                    "context": "Năng động và mạnh mẽ hơn 'lead' trong hồ sơ năng lực và thông cáo chiến lược.",
                                    "common_mistake": "Thêm giới từ 'spearhead on a project' -> ngoại động từ trực tiếp: 'spearhead a project'.",
                                },
                                {
                                    "word": "viable",
                                    "reading": "/ˈvaɪ.ə.bəl/",
                                    "pos": "adjective",
                                    "meaning": "khả thi và có khả năng tự duy trì sống còn lâu dài (về kinh tế, kỹ thuật, sinh thái)",
                                    "example": "Subsidies alone cannot make an energy-intensive process commercially viable.",
                                    "example_vi": "Riêng trợ cấp không thể biến một quy trình tiêu tốn quá nhiều năng lượng thành khả thi bền vững về mặt thương mại.",
                                    "collocations": ["commercially/economically viable", "viable alternative", "long-term viability"],
                                    "context": "Khác nhẹ với 'feasible' (làm được về kỹ thuật ban đầu): 'viable' nhấn mạnh khả năng TỒN TẠI & VẬN HÀNH BỀN VỮNG sau khi ra đời.",
                                    "common_mistake": "Đọc sai âm đầu thành /ˈviː-/; phát âm chuẩn là /ˈvaɪ.ə.bəl/.",
                                },
                                {
                                    "word": "trade-off",
                                    "reading": "/ˈtreɪd.ɔːf/",
                                    "pos": "noun",
                                    "meaning": "sự đánh đổi tất yếu giữa hai ưu tiên không thể tối đa hóa hoàn toàn cùng lúc",
                                    "example": "Every encryption layer introduces a measurable trade-off between latency and security.",
                                    "example_vi": "Mỗi lớp mã hóa đều đưa vào một sự đánh đổi đo lường được giữa độ trễ và tính bảo mật.",
                                    "collocations": ["inherent/inevitable trade-off between", "navigate trade-offs"],
                                    "context": "Thể hiện tư duy trưởng thành C1: nhìn thẳng vào chi phí cơ hội thay vì hứa hẹn mọi thứ đều miễn phí.",
                                    "common_mistake": "Dùng giới từ 'trade-off of A with B' thay vì 'trade-off between A and B'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Ghép đúng cụm giới từ điều kiện vào điều khoản đề xuất",
                                "steps": [
                                    "Điền cụm đúng: 'Bonus payouts are ___ audited customer retention, ensuring growth never comes ___ service quality.' -> 'contingent on (hoặc commensurate with)' / 'at the expense of'.",
                                    "So sánh 'feasible' (xây được tuyến tàu) và 'economically viable' (tuyến tàu đủ doanh thu/lợi ích để vận hành lâu dài).",
                                ],
                                "worked_example": "Continued sponsorship is contingent on achieving unit costs commensurate with regional benchmarks, without cutting corners at the expense of worker safety.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 điều khoản đề xuất dự án chuẩn điều hành",
                                "task": "Viết 3 câu cho một bản đề xuất ngân sách sử dụng 'commensurate with', 'contingent on', 'at the expense of' và 'inherent trade-off'.",
                                "self_check": [
                                    "Giữ số ít ở 'at the expense of'.",
                                    "Đi đúng giới từ: 'commensurate with', 'contingent on', 'trade-off between A and B'.",
                                ],
                            },
                            "summary": [
                                "Bộ từ điều hành C1 (commensurate with, contingent on, at the expense of, spearhead, viable, trade-off) giúp định lượng rõ điều kiện, sự tương xứng và chi phí cơ hội.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp với kỹ thuật Nominalization ở Unit 5 để viết câu đề xuất súc tích, giàu sức nặng.",
                                "next": "Học hệ thống Cụm giới từ phức định khung (Complex Prepositions: in light of, with respect to, pursuant to, by virtue of) ở Bài 6.2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U6.1] Chọn tính từ đi kèm giới từ 'with' mang nghĩa 'tương xứng về quy mô/mức độ': 'The arbitrator awarded damages ___ with the documented revenue loss.'",
                                ["commensurate", "contingent", "viable", "contentious"],
                                "commensurate",
                                "'commensurate with' = tương xứng, cân xứng với mức thiệt hại doanh thu đã được ghi nhận.",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C1 U6.1] Điền từ số ít đúng hoàn thành thành ngữ chỉ sự đánh đổi thiệt hại: 'Rapid user acquisition should never come at the ___ of platform reliability.'",
                                ["expense"],
                                "Thành ngữ cố định: 'at the expense of' (luôn dùng số ít 'expense').",
                                hint="Danh từ số ít 7 chữ cái: at the ___ of",
                            ),
                            _match(
                                "[C1 U6.1] Nối mục từ điều hành C1 với ý nghĩa chính xác:",
                                {
                                    "contingent on": "phụ thuộc vào việc đáp ứng một điều kiện tiên quyết",
                                    "spearhead": "chủ trì, đi đầu dẫn dắt một sáng kiến chiến lược",
                                    "commercially viable": "có khả năng tự duy trì và vận hành bền vững về thương mại",
                                    "inherent trade-off": "sự đánh đổi bản chất giữa hai mục tiêu cạnh tranh",
                                },
                                "Làm chủ 4 khái niệm này giúp bản đề xuất và thương lượng C1 chặt chẽ như chuyên gia tư vấn.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u6-l2-complex-prepositions-discourse-framing",
                        "title": "Bài 6.2: Cụm Giới từ Phức Chuyên ngành (in light of, pursuant to, by virtue of, in lieu of)",
                        "skill_focus": "grammar",
                        "objective": "Sử dụng chính xác và tiết chế các cụm giới từ phức bậc C1 (in light of, by virtue of, in lieu of, pursuant to, irrespective of) để định khung căn cứ pháp lý – thực tiễn mà không sa vào bệnh sáo rỗng hành chính.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt chính xác chức năng ngữ nghĩa và thanh ghi của 5 cụm giới từ phức C1: in light of, by virtue of, in lieu of, pursuant to, irrespective of.",
                                "Biết khi nào nên dùng cụm giới từ phức để định khung chính xác và khi nào phải tránh cụm rườm rà vô nghĩa ('due to the fact that' -> 'because').",
                            ],
                            "introduction": "Một ranh giới tinh tế ở trình độ C1 là phân biệt giữa 'cụm giới từ phức mang nghĩa chuyên biệt không thể thay bằng giới từ đơn' (như 'in lieu of' = thay thế ngang giá cho, 'by virtue of' = nhờ vào địa vị/đặc tính nội tại) với 'văn phong hành chính rườm rà' ('in the event that' khi chỉ cần 'if').",
                            "grammar": [
                                {
                                    "title": "1. Năm Cụm Giới từ Phức Có Giá trị Ngữ nghĩa Chuyên biệt Bậc C1",
                                    "formula": "in light of + N (xét theo bằng chứng/diễn biến mới) | by virtue of + N (nhờ có đặc tính/thẩm quyền nội tại) | in lieu of + N (thay thế cho nghĩa vụ/khoản khác) | pursuant to + N (chiếu theo điều khoản luật/hợp đồng) | irrespective of + N/whether (bất kể)",
                                    "usage": "Tất cả đều theo sau bởi Cụm danh từ hoặc V-ing (hoặc mệnh đề 'whether' sau 'irrespective of'). Đặt ở đầu câu giúp định khung căn cứ lập luận ngay lập tức.",
                                    "examples": [
                                        "In light of third-quarter audit disclosures, the credit committee tightened collateral thresholds.",
                                        "Employees may elect compensatory leave in lieu of overtime pay.",
                                        "By virtue of its deepwater harbour and rail links, the port serves as the region's logistics hub.",
                                        "Pursuant to Article 14 of the charter, all procurement bids exceeding $50,000 require public tender.",
                                        "Baseline encryption applies across all endpoints, irrespective of whether devices are company-owned.",
                                    ],
                                    "common_mistakes": [
                                        "Dùng 'pursuant to' trong email trò chuyện thông thường khiến câu cứng nhắc kệch cỡm (chỉ dùng cho luật, điều lệ, hợp đồng chính thức!).",
                                        "Sai ngữ pháp: 'In light of energy prices rose...' -> ✓ sau 'of' phải là cụm danh từ/V-ing: 'In light of rising energy prices...'.",
                                    ],
                                },
                                {
                                    "title": "2. Phân biệt Cụm Chuyên biệt C1 vs. Cụm Đệm Rườm rà Cần Cắt bỏ (Bloat Phrases)",
                                    "formula": "KEEP: in lieu of, by virtue of, commensurate with, irrespective of  |  CUT: 'due to the fact that' -> because/since; 'in order to be able to' -> to; 'at this point in time' -> now/currently",
                                    "usage": "Người viết C1 thực thụ quý trọng tính kinh tế của ngôn từ: mỗi cụm nhiều chữ phải mang lại độ chính xác mà từ đơn không diễn tả hết được.",
                                    "examples": [
                                        "Bloated: At this point in time, due to the fact that demand fell, we paused hiring. -> Crisp C1: In light of softening demand, we have paused hiring.",
                                    ],
                                    "common_mistakes": [
                                        "Tưởng viết càng dài càng 'cao cấp'; thực tế giám khảo C1–C2 trừ điểm nặng lỗi wordiness (dài dòng rỗng nghĩa).",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Chọn đúng cụm giới từ chuyên biệt & Cắt gọt từ đệm thừa",
                                "steps": [
                                    "Phân biệt 'in light of' vs. 'by virtue of': (1) '___ new clinical data, dosing guidelines changed.' -> In light of (căn cứ thông tin mới). (2) 'She chairs the senate ___ her role as provost.' -> by virtue of (nhờ chức vụ nắm giữ).",
                                    "Biên tập câu rườm rà: 'In the event that contractors prefer equity instead of cash at this point in time...' -> 'Should contractors request equity in lieu of cash...'.",
                                ],
                                "worked_example": "Pursuant to Clause 9, contractors receive milestone equity in lieu of upfront retainers, irrespective of currency fluctuations.",
                            },
                            "independent_practice": {
                                "title": "Viết 4 câu chính sách sử dụng đúng thanh ghi từng cụm",
                                "task": "Viết 4 câu ngắn: (1) dùng 'In light of + N', (2) dùng 'in lieu of + N', (3) dùng 'by virtue of + N', (4) dùng 'irrespective of whether...'.",
                                "self_check": [
                                    "Theo sau 'of' hoặc 'to' (trong 'pursuant to') bắt buộc là danh từ hoặc V-ing, không phải mệnh đề S+V.",
                                    "Loại bỏ hoàn toàn các cụm rác như 'due to the fact that'.",
                                ],
                            },
                            "summary": [
                                "5 cụm giới từ phức chuẩn C1: in light of (xét diễn biến mới), by virtue of (nhờ địa vị/đặc tính), in lieu of (thay thế ngang giá cho), pursuant to (chiếu theo điều luật), irrespective of (bất kể).",
                                "Súc tích là chuẩn mực C1: giữ cụm mang sắc thái chuyên biệt, thẳng tay cắt bỏ cụm đệm rườm rà.",
                            ],
                            "knowledge_connection": {
                                "previous": "Bổ trợ trực tiếp cho các tính từ điều kiện (commensurate with, contingent on) ở Bài 6.1.",
                                "next": "Đọc phân tích bản Đề xuất Đầu tư Chiến lược (Strategic Business Case) chuẩn C1 ở Bài 6.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U6.2] Chọn cụm giới từ phức đúng nhất cho ngữ cảnh quy chế nhân sự: 'Staff working on public holidays may claim two days of paid leave ___ cash overtime.'",
                                ["in lieu of", "by virtue of", "in light of", "pursuant of"],
                                "in lieu of",
                                "'in lieu of' (= instead of / as a substitute equivalent for) dùng chuẩn xác khi đổi quyền lợi/nghĩa vụ này thay cho khoản khác.",
                                "grammar_practice",
                            ),
                            _mcq(
                                "[C1 U6.2] Chọn cụm giới từ phù hợp nhất khi cập nhật kế hoạch dựa trên bằng chứng/diễn biến mới vừa phát sinh:",
                                [
                                    "In light of yesterday's port strike, inbound components have been rerouted via rail.",
                                    "By virtue of yesterday's port strike, inbound components are proud of rail.",
                                    "In lieu of yesterday's port strike, inbound components arrived last month.",
                                    "In light of the port went on strike yesterday, components rerouted.",
                                ],
                                "In light of yesterday's port strike, inbound components have been rerouted via rail.",
                                "'In light of + Noun phrase' = xét theo diễn biến/thông tin mới ('yesterday's port strike'); câu D sai vì sau 'of' dùng mệnh đề S+V.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C1 U6.2] Điền từ đúng (12 chữ cái, đồng nghĩa trang trọng của 'regardless') trước 'of whether': 'All clinical trials must publish summary outcomes, ___ of whether the drug met its primary endpoint.'",
                                ["irrespective"],
                                "'irrespective of whether...' = bất kể liệu rằng... (cấu trúc chuẩn mực trong quy định khoa học và pháp lý C1).",
                                hint="Từ bắt đầu bằng 'irresp...'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u6-l3-strategic-proposal-reading",
                        "title": "Bài 6.3: Đọc sâu Bản Đề xuất Chiến lược — Modernizing Cold-Chain Vaccine Logistics",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu một bản Đề xuất Đầu tư Điều hành bậc C1 (~270 từ), phân tích cách tác giả định lượng rủi ro hiện trạng, xử lý sự đánh đổi (trade-off) và thiết kế điều khoản giải ngân theo cột mốc.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Nhận diện kiến trúc thuyết phục của một bản Executive Business Case: Cost of Inaction -> Option Comparison & Trade-offs -> Contingent Phased Funding.",
                                "Đánh giá vì sao phương án lai (solar-battery micro-hubs) vượt trội hơn hai phương án cực đoan.",
                            ],
                            "introduction": "Trong thực tế làm việc quốc tế, một bản đề xuất C1 thành công không bao giờ chỉ ca ngợi phương án của mình là hoàn hảo. Nó thuyết phục hội đồng phê duyệt bằng cách tính rõ 'chi phí của việc không hành động' (cost of inaction) và chủ động gắn ngân sách với các điều kiện nghiệm thu nghiêm ngặt.",
                            "reading": {
                                "title": "Executive Proposal: Regional Cold-Chain Resilience for Rural Clinics",
                                "passage": (
                                    "In light of recurring summer grid brownouts across the northern provinces, vaccine spoilage in district health clinics reached fourteen percent last fiscal year—triple the national tolerance threshold. "
                                    "Maintaining the status quo is no longer financially or ethically viable: emergency air-freight replacements alone consumed $1.8 million, at the expense of routine preventive outreach.\n\n"
                                    "Two conventional remedies were evaluated and found wanting. Expanding diesel generator fleets offers rapid deployment, yet volatile fuel logistics and maintenance backlogs undermine reliability in remote valleys. "
                                    "Conversely, waiting five years for high-voltage grid extensions—commensurate though that upgrade would be with long-term industrial demand—leaves vulnerable communities exposed in the interim.\n\n"
                                    "We therefore propose spearheading a modular solar-plus-lithium cold-storage network across eighty priority clinics, budgeted at $2.4 million over eighteen months. "
                                    "While upfront capital outlays exceed diesel alternatives by thirty percent, zero fuel dependency yields payback within thirty-two months. "
                                    "To safeguard public funds, pursuant to Ministry Procurement Rule 8B, contractor disbursements will remain strictly contingent on verified telemetry: sixty percent upon installation and the remaining forty percent only after units sustain uninterrupted two-to-eight-degree storage through peak August heatwaves, irrespective of main-grid outages."
                                ),
                                "translation": (
                                    "Xét theo tình trạng sụt áp lưới điện mùa hè tái diễn tại các tỉnh phía bắc, tỷ lệ hỏng vắc-xin ở các trạm y tế huyện đã chạm mức 14% trong năm tài chính vừa qua—cao gấp ba lần ngưỡng cho phép quốc gia. "
                                    "Duy trì nguyên trạng không còn khả thi cả về tài chính lẫn đạo đức: riêng chi phí vận chuyển hàng không thay thế khẩn cấp đã ngốn 1,8 triệu USD, đánh đổi bằng việc cắt giảm các chương trình y tế dự phòng thường quy.\n\n"
                                    "Hai giải pháp truyền thống đã được thẩm định nhưng đều bộc lộ thiếu sót. Mở rộng đội máy phát chạy dầu diesel cho phép triển khai nhanh, song khâu hậu cần nhiên liệu bất ổn và tình trạng tồn đọng bảo trì làm suy yếu độ tin cậy tại các thung lũng xa xôi. "
                                    "Ngược lại, chờ đợi năm năm để kéo lưới điện cao thế—dù nâng cấp đó có tương xứng với nhu cầu công nghiệp dài hạn đi nữa—vẫn bỏ mặc các cộng đồng dễ tổn thương chịu rủi ro trong thời gian chờ đợi.\n\n"
                                    "Do đó, chúng tôi đề xuất chủ trì triển khai mạng kho lạnh mô-đun điện mặt trời kết hợp pin lithium tại tám mươi phòng khám ưu tiên, với dự toán 2,4 triệu USD trong mười tám tháng. "
                                    "Dù chi phí vốn ban đầu cao hơn phương án máy dầu 30%, việc không phụ thuộc nhiên liệu giúp hoàn vốn chỉ trong ba mươi hai tháng. "
                                    "Để bảo vệ ngân sách công, chiếu theo Quy tắc Mua sắm 8B của Bộ, việc giải ngân cho nhà thầu sẽ phụ thuộc nghiêm ngặt vào dữ liệu đo đạc từ xa đã xác thực: 60% khi lắp đặt xong và 40% còn lại chỉ được thanh toán sau khi thiết bị duy trì liên tục dải nhiệt 2–8 độ C xuyên suốt đợt nắng nóng đỉnh điểm tháng Tám, bất kể lưới điện chính có mất điện hay không."
                                ),
                                "strategy_tips": [
                                    "Chú ý cụm cổ điển C1 rất tinh tế ở đoạn 2: 'were evaluated and found wanting' ('found wanting' = bị phát hiện là thiếu sót, chưa đạt yêu cầu).",
                                    "Quan sát sự kết hợp mượt mà giữa đảo tính từ nhượng bộ ('commensurate though that upgrade would be with...') với toàn bộ từ vựng/cụm giới từ Unit 6 ('In light of', 'at the expense of', 'pursuant to', 'contingent on', 'irrespective of').",
                                ],
                                "key_vocabulary": [
                                    {"word": "status quo", "meaning": "hiện trạng, tình trạng đang tồn tại"},
                                    {"word": "be found wanting", "meaning": "tỏ ra thiếu sót, không đáp ứng được chuẩn mực kỳ vọng"},
                                    {"word": "upfront capital outlays", "meaning": "khoản chi phí đầu tư vốn ban đầu"},
                                    {"word": "disbursements", "meaning": "các đợt giải ngân thanh toán"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Giải phẫu 3 trụ cột làm nên sức thuyết phục của bản đề xuất",
                                "steps": [
                                    "Con số '$1.8 million emergency replacements' ở đoạn 1 đóng vai trò tâm lý gì khi người đọc nhìn thấy dự toán '$2.4 million' ở đoạn 3?",
                                    "Cơ chế thanh toán 60% / 40% ở đoạn 3 triệt tiêu rủi ro nào cho cơ quan nhà nước?",
                                ],
                                "worked_example": "Anchoring cost of inaction ($1.8M/yr wasted) makes $2.4M capex with 32-month payback & performance-contingent retention (40%) compelling.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn so sánh 2 phương án thay thế (80–100 từ)",
                                "task": "Mô phỏng đoạn 2 của bài đọc: viết 3–4 câu đánh giá và bác bỏ 2 phương án truyền thống cho một bài toán trong đơn vị của bạn, dùng 'found wanting' và 1 cấu trúc '[Adj] though [option] would be, ...'.",
                                "self_check": [
                                    "Nêu công bằng ưu điểm của từng phương án trước khi chỉ ra điểm nghẽn chí mạng.",
                                    "Dùng đúng giới từ đi kèm tính từ đảo (ví dụ: 'commensurate ... with').",
                                ],
                            },
                            "summary": [
                                "Một bản đề xuất chiến lược C1 xuất sắc định lượng rõ chi phí của hiện trạng ('status quo'), thừa nhận thẳng thắn trade-off chi phí đầu tư ban đầu và khóa rủi ro bằng điều khoản giải ngân 'contingent on' kết quả vận hành thực tế.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tích hợp hoàn chỉnh từ vựng Bài 6.1 và cụm giới từ phức Bài 6.2 trong một văn bản điều hành mẫu mực.",
                                "next": "Luyện nghe phiên thương lượng điều khoản hợp đồng giữa bên mua và nhà thầu ở Bài 6.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U6.3] Cụm 'were evaluated and found wanting' ở đầu đoạn 2 mang ý nghĩa gì?",
                                [
                                    "Đã được thẩm định và kết luận là bộc lộ thiếu sót, không đáp ứng đủ yêu cầu.",
                                    "Đã được phê duyệt ngay lập tức vì các phòng khám đều mong muốn có chúng.",
                                    "Chưa từng được đưa ra xem xét do thiếu dữ liệu ban đầu.",
                                    "Đắt hơn gấp ba lần so với phương án điện mặt trời kết hợp pin lithium.",
                                ],
                                "Đã được thẩm định và kết luận là bộc lộ thiếu sót, không đáp ứng đủ yêu cầu.",
                                "Thành ngữ trang trọng 'be found wanting' = bị đánh giá là còn khiếm khuyết, chưa đạt chuẩn mực cần thiết.",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C1 U6.3] Điều kiện tiên quyết để nhà thầu nhận được 40% giá trị giải ngân còn lại là gì?",
                                [
                                    "Hệ thống phải duy trì không gián đoạn nhiệt độ 2–8°C xuyên suốt đợt nắng nóng đỉnh điểm tháng Tám bất kể lưới điện chính có mất điện hay không.",
                                    "Nhà thầu chỉ cần hoàn tất bàn giao thiết bị lạnh năng lượng mặt trời đến kho tổng của tám mươi phòng khám mà không cần nghiệm thu vận hành.",
                                    "Lưới điện cao thế quốc gia phải hoàn thành việc kéo đường dây truyền tải trực tiếp đến toàn bộ các thung lũng miền núi xa xôi.",
                                    "Giá thị trường của nhiên liệu dầu diesel chạy máy phát dự phòng phải giảm tối thiểu 30% trong suốt mười tám tháng đầu.",
                                ],
                                "Hệ thống phải duy trì không gián đoạn nhiệt độ 2–8°C xuyên suốt đợt nắng nóng đỉnh điểm tháng Tám bất kể lưới điện chính có mất điện hay không.",
                                "Câu cuối nêu rõ: 'the remaining forty percent only after units sustain uninterrupted two-to-eight-degree storage through peak August heatwaves, irrespective of main-grid outages.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C1 U6.3] Đúng hay Sai: Bản đề xuất che giấu việc phương án điện mặt trời có chi phí vốn đầu tư ban đầu cao hơn phương án máy phát diesel.",
                                False,
                                "Sai — tác giả minh bạch thừa nhận trade-off: 'While upfront capital outlays exceed diesel alternatives by thirty percent, zero fuel dependency yields payback within thirty-two months.'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u6-l4-procurement-negotiation-listening",
                        "title": "Bài 6.4: Luyện nghe Đàm phán Hợp đồng C1 — Negotiating Performance-Contingent Clauses",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu phiên đàm phán điều khoản thanh toán và phân bổ rủi ro cấp C1, nhận diện cách hai bên dung hòa dòng tiền nhà thầu với bảo lãnh hiệu năng.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Theo dõi chính xác các con số điều chỉnh tỷ lệ giữ lại (holdback) và điều khoản bất khả kháng (force majeure).",
                                "Học cách nhà đàm phán C1 đổi nhượng bộ có điều kiện: 'We could meet you halfway on X, provided that Y...'.",
                            ],
                            "introduction": "Đàm phán cấp C1 không phải là ép đối tác chịu thiệt tối đa—bởi điều khoản quá khắc nghiệt sẽ khiến nhà thầu tốt rút lui hoặc đội giá dự phòng. Hãy nghe cách Giám đốc Mua sắm (Clara) và Giám đốc Điều hành Nhà thầu (Dev) tìm ra cấu trúc phân bổ rủi ro công bằng.",
                            "listening": _c1_listening(
                                scenario="Phiên đàm phán điều khoản giải ngân cuối cùng cho dự án kho lạnh y tế giữa Giám đốc Mua sắm Clara và Đại diện Nhà thầu Kỹ thuật Dev.",
                                transcript=(
                                    "Dev: Clara, we fully back performance verification, but holding back forty percent of contract value until late August puts severe strain on our component financing—especially in light of ninety-day lithium cell pre-payments.\n"
                                    "Clara: We appreciate the working-capital pressure, Dev. At the same time, pursuant to our public audit mandate, payouts must remain commensurate with verified operational uptime rather than mere hardware delivery. Last year we paid upfront for generators that failed within six weeks.\n"
                                    "Dev: Understood. What if we post an irrevocable bank performance bond in lieu of half that cash holdback? You retain full financial recourse if any unit drifts outside the two-to-eight-degree band, while we unlock twenty percent cash upon certified commissioning.\n"
                                    "Clara: A bank-backed bond in lieu of half the retention is a viable middle ground—contingent on two safeguards. First, telemetry logs must stream directly to our independent engineering auditor in real time. Second, any unit recording a temperature excursion triggers automatic forty-eight-hour module replacement at the vendor's sole expense.\n"
                                    "Dev: Those safeguards are entirely reasonable. If your legal team incorporates that language today, we can mobilize installation crews by Monday."
                                ),
                                transcript_vi=(
                                    "Dev: Clara à, chúng tôi hoàn toàn ủng hộ việc kiểm chứng hiệu năng, nhưng giữ lại tới 40% giá trị hợp đồng cho đến cuối tháng Tám gây áp lực rất nặng lên dòng vốn linh kiện của chúng tôi—nhất là xét việc phải thanh toán trước 90 ngày cho pin lithium.\n"
                                    "Clara: Chúng tôi hiểu áp lực vốn lưu động đó, Dev. Đồng thời, chiếu theo quy định kiểm toán công của chúng tôi, các đợt thanh toán phải tương xứng với thời gian vận hành ổn định đã xác minh chứ không chỉ dừng ở việc giao phần cứng. Năm ngoái chúng tôi đã trả tiền trước cho những máy phát điện bị hỏng chỉ sau sáu tuần.\n"
                                    "Dev: Tôi hiểu. Vậy nếu chúng tôi nộp bảo lãnh thực hiện hợp đồng không hủy ngang của ngân hàng để thay thế cho một nửa khoản tiền giữ lại đó thì sao? Bên bà vẫn giữ toàn bộ quyền truy đòi tài chính nếu bất kỳ thiết bị nào lệch khỏi ngưỡng 2–8 độ, trong khi chúng tôi giải phóng được 20% tiền mặt ngay khi nghiệm thu vận hành.\n"
                                    "Clara: Bảo lãnh ngân hàng thay cho một nửa khoản tiền giữ lại là một hướng dung hòa khả thi—với điều kiện tiên quyết là phải có hai chốt bảo vệ. Thứ nhất, nhật ký đo đạc từ xa phải truyền trực tiếp theo thời gian thực tới đơn vị kiểm toán kỹ thuật độc lập của chúng tôi. Thứ hai, bất kỳ thiết bị nào ghi nhận vượt ngưỡng nhiệt độ sẽ kích hoạt nghĩa vụ thay thế mô-đun tự động trong 48 giờ bằng toàn bộ chi phí của nhà cung cấp.\n"
                                    "Dev: Hai chốt bảo vệ đó hoàn toàn hợp lý. Nếu bộ phận pháp chế của bà đưa điều khoản ấy vào văn bản hôm nay, chúng tôi có thể huy động đội lắp đặt ngay thứ Hai."
                                ),
                                key_expressions=[
                                    "puts severe strain on our working capital / component financing (gây áp lực lớn lên vốn lưu động)",
                                    "post an irrevocable bank performance bond in lieu of... (nộp bảo lãnh thực hiện hợp đồng không hủy ngang của ngân hàng thay thế cho...)",
                                    "retain full financial recourse (giữ toàn bộ quyền truy đòi bồi hoàn tài chính)",
                                    "at the vendor's sole expense (bằng toàn bộ chi phí riêng của nhà cung cấp)",
                                ],
                                listening_strategy="Tập trung vào bước sáng tạo phá thế bế tắc của Dev ('in lieu of half that cash holdback') và 2 điều kiện ràng buộc ('contingent on two safeguards') mà Clara đặt ra để chấp nhận đề xuất.",
                            ),
                            "guided_practice": {
                                "title": "Phân tích cơ chế trao đổi giá trị (Win-Win Trade) trong đàm phán C1",
                                "steps": [
                                    "Dev đã dùng công cụ tài chính nào 'in lieu of' 20% tiền giữ lại để vừa giải tỏa vốn lưu động cho mình vừa giữ nguyên mức bảo vệ rủi ro cho Clara?",
                                    "Ghi lại chính xác 2 điều kiện ('two safeguards') Clara yêu cầu trước khi chốt thỏa thuận.",
                                ],
                                "worked_example": "Bank performance bond replaces 20% cash holdback -> contingent on (1) real-time auditor telemetry & (2) 48-hour replacement at vendor's sole expense.",
                            },
                            "independent_practice": {
                                "title": "Luyện nói đề xuất phương án tháo gỡ bế tắc hợp đồng (75 giây)",
                                "task": "Đóng vai nhà cung cấp phần mềm đàm phán với khách hàng muốn giữ lại 50% phí bản quyền suốt 1 năm: hãy đề xuất cơ chế thay thế dùng 'in light of', 'in lieu of', và 'contingent on'.",
                                "self_check": [
                                    "Giải thích rõ quyền lợi bảo vệ của khách hàng vẫn được giữ nguyên.",
                                    "Phát âm chuẩn /kəˈmen.sɚ.ət/ và /ˈluː/ hoặc /ˈljuː/ trong 'in lieu of'.",
                                ],
                            },
                            "summary": [
                                "Đàm phán C1 vượt qua mặc cả giá đơn thuần bằng cách thiết kế công cụ tương đương ('in lieu of') gắn kèm chốt bảo vệ có điều kiện ('contingent on safeguards').",
                            ],
                            "knowledge_connection": {
                                "previous": "Thấy rõ nối tiếp thực tế giữa Bản đề xuất (Bài 6.3) và bàn đàm phán hợp đồng thực thi.",
                                "next": "Tự viết Bản Đề xuất Điều hành & Thuyết trình Bảo vệ Ngân sách ở Bài 6.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U6.4] Dev đề xuất giải pháp gì để giảm áp lực vốn lưu động mà vẫn bảo vệ quyền lợi tài chính cho phía Clara?",
                                [
                                    "Nộp bảo lãnh thực hiện hợp đồng không hủy ngang của ngân hàng thay thế cho một nửa khoản tiền mặt giữ lại (giải phóng 20% khi nghiệm thu lắp đặt).",
                                    "Yêu cầu chủ đầu tư giải ngân trước 100% giá trị hợp đồng bằng tiền mặt ngay trước khi đặt nhập khẩu lô pin lithium.",
                                    "Đề nghị điều chỉnh tăng tổng giá trị gói thầu thêm 30% để bù đắp hoàn toàn chi phí lãi vay lưu động của nhà thầu.",
                                    "Đề nghị xóa bỏ hoàn toàn điều khoản cam kết duy trì ngưỡng nhiệt độ 2–8°C xuyên suốt đợt nắng nóng đỉnh điểm tháng Tám.",
                                ],
                                "Nộp bảo lãnh thực hiện hợp đồng không hủy ngang của ngân hàng thay thế cho một nửa khoản tiền mặt giữ lại (giải phóng 20% khi nghiệm thu lắp đặt).",
                                "Dev nêu rõ: 'post an irrevocable bank performance bond in lieu of half that cash holdback... while we unlock twenty percent cash upon certified commissioning.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C1 U6.4] Hai chốt bảo vệ (safeguards) nào được Clara đặt làm điều kiện tiên quyết để chấp nhận đề xuất của Dev?",
                                [
                                    "Truyền dữ liệu đo đạc thời gian thực thẳng tới kiểm toán viên kỹ thuật độc lập và thay thế mô-đun trong 48 giờ bằng chi phí của nhà thầu nếu lệch nhiệt độ.",
                                    "Giữ lại tới 80% tổng giá trị hợp đồng trong suốt ba năm bảo hành và cấm sử dụng mọi dòng pin lithium lưu trữ.",
                                    "Yêu cầu ngân hàng phát hành bảo lãnh trực tiếp cử kỹ sư điện lực xuống từng thôn bản để lắp đặt và vận hành thiết bị.",
                                    "Chỉ chấp thuận thanh toán phần còn lại bằng ngoại tệ sau khi mạng lưới điện cao thế quốc gia kéo tới tận các phòng khám.",
                                ],
                                "Truyền dữ liệu đo đạc thời gian thực thẳng tới kiểm toán viên kỹ thuật độc lập và thay thế mô-đun trong 48 giờ bằng chi phí của nhà thầu nếu lệch nhiệt độ.",
                                "Clara đặt điều kiện rõ: (1) 'telemetry logs must stream directly to our independent engineering auditor in real time' và (2) 'automatic forty-eight-hour module replacement at the vendor's sole expense'.",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C1 U6.4] Đúng hay Sai: Clara từ chối đề xuất bảo lãnh ngân hàng của Dev và cuộc đàm phán kết thúc trong bế tắc.",
                                False,
                                "Sai — Clara đánh giá đó là 'a viable middle ground' kèm 2 chốt bảo vệ, và Dev đồng thuận hoàn toàn để huy động đội lắp đặt vào thứ Hai.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u6-l5-executive-proposal-pitch-production",
                        "title": "Bài 6.5: Thực hành Viết & Nói C1 — Soạn Đề xuất Đầu tư Điều hành & Thuyết trình Thuyết phục",
                        "skill_focus": "writing",
                        "objective": "Viết Bản Đề xuất Điều hành (Executive Investment Proposal, 220–260 từ) và trình bày bài Pitch 2 phút định lượng chi phí hiện trạng, phân tích trade-off và gắn điều khoản giải ngân có điều kiện.",
                        "estimated_minutes": 30,
                        "content": {
                            "learning_objectives": [
                                "Soạn thảo bản đề xuất 3 đoạn chuẩn C1: (1) Cost of Status Quo ('In light of... at the expense of...'), (2) Option Appraisal & Trade-off, (3) Phased Recommendation & Contingent Safeguards.",
                                "Thuyết trình bảo vệ đề xuất trong 2 phút với giọng điệu điềm tĩnh, minh bạch về chi phí cơ hội.",
                            ],
                            "introduction": "Bài tổng kết Chương 3 đưa bạn vào đúng vị trí của một trưởng bộ phận hoặc chuyên gia tư vấn cấp cao trình dự án trước Ủy ban Đầu tư: súc tích, không dùng từ đệm thừa, mọi đề xuất ngân sách đều đi kèm cơ chế kiểm soát rủi ro chặt chẽ.",
                            "grammar": [
                                {
                                    "title": "Cấu trúc Điều khoản Ràng buộc Giải ngân Chuẩn C1",
                                    "formula": "In light of [evidence], maintaining the status quo is no longer viable. -> While [Option] entails an upfront trade-off in [X], returns are commensurate with [Y]. -> Disbursement of Stage-Two funds will remain strictly contingent on [audited KPI], irrespective of [external variable].",
                                    "usage": "Tạo niềm tin tức thì cho hội đồng phê duyệt tài chính vì chứng tỏ người đề xuất đã tự khóa rủi ro thực thi.",
                                    "examples": [
                                        "Renewal remains contingent on verified latency staying below 80ms across peak trading sessions.",
                                    ],
                                    "common_mistakes": [
                                        "Dùng lẫn lộn 'in lieu of' (thay thế cho) với 'in light of' (xét theo tình hình/bằng chứng mới).",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Trình bày Pitch 2 phút xin phê duyệt ngân sách nâng cấp trung tâm đào tạo mô phỏng",
                                "scenario": "Bạn trình bày trước Ban Giám hiệu / Hội đồng Quản trị đề xuất đầu tư $180,000 cho phòng thực hành mô phỏng kỹ thuật số, thay vì tiếp tục thuê thiết bị ngoài theo từng đợt ngắn hạn.",
                                "sample_dialogue": [
                                    "Opening (Cost of Inaction): In light of a forty-percent rise in external lab-rental fees over the past two years, our ad-hoc leasing model is no longer financially viable. Last year alone we spent ninety-five thousand dollars on short-term equipment hires, often at the expense of hands-on practice hours for evening cohorts.",
                                    "Trade-off & Solution: We propose spearheading an in-house digital simulation lab budgeted at one hundred and eighty thousand dollars. While upfront capital outlays exceed one year of rentals, eliminating third-party fees yields full payback within twenty-two months and triples student lab access.",
                                    "Safeguards: To protect institutional funds, vendor payment will remain strictly contingent on verified adoption: thirty percent of the fee is held in escrow—or backed by a bank bond in lieu of cash retention—until student pass rates on practical assessments rise by at least fifteen percent.",
                                ],
                                "useful_phrases": [
                                    "In light of [recent cost/risk data], maintaining our ad-hoc model is no longer viable.",
                                    "While upfront outlays entail a near-term trade-off, long-term gains are commensurate with...",
                                    "Vendor disbursements will remain strictly contingent on verified...",
                                ],
                                "pronunciation_focus": "Đọc các con số tài chính và mốc hoàn vốn chậm rãi, rành mạch ('twenty-two months', 'ninety-five thousand dollars'), hạ giọng dứt khoát ở cuối câu điều kiện 'strictly contingent on verified adoption'.",
                            },
                            "writing": {
                                "prompt": "Viết một Bản Đề xuất Đầu tư / Cải cách Điều hành (Executive Proposal, 220–260 từ) kiến nghị nâng cấp một hệ thống, quy trình hoặc chương trình đào tạo trong tổ chức của bạn.",
                                "word_count_target": "220–260 từ",
                                "instructions": "Chia 3 đoạn rõ ràng (Hiện trạng & Chi phí nếu không hành động -> So sánh phương án & Đánh đổi -> Đề xuất phân kỳ & Chốt bảo vệ giải ngân). Bắt buộc dùng ít nhất: (1) 2 cụm giới từ phức Bài 6.2 (in light of, in lieu of, by virtue of, pursuant to, irrespective of), (2) 3 từ/cụm Bài 6.1 (viable, at the expense of, commensurate with, contingent on, spearhead, trade-off), và (3) 1 cầu nối Shell Noun từ Unit 5.",
                                "sample_answer": (
                                    "In light of three critical supplier delays over the past two quarters, relying exclusively on single-region Printed Circuit Board assembly is no longer commercially viable. "
                                    "Emergency air-freight surcharges and late-delivery penalties eroded $640,000 from operating margins this year, directly at the expense of next-generation R&D prototypes. "
                                    "This operational vulnerability exposes eighty percent of our flagship product line to localized port disruptions.\n\n"
                                    "Two extreme responses were reviewed and rejected. Building a wholly owned domestic factory requires capital outlays far beyond resources commensurate with our current order volume. "
                                    "Stockpiling twelve months of finished inventory, meanwhile, locks up working capital and creates severe obsolescence trade-offs whenever firmware specifications evolve.\n\n"
                                    "We therefore propose spearheading a dual-sourcing partnership with a certified secondary assembler in Da Nang, budgeted at $420,000 for tooling and quality integration over nine months. "
                                    "By virtue of its proximity to deepwater container routes and existing ISO-certified cleanrooms, the facility can absorb thirty-five percent of baseline volume within two quarters. "
                                    "Pursuant to corporate governance guidelines, Stage-Two tooling payments will remain strictly contingent on defect rates staying below 0.15% across three consecutive production batches, with a bank performance guarantee posted in lieu of upfront cash advances. Pursuant to the revised governance charter, independent quality inspectors will retain unfettered audit access to tier-two component suppliers prior to each milestone release. Should any variance exceed agreed tolerances, milestone disbursement will pause automatically until documented corrective engineering measures restore full compliance."
                                ),
                                "rubric": [
                                    "Điểm mạnh về Kiến trúc Thuyết phục Điều hành (C1): Định lượng sắc nét chi phí của việc đứng yên ($640k thiệt hại) trước khi đưa ra dự toán ($420k), bác bỏ các thái cực không khả thi và gắn điều khoản giải ngân có điều kiện; cần cải thiện nếu thiếu số liệu so sánh hoặc hứa hẹn một chiều.",
                                    "Điểm mạnh về Cụm Giới từ Phức & Liên kết: Vận dụng chuẩn xác 'In light of', 'By virtue of', 'Pursuant to', 'in lieu of' và Shell Noun ('This operational vulnerability') mà không có cụm đệm rườm rà; cần cải thiện nếu dùng sai giới từ hoặc mắc lỗi mệnh đề sau 'of'.",
                                    "Điểm mạnh về Từ vựng Chiến lược: Dùng tự nhiên 'commercially viable', 'at the expense of', 'commensurate with', 'trade-offs', 'spearheading', 'contingent on'.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra mật độ thông tin & độ chính xác giới từ trong bài mẫu",
                                "steps": [
                                    "Gạch chân cả 4 cụm giới từ phức ('In light of', 'By virtue of', 'Pursuant to', 'in lieu of') và kiểm tra thành phần ngữ pháp đi ngay sau chúng (100% là cụm danh từ!).",
                                    "Tìm câu cầu nối Shell Noun nối câu 2 và câu 3 của đoạn 1 ('This operational vulnerability...').",
                                ],
                                "worked_example": "Zero bloat phrases + dense executive precision ('commensurate with our current order volume', 'contingent on defect rates staying below 0.15%').",
                            },
                            "independent_practice": {
                                "title": "Soạn Executive Proposal 220–260 từ & Thuyết trình 2 phút",
                                "task": "Viết bản đề xuất 220–260 từ cho một sáng kiến thực tế bạn muốn triển khai, tự kiểm định theo 3 tiêu chí rubric rồi trình bày bản Pitch 2 phút.",
                                "self_check": [
                                    "Kiểm tra không có mệnh đề động từ chia thì đứng trực tiếp sau 'in light of / by virtue of / in lieu of'.",
                                    "Có điều khoản nghiệm thu đo lường được đi sau 'contingent on'.",
                                ],
                            },
                            "summary": [
                                "Hoàn thành Chương 3: bạn đã kết hợp thành công kỹ thuật liên kết văn bản Given-to-New, Shell Nouns và ngôn ngữ đề xuất điều hành chuẩn C1.",
                            ],
                            "knowledge_connection": {
                                "previous": "Đúc kết toàn bộ công cụ diễn ngôn học thuật và điều hành của Unit 5 và Unit 6.",
                                "next": "Hoàn thành Unit 6 Assessment & Module 3 Assessment trước khi bước sang Chương 4: Xã hội, Quản trị Thuật toán & Kinh tế Vĩ mô Toàn cầu.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U6.5] Chọn câu hoàn chỉnh chuẩn ngữ pháp và thanh ghi đề xuất điều hành C1:",
                                [
                                    "By virtue of its rail connectivity and skilled workforce, the province offers a viable secondary hub.",
                                    "By virtue of it connects to rail and workers are skilled, the province offers a hub.",
                                    "In lieu of three supplier delays last quarter, we must protect margins at the expenses of R&D.",
                                    "Stage-Two funding is commensurate on defect rates staying below threshold.",
                                ],
                                "By virtue of its rail connectivity and skilled workforce, the province offers a viable secondary hub.",
                                "'By virtue of + Noun phrase' (= nhờ có đặc tính/lợi thế nội tại) hoàn toàn chuẩn xác; câu B sai ngữ pháp sau 'of', câu C nhầm 'in lieu of' và 'expenses', câu D ghép sai 'commensurate on'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C1 U6.5] Điền tính từ đúng đi với giới từ 'on' (phụ thuộc vào điều kiện nghiệm thu): 'Final settlement remains strictly ___ on passing independent load testing.'",
                                ["contingent"],
                                "'strictly contingent on + Noun/V-ing' = phụ thuộc nghiêm ngặt vào điều kiện tiên quyết.",
                                hint="Tính từ 10 chữ cái bắt đầu bằng 'conting...'",
                            ),
                            _order(
                                "[C1 U6.5] Sắp xếp các cụm thành câu quy định hợp đồng chuẩn C1:",
                                ["A bank guarantee", "was posted", "in lieu of", "upfront cash", "retention."],
                                "'post a bank guarantee in lieu of upfront cash retention' = nộp bảo lãnh ngân hàng thay thế cho việc giữ lại tiền mặt ban đầu.",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C1 Unit 6 Assessment] Chọn cụm từ phù hợp nhất hoàn thành câu: '___ updated seismic maps, the ministry revised bridge-reinforcement standards across four coastal provinces.'",
                        ["In light of", "In lieu of", "At the expense of", "Commensurate with"],
                        "In light of",
                        "'In light of + Noun phrase' = xét theo dữ liệu/bằng chứng mới vừa cập nhật ('updated seismic maps').",
                    ),
                    _fill(
                        "[C1 Unit 6 Assessment] Điền giới từ đúng đi kèm 'commensurate': 'Executive compensation packages should remain commensurate ___ audited multi-year performance.'",
                        ["with"],
                        "Cấu trúc cố định: 'commensurate with' = tương xứng với.",
                        hint="Giới từ 4 chữ cái",
                    ),
                    _tf(
                        "[C1 Unit 6 Assessment] Đúng hay Sai: Cụm 'due to the fact that at this point in time' được đánh giá cao hơn 'because currently' trong văn viết học thuật C1 nhờ độ dài trang trọng.",
                        False,
                        "Sai — đó là cụm đệm rườm rà rỗng nghĩa (wordiness/bloat); văn viết C1 ưu tiên sự súc tích và chỉ dùng cụm giới từ phức khi nó mang sắc thái ngữ nghĩa chuyên biệt.",
                    ),
                    _order(
                        "[C1 Unit 6 Assessment] Sắp xếp thành câu cảnh báo đánh đổi chiến lược chuẩn C1:",
                        ["Cost reductions", "must never", "be achieved", "at the expense of", "patient safety."],
                        "'at the expense of' diễn đạt sự đánh đổi gây tổn hại tới một giá trị cốt lõi.",
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[C1 Module 3 Assessment] Trong bài kiểm tra liên kết văn bản C1: 'Seldom ___ such a transparent synthesis of competing clinical and economic priorities.'",
                ["do we encounter", "we encounter", "we have encountered", "did we encountered"],
                "do we encounter",
                "Đảo ngữ phủ định với 'Seldom' ở đầu câu hiện tại đơn: 'Seldom + do + we + encounter'.",
            ),
            _mcq(
                "[C1 Module 3 Assessment] Chọn từ đúng nhất: 'Unchecked fee increases ___ socioeconomic disparities in access to postgraduate legal training.'",
                ["exacerbated", "exaggerated", "reconciled", "spearheaded"],
                "exacerbated",
                "'exacerbate disparities' = làm trầm trọng thêm sự bất bình đẳng kinh tế – xã hội.",
            ),
            _fill(
                "[C1 Module 3 Assessment] Điền danh từ C1 tạo thành cụm 'a false ___' (sự phân đôi đối lập giả tạo): 'Treating privacy and innovation as enemies creates a false ___.'",
                ["dichotomy"],
                "'a false dichotomy' = sự chia tách lưỡng phân giả tạo.",
                hint="Danh từ 9 chữ cái bắt đầu bằng 'dich...'",
            ),
            _tf(
                "[C1 Module 3 Assessment] Đúng hay Sai: Câu 'Pursuant to Article 9, contractors submitted a performance bond in lieu of cash retention.' sử dụng chuẩn xác cả hai cụm giới từ phức C1.",
                True,
                "Đúng — 'Pursuant to' dẫn chiếu điều khoản quy chế và 'in lieu of' chỉ công cụ thay thế ngang giá, cả hai đều theo sau bởi cụm danh từ chuẩn ngữ pháp.",
            ),
        ],
    },
    # =========================================================================
    # MODULE 4: SOCIETY, EMERGING TECHNOLOGY & GLOBAL GOVERNANCE (UNITS 7–8)
    # =========================================================================
    {
        "title": "Chương 4: Xã hội, Quản trị Công nghệ Mới & Chuyển dịch Vĩ mô Toàn cầu",
        "description": "Thảo luận và phân tích các chủ đề trừu tượng bậc C1 về quản trị thuật toán, đạo đức sinh học, niềm tin thể chế, nhân khẩu học và chuỗi cung ứng toàn cầu bằng thức giả định/Putative 'should', cấu trúc Tương lai trong Quá khứ và So sánh tỷ lệ kép.",
        "objectives": [
            "Vận dụng chính xác từ vựng quản trị công nghệ & kinh tế vĩ mô (opacity, accountability, recourse, safeguard, demographic headwind, bifurcate, insulated from).",
            "Sử dụng đúng Mandative Subjunctive & Putative 'should' trong văn bản quy phạm/đạo đức cùng các cấu trúc Future-in-the-Past ('was/were to have V3', 'on the brink of') và Proportional Comparatives.",
            "Tham gia tranh luận chuyên sâu và viết bài phân tích chính sách công nghệ – xã hội đa chiều.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 7: ALGORITHMIC GOVERNANCE, BIOETHICS & INSTITUTIONAL TRUST
            # -----------------------------------------------------------------
            {
                "title": "Unit 7: Algorithmic Governance, Bioethics & Institutional Trust",
                "description": "Từ vựng trách nhiệm giải trình thuật toán – quyền công dân và hệ thống Thức giả định / Putative 'should' trong văn bản quy phạm C1.",
                "lessons": [
                    {
                        "slug": "en-c1-u7-l1-algorithmic-governance-vocab",
                        "title": "Bài 7.1: Từ vựng Quản trị Thuật toán, Quyền Khiếu nại & Niềm tin Thể chế",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 6 từ vựng chính sách công nghệ C1 (opacity, recourse, safeguard, disproportionate, accountability, erosion) khi phân tích tác động xã hội của hệ thống tự động.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Nắm vững sắc thái và collocations của: algorithmic opacity, legal recourse, procedural safeguard, disproportionate impact, institutional accountability, gradual erosion of trust.",
                                "Phân biệt 'recourse' (quyền/kênh cầu viện khiếu nại khi chịu bất công — không đếm được!) với 'resource' (nguồn lực).",
                            ],
                            "introduction": "Khi các mô hình chấm điểm tín dụng, xét duyệt hồ sơ y tế hay tuyển dụng được tự động hóa, cuộc tranh luận C1 không chỉ dừng ở 'AI thông minh hay không', mà đi thẳng vào cấu trúc quyền lực: hệ thống có bị thiếu minh bạch ('opacity') không, và công dân có kênh khiếu nại ('recourse') nào khi thuật toán sai sót?",
                            "vocabulary": [
                                {
                                    "word": "opacity",
                                    "reading": "/oʊˈpæs.ə.ti/",
                                    "pos": "noun (uncountable)",
                                    "meaning": "sự thiếu minh bạch, tính hộp đen khó giải thích (của thuật toán, quy trình tài chính)",
                                    "example": "Algorithmic opacity prevents rejected loan applicants from understanding which variable penalized them.",
                                    "example_vi": "Sự thiếu minh bạch của thuật toán khiến người bị từ chối khoản vay không thể hiểu biến số nào đã gây bất lợi cho họ.",
                                    "collocations": ["algorithmic/regulatory opacity", "shrouded in opacity"],
                                    "context": "Danh từ của tính từ 'opaque' (/oʊˈpeɪk/); đối lập trực tiếp với 'transparency'.",
                                    "common_mistake": "Viết sai danh từ thành 'opaqueness' trong văn cảnh kỹ thuật/chính sách -> ưu tiên 'opacity'.",
                                },
                                {
                                    "word": "recourse",
                                    "reading": "/ˈriː.kɔːrs/",
                                    "pos": "noun (uncountable)",
                                    "meaning": "quyền khiếu nại, phương thức cầu viện pháp lý/hành chính để khắc phục thiệt hại",
                                    "example": "Citizens flagged erroneously by automated fraud filters often have little meaningful recourse.",
                                    "example_vi": "Những công dân bị bộ lọc gian lận tự động gắn cờ nhầm thường hầu như không có kênh khiếu nại khắc phục thực chất nào.",
                                    "collocations": ["have recourse to...", "avenues of legal recourse", "without recourse"],
                                    "context": "Danh từ KHÔNG đếm được ('little recourse', KHÔNG nói 'a recourse'!).",
                                    "common_mistake": "Nhầm chính tả/nghĩa với 'resource' (tài nguyên) hoặc thêm mạo từ 'a recourse'.",
                                    "confusable_with": "resource (/ˈriː.sɔːrs/ — nguồn lực, tài nguyên)",
                                },
                                {
                                    "word": "safeguard",
                                    "reading": "/ˈseɪf.ɡɑːrd/",
                                    "pos": "noun / verb",
                                    "meaning": "biện pháp/chốt bảo vệ chế định (danh từ); bảo vệ trước rủi ro xâm hại (động từ)",
                                    "example": "Mandatory human review serves as a vital procedural safeguard in high-stakes clinical triage.",
                                    "example_vi": "Khâu rà soát bắt buộc của con người đóng vai trò chốt bảo vệ thủ tục thiết yếu trong phân loại cấp cứu lâm sàng rủi ro cao.",
                                    "collocations": ["procedural/constitutional safeguards", "build in safeguards against"],
                                    "context": "Chuẩn mực hơn 'protection' khi nói về cơ chế kiểm soát thể chế hoặc kỹ thuật.",
                                    "common_mistake": "Dùng giới từ 'safeguard for abuse' -> ✓ 'safeguard against abuse' (chống lại sự lạm dụng).",
                                },
                                {
                                    "word": "disproportionate",
                                    "reading": "/ˌdɪs.prəˈpɔːr.ʃən.ət/",
                                    "pos": "adjective",
                                    "meaning": "không tương xứng, quá mức hoặc giáng nặng bất công lên một nhóm cụ thể",
                                    "example": "Biometric errors can inflict a disproportionate burden on elderly patients with worn fingerprints.",
                                    "example_vi": "Sai số sinh trắc học có thể giáng một gánh nặng bất tương xứng lên bệnh nhân cao tuổi có vân tay bị mờ.",
                                    "collocations": ["disproportionate impact/burden on", "disproportionately affect"],
                                    "context": "Trái nghĩa trực tiếp với 'commensurate / proportionate'.",
                                    "common_mistake": "Dùng giới từ 'disproportionate with' khi chỉ nhóm chịu tác động -> ✓ 'disproportionate impact ON [group]'.",
                                },
                                {
                                    "word": "accountability",
                                    "reading": "/əˌkaʊn.təˈbɪl.ə.ti/",
                                    "pos": "noun (uncountable)",
                                    "meaning": "trách nhiệm giải trình và chịu chế tài trước kết quả quyết định",
                                    "example": "Delegating screening to software must never dilute executive accountability for hiring discrimination.",
                                    "example_vi": "Việc giao khâu sàng lọc cho phần mềm không bao giờ được làm loãng trách nhiệm giải trình của ban lãnh đạo đối với hành vi phân biệt đối xử khi tuyển dụng.",
                                    "collocations": ["democratic/institutional accountability", "hold vendors accountable for"],
                                    "context": "Cao hơn 'responsibility' (bổn phận làm việc): 'accountability' là nghĩa vụ giải trình công khai và gánh chịu hệ quả pháp lý.",
                                    "common_mistake": "Dùng đếm được 'many accountabilities' -> ✓ không đếm được: 'clear lines of accountability'.",
                                },
                                {
                                    "word": "erosion",
                                    "reading": "/ɪˈroʊ.ʒən/",
                                    "pos": "noun",
                                    "meaning": "sự xói mòn, suy giảm âm ỉ từng chút một (niềm tin công chúng, quyền riêng tư, chuẩn mực)",
                                    "example": "Unexplained service denials accelerate the gradual erosion of trust in digital public infrastructure.",
                                    "example_vi": "Những lần từ chối dịch vụ không lời giải thích đẩy nhanh sự xói mòn dần niềm tin vào hạ tầng công cộng số.",
                                    "collocations": ["gradual erosion of public trust", "erosion of civil liberties"],
                                    "context": "Ẩn dụ địa chất cực đắt trong văn viết C1 để mô tả sự suy yếu âm thầm qua thời gian (khác với 'collapse' = sụp đổ đột ngột).",
                                    "common_mistake": "Dùng 'erosion in trust' thay vì 'erosion of trust'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân biệt 'recourse' vs. 'resource' và 'accountability' vs. 'responsibility'",
                                "steps": [
                                    "Điền từ đúng: 'Without legal ___ (recourse/resource), wrongfully suspended drivers lose their primary source of income.' -> 'recourse' (không đếm được).",
                                    "Ghép giới từ đúng: 'build procedural safeguards ___ (against/for) abuse' -> 'against'; 'gradual erosion ___ (of/in) institutional trust' -> 'of'.",
                                ],
                                "worked_example": "Algorithmic opacity without human recourse risks a disproportionate impact on vulnerable applicants and an erosion of institutional accountability.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn nhận định đạo đức công nghệ (75–95 từ)",
                                "task": "Viết 3–4 câu nêu nguyên tắc triển khai AI trong bệnh viện hoặc ngân hàng, bắt buộc dùng 'opacity', 'procedural safeguards against', và 'meaningful recourse'.",
                                "self_check": [
                                    "Không đặt mạo từ 'a/an' trước 'recourse', 'opacity', hoặc 'accountability'.",
                                    "Dùng đúng 'disproportionate impact on...'.",
                                ],
                            },
                            "summary": [
                                "6 từ khóa quản trị công nghệ C1: opacity, recourse (không đếm được, khác resource!), safeguard (against), disproportionate (impact on), accountability, erosion (of trust).",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng chủ đề điều hành doanh nghiệp ở Chương 3 sang bình diện quản trị công cộng và đạo đức xã hội.",
                                "next": "Kết hợp với cấu trúc Mandative Subjunctive & Putative 'should' trong ngôn ngữ quy phạm ở Bài 7.2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U7.1] Chọn danh từ đúng (quyền/kênh khiếu nại khắc phục bất công, tránh nhầm với 'nguồn lực'): 'Consumers denied insurance by an automated model must have transparent avenues of ___.'",
                                ["recourse", "resource", "discourse", "erosion"],
                                "recourse",
                                "'avenues of (legal) recourse' = các kênh khiếu nại/cầu viện để yêu cầu xem xét lại quyết định bất công.",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C1 U7.1] Điền danh từ đối lập với 'transparency' (sự thiếu minh bạch / tính hộp đen): 'Regulators warned that algorithmic ___ makes independent bias auditing nearly impossible.'",
                                ["opacity"],
                                "'algorithmic opacity' = tính thiếu minh bạch / hộp đen của thuật toán.",
                                hint="Danh từ của 'opaque' (7 chữ cái)",
                            ),
                            _mcq(
                                "[C1 U7.1] Chọn câu sử dụng giới từ chuẩn xác nhất ở trình độ C1:",
                                [
                                    "Procedural safeguards against automated errors prevent the gradual erosion of public trust.",
                                    "Procedural safeguards for automated errors prevent the gradual erosion in public trust.",
                                    "A recourse against opacity prevents many accountabilities.",
                                    "Biometric faults have a disproportionate impact with rural pensioners.",
                                ],
                                "Procedural safeguards against automated errors prevent the gradual erosion of public trust.",
                                "'safeguards against [risk]' và 'erosion of [trust]' là hai collocations giới từ chuẩn xác bậc C1.",
                                "vocabulary_practice",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u7-l2-putative-should-mandative-policy-grammar",
                        "title": "Bài 7.2: Putative 'Should' Biểu đạt Thái độ & Thức Giả định Quy phạm trong Chính sách C1",
                        "skill_focus": "grammar",
                        "objective": "Phân biệt và sử dụng chuẩn xác Putative 'should' sau tính từ đánh giá cảm xúc/đạo đức ('It is troubling that citizens should lack...') với Mandative Subjunctive ('mandate that vendors disclose / not retain...') ở trình độ C1.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Sử dụng Putative 'should' ('It is ironic / alarming / unthinkable that + S + should + V-bare') để bình luận về một thực tế ĐANG XẢY RA dưới lăng kính phê phán hoặc ngạc nhiên bậc C1.",
                                "Vận dụng Mandative Subjunctive ở cả dạng khẳng định, phủ định ('that data not be sold' — không trợ động từ 'do'!) và bị động trong văn bản quy chế.",
                            ],
                            "introduction": "Nhiều người học ngạc nhiên khi đọc câu báo chí Anh–Mỹ: 'It is deeply ironic that a tool designed to eliminate bias should reproduce historical inequities.' Chữ 'should' ở đây KHÔNG mang nghĩa 'nên làm'! Đó là Putative 'should'—cấu trúc C1 tinh tế dùng để đóng khung một sự thật đã/đang diễn ra như một điều đáng kinh ngạc, trớ trêu hoặc đáng lo ngại.",
                            "grammar": [
                                {
                                    "title": "1. Putative 'Should' (Đánh giá Thái độ/Phê phán trước Một Thực tế hoặc Giả định)",
                                    "formula": "It is + [troubling / ironic / paradoxical / unthinkable / odd / natural] + that + S + should + V-bare (hoặc should have + V3 cho sự việc quá khứ)",
                                    "usage": "Khác với 'should' khuyên bảo: trong câu 'It is alarming that vital clinics should lack backup power', các phòng khám THỰC SỰ ĐANG THIẾU điện dự phòng, và người viết dùng 'should' để bày tỏ thái độ chấn động/phê phán học thuật trước sự việc đó.",
                                    "examples": [
                                        "It is paradoxical that an era of abundant connectivity should coincide with rising civic isolation.",
                                        "That a multi-billion-dollar clearinghouse should have operated without offline backups baffled investigators.",
                                    ],
                                    "common_mistakes": [
                                        "Hiểu lầm câu 'It is odd that she should say that' thành 'Cô ấy nên nói thế' -> Nghĩa đúng: 'Thật kỳ lạ là cô ấy lại nói như vậy!'",
                                    ],
                                },
                                {
                                    "title": "2. Mandative Subjunctive trong Văn bản Quy chế (Khẳng định, Phủ định & Bị động)",
                                    "formula": "[mandate / stipulate / recommend / insist / essential / imperative] + that + S + V-bare  |  Negative: that + S + NOT + V-bare (KHÔNG dùng doesn't/don't!)  |  Passive: that + S + be + V3",
                                    "usage": "Thiết lập nghĩa vụ quy phạm hoặc khuyến nghị chính thức trong luật, hiến chương đạo đức và đề xuất chính sách.",
                                    "examples": [
                                        "The bioethics charter stipulates that every automated diagnosis be reviewed by a licensed clinician.",
                                        "Regulators insisted that raw biometric templates not be retained beyond thirty days.",
                                    ],
                                    "common_mistakes": [
                                        "Dùng trợ động từ 'do/does' trong phủ định giả định: Sai 'insisted that the vendor doesn't retain data' -> ✓ 'insisted that the vendor not retain data' (hoặc 'should not retain').",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân biệt Putative 'should' (bình luận sự thật) vs. Mandative Subjunctive (đặt quy tắc)",
                                "steps": [
                                    "Xác định nghĩa của câu: 'It is troubling that rejected applicants should have no human recourse.' -> Sự thật là họ ĐANG không có kênh khiếu nại, và tác giả phê phán thực tế đó.",
                                    "Viết dạng phủ định Mandative Subjunctive: 'The panel recommended that personal genomes ___ (not / transfer) outside encrypted enclaves.' -> 'not be transferred'.",
                                ],
                                "worked_example": "That automated scoring should penalize non-standard career breaks underscores why statutes mandate that adverse decisions be explainable.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu bình luận và quy phạm đạo đức AI",
                                "task": "Viết 3 câu: (1) dùng 'It is ironic/troubling that ... should ...' (Putative should), (2) dùng 'That ... should have V3 ...' làm mệnh đề danh ngữ đầu câu, (3) dùng Mandative Subjunctive dạng phủ định bị động ('... that X not be V3').",
                                "self_check": [
                                    "Tuyệt đối không viết 'does not be' hay 'don't be' trong mệnh đề Mandative Subjunctive.",
                                    "Đảm bảo câu Putative 'should' đi với tính từ biểu đạt thái độ/đánh giá (ironic, alarming, paradoxical, odd).",
                                ],
                            },
                            "summary": [
                                "Putative 'should' ('It is ironic/alarming that S should V / should have V3') đóng khung thái độ ngạc nhiên hoặc phê phán trước một thực tế, không mang nghĩa khuyên bảo.",
                                "Phủ định của Mandative Subjunctive đặt 'not' trực tiếp trước động từ nguyên mẫu ('that records not be disclosed'), không mượn 'do/does/did'.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp trực tiếp với từ vựng quản trị thuật toán (opacity, recourse, safeguard, accountability) ở Bài 7.1.",
                                "next": "Đọc hiểu bài phân tích chuyên sâu về Công lý Thuật toán & Quyền Giải trình ở Bài 7.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U7.2] Trong câu 'It is deeply paradoxical that a transparency portal should obscure how municipal grants are scored', chữ 'should' đóng vai trò gì?",
                                [
                                    "Putative 'should' biểu đạt sự mỉa mai/phê phán trước một nghịch lý đang thực sự diễn ra.",
                                    "Lời khuyên chính sách mang tính chuẩn mực rằng cổng thông tin công nên che giấu cách chấm điểm tài trợ đô thị.",
                                    "Dự đoán xác suất cao về một thay đổi quy trình chấm điểm ngân sách sẽ tự động diễn ra vào năm tài khóa tới.",
                                    "Cấu trúc đảo ngữ câu điều kiện loại 1 trang trọng thay thế cho liên từ 'if' để nêu giả định về tương lai.",
                                ],
                                "Putative 'should' biểu đạt sự mỉa mai/phê phán trước một nghịch lý đang thực sự diễn ra.",
                                "Sau 'It is deeply paradoxical that...', 'should obscure' là Putative 'should' phản ánh thái độ phê phán trước thực tế cổng minh bạch lại che khuất tiêu chí chấm điểm.",
                                "grammar_practice",
                            ),
                            _mcq(
                                "[C1 U7.2] Chọn câu dùng Mandative Subjunctive ở dạng PHỦ ĐỊNH chuẩn xác nhất cho điều lệ đạo đức:",
                                [
                                    "The ethics board stipulated that patient voiceprints not be shared with third-party advertisers.",
                                    "The ethics board stipulated that patient voiceprints do not be shared with third-party advertisers.",
                                    "The ethics board stipulated that patient voiceprints are not been shared with advertisers.",
                                    "The ethics board stipulated patient voiceprints not to be sharing with advertisers.",
                                ],
                                "The ethics board stipulated that patient voiceprints not be shared with third-party advertisers.",
                                "Phủ định bị động của Mandative Subjunctive: 'that + S + not + be + V3' (không mượn trợ động từ 'do/does').",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C1 U7.2] Điền 2 từ hoàn thành mệnh đề danh ngữ Putative 'should' về một sự cố ĐÃ xảy ra trong quá khứ: 'That an audited clearinghouse ___ ___ overlooked such a glaring vulnerability astonished lawmakers.'",
                                ["should have"],
                                "'That + S + should have + V3' mở đầu câu để bày tỏ sự kinh ngạc trước một sự việc đã xảy ra trong quá khứ.",
                                hint="should + trợ động từ hoàn thành (2 từ)",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u7-l3-algorithmic-due-process-reading",
                        "title": "Bài 7.3: Đọc sâu Quản trị Công nghệ — Automated Triage & The Right to Contestability",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài luận chính sách công nghệ C1 (~275 từ) về quyền phản biện quyết định tự động (contestability), phân biệt 'minh bạch mã nguồn' với 'khả năng khiếu nại thực chất'.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Phân tích vì sao việc công bố mã nguồn phức tạp (source-code disclosure) chưa đủ để mang lại công lý thủ tục cho công dân bình thường.",
                                "Hiểu khái niệm 'counterfactual explanation' (giải thích phản thực tế có thể hành động được) như một chốt bảo vệ thể chế.",
                            ],
                            "introduction": "Khi bị một hệ thống AI từ chối hồ sơ bảo hiểm hay trợ cấp xã hội, liệu việc cơ quan chức năng gửi cho bạn 50.000 dòng mã Python có giúp bạn bảo vệ quyền lợi không? Bài đọc C1 dưới đây phân tích bước chuyển tư duy pháp lý hiện đại: từ 'transparency' (nhìn thấy hộp đen) sang 'contestability' (khả năng chất vấn và lật ngược quyết định sai).",
                            "reading": {
                                "title": "Beyond Transparency: Why Algorithmic Due Process Requires Contestability",
                                "passage": (
                                    "As public agencies increasingly deploy predictive scoring to allocate housing vouchers, disability audits, and clinical triage slots, calls for 'algorithmic transparency' have dominated legislative debates. "
                                    "Yet it is troubling that policymakers should equate publishing technical model weights with safeguarding democratic accountability. "
                                    "To a nurse wrongfully flagged for billing fraud or a pensioner denied mobility support, millions of neural-network parameters remain functionally opaque.\n\n"
                                    "Legal scholars therefore draw a crucial distinction between passive visibility and active contestability. "
                                    "Visibility merely exposes how code was trained; contestability guarantees affected individuals meaningful recourse to challenge errors before harm becomes irreversible. "
                                    "Without reliable avenues of human review, automated false positives inflict a disproportionate burden on households lacking the time or legal literacy to navigate bureaucratic appeals—accelerating the quiet erosion of institutional trust.\n\n"
                                    "Operationalizing contestability requires concrete procedural safeguards rather than abstract ethics pledges. "
                                    "Recent regulatory frameworks stipulate that high-stakes automated decisions be accompanied by plain-language 'counterfactual explanations'—specifying which input data triggered the adverse outcome and what verifiable correction would alter it—and mandate that benefits not be suspended while a timely human appeal is pending."
                                ),
                                "translation": (
                                    "Khi các cơ quan công quyền ngày càng triển khai chấm điểm dự báo để phân bổ phiếu hỗ trợ nhà ở, thanh tra trợ cấp khuyết tật và suất phân loại khám lâm sàng, lời kêu gọi 'minh bạch thuật toán' đã chi phối các cuộc tranh luận lập pháp. "
                                    "Thế nhưng thật đáng lo ngại khi các nhà hoạch định chính sách lại đánh đồng việc công bố trọng số mô hình kỹ thuật với việc bảo vệ trách nhiệm giải trình dân chủ. "
                                    "Đối với một y tá bị gắn cờ nhầm là gian lận thanh toán hay một người hưu trí bị từ chối hỗ trợ đi lại, hàng triệu tham số mạng nơ-ron về mặt thực chất vẫn hoàn toàn mù mờ.\n\n"
                                    "Vì vậy, các học giả pháp lý vạch ra sự phân biệt sống còn giữa khả năng quan sát thụ động và khả năng phản biện chủ động (contestability). "
                                    "Khả năng quan sát chỉ phơi bày cách mã lệnh được huấn luyện; khả năng phản biện bảo đảm cho những cá nhân chịu ảnh hưởng kênh khiếu nại thực chất để chất vấn sai sót trước khi thiệt hại trở nên không thể đảo ngược. "
                                    "Nếu thiếu các kênh rà soát con người đáng tin cậy, các ca dương tính giả tự động sẽ giáng một gánh nặng bất tương xứng lên những hộ gia đình thiếu thời gian hoặc hiểu biết pháp lý để theo đuổi thủ tục kháng cáo hành chính—đẩy nhanh sự xói mòn âm thầm niềm tin vào thể chế.\n\n"
                                    "Hiện thực hóa quyền phản biện đòi hỏi các chốt bảo vệ thủ tục cụ thể thay vì những cam kết đạo đức trừu tượng. "
                                    "Các khung pháp lý gần đây quy định rằng mọi quyết định tự động rủi ro cao phải đi kèm 'lời giải thích phản thực tế' bằng ngôn ngữ dễ hiểu—chỉ rõ dữ liệu đầu vào nào đã kích hoạt kết quả bất lợi và sự đính chính có kiểm chứng nào sẽ làm thay đổi quyết định đó—đồng thời bắt buộc không được đình chỉ quyền lợi trợ cấp trong thời gian đơn kháng cáo hợp lệ lên người phụ trách đang chờ giải quyết."
                                ),
                                "strategy_tips": [
                                    "Nhận diện cả 2 cấu trúc Bài 7.2 trong văn bản: Putative 'should' ở đoạn 1 ('it is troubling that policymakers should equate...') và 2 mệnh đề Mandative Subjunctive ở đoạn 3 ('stipulate that... decisions be accompanied...' và 'mandate that benefits not be suspended...').",
                                    "Nắm vững cặp đối lập khái niệm C1: 'passive visibility' (chỉ phơi bày tham số kỹ thuật) vs. 'active contestability' (cung cấp giải thích ngôn ngữ tự nhiên + quyền kháng cáo có con người rà soát trước khi cắt quyền lợi).",
                                ],
                                "key_vocabulary": [
                                    {"word": "contestability", "meaning": "khả năng phản biện, khiếu nại và yêu cầu xét lại một quyết định"},
                                    {"word": "false positives", "meaning": "kết quả dương tính giả (báo động/kết luận vi phạm nhầm cho người vô tội)"},
                                    {"word": "counterfactual explanation", "meaning": "giải thích phản thực tế (chỉ rõ biến số nào thay đổi sẽ dẫn tới kết quả khác)"},
                                    {"word": "while an appeal is pending", "meaning": "trong thời gian đơn khiếu nại đang chờ được giải quyết"},
                                ],
                            },
                            "guided_practice": {
                                "title": "So sánh 'Source-Code Visibility' và 'Procedural Contestability'",
                                "steps": [
                                    "Vì sao công bố trọng số mạng nơ-ron vẫn 'functionally opaque' đối với người dân bị từ chối quyền lợi?",
                                    "Hai chốt bảo vệ thủ tục cụ thể nào ở đoạn 3 biến quyền phản biện thành hiện thực?",
                                ],
                                "worked_example": "Contestability = (1) plain-language counterfactual explanation + (2) freezing benefit suspension while human appeal is pending.",
                            },
                            "independent_practice": {
                                "title": "Viết điều khoản bảo vệ người học trước hệ thống chấm thi tự động (80–100 từ)",
                                "task": "Vận dụng mô hình đoạn 3 của bài đọc để viết 2–3 câu quy chế đại học về chấm luận/phát hiện đạo văn tự động, dùng 1 câu Putative 'should' và 1 câu Mandative Subjunctive ('mandate that... not be...').",
                                "self_check": [
                                    "Đảm bảo động từ trong mệnh đề 'mandate that...' không chia '-s/-ed' và phủ định dùng 'not be + V3'.",
                                    "Nêu rõ kênh khiếu nại ('meaningful recourse') cho sinh viên.",
                                ],
                            },
                            "summary": [
                                "Quản trị thuật toán bậc C1 phân biệt rạch ròi giữa minh bạch kỹ thuật thụ động và quyền phản biện thủ tục thực chất (contestability, counterfactual explanation, human recourse).",
                            ],
                            "knowledge_connection": {
                                "previous": "Hội tụ trọn vẹn từ vựng Bài 7.1 và ngữ pháp Putative 'should' / Mandative Subjunctive Bài 7.2.",
                                "next": "Luyện nghe phiên điều trần ủy ban đạo đức y sinh về dữ liệu bệnh viện ở Bài 7.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U7.3] Luận điểm trung tâm của tác giả khi phân biệt 'passive visibility' và 'active contestability' là gì?",
                                [
                                    "Công bố tham số kỹ thuật không giúp người dân tự bảo vệ mình; công lý thủ tục đòi hỏi lời giải thích dễ hiểu và kênh kháng cáo lên con người trước khi quyền lợi bị cắt.",
                                    "Các cơ quan quản lý nhà nước nên giữ bí mật tuyệt đối toàn bộ lý do từ chối trợ cấp xã hội nhằm tránh bị tin tặc khai thác lỗ hổng an ninh mạng.",
                                    "Mọi công dân phổ thông đều cần được đào tạo lập trình mạng nơ-ron và đọc trọng số toán học trước khi nộp hồ sơ bảo hiểm hoặc thuê nhà ở.",
                                    "Các sai số dương tính giả từ hệ thống chấm điểm tự động chủ yếu ảnh hưởng tới doanh nghiệp lớn chứ hiếm khi tác động trực tiếp đến hộ gia đình thu nhập thấp.",
                                ],
                                "Công bố tham số kỹ thuật không giúp người dân tự bảo vệ mình; công lý thủ tục đòi hỏi lời giải thích dễ hiểu và kênh kháng cáo lên con người trước khi quyền lợi bị cắt.",
                                "Toàn bài chỉ rõ tham số kỹ thuật vẫn 'functionally opaque' với người dân, nên cần 'plain-language counterfactual explanations' và giữ nguyên quyền lợi trong khi chờ kháng cáo con người.",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C1 U7.3] Theo đoạn 3, một 'counterfactual explanation' hiệu quả phải cung cấp thông tin gì cho người chịu quyết định bất lợi?",
                                [
                                    "Chỉ rõ dữ liệu đầu vào nào đã gây ra kết quả từ chối và sự đính chính có kiểm chứng nào sẽ làm thay đổi quyết định đó.",
                                    "Toàn bộ tệp mã nguồn huấn luyện mô hình và hàng triệu tham số trọng số dưới dạng ngôn ngữ máy thô chưa qua diễn giải.",
                                    "Danh sách công khai tên tuổi và điểm số cá nhân của toàn bộ những người nộp đơn khác trong cùng khu vực địa lý để đối chiếu.",
                                    "Một tuyên ngôn đạo đức trí tuệ nhân tạo mang tính tự nguyện chung chung và không đi kèm bất kỳ cơ chế kháng cáo ràng buộc nào.",
                                ],
                                "Chỉ rõ dữ liệu đầu vào nào đã gây ra kết quả từ chối và sự đính chính có kiểm chứng nào sẽ làm thay đổi quyết định đó.",
                                "Đoạn 3 định nghĩa rõ: 'specifying which input data triggered the adverse outcome and what verifiable correction would alter it'.",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C1 U7.3] Đúng hay Sai: Các khung pháp lý mới được nêu ở cuối bài quy định quyền lợi trợ cấp phải bị cắt ngay lập tức trước khi đơn kháng cáo của người dân được xem xét.",
                                False,
                                "Sai — đoạn 3 viết rõ: 'mandate that benefits not be suspended while a timely human appeal is pending' (bắt buộc KHÔNG được đình chỉ quyền lợi trong khi chờ giải quyết kháng cáo).",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u7-l4-bioethics-oversight-panel-listening",
                        "title": "Bài 7.4: Luyện nghe Điều trần Đạo đức Công nghệ — Hospital Predictive Triage Inquiry",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu phiên điều trần hội đồng đạo đức y sinh C1, nhận diện lỗ hổng biến đại diện (proxy variable bias) trong thuật toán phân bổ chăm sóc y tế và các điều khoản chấn chỉnh bắt buộc.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Hiểu cơ chế 'proxy variable flaw' (dùng chi phí y tế lịch sử làm thước đo mức độ bệnh nặng dẫn tới thiên vị ngầm chống lại bệnh nhân nghèo ít có điều kiện đi khám).",
                                "Nghe bắt chính xác các mệnh đề giả định quy phạm ('insist that historical cost be replaced...', 'essential that clinicians retain override authority').",
                            ],
                            "introduction": "Một trong những phát hiện nổi tiếng nhất của đạo đức AI y tế hiện đại là thuật toán hoàn toàn không chứa biến 'chủng tộc' hay 'thu nhập' vẫn có thể tạo ra kết quả thiên vị nghiêm trọng nếu chọn sai biến đại diện (proxy variable). Hãy nghe phiên điều trần sắc bén dưới đây.",
                            "listening": _c1_listening(
                                scenario="Phiên điều trần Ủy ban Giám sát Y tế về thuật toán xếp hạng ưu tiên chăm sóc bệnh mãn tính tại một mạng lưới bệnh viện vùng.",
                                transcript=(
                                    "Chair (Sen. Morales): Dr. Okafor, the vendor assured this hospital network that socioeconomic status was excluded from the triage algorithm. How, then, did lower-income patients with identical lab severity receive forty percent fewer referrals to specialist nurses?\n"
                                    "Dr. Okafor: It is alarming that such a basic proxy flaw should have escaped pre-deployment review, Senator. While income was omitted, the model trained on historical healthcare spending as a proxy for medical need. Because lower-income patients often postpone clinic visits due to transport costs or unpaid shift work, they accumulated lower past billing—leading the algorithm to infer, erroneously, that they were healthier.\n"
                                    "Chair: So historical spending measured access to care rather than illness severity.\n"
                                    "Dr. Okafor: Precisely. Left uncorrected, that design inflicts a disproportionate burden on underserved wards.\n"
                                    "Chair: Should we scrap predictive triage altogether?\n"
                                    "Dr. Okafor: Not necessarily, provided strict safeguards take effect immediately. Our audit panel recommends that billing history not be used as a clinical label, stipulates that the model retrain directly on physiological biomarkers, and insists that attending physicians retain one-click override authority with transparent recourse for patients."
                                ),
                                transcript_vi=(
                                    "Chủ tọa (Thượng nghị sĩ Morales): Thưa Tiến sĩ Okafor, nhà cung cấp từng cam đoan với mạng lưới bệnh viện rằng tình trạng kinh tế – xã hội đã bị loại khỏi thuật toán phân loại. Vậy bằng cách nào những bệnh nhân thu nhập thấp có chỉ số xét nghiệm nặng tương đương lại nhận được ít hơn 40% lượt giới thiệu tới điều dưỡng chuyên khoa?\n"
                                    "Tiến sĩ Okafor: Thật đáng báo động khi một lỗi biến đại diện cơ bản như vậy lại lọt qua khâu rà soát trước triển khai, thưa Thượng nghị sĩ. Dù biến thu nhập đã bị lược bỏ, mô hình lại được huấn luyện dựa trên chi tiêu y tế trong quá khứ để làm biến đại diện cho mức độ cần chăm sóc y tế. Bởi bệnh nhân thu nhập thấp thường trì hoãn đi khám do chi phí đi lại hoặc làm ca không lương, họ tích lũy hóa đơn quá khứ thấp hơn—khiến thuật toán suy diễn sai lầm rằng họ khỏe mạnh hơn.\n"
                                    "Chủ tọa: Vậy là chi tiêu quá khứ thực chất đo lường khả năng tiếp cận dịch vụ y tế chứ không phải mức độ nặng của bệnh.\n"
                                    "Tiến sĩ Okafor: Chính xác là vậy. Nếu không được hiệu chỉnh, thiết kế đó giáng một gánh nặng bất tương xứng lên các khu vực thiếu dịch vụ.\n"
                                    "Chủ tọa: Chúng ta có nên loại bỏ hoàn toàn hệ thống phân loại dự báo không?\n"
                                    "Tiến sĩ Okafor: Không nhất thiết, miễn là các chốt bảo vệ nghiêm ngặt có hiệu lực ngay lập tức. Hội đồng kiểm toán của chúng tôi khuyến nghị không được dùng lịch sử hóa đơn làm nhãn lâm sàng, quy định mô hình phải huấn luyện lại trực tiếp trên các chỉ dấu sinh học sinh lý, đồng thời kiên quyết yêu cầu bác sĩ điều trị giữ quyền ghi đè một chạm kèm kênh khiếu nại minh bạch cho bệnh nhân."
                                ),
                                key_expressions=[
                                    "It is alarming that such a basic proxy flaw should have escaped review (Putative 'should have V3' phê phán lỗ hổng thẩm định quá khứ)",
                                    "trained on historical spending as a proxy for medical need (dùng chi tiêu quá khứ làm biến đại diện cho nhu cầu y tế)",
                                    "recommends that billing history not be used... / stipulates that the model retrain... (chuỗi Mandative Subjunctive quy phạm)",
                                    "retain one-click override authority (giữ quyền ghi đè/bác bỏ quyết định máy chỉ bằng một thao tác)",
                                ],
                                listening_strategy="Tập trung vào lời giải thích nhân quả 3 mắt xích của Dr. Okafor (Thu nhập thấp -> Trì hoãn đi khám -> Hóa đơn thấp -> Máy tưởng khỏe mạnh hơn) và 3 khuyến nghị chấn chỉnh ở lượt nói cuối.",
                            ),
                            "guided_practice": {
                                "title": "Tái tạo cơ chế 'Proxy Variable Flaw' bằng tiếng Anh C1",
                                "steps": [
                                    "Giải thích câu tóm tắt đắt giá của Chủ tọa: 'Historical spending measured access to care rather than illness severity.'",
                                    "Ghi lại đủ 3 động từ giả định quy phạm Dr. Okafor dùng ở câu kết ('recommends that... not be used', 'stipulates that... retrain', 'insists that... retain').",
                                ],
                                "worked_example": "Omitting sensitive attributes isn't enough if the target proxy (past medical spend) encodes unequal healthcare access.",
                            },
                            "independent_practice": {
                                "title": "Luyện nói điều trần 75 giây đề xuất 3 chốt bảo vệ đạo đức AI",
                                "task": "Đóng vai chuyên gia kiểm toán độc lập trình bày 75 giây về rủi ro dùng 'số năm học trường tư hoặc khoảng trống CV' làm biến lọc hồ sơ tuyển dụng tự động, kết thúc bằng 2 mệnh đề Mandative Subjunctive.",
                                "self_check": [
                                    "Mở đầu bằng 1 câu Putative 'should' ('It is troubling/ironic that... should...').",
                                    "Giữ nguyên mẫu không chia ở các động từ sau 'recommend/stipulate/insist that'.",
                                ],
                            },
                            "summary": [
                                "Phiên điều trần minh họa cách chuyên gia C1 bóc tách thiên kiến ẩn qua biến đại diện (proxy bias) và ban hành khuyến nghị chấn chỉnh bằng chuỗi Mandative Subjunctive.",
                            ],
                            "knowledge_connection": {
                                "previous": "Đưa khái niệm quyền phản biện ở Bài 7.3 vào một ca kiểm toán thuật toán y tế kinh điển.",
                                "next": "Viết Tham luận Chính sách Quản trị AI (Governance Position Paper) hoàn chỉnh ở Bài 7.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U7.4] Vì sao thuật toán bệnh viện vẫn gây thiệt thòi cho bệnh nhân thu nhập thấp dù biến 'thu nhập' đã bị loại bỏ?",
                                [
                                    "Vì mô hình dùng chi tiêu y tế quá khứ làm biến đại diện cho mức độ bệnh, trong khi người thu nhập thấp ít đi khám hơn nên có hóa đơn thấp hơn dù bệnh nặng ngang nhau.",
                                    "Vì đội ngũ kỹ thuật của nhà cung cấp phần mềm đã cố tình nhập sai lệch toàn bộ chỉ số xét nghiệm máu từ các bệnh viện tuyến dưới.",
                                    "Vì các bác sĩ điều trị tại khoa nội đã tự ý hủy bỏ tới 40% lịch tái khám của điều dưỡng chuyên khoa dành cho bệnh nhân mãn tính.",
                                    "Vì các chỉ dấu sinh học sinh lý như huyết áp và đường huyết không có bất kỳ mối tương quan thực nghiệm nào với mức độ nặng của bệnh mãn tính.",
                                ],
                                "Vì mô hình dùng chi tiêu y tế quá khứ làm biến đại diện cho mức độ bệnh, trong khi người thu nhập thấp ít đi khám hơn nên có hóa đơn thấp hơn dù bệnh nặng ngang nhau.",
                                "Dr. Okafor giải thích rõ: mô hình dùng 'historical healthcare spending as a proxy for medical need', khiến người ít điều kiện đi khám bị máy suy diễn sai là khỏe mạnh hơn.",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C1 U7.4] Giải pháp nào KHÔNG nằm trong ba chốt bảo vệ được Tiến sĩ Okafor khuyến nghị ở cuối buổi điều trần?",
                                [
                                    "Cấm hoàn toàn bác sĩ con người can thiệp vào danh sách xếp hạng của thuật toán.",
                                    "Ngừng sử dụng lịch sử hóa đơn thanh toán làm nhãn đánh giá mức độ cần chăm sóc lâm sàng.",
                                    "Huấn luyện lại mô hình trực tiếp dựa trên các chỉ dấu sinh học sinh lý.",
                                    "Đảm bảo bác sĩ điều trị giữ quyền ghi đè một chạm kèm kênh khiếu nại minh bạch cho bệnh nhân.",
                                ],
                                "Cấm hoàn toàn bác sĩ con người can thiệp vào danh sách xếp hạng của thuật toán.",
                                "Ngược lại hoàn toàn: bà kiên quyết yêu cầu bác sĩ giữ quyền ghi đè ('insists that attending physicians retain one-click override authority').",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C1 U7.4] Đúng hay Sai: Tiến sĩ Okafor cho rằng hệ thống phân loại dự báo bắt buộc phải bị xóa bỏ vĩnh viễn không có ngoại lệ.",
                                False,
                                "Sai — khi được hỏi có nên hủy bỏ hoàn toàn không, bà đáp 'Not necessarily, provided strict safeguards take effect immediately.'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u7-l5-governance-position-paper-production",
                        "title": "Bài 7.5: Thực hành Viết & Nói C1 — Tham luận Chính sách Quản trị AI (Governance Position Paper)",
                        "skill_focus": "writing",
                        "objective": "Viết Tham luận Chính sách Quản trị Công nghệ (220–260 từ) và trình bày điều trần 2 phút kết hợp Putative 'should', Mandative Subjunctive (khẳng định & phủ định) và từ vựng trách nhiệm giải trình C1.",
                        "estimated_minutes": 28,
                        "content": {
                            "learning_objectives": [
                                "Viết bản tham luận quy phạm 3 đoạn chuẩn C1: (1) Vạch rõ nghịch lý quản trị hiện tại bằng Putative 'should', (2) Phân tích hệ lụy bất tương xứng và sự xói mòn niềm tin, (3) Thiết lập khung quy chế bắt buộc bằng Mandative Subjunctive.",
                                "Trình bày miệng lập trường chính sách trước ủy ban giám sát rõ ràng, đĩnh đạc.",
                            ],
                            "introduction": "Ở bài tổng kết Unit 7, bạn vận dụng ngôn ngữ lập pháp và đạo đức công nghệ bậc C1 để soạn một văn bản tham luận (Position Paper) có khả năng chuyển hóa những lo ngại trừu tượng thành quy tắc vận hành cụ thể, kiểm chứng được.",
                            "grammar": [
                                {
                                    "title": "Kết hợp Putative 'Should' (Chẩn đoán Bất cập) & Mandative Subjunctive (Đặt Quy phạm)",
                                    "formula": "Diagnosis: It is untenable/troubling that [affected group] should bear [risk] without recourse. -> Prescription: Our framework mandates that [safeguard] be embedded and that [harmful practice] not be permitted.",
                                    "usage": "Tạo sự đối xứng tu từ rất mạnh giữa phần phê phán hiện trạng và phần kiến nghị điều khoản quy chế.",
                                    "examples": [
                                        "It is unacceptable that automated proctoring should flag neurodivergent students without human review; university policy must stipulate that no academic penalty be imposed solely on algorithmic alerts.",
                                    ],
                                    "common_mistakes": [
                                        "Quên giữ nguyên mẫu 'be' ở vế thứ hai sau 'and that...' ('mandates that X be audited and that Y is not sold' -> SAI, phải là 'and that Y not be sold'!).",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Phát biểu điều trần 2 phút về quy chế sử dụng phần mềm giám sát thi trực tuyến (Automated Proctoring)",
                                "scenario": "Hội đồng Đại học đang xem xét dùng phần mềm theo dõi ánh mắt bằng webcam để tự động hủy bài thi gian lận. Hãy phát biểu bảo vệ tính liêm chính học thuật đi đôi với quyền khiếu nại công bằng.",
                                "sample_dialogue": [
                                    "Opening: Thank you, Chair. While safeguarding exam integrity is essential, it is deeply troubling that an unverified eye-tracking score should carry the power to invalidate a student's semester automatically.",
                                    "Impact Analysis: Empirical audits show that webcam anomaly detectors inflict a disproportionate burden on students testing in cramped shared housing or using older cameras, generating false positives shrouded in algorithmic opacity. Without transparent recourse, such errors risk a rapid erosion of trust in university governance.",
                                    "Policy Safeguards: We therefore recommend three binding safeguards. First, university statutes must stipulate that automated flags serve solely as advisory prompts and that no grade penalty be issued without two-faculty video review. Second, it is imperative that biometric recordings not be retained beyond fourteen days or shared with external vendors.",
                                ],
                                "useful_phrases": [
                                    "It is deeply troubling that [automated score] should carry the power to...",
                                    "Such false positives inflict a disproportionate burden on ... shrouded in opacity.",
                                    "Statutes must stipulate that [X] serve solely as ... and that no penalty be issued without...",
                                ],
                                "pronunciation_focus": "Nhấn rõ chữ 'NOT BE' trong cấu trúc giả định phủ định ('that biometric recordings NOT BE retained') để khắc họa rõ ranh giới cấm đoán của quy chế.",
                            },
                            "writing": {
                                "prompt": "Viết một Bản Tham luận Chính sách (Governance Position Paper, 220–260 từ) đề xuất khung quy tắc bảo vệ quyền lợi công dân, người lao động hoặc người học trước một hệ thống chấm điểm/ra quyết định tự động.",
                                "word_count_target": "220–260 từ",
                                "instructions": "Bắt buộc sử dụng chuẩn xác: (1) 1 câu Putative 'should' ('It is ironic/troubling/paradoxical that... should...'), (2) ít nhất 2 mệnh đề Mandative Subjunctive (trong đó có 1 mệnh đề phủ định 'not + V-bare / not be + V3'), và (3) tối thiểu 4 từ vựng Unit 7 (opacity, recourse, safeguard, disproportionate, accountability, erosion).",
                                "sample_answer": (
                                    "Automated tenant-screening platforms now process millions of rental applications in seconds, promising landlords faster risk assessment. "
                                    "Yet it is deeply troubling that opaque scoring models—often aggregating unverified eviction filings and fragmented credit records—should determine whether working families secure stable housing.\n\n"
                                    "Because commercial screening vendors treat weighting formulas as proprietary trade secrets, rejected applicants confront near-total algorithmic opacity. "
                                    "Even dismissed court filings that ended in a tenant's favor frequently depress scores for years. "
                                    "Without accessible avenues of legal recourse, such false positives inflict a disproportionate burden on low-income households and single parents, accelerating the erosion of public trust in fair-housing protections. "
                                    "Delegating vetting to third-party software must never dilute landlord or vendor accountability.\n\n"
                                    "Restoring procedural fairness requires enforceable statutory safeguards rather than voluntary industry pledges. "
                                    "Municipal housing codes should mandate that every adverse screening report disclose the exact records lowering an applicant's score and stipulate that dismissed or sealed court filings not be incorporated into predictive models. "
                                    "Furthermore, regulations must insist that prospective tenants be granted a seven-day window to correct erroneous data before an apartment is reassigned. It is equally vital that municipal housing authorities commission annual disparate-impact audits whose underlying validation benchmarks are published for independent civil-society scrutiny. Without enforceable algorithmic transparency and timely human recourse, automated tenant screening risks codifying historical housing inequities behind an illusion of mathematical neutrality."
                                ),
                                "rubric": [
                                    "Điểm mạnh về Lập luận Quy phạm C1: Chuyển hóa mượt mà từ phân tích bất cập hệ thống sang các điều khoản chế định khả thi, có thời hạn và cơ chế kiểm chứng rõ ràng; cần cải thiện nếu kiến nghị chung chung kiểu 'chúng ta nên cẩn thận hơn'.",
                                    "Điểm mạnh về Ngữ pháp C1 (Putative Should & Subjunctive): Dùng chuẩn xác 'it is deeply troubling that... models should determine...' và 3 mệnh đề giả định ('mandate that... report disclose', 'stipulate that... filings not be incorporated', 'insist that... tenants be granted'); cần cải thiện nếu chia '-s' hoặc dùng 'do not be'.",
                                    "Điểm mạnh về Từ vựng Quản trị: Kết hợp chính xác 'algorithmic opacity', 'avenues of legal recourse', 'disproportionate burden on', 'erosion of public trust', 'accountability', 'statutory safeguards'.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra tính song song của chuỗi Mandative Subjunctive ở đoạn 3",
                                "steps": [
                                    "Tìm cả 3 động từ nguyên mẫu không chia trong đoạn 3 của bài mẫu: 'disclose' (chủ động), 'not be incorporated' (phủ định bị động), và 'be granted' (khẳng định bị động).",
                                    "Đối chiếu câu Putative 'should' ở đoạn 1 và giải thích vì sao nó tạo giọng điệu nghiêm cẩn học thuật tốt hơn câu cảm thán thông thường.",
                                ],
                                "worked_example": "Parallel subjunctives: 'disclose' + 'not be incorporated' + 'be granted' -> rock-solid legislative C1 register.",
                            },
                            "independent_practice": {
                                "title": "Viết Governance Position Paper 220–260 từ",
                                "task": "Chọn một lĩnh vực tự động hóa (chấm tín dụng, lọc CV, giám sát thi cử, hoặc phân loại bảo hiểm), viết bản tham luận 220–260 từ và tự chấm điểm mạnh/điểm cần sửa theo rubric.",
                                "self_check": [
                                    "Có ít nhất 1 mệnh đề giả định phủ định 'that [S] not [V-bare]' không mượn 'do/does'.",
                                    "Dùng 'recourse', 'opacity', 'accountability' ở dạng không đếm được.",
                                ],
                            },
                            "summary": [
                                "Hoàn thành Unit 7: làm chủ diễn ngôn đạo đức công nghệ, trách nhiệm giải trình thể chế và ngữ pháp quy phạm C1.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết tinh trọn vẹn từ vựng, ngữ pháp, đọc và nghe của Unit 7 thành bản tham luận chính sách hoàn chỉnh.",
                                "next": "Làm Unit 7 Assessment rồi bước sang Unit 8: Kinh tế Địa chính trị, Chuyển dịch Nhân khẩu học & Cấu trúc Tương lai trong Quá khứ.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U7.5] Chọn câu kết hợp song song hai mệnh đề Mandative Subjunctive ĐÚNG chuẩn ngữ pháp C1:",
                                [
                                    "The charter mandates that every high-risk model be audited annually and that raw biometric logs not be sold.",
                                    "The charter mandates that every high-risk model is audited annually and that raw biometric logs do not be sold.",
                                    "The charter mandates that every high-risk model be audited annually and that raw biometric logs are not sold.",
                                    "The charter mandates every high-risk model being audited and raw logs not selling.",
                                ],
                                "The charter mandates that every high-risk model be audited annually and that raw biometric logs not be sold.",
                                "Cả hai mệnh đề phụ thuộc sau 'mandates that... and that...' đều phải giữ thức giả định nhất quán: 'be audited' và 'not be sold'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C1 U7.5] Điền giới từ đúng sau 'erosion': 'Opaque automated denials risk accelerating the quiet erosion ___ civic trust.'",
                                ["of"],
                                "Collocation chuẩn: 'the erosion of (public/civic) trust'.",
                                hint="Giới từ 2 chữ cái",
                            ),
                            _order(
                                "[C1 U7.5] Sắp xếp các cụm thành câu mở đầu dùng Putative 'should' chuẩn C1:",
                                ["It is", "untenable", "that rejected applicants", "should lack", "meaningful", "human recourse."],
                                "'It is untenable that S should lack...' bày tỏ lập trường phê phán sắc nét trước sự thiếu hụt kênh khiếu nại.",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C1 Unit 7 Assessment] Chọn phương án đúng ngữ pháp cho quy định bảo mật dữ liệu:",
                        [
                            "Parliamentary rules stipulate that confidential witness transcripts not be disclosed prior to trial.",
                            "Parliamentary rules stipulate that confidential witness transcripts don't be disclosed prior to trial.",
                            "Parliamentary rules stipulate that confidential witness transcripts are not been disclosed prior to trial.",
                            "It is troubling that a confidential transcript not be disclosed yesterday.",
                        ],
                        "Parliamentary rules stipulate that confidential witness transcripts not be disclosed prior to trial.",
                        "Phủ định bị động của Mandative Subjunctive sau 'stipulate that': 'not be disclosed'.",
                    ),
                    _fill(
                        "[C1 Unit 7 Assessment] Điền giới từ đúng sau 'safeguards': 'Constitutional safeguards ___ arbitrary detention apply equally in digital surveillance cases.'",
                        ["against"],
                        "'safeguards against [abuse/harm]' = các chốt bảo vệ chống lại sự xâm hại.",
                        hint="Giới từ 7 chữ cái mang nghĩa 'chống lại'",
                    ),
                    _tf(
                        "[C1 Unit 7 Assessment] Đúng hay Sai: Trong câu 'It is ironic that a time-saving app should generate three hours of extra reporting a week', người viết đang khuyên ứng dụng đó nên tạo thêm ba giờ báo cáo.",
                        False,
                        "Sai — đây là Putative 'should' phản ánh sự trớ trêu trước một thực tế ĐANG XẢY RA (ứng dụng tiết kiệm thời gian nhưng thực tế lại đẻ thêm 3 giờ làm báo cáo).",
                    ),
                    _order(
                        "[C1 Unit 7 Assessment] Sắp xếp thành câu hoàn chỉnh chuẩn từ vựng C1:",
                        ["Automated false positives", "inflict", "a disproportionate burden", "on low-income", "households."],
                        "Collocation chuẩn mực: 'inflict a disproportionate burden on [group]'.",
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 8: GEOECONOMICS, DEMOGRAPHIC SHIFTS & URBAN RESILIENCE
            # -----------------------------------------------------------------
            {
                "title": "Unit 8: Geoeconomics, Demographic Shifts & Urban Resilience",
                "description": "Từ vựng chuyển dịch kinh tế – nhân khẩu học vĩ mô, cấu trúc Tương lai nhìn từ Quá khứ (was/were to have V3, on the brink of) và So sánh tỷ lệ kép nâng cao.",
                "lessons": [
                    {
                        "slug": "en-c1-u8-l1-macro-demographic-vocab",
                        "title": "Bài 8.1: Từ vựng Kinh tế Vĩ mô, Lực cản Nhân khẩu & Phân cực Thị trường",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 6 mục từ phân tích vĩ mô C1 (headwinds, insulated from, bifurcate, protracted, stark, cushion) trong báo cáo xu hướng toàn cầu.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Vận dụng chính xác 6 mục từ phân tích kinh tế – xã hội C1: headwinds, insulated from, bifurcate, protracted, stark, cushion (verb).",
                                "Sử dụng tự nhiên ẩn dụ khí tượng/vật lý trong báo chí kinh tế bậc cao ('macroeconomic headwinds', 'cushion the shock', 'insulated from volatility').",
                            ],
                            "introduction": "Báo cáo của IMF, *Financial Times* hay *The Economist* đặc trưng bởi hệ từ vựng mô tả động lực cấu trúc: lực cản ngược chiều ('headwinds'), cuộc khủng hoảng kéo dài dai dẳng ('protracted'), thị trường tách làm hai nhánh đối lập ('bifurcate') và bộ đệm giảm chấn ('cushion the blow').",
                            "vocabulary": [
                                {
                                    "word": "headwinds",
                                    "reading": "/ˈhed.wɪndz/",
                                    "pos": "noun (usually plural)",
                                    "meaning": "lực cản ngược chiều, những yếu tố vĩ mô bất lợi kìm hãm đà tăng trưởng",
                                    "example": "Export-led economies face stiff demographic and tariff headwinds over the coming decade.",
                                    "example_vi": "Các nền kinh tế dựa vào xuất khẩu đối mặt với những lực cản gay gắt về nhân khẩu học và thuế quan trong thập kỷ tới.",
                                    "collocations": ["stiff/mounting headwinds", "macroeconomic headwinds", "navigate headwinds"],
                                    "context": "Đối lập trực tiếp với 'tailwinds' (gió thuận chiều / động lực hỗ trợ tăng trưởng).",
                                    "common_mistake": "Nhầm 'headwinds' (gió ngược cản lại) với 'tailwinds' (gió xuôi đẩy tới!).",
                                    "confusable_with": "tailwinds (/ˈteɪl.wɪndz/ — lực đẩy thuận lợi)",
                                },
                                {
                                    "word": "insulated (from)",
                                    "reading": "/ˈɪn.sə.leɪ.tɪd/",
                                    "pos": "adjective / past participle",
                                    "meaning": "được che chắn, tách biệt khỏi tác động trực tiếp của biến động bên ngoài",
                                    "example": "No domestic supply chain remains wholly insulated from semiconductor chokepoints.",
                                    "example_vi": "Không một chuỗi cung ứng nội địa nào còn hoàn toàn miễn nhiễm/tách biệt khỏi các điểm nghẽn bán dẫn.",
                                    "collocations": ["wholly/partially insulated from", "insulate households from price shocks"],
                                    "context": "Khác với 'isolated' (bị cô lập tiêu cực, trơ trọi): 'insulated from' mang nghĩa được lớp cách nhiệt bảo vệ khỏi cú sốc!",
                                    "common_mistake": "Nhầm 'insulated from shocks' (được bảo vệ khỏi cú sốc) với 'isolated from allies' (bị cô lập).",
                                    "confusable_with": "isolated (bị cô lập, tách rời trơ trọi)",
                                },
                                {
                                    "word": "bifurcate",
                                    "reading": "/ˈbaɪ.fɚ.keɪt/",
                                    "pos": "verb",
                                    "meaning": "phân nhánh tách đôi thành hai luồng/thị trường có hướng đi trái ngược nhau",
                                    "example": "Automation is causing mid-skill labor markets to bifurcate into high-paid analysts and precarious gig roles.",
                                    "example_vi": "Tự động hóa đang khiến thị trường lao động kỹ năng tầm trung phân cực đôi thành nhóm phân tích lương cao và nhóm việc làm thời vụ bấp bênh.",
                                    "collocations": ["bifurcate into A and B", "a bifurcated market/supply chain"],
                                    "context": "Danh từ là 'bifurcation' (/ˌbaɪ.fɚˈkeɪ.ʃən/) — cực kỳ phổ biến trong phân tích địa kinh tế và lao động C1.",
                                    "common_mistake": "Thêm 'two' thừa thãi kiểu 'bifurcate into two halves' (bản thân tiền tố 'bi-' đã là hai; dùng 'bifurcate into [Group A] and [Group B]').",
                                },
                                {
                                    "word": "protracted",
                                    "reading": "/prəˈtræk.tɪd/",
                                    "pos": "adjective",
                                    "meaning": "kéo dài lê thê, dai dẳng hơn nhiều so với dự kiến (thường nói về tranh chấp, suy thoái, đàm phán)",
                                    "example": "A protracted permitting process delayed offshore wind grid connections by four years.",
                                    "example_vi": "Quy trình cấp phép kéo dài dai dẳng đã làm chậm việc đấu nối điện gió ngoài khơi tới bốn năm.",
                                    "collocations": ["protracted negotiations/dispute", "protracted downturn"],
                                    "context": "Mang sắc thái tiêu cực về sự mệt mỏi, đình trệ (khác với 'sustained growth' = tăng trưởng bền bỉ tích cực!).",
                                    "common_mistake": "Dùng 'protracted prosperity' (nghe kỳ quặc vì 'protracted' đi với khó khăn/xung đột; với điều tốt hãy dùng 'sustained').",
                                },
                                {
                                    "word": "stark",
                                    "reading": "/stɑːrk/",
                                    "pos": "adjective",
                                    "meaning": "rõ nét đến mức phũ phàng, gay gắt, không thể phớt lờ (sự tương phản, lựa chọn, cảnh báo)",
                                    "example": "Census projections confront aging municipalities with a stark fiscal choice.",
                                    "example_vi": "Các dự báo điều tra dân số đặt các đô thị đang già hóa trước một lựa chọn ngân sách gay gắt không thể né tránh.",
                                    "collocations": ["in stark contrast to", "a stark reminder/warning", "stark disparity"],
                                    "context": "Tạo sức nặng hình ảnh mạnh mẽ trong mở đầu và kết luận báo cáo C1.",
                                    "common_mistake": "Dùng sai giới từ 'in stark contrast with' -> tuy chấp nhận được nhưng 'in stark contrast TO' chuẩn mực và tự nhiên hơn nhiều.",
                                },
                                {
                                    "word": "cushion",
                                    "reading": "/ˈkʊʃ.ən/",
                                    "pos": "verb",
                                    "meaning": "làm bước đệm giảm nhẹ chấn động/tác động của một cú sốc kinh tế hoặc xã hội",
                                    "example": "Targeted heating rebates helped cushion vulnerable pensioners against winter tariff spikes.",
                                    "example_vi": "Các khoản hoàn tiền sưởi ấm có mục tiêu đã giúp giảm chấn cho người hưu trí dễ tổn thương trước đợt giá điện tăng vọt mùa đông.",
                                    "collocations": ["cushion the blow/impact/shock", "cushion households against/from"],
                                    "context": "Chuyển loại danh từ ('chiếc gối đệm') thành động từ kinh tế học rất sinh động.",
                                    "common_mistake": "Dùng với mục tiêu xóa bỏ triệt để ('cushion completely forever' -> 'cushion' chỉ làm ÊM/GIẢM SỐC chứ không xóa gốc rễ).",
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân biệt sắc thái cặp từ vĩ mô C1",
                                "steps": [
                                    "Chọn từ đúng sắc thái tích cực/tiêu cực: 'The region enjoyed ten years of ___ (protracted / sustained) productivity gains despite global ___ (headwinds / tailwinds).' -> sustained / headwinds.",
                                    "Phân biệt 'insulated from' vs. 'isolated from': 'Diversified reserves kept the fund ___ from currency turmoil without leaving it ___ from global partners.' -> insulated / isolated.",
                                ],
                                "worked_example": "In stark contrast to export hubs facing protracted tariff headwinds, diversified service cities remained partially insulated from the shock.",
                            },
                            "independent_practice": {
                                "title": "Viết bản tin phân tích xu hướng ngành 80 từ",
                                "task": "Viết 3–4 câu phân tích xu hướng thị trường lao động hoặc bất động sản tại quốc gia bạn, sử dụng 'headwinds', 'bifurcate into', 'in stark contrast to', và 'cushion'.",
                                "self_check": [
                                    "Không dùng 'protracted' cho thành tựu tích cực.",
                                    "Đi đúng giới từ 'insulated from' và 'bifurcate into A and B'.",
                                ],
                            },
                            "summary": [
                                "6 mục từ phân tích vĩ mô C1: headwinds (khác tailwinds), insulated from (khác isolated), bifurcate (into A and B), protracted (kéo dài tiêu cực, khác sustained), stark (in stark contrast to), cushion (the impact/shock).",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng vốn từ phân tích xã hội từ quản trị công nghệ (Unit 7) sang địa kinh tế và nhân khẩu học.",
                                "next": "Ghép nối với cấu trúc Tương lai trong Quá khứ (was/were to have V3) & So sánh tỷ lệ phức ở Bài 8.2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U8.1] Chọn cặp từ đúng sắc thái ngữ nghĩa nhất cho câu báo cáo kinh tế: 'Despite stiff global ___, the cooperative achieved five years of ___ export growth.'",
                                [
                                    "headwinds / sustained",
                                    "tailwinds / protracted",
                                    "headwinds / protracted",
                                    "insulations / spurious",
                                ],
                                "headwinds / sustained",
                                "'Despite stiff global headwinds' (bất chấp lực cản bất lợi toàn cầu) đối lập hợp lý với 'sustained export growth' (tăng trưởng bền bỉ tích cực; 'protracted' chỉ dùng cho điều tiêu cực lê thê).",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C1 U8.1] Điền tính từ đúng đi với 'from' (được che chắn/bảo vệ khỏi cú sốc, tránh nhầm với 'bị cô lập'): 'Long-term fixed-rate contracts kept the utility largely ___ from spot-market gas volatility.'",
                                ["insulated"],
                                "'insulated from volatility' = được che chắn, bảo vệ khỏi biến động giá giao ngay.",
                                hint="Phân từ/tính từ 9 chữ cái bắt đầu bằng 'insul...'",
                            ),
                            _mcq(
                                "[C1 U8.1] Động từ 'bifurcate' trong câu 'Post-pandemic commercial real estate has bifurcated sharply' mô tả hiện tượng gì?",
                                [
                                    "Thị trường tách đôi thành hai phân khúc có quỹ đạo trái ngược nhau (ví dụ: tòa nhà xanh hạng A khan hiếm trong khi văn phòng cũ trống rỗng).",
                                    "Giá thuê mặt bằng văn phòng tăng trưởng đồng đều và ổn định ở mọi hạng tòa nhà từ cũ đến mới trên phạm vi toàn quốc.",
                                    "Cơ quan quản lý nhà nước ban hành lệnh đóng băng toàn bộ giao dịch mua bán và cho thuê bất động sản thương mại trong hai năm.",
                                    "Phần lớn doanh nghiệp lớn đồng loạt quay lại mô hình thuê mặt bằng văn phòng truyền thống giống hệt giai đoạn mười năm trước.",
                                ],
                                "Thị trường tách đôi thành hai phân khúc có quỹ đạo trái ngược nhau (ví dụ: tòa nhà xanh hạng A khan hiếm trong khi văn phòng cũ trống rỗng).",
                                "'bifurcate' = phân nhánh tách đôi thành hai luồng phát triển đối lập nhau.",
                                "vocabulary_practice",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u8-l2-future-in-the-past-proportional-comparatives",
                        "title": "Bài 8.2: Tương lai nhìn từ Quá khứ (was/were to have V3) & So sánh Tỷ lệ Phức C1",
                        "skill_focus": "grammar",
                        "objective": "Phân biệt sắc thái tinh tế giữa 'was/were to V' (sự việc sau đó ĐÃ xảy ra như định mệnh/kế hoạch) với 'was/were to have V3' (kế hoạch quá khứ ĐÃ KHÔNG thành hiện thực) và cấu trúc So sánh đồng biến nâng cao.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt chuẩn xác 'was/were to + V-bare' (planned or destined event in the past) và 'was/were to have + V3' (unfulfilled past plan — dự định nhưng rốt cuộc đã bị hủy!).",
                                "Sử dụng cụm 'be on the brink / verge / point of + V-ing' cho khoảnh khắc cận kề biến cố.",
                                "Xây dựng câu So sánh đồng biến phức ('The more fragmented..., the less insulated...') và bội số chuẩn ('three times as resilient as / half the output of').",
                            ],
                            "introduction": "Trong các bài phân tích lịch sử kinh tế và báo cáo hậu kiểm (post-mortem reports) bậc C1, chỉ khác nhau chữ 'have + V3' sau 'was to' đã làm đảo ngược 100% sự thật lịch sử: 'The rail link was to open in 2021' (kế hoạch đặt ra và thực tế đã mở) khác hẳn 'The rail link was to have opened in 2021' (lẽ ra theo kế hoạch đã mở năm 2021, nhưng thực tế đã lỡ hẹn!).",
                            "grammar": [
                                {
                                    "title": "1. Future-in-the-Past: was/were to V vs. was/were to have V3 & on the brink/verge of",
                                    "formula": "was/were to + V-bare (kế hoạch chính thức trong quá khứ, hoặc điều sau đó thực sự xảy ra)  |  was/were to have + V3 (kế hoạch ĐÃ KHÔNG XẢY RA như dự định!)  |  was/were on the brink/verge of + N/V-ing (sát bờ vực xảy ra)",
                                    "usage": "'on the brink of' thường đi với biến cố kịch tính/nguy hiểm (collapse, recession, breakthrough); 'on the verge of' linh hoạt cho cả tích cực lẫn tiêu cực. 'was/were to have + V3' truyền tải ngay thông tin 'kế hoạch bất thành' chỉ trong 4 chữ không cần giải thích dài dòng.",
                                    "examples": [
                                        "The port expansion was to have commenced in March 2020, before pandemic lockdowns froze maritime credit.",
                                        "Little did planners foresee that a modest regional hub was to become Europe's busiest battery corridor.",
                                        "Two municipal pension funds were on the brink of insolvency when emergency restructuring intervened.",
                                    ],
                                    "common_mistakes": [
                                        "Viết 'was on the brink to collapse' -> ✓ sau 'on the brink/verge/point' BẮT BUỘC dùng giới từ 'OF + Noun / V-ing' ('on the brink of collapsing / collapse')!",
                                    ],
                                },
                                {
                                    "title": "2. Advanced Proportional & Multiplier Comparatives (So sánh Đồng biến & Bội số C1)",
                                    "formula": "The + [comparative adj/adv/noun phrase] + S1 + V1, the + [comparative] + S2 + V2  |  [twice / three times / fourfold] + as + Adj/Adv + as... / [fraction] + the + Noun + of...",
                                    "usage": "Diễn đạt quy luật tương quan hàm số giữa hai biến vĩ mô một cách cô đọng, giàu nhịp điệu đối xứng.",
                                    "examples": [
                                        "The more heavily a municipality relies on single-industry tax receipts, the less insulated its public services remain during cyclical downturns.",
                                        "Households in walkable transit wards spend scarcely half the transport share of car-dependent outer suburbs.",
                                    ],
                                    "common_mistakes": [
                                        "Đảo trợ động từ nhầm trong cấu trúc 'The more..., the more...': Sai 'The more fragmented is the grid, the higher are costs.' -> ✓ Giữ trật tự S + V chuẩn: 'The more fragmented the grid is, the higher costs rise.'",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Giải mã hàm ý 'Thành công' hay 'Bất thành' của was to V vs. was to have V3",
                                "steps": [
                                    "Đọc câu: 'The bilateral climate fund was to have disbursed $500 million by December.' -> Hỏi: Tiền đã giải ngân đủ vào tháng 12 chưa? -> CHƯA (unfulfilled plan!).",
                                    "Sửa lỗi giới từ & trật tự từ: 'On the verge to default, the more they borrowed, the higher grew yields.' -> 'On the verge of defaulting, the more they borrowed, the higher yields grew.'",
                                ],
                                "worked_example": "The summit was to have ratified the shipping treaty in June; instead, protracted disputes left negotiators on the verge of walking out.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu phân tích hậu kiểm dự án & quy luật vĩ mô",
                                "task": "Viết 3 câu: (1) dùng 'was/were to have + V3' kể về một mốc dự án bị lỡ trong quá khứ, (2) dùng 'on the brink/verge of + V-ing', (3) dùng 'The more ..., the less/more ...'.",
                                "self_check": [
                                    "Sau 'brink/verge' luôn là 'of + N/V-ing'.",
                                    "Không đảo động từ thường lên trước chủ ngữ ở vế hai của 'The more..., the more...'.",
                                ],
                            },
                            "summary": [
                                "'was/were to have + V3' báo hiệu ngay một kế hoạch quá khứ đã không thành hiện thực (khác với 'was/were to + V-bare').",
                                "'on the brink/verge of + Noun/V-ing' diễn tả trạng thái sát ngưỡng biến cố; 'The more + S1 + V1, the more/less + S2 + V2' mô hình hóa tương quan đồng biến vĩ mô.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp hoàn hảo với từ vựng phân tích vĩ mô (headwinds, insulated from, protracted) ở Bài 8.1.",
                                "next": "Đọc hiểu bài phân tích chuyên sâu về Già hóa Dân số & Tái cấu trúc Đô thị ở Bài 8.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U8.2] Câu nào dưới đây diễn đạt chính xác rằng 'Tuyến tàu cao tốc theo kế hoạch lẽ ra khánh thành năm 2023 nhưng thực tế ĐÃ BỊ TRÌ HOÃN/KHÔNG MỞ ĐƯỢC'?",
                                [
                                    "The high-speed rail corridor was to have opened in 2023, prior to geological tunneling setbacks.",
                                    "The high-speed rail corridor was to open in 2023 and carried ten million passengers that winter.",
                                    "The high-speed rail corridor was on the brink to open in 2023.",
                                    "The high-speed rail corridor opens in 2023 despite tunneling setbacks.",
                                ],
                                "The high-speed rail corridor was to have opened in 2023, prior to geological tunneling setbacks.",
                                "'was/were to have + V3' ('was to have opened') chuyên dùng để chỉ một kế hoạch chính thức trong quá khứ đã KHÔNG diễn ra như dự định.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C1 U8.2] Điền giới từ đúng sau 'on the brink': 'Several regional water utilities stood on the brink ___ rationing supplies before autumn rains arrived.'",
                                ["of"],
                                "Cụm cố định: 'on the brink / verge / point of + V-ing / Noun'.",
                                hint="Giới từ 2 chữ cái",
                            ),
                            _order(
                                "[C1 U8.2] Sắp xếp các cụm thành câu so sánh tỷ lệ đồng biến chuẩn ngữ pháp C1:",
                                ["The more diversified", "a city's export base", "is,", "the better insulated", "households remain", "from sector shocks."],
                                "Cấu trúc 'The more + Adj + S1 + V1, the better + Adj + S2 + V2' giữ đúng trật tự S + V ở cả hai vế.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u8-l3-demographic-urban-resilience-reading",
                        "title": "Bài 8.3: Đọc sâu Địa kinh tế & Nhân khẩu học — Shrinking Cities & The Longevity Economy",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài phân tích vĩ mô dài bậc C1 (~280 từ) về sự phân cực giữa siêu đô thị và thành phố thu hẹp dân số, nhận diện cách tái thiết hạ tầng thích ứng thay vì cố tăng trưởng quy mô bằng mọi giá.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Giải mã bài phân tích kết hợp số liệu nhân khẩu học, tài khóa đô thị và quy hoạch hạ tầng nén ('smart shrinkage / compact retrofitting').",
                                "Phân tích vì sao mô hình đầu tư dàn trải để thu hút dân cư quay lại thường phản tác dụng tài chính.",
                            ],
                            "introduction": "Suốt hai thế kỷ, quy hoạch đô thị mặc định rằng mọi thành phố đều sẽ lớn mãi lên. Nhưng từ Đông Á tới châu Âu, hàng trăm đô thị công nghiệp cũ đang thu hẹp dân số trong khi thủ phủ dịch vụ vẫn quá tải. Bài đọc C1 dưới đây mổ xẻ bài toán quản trị 'đô thị thu nhỏ thông minh'.",
                            "reading": {
                                "title": "Designing for Contraction: Fiscal Resilience in Aging Secondary Cities",
                                "passage": (
                                    "Across much of East Asia and Europe, national urban networks have begun to bifurcate along a stark demographic fault line. "
                                    "While capital hubs continue to attract young graduates, dozens of mid-sized industrial towns confront protracted population decline alongside rapid aging. "
                                    "Regional revitalization grants that were to have reversed outward migration over the past decade largely failed to alter this trajectory, leaving municipalities with sprawling pipe, road, and school networks funded by a shrinking tax base.\n\n"
                                    "The more dispersed a declining city's physical footprint remains, the higher per-capita maintenance costs climb—pushing several provincial treasuries to the brink of fiscal exhaustion. "
                                    "Attempts to lure residents back by subsidizing peripheral business parks or new suburban subdivisions have proved counterintuitive: new construction merely dilutes occupancy across an even wider perimeter without adding net population.\n\n"
                                    "Forward-looking mayors are therefore abandoning growth-at-all-costs orthodoxy in favor of 'compact adaptation.' "
                                    "In stark contrast to speculative expansion, compact adaptation consolidates clinics, libraries, and barrier-free housing around walkable transit nodes while converting underused outer plots into flood-absorbing green buffers. "
                                    "Though politically contentious at first, right-sizing infrastructure cushions municipal budgets against demographic headwinds and delivers markedly higher quality of life for older residents aging in place."
                                ),
                                "translation": (
                                    "Trên khắp phần lớn Đông Á và châu Âu, mạng lưới đô thị quốc gia đã bắt đầu phân nhánh tách đôi dọc theo một đường đứt gãy nhân khẩu học gay gắt. "
                                    "Trong khi các thủ phủ trung tâm tiếp tục thu hút sinh viên trẻ mới tốt nghiệp, hàng chục thị trấn công nghiệp cỡ vừa phải đối mặt với đà suy giảm dân số dai dẳng song hành cùng tốc độ già hóa nhanh. "
                                    "Các khoản tài trợ hồi sinh vùng vốn theo kế hoạch lẽ ra đã đảo ngược dòng di cư suốt thập kỷ qua nhìn chung đã thất bại trong việc thay đổi quỹ đạo này, bỏ lại cho chính quyền địa phương mạng lưới đường ống, đường sá và trường học trải rộng mênh mông nhưng chỉ được nuôi bằng nền thuế ngày càng thu hẹp.\n\n"
                                    "Dấu chân hạ tầng vật lý của một thành phố đang suy giảm dân số càng phân tán trải rộng bao nhiêu, chi phí bảo trì tính trên đầu người càng leo thang bấy nhiêu—đẩy ngân khố nhiều tỉnh đến sát bờ vực kiệt quệ tài khóa. "
                                    "Những nỗ lực kéo cư dân quay lại bằng cách trợ cấp cho các khu công nghiệp ngoại vi hay khu phân lô vùng ven đã bộc lộ kết quả ngược kỳ vọng: xây mới chỉ làm loãng mật độ sử dụng ra một chu vi rộng hơn nữa mà không tăng thêm dân số ròng.\n\n"
                                    "Vì thế, các thị trưởng có tầm nhìn xa đang từ bỏ giáo điều tăng trưởng bằng mọi giá để chuyển sang 'thích ứng nén gọn' (compact adaptation). "
                                    "Đối lập gay gắt với lối mở rộng đầu cơ, thích ứng nén gọn gom phòng khám, thư viện và nhà ở không rào cản quanh các nút giao thông đi bộ thuận tiện, đồng thời chuyển đổi các lô đất vùng ven ít sử dụng thành vành đai xanh thấm lũ. "
                                    "Dù ban đầu gây nhiều tranh cãi chính trị, việc tinh chỉnh quy mô hạ tầng vừa vặn giúp tạo bước đệm bảo vệ ngân sách đô thị trước lực cản nhân khẩu học và mang lại chất lượng sống cao hơn rõ rệt cho cư dân lớn tuổi sinh sống tại chỗ."
                                ),
                                "strategy_tips": [
                                    "Chú ý sức nén tuyệt vời của cụm 'grants that were to have reversed outward migration' ở đoạn 1: ngay từ động từ 'were to have reversed', người đọc C1 biết trước các khoản tài trợ đó ĐÃ THẤT BẠI trước khi đọc tới chữ 'largely failed'!",
                                    "Theo dõi câu so sánh đồng biến ở đầu đoạn 2: 'The more dispersed... remains, the higher per-capita maintenance costs climb'.",
                                ],
                                "key_vocabulary": [
                                    {"word": "demographic fault line", "meaning": "đường đứt gãy / ranh giới phân cực về nhân khẩu học"},
                                    {"word": "shrinking tax base", "meaning": "nền thu thuế ngày càng thu hẹp do giảm người trong độ tuổi lao động"},
                                    {"word": "growth-at-all-costs orthodoxy", "meaning": "tư duy giáo điều chuộng tăng trưởng quy mô bằng mọi giá"},
                                    {"word": "aging in place", "meaning": "người cao tuổi tiếp tục sống độc lập, an toàn ngay tại cộng đồng quen thuộc"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Phân tích nghịch lý tài khóa của đô thị thu hẹp dân số",
                                "steps": [
                                    "Vì sao việc xây thêm khu đô thị vùng ven ở một thành phố không tăng dân số ròng lại đẩy ngân sách đến 'the brink of fiscal exhaustion'?",
                                    "Hai thành tố cốt lõi của chiến lược 'compact adaptation' ở đoạn 3 là gì?",
                                ],
                                "worked_example": "Fixed network infrastructure divided among fewer taxpayers raises per-capita cost -> compact transit-node consolidation + outer green flood buffers restores fiscal viability.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn phân tích quy hoạch thích ứng (80–100 từ)",
                                "task": "Áp dụng tư duy 'right-sizing' của bài đọc cho hệ thống trường đại học hoặc mạng lưới chi nhánh ngân hàng khi quy mô người dùng thay đổi, dùng 1 câu 'were to have V3' và 1 câu 'The more..., the...'.",
                                "self_check": [
                                    "Dùng đúng 'in stark contrast to'.",
                                    "Kiểm tra trật tự S + V trong câu so sánh đồng biến.",
                                ],
                            },
                            "summary": [
                                "Bài đọc kết hợp trọn vẹn vốn từ vĩ mô (bifurcate, protracted, stark, headwinds, cushion) với ngữ pháp 'were to have V3', 'brink of' và 'The more..., the higher...'.",
                            ],
                            "knowledge_connection": {
                                "previous": "Hiện thực hóa ngữ pháp Bài 8.2 và từ vựng Bài 8.1 trong phân tích chính sách đô thị quốc tế.",
                                "next": "Luyện nghe tọa đàm kinh tế vĩ mô về tái cấu trúc chuỗi cung ứng toàn cầu ở Bài 8.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U8.3] Cụm 'Regional revitalization grants that were to have reversed outward migration' ở đoạn 1 cho người đọc biết điều gì về các khoản tài trợ đó?",
                                [
                                    "Chúng được thiết kế với mục tiêu đảo ngược dòng di cư nhưng trên thực tế đã không đạt được mục tiêu ấy.",
                                    "Chúng sẽ bắt đầu được giải ngân lần đầu tiên vào thập kỷ tới.",
                                    "Chúng đã đảo ngược hoàn toàn tình trạng già hóa dân số ở các thị trấn công nghiệp.",
                                    "Chúng bị tòa án hiến pháp cấm triển khai ngay trước khi thông qua.",
                                ],
                                "Chúng được thiết kế với mục tiêu đảo ngược dòng di cư nhưng trên thực tế đã không đạt được mục tiêu ấy.",
                                "Cấu trúc 'were to have + V3' biểu đạt một mục tiêu/kế hoạch trong quá khứ đã không thành hiện thực.",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C1 U8.3] Theo đoạn 2, vì sao việc trợ cấp xây thêm các khu phân lô hoặc khu công nghiệp vùng ven ở đô thị đang giảm dân lại gây hại cho ngân sách?",
                                [
                                    "Nó làm loãng mật độ sử dụng trên một chu vi hạ tầng rộng hơn mà không tăng thêm dân số ròng, khiến chi phí bảo trì trên đầu người càng leo thang.",
                                    "Nó thu hút một làn sóng quá đông sinh viên trẻ chuyển vào nội đô, khiến hệ thống thư viện và trường học trung tâm bị quá tải.",
                                    "Nó buộc chính quyền phải tháo dỡ và xóa bỏ hoàn toàn mạng lưới đường ống cấp nước hiện có tại khu vực lõi lịch sử.",
                                    "Nó buộc chính quyền trung ương phải lập tức tăng thuế xuất khẩu công nghiệp nặng để bù đắp thâm hụt ngân sách địa phương.",
                                ],
                                "Nó làm loãng mật độ sử dụng trên một chu vi hạ tầng rộng hơn mà không tăng thêm dân số ròng, khiến chi phí bảo trì trên đầu người càng leo thang.",
                                "Đoạn 2 giải thích rõ: 'new construction merely dilutes occupancy across an even wider perimeter without adding net population', làm trầm trọng thêm chi phí bảo trì bình quân đầu người.",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C1 U8.3] Đúng hay Sai: Chiến lược 'compact adaptation' bao gồm việc gom dịch vụ thiết yếu quanh các nút giao thông đi bộ và chuyển đất vùng ven ít dùng thành vành đai xanh thấm lũ.",
                                True,
                                "Đúng — đoạn 3 mô tả chính xác hai trụ cột này của 'compact adaptation'.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u8-l4-supply-chain-geoeconomics-listening",
                        "title": "Bài 8.4: Luyện nghe Diễn đàn Kinh tế Vĩ mô — Supply-Chain Diversification Myths",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu phiên thảo luận kinh tế vĩ mô C1, phân biệt hiện tượng 'đa dạng hóa bề mặt' (connector-country rerouting) với năng lực chống chịu thực chất của chuỗi cung ứng.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Bắt chính xác lập luận về sự khác biệt giữa 'bilateral trade statistics' (thống kê thương mại song phương trực tiếp) và 'upstream component dependencies' (phụ thuộc linh kiện thượng nguồn).",
                                "Nhận diện cấu trúc 'was to have insulated...' và 'The deeper researchers trace Tier-2 suppliers, the...' trong diễn ngôn kinh tế.",
                            ],
                            "introduction": "Nhiều bản tin kinh tế tuyên bố chuỗi cung ứng toàn cầu đã 'tách rời hoàn toàn' chỉ vì tỷ trọng nhập khẩu trực tiếp từ quốc gia A sang quốc gia B giảm xuống. Hãy nghe cách Chuyên gia Kinh tế Trưởng (Dr. Sato) bóc tách tầng dữ liệu linh kiện thượng nguồn sâu sắc hơn nhiều.",
                            "listening": _c1_listening(
                                scenario="Phiên đối thoại tại Diễn đàn Kinh tế Khu vực giữa người điều phối và Tiến sĩ Kenji Sato về thực chất của làn sóng dịch chuyển chuỗi cung ứng ('friend-shoring').",
                                transcript=(
                                    "Moderator: Dr. Sato, customs data show direct electronics imports between rival trade blocs fell twenty-two percent over three years. Surely global manufacturing has largely insulated itself from geopolitical chokepoints?\n"
                                    "Dr. Sato: Headline bilateral customs figures paint a reassuring picture, Elena, yet they obscure what happens one tier upstream. The tariff realignment of 2022 was to have decoupled critical hardware assembly; in practice, global trade has lengthened rather than localized. Final assembly shifted rapidly to connector economies in Southeast Asia and Mexico—whose factories, in turn, imported record volumes of sub-components and processed minerals from the very hubs importers sought to bypass.\n"
                                    "Moderator: So risk moved out of sight rather than out of the system?\n"
                                    "Dr. Sato: Exactly. The deeper our network models trace Tier-Two and Tier-Three chemical and wafer inputs, the less insulated downstream automakers appear. Adding an extra assembly border crossing actually lengthens lead times unless upstream refining diversifies in parallel.\n"
                                    "Moderator: What, then, constitutes genuine supply-chain resilience?\n"
                                    "Dr. Sato: Not autarky—attempting to manufacture every screw domestically would trigger prohibitive cost inflation. Genuine resilience hinges on standardizing interchangeable component specs across at least two geographically independent ecosystems and holding strategic buffer stocks only for single-point bottlenecks."
                                ),
                                transcript_vi=(
                                    "Điều phối viên: Thưa Tiến sĩ Sato, dữ liệu hải quan cho thấy kim ngạch nhập khẩu điện tử trực tiếp giữa các khối thương mại cạnh tranh đã giảm 22% trong ba năm qua. Hẳn là ngành sản xuất toàn cầu phần lớn đã tự che chắn được khỏi các điểm nghẽn địa chính trị rồi chứ?\n"
                                    "Tiến sĩ Sato: Những con số hải quan song phương trên mặt báo vẽ ra một bức tranh rất yên tâm, Elena à, nhưng chúng lại che khuất điều diễn ra ở tầng linh kiện ngay phía trên. Đợt tái định hình thuế quan năm 2022 theo kế hoạch lẽ ra đã tách rời khâu lắp ráp phần cứng trọng yếu; nhưng trên thực tế, thương mại toàn cầu chỉ kéo dài thêm chặng chứ không hề nội địa hóa. Khâu lắp ráp cuối cùng dịch chuyển nhanh sang các nền kinh tế trung chuyển ở Đông Nam Á và Mexico—nơi các nhà máy đến lượt mình lại nhập khẩu khối lượng kỷ lục bán thành phẩm và khoáng sản tinh chế từ chính những trung tâm mà nhà nhập khẩu muốn né tránh.\n"
                                    "Điều phối viên: Vậy là rủi ro chỉ khuất khỏi tầm mắt chứ không hề biến mất khỏi hệ thống?\n"
                                    "Tiến sĩ Sato: Chính xác. Mô hình mạng lưới của chúng tôi càng truy vết sâu xuống các đầu vào hóa chất và tấm bán dẫn tầng hai, tầng ba bao nhiêu, các hãng xe ở hạ nguồn càng tỏ ra ít được che chắn bấy nhiêu. Việc cộng thêm một khâu qua biên giới lắp ráp thực chất còn kéo dài thời gian giao hàng trừ phi khâu tinh luyện thượng nguồn cũng đa dạng hóa song song.\n"
                                    "Điều phối viên: Vậy điều gì mới tạo nên sức chống chịu chuỗi cung ứng thực chất?\n"
                                    "Tiến sĩ Sato: Không phải tự cung tự cấp khép kín (autarky)—cố sản xuất mọi con ốc trong nước sẽ châm ngòi cho lạm phát chi phí đắt đỏ không kham nổi. Sức chống chịu thực chất phụ thuộc vào việc chuẩn hóa thông số linh kiện có thể thay thế lẫn nhau giữa ít nhất hai hệ sinh thái độc lập về địa lý, và chỉ dự trữ tồn kho đệm chiến lược cho những điểm nghẽn đơn điểm không thể thay thế nhanh."
                                ),
                                key_expressions=[
                                    "Headline bilateral figures paint a reassuring picture, yet obscure... (cách mở đầu phản biện số liệu vĩ mô bề mặt)",
                                    "was to have decoupled...; in practice, trade has lengthened rather than localized (tương phản giữa ý định chính sách và thực tế thị trường)",
                                    "The deeper our models trace Tier-Two inputs, the less insulated... appear (so sánh đồng biến bóc tách rủi ro ẩn)",
                                    "autarky vs. interchangeable component specs (phân biệt tự cung tự cấp cực đoan với đa dạng hóa chuẩn hóa thông minh)",
                                ],
                                listening_strategy="Nắm bắt nghịch lý trung tâm: Nhập khẩu trực tiếp giảm 22%, nhưng các nước trung chuyển ('connector economies') lại nhập kỷ lục bán thành phẩm từ nguồn cũ -> chuỗi cung ứng dài ra thay vì độc lập thật sự.",
                            ),
                            "guided_practice": {
                                "title": "Giải thích hiện tượng 'Lengthened Rather Than Localized'",
                                "steps": [
                                    "Vì sao nhìn riêng thống kê hải quan song phương lại dẫn tới ảo giác 'an toàn khỏi điểm nghẽn'?",
                                    "Vì sao Dr. Sato bác bỏ 'autarky' (tự cung tự cấp 100%) và ông đề xuất 2 nguyên tắc thay thế nào?",
                                ],
                                "worked_example": "Direct bilateral imports fell, yet Tier-2/3 upstream inputs still flow through connector hubs -> true resilience = standardized interchangeable specs across 2 independent ecosystems + targeted bottleneck buffers.",
                            },
                            "independent_practice": {
                                "title": "Tóm tắt miệng phân tích chuỗi cung ứng trong 75 giây",
                                "task": "Ghi âm bản tóm tắt 75 giây trả lời câu hỏi của Điều phối viên ('Did risk disappear or just move out of sight?'), dùng 'was to have...', 'The deeper..., the less insulated...', và 'hinges on'.",
                                "self_check": [
                                    "Phát âm rõ 'autarky' (/ˈɔː.tɑːr.ki/ = nền kinh tế tự cung tự cấp khép kín).",
                                    "Giữ đúng trật tự S + V trong vế hai của câu 'The deeper...'.",
                                ],
                            },
                            "summary": [
                                "Phân tích kinh tế C1 xuyên qua thống kê song phương bề mặt để truy vết phụ thuộc thượng nguồn (Tier-2/Tier-3 dependencies) và bác bỏ giải pháp tự cung tự cấp cực đoan.",
                            ],
                            "knowledge_connection": {
                                "previous": "Củng cố sống động các cấu trúc 'was to have V3' và 'The more..., the less...' trong thảo luận địa kinh tế.",
                                "next": "Viết Báo cáo Phân tích Xu hướng Vĩ mô (Macro-Trend Briefing) khép lại Chương 4 ở Bài 8.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U8.4] Theo Tiến sĩ Sato, điều gì thực sự đã xảy ra đằng sau con số giảm 22% kim ngạch nhập khẩu điện tử trực tiếp?",
                                [
                                    "Khâu lắp ráp cuối chuyển sang các nền kinh tế trung chuyển, nhưng chính các nhà máy đó lại nhập kỷ lục linh kiện và khoáng sản thượng nguồn từ trung tâm sản xuất cũ.",
                                    "Các tập đoàn điện tử lớn đã tự chủ hoàn toàn 100% chuỗi cung ứng hóa chất tinh khiết và tấm bán dẫn ngay trong biên giới nội địa.",
                                    "Tổng nhu cầu tiêu thụ thiết bị điện tử cá nhân trên toàn cầu đã sụt giảm đúng 22% liên tiếp trong suốt ba năm vừa qua.",
                                    "Thời gian vận chuyển hàng hóa xuyên biên giới đã rút ngắn được một nửa nhờ loại bỏ hoàn toàn các cảng trung chuyển trung gian.",
                                ],
                                "Khâu lắp ráp cuối chuyển sang các nền kinh tế trung chuyển, nhưng chính các nhà máy đó lại nhập kỷ lục linh kiện và khoáng sản thượng nguồn từ trung tâm sản xuất cũ.",
                                "Dr. Sato giải thích rõ chuỗi thương mại chỉ kéo dài thêm qua 'connector economies' vốn vẫn phụ thuộc vào 'sub-components and processed minerals' từ nguồn cũ.",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C1 U8.4] Vì sao Tiến sĩ Sato bác bỏ chiến lược 'autarky' (tự cung tự cấp hoàn toàn mọi linh kiện trong nước)?",
                                [
                                    "Vì nó sẽ gây ra lạm phát chi phí sản xuất đắt đỏ không thể kham nổi.",
                                    "Vì các quốc gia trung chuyển cấm chia sẻ tiêu chuẩn kỹ thuật.",
                                    "Vì dự trữ tồn kho đệm cho các điểm nghẽn luôn bất hợp pháp.",
                                    "Vì ông cho rằng chuỗi cung ứng không bao giờ gặp rủi ro địa chính trị.",
                                ],
                                "Vì nó sẽ gây ra lạm phát chi phí sản xuất đắt đỏ không thể kham nổi.",
                                "Ông nói rõ: 'attempting to manufacture every screw domestically would trigger prohibitive cost inflation.'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C1 U8.4] Đúng hay Sai: Tiến sĩ Sato đề xuất chuẩn hóa thông số linh kiện có thể thay thế lẫn nhau giữa ít nhất hai hệ sinh thái độc lập về địa lý kết hợp dự trữ đệm có chọn lọc cho điểm nghẽn đơn điểm.",
                                True,
                                "Đúng — đây chính xác là hai trụ cột tạo nên 'genuine resilience' ở câu kết của Tiến sĩ Sato.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u8-l5-macro-resilience-briefing-production",
                        "title": "Bài 8.5: Thực hành Viết & Nói C1 — Báo cáo Xu hướng Vĩ mô & Khả năng Chống chịu (Macro Briefing)",
                        "skill_focus": "speaking",
                        "objective": "Trình bày bản Briefing Chiến lược Vĩ mô 2 phút và viết Báo cáo Phân tích Xu hướng (220–260 từ) vận dụng thành thạo 'was/were to have V3', 'on the brink/verge of', So sánh tỷ lệ đồng biến và từ vựng địa kinh tế C1.",
                        "estimated_minutes": 28,
                        "content": {
                            "learning_objectives": [
                                "Viết bản Macro-Trend Briefing 220–260 từ phân tích sâu một lực cản cấu trúc (nhân khẩu học, khí hậu, chuỗi cung ứng hoặc thị trường lao động), chỉ ra vì sao giải pháp cũ thất bại và định hình chiến lược thích ứng bền vững.",
                                "Trình bày miệng bản briefing trong 2 phút với nhịp điệu so sánh tương phản sắc nét.",
                            ],
                            "introduction": "Bài kết thúc Chương 4 rèn khả năng tổng hợp các lực đẩy vĩ mô trừu tượng thành bản phân tích chiến lược có chiều sâu lịch sử và định hướng hành động rõ ràng—chuẩn bị trực tiếp cho Chương 5 (Tổng hợp Đa nguồn & Capstone C1).",
                            "grammar": [
                                {
                                    "title": "Khung 3 Đoạn 'Macro-Structural Briefing' Chuẩn C1",
                                    "formula": "1. Structural Divergence (bifurcate / stark headwinds + policy that 'was to have V3') -> 2. Proportional Vulnerability ('The more..., the less insulated...' + 'on the brink/verge of') -> 3. Adaptive Strategy (cushion shock without unrealistic autarky/orthodoxy)",
                                    "usage": "Giúp bài phân tích kinh tế – xã hội có tầm vóc chiến lược, vượt hẳn lối bình luận thời sự ngắn hạn.",
                                    "examples": [
                                        "Subsidies that were to have revived single-crop exports instead left rural counties less insulated from rainfall volatility.",
                                    ],
                                    "common_mistakes": [
                                        "Nhầm 'insulated from' với 'isolated from' hoặc dùng 'protracted' cho đà tăng trưởng tích cực.",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Bản Briefing 2 phút về sự phân cực thị trường lao động kỹ sư trẻ trong kỷ nguyên AI",
                                "scenario": "Bạn trình bày trước Hội đồng Cố vấn Đại học về xu hướng tuyển dụng mới: doanh nghiệp giảm tuyển vị trí nhập môn lặp lại nhưng lại cạnh tranh khốc liệt để giành nhân sự có khả năng kiểm định hệ thống.",
                                "sample_dialogue": [
                                    "Opening: Over the past eighteen months, graduate tech hiring has begun to bifurcate along a stark capability boundary. Entry-level coding bootcamps that were to have guaranteed effortless placement now face stiff hiring headwinds as routine boilerplate generation becomes automated.",
                                    "Proportional Risk: Yet demand for engineering judgment has not vanished—it has shifted upstream. The more heavily enterprises rely on generated code, the less insulated their production systems remain from subtle integration and security flaws. Teams lacking architectural fundamentals quickly find themselves on the verge of maintenance paralysis.",
                                    "Strategic Adaptation: In stark contrast to narrowing curricula around syntax drills, our faculty must cushion graduates against automation shocks by prioritizing system debugging, threat modeling, and cross-disciplinary problem specification.",
                                ],
                                "useful_phrases": [
                                    "[Market] has begun to bifurcate along a stark [X] boundary.",
                                    "Programs that were to have guaranteed [X] now face stiff headwinds.",
                                    "The more heavily organizations rely on [A], the less insulated they remain from [B].",
                                ],
                                "pronunciation_focus": "Giữ nhịp đối xứng cân bằng giữa hai vế của câu 'The more heavily..., [rising intonation] | the less insulated... [falling authoritative tone]' để làm bật quy luật nhân quả.",
                            },
                            "writing": {
                                "prompt": "Viết một Bản Báo cáo Phân tích Xu hướng Vĩ mô (Macro-Trend & Resilience Briefing, 220–260 từ) về một chuyển dịch cấu trúc lớn (nhân khẩu học, năng lượng, chuỗi cung ứng hoặc thị trường lao động) và chiến lược thích ứng khả thi.",
                                "word_count_target": "220–260 từ",
                                "instructions": "Bắt buộc lồng ghép tự nhiên: (1) 1 cấu trúc 'was/were to have + V3', (2) 1 câu so sánh đồng biến 'The more/less..., the more/less...', (3) cụm 'on the brink/verge of + N/V-ing', và (4) tối thiểu 4 từ vựng Unit 8 (headwinds, insulated from, bifurcate, protracted, stark, cushion).",
                                "sample_answer": (
                                    "Regional electricity markets across industrializing river basins have begun to bifurcate between weather-resilient grids and drought-exposed networks. "
                                    "Mega-dams built two decades ago were to have guaranteed cheap, uninterrupted baseload power through mid-century; instead, protracted dry spells and erratic monsoon cycles now confront hydropower-dependent provinces with stark seasonal deficits.\n\n"
                                    "The more heavily an industrial corridor relies on a single hydrological basin, the less insulated its manufacturers remain from simultaneous heatwave demand spikes and reservoir drawdowns. "
                                    "Last May, three electronics export zones stood on the brink of rolling blackouts, forcing factories onto high-emission diesel backup at triple the standard tariff. "
                                    "Treating historical rainfall averages as a reliable planning baseline has become untenable.\n\n"
                                    "In stark contrast to doubling down on oversized single-river dams, energy planners are pivoting toward complementary portfolio resilience. "
                                    "Pairing existing reservoirs—re-operated as dispatchable evening batteries—with distributed rooftop solar whose output peaks precisely during sunny drought afternoons helps cushion regional grids against climate headwinds. "
                                    "Accelerating cross-provincial transmission interconnectors further ensures that localized weather anomalies no longer paralyze national manufacturing. Simultaneously, vocational retraining stipends tied directly to grid-modernization and elder-care apprenticeships can cushion displaced industrial workers against protracted income volatility. Far from being mutually exclusive fiscal burdens, demographic adaptation and resilient energy infrastructure reinforce one another, positioning regional economies to weather external macroeconomic headwinds with far greater structural stability and fiscal predictability over the coming decade."
                                ),
                                "rubric": [
                                    "Điểm mạnh về Chiều sâu Phân tích Cấu trúc (C1): Chỉ rõ nguyên nhân làm phá sản giả định hoạch định cũ, mô hình hóa rủi ro hệ thống và đề xuất giải pháp danh mục bổ trợ hợp lý; cần cải thiện nếu chỉ mô tả hiện tượng mà thiếu cơ chế thích ứng.",
                                    "Điểm mạnh về Ngữ pháp Thời gian & Tỷ lệ C1: Vận dụng chính xác 'were to have guaranteed', 'The more heavily... relies..., the less insulated... remain', và 'stood on the brink of rolling blackouts'; cần cải thiện nếu sai giới từ sau 'brink' hoặc đảo ngữ sai ở câu so sánh kép.",
                                    "Điểm mạnh về Từ vựng Vĩ mô: Kết hợp chuẩn xác 'bifurcate', 'protracted', 'stark', 'less insulated from', 'In stark contrast to', 'cushion ... against climate headwinds'.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Đối chiếu sự ăn khớp giữa từ vựng khí tượng/kinh tế và ngữ pháp trong bài mẫu",
                                "steps": [
                                    "Xác định câu 'were to have guaranteed' ở đoạn 1 và kiểm chứng nó tiết kiệm được bao nhiêu chữ giải thích dài dòng.",
                                    "Phân tích cách đoạn 3 ghép cặp điện mặt trời đỉnh trưa nắng hạn với hồ thủy điện tích năng buổi tối để 'cushion regional grids against climate headwinds'.",
                                ],
                                "worked_example": "Solar peaks during sunny droughts when hydro falters -> portfolio complementarity cushions macro headwinds.",
                            },
                            "independent_practice": {
                                "title": "Viết Macro-Trend Briefing 220–260 từ & Thuyết trình 2 phút",
                                "task": "Chọn một xu hướng cấu trúc trong ngành của bạn, viết bản Briefing 220–260 từ hội tụ đủ 3 cấu trúc ngữ pháp và 4 từ vựng mục tiêu, tự đánh giá theo rubric rồi trình bày miệng trong 2 phút.",
                                "self_check": [
                                    "Kiểm tra đúng 'on the brink/verge OF + N/V-ing'.",
                                    "Kiểm tra đúng 'in stark contrast TO' và 'insulated FROM'.",
                                ],
                            },
                            "summary": [
                                "Hoàn thành Chương 4: làm chủ ngôn ngữ quản trị công nghệ, pháp chế quy phạm và phân tích chuyển dịch vĩ mô toàn cầu bậc C1.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp trọn vẹn kiến thức Unit 7 và Unit 8 thành năng lực phân tích chính sách và kinh tế vĩ mô.",
                                "next": "Làm Unit 8 Assessment & Module 4 Assessment trước khi bước vào Chương 5: Tổng hợp Đa nguồn, Xử lý Q&A Hóc búa & Capstone CEFR C1.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U8.5] Chọn câu hoàn chỉnh đúng cả ngữ pháp 'Future-in-the-Past' lẫn từ vựng vĩ mô C1:",
                                [
                                    "The free-trade protocol was to have cushioned small exporters against tariff headwinds, before protracted ratification disputes stalled it.",
                                    "The regional free-trade protocol was on the brink to cushion small industrial exporters against unexpected tariff tailwinds.",
                                    "The more protracted were the ratification disputes across parliaments, the more isolated from tariff shocks became small exporters.",
                                    "In stark contrast with sustained export stagnation, the regional commercial market immediately bifurcated into one uniform trend.",
                                ],
                                "The free-trade protocol was to have cushioned small exporters against tariff headwinds, before protracted ratification disputes stalled it.",
                                "'was to have cushioned' diễn tả đúng mục tiêu dự kiến đã bị đình trệ bởi 'protracted ratification disputes', kết hợp chuẩn 'cushion ... against tariff headwinds'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C1 U8.5] Điền giới từ chuẩn trong cụm tương phản mạnh 'in stark contrast ___': 'In stark contrast ___ speculative suburban sprawl, compact transit retrofits lowered per-capita costs.'",
                                ["to"],
                                "Collocation chuẩn mực: 'in stark contrast to + Noun phrase'.",
                                hint="Giới từ 2 chữ cái",
                            ),
                            _order(
                                "[C1 U8.5] Sắp xếp các cụm thành câu mô tả trạng thái sát ngưỡng khủng hoảng:",
                                ["Protracted drought", "pushed", "regional reservoirs", "to the brink of", "emergency rationing."],
                                "'push [X] to the brink of + Noun/V-ing' diễn tả chính xác áp lực đẩy hệ thống sát ngưỡng khẩn cấp.",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C1 Unit 8 Assessment] Chọn câu diễn đạt đúng một kế hoạch quá khứ ĐÃ KHÔNG diễn ra trên thực tế:",
                        [
                            "The cross-border cable was to have entered service last autumn, until seabed survey anomalies forced a reroute.",
                            "The cross-border cable was to enter service last autumn and now supplies fifteen percent of peak load.",
                            "The cross-border cable is to have entered service next autumn.",
                            "The cross-border cable stood on the verge to enter service last autumn.",
                        ],
                        "The cross-border cable was to have entered service last autumn, until seabed survey anomalies forced a reroute.",
                        "'was to have entered' chỉ định rõ kế hoạch mùa thu năm ngoái đã bị lỡ hẹn do phát hiện dị thường khảo sát đáy biển.",
                    ),
                    _fill(
                        "[C1 Unit 8 Assessment] Điền động từ (7 chữ cái) mang nghĩa 'tạo bước đệm giảm nhẹ cú sốc': 'Targeted lifeline tariffs helped ___ low-income households against winter heating spikes.'",
                        ["cushion"],
                        "'cushion [group] against [shocks/spikes]' = tạo bước đệm giảm chấn trước cú sốc giá.",
                        hint="Động từ 7 chữ cái bắt đầu bằng 'cush...'",
                    ),
                    _tf(
                        "[C1 Unit 8 Assessment] Đúng hay Sai: Tính từ 'protracted' thường được dùng để ca ngợi đà thịnh vượng kinh tế tích cực và bền vững ('protracted prosperity').",
                        False,
                        "Sai — 'protracted' mang sắc thái tiêu cực chỉ sự kéo dài lê thê, mỏi mòn (như 'protracted dispute / downturn'); với đà phát triển tích cực người ta dùng 'sustained'.",
                    ),
                    _order(
                        "[C1 Unit 8 Assessment] Sắp xếp thành câu so sánh đồng biến chuẩn C1:",
                        ["The deeper", "analysts trace", "upstream inputs,", "the less insulated", "supply chains", "appear."],
                        "Cấu trúc 'The deeper + S1 + V1, the less + Adj + S2 + V2' hoàn toàn chuẩn xác.",
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[C1 Module 4 Assessment] Chọn phương án đúng chuẩn Mandative Subjunctive phủ định bị động:",
                [
                    "Bioethics guidelines mandate that anonymized patient tissue samples not be commercialized without explicit consent.",
                    "Bioethics guidelines mandate that anonymized patient tissue samples do not be commercialized without consent.",
                    "Bioethics guidelines mandate that anonymized patient tissue samples are not commercialize without consent.",
                    "It is imperative that patient samples should not commercializing.",
                ],
                "Bioethics guidelines mandate that anonymized patient tissue samples not be commercialized without explicit consent.",
                "Sau 'mandate that', phủ định bị động của thức giả định dùng 'not be + V3' ('not be commercialized').",
            ),
            _mcq(
                "[C1 Module 4 Assessment] Chọn từ đúng nhất: 'Without independent human review, automated fraud filters leave wrongfully suspended small merchants with almost no legal ___.'",
                ["recourse", "resource", "opacity", "autarky"],
                "recourse",
                "'legal recourse' (không đếm được) = quyền/kênh khiếu nại pháp lý để yêu cầu khắc phục sai sót.",
            ),
            _fill(
                "[C1 Module 4 Assessment] Điền từ chỉ lực cản vĩ mô ngược chiều (số nhiều): 'Export manufacturers navigated stiff demographic and currency ___ throughout the fiscal year.'",
                ["headwinds"],
                "'stiff macroeconomic/currency headwinds' = những lực cản bất lợi gay gắt.",
                hint="Danh từ ghép số nhiều: head + winds",
            ),
            _tf(
                "[C1 Module 4 Assessment] Đúng hay Sai: Câu 'The merger was to have closed in April, before antitrust regulators intervened.' cho biết thương vụ sáp nhập đã hoàn tất thành công vào tháng Tư.",
                False,
                "Sai — cấu trúc 'was to have closed' cho biết thương vụ LẼ RA hoàn tất vào tháng Tư theo kế hoạch nhưng thực tế ĐÃ KHÔNG diễn ra vì cơ quan chống độc quyền can thiệp.",
            ),
        ],
    },
]
