"""English C1 Master Curriculum — Part 3 (Module 5, Units 9–10, 10 full lessons + Final Assessment).

CEFR-oriented C1 Advanced — Module 5:
- Module 5: Advanced Synthesis Writing & High-Stakes Presentation (C1 Capstone)
  - Unit 9: Multi-Source Critical Synthesis & Analytical Report Writing
  - Unit 10: Abstract Topic Presentation, Hostile Q&A & CEFR C1 Capstone
- `EN_C1_FINAL_ASSESSMENT`: 12 rigorous capstone items spanning all 10 C1 Units & 4 skills.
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

EN_C1_MODULE_5: list[dict] = [
    # =========================================================================
    # MODULE 5: ADVANCED SYNTHESIS WRITING & HIGH-STAKES PRESENTATION (UNITS 9–10)
    # =========================================================================
    {
        "title": "Chương 5: Tổng hợp Đa nguồn, Thuyết trình Trừu tượng & Tổng kết CEFR C1",
        "description": "Đỉnh cao năng lực tự chủ học thuật và chuyên môn bậc C1: tổng hợp chéo nhiều nguồn nghiên cứu xung đột bằng động từ dẫn nguồn giàu sắc thái, tháo gỡ câu hỏi gài bẫy (loaded questions) trong phiên chất vấn và hoàn thành Đề án Phân tích – Thuyết trình Capstone C1.",
        "objectives": [
            "Sử dụng chính xác hệ thống động từ dẫn nguồn biểu đạt thái độ (posit, contend, cast doubt on, concur, converge on) để tổng hợp đa nguồn thay vì tóm tắt nối đuôi.",
            "Nhận diện và tháo gỡ tiền đề sai trong các câu hỏi chất vấn gài bẫy ('Before accepting the premise that...') cùng từ vựng thuyết trình chuyên sâu (germane to, take issue with, muddy the waters).",
            "Hoàn thành Báo cáo/Đề án Phân tích Capstone C1 (280–320 từ) kết hợp bài thuyết trình bảo vệ 3 phút và đạt >= 70% kỳ kiểm tra Tổng kết C1.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 9: MULTI-SOURCE CRITICAL SYNTHESIS & ANALYTICAL REPORT WRITING
            # -----------------------------------------------------------------
            {
                "title": "Unit 9: Multi-Source Critical Synthesis & Analytical Report Writing",
                "description": "Động từ dẫn nguồn đánh giá (Evaluative Reporting Verbs), cú pháp đan chéo nguồn tài liệu và viết báo cáo tổng hợp nghiên cứu C1.",
                "lessons": [
                    {
                        "slug": "en-c1-u9-l1-reporting-stance-verbs-vocab",
                        "title": "Bài 9.1: Động từ Dẫn nguồn & Định vị Học thuật (posit, contend, cast doubt on, converge)",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 6 động từ/cụm động từ dẫn nguồn bậc C1 (posit, contend, cast doubt on, concur, call into question, converge on) để thể hiện khoảng cách phê phán của người viết đối với nguồn trích dẫn.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt sắc thái thái độ của người viết khi chọn động từ dẫn nguồn: trung tính giả thuyết ('posit'), lập trường tranh biện ('contend'), đồng thuận có điều kiện ('concur'), hay chất vấn độ tin cậy ('cast doubt on / call into question').",
                                "Thoát khỏi lối viết B1–B2 lặp đi lặp lại 'Author A says / states / thinks'.",
                            ],
                            "introduction": "Trong văn viết học thuật và báo cáo phân tích C1, động từ bạn dùng để trích dẫn một tác giả đã ngầm thông báo cho người đọc biết bạn đánh giá nguồn đó mạnh hay yếu: 'Smith demonstrates...' (bạn công nhận bằng chứng vững) khác hẳn 'Smith contends...' (đây mới là lập trường tranh luận của Smith) hay 'Lee posits...' (đặt ra một giả thuyết lý thuyết).",
                            "vocabulary": [
                                {
                                    "word": "posit",
                                    "reading": "/ˈpɑː.zɪt/",
                                    "pos": "verb",
                                    "meaning": "đặt ra một giả thuyết, tiền đề lý thuyết để làm cơ sở thảo luận/kiểm nghiệm",
                                    "example": "Classical urban models posit that commuting distances shrink when telework expands.",
                                    "example_vi": "Các mô hình đô thị cổ điển đặt giả thuyết rằng quãng đường đi làm sẽ thu ngắn khi làm việc từ xa mở rộng.",
                                    "collocations": ["posit a hypothesis/mechanism", "posit that + clause"],
                                    "context": "Mang sắc thái trung tính, khách quan — rất hay dùng để nêu mô hình lý thuyết trước khi đem đối chiếu với số liệu thực tế.",
                                    "common_mistake": "Thêm giới từ 'posit about that' -> ngoại động từ trực tiếp: 'posit a model' hoặc 'posit that...'.",
                                },
                                {
                                    "word": "contend",
                                    "reading": "/kənˈtend/",
                                    "pos": "verb",
                                    "meaning": "lập luận quả quyết (một quan điểm đang có tranh cãi)",
                                    "example": "Labor economists contend that non-compete clauses suppress regional wage mobility.",
                                    "example_vi": "Các nhà kinh tế học lao động lập luận rằng các điều khoản cấm cạnh tranh kìm hãm sự dịch chuyển tiền lương trong vùng.",
                                    "collocations": ["contend that + clause", "critics contend"],
                                    "context": "Lưu ý: 'contend that...' = lập luận rằng; còn phrasal verb 'contend WITH + Noun' lại mang nghĩa 'vật lộn, đối phó với khó khăn'!",
                                    "common_mistake": "Nhầm 'contend that...' (lập luận) với 'contend with...' (đối mặt xử lý thách thức).",
                                },
                                {
                                    "word": "cast doubt on",
                                    "reading": "/kæst daʊt ɑːn/",
                                    "pos": "idiomatic verb phrase",
                                    "meaning": "làm dấy lên nghi ngờ có cơ sở đối với (độ chính xác của một kết luận/giả định trước đó)",
                                    "example": "Newly digitized ice-core records cast serious doubt on earlier timeline estimates.",
                                    "example_vi": "Hồ sơ lõi băng vừa được số hóa làm dấy lên nghi ngờ nghiêm túc đối với các ước tính niên đại trước đây.",
                                    "collocations": ["cast serious/fresh doubt on"],
                                    "context": "Nhẹ nhàng và chuẩn mực học thuật hơn 'destroy' khi nguồn mới làm lung lay nguồn cũ mà chưa bác bỏ hoàn toàn 100%.",
                                    "common_mistake": "Viết số nhiều 'cast doubts on' (tuy đôi khi gặp nhưng cụm chuẩn và trang trọng nhất dùng số ít không đếm được: 'cast doubt on').",
                                },
                                {
                                    "word": "concur (with)",
                                    "reading": "/kənˈkɝː/",
                                    "pos": "verb",
                                    "meaning": "đồng tình, nhất trí (với một nhận định chuyên môn hoặc phán quyết)",
                                    "example": "While independent auditors concurred with the cost estimates, they questioned the timeline.",
                                    "example_vi": "Mặc dù các kiểm toán viên độc lập nhất trí với ước tính chi phí, họ vẫn đặt dấu hỏi về tiến độ.",
                                    "collocations": ["concur with [person/finding]", "broadly concur that..."],
                                    "context": "Quá khứ/phân từ gấp đôi chữ 'r': 'concurred', 'concurring'.",
                                    "common_mistake": "Viết thiếu một chữ 'r' thành 'concured' -> ✓ 'concurred'.",
                                },
                                {
                                    "word": "call into question",
                                    "reading": "/kɔːl ˈɪn.tuː ˈkwes.tʃən/",
                                    "pos": "idiomatic verb phrase",
                                    "meaning": "đặt dấu hỏi thách thức tính hợp lệ, độ trung thực hoặc tính bền vững của điều gì",
                                    "example": "High attrition in the control cohort calls into question the validity of the trial's baseline.",
                                    "example_vi": "Tỷ lệ bỏ cuộc cao ở nhóm đối chứng đặt dấu hỏi lớn về tính hợp lệ của mốc cơ sở trong thử nghiệm.",
                                    "collocations": ["call [Noun] into question", "call into question the validity/viability of..."],
                                    "context": "Khi tân ngữ dài, đặt tân ngữ ra SAU cụm 'call into question' giúp câu cân đối hơn!",
                                    "common_mistake": "Dùng giới từ 'call in question' (cổ) hoặc 'call to question' -> chuẩn hiện đại C1 là 'call into question'.",
                                },
                                {
                                    "word": "converge (on)",
                                    "reading": "/kənˈvɝːdʒ/",
                                    "pos": "verb",
                                    "meaning": "hội tụ về cùng một kết luận chung (dù xuất phát từ nhiều phương pháp nghiên cứu khác nhau)",
                                    "example": "Epidemiological, wastewater, and clinical datasets now converge on a single transmission peak.",
                                    "example_vi": "Ba bộ dữ liệu dịch tễ, nước thải và lâm sàng hiện cùng hội tụ về một đỉnh lây nhiễm duy nhất.",
                                    "collocations": ["converge on a consensus/conclusion", "converging lines of evidence"],
                                    "context": "Đối lập trực tiếp với 'diverge (from / on)' (phân kỳ, bất đồng hướng).",
                                    "common_mistake": "Nhầm 'converge on' (hội tụ lại) với 'diverge from' (tách xa nhau).",
                                    "confusable_with": "diverge (/daɪˈvɝːdʒ/ — phân kỳ, rẽ sang hướng khác)",
                                },
                            ],
                            "guided_practice": {
                                "title": "Chọn động từ dẫn nguồn phản ánh đúng mối quan hệ giữa các nghiên cứu",
                                "steps": [
                                    "Thay 'says' trong câu: 'Model A says remote workers commute less, but empirical GPS logs show total weekly mileage actually rose.' -> 'Model A posits that..., whereas empirical GPS logs cast doubt on that assumption.'",
                                    "Phân biệt 'contend that' vs. 'contend with': 'Rural hospitals must contend ___ staff shortages, while economists contend ___ wage caps worsen attrition.' -> with / that.",
                                ],
                                "worked_example": "While early theorists posited linear adoption, three independent field audits now converge on a threshold model, calling earlier forecasts into question.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn tổng thuật 3 nguồn nghiên cứu (80–100 từ)",
                                "task": "Viết 3 câu tổng hợp 3 góc nhìn về một chủ đề (ví dụ: giấc ngủ, làm việc hybrid, hoặc thuế carbon), sử dụng 'posit', 'cast doubt on', và 'converge on' (hoặc 'concur with').",
                                "self_check": [
                                    "Viết đúng chính tả 'concurred' (hai chữ 'r') nếu chia quá khứ.",
                                    "Dùng số ít 'cast doubt on'.",
                                ],
                            },
                            "summary": [
                                "6 động từ dẫn nguồn C1 giúp người viết điều tiết thái độ học thuật tinh vi: posit (nêu giả thuyết), contend (tranh luận), concur with (đồng thuận), cast doubt on & call into question (chất vấn), converge on (hội tụ bằng chứng).",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp với từ vựng đánh giá bằng chứng (Unit 3–4) để hình thành ngôn ngữ tổng quan tài liệu hoàn chỉnh.",
                                "next": "Học cú pháp Đan chéo Đa nguồn (Cross-Source Synthesis Syntax) chống lỗi tóm tắt rời rạc ở Bài 9.2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U9.1] Chọn động từ phù hợp nhất khi nhiều nguồn bằng chứng độc lập cùng dẫn tới một kết luận thống nhất:",
                                [
                                    "Independent satellite, buoy, and ice-core measurements now converge on a faster warming rate.",
                                    "Independent satellite, buoy, and ice-core measurements now diverge into a single consensus.",
                                    "Independent measurements contend with that warming is faster.",
                                    "Independent measurements posit about faster warming.",
                                ],
                                "Independent satellite, buoy, and ice-core measurements now converge on a faster warming rate.",
                                "'converge on [a conclusion/rate]' = nhiều dòng bằng chứng độc lập cùng hội tụ về một kết quả chung.",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C1 U9.1] Điền từ số ít đúng hoàn thành cụm 'làm dấy lên nghi ngờ có cơ sở': 'Subsequent replication failures cast serious ___ on the initial trial's methodology.'",
                                ["doubt"],
                                "Cụm cố định: 'cast (serious/fresh) doubt on' (dùng danh từ không đếm được 'doubt').",
                                hint="Danh từ 5 chữ cái có chữ 'b' câm",
                            ),
                            _match(
                                "[C1 U9.1] Nối động từ dẫn nguồn C1 với sắc thái học thuật chính xác:",
                                {
                                    "posit": "đặt ra một giả thuyết hoặc mô hình lý thuyết để kiểm chứng",
                                    "contend": "lập luận quả quyết cho một quan điểm đang có tranh luận",
                                    "concur with": "đồng tình, nhất trí với một nhận định chuyên môn",
                                    "call into question": "đặt dấu hỏi thách thức tính hợp lệ của một giả định",
                                },
                                "Chọn đúng động từ dẫn nguồn thể hiện rõ tư duy phê phán của người viết C1.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u9-l2-multi-source-synthesis-syntax",
                        "title": "Bài 9.2: Cú pháp Tổng hợp Đa nguồn — Thoát khỏi Lối Tóm tắt Nối đuôi (Synthesis vs. Serial Summary)",
                        "skill_focus": "grammar",
                        "objective": "Chuyển đổi lối tóm tắt liệt kê từng nguồn ('Source A says... Source B says...') sang cú pháp tổng hợp theo trục khái niệm bằng cấu trúc Đồng vị ngữ mở rộng (Resumptive/Summative Appositives) và Mệnh đề đối chiếu nguồn.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt 'Serial Summary' (tóm tắt rời từng bài kiểu B2) với 'Thematic Synthesis' (đặt các nguồn đối thoại trực tiếp với nhau trên cùng một câu/đoạn bậc C1).",
                                "Sử dụng thành thạo cấu trúc Đồng vị ngữ Tóm lược sau dấu gạch ngang dài ('...—a finding corroborated by X yet qualified by Y') để ghim nhiều nguồn vào một trục phân tích.",
                            ],
                            "introduction": "Lỗi phổ biến nhất của học viên khi viết Literature Review hoặc báo cáo tổng hợp là viết Đoạn 1 tóm tắt Báo cáo A, Đoạn 2 tóm tắt Báo cáo B, Đoạn 3 tóm tắt Báo cáo C. Đó là 'danh sách tóm tắt' chứ chưa phải Tổng hợp (Synthesis)! Ở bậc C1, mỗi đoạn phải xoay quanh MỘT câu hỏi phân tích, trong đó Nguồn A, B, C đối thoại và bổ khuyết trực tiếp cho nhau.",
                            "grammar": [
                                {
                                    "title": "1. Contrastive & Convergent Attribution Frames (Khung Đan chéo Nguồn)",
                                    "formula": "Whereas [Source A] attributes [phenomenon] to X, [Source B] locates the primary driver in Y.  |  Both [A] and [B] concur that [shared core], diverging only over whether [boundary condition].",
                                    "usage": "Nén hai hoặc ba công trình nghiên cứu vào chung một cấu trúc so sánh để chỉ ra ngay vùng đồng thuận và điểm phân kỳ.",
                                    "examples": [
                                        "Whereas early call-center trials attributed remote productivity gains to quieter home environments, enterprise software audits locate the decisive factor in asynchronous documentation norms.",
                                        "Both municipal and national audits concur that leak rates exceed twenty percent, diverging primarily over whether tariff hikes or green bonds should finance pipe replacement.",
                                    ],
                                    "common_mistakes": [
                                        "Xếp nối đuôi rời rạc: 'Chen (2022) studied call centers and found +13% output. Next, Gibbs (2023) studied IT engineers and found -8% output.' -> Người đọc phải tự làm việc so sánh thay cho tác giả!",
                                    ],
                                },
                                {
                                    "title": "2. Summative Appositives (Đồng vị ngữ Tổng kết sau Dấu Gạch ngang / Dấu phẩy)",
                                    "formula": "[Main Empirical Clause] — [a pattern / a finding / an asymmetry / a caveat] + [past participle / relative clause: echoed by X, though contested by Y].",
                                    "usage": "Đính kèm nguồn kiểm chứng thứ hai và nguồn giới hạn thứ ba ngay trong cùng một câu văn thanh thoát mà không bị rối mệnh đề phụ.",
                                    "examples": [
                                        "Hybrid schedules reduced voluntary turnover by one-third without lowering code quality—a finding corroborated by cross-industry payroll panels yet contingent on coordinated team anchor days.",
                                    ],
                                    "common_mistakes": [
                                        "Dùng đại từ quan hệ 'which' mơ hồ kéo dài lê thê ('..., which was echoed by X, which was contested by Y') -> thay bằng Summative Appositive ('—a finding echoed by X, though contested by Y') rõ và sang trọng hơn hẳn.",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Hợp nhất 3 bản tóm tắt rời thành 1 câu Tổng hợp Đa nguồn C1",
                                "steps": [
                                    "3 câu rời: (1) Park (2021) found four-day weeks cut burnout by 35%. (2) OECD panel (2023) confirmed similar burnout drops. (3) Lee (2024) warned hospital shift wards struggled with staffing gaps.",
                                    "Hợp nhất bằng Summative Appositive: 'Compressed four-day schedules cut staff burnout by over a third in Park's (2021) trial—a benefit echoed across OECD enterprise panels (2023), albeit far harder to sustain in round-the-clock hospital wards (Lee, 2024).'",
                                ],
                                "worked_example": "Three isolated summaries -> one high-density C1 synthesis sentence capturing consensus + boundary condition.",
                            },
                            "independent_practice": {
                                "title": "Viết 2 câu tổng hợp chéo từ 3 nguồn giả định",
                                "task": "Viết 2 câu tổng hợp về chủ đề 'Điện thoại trong trường học' hoặc 'Thuế đường ngọt': Câu 1 dùng 'Both [Source A] and [Source B] concur that..., diverging primarily over...'; Câu 2 dùng dấu gạch ngang Summative Appositive '—a finding/pattern echoed by..., though...'.",
                                "self_check": [
                                    "Mỗi câu phải kết nối được ít nhất 2 nguồn xoay quanh 1 biến số phân tích.",
                                    "Không dùng chuỗi ', which..., which...' lộn xộn.",
                                ],
                            },
                            "summary": [
                                "Synthesis bậc C1 tổ chức đoạn văn theo TRỤC KHÁI NIỆM/BIẾN SỐ chứ không theo tên từng tác giả rời rạc.",
                                "Hai công cụ cú pháp đắc lực nhất: 'Both A and B concur..., diverging over...' và Summative Appositive ('...—a finding corroborated by X yet qualified by Y').",
                            ],
                            "knowledge_connection": {
                                "previous": "Đưa các động từ Bài 9.1 (posit, concur, diverge, cast doubt on) vào khung cú pháp đan chéo nguồn.",
                                "next": "Đọc bài tổng quan nghiên cứu mẫu mực giải hòa 3 luồng dữ liệu trái chiều về làm việc từ xa ở Bài 9.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U9.2] Phương án nào thể hiện đúng kỹ thuật 'Thematic Synthesis' bậc C1 thay vì 'Serial Summary' rời rạc?",
                                [
                                    "Whereas micro-task studies associate remote work with higher individual throughput, complex R&D audits highlight coordination delays—suggesting task interdependence governs net productivity.",
                                    "Study One looked at call-center throughput in 2020. Study Two looked at software engineering teams in 2022. Study Three looked at retail bank branches in 2024.",
                                    "First, Author A talks about remote work productivity in call centers. Second, Author B also talks about remote work delays in another engineering company.",
                                    "Remote work throughput was studied separately by many researchers over four years, which was interesting, which showed several different productivity numbers.",
                                ],
                                "Whereas micro-task studies associate remote work with higher individual throughput, complex R&D audits highlight coordination delays—suggesting task interdependence governs net productivity.",
                                "Đặt hai dòng nghiên cứu đối chiếu trực tiếp ('Whereas...') và rút ra biến số điều tiết tổng hợp ('task interdependence') ngay trong cùng một khung lập luận.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C1 U9.2] Điền phân từ hiện tại đúng của 'diverge' để nối vùng đồng thuận với điểm bất đồng: 'Both reports concur on the scale of groundwater loss, ___ primarily over how rapidly aquifers can recharge.'",
                                ["diverging"],
                                "Cấu trúc phân từ bổ nghĩa đồng chủ ngữ 'Both reports': 'concur on X, diverging primarily over Y'.",
                                hint="Dạng V-ing của 'diverge'",
                            ),
                            _order(
                                "[C1 U9.2] Sắp xếp các cụm thành câu có Summative Appositive chuẩn học thuật C1:",
                                ["Structured hybrid schedules", "cut attrition by a third—", "a finding corroborated", "across three continents", "yet contingent on", "shared anchor days."],
                                "Cụm đồng vị ngữ tóm lược '—a finding corroborated... yet contingent on...' nén gọn sự xác nhận đa nguồn và điều kiện biên.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u9-l3-literature-review-synthesis-reading",
                        "title": "Bài 9.3: Đọc sâu Tổng quan Đa nguồn — Reconciling Conflicting Remote-Work Studies",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài tổng quan tài liệu bậc C1 (~280 từ), nhận diện cách tác giả giải thích sự mâu thuẫn bề mặt giữa 3 nhóm nghiên cứu thực nghiệm bằng một biến số điều tiết ẩn (task interdependence & synchronous mentoring).",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Phân tích cách một bài tổng hợp C1 không chọn bừa một phe thắng cuộc, mà tìm ra biến số phân loại giải thích vì sao cả Nguồn A lẫn Nguồn B đều đúng trong điều kiện riêng của chúng.",
                                "Rút ra hàm ý thiết kế tổ chức từ kết luận tổng hợp.",
                            ],
                            "introduction": "Khi Báo cáo A nói năng suất tăng 13% còn Báo cáo B nói năng suất giảm 10%, người đọc sơ cấp hoang mang nghĩ rằng 'khoa học tự mâu thuẫn'. Người đọc C1 đặt câu hỏi sâu hơn: hai nghiên cứu này đo loại công việc nào và mô hình phối hợp nào? Bài đọc dưới đây là mẫu mực của tư duy tổng hợp đó.",
                            "reading": {
                                "title": "Why Productivity Studies Disagree: Task Interdependence in Distributed Work",
                                "passage": (
                                    "At first glance, empirical scholarship on remote and hybrid work appears hopelessly polarized. "
                                    "Early randomized trials of travel-agency and customer-support staff posited double-digit productivity gains from full-time home working, citing quieter environments and zero commuting fatigue. "
                                    "Subsequent longitudinal audits of enterprise software and industrial-design divisions, however, cast sharp doubt on universal remote gains, documenting longer project cycle times and sparser cross-team innovation.\n\n"
                                    "Closer synthesis reveals that these findings are not contradictory so much as domain-specific. "
                                    "Whereas call-center workflows consist of standardized, independent tickets with unambiguous output metrics, architectural engineering hinges on iterative brainstorming and tacit troubleshooting across disciplines. "
                                    "Both research traditions concur that individual focus tasks flourish away from open-plan office noise, diverging primarily over the hidden coordination costs incurred when spontaneous hallway consultations disappear.\n\n"
                                    "Recent multi-firm panel studies now converge on a contingency framework—an equilibrium echoed across European and Asian knowledge sectors. "
                                    "Unstructured 'come-whenever' policies often leave junior hires isolated when mentors happen to work remotely on different days. "
                                    "Synchronized hybrid schedules—clustering collaborative design reviews and onboarding into two shared in-office anchor days while reserving three remote days for deep execution—reconcile individual focus with institutional knowledge transfer."
                                ),
                                "translation": (
                                    "Thoạt nhìn, các công trình thực nghiệm về làm việc từ xa và làm việc kết hợp có vẻ phân cực vô phương cứu vãn. "
                                    "Những thử nghiệm ngẫu nhiên ban đầu trên nhân viên đại lý du lịch và tổng đài hỗ trợ khách hàng từng đưa ra mức tăng năng suất hai chữ số khi làm việc tại nhà toàn thời gian, nhờ môi trường yên tĩnh hơn và không mệt mỏi vì đi lại. "
                                    "Tuy nhiên, các cuộc kiểm toán theo chiều dọc sau đó tại các khối phần mềm doanh nghiệp và thiết kế công nghiệp lại làm dấy lên nghi ngờ gay gắt về lợi ích phổ quát của làm việc từ xa, ghi nhận chu kỳ hoàn thành dự án dài hơn và sự đổi mới liên nhóm thưa thớt hơn.\n\n"
                                    "Sự tổng hợp kỹ lưỡng hơn cho thấy những phát hiện này không hẳn mâu thuẫn nhau mà phụ thuộc vào đặc thù lĩnh vực. "
                                    "Trong khi quy trình tổng đài bao gồm các phiếu việc chuẩn hóa, độc lập với thước đo đầu ra rõ ràng, thì kỹ thuật kiến trúc lại phụ thuộc vào quá trình động não lặp đi lặp lại và gỡ lỗi ngầm liên ngành. "
                                    "Cả hai truyền thống nghiên cứu đều nhất trí rằng các tác vụ đòi hỏi tập trung cá nhân phát triển mạnh khi thoát khỏi tiếng ồn văn phòng mở, và chỉ phân kỳ chủ yếu ở chi phí phối hợp ẩn phát sinh khi những cuộc trao đổi ngẫu hứng ngoài hành lang biến mất.\n\n"
                                    "Các nghiên cứu bảng đa doanh nghiệp gần đây hiện cùng hội tụ về một khung lý thuyết tùy biến theo điều kiện—một điểm cân bằng được ghi nhận tương đồng khắp khu vực kinh tế tri thức châu Âu và châu Á. "
                                    "Chính sách 'lên văn phòng lúc nào tùy ý' thiếu cấu trúc thường bỏ mặc nhân sự mới bơ vơ khi người hướng dẫn tình cờ làm từ xa lệch ngày. "
                                    "Lịch làm việc kết hợp đồng bộ—gom các buổi rà soát thiết kế chung và đào tạo hội nhập vào hai ngày neo cố định tại văn phòng trong khi dành trọn ba ngày làm từ xa cho khâu thực thi sâu—giúp dung hòa sự tập trung cá nhân với quá trình chuyển giao tri thức tổ chức."
                                ),
                                "strategy_tips": [
                                    "Ghi nhớ câu chuyển trục tổng hợp kinh điển ở đầu đoạn 2: 'Closer synthesis reveals that these findings are not contradictory so much as domain-specific.' ('not X so much as Y' = không hẳn là X mà đúng hơn là Y!).",
                                    "Nhận diện đầy đủ hệ thống Bài 9.1 & 9.2 trong bài: 'posited', 'cast sharp doubt on', 'Whereas...', 'Both research traditions concur..., diverging primarily over...', 'converge on a contingency framework—an equilibrium echoed across...'.",
                                ],
                                "key_vocabulary": [
                                    {"word": "not X so much as Y", "meaning": "không hẳn là X mà thực chất/đúng hơn là Y"},
                                    {"word": "tacit troubleshooting", "meaning": "quá trình gỡ rối dựa trên kinh nghiệm ngầm khó viết hết thành tài liệu"},
                                    {"word": "contingency framework", "meaning": "khung mô hình tùy biến theo điều kiện đặc thù (chứ không áp một công thức cho mọi nơi)"},
                                    {"word": "shared anchor days", "meaning": "những ngày neo cố định cả nhóm cùng có mặt tại văn phòng"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Phân tích biến số giải hòa mâu thuẫn giữa hai dòng nghiên cứu",
                                "steps": [
                                    "Biến số nào giải thích vì sao nhân viên tổng đài tăng năng suất khi làm ở nhà 100% còn nhóm thiết kế công nghiệp lại chậm tiến độ?",
                                    "Vì sao chính sách hybrid tự do ('come-whenever') thất bại đối với nhân sự trẻ ('junior hires')?",
                                ],
                                "worked_example": "Moderator variable = task interdependence; unstructured hybrid fails due to schedule desynchronization -> solved by shared anchor days.",
                            },
                            "independent_practice": {
                                "title": "Viết câu giải hòa 2 quan điểm trái chiều bằng 'not X so much as Y'",
                                "task": "Viết 2–3 câu giải hòa tranh cãi về 'Học qua bài giảng trực tiếp vs. Học qua video tự học' theo đúng mẫu của đoạn 2, sử dụng 'not contradictory so much as...' và 'Both approaches concur..., diverging over...'.",
                                "self_check": [
                                    "Nêu rõ biến số điều tiết (ví dụ: mức độ nền tảng sẵn có của người học hoặc độ mở của bài toán).",
                                    "Không lặp lại lối tóm tắt rời từng câu.",
                                ],
                            },
                            "summary": [
                                "Đỉnh cao của đọc – viết tổng hợp C1 là tìm ra biến số điều tiết ('domain-specific contingency') giúp giải thích thỏa đáng vì sao các nghiên cứu thực nghiệm khác nhau lại cho kết quả khác nhau.",
                            ],
                            "knowledge_connection": {
                                "previous": "Minh chứng sống động cho toàn bộ động từ dẫn nguồn (Bài 9.1) và cú pháp tổng hợp (Bài 9.2).",
                                "next": "Luyện nghe bàn tròn học thuật đối chiếu ba nghiên cứu về tuần học/làm việc 4 ngày ở Bài 9.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U9.3] Tác giả giải thích sự khác biệt kết quả giữa nghiên cứu tổng đài và nghiên cứu kỹ thuật phần mềm/thiết kế bằng yếu tố cốt lõi nào?",
                                [
                                    "Mức độ phụ thuộc lẫn nhau của tác vụ: việc độc lập chuẩn hóa hưởng lợi từ sự yên tĩnh, trong khi thiết kế phức tạp cần tương tác gỡ rối liên ngành.",
                                    "Đội ngũ kỹ sư phần mềm và thiết kế thiếu kỹ năng cơ bản để vận hành các công cụ họp trực tuyến từ xa.",
                                    "Toàn bộ các thử nghiệm ngẫu nhiên tại trung tâm tổng đài đều bị phát hiện ngụy tạo số liệu năng suất đầu ra.",
                                    "Sự chênh lệch múi giờ làm việc giữa khu vực châu Âu, châu Á và Bắc Mỹ là nguyên nhân duy nhất tạo ra khác biệt.",
                                ],
                                "Mức độ phụ thuộc lẫn nhau của tác vụ: việc độc lập chuẩn hóa hưởng lợi từ sự yên tĩnh, trong khi thiết kế phức tạp cần tương tác gỡ rối liên ngành.",
                                "Đoạn 2 chỉ rõ: các kết quả 'not contradictory so much as domain-specific' — phụ thuộc vào tác vụ độc lập chuẩn hóa hay cần 'iterative brainstorming and tacit troubleshooting'.",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C1 U9.3] Điểm yếu chính của chính sách hybrid tự do không đồng bộ ('unstructured come-whenever policies') được nêu ở đoạn 3 là gì?",
                                [
                                    "Nhân sự mới dễ bị cô lập, thiếu kèm cặp khi ngày lên văn phòng của họ lệch với ngày của người hướng dẫn.",
                                    "Mặt bằng văn phòng công ty luôn rơi vào tình trạng quá tải chỗ ngồi nghiêm trọng vào cả năm ngày làm việc trong tuần.",
                                    "Nhân sự chuyên môn hoàn toàn không được phép làm việc tại nhà bất kỳ ngày nào để giải quyết các tác vụ đòi hỏi tập trung sâu.",
                                    "Chính sách làm việc linh hoạt tự do vi phạm trực tiếp bộ luật lao động hiện hành của tất cả các quốc gia thuộc Liên minh châu Âu.",
                                ],
                                "Nhân sự mới dễ bị cô lập, thiếu kèm cặp khi ngày lên văn phòng của họ lệch với ngày của người hướng dẫn.",
                                "Đoạn 3 nêu rõ: 'leave junior hires isolated when mentors happen to work remotely on different days', do đó cần 'synchronized hybrid schedules' với 'shared anchor days'.",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C1 U9.3] Đúng hay Sai: Cấu trúc 'not contradictory so much as domain-specific' có nghĩa là các kết quả nghiên cứu không hẳn mâu thuẫn nhau mà thực chất phụ thuộc vào đặc thù từng lĩnh vực.",
                                True,
                                "Đúng — 'not X so much as Y' là cấu trúc tinh chỉnh nhận định chuẩn C1 (= không hẳn là X mà đúng hơn là Y).",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u9-l4-research-roundtable-synthesis-listening",
                        "title": "Bài 9.4: Luyện nghe Bàn tròn Tổng hợp Nghiên cứu — Evaluating Compressed Four-Day Schedules",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu buổi bàn tròn tổng hợp ba luồng nghiên cứu về lịch làm việc nén 4 ngày, phân biệt hiệu quả ở khối văn phòng tri thức với rào cản vận hành ở dịch vụ trực ca 24/7.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Theo dõi cách người điều phối và hai học giả tổng hợp điểm hội tụ ('converge on reduced burnout') và điều kiện biên ('calls into question one-size-fits-all mandates').",
                                "Ghi chép ma trận tổng hợp 3 nguồn (UK corporate trials vs. Scandinavian municipal nursing pilots vs. workflow redesign prerequisites) ngay khi nghe.",
                            ],
                            "introduction": "Khi nghe bàn tròn học thuật nhiều diễn giả ở trình độ C1, đề bài thường không hỏi 'Ai nói con số X', mà hỏi 'Hai diễn giả đồng thuận ở nguyên lý chung nào và phân kỳ ở điều kiện áp dụng nào?'. Hãy luyện kỹ năng nghe tổng hợp cấu trúc này.",
                            "listening": _c1_listening(
                                scenario="Bàn tròn tổng kết bằng chứng quốc tế về tuần làm việc 4 ngày giữa hai nhà nghiên cứu chính sách lao động: Tiến sĩ Meyer và Tiến sĩ Kwon.",
                                transcript=(
                                    "Host: Dozens of trials on the four-day workweek have now reported back. Dr. Meyer, does the empirical evidence finally settle the debate?\n"
                                    "Dr. Meyer: Across white-collar professional firms, the trials largely converge on a remarkable outcome: cutting weekly hours from forty to thirty-two—without cutting pay—reduced burnout and sick leave sharply while preserving revenue. What made that compression viable, however, was ruthless meeting hygiene; participating firms pruned low-value status calls by nearly half before shortening the week.\n"
                                    "Dr. Kwon: I concur with Dr. Meyer on office-based knowledge sectors, yet Scandinavian municipal nursing pilots call into question any blanket statutory mandate. Whereas marketing agencies can eliminate redundant meetings to compress output into thirty-two hours, intensive-care wards require continuous twenty-four-seven patient coverage. Cutting nurse shifts by twenty percent required hiring proportional extra staff—a fiscal trade-off municipalities had to budget explicitly.\n"
                                    "Dr. Meyer: That distinction is crucial. Neither dataset refutes the other; together they demonstrate that workflow redesign drives productivity in elastic cognitive work, whereas fixed-coverage public services require dedicated staffing investment."
                                ),
                                transcript_vi=(
                                    "Người dẫn: Hàng chục thử nghiệm về tuần làm việc bốn ngày hiện đã có báo cáo kết quả. Thưa Tiến sĩ Meyer, liệu bằng chứng thực nghiệm cuối cùng đã khép lại cuộc tranh luận chưa?\n"
                                    "Tiến sĩ Meyer: Trong các doanh nghiệp chuyên môn văn phòng, các thử nghiệm phần lớn cùng hội tụ về một kết quả đáng chú ý: giảm giờ làm hàng tuần từ 40 xuống 32 giờ—mà không giảm lương—đã kéo giảm mạnh tình trạng kiệt sức và nghỉ ốm trong khi vẫn giữ vững doanh thu. Tuy nhiên, điều khiến việc nén giờ đó khả thi chính là kỷ luật họp hành quyết liệt; các công ty tham gia đã cắt tỉa gần một nửa số cuộc họp báo cáo tiến độ ít giá trị trước khi rút ngắn tuần làm việc.\n"
                                    "Tiến sĩ Kwon: Tôi nhất trí với Tiến sĩ Meyer đối với khu vực kinh tế tri thức văn phòng, song các thí điểm điều dưỡng đô thị tại Bắc Âu lại đặt dấu hỏi lớn đối với bất kỳ quy định áp đặt đồng loạt nào bằng luật. Trong khi các công ty truyền thông có thể loại bỏ cuộc họp thừa để nén đầu ra vào 32 giờ, các khoa hồi sức tích cực lại đòi hỏi túc trực bệnh nhân liên tục 24/7. Giảm 20% ca trực của điều dưỡng đòi hỏi phải tuyển thêm nhân sự tương ứng—một sự đánh đổi ngân sách mà chính quyền đô thị buộc phải dự toán rõ ràng.\n"
                                    "Tiến sĩ Meyer: Sự phân biệt đó có ý nghĩa sống còn. Không bộ dữ liệu nào bác bỏ bộ dữ liệu nào; đặt cạnh nhau, chúng chứng minh rằng tái thiết kế quy trình tạo ra năng suất trong lao động nhận thức co giãn được, trong khi các dịch vụ công đòi hỏi trực cố định cần khoản đầu tư nhân sự chuyên biệt."
                                ),
                                key_expressions=[
                                    "the trials largely converge on a remarkable outcome (các thử nghiệm phần lớn hội tụ về một kết quả đáng chú ý)",
                                    "ruthless meeting hygiene / pruned low-value status calls (kỷ luật cắt tỉa các cuộc họp báo cáo ít giá trị)",
                                    "call into question any blanket statutory mandate (đặt dấu hỏi đối với bất kỳ quy định luật pháp áp đặt đồng loạt nào)",
                                    "Neither dataset refutes the other; together they demonstrate... (câu chốt tổng hợp biện chứng tuyệt đẹp bậc C1)",
                                ],
                                listening_strategy="Chú ý câu tổng kết cuối cùng của Dr. Meyer: cách ông hợp nhất nghiên cứu văn phòng (elastic cognitive work -> workflow redesign) và nghiên cứu điều dưỡng Bắc Âu (fixed-coverage services -> dedicated staffing investment).",
                            ),
                            "guided_practice": {
                                "title": "Lập bảng so sánh tổng hợp từ nội dung nghe",
                                "steps": [
                                    "Điều kiện tiên quyết nào giúp các công ty văn phòng giảm từ 40 xuống 32 giờ mà không hụt doanh thu?",
                                    "Vì sao cơ chế đó không thể áp dụng nguyên xi sang khoa hồi sức tích cực (ICU) ở thí điểm Bắc Âu?",
                                ],
                                "worked_example": "Elastic office work trims slack (50% fewer status meetings); fixed 24/7 clinical coverage cannot compress time, requiring proportional hiring.",
                            },
                            "independent_practice": {
                                "title": "Trình bày miệng kết luận tổng hợp 60 giây",
                                "task": "Đóng vai cố vấn chính sách báo cáo lại cho Bộ Lao động trong 60 giây dựa trên cuộc bàn tròn vừa nghe, dùng 'converge on', 'concur with', 'call into question any blanket mandate', và 'Whereas...'.",
                                "self_check": [
                                    "Không nói nghiên cứu này 'bác bỏ' nghiên cứu kia; nêu rõ đặc thù từng khu vực lao động.",
                                    "Phát âm chuẩn 'concur' (/kənˈkɝː/) và 'statutory' (/ˈstætʃ.ə.tɔːr.i/).",
                                ],
                            },
                            "summary": [
                                "Nghe tổng hợp đa nguồn C1 giúp rút ra chính sách phân tầng sắc sảo: 'Neither dataset refutes the other; together they define sector-specific conditions.'",
                            ],
                            "knowledge_connection": {
                                "previous": "Củng cố mô hình tổng hợp theo đặc thù ngành tương đồng với bài đọc Bài 9.3.",
                                "next": "Tự viết Báo cáo Tổng hợp Nghiên cứu Đa nguồn (Multi-Source Synthesis Report) ở Bài 9.5.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U9.4] Yếu tố vận hành then chốt nào giúp các doanh nghiệp văn phòng duy trì doanh thu khi rút xuống 32 giờ/tuần?",
                                [
                                    "Cắt giảm gần một nửa số cuộc họp cập nhật tiến độ ít giá trị trước khi rút ngắn tuần làm việc.",
                                    "Cắt giảm 20% tiền lương cơ bản của toàn bộ nhân viên tham gia.",
                                    "Yêu cầu nhân viên làm bù thêm tám giờ không lương vào cuối tuần.",
                                    "Tuyển thêm 20% nhân sự thời vụ cho tất cả các phòng ban marketing.",
                                ],
                                "Cắt giảm gần một nửa số cuộc họp cập nhật tiến độ ít giá trị trước khi rút ngắn tuần làm việc.",
                                "Dr. Meyer chỉ rõ: 'What made that compression viable, however, was ruthless meeting hygiene; participating firms pruned low-value status calls by nearly half'.",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C1 U9.4] Thí điểm điều dưỡng đô thị tại Bắc Âu giúp Tiến sĩ Kwon rút ra lưu ý chính sách quan trọng nào?",
                                [
                                    "Không nên áp đặt luật đồng loạt một kiểu vì các dịch vụ trực 24/7 cố định không thể 'nén giờ' mà cần ngân sách tuyển thêm nhân sự tương ứng.",
                                    "Tuần làm việc bốn ngày hoàn toàn thất bại trong cả khối doanh nghiệp văn phòng lẫn bệnh viện.",
                                    "Các y tá khoa hồi sức tích cực dành quá nửa thời gian cho các cuộc họp marketing thừa thãi.",
                                    "Chính quyền đô thị Bắc Âu cắt giảm ngay được 50% tổng quỹ lương điều dưỡng nhờ thu hẹp số ca trực đêm tại các viện dưỡng lão.",
                                ],
                                "Không nên áp đặt luật đồng loạt một kiểu vì các dịch vụ trực 24/7 cố định không thể 'nén giờ' mà cần ngân sách tuyển thêm nhân sự tương ứng.",
                                "Dr. Kwon nhấn mạnh thí điểm này 'call into question any blanket statutory mandate' do khoa ICU cần trực 24/7 cố định và phải tuyển thêm người ('fiscal trade-off').",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C1 U9.4] Đúng hay Sai: Cuối buổi thảo luận, Tiến sĩ Meyer kết luận rằng số liệu Bắc Âu đã bác bỏ hoàn toàn độ tin cậy của các thử nghiệm khối văn phòng.",
                                False,
                                "Sai — ông khẳng định rõ: 'Neither dataset refutes the other; together they demonstrate...' (hai nguồn bổ khuyết cho nhau để chỉ ra điều kiện áp dụng theo đặc thù công việc).",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u9-l5-analytical-synthesis-report-production",
                        "title": "Bài 9.5: Thực hành Viết & Nói C1 — Báo cáo Tổng hợp Đa nguồn (Multi-Source Synthesis Report)",
                        "skill_focus": "writing",
                        "objective": "Viết Báo cáo Tổng hợp Nghiên cứu Đa nguồn (230–270 từ) đan chéo tối thiểu hai dòng bằng chứng tưởng chừng trái ngược thành khung chính sách phân tầng, kết hợp trình bày miệng 90 giây.",
                        "estimated_minutes": 30,
                        "content": {
                            "learning_objectives": [
                                "Tổ chức báo cáo tổng hợp 3 đoạn theo trục khái niệm (TUYỆT ĐỐI tránh tóm tắt nối đuôi Nguồn 1 -> Nguồn 2).",
                                "Vận dụng chuẩn xác tối thiểu 3 động từ dẫn nguồn Bài 9.1, 1 cấu trúc 'Whereas... / Both... concur, diverging over...', và 1 Summative Appositive sau dấu gạch ngang.",
                            ],
                            "introduction": "Bài thực hành cuối Unit 9 chuẩn bị trực tiếp kỹ năng học thuật quan trọng nhất cho các chương trình Thạc sĩ quốc tế và bộ phận Nghiên cứu & Chiến lược (R&D / Strategy): tổng hợp nhiều báo cáo trái chiều thành một khuyến nghị điều hành sắc gọn.",
                            "grammar": [
                                {
                                    "title": "Kiến trúc 3 Đoạn 'Thematic Synthesis Report' Chuẩn C1",
                                    "formula": "1. Apparent Conflict (Source Group A posits X; Group B casts doubt on X) -> 2. Moderating Variable ('not contradictory so much as...' + 'Whereas... / Both concur..., diverging over...') -> 3. Integrated Contingency Framework (Summative Appositive '—a conclusion echoed by...')",
                                    "usage": "Giúp người viết làm chủ hoàn toàn các nguồn trích dẫn thay vì bị nguồn trích dẫn dắt đi.",
                                    "examples": [
                                        "Closer inspection reveals that the two trials are not contradictory so much as sensitive to learner baseline proficiency.",
                                    ],
                                    "common_mistakes": [
                                        "Viết 2 đoạn đầu không hề giao tiếp với nhau rồi đoạn 3 kết luận chung chung 'Both sides have good points'.",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Trình bày tổng hợp nghiên cứu 90 giây về hiệu quả của Sách giáo khoa Số so với Sách In",
                                "scenario": "Ủy ban Học liệu đang bối rối vì các thử nghiệm đọc hiểu cho kết quả trái ngược nhau giữa màn hình và giấy in. Hãy tổng hợp ngắn gọn trong 90 giây.",
                                "sample_dialogue": [
                                    "Committee Chair: Half the studies submitted say digital textbooks boost engagement; the other half say print yields better comprehension. Which side is right?",
                                    "You: Closer synthesis shows those studies are not contradictory so much as genre-dependent. Trials conducted in interactive STEM labs posit clear advantages for digital simulations, where instant parameter feedback deepens conceptual grasp. Longitudinal reading-comprehension audits, however, cast serious doubt on replacing print for dense narrative and philosophical texts, documenting shallower recall when students scroll rapidly on backlit screens. Both research streams concur that active annotation drives retention, diverging primarily over medium fatigue during long-form reading. Our procurement policy should therefore converge on a hybrid allocation: interactive digital modules for quantitative labs paired with print editions for extended seminar readings.",
                                ],
                                "useful_phrases": [
                                    "Closer synthesis shows these findings are not contradictory so much as [variable]-dependent.",
                                    "Both research streams concur that [shared mechanism], diverging primarily over [boundary factor].",
                                    "Policy should therefore converge on a differentiated approach...",
                                ],
                                "pronunciation_focus": "Nhấn giọng rõ ở cụm xoay trục 'NOT contra-DIC-tory so much as GEN-re-de-PEN-dent' để giúp hội đồng tháo gỡ ngay cảm giác bế tắc.",
                            },
                            "writing": {
                                "prompt": "Viết một Báo cáo Tổng hợp Đa nguồn (Multi-Source Analytical Synthesis, 230–270 từ) giải hòa hai hoặc ba luồng bằng chứng thực nghiệm tưởng như đối lập nhau trong giáo dục, lao động, y tế công cộng hoặc quy hoạch đô thị.",
                                "word_count_target": "230–270 từ",
                                "instructions": "Tổ chức theo trục phân tích (không tóm tắt rời từng nguồn). Bắt buộc sử dụng: (1) ít nhất 3 động từ dẫn nguồn Bài 9.1 (posit, contend, cast doubt on, concur, call into question, converge on), (2) cấu trúc 'not X so much as Y' hoặc 'Both... concur..., diverging over...', và (3) 1 Summative Appositive sau dấu gạch ngang ('—a finding / pattern...').",
                                "sample_answer": (
                                    "Empirical evaluations of cash-incentive programs for preventative healthcare initially appear sharply divided. "
                                    "Behavioral economics pilots posit that modest financial vouchers substantially boost vaccination and annual screening uptake among time-pressed workers. "
                                    "Multi-year chronic-disease audits, however, cast serious doubt on pay-for-compliance models, demonstrating that weight-loss and smoking-cessation gains frequently evaporate once payments cease.\n\n"
                                    "Synthesizing these trials by behavioral frequency reveals that the two literatures are not contradictory so much as measuring fundamentally different decision barriers. "
                                    "Whereas one-shot clinic visits suffer primarily from short-term scheduling friction and lost hourly wages, daily lifestyle habits hinge on intrinsic motivation and social environment. "
                                    "Both research traditions concur that removing immediate financial hurdles lifts initial participation, diverging primarily over whether extrinsic rewards can sustain long-term habit formation—an asymmetry corroborated across twelve municipal health systems.\n\n"
                                    "Public health budgets should therefore converge on a differentiated design rather than a uniform voucher scheme. "
                                    "Deploying small cash stipends to offset travel and wage loss for discrete diagnostic screenings, while redirecting chronic-care funds toward peer coaching and subsidized healthy food access, reconciles high initial turnout with durable clinical outcomes. Whereas short-term cash vouchers primarily stimulate one-off attendance among already mobile residents, neighborhood navigation clinics address structural transport and scheduling barriers that routinely sideline older or lower-income patients. Policymakers should therefore benchmark preventive investments not by headline enrollment counts alone, but by twelve-month clinical adherence and measurable reductions in avoidable emergency admissions."
                                ),
                                "rubric": [
                                    "Điểm mạnh về Tư duy Tổng hợp Đích thực (C1): Phát hiện biến số phân loại sâu sắc ('one-shot friction vs. daily habit formation') để giải hòa hai nguồn dữ liệu thay vì liệt kê nối đuôi; cần cải thiện nếu đoạn 1 chỉ kể Nguồn A, đoạn 2 kể Nguồn B rời rạc.",
                                    "Điểm mạnh về Cú pháp Đan chéo & Đồng vị ngữ: Vận dụng nhuần nhuyễn 'not contradictory so much as...', 'Whereas...', 'Both... concur..., diverging primarily over...', và '—an asymmetry corroborated across...'; cần cải thiện nếu còn chuỗi 'which... which...' vụng về.",
                                    "Điểm mạnh về Động từ Dẫn nguồn: Chọn chính xác 'posit', 'cast serious doubt on', 'concur', 'diverging', 'converge on'.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra cách bài mẫu đan chéo nguồn trong từng đoạn",
                                "steps": [
                                    "Xác định biến số điều tiết ở đầu đoạn 2 ('behavioral frequency: one-shot visits vs. daily habits').",
                                    "Chỉ ra cụm Summative Appositive ở cuối đoạn 2 ('—an asymmetry corroborated across twelve municipal health systems').",
                                ],
                                "worked_example": "Thematic synthesis unlocks policy precision: vouchers for one-off screenings + structural coaching for daily habits.",
                            },
                            "independent_practice": {
                                "title": "Viết Báo cáo Tổng hợp Đa nguồn 230–270 từ",
                                "task": "Chọn một cuộc tranh luận có số liệu hai chiều (ví dụ: Sách số vs. Sách in, Tuần làm việc 4 ngày, hoặc Làm việc từ xa), viết bài tổng hợp 230–270 từ và tự chấm điểm mạnh/cần cải thiện theo rubric.",
                                "self_check": [
                                    "Mỗi đoạn thân bài đều đặt ít nhất hai luồng nghiên cứu vào thế đối thoại trực tiếp.",
                                    "Có ít nhất 1 Summative Appositive sau dấu gạch ngang.",
                                ],
                            },
                            "summary": [
                                "Hoàn thành Unit 9: làm chủ phương pháp tổng hợp tài liệu đa nguồn bậc C1—nền tảng trực tiếp cho bài Capstone cuối khóa.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp toàn bộ kỹ năng đọc phê bình (Chương 2) và liên kết văn bản (Chương 3) vào tổng hợp đa nguồn.",
                                "next": "Làm Unit 9 Assessment rồi bước vào Unit 10: Tháo gỡ Câu hỏi Gài bẫy (Loaded Q&A) & Capstone CEFR C1.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U9.5] Câu nào sử dụng cấu trúc 'not X so much as Y' chuẩn xác nhất để giải hòa hai luồng nghiên cứu?",
                                [
                                    "The competing trials are not contradictory so much as sensitive to how much teamwork a job requires.",
                                    "The competing workplace trials are not contradictory as much so sensitive to how much daily teamwork a job requires.",
                                    "Not contradictory so much than teamwork sensitive are the competing remote-work trials across different industries.",
                                    "The competing workplace trials concur not so much contradictory with the level of daily teamwork a role requires.",
                                ],
                                "The competing trials are not contradictory so much as sensitive to how much teamwork a job requires.",
                                "Cấu trúc chuẩn C1: 'not [Adj A] so much as [Adj B]' = không hẳn là A mà thực chất/đúng hơn là B.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C1 U9.5] Điền động từ dẫn nguồn đúng (chia quá khứ, lưu ý gấp đôi phụ âm cuối!) đi với 'with': 'Independent peer reviewers ___ with the authors' baseline model while requesting robustness checks.'",
                                ["concurred"],
                                "Quá khứ của 'concur' gấp đôi chữ 'r': 'concurred with' (= đồng tình, nhất trí với).",
                                hint="Quá khứ của 'concur' (9 chữ cái, có 'rr')",
                            ),
                            _order(
                                "[C1 U9.5] Sắp xếp các cụm thành câu tổng hợp hai dòng nghiên cứu chuẩn C1:",
                                ["Both traditions", "concur on", "focus gains,", "diverging primarily", "over cross-team", "mentoring costs."],
                                "'Both traditions concur on X, diverging primarily over Y' đan chéo gọn cả điểm chung lẫn điểm khác biệt.",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C1 Unit 9 Assessment] Chọn động từ/cụm động từ dẫn nguồn phù hợp nhất: 'High sensor dropout rates during heavy rain ___ the reliability of the uncalibrated flood model.'",
                        ["call into question", "concur with", "converge on", "posit that"],
                        "call into question",
                        "'call into question [the reliability/validity of X]' = đặt dấu hỏi thách thức độ tin cậy của X.",
                    ),
                    _fill(
                        "[C1 Unit 9 Assessment] Điền giới từ đúng sau 'converge': 'Three independent climate reconstructions now converge ___ a narrower sensitivity range.'",
                        ["on", "upon"],
                        "'converge on / upon [a conclusion/range]' = hội tụ về cùng một kết quả.",
                        hint="Giới từ 2 chữ cái",
                    ),
                    _tf(
                        "[C1 Unit 9 Assessment] Đúng hay Sai: Trong một bài Literature Review trình độ C1, cách tổng hợp tốt nhất là dành mỗi đoạn tóm tắt riêng một bài báo theo trình tự thời gian mà không so sánh chúng với nhau.",
                        False,
                        "Sai — đó là lỗi 'serial summary' (tóm tắt nối đuôi); chuẩn C1 đòi hỏi 'thematic synthesis' (đặt các nguồn đối chiếu và bổ khuyết trực tiếp theo trục khái niệm/biến số).",
                    ),
                    _order(
                        "[C1 Unit 9 Assessment] Sắp xếp thành câu có Summative Appositive chuẩn học thuật:",
                        ["Targeted vouchers", "boosted screening uptake—", "a result echoed", "across four clinics", "yet contingent on", "transit access."],
                        "Đồng vị ngữ tóm lược sau dấu gạch ngang nén gọn bằng chứng đa nguồn và điều kiện biên.",
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 10: ABSTRACT TOPIC PRESENTATION, HOSTILE Q&A & CEFR C1 CAPSTONE
            # -----------------------------------------------------------------
            {
                "title": "Unit 10: Abstract Topic Presentation, Hostile Q&A & CEFR C1 Capstone",
                "description": "Từ vựng & cú pháp tháo gỡ câu hỏi gài bẫy (Loaded Presuppositions), thuyết trình chủ đề trừu tượng và Đề án Phân tích – Thuyết trình Capstone C1.",
                "lessons": [
                    {
                        "slug": "en-c1-u10-l1-rhetorical-signposting-qa-vocab",
                        "title": "Bài 10.1: Từ vựng & Idioms Thuyết trình Trừu tượng và Phản biện Q&A C1",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 6 từ/thành ngữ diễn ngôn bậc C1 (germane to, reductive, take issue with, muddy the waters, unpack, beg the question) trong thuyết trình và hỏi – đáp chuyên sâu.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Vận dụng chuẩn xác: germane to, take issue with, muddy the waters, reductive, unpack (an assumption), beg the question.",
                                "Hiểu rõ lưu ý học thuật quan trọng về 'beg the question': nghĩa logic truyền thống (ngụy biện lập luận vòng quanh — giả định sẵn điều cần chứng minh) vs. cách dùng báo chí hiện đại ('raise the question').",
                            ],
                            "introduction": "Khi đứng trên bục bảo vệ luận văn hay điều hành cuộc họp cấp cao ở mức C1, bạn cần những cụm từ sắc gọn để giữ cuộc thảo luận đi đúng trọng tâm ('germane to'), phê bình lối quy chụp đơn giản hóa ('reductive') và tháo gỡ những khái niệm chồng chéo ('unpack').",
                            "vocabulary": [
                                {
                                    "word": "germane (to)",
                                    "reading": "/dʒɚˈmeɪn/",
                                    "pos": "adjective",
                                    "meaning": "liên quan mật thiết và trực tiếp tới trọng tâm vấn đề đang bàn",
                                    "example": "Interesting though historical anecdotes are, they are scarcely germane to today's solvency audit.",
                                    "example_vi": "Dù những giai thoại lịch sử rất thú vị, chúng hầu như chẳng liên quan thiết thực tới cuộc kiểm toán khả năng thanh khoản hôm nay.",
                                    "collocations": ["directly/highly germane to", "scarcely germane to the inquiry"],
                                    "context": "Trang trọng, sắc bén hơn 'relevant to' khi người điều phối cần kéo cuộc họp về đúng trục chính.",
                                    "common_mistake": "Dùng sai giới từ 'germane with' -> ✓ luôn đi với 'to': 'germane to'.",
                                },
                                {
                                    "word": "reductive",
                                    "reading": "/rɪˈdʌk.tɪv/",
                                    "pos": "adjective",
                                    "meaning": "đơn giản hóa thô thiển một hiện tượng đa chiều thành một nguyên nhân duy nhất",
                                    "example": "Blaming youth unemployment solely on university curricula is analytically reductive.",
                                    "example_vi": "Đổ lỗi thất nghiệp ở người trẻ hoàn toàn cho chương trình đại học là lối phân tích quy giản thô thiển.",
                                    "collocations": ["overly/analytically reductive", "a reductive framing"],
                                    "context": "Từ phê bình cực đắt ở C1–C2 để bác bỏ các câu hỏi ép chọn 1 trong 2 ('either/or traps').",
                                    "common_mistake": "Nhầm với 'reduced' (đã được giảm số lượng/giá cả).",
                                },
                                {
                                    "word": "take issue with",
                                    "reading": "/teɪk ˈɪʃ.uː wɪð/",
                                    "pos": "idiomatic verb phrase",
                                    "meaning": "bày tỏ sự không đồng tình và phản biện trực tiếp một tiền đề/nhận định cụ thể",
                                    "example": "While I endorse the report's climate goals, I take issue with its cost assumptions.",
                                    "example_vi": "Dù ủng hộ các mục tiêu khí hậu của báo cáo, tôi không đồng tình và muốn phản biện các giả định chi phí của nó.",
                                    "collocations": ["take issue with the premise/characterization"],
                                    "context": "Lịch sự nhưng cương quyết hơn 'disagree', chỉ đích danh phần tiền đề bị phản bác.",
                                    "common_mistake": "Thêm mạo từ 'take an issue with' -> ✓ không có mạo từ: 'take issue with'.",
                                },
                                {
                                    "word": "muddy the waters",
                                    "reading": "/ˈmʌd.i ðə ˈwɔː.tɚz/",
                                    "pos": "idiom",
                                    "meaning": "làm vấn đề trở nên rối rắm, nhập nhằng khó phân định hơn",
                                    "example": "Conflating temporary liquidity support with permanent bailouts only muddies the waters.",
                                    "example_vi": "Đánh đồng hỗ trợ thanh khoản tạm thời với gói cứu trợ vĩnh viễn chỉ càng làm vấn đề trở nên nhập nhằng rối rắm.",
                                    "collocations": ["muddy the waters", "conflate A with B"],
                                    "context": "Dùng rất hiệu quả khi đối phương trộn lẫn hai khái niệm khác bản chất để gây nhiễu tranh luận.",
                                    "common_mistake": "Viết số ít 'muddy the water' -> ✓ thành ngữ chuẩn dùng số nhiều 'muddy the waters'.",
                                },
                                {
                                    "word": "unpack",
                                    "reading": "/ʌnˈpæk/",
                                    "pos": "verb (figurative academic usage)",
                                    "meaning": "bóc tách, tháo gỡ từng lớp giả định ẩn bên trong một nhận định phức tạp",
                                    "example": "Before voting on the motion, let's unpack the two distinct assumptions embedded in that metric.",
                                    "example_vi": "Trước khi biểu quyết kiến nghị, hãy bóc tách hai giả định riêng biệt đang ẩn bên trong chỉ số đó.",
                                    "collocations": ["unpack an assumption/premise", "unpack the implications of"],
                                    "context": "Động từ dẫn dắt thảo luận cực kỳ tự nhiên của giảng viên đại học và diễn giả C1.",
                                    "common_mistake": "Dùng kèm giới từ thừa 'unpack into the premise' -> ngoại động từ trực tiếp: 'unpack the premise'.",
                                },
                                {
                                    "word": "beg the question",
                                    "reading": "/beɡ ðə ˈkwes.tʃən/",
                                    "pos": "idiom / logical term",
                                    "meaning": "(1) Chuẩn logic học: mắc ngụy biện lập luận vòng quanh (giả định sẵn kết luận ngay trong tiền đề); (2) Phổ thông hiện đại: làm nảy sinh câu hỏi tất yếu",
                                    "example": "Claiming the rule is fair simply because the handbook defines it as fair begs the question.",
                                    "example_vi": "Khẳng định quy định đó công bằng chỉ vì cuốn sổ tay định nghĩa nó là công bằng chính là mắc lỗi lập luận vòng quanh.",
                                    "collocations": ["beg the question (petitio principii)", "prompt/raise the question"],
                                    "context": "Lưu ý vàng bậc C1–C2: Trong bài viết học thuật/triết học nghiêm cẩn, muốn nói 'làm nảy sinh câu hỏi rằng...' hãy viết 'raises/prompts the question of whether...' để không bị các học giả khó tính bắt lỗi dùng sai 'beg the question'!",
                                    "common_mistake": "Viết 'begs the question that...' trong bài luận học thuật khi chỉ muốn nói 'raises the question of...'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Chọn công cụ tháo gỡ bẫy tranh luận chính xác",
                                "steps": [
                                    "Khi người hỏi gộp chung 'AI hỗ trợ chẩn đoán' với 'AI tự kê đơn không có bác sĩ' để công kích, bạn dùng cặp từ nào? -> 'Conflating clinical decision support with autonomous prescribing muddies the waters—let's unpack the distinction.'",
                                    "Khi muốn viết học thuật chuẩn xác nghĩa 'làm nảy sinh câu hỏi cấp bách là ai sẽ trả tiền', nên chọn 'raises the urgent question of who will pay' thay vì 'begs the question'.",
                                ],
                                "worked_example": "I take issue with that binary framing; reducing a multi-causal crisis to a single villain is analytically reductive and scarcely germane to our mandate.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu điều phối phiên thảo luận C1",
                                "task": "Viết 3 câu đóng vai chủ tọa hoặc diễn giả: (1) dùng 'germane to', (2) dùng 'take issue with' + 'reductive', (3) dùng 'muddy the waters' + 'unpack'.",
                                "self_check": [
                                    "Không chèn 'an' vào 'take issue with'.",
                                    "Giữ '-s' trong 'muddy the waters' và giới từ 'to' sau 'germane'.",
                                ],
                            },
                            "summary": [
                                "6 công cụ điều phối diễn ngôn C1: germane to (đúng trọng tâm), reductive (quy giản thô thiển), take issue with (phản biện tiền đề), muddy the waters (làm nhập nhằng), unpack (bóc tách giả định), và phân biệt nghĩa chuẩn của 'beg the question' với 'raise the question'.",
                            ],
                            "knowledge_connection": {
                                "previous": "Bổ sung sắc thái đối thoại trực tiếp cho bộ động từ dẫn nguồn học thuật ở Unit 9.",
                                "next": "Luyện cú pháp Tháo gỡ Tiền đề Ẩn trong Câu hỏi Gài bẫy (Deconstructing Loaded Questions) ở Bài 10.2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U10.1] Chọn tính từ đúng đi với 'to' mang nghĩa 'liên quan thiết thực trực tiếp tới trọng tâm đang xét': 'Personal speculation is hardly ___ to the committee's statutory audit.'",
                                ["germane", "reductive", "spurious", "protracted"],
                                "germane",
                                "'germane to [the topic/audit]' = gắn bó thiết thực, đúng trọng tâm vấn đề đang thẩm định.",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[C1 U10.1] Điền tính từ phê bình lối quy chụp một vấn đề đa chiều thành một nguyên nhân đơn giản duy nhất: 'Attributing global inflation solely to one stimulus bill is overly ___.'",
                                ["reductive"],
                                "'overly/analytically reductive' = quy giản, đơn giản hóa một cách thô thiển.",
                                hint="Tính từ 9 chữ cái bắt đầu bằng 'reduct...'",
                            ),
                            _mcq(
                                "[C1 U10.1] Trong logic học và văn viết học thuật nghiêm cẩn, nghĩa chuẩn xác truyền thống của thuật ngữ 'beg the question' là gì?",
                                [
                                    "Mắc lỗi ngụy biện lập luận vòng quanh: giả định sẵn điều cần chứng minh là đúng ngay trong tiền đề.",
                                    "Lịch sự xin phép người điều phối hoặc chủ tọa được ưu tiên đặt câu hỏi chất vấn đầu tiên trong buổi họp báo.",
                                    "Chủ động từ chối trả lời trực tiếp câu hỏi của phóng viên bằng cách viện dẫn quy định bảo mật dữ liệu nội bộ.",
                                    "Đưa ra một câu hỏi tu từ quá hiển nhiên khiến mọi khán giả trong hội trường đều lập tức đoán ra câu trả lời.",
                                ],
                                "Mắc lỗi ngụy biện lập luận vòng quanh: giả định sẵn điều cần chứng minh là đúng ngay trong tiền đề.",
                                "Trong logic học (petitio principii), 'beg the question' là lập luận vòng quanh; muốn nói 'làm nảy sinh câu hỏi' trong văn viết học thuật chuẩn nên dùng 'raise/prompt the question'.",
                                "vocabulary_practice",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u10-l2-deconstructing-loaded-questions-grammar",
                        "title": "Bài 10.2: Cú pháp Tháo gỡ Tiền đề Gài bẫy (Unpacking Presuppositions) & Phép Song hành Diễn ngôn",
                        "skill_focus": "grammar",
                        "objective": "Nhận diện và hóa giải tiền đề ngầm (embedded presuppositions) trong các câu hỏi gài bẫy bằng cấu trúc 'Before accepting the premise that...' và xây dựng phép song hành đa mệnh đề (Clausal Parallelism) trong thuyết trình C1.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Tách tiền đề sai khỏi câu hỏi chất vấn ('Why has your ministry abandoned rural commuters?') mà không rơi vào bẫy phòng thủ thụ động.",
                                "Xây dựng phép song hành 3 vế (Triadic Clausal Parallelism: 'not by V-ing A, nor by V-ing B, but by V-ing C') không gãy cấu trúc từ loại.",
                            ],
                            "introduction": "Nếu một phóng viên hỏi: 'Khi nào công ty ông mới ngừng hy sinh quyền riêng tư khách hàng để đổi lấy doanh thu quảng cáo?', dù bạn trả lời 'Tháng sau' hay 'Chúng tôi chưa có kế hoạch', bạn đều đã mắc bẫy thừa nhận tiền đề ngầm rằng công ty ĐANG hy sinh quyền riêng tư! Ở trình độ C1, bạn học cú pháp tháo rời cái bẫy tiền đề đó ngay từ mệnh đề đầu tiên.",
                            "grammar": [
                                {
                                    "title": "1. Cú pháp Hóa giải Tiền đề Ngầm (Rejecting Embedded Presuppositions Diplomatically)",
                                    "formula": "I would take issue with the premise underlying that question: [restate false assumption] assumes [X], whereas the empirical record shows [Y].  |  Framing the choice as either [A] or [B] overlooks a third pathway, namely [C].",
                                    "usage": "Giúp diễn giả giữ thái độ điềm đạm, không công kích người hỏi nhưng vô hiệu hóa hoàn toàn giả định sai hoặc bẫy nhị nguyên.",
                                    "examples": [
                                        "Loaded Q: Why did the hospital lower hygiene standards to cut costs? -> C1 Unpacking: I'd take issue with the premise embedded in that question: consolidating vendor contracts cut procurement overhead by twelve percent while sterile-audit scores actually rose.",
                                        "False Dilemma Q: Do you favor innovation or consumer safety? -> C1 Unpacking: Treating innovation and consumer safety as mutually exclusive sets up a reductive dichotomy; clear liability standards actively accelerate trusted adoption.",
                                    ],
                                    "common_mistakes": [
                                        "Lặp lại nguyên văn từ ngữ tiêu cực của người hỏi ở dạng phủ định ('We are NOT sacrificing privacy!'), vô tình khắc sâu cụm từ tiêu cực đó vào trí nhớ khán giả.",
                                    ],
                                },
                                {
                                    "title": "2. Phép Song hành Cấp độ Mệnh đề & Cụm giới từ (Advanced Clausal Parallelism)",
                                    "formula": "not through [Noun A], nor through [Noun B], but through [Noun C]  |  whether by [V-ing A], by [V-ing B], or by [V-ing C]",
                                    "usage": "Tạo nhịp kết bài đanh thép, dễ nhớ và cực kỳ chặt chẽ trong cả bài phát biểu lẫn bài luận Capstone C1. Lặp lại giới từ ('through... through... through...' / 'by... by... by...') giúp câu dài không bao giờ bị rối!",
                                    "examples": [
                                        "Institutional trust is rebuilt not through glossy PR campaigns, nor through opaque technical white papers, but through independently verifiable recourse.",
                                    ],
                                    "common_mistakes": [
                                        "Lỗi gãy song hành (Faulty parallelism): Sai 'not through PR campaigns, nor publishing white papers, but that citizens have recourse' (trộn Noun phrase + V-ing + that-clause!).",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Tháo gỡ câu hỏi gài bẫy & Sửa lỗi gãy song hành",
                                "steps": [
                                    "Viết câu mở đầu tháo gỡ tiền đề cho câu hỏi: 'Why has the university lowered admission standards to boost enrollment?' -> 'I'd take issue with the premise underlying that question: expanding regional scholarship outreach broadened our applicant pool while median entrance scores remained unchanged.'",
                                    "Sửa câu gãy song hành: 'Resilience depends on diversifying suppliers, to standardize specs, and buffer stocks.' -> 'Resilience depends on diversifying suppliers, standardizing component specs, and maintaining targeted buffer stocks.'",
                                ],
                                "worked_example": "Unpack the loaded premise calmly + close with crisp triadic parallelism ('not through A, nor through B, but through C').",
                            },
                            "independent_practice": {
                                "title": "Viết 2 cặp Hỏi gài bẫy – Đáp tháo gỡ chuẩn C1",
                                "task": "Tự đặt 1 câu hỏi chứa tiền đề ngầm sai và 1 câu hỏi ép chọn nhị nguyên (either/or), sau đó viết câu trả lời 2–3 câu cho mỗi trường hợp, kết thúc bằng 1 câu song hành 3 vế chuẩn ngữ pháp.",
                                "self_check": [
                                    "Không lặp lại cụm vu khống của câu hỏi dưới dạng phòng thủ nóng nảy.",
                                    "Kiểm tra cả 3 vế trong cấu trúc song hành có cùng một dạng ngữ pháp (cùng 'through + Noun' hoặc cùng 'by + V-ing').",
                                ],
                            },
                            "summary": [
                                "Hóa giải câu hỏi gài bẫy bậc C1 bằng cách gọi tên và bác bỏ tiền đề ngầm ('take issue with the premise underlying that question') kèm dữ kiện thực tế.",
                                "Phép song hành 3 vế có lặp giới từ định hướng ('not through A, nor through B, but through C') tạo sức kết tinh hùng biện chuẩn C1.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp từ vựng điều phối Q&A ở Bài 10.1 với cú pháp bảo vệ lập trường trực tiếp.",
                                "next": "Đọc hiểu bài diễn văn học thuật trừu tượng về Chế độ Nhân tài & Thiết kế Thể chế ở Bài 10.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U10.2] Chọn câu đạt chuẩn Phép Song hành (Parallelism) hoàn hảo nhất ở cấp độ C1:",
                                [
                                    "Public confidence is earned not through lofty pledges, nor through selective disclosures, but through enforceable independent audits.",
                                    "Public confidence is earned not through lofty pledges, nor disclosing selectively, but that audits are enforceable.",
                                    "Public confidence is earned neither through lofty pledges, or by selective disclosures, and enforceable audits.",
                                    "Not lofty pledges, nor through selective disclosures, but auditing independently earns confidence.",
                                ],
                                "Public confidence is earned not through lofty pledges, nor through selective disclosures, but through enforceable independent audits.",
                                "Cả ba vế đều giữ song hành tuyệt đối 'through + Adjective + Plural Noun' ('through lofty pledges / through selective disclosures / through enforceable independent audits').",
                                "grammar_practice",
                            ),
                            _mcq(
                                "[C1 U10.2] Khi gặp câu hỏi gài bẫy 'Why did your research team ignore inconvenient rural data to make the pilot look successful?', phản hồi mở đầu nào đạt chuẩn C1 nhất?",
                                [
                                    "I'd take issue with the premise underlying that question: rural clinics were scheduled for Phase Two specifically because broadband telemetry sensors were still being installed during Phase One.",
                                    "We are certainly not liars, and our research team never ignored rural clinic data just to make the initial pilot look successful!",
                                    "No comment at this stage, because that accusation is completely unprofessional, hostile, and deeply unfair to our field engineers.",
                                    "Yes, deliberately setting aside inconvenient rural clinic data was unfortunately necessary so Phase One could hit its deadline quickly.",
                                ],
                                "I'd take issue with the premise underlying that question: rural clinics were scheduled for Phase Two specifically because broadband telemetry sensors were still being installed during Phase One.",
                                "Bác bỏ tiền đề sai một cách điềm tĩnh ('take issue with the premise...') rồi thay thế ngay bằng nguyên nhân kỹ thuật xác thực không lặp lại từ ngữ tiêu cực.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C1 U10.2] Điền liên từ âm tính đi cặp sau 'not through A, ___ through B, but through C': 'Progress arrives not through isolated breakthroughs, ___ through rigid mandates, but through iterative institutional learning.'",
                                ["nor"],
                                "Cấu trúc song hành phủ định kép chuẩn mực: 'not through A, nor through B, but through C'.",
                                hint="Liên từ phủ định 3 chữ cái",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u10-l3-abstract-keynote-discourse-reading",
                        "title": "Bài 10.3: Đọc sâu Diễn văn Trừu tượng — Rethinking Merit, Luck & Institutional Opportunity",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài diễn văn học thuật trừu tượng bậc C1 (~280 từ), phân tích cách diễn giả bóc tách khái niệm 'chế độ trọng dụng nhân tài' (meritocracy) mà không phủ nhận nỗ lực cá nhân.",
                        "estimated_minutes": 26,
                        "content": {
                            "learning_objectives": [
                                "Theo dõi một lập luận triết học – xã hội trừu tượng giữ được sự tinh tế hai chiều (vừa tôn trọng nỗ lực cá nhân vừa chỉ ra cấu trúc cơ hội ban đầu).",
                                "Nhận diện cách diễn giả tổng hợp hầu hết các cấu trúc trụ cột của toàn khóa C1 (Inversion, Clefting, Fronted Concession, Parallelism, Shell Nouns).",
                            ],
                            "introduction": "Một thước đo quan trọng của CEFR C1 là khả năng đọc và thảo luận các chủ đề trừu tượng (công bằng, nhân tài, trách nhiệm xã hội) mà không trượt vào khẩu hiệu giản đơn. Hãy đọc trích đoạn diễn văn khai giảng sau đại học dưới đây và quan sát sự hòa quyện của toàn bộ kỹ thuật C1 bạn đã học.",
                            "reading": {
                                "title": "Keynote Excerpt: Beyond the Myth of Self-Made Sufficiency",
                                "passage": (
                                    "Seldom does a graduating class reach a milestone of this magnitude without sustained personal discipline—sleepless laboratory nights, discarded drafts, and quiet resilience in the face of inconclusive data. "
                                    "Recognizing the role of structural fortune in your trajectory in no way diminishes that effort. "
                                    "Yet it would be analytically reductive to equate credentialed success solely with individual virtue.\n\n"
                                    "What an uncritical meritocratic narrative obscures is how heavily early scaffolding shapes who even enters the stadium. "
                                    "Access to well-equipped libraries, mentors who read between the lines of graduate applications, and financial cushions that permit unpaid research internships quietly filter talent long before formal competition begins. "
                                    "Admirable though personal perseverance is, treating exam rankings as an infallible moral ledger muddies the waters: it tempts winners toward hubris while leaving those excluded by circumstance with little social sympathy, much less institutional recourse.\n\n"
                                    "Unpacking that tension carries a clear professional obligation. "
                                    "As you step into leadership across clinics, courts, and engineering teams, measure your stewardship not through the exclusivity of the gates you guard, nor through performative slogans about diversity, but through the concrete ladders you build—broadening rigorous preparation so talent can flourish irrespective of postcode."
                                ),
                                "translation": (
                                    "Hiếm khi một khóa tốt nghiệp nào chạm tới cột mốc tầm vóc này mà không trải qua kỷ luật cá nhân bền bỉ—những đêm trắng trong phòng thí nghiệm, những bản nháp phải vứt bỏ và nghị lực thầm lặng đối diện với dữ liệu chưa ngã ngũ. "
                                    "Việc thừa nhận vai trò của may mắn cấu trúc trên quỹ đạo phát triển của các bạn hoàn toàn không hề làm giảm nhẹ nỗ lực ấy. "
                                    "Thế nhưng sẽ là quy giản thô thiển về mặt phân tích nếu đánh đồng thành công bằng cấp thuần túy với phẩm chất đạo đức cá nhân.\n\n"
                                    "Điều mà câu chuyện trọng dụng nhân tài thiếu phản biện che khuất chính là mức độ tác động sâu sắc của hệ thống bệ đỡ ban đầu đối với việc ai thậm chí mới được bước vào sân thi đấu. "
                                    "Khả năng tiếp cận thư viện đầy đủ trang bị, những người cố vấn biết đọc hiểu hàm ý trong hồ sơ sau đại học, và lớp đệm tài chính cho phép theo đuổi các kỳ thực tập nghiên cứu không lương đã âm thầm sàng lọc tài năng từ rất lâu trước khi cuộc cạnh tranh chính thức bắt đầu. "
                                    "Dù sự kiên trì cá nhân rất đáng ngưỡng mộ, việc coi bảng xếp hạng thi cử như một cuốn sổ cái đạo đức không thể sai lầm chỉ làm vấn đề trở nên nhập nhằng: nó cám dỗ người chiến thắng rơi vào kiêu ngạo trong khi bỏ mặc những người bị hoàn cảnh gạt ra ngoài nhận được rất ít sự cảm thông xã hội, huống hồ là kênh hỗ trợ khắc phục từ thể chế.\n\n"
                                    "Bóc tách sự căng thẳng ấy đặt ra một nghĩa vụ nghề nghiệp rõ ràng. "
                                    "Khi các bạn bước vào vị trí lãnh đạo tại các phòng khám, tòa án và đội ngũ kỹ thuật, hãy đo lường trách nhiệm dẫn dắt của mình không phải qua độ khép kín của những cánh cổng các bạn canh giữ, cũng không phải qua những khẩu hiệu trình diễn về sự đa dạng, mà qua những chiếc thang thực chất các bạn xây nên—mở rộng khâu chuẩn bị học thuật nghiêm cẩn để tài năng có thể nảy nở bất kể mã bưu chính nơi họ sinh ra."
                                ),
                                "strategy_tips": [
                                    "Điểm danh 'bản giao hưởng ngữ pháp C1' trong bài diễn văn: 'Seldom does...' & 'in no way diminishes' (Unit 1), 'What an uncritical... obscures is...' (Unit 2), 'Admirable though... is' & 'much less institutional recourse' (Unit 4 & 7), 'Unpacking that tension' & 'not through..., nor through..., but through...' (Unit 10), 'irrespective of' (Unit 6).",
                                    "Chú ý bước rào đón chủ động ở câu 2 đoạn 1 ('Recognizing... in no way diminishes that effort') giúp diễn giả ngăn khán giả hiểu lầm rằng mình đang phủ nhận công sức học tập của họ.",
                                ],
                                "key_vocabulary": [
                                    {"word": "structural fortune / early scaffolding", "meaning": "may mắn về mặt cấu trúc xã hội / hệ thống bệ đỡ ban đầu"},
                                    {"word": "infallible moral ledger", "meaning": "cuốn sổ cái phân định giá trị đạo đức không bao giờ sai"},
                                    {"word": "hubris", "meaning": "sự kiêu ngạo tự phụ quá mức (/ˈhjuː.brɪs/)"},
                                    {"word": "stewardship", "meaning": "trách nhiệm quản trị, gìn giữ và dẫn dắt vì lợi ích chung"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Phân tích nghệ thuật rào đón & ẩn dụ kiến trúc ('gates vs. ladders')",
                                "steps": [
                                    "Vì sao diễn giả phải mở đầu bằng việc tôn vinh 'sustained personal discipline' trước khi phê bình 'uncritical meritocratic narrative'?",
                                    "Giải thích cặp ẩn dụ đối lập ở câu kết: 'the exclusivity of the gates you guard' vs. 'the concrete ladders you build' (đi kèm 'broadening rigorous preparation' chứ không hạ chuẩn!).",
                                ],
                                "worked_example": "Pre-emptive concession validates effort -> Cleft exposes pre-competition filtering -> Triadic parallelism defines leadership as building rigorous ladders rather than guarding exclusive gates.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn kết diễn văn trừu tượng dùng Phép Song hành 3 Vế (75–95 từ)",
                                "task": "Viết một đoạn kết 3 câu cho bài phát biểu về 'Trí tuệ nhân tạo và Phẩm giá Lao động' hoặc 'Khoa học Mở', trong đó câu cuối dùng đúng mẫu 'not through A, nor through B, but through C'.",
                                "self_check": [
                                    "Giữ song hành ngữ pháp 100% ở cả 3 nhánh.",
                                    "Tránh sáo ngữ rỗng; nhánh thứ ba ('but through...') phải gắn với hành động thực chất.",
                                ],
                            },
                            "summary": [
                                "Diễn ngôn trừu tượng C1 chinh phục người nghe nhờ rào đón công bằng, ẩn dụ khái niệm sắc nét và cấu trúc cú pháp đa tầng hài hòa.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng duyệt trực quan hầu hết các cấu trúc C1 từ Chương 1 đến Chương 5 trong một văn bản mẫu mực.",
                                "next": "Luyện nghe phiên họp báo chất vấn căng thẳng (Hostile Q&A) và cách tháo gỡ bẫy nhị nguyên ở Bài 10.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U10.3] Diễn giả phê bình khái niệm 'uncritical meritocratic narrative' ở điểm cốt lõi nào?",
                                [
                                    "Nó che khuất việc các bệ đỡ ban đầu (thư viện, người cố vấn, đệm tài chính) đã âm thầm sàng lọc cơ hội từ trước khi cuộc thi chính thức bắt đầu.",
                                    "Nó đánh giá quá thấp trí thông minh bẩm sinh và cho rằng kỷ luật cá nhân hoàn toàn vô ích.",
                                    "Nó buộc các trường đại học hàng đầu phải bãi bỏ hoàn toàn mọi kỳ thi tuyển sinh chuẩn hóa và chuyển sang bốc thăm ngẫu nhiên.",
                                    "Nó khiến phần lớn sinh viên xuất thân khá giả từ chối tham gia trực nghiên cứu tại các phòng thí nghiệm vào ca ban đêm.",
                                ],
                                "Nó che khuất việc các bệ đỡ ban đầu (thư viện, người cố vấn, đệm tài chính) đã âm thầm sàng lọc cơ hội từ trước khi cuộc thi chính thức bắt đầu.",
                                "Đoạn 2 dùng Wh-cleft chỉ rõ: 'What an uncritical meritocratic narrative obscures is how heavily early scaffolding shapes who even enters the stadium... filter talent long before formal competition begins.'",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[C1 U10.3] Nghĩa vụ lãnh đạo mà diễn giả kêu gọi các tân khoa thực hiện ở đoạn cuối là gì?",
                                [
                                    "Xây dựng những bậc thang chuẩn bị học thuật nghiêm cẩn và rộng mở hơn để tài năng phát triển bất kể xuất thân địa lý, thay vì chỉ canh giữ cánh cổng khép kín hay hô khẩu hiệu bề nổi.",
                                    "Hạ thấp đồng loạt toàn bộ tiêu chuẩn kiểm định chuyên môn tại bệnh viện và tòa án để mọi ứng viên đều dễ dàng vượt qua kỳ thi.",
                                    "Tập trung ngân sách đại học vào các chiến dịch truyền thông khẩu hiệu bề nổi về sự đa dạng thay vì hỗ trợ học thuật thực chất.",
                                    "Siết chặt và thu hẹp hơn nữa cánh cổng thực tập nghiên cứu đại học nhằm bảo toàn vị thế tinh hoa độc quyền của tầng lớp dẫn đầu.",
                                ],
                                "Xây dựng những bậc thang chuẩn bị học thuật nghiêm cẩn và rộng mở hơn để tài năng phát triển bất kể xuất thân địa lý, thay vì chỉ canh giữ cánh cổng khép kín hay hô khẩu hiệu bề nổi.",
                                "Câu kết dùng phép song hành 3 vế: 'not through the exclusivity of the gates..., nor through performative slogans..., but through the concrete ladders you build—broadening rigorous preparation...'.",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[C1 U10.3] Đúng hay Sai: Diễn giả khẳng định rằng việc thừa nhận may mắn cấu trúc đồng nghĩa với việc phủ nhận công sức kỷ luật cá nhân của các tân khoa.",
                                False,
                                "Sai — câu 2 đoạn 1 khẳng định dứt khoát ngược lại: 'Recognizing the role of structural fortune in your trajectory in no way diminishes that effort.'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u10-l4-hostile-press-qa-listening",
                        "title": "Bài 10.4: Luyện nghe Phiên Chất vấn Gài bẫy — Navigating Loaded Cross-Examination",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu phiên họp báo chất vấn căng thẳng cấp C1, nhận diện hai bẫy câu hỏi (bẫy tiền đề chụp mũ & bẫy lựa chọn nhị nguyên giả) và cách diễn giả tháo gỡ điềm tĩnh bằng bằng chứng tổng hợp.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Phân tích kỹ thuật 'Unpack -> Refute Premise -> Pivot to Verifiable Design' trong trả lời trực tiếp dưới áp lực cao.",
                                "Nghe bắt chính xác các cụm 'I'd take issue with the premise...', 'conflating A with B muddies the waters', và cấu trúc song hành ở câu chốt.",
                            ],
                            "introduction": "Bước sát trước bài Capstone cuối khóa, bạn luyện nghe thử thách giao tiếp thực chiến bậc cao nhất của C1: đối diện với phóng viên hoặc thành viên hội đồng cố tình đặt câu hỏi gài bẫy nhằm ép bạn nhận lỗi hoặc chọn một trong hai phương án đều bất lợi.",
                            "listening": _c1_listening(
                                scenario="Họp báo công bố Khung Đánh giá Năng lực Tuyển sinh Đại học mới, nơi Trưởng ban Cải cách (TS. Sterling) trả lời hai câu hỏi chất vấn gay gắt.",
                                transcript=(
                                    "Journalist 1: Dr. Sterling, by adding structured portfolio interviews alongside national exam scores, why has the admissions board decided to dilute academic rigor in favor of subjective storytelling?\n"
                                    "Dr. Sterling: I'd take issue with the premise embedded in that question, Martin. Conflating multi-measure assessment with diluted rigor muddies the waters. Under the revised framework, every shortlisted applicant must still clear the ninetieth-percentile quantitative and literacy threshold before interviews are even scored. What the structured viva adds is a safeguard against coaching inflation—verifying that candidates can unpack unfamiliar problems independently rather than reciting memorized templates.\n"
                                    "Journalist 2: Still, wealthy urban schools will coach students for viva interviews too. Ultimately, do you prioritize rural equity or world-class research standards?\n"
                                    "Dr. Sterling: Framing rural equity and research excellence as mutually exclusive is analytically reductive. Three years of blind pilot tracking across twelve faculties show that high-threshold rural admits admitted via problem-solving vivas outperformed rote-coached peers in third-year laboratory research. Durable academic excellence is sustained not through single-test bottlenecks, nor through lowered benchmarks, but through assessment tasks that measure genuine intellectual adaptability."
                                ),
                                transcript_vi=(
                                    "Phóng viên 1: Thưa Tiến sĩ Sterling, bằng việc bổ sung phỏng vấn hồ sơ năng lực có cấu trúc bên cạnh điểm thi quốc gia, vì sao hội đồng tuyển sinh lại quyết định pha loãng tính nghiêm cẩn học thuật để chạy theo lối kể chuyện cảm tính?\n"
                                    "Tiến sĩ Sterling: Tôi xin phản biện lại tiền đề nằm sẵn trong câu hỏi đó, Martin. Đánh đồng việc đánh giá đa thước đo với sự pha loãng tính nghiêm cẩn chỉ làm vấn đề trở nên nhập nhằng. Theo khung cải cách, mọi ứng viên lọt vào vòng xét duyệt vẫn bắt buộc phải vượt qua ngưỡng phân vị thứ 90 về định lượng và đọc hiểu trước khi phần phỏng vấn được chấm điểm. Điều mà buổi vấn đáp có cấu trúc bổ sung chính là một chốt bảo vệ chống lại lạm phát luyện thi—nhằm kiểm chứng rằng thí sinh có thể tự mình bóc tách các bài toán lạ thay vì đọc thuộc lòng văn mẫu.\n"
                                    "Phóng viên 2: Dù vậy, các trường giàu ở thành phố rồi cũng sẽ luyện gà cho phỏng vấn vấn đáp thôi. Rốt cuộc thì bà ưu tiên công bằng cho nông thôn hay tiêu chuẩn nghiên cứu đẳng cấp thế giới?\n"
                                    "Tiến sĩ Sterling: Đặt công bằng cho nông thôn và sự xuất sắc nghiên cứu vào thế loại trừ lẫn nhau là lối phân tích quy giản thô thiển. Ba năm theo dõi thí điểm mù trên mười hai khoa cho thấy nhóm thí sinh nông thôn đạt ngưỡng cao được tuyển qua vấn đáp giải quyết vấn đề thực tế đã đạt thành tích nghiên cứu phòng thí nghiệm năm thứ ba vượt trội hơn nhóm chỉ học vẹt luyện thi. Sự xuất sắc học thuật bền vững được duy trì không phải qua nút thắt của một bài thi duy nhất, cũng không phải qua việc hạ thấp chuẩn mực, mà qua những nhiệm vụ đánh giá đo lường đúng khả năng thích ứng trí tuệ thực chất."
                                ),
                                key_expressions=[
                                    "I'd take issue with the premise embedded in that question (mẫu câu mở đầu tháo bẫy tiền đề chuẩn mực)",
                                    "Conflating [A] with [B] muddies the waters (chỉ rõ hành vi đánh đồng khái niệm gây nhiễu)",
                                    "Framing [A] and [B] as mutually exclusive is analytically reductive (hóa giải bẫy nhị nguyên giả tạo)",
                                    "not through single-test bottlenecks, nor through lowered benchmarks, but through... (phép song hành 3 vế chốt lập trường)",
                                ],
                                listening_strategy="Nhận diện 2 chiếc bẫy: Phóng viên 1 gài tiền đề 'dilute academic rigor' -> TS. Sterling tháo bằng dữ kiện '90th-percentile threshold remains mandatory'. Phóng viên 2 gài bẫy 'equity OR standards?' -> TS. Sterling bác bỏ lưỡng phân giả bằng số liệu theo dõi sinh viên năm thứ ba.",
                            ),
                            "guided_practice": {
                                "title": "Giải phẫu 2 pha hóa giải chất vấn của TS. Sterling",
                                "steps": [
                                    "Dữ kiện định lượng nào của TS. Sterling bác bỏ hoàn toàn cáo buộc 'hạ chuẩn học thuật để lấy kể chuyện cảm tính'?",
                                    "Số liệu thực nghiệm 3 năm ở lượt đáp thứ hai chứng minh điều gì về mối quan hệ giữa 'rural equity' và 'research standards'?",
                                ],
                                "worked_example": "Trap 1 refuted by mandatory 90th-percentile floor; Trap 2 refuted by 3-year blind lab outcomes showing problem-solving admits outperformed rote-coached peers.",
                            },
                            "independent_practice": {
                                "title": "Thu âm trả lời 2 câu hỏi chất vấn gài bẫy liên tiếp (90 giây)",
                                "task": "Nhờ bạn học hoặc tự đọc 2 câu hỏi chất vấn gài bẫy trong ngành của bạn, sau đó ghi âm phần trả lời 90 giây sử dụng 'I'd take issue with the premise...', 'muddies the waters', 'analytically reductive', và kết bằng 'not through..., nor through..., but through...'.",
                                "self_check": [
                                    "Giọng nói bình tĩnh, tốc độ vừa phải, không nổi nóng phòng thủ.",
                                    "Cung cấp bằng chứng/cơ chế cụ thể ngay sau câu tháo tiền đề.",
                                ],
                            },
                            "summary": [
                                "Làm chủ phiên Q&A áp lực cao bậc C1 đòi hỏi nhận ra cấu trúc logic ẩn của câu hỏi trước khi trả lời nội dung.",
                            ],
                            "knowledge_connection": {
                                "previous": "Đưa toàn bộ từ vựng Bài 10.1 và cú pháp Bài 10.2 vào tình huống đối thoại trực tiếp.",
                                "next": "Bước vào Bài 10.5 — Bài Tổng kết Capstone CEFR C1 (Đề án Phân tích Tổng hợp & Thuyết trình Bảo vệ).",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U10.4] Tiến sĩ Sterling bác bỏ cáo buộc 'pha loãng tính nghiêm cẩn học thuật' của Phóng viên 1 bằng quy định cụ thể nào trong khung tuyển sinh mới?",
                                [
                                    "Mọi ứng viên vào vòng xét duyệt vẫn bắt buộc phải vượt ngưỡng phân vị thứ 90 về định lượng và đọc hiểu trước khi phần phỏng vấn được tính điểm.",
                                    "Ngưỡng điểm thi quốc gia đã bị nhà trường bãi bỏ hoàn toàn để thay thế duy nhất bằng bài luận tự thuật cá nhân.",
                                    "Chỉ những thí sinh theo học tại các trường trung học thành phố mới phải vượt qua bài thi định lượng và đọc hiểu chuẩn hóa.",
                                    "Buổi phỏng vấn tuyển sinh chỉ xoay quanh hoạt động ngoại khóa và sở thích cá nhân chứ không đánh giá năng lực giải quyết bài toán mới.",
                                ],
                                "Mọi ứng viên vào vòng xét duyệt vẫn bắt buộc phải vượt ngưỡng phân vị thứ 90 về định lượng và đọc hiểu trước khi phần phỏng vấn được tính điểm.",
                                "TS. Sterling nêu rõ: 'every shortlisted applicant must still clear the ninetieth-percentile quantitative and literacy threshold before interviews are even scored.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[C1 U10.4] Mục đích thực sự của buổi vấn đáp giải quyết bài toán lạ ('structured viva') theo Tiến sĩ Sterling là gì?",
                                [
                                    "Làm chốt bảo vệ chống lạm phát luyện thi, kiểm chứng thí sinh có khả năng tự bóc tách vấn đề mới thay vì học thuộc văn mẫu.",
                                    "Tạo điều kiện để các trung tâm luyện thi tư nhân ở các đô thị lớn mở rộng giáo trình mẫu và tăng doanh thu hằng năm.",
                                    "Thay thế hoàn toàn yêu cầu thực hành phòng thí nghiệm bắt buộc đối với sinh viên khoa học ở năm thứ ba đại học.",
                                    "Thu gọn số lượng khoa tham gia chương trình theo dõi kết quả học tập dài hạn xuống chỉ còn hai khoa kỹ thuật.",
                                ],
                                "Làm chốt bảo vệ chống lạm phát luyện thi, kiểm chứng thí sinh có khả năng tự bóc tách vấn đề mới thay vì học thuộc văn mẫu.",
                                "Bà dùng Wh-cleft giải thích: 'What the structured viva adds is a safeguard against coaching inflation—verifying that candidates can unpack unfamiliar problems independently...'.",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[C1 U10.4] Đúng hay Sai: Khi Phóng viên 2 ép chọn giữa 'công bằng nông thôn' hoặc 'tiêu chuẩn nghiên cứu', Tiến sĩ Sterling chấp nhận rằng trường đại học buộc phải hy sinh một phần chất lượng nghiên cứu để đạt công bằng.",
                                False,
                                "Sai — bà bác bỏ lưỡng phân giả tạo đó là 'analytically reductive' và dẫn số liệu thí điểm mù 3 năm cho thấy nhóm sinh viên nông thôn qua vòng vấn đáp giải bài toán đạt kết quả nghiên cứu phòng lab năm 3 vượt trội hơn nhóm học vẹt.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-c1-u10-l5-c1-capstone-proposal-presentation",
                        "title": "Bài 10.5: Capstone CEFR C1 — Đề án Tổng hợp Chiến lược & Thuyết trình Bảo vệ Chuyên sâu",
                        "skill_focus": "writing",
                        "objective": "Hoàn thành Đề án Phân tích & Tổng hợp Chính sách chuẩn định hướng CEFR C1 (280–320 từ) tích hợp đa kỹ thuật cú pháp – diễn ngôn của toàn khóa, kèm bài Thuyết trình & Bảo vệ Q&A 3 phút.",
                        "estimated_minutes": 32,
                        "content": {
                            "learning_objectives": [
                                "Viết Đề án Phân tích 4 đoạn (280–320 từ) thể hiện sự làm chủ tự nhiên của cấp độ C1: định khung lại vấn đề, tổng hợp bằng chứng đa nguồn có rào đón, đề xuất cơ chế phân tầng kèm điều khoản ràng buộc, và kết tinh bằng phép song hành.",
                                "Thuyết trình bảo vệ đề án trong 3 phút và tháo gỡ tối thiểu 1 câu hỏi gài bẫy.",
                            ],
                            "introduction": "Chào mừng bạn đến với bài Capstone khép lại 50 bài học English C1! Ở cấp độ này, chất lượng bài viết không đo bằng việc nhồi nhét từ hiếm một cách gượng gạo, mà đo bằng độ sắc bén của trục phân tích, sự mượt mà của liên kết Given-to-New và khả năng điều khiển cú pháp nhấn mạnh đúng thời điểm.",
                            "grammar": [
                                {
                                    "title": "Tổng hợp 5 Trụ cột Cú pháp – Diễn ngôn Của Một Văn bản Capstone C1",
                                    "formula": "1. Reframing Focus (Cleft / Negative Inversion) -> 2. Thematic Synthesis ('Both... concur..., diverging over...' + Epistemic Hedging & Participles) -> 3. organic Shell-Noun Cohesion ('This asymmetry / Such calibration') -> 4. Normative/Contingent Safeguards (Mandative Subjunctive + 'contingent on / in lieu of') -> 5. Triadic Parallel Close ('not through A, nor through B, but through C')",
                                    "usage": "Dùng làm bảng kiểm tra kiến trúc (architectural blueprint) cho mọi bài luận học thuật, báo cáo tư vấn hoặc đề xuất điều hành cấp cao.",
                                    "examples": [
                                        "Seldom does a single metric capture institutional quality; what durable reform hinges on is aligning incentives with verifiable safeguards.",
                                    ],
                                    "common_mistakes": [
                                        "Mất cân đối thanh ghi: mở đầu rất trang trọng nhưng đoạn kết trượt về văn nói cảm tính hoặc dùng từ nối liệt kê máy móc.",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Thuyết trình Capstone 3 phút & Trả lời Chất vấn về Chiến lược Chuyển đổi Kỹ năng Lực lượng Lao động",
                                "scenario": "Bạn trình bày đề án cải tổ quỹ đào tạo nghề trước Hội đồng Kinh tế – Giáo dục, sau đó tháo gỡ câu hỏi chất vấn cho rằng 'gắn giải ngân với tỷ lệ có việc làm sẽ khiến các trường chỉ chọn học viên dễ đậu'.",
                                "sample_dialogue": [
                                    "Keynote Summary: Good afternoon. Public debate over mid-career reskilling frequently assumes that expanding free online course catalogs will automatically close industrial skill gaps. Convenient though that assumption is, it is credential credibility and unpaid study time, rather than content scarcity per se, that determine whether displaced workers transition successfully.",
                                    "Evidence Synthesis: Whereas self-paced video platforms posit low-cost scalability, longitudinal labor audits cast serious doubt on completion rates when workers study without employer co-design—an asymmetry corroborated across six manufacturing regions. Reconciling fiscal discipline with equitable access therefore requires co-funded micro-apprenticeships.",
                                    "Q&A Challenge: Won't making provider funding contingent on job placement simply incentivize schools to cherry-pick already employable applicants?",
                                    "Your Rebuttal: I'd take issue with the premise that outcome funding must rely on raw placement rates. Unadjusted metrics would indeed skew admissions; that is precisely why our charter stipulates that bonuses be weighted by baseline unemployment duration. Workforce resilience is built not through passive video libraries, nor through unverified attendance subsidies, but through employer-partnered training with risk-adjusted accountability.",
                                ],
                                "useful_phrases": [
                                    "It is [structural factor], rather than [surface assumption] per se, that determines...",
                                    "Reconciling [Goal A] with [Goal B] therefore requires...",
                                    "I'd take issue with the premise that [X] must rely on unadjusted metrics...",
                                    "Resilience is built not through [A], nor through [B], but through [C].",
                                ],
                                "pronunciation_focus": "Phân bổ tốc độ có chủ đích: nói tốc độ vừa phải ở phần dẫn chứng tổng hợp, chậm lại và tách nhịp rõ ở câu chẻ mở đầu và câu song hành 3 vế kết thúc để tạo dư âm thuyết phục.",
                            },
                            "writing": {
                                "prompt": "Viết Đề án Phân tích & Kiến nghị Chính sách Capstone C1 (280–320 từ) cho một bài toán phức tạp trong giáo dục đại học, y tế công, chuyển đổi năng lượng hoặc quản trị AI doanh nghiệp.",
                                "word_count_target": "280–320 từ",
                                "instructions": "Triển khai 4 đoạn mạch lạc (Định khung lại vấn đề -> Tổng hợp bằng chứng đa chiều & giới hạn -> Kiến trúc giải pháp & chốt bảo vệ có điều kiện -> Kết luận tổng hợp). Bắt buộc tích hợp tự nhiên tối thiểu 4 trong 5 trụ cột cú pháp C1 (Inversion/Clefting, Participle Clauses + Hedging, Shell-Noun Cohesion không dùng Firstly/Moreover, Mandative Subjunctive / Complex Prepositions, và Triadic Parallelism).",
                                "sample_answer": (
                                    "Municipal debates over worsening urban congestion routinely pit expanding ring-road capacity against imposing flat citywide driving bans. "
                                    "Politically familiar though both positions are, framing mobility policy around that binary is analytically reductive. "
                                    "It is peak-hour pricing distortion, rather than road width per se, that keeps arterials gridlocked even after costly highway expansions.\n\n"
                                    "Empirical transport scholarship underscores why single-lever remedies falter. "
                                    "Whereas civil-engineering forecasts once posited lasting relief from extra lanes, multi-decade telemetry casts decisive doubt on capacity-only builds, documenting how latent car trips refill widened corridors within thirty-six months. "
                                    "Conversely, abrupt congestion charges introduced without transit upgrades inflict a disproportionate burden on outer-suburb shift workers—a trade-off corroborated across four European capitals. "
                                    "Both literatures concur that unpriced road space breeds gridlock, diverging primarily over how revenues cushion lower-income commuters.\n\n"
                                    "Reconciling network efficiency with social equity requires sequenced, contingent implementation. "
                                    "Having expanded dedicated express-bus frequency along radial corridors for six months in advance, municipalities can phase in dynamic peak-only cordon pricing while leaving off-peak essential deliveries exempt. "
                                    "To prevent fiscal opacity, statutory charters must stipulate that net toll receipts be ring-fenced exclusively for fare caps and feeder-bus expansion, and that fee increases remain strictly contingent on audited reductions in corridor travel times.\n\n"
                                    "Seldom do durable urban reforms succeed by decree alone. "
                                    "Metropolitan livability is secured not through endless asphalt expansion, nor through regressive flat prohibitions, but through transparent pricing paired with visibly superior public transit. To safeguard equity from day one, peak-hour toll revenues should be legally ring-fenced for dedicated express bus corridors, shaded pedestrian links, and discounted off-peak freight windows for small local merchants. Only when commuters experience faster, more reliable daily journeys within the first six months will congestion reform earn durable public legitimacy across every socioeconomic district."
                                ),
                                "rubric": [
                                    "Điểm mạnh về Tư duy & Tổng hợp Bậc C1: Phá vỡ thế lưỡng phân bề mặt, đan chéo hai dòng bằng chứng thực nghiệm kèm biến số điều tiết và thiết kế lộ trình thực thi theo trình tự hợp lý; cần cải thiện nếu lập luận một chiều hoặc tóm tắt nguồn rời rạc.",
                                    "Điểm mạnh về Điều khiển Cú pháp Đa tầng: Vận dụng chính xác và tự nhiên Fronted Concession ('Politically familiar though...'), It-cleft, Thematic Synthesis ('Whereas... Both... concur, diverging...'), Perfect Participle ('Having expanded...'), Mandative Subjunctive ('stipulate that... be ring-fenced'), Negative Inversion ('Seldom do...') và Triadic Parallelism ('not through..., nor through..., but through...'); cần cải thiện nếu mắc lỗi dangling participle hoặc đảo ngữ sai.",
                                    "Điểm mạnh về Liên kết & Sắc thái Từ vựng: Mạch Given-to-New trôi chảy không cần 'Firstly/Moreover', từ vựng chính xác ('analytically reductive', 'disproportionate burden', 'fiscal opacity', 'strictly contingent on').",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm toán toàn diện 4 đoạn văn mẫu Capstone C1",
                                "steps": [
                                    "Xác định 7 cấu trúc ngữ pháp C1 khác nhau xuất hiện trong bài mẫu và kiểm tra xem có bất kỳ câu nào bị gượng ép hay rườm rà không.",
                                    "Chú ý trình tự nhân quả ở đoạn 3: 'Having expanded dedicated express-bus frequency... for six months in advance, municipalities can phase in...' — vì sao phải dùng Perfect Participle 'Having expanded' ở đây?",
                                ],
                                "worked_example": "'Having expanded... in advance' encodes policy sequencing syntactically: transit supply must improve BEFORE dynamic pricing begins.",
                            },
                            "independent_practice": {
                                "title": "Hoàn thành Đề án Capstone C1 (280–320 từ) & Bảo vệ 3 phút",
                                "task": "Viết Đề án Capstone C1 (280–320 từ) cho chủ đề tự chọn, đối chiếu kỹ từng mục trong rubric để tự nhận diện điểm mạnh và điểm cần tinh chỉnh, sau đó ghi âm bài thuyết trình bảo vệ 3 phút.",
                                "self_check": [
                                    "Đạt 280–320 từ, 0 từ nối liệt kê máy móc ('Firstly, Secondly, Moreover, Furthermore').",
                                    "Tích hợp tự nhiên ít nhất 4 trụ cột cú pháp C1 không lỗi chủ ngữ treo hay hòa hợp chủ – vị.",
                                ],
                            },
                            "summary": [
                                "Chúc mừng bạn đã hoàn thành trọn vẹn 50 bài học của Giáo trình Mẫu English C1 (Advanced)! Hãy hoàn thành Unit 10 Assessment, Module 5 Assessment và Final Assessment CEFR C1 để kiểm chứng chuẩn đầu ra trước khi chinh phục đỉnh cao C2 (Proficiency).",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết tinh toàn bộ 10 Unit của English C1 thành năng lực học thuật và điều hành tự chủ.",
                                "next": "Hoàn thành Final Assessment C1 (12 câu) để bước sang English C2 — Tinh thông Ngôn ngữ, Sắc thái Tu từ, Châm biếm – Ẩn ý & Phê bình Văn học – Triết học.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[C1 U10.5] Câu nào dưới đây kết hợp chuẩn xác Đảo ngữ phủ định, Mandative Subjunctive và Từ vựng chính sách C1?",
                                [
                                    "Under no circumstances should congestion pricing launch before statutes stipulate that net revenues be ring-fenced for public transit.",
                                    "Under no circumstances congestion pricing should launch before statutes stipulate that net revenues are ring-fenced.",
                                    "Not only congestion pricing launched, but statutes stipulated revenues don't be wasted.",
                                    "Only after statutes stipulates revenues be ring-fenced congestion pricing will launch.",
                                ],
                                "Under no circumstances should congestion pricing launch before statutes stipulate that net revenues be ring-fenced for public transit.",
                                "Đảo ngữ chuẩn 'Under no circumstances should + S + V-bare' kết hợp hoàn hảo với Mandative Subjunctive bị động 'stipulate that net revenues be ring-fenced'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[C1 U10.5] Điền cụm động từ thành ngữ (3 từ, mang nghĩa 'bày tỏ bất đồng và phản biện trực tiếp một tiền đề'): 'While endorsing the study's sample size, several panelists ___ ___ ___ its reductive definition of productivity.'",
                                ["took issue with", "take issue with"],
                                "'take/took issue with [a premise/definition]' = phản biện trực tiếp một giả định hay định nghĩa cụ thể.",
                                hint="take/took + danh từ 5 chữ cái + with",
                            ),
                            _order(
                                "[C1 U10.5] Sắp xếp các cụm thành câu kết Capstone dùng Phép Song hành 3 Vế chuẩn C1:",
                                ["Urban mobility", "is transformed", "not through wider highways,", "nor through flat bans,", "but through sequenced", "transit investment."],
                                "'not through A, nor through B, but through C' tạo nhịp kết luận cân đối, súc tích và giàu sức thuyết phục.",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[C1 Unit 10 Assessment] Chọn phương án phản hồi chuẩn C1 nhất khi bị đặt câu hỏi ép chọn nhị nguyên giả tạo ('Do you care about fiscal discipline or student welfare?'):",
                        [
                            "Framing fiscal discipline and student welfare as mutually exclusive is analytically reductive; preventive mental-health advising actively lowers costly dropout rates.",
                            "Obviously we prioritize student mental-health welfare above everything else and completely reject strict fiscal discipline.",
                            "That question simply begs the question of whether university students spend too much public money on campus services.",
                            "Personal ideological opinions are germane with neither annual university budgets or long-term student dropout prevention.",
                        ],
                        "Framing fiscal discipline and student welfare as mutually exclusive is analytically reductive; preventive mental-health advising actively lowers costly dropout rates.",
                        "Bác bỏ bẫy nhị nguyên là 'analytically reductive' và chứng minh hai mục tiêu bổ trợ trực tiếp cho nhau.",
                    ),
                    _fill(
                        "[C1 Unit 10 Assessment] Điền giới từ đúng đi kèm tính từ 'germane': 'Tangential anecdotes about the 1990s are scarcely germane ___ today's cybersecurity audit.'",
                        ["to"],
                        "Cấu trúc cố định: 'germane to + Noun phrase' = liên quan thiết thực tới trọng tâm.",
                        hint="Giới từ 2 chữ cái",
                    ),
                    _tf(
                        "[C1 Unit 10 Assessment] Đúng hay Sai: Câu 'Trust is restored not through vague apologies, nor hiding audit logs, but that vendors offer recourse.' đạt chuẩn phép song hành ngữ pháp C1.",
                        False,
                        "Sai — câu bị gãy song hành nghiêm trọng vì trộn lẫn 3 cấu trúc khác nhau ('through + Noun', 'V-ing', 'that-clause'); phải sửa thành 'not through vague apologies, nor through hidden audit logs, but through enforceable recourse'.",
                    ),
                    _order(
                        "[C1 Unit 10 Assessment] Sắp xếp các cụm thành câu cảnh báo đánh đồng khái niệm:",
                        ["Conflating", "diagnostic decision support", "with autonomous prescribing", "only muddies", "the waters."],
                        "'Conflating A with B only muddies the waters' là mẫu câu C1 sắc gọn để tách bạch hai khái niệm bị cố tình trộn lẫn.",
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[C1 Module 5 Assessment] Chọn câu sử dụng động từ dẫn nguồn và cú pháp tổng hợp chuẩn C1 nhất:",
                [
                    "Both longitudinal panels concur on initial screening gains, diverging primarily over whether cash vouchers sustain daily habits.",
                    "Both longitudinal medical panels posit about initial screening gains, while converging from long-term daily health habits.",
                    "Whereas longitudinal Trial A concurs Trial B on attendance rates, both panels cast doubts in long-term daily habit formation.",
                    "Both longitudinal panels take an issue with converging on initial screening gains and daily behavioral adherence.",
                ],
                "Both longitudinal panels concur on initial screening gains, diverging primarily over whether cash vouchers sustain daily habits.",
                "Kết hợp chuẩn xác 'concur on X, diverging primarily over whether...' để tổng hợp vùng đồng thuận và điểm phân kỳ.",
            ),
            _mcq(
                "[C1 Module 5 Assessment] Chọn phương án hoàn thành đúng phép song hành: 'Resilient supply chains emerge not by hoarding twelve-month inventories, nor by pursuing costly autarky, ___ by standardizing interchangeable specs across independent hubs.'",
                ["but", "and", "or", "yet so"],
                "but",
                "Khung song hành ba nhánh chuẩn: 'not by V-ing A, nor by V-ing B, but by V-ing C'.",
            ),
            _fill(
                "[C1 Module 5 Assessment] Điền tính từ C1 mang nghĩa 'quy giản, đơn giản hóa thô thiển một hiện tượng đa nguyên nhân': 'Reducing a complex demographic shift to a single tax policy is analytically ___.'",
                ["reductive"],
                "'analytically reductive' = quy giản một cách thô thiển về mặt phân tích.",
                hint="Tính từ 9 chữ cái bắt đầu bằng 'reduct...'",
            ),
            _tf(
                "[C1 Module 5 Assessment] Đúng hay Sai: Khi tháo gỡ một câu hỏi gài bẫy (loaded question), chiến lược hiệu quả bậc C1 là gọi tên và bác bỏ tiền đề ngầm bằng bằng chứng xác thực thay vì lặp lại cụm từ vu khống trong thế phòng thủ nóng nảy.",
                True,
                "Đúng — bóc tách tiền đề ngầm ('take issue with the premise underlying that question') giúp vô hiệu hóa bẫy logic một cách điềm tĩnh và thuyết phục.",
            ),
        ],
    }
]


EN_C1_FINAL_ASSESSMENT: list[dict] = [
    # Q1 — Unit 1: Negative / Restrictive Inversion
    _mcq(
        "[C1 Final Q1 — Unit 1] Chọn cấu trúc đảo ngữ đúng chuẩn ngữ pháp trang trọng C1: 'Under no circumstances ___ confidential clinical trial identifiers be transmitted over unencrypted networks.'",
        ["should", "they should", "must they to", "do"],
        "should",
        "Cụm phủ định 'Under no circumstances' đứng đầu câu bắt buộc đảo trợ động từ khuyết thiếu 'should' lên trước chủ ngữ.",
        "grammar_practice",
    ),
    # Q2 — Unit 1: Delayed Inversion with Only after
    _mcq(
        "[C1 Final Q2 — Unit 1] Chọn câu đặt ĐÚNG vị trí đảo ngữ với 'Only after':",
        [
            "Only after the regional pilot met all safety thresholds did the ministry authorize nationwide deployment.",
            "Only after did the regional pilot meet all safety thresholds, the ministry authorized deployment.",
            "Only after the regional pilot met all safety thresholds the ministry did authorize deployment.",
            "No sooner had the regional pilot met safety thresholds when the ministry authorized deployment.",
        ],
        "Only after the regional pilot met all safety thresholds did the ministry authorize nationwide deployment.",
        "Mệnh đề phụ sau 'Only after' giữ nguyên S+V, phép đảo trợ động từ chỉ xảy ra ở mệnh đề chính ('did the ministry authorize').",
        "grammar_practice",
    ),
    # Q3 — Unit 2: Clefting & Focus Vocabulary
    _fill(
        "[C1 Final Q3 — Unit 2] Điền đại từ mở đầu câu chẻ Wh-cleft: '___ eighteen months of exit interviews underscored was that unclear decision rights—not base pay—drove senior attrition.'",
        ["What", "what"],
        "Mệnh đề danh ngữ 'What eighteen months of exit interviews underscored' làm chủ ngữ của câu chẻ Wh-cleft.",
        hint="Đại từ 4 chữ cái mở đầu Pseudo-cleft",
    ),
    # Q4 — Unit 3: Perfect Passive Participle
    _mcq(
        "[C1 Final Q4 — Unit 3] Chọn cụm phân từ hoàn thành bị động đúng và đồng chủ ngữ: '___ thoroughly reviewed by independent legal counsel, the cross-border data charter was finally ratified.'",
        ["Having been", "Having", "Being have", "With having"],
        "Having been",
        "Chủ ngữ 'the cross-border data charter' ĐƯỢC rà soát xong trước khi phê chuẩn -> Perfect Passive Participle: 'Having been (+ V3)'.",
        "grammar_practice",
    ),
    # Q5 — Unit 4: Advanced Concession & Negative Escalation
    _mcq(
        "[C1 Final Q5 — Unit 4] Chọn câu kết hợp chuẩn xác đảo tính từ nhượng bộ và phủ định tăng cấp C1:",
        [
            "Impressive though ten-million-row dashboards appear, passive pings can scarcely reveal who is excluded, much less correct sampling skew.",
            "Impressive although ten-million-row dashboards appear, passive pings can correct skew, much less reveal exclusions.",
            "For all ten-million-row dashboards appear impressive, passive pings deny sampling skew.",
            "Notwithstanding passive pings are impressive, they refute their own omissions.",
        ],
        "Impressive though ten-million-row dashboards appear, passive pings can scarcely reveal who is excluded, much less correct sampling skew.",
        "Đảo tính từ dùng 'though' (không dùng 'although'), kết hợp 'scarcely [việc cơ bản], much less [việc khó hơn]' chuẩn logic.",
        "grammar_practice",
    ),
    # Q6 — Unit 5: Shell-Noun Cohesion & Vocabulary
    _mcq(
        "[C1 Final Q6 — Unit 5] Chọn động từ đúng (làm trầm trọng thêm vấn đề có sẵn, tránh nhầm với 'phóng đại lời nói'): 'Blanket bans on generative tools risk ___ disparities between transparent students and covert users.'",
        ["exacerbating", "exaggerating", "reconciling", "proliferating"],
        "exacerbating",
        "'exacerbate disparities' = làm trầm trọng thêm sự bất bình đẳng thực tế.",
        "vocabulary_practice",
    ),
    # Q7 — Unit 6: Complex Prepositions & Executive Conditions
    _fill(
        "[C1 Final Q7 — Unit 6] Điền cụm 3 từ mang nghĩa 'thay thế ngang giá cho': 'The contractor posted an irrevocable bank performance bond ___ ___ ___ half the cash retention.'",
        ["in lieu of"],
        "'in lieu of' (= thay thế cho) là cụm giới từ phức chuẩn mực trong hợp đồng và đề xuất điều hành C1.",
        hint="3 từ: in l___ of",
    ),
    # Q8 — Unit 7: Putative Should & Mandative Subjunctive
    _mcq(
        "[C1 Final Q8 — Unit 7] Chọn câu sử dụng đúng Mandative Subjunctive ở dạng phủ định bị động:",
        [
            "The oversight statute stipulates that dismissed eviction filings not be incorporated into tenant-scoring algorithms.",
            "The oversight statute stipulates that dismissed eviction filings do not be incorporated into algorithms.",
            "The oversight statute stipulates that dismissed eviction filings are not been incorporated into algorithms.",
            "The oversight statute stipulates dismissed eviction filings not incorporating into algorithms.",
        ],
        "The oversight statute stipulates that dismissed eviction filings not be incorporated into tenant-scoring algorithms.",
        "Sau 'stipulates that', phủ định bị động dùng 'not be + V3' mà không mượn trợ động từ 'do/does'.",
        "grammar_practice",
    ),
    # Q9 — Unit 8: Future-in-the-Past & Macro Vocabulary
    _tf(
        "[C1 Final Q9 — Unit 8] Đúng hay Sai: Câu 'Regional grants that were to have reversed outward migration failed to alter the town's demographic trajectory.' sử dụng cấu trúc 'were to have reversed' để chỉ một mục tiêu quá khứ đã KHÔNG đạt được trên thực tế.",
        True,
        "Đúng — 'was/were to have + V3' chuyên diễn đạt kế hoạch/kỳ vọng trong quá khứ đã không thành hiện thực.",
    ),
    # Q10 — Unit 9: Multi-Source Synthesis
    _order(
        "[C1 Final Q10 — Unit 9] Sắp xếp các cụm thành câu tổng hợp đa nguồn chuẩn C1:",
        ["Whereas call-center trials", "posited uniform gains,", "engineering audits", "cast doubt on", "unstructured remote", "workflows."],
        "Đan chéo hai dòng nghiên cứu bằng 'Whereas...' kết hợp hai động từ dẫn nguồn C1 'posited' và 'cast doubt on'.",
    ),
    # Q11 — Unit 10: Clausal Parallelism & Loaded Q&A
    _mcq(
        "[C1 Final Q11 — Unit 10] Chọn câu kết thúc bài phát biểu đạt chuẩn Phép Song hành 3 Vế (Triadic Parallelism):",
        [
            "Academic excellence is sustained not through single-exam bottlenecks, nor through lowered thresholds, but through assessments of genuine adaptability.",
            "Academic excellence is sustained not through single-exam bottlenecks, nor lowering thresholds, but that assessments test adaptability.",
            "Not single-exam bottlenecks, nor through lowered thresholds, or assessing adaptability sustains excellence.",
            "Academic excellence is sustained neither through bottlenecks, nor lowered thresholds, and assessments.",
        ],
        "Academic excellence is sustained not through single-exam bottlenecks, nor through lowered thresholds, but through assessments of genuine adaptability.",
        "Ba nhánh 'not through + Noun phrase, nor through + Noun phrase, but through + Noun phrase' song hành hoàn hảo.",
        "grammar_practice",
    ),
    # Q12 — Integrated C1 Long-Form Reading & Implicature
    _mcq(
        "[C1 Final Q12 — Đọc hiểu Tổng hợp] Đọc đoạn trích C1 sau và chọn nhận định đúng nhất: 'For all the acclaim surrounding corporate wellness apps, offering meditation subscriptions while leaving chronic understaffing untouched confuses symptom relief with structural prevention. Helpful though mindfulness tools may be for mild daily stress, they can scarcely offset sixty-hour shift rotations, much less halt burnout-driven attrition. Genuine organizational care is demonstrated not through subsidized phone apps, but through workload ceilings commensurate with human recovery.' — Lập trường cốt lõi của tác giả là gì?",
        [
            "Ứng dụng thiền có thể hỗ trợ giảm căng thẳng nhẹ, nhưng không thể thay thế cải cách cấu trúc như thiết lập trần khối lượng công việc tương xứng với khả năng phục hồi khi nhân sự bị thiếu hụt kinh niên.",
            "Các doanh nghiệp nên cấm hoàn toàn nhân viên sử dụng ứng dụng thiền định và chăm sóc sức khỏe tinh thần trên điện thoại vì chúng gây phân tâm trong ca làm việc.",
            "Các ứng dụng thiền định được doanh nghiệp tài trợ hoàn toàn đủ sức chấm dứt tình trạng nghỉ việc do kiệt sức ngay cả khi lịch trực kéo dài sáu mươi giờ mỗi tuần.",
            "Tình trạng thiếu hụt nhân sự kinh niên và cường độ ca trực cao hoàn toàn không có mối liên hệ nhân quả nào với tỷ lệ nghỉ việc do kiệt sức của nhân viên.",
        ],
        "Ứng dụng thiền có thể hỗ trợ giảm căng thẳng nhẹ, nhưng không thể thay thế cải cách cấu trúc như thiết lập trần khối lượng công việc tương xứng với khả năng phục hồi khi nhân sự bị thiếu hụt kinh niên.",
        "Đoạn văn công nhận giá trị giới hạn ('Helpful though mindfulness tools may be for mild daily stress') rồi dùng 'scarcely... much less...' và 'not through..., but through...' để chốt giải pháp cấu trúc ('workload ceilings commensurate with human recovery').",
        "reading_comprehension",
    ),
]
