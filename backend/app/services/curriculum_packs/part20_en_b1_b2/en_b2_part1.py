"""English B2 Master Curriculum — Part 1 (Modules 1-2, Units 1-4, 20 full lessons).

CEFR B2 Upper-Intermediate — Modules 1 & 2:
- Module 1: Executive Communication & Workplace Leadership (Unit 1: Register & Advanced Future/Perfect Contrasts;
  Unit 2: Workplace Challenges & Past Modals of Deduction/Criticism, preserves `en-b2-l02-past-modals-deduction`)
- Module 2: Social Issues & Digital Society (Unit 3: Social Policy & Advanced/Causative Passive;
  Unit 4: AI Ethics, Digital Transformation & Reporting Verbs)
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


def _b2_listening(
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
        speed_hint="Nghe 1.0x ngay lần đầu để làm quen tốc độ thảo luận chuẩn B2, kiểm tra lại chi tiết bằng 0.9x nếu cần.",
    )


EN_B2_MODULES_1_2: list[dict] = [
    # =========================================================================
    # MODULE 1: EXECUTIVE COMMUNICATION & WORKPLACE LEADERSHIP (UNITS 1–2)
    # =========================================================================
    {
        "title": "Chương 1: Giao tiếp Chuyên sâu & Năng lực Lãnh đạo Công sở",
        "description": "Nâng cấp từ giao tiếp B1 lên điều phối chiến lược bậc B2: kiểm soát sắc thái trang trọng (register), dự báo cột mốc bằng Future Perfect & Future Continuous, và phân tích sự cố quá khứ bằng Past Modals (must have / can't have / should have / needn't have).",
        "objectives": [
            "Sử dụng chính xác Future Continuous (will be + V-ing) và Future Perfect (will have + V3) để báo cáo lộ trình và mốc bàn giao chiến lược.",
            "Suy luận nguyên nhân sự cố quá khứ và đưa phản hồi lãnh đạo tinh tế bằng Past Modals (must have, can't have, might have, should have, needn't have).",
            "Phân biệt văn phong trang trọng (formal) và bán trang trọng (semi-formal), viết báo cáo điều hành và bài phân tích sự cố chuẩn CEFR B2.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 1: PROFESSIONAL COMMUNICATION, REGISTER & STAKEHOLDER ALIGNMENT
            # -----------------------------------------------------------------
            {
                "title": "Unit 1: Professional Communication, Register & Stakeholder Alignment",
                "description": "Từ vựng quản trị các bên liên quan – văn phong (register) và làm chủ Future Continuous vs. Future Perfect cùng sắc thái câu hỏi gián tiếp trang trọng.",
                "lessons": [
                    {
                        "slug": "en-b2-u1-l1-stakeholder-register-vocab",
                        "title": "Bài 1.1: Giao tiếp Chiến lược, Các bên Liên quan & Sắc thái Văn phong (Register)",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chuẩn xác từ vựng quản trị chiến lược bậc B2 (stakeholder, align on, transparent, feasibility, diplomatic) và chuyển đổi cụm thân mật sang trang trọng.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Sử dụng chính xác thuật ngữ giao tiếp điều hành: stakeholder, align on priorities, feasibility, transparent, diplomatic.",
                                "Chuyển đổi tự nhiên giữa văn phong thân mật (informal: find out, fix, talk about) và trang trọng (formal: ascertain/investigate, resolve, address).",
                            ],
                            "introduction": "Điểm khác biệt rõ nhất giữa người nói B1 và B2 ở môi trường quốc tế là 'Register' (kiểm soát sắc thái trang trọng – lịch thiệp). Khi gửi báo cáo cho ban giám đốc hoặc đối tác, bạn cần nói 'assess the feasibility' (đánh giá tính khả thi) và 'align stakeholders' (đồng bộ các bên liên quan) thay vì những cụm quá đời thường.",
                            "vocabulary": [
                                {
                                    "word": "stakeholder",
                                    "reading": "/ˈsteɪkˌhoʊl.dɚ/",
                                    "pos": "noun",
                                    "meaning": "bên liên quan (những người/nhóm chịu ảnh hưởng hoặc có quyền lợi trong một dự án/quyết định)",
                                    "example": "Before altering the release schedule, we must consult all key stakeholders.",
                                    "example_vi": "Trước khi điều chỉnh lịch phát hành, chúng ta phải tham vấn toàn bộ các bên liên quan chủ chốt.",
                                    "collocations": ["key stakeholders", "stakeholder alignment", "consult stakeholders"],
                                    "context": "Rộng hơn 'shareholder' (cổ đông tài chính): stakeholder bao gồm khách hàng, nhân viên, đối tác, cộng đồng.",
                                    "common_mistake": "Nhầm 'stakeholder' (các bên liên quan nói chung) với 'shareholder' (chỉ cổ đông nắm cổ phần).",
                                    "confusable_with": "shareholder (/ˈʃerˌhoʊl.dɚ/ — cổ đông công ty)",
                                },
                                {
                                    "word": "feasibility",
                                    "reading": "/ˌfiː.zəˈbɪl.ə.ti/",
                                    "pos": "noun (uncountable)",
                                    "meaning": "tính khả thi (có thể thực hiện được về kỹ thuật, tài chính và thời gian)",
                                    "example": "The engineering lead is assessing the technical feasibility of launching by Q3.",
                                    "example_vi": "Trưởng nhóm kỹ thuật đang đánh giá tính khả thi kỹ thuật của việc ra mắt vào quý 3.",
                                    "collocations": ["assess feasibility", "feasibility study", "economically feasible"],
                                    "context": "Tính từ là 'feasible' (/ˈfiː.zə.bəl/) — nâng cấp học thuật của 'possible / practical'.",
                                    "common_mistake": "Dùng nhầm tính từ 'feasible' ở vị trí danh từ ('check the feasible' -> ✓ 'assess the feasibility').",
                                },
                                {
                                    "word": "transparent / transparency",
                                    "reading": "/trænˈsper.ənt/ — /trænˈsper.ən.si/",
                                    "pos": "adjective / noun",
                                    "meaning": "minh bạch, rõ ràng, không giấu giếm / sự minh bạch",
                                    "example": "Being transparent about project risks early builds far stronger client trust.",
                                    "example_vi": "Minh bạch sớm về các rủi ro dự án giúp xây dựng niềm tin khách hàng vững chắc hơn nhiều.",
                                    "collocations": ["be transparent about...", "transparent process", "financial transparency"],
                                    "context": "Đi với giới từ 'about' ('transparent about pricing/risks').",
                                    "common_mistake": "Dùng sai giới từ 'transparent for risks' -> ✓ 'transparent about risks'.",
                                },
                                {
                                    "word": "align on / alignment",
                                    "reading": "/əˈlaɪn ɑːn/ — /əˈlaɪn.mənt/",
                                    "pos": "verb phrase / noun",
                                    "meaning": "thống nhất đồng bộ về (mục tiêu, tiêu chí, kỳ vọng)",
                                    "example": "Let's use the first ten minutes to align on our Q4 success metrics.",
                                    "example_vi": "Hãy dùng mười phút đầu để thống nhất các chỉ số thành công của quý 4.",
                                    "collocations": ["align on goals", "in alignment with", "misalignment"],
                                    "context": "Chữ 'g' trong 'align' là ÂM CÂM: đọc /əˈlaɪn/.",
                                    "common_mistake": "Phát âm nhầm âm /ɡ/ trong 'align' hoặc nhầm 'misalignment' (lệch pha mục tiêu).",
                                },
                                {
                                    "word": "diplomatic / tactful",
                                    "reading": "/ˌdɪp.ləˈmæt.ɪk/ — /ˈtækt.fəl/",
                                    "pos": "adjective",
                                    "meaning": "khéo léo, tinh tế, mang tính ngoại giao khi xử lý vấn đề nhạy cảm",
                                    "example": "Giving critical feedback requires a diplomatic tone that focuses on solutions rather than blame.",
                                    "example_vi": "Đưa ra góp ý phê bình đòi hỏi giọng điệu khéo léo tập trung vào giải pháp thay vì đổ lỗi.",
                                    "collocations": ["a diplomatic approach", "tactful response", "phrase something diplomatically"],
                                    "context": "Trái nghĩa là 'blunt' (thẳng tuột, thiếu tế nhị).",
                                    "common_mistake": "Nhầm 'diplomatic' (khéo léo ứng xử) với 'diploma' (văn bằng).",
                                },
                            ],
                            "guided_practice": {
                                "title": "Chuyển đổi nhanh Informal (B1) -> Formal Register (B2)",
                                "steps": [
                                    "find out why -> investigate the root cause / ascertain why.",
                                    "check if it can work -> assess the feasibility.",
                                    "make sure everyone agrees -> align all key stakeholders.",
                                    "say it nicely -> phrase the feedback diplomatically.",
                                ],
                                "worked_example": "We need to check if this works and tell clients honestly -> We need to assess the feasibility of this plan and remain transparent with our clients.",
                            },
                            "independent_practice": {
                                "title": "Nâng cấp 2 câu công sở sang Register B2",
                                "task": "Viết lại 2 câu sau sang giọng chuyên nghiệp B2: (1) 'Tell all teams about the delay right away.' (2) 'Let's check if the budget is possible.'",
                                "self_check": ["Bạn đã sử dụng chính xác 'transparent about', 'stakeholders' và 'feasibility' chưa?"],
                            },
                            "summary": [
                                "stakeholder (bên liên quan ≠ shareholder), feasibility (tính khả thi), transparent about (minh bạch), align on (đồng bộ mục tiêu), diplomatic/tactful (khéo léo tinh tế).",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp trực tiếp từ nền tảng giao tiếp công sở B1 Unit 3 (agenda, prioritize, collaborate).",
                                "next": "Bài 1.2 làm chủ Future Continuous và Future Perfect để trình bày lộ trình dự án theo mốc thời gian chính xác.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U1.1] Chọn câu sử dụng thuật ngữ điều hành & giới từ ĐÚNG chuẩn B2:",
                                [
                                    "Before committing to the timeline, we need to assess its feasibility and align all key stakeholders.",
                                    "Before committing to the timeline, we need to check its feasible and align all shareholders.",
                                    "Being transparent for project risks requires a diploma tone.",
                                    "Let's align with the Q4 metrics so everyone is blunt.",
                                ],
                                "Before committing to the timeline, we need to assess its feasibility and align all key stakeholders.",
                                "'assess feasibility' (danh từ) và 'align all key stakeholders' chuẩn xác về từ loại lẫn ngữ nghĩa.",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "[B2 U1.1] Điền 1 danh từ phân biệt với 'shareholder' (chỉ tất cả các bên chịu ảnh hưởng của dự án — số nhiều): 'Successful policy changes require early input from all key ____.'",
                                ["stakeholders"],
                                "'stakeholders' bao gồm mọi bên liên quan (nhân viên, khách hàng, cộng đồng, đối tác), rộng hơn 'shareholders'.",
                                "12 chữ cái, kết thúc bằng s",
                                10,
                            ),
                            _match(
                                "[B2 U1.1] Nối cụm Informal sang cụm Formal Register B2 tương đương:",
                                {
                                    "check if it can work": "assess the feasibility",
                                    "be honest about": "be transparent about",
                                    "agree on shared goals": "align on priorities",
                                    "say nicely without offending": "phrase diplomatically",
                                },
                                "Làm chủ chuyển đổi sắc thái trang trọng (Register) là kỹ năng cốt lõi của CEFR B2.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u1-l2-future-perfect-continuous-grammar",
                        "title": "Bài 1.2: Ngữ pháp — Future Continuous vs. Future Perfect & Dự báo Mốc Chiến lược",
                        "skill_focus": "grammar",
                        "objective": "Phân biệt chính xác Future Continuous (đang diễn ra tại một thời điểm tương lai) và Future Perfect (đã hoàn tất TRƯỚC một mốc tương lai 'by + time') cùng câu hỏi gián tiếp trang trọng.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Sử dụng Future Perfect (will have + V3) với 'by next Friday / by the end of Q3 / by the time + Present Simple' để cam kết hạng mục ĐÃ XONG trước hạn chót.",
                                "Sử dụng Future Continuous (will be + V-ing) để mô tả hoạt động ĐANG DIỄN RA tại một mốc tương lai hoặc hỏi lịch trình một cách lịch sự ('Will you be attending...?').",
                                "Phân biệt Future Perfect Simple (kết quả hoàn tất) với Future Perfect Continuous (thời lượng kéo dài tới một mốc tương lai: 'By June, I will have been leading this team for five years').",
                            ],
                            "introduction": "Trong báo cáo dự án bậc B2, nói 'By Friday, we will have completed user testing' (Đến thứ Sáu ta SẼ ĐÃ hoàn thành kiểm thử — nhấn mạnh kết quả xong trước mốc) sắc bén hơn hẳn câu 'We will finish on Friday' của B1!",
                            "grammar": [
                                {
                                    "title": "Future Continuous (will be + V-ing) vs. Future Perfect (will have + V3 / will have been + V-ing)",
                                    "formula": "Future Continuous: S + will be + V-ing (tại thời điểm cụ thể: at 3 p.m. tomorrow / this time next week)  |  Future Perfect: S + will have + V3 (trước mốc: by Friday / by 2027 / by the time + Present Simple)",
                                    "explanation": "1) Future Continuous mô tả hành động đang diễn tiến tại một thời điểm cụ thể trong tương lai, hoặc dùng làm câu hỏi lịch sự về kế hoạch của đối tác ('Will you be joining the board briefing?'). 2) Future Perfect nhìn ngược từ một mốc tương lai để khẳng định một cột mốc ĐÃ HOÀN TẤT trước thời điểm đó (dấu hiệu vàng: 'by + mốc thời gian', 'by the time + Present Simple'). 3) Future Perfect Continuous (will have been + V-ing) nhấn mạnh tổng thời lượng của hành động tính tới mốc tương lai.",
                                    "affirmative": "By the end of this quarter, our engineering team will have migrated 90% of client accounts.",
                                    "negative": "We won't have finalized the vendor contract by Monday unless legal reviews it today.",
                                    "question": "Will you be presenting the feasibility study at 10:00 a.m. tomorrow, or will you have already sent the deck?",
                                    "comparison": "At 4 p.m. tomorrow, we will be testing the new checkout flow (đang chạy test đúng lúc 4h) vs. By 4 p.m. tomorrow, we will have tested all payment gateways (đã test xong TRƯỚC 4h).",
                                    "usage": "Báo cáo lộ trình (roadmap), cam kết KPI theo quý và đặt câu hỏi lịch trình trang trọng với lãnh đạo/đối tác.",
                                    "examples": [
                                        "This time next week, our team will be conducting live stakeholder interviews in Singapore.",
                                        "By the time the client arrives on Thursday, we will have resolved all critical issues.",
                                        "By next October, Dr. Linh will have been directing the research lab for a full decade.",
                                        "Will you be needing the conference translator for the afternoon negotiation?",
                                    ],
                                    "common_mistakes": [
                                        "Dùng 'will' sau 'by the time': ✗ 'By the time the CEO will arrive, we will have finished' -> ✓ 'By the time the CEO arrives, we will have finished'.",
                                        "Nhầm 'at' (thời điểm -> Future Continuous) với 'by' (trước mốc -> Future Perfect).",
                                        "Quên chia V3 sau 'will have': ✗ 'will have wrote' -> ✓ 'will have written'.",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "Bộ lọc 2 giới từ: AT vs. BY trong câu tương lai B2",
                                "steps": [
                                    "Thấy 'At 9 a.m. tomorrow / This time next month' -> Đang diễn ra -> Future Continuous (will be + V-ing).",
                                    "Thấy 'By Friday / By 2028 / By the time + Present Simple' -> Đã hoàn tất trước mốc -> Future Perfect (will have + V3).",
                                    "Thấy 'By [mốc] + for [khoảng thời gian]' -> Thời lượng kéo dài -> Future Perfect Continuous (will have been + V-ing).",
                                ],
                                "worked_example": "Đến cuối tháng 6, nhóm sẽ đã hoàn thành toàn bộ kiểm thử -> By the end of June, the team will have completed all testing.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 mốc lộ trình học tập/công việc cá nhân",
                                "task": "Viết 1 câu Future Continuous ('This time next year...'), 1 câu Future Perfect ('By the end of this year...') và 1 câu lịch sự ('Will you be...?').",
                                "self_check": ["Bạn đã kiểm tra tuyệt đối không dùng 'will' trong mệnh đề 'By the time...' chưa?"],
                            },
                            "summary": [
                                "Future Continuous (will be + V-ing) = đang diễn ra tại thời điểm tương lai / hỏi lịch trình lịch sự.",
                                "Future Perfect (will have + V3) = hoàn tất TRƯỚC mốc tương lai ('by + time' / 'by the time + Present Simple').",
                                "Future Perfect Continuous (will have been + V-ing) = nhấn mạnh tổng thời lượng tính đến mốc tương lai.",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp từ 4 thì tương lai cơ bản (B1 Unit 3) lên hệ thống dự báo mốc thời gian chiến lược bậc B2.",
                                "next": "Bài 1.3 đọc bài phân tích giao tiếp đa văn hóa trong doanh nghiệp toàn cầu.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U1.2] Chọn câu dùng Future Perfect & mệnh đề thời gian ĐÚNG ngữ pháp hoàn toàn:",
                                [
                                    "By the time the quarterly review begins on Friday, our team will have finalized the feasibility report.",
                                    "By the time the quarterly review will begin on Friday, our team will have finalized the report.",
                                    "At 10 a.m. tomorrow, our team will have been finalizing the report already.",
                                    "By Friday afternoon, our team will be finalize the feasibility report.",
                                ],
                                "By the time the quarterly review begins on Friday, our team will have finalized the feasibility report.",
                                "'By the time + Present Simple (begins)' kết hợp chuẩn với Future Perfect ('will have finalized').",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "[B2 U1.2] 'This time tomorrow morning, we ____ the proposal to our key stakeholders, so please mute notifications.' — Chọn thì đúng:",
                                ["will be presenting", "will have presented", "are presented", "will have been present"],
                                "will be presenting",
                                "'This time tomorrow morning' chỉ hành động ĐANG diễn ra tại một thời điểm tương lai -> Future Continuous ('will be presenting').",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "[B2 U1.2] Hoàn thành Future Perfect Continuous (3 từ cách nhau 1 dấu cách): 'By December, Khoa will ____ ____ ____ (lead) the regional product team for four years.'",
                                ["have been leading"],
                                "'By December... for four years' nhấn mạnh tổng thời lượng tới mốc tương lai -> 'will have been leading'.",
                                "have + been + V-ing",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u1-l3-cross-cultural-register-reading",
                        "title": "Bài 1.3: Đọc hiểu — Văn hóa Giao tiếp Trực tiếp vs. Gián tiếp trong Doanh nghiệp Toàn cầu",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài phân tích quản trị đa văn hóa bậc B2 (~250 từ), phân biệt phong cách 'low-context' và 'high-context' và suy luận giải pháp đồng bộ nhóm toàn cầu.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Phân tích sắc thái lập luận học thuật và đối chiếu khái niệm giao tiếp liên văn hóa (low-context vs. high-context).",
                                "Nhận diện thái độ tác giả và ý nghĩa hàm ẩn (inference) thay vì chỉ tìm từ khóa bề mặt.",
                            ],
                            "introduction": "Trong một nhóm làm việc xuyên biên giới, một câu góp ý thẳng thắn có thể bị một bên coi là 'thiếu lịch sự', còn lời góp ý vòng vo có thể bị bên kia hiểu là 'mọi thứ đều ổn'! Bài đọc B2 này giải mã nguyên nhân gốc rễ.",
                            "reading": {
                                "title": "Direct or Diplomatic? Navigating Feedback Across Global Workplaces",
                                "text": "When international teams struggle to stay aligned, the root cause is rarely a lack of technical skill—more often, it is an unspoken clash in communication style. Cross-cultural researchers frequently distinguish between 'low-context' workplaces, such as those common in Germany or the Netherlands, where clarity and explicit feedback are prized, and 'high-context' environments, such as Japan or Vietnam, where preserving harmony and reading between the lines matter deeply.\n\nConsider a routine project review. A manager from a low-context culture might say directly, 'This forecast isn't feasible; the assumptions are flawed.' To a colleague used to diplomatic phrasing, that remark can sound unexpectedly harsh, even personal. Conversely, when a high-context team member responds, 'That timeline could be slightly challenging,' they may actually be signaling a serious risk—yet a direct manager might assume the schedule is still workable and move forward without adjusting resources.\n\nBy the end of this decade, hybrid remote teams will have become the norm across most knowledge industries, meaning professionals can no longer rely on a single cultural default. Effective global leaders bridge the gap by establishing explicit team norms early: agreeing on how risks are flagged, separating critiques of ideas from personal respect, and confirming action items in transparent written summaries. When communication rules are shared openly, diversity in register shifts from a source of friction into a genuine strategic advantage.",
                                "translation": "Khi các nhóm quốc tế chật vật giữ sự đồng bộ, nguyên nhân gốc rễ hiếm khi là thiếu năng lực kỹ thuật — thường xuyên hơn, đó là xung đột ngầm về phong cách giao tiếp. Các nhà nghiên cứu liên văn hóa thường phân biệt giữa môi trường làm việc 'ngữ cảnh thấp' (low-context) như ở Đức hay Hà Lan — nơi sự rõ ràng và phản hồi trực diện được đề cao — với môi trường 'ngữ cảnh cao' (high-context) như Nhật Bản hay Việt Nam — nơi việc giữ gìn hòa khí và thấu hiểu hàm ý đóng vai trò sâu sắc.\n\nHãy xét một buổi duyệt dự án thường lệ. Một quản lý từ văn hóa ngữ cảnh thấp có thể nói thẳng: 'Dự báo này không khả thi; các giả định đều sai.' Với đồng nghiệp quen lối diễn đạt khéo léo, nhận xét đó nghe có vẻ gay gắt bất ngờ, thậm chí mang tính cá nhân. Ngược lại, khi một thành viên từ văn hóa ngữ cảnh cao đáp: 'Lịch trình đó có thể hơi thách thức một chút', họ thực ra đang cảnh báo một rủi ro nghiêm trọng — nhưng một quản lý trực diện có thể lại tưởng lịch đó vẫn làm được và cứ thế tiến hành mà không điều chỉnh nguồn lực.\n\nĐến cuối thập kỷ này, các nhóm làm việc kết hợp từ xa sẽ đã trở thành chuẩn mực ở hầu hết các ngành tri thức, đồng nghĩa chuyên gia không thể chỉ dựa vào một mặc định văn hóa duy nhất. Những nhà lãnh đạo toàn cầu hiệu quả thu hẹp khoảng cách bằng cách thiết lập quy tắc nhóm rõ ràng từ sớm: thống nhất cách báo rủi ro, tách biệt phê bình ý tưởng với sự tôn trọng cá nhân và xác nhận đầu việc trong các bản tóm tắt viết minh bạch. Khi quy tắc giao tiếp được chia sẻ công khai, sự đa dạng văn phong chuyển từ nguồn gây ma sát thành lợi thế chiến lược thực sự.",
                                "key_vocabulary": [
                                    {"word": "read between the lines", "meaning": "hiểu được hàm ý ẩn sau câu chữ"},
                                    {"word": "explicit", "meaning": "rõ ràng, tường minh, nói thẳng ra"},
                                    {"word": "conversely", "meaning": "ngược lại (từ nối tương phản học thuật B2)"},
                                    {"word": "friction", "meaning": "sự ma sát, căng thẳng ngầm trong hợp tác"},
                                ],
                                "strategy_tips": [
                                    "Với bài đọc B2, hãy chú ý câu ví dụ ở đoạn 2: 'That timeline could be slightly challenging' thực chất có HÀM Ý cảnh báo rủi ro lớn, chứ không phải chỉ hơi khó nhẹ!",
                                ],
                                "comprehension_questions": [
                                    "How can a low-context manager misinterpret the phrase 'That timeline could be slightly challenging'?",
                                    "What three practices help global leaders turn communication differences into a strategic advantage?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Giải mã câu nói đa văn hóa (Decoding Register)",
                                "steps": [
                                    "Low-context ('This isn't feasible'): ý định là rõ ràng & tiết kiệm thời gian, KHÔNG phải công kích cá nhân.",
                                    "High-context ('This could be slightly challenging'): thường là cảnh báo rủi ro nghiêm trọng, cần hỏi sâu thêm ('What specific resource gaps do you see?').",
                                ],
                                "worked_example": "Giải pháp B2: thống nhất quy tắc giao tiếp minh bạch ngay từ đầu dự án ('explicit team norms').",
                            },
                            "independent_practice": {
                                "title": "Viết lại 1 câu góp ý thẳng thắn sang giọng B2 cân bằng (Rõ ràng + Tôn trọng)",
                                "task": "Chuyển câu 'Your budget numbers are totally wrong!' thành một câu vừa rõ ràng vừa mang tính xây dựng.",
                                "self_check": ["Câu viết lại có tách biệt giữa 'con số/ý tưởng' với 'con người' và giữ sắc thái ngoại giao không?"],
                            },
                            "summary": [
                                "Phân biệt low-context (tường minh, trực diện) vs. high-context (hàm ý, giữ hòa khí).",
                                "Lãnh đạo toàn cầu thành công nhờ thống nhất quy tắc báo rủi ro rõ ràng và tách biệt phản biện ý tưởng với sự tôn trọng cá nhân.",
                            ],
                            "knowledge_connection": {
                                "previous": "Áp dụng trực tiếp từ vựng Unit 1.1 (aligned, feasible, diplomatic, transparent) và Future Perfect ('will have become') của Unit 1.2.",
                                "next": "Bài 1.4 luyện nghe cuộc họp điều phối tiến độ dự án xuyên quốc gia với nhiều mốc Future Perfect/Continuous.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U1.3] Theo đoạn 2, sự hiểu lầm nào dễ xảy ra khi thành viên từ văn hóa 'high-context' nói 'That timeline could be slightly challenging'?",
                                [
                                    "A direct manager may assume the schedule is still workable even though the speaker is signaling a serious risk.",
                                    "A direct manager will immediately terminate the regional project contract without consulting local stakeholders.",
                                    "The speaker is politely confirming that the proposed launch schedule is completely comfortable and ahead of pace.",
                                    "Both speakers immediately interpret the phrase identically and agree to double the engineering budget overnight.",
                                ],
                                "A direct manager may assume the schedule is still workable even though the speaker is signaling a serious risk.",
                                "Đoạn 2 chỉ rõ người nói muốn cảnh báo rủi ro nghiêm trọng, nhưng quản lý quen nói thẳng có thể hiểu nhầm là lịch vẫn khả thi.",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B2 U1.3] Theo đoạn 3, điều gì biến sự khác biệt phong cách giao tiếp từ 'ma sát' thành 'lợi thế chiến lược'?",
                                [
                                    "Establishing explicit team norms early, separating critiques of ideas from personal respect, and using transparent written summaries",
                                    "Requiring every global branch to adopt an identical low-context communication style and banning indirect phrasing",
                                    "Avoiding structured written recaps altogether so multicultural teams resolve disagreements strictly through informal chats",
                                    "Recruiting project leads exclusively from a single national market to avoid cross-cultural misunderstandings entirely",
                                ],
                                "Establishing explicit team norms early, separating critiques of ideas from personal respect, and using transparent written summaries",
                                "Đoạn 3 liệt kê trực tiếp 3 thực hành này giúp chuyển hóa 'friction' thành 'strategic advantage'.",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "[B2 U1.3] Theo bài đọc, nguyên nhân chủ yếu khiến các nhóm quốc tế mất đồng bộ là do thiếu kỹ năng chuyên môn kỹ thuật.",
                                False,
                                "Sai — câu mở đầu nêu rõ: 'the root cause is rarely a lack of technical skill—more often, it is an unspoken clash in communication style.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u1-l4-executive-briefing-listening",
                        "title": "Bài 1.4: Luyện nghe — Cuộc họp Đồng bộ Lộ trình Dự án Quý 3 (Executive Briefing)",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu buổi báo cáo điều hành tốc độ chuẩn B2 giữa Giám đốc Sản phẩm và Trưởng nhóm Kỹ thuật, phân biệt hạng mục ĐÃ XONG trước mốc (Future Perfect) với hạng mục ĐANG TRIỂN KHAI (Future Continuous).",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Nghe bắt chính xác các cột mốc theo thời gian ('by Friday', 'this time next Tuesday', 'by the end of Q3') và phân biệt phạm vi đã duyệt vs. rủi ro cần xử lý.",
                                "Nhận diện cách diễn đạt ngoại giao tinh tế khi phản hồi về tính khả thi của hạn chót.",
                            ],
                            "introduction": "Trong các buổi họp điều hành, không ai nói 'I can't do it!' một cách cộc lốc — họ đưa ra lộ trình phân pha cụ thể bằng Future Perfect và Future Continuous. Hãy nghe cuộc trao đổi giữa Director Elena và Engineering Lead Quang!",
                            "listening": _b2_listening(
                                "Giám đốc Sản phẩm Elena và Trưởng nhóm Kỹ thuật Quang rà soát lộ trình ra mắt cổng thanh toán mới cho đối tác khu vực.",
                                "Elena: Thanks for making time, Quang. Before Friday's executive briefing, I want to make sure we're completely aligned on what we can realistically promise our regional partners.\nQuang: Glad we're checking early. Let's look at the core payment gateway first: by Thursday evening, our engineers will have completed all automated security tests, and this time next Tuesday we'll be running a closed pilot with twenty partner merchants.\nElena: That's strong progress! What about the multi-currency invoicing feature that sales asked for?\nQuang: To be completely transparent, delivering multi-currency invoicing in the same release isn't technically feasible without compromising security checks. However, by the end of Q3, we'll have built the core currency engine, and by October we'll have been testing it with finance stakeholders for four full weeks.\nElena: I appreciate your candor, Quang. Instead of overpromising on Friday, let's present a clear two-phase roadmap: Phase 1 launches the core gateway next month, and Phase 2 delivers multi-currency invoicing in Q4. Will you be joining me on the partner call to handle technical questions diplomatically?\nQuang: Absolutely—I'll prepare a one-page feasibility summary so everyone leaves with zero ambiguity.",
                                "Elena: Cảm ơn Quang đã thu xếp thời gian. Trước buổi báo cáo điều hành thứ Sáu, chị muốn chắc chắn hai bên hoàn toàn đồng bộ về những gì ta có thể cam kết thực tế với các đối tác khu vực.\nQuang: Rất mừng vì chúng ta rà soát sớm. Xét cổng thanh toán lõi trước nhé: đến tối thứ Năm, các kỹ sư sẽ đã hoàn thành toàn bộ kiểm thử bảo mật tự động, và đúng giờ này thứ Ba tuần sau chúng ta sẽ đang chạy thử nghiệm kín với hai mươi đối tác.\nElena: Tiến độ rất vững! Còn tính năng xuất hóa đơn đa tiền tệ mà đội kinh doanh yêu cầu thì sao?\nQuang: Nói thật minh bạch thì đưa tính năng đa tiền tệ vào cùng đợt phát hành không khả thi về mặt kỹ thuật nếu không đánh đổi các bước kiểm tra bảo mật. Tuy nhiên, đến cuối quý 3, nhóm sẽ đã xây xong lõi chuyển đổi tiền tệ, và đến tháng Mười chúng ta sẽ đã kiểm thử nó cùng các bên tài chính được trọn bốn tuần.\nElena: Chị rất đánh giá cao sự thẳng thắn của Quang. Thay vì hứa quá khả năng vào thứ Sáu, hãy trình bày lộ trình hai giai đoạn rõ ràng: Giai đoạn 1 ra mắt cổng lõi tháng tới, và Giai đoạn 2 bàn giao hóa đơn đa tiền tệ vào quý 4. Em có tham gia cuộc gọi đối tác cùng chị để xử lý các câu hỏi kỹ thuật thật khéo léo không?\nQuang: Chắc chắn rồi — em sẽ chuẩn bị bản tóm tắt tính khả thi dài một trang để mọi người nắm rõ không chút mơ hồ.",
                                [
                                    "without compromising security checks (mà không đánh đổi các bước kiểm tra bảo mật)",
                                    "I appreciate your candor (Tôi đánh giá cao sự thẳng thắn của bạn)",
                                    "overpromising (hứa quá khả năng thực hiện)",
                                    "zero ambiguity (không có chút mơ hồ nào)",
                                ],
                                "Lập bảng 2 giai đoạn khi nghe: [Phase 1: Core gateway — tests done by Thu evening, closed pilot next Tue] vs. [Phase 2: Multi-currency — core engine by end of Q3, launch in Q4].",
                            ),
                            "guided_practice": {
                                "title": "Đối chiếu chính xác các mốc Future Perfect & Continuous trong bài nghe",
                                "steps": [
                                    "By Thursday evening -> automated security tests WILL HAVE BEEN COMPLETED.",
                                    "This time next Tuesday -> WILL BE RUNNING closed pilot with 20 partner merchants.",
                                    "Multi-currency invoicing -> KHÔNG gộp vào Phase 1 (tránh ảnh hưởng bảo mật) -> bàn giao ở Phase 2 (Q4).",
                                ],
                                "worked_example": "Quang từ chối gộp tính năng đa tiền tệ như thế nào? -> Minh bạch ('To be completely transparent'), nêu rủi ro bảo mật, và đề xuất ngay lộ trình thay thế.",
                            },
                            "independent_practice": {
                                "title": "Thực hành từ chối lịch sự có giải pháp thay thế",
                                "task": "Nói 2 câu báo cho quản lý rằng một yêu cầu gấp chưa khả thi tuần này nhưng sẽ hoàn thành trước cuối tháng bằng Future Perfect.",
                                "self_check": ["Bạn đã dùng cụm 'To be transparent,... isn't feasible...' và 'By the end of..., we will have + V3' chưa?"],
                            },
                            "summary": [
                                "Giao tiếp điều hành B2 kết hợp sự minh bạch ('candor'), không hứa quá khả năng ('overpromising') và mốc thời gian cụ thể bằng Future Perfect / Continuous.",
                            ],
                            "knowledge_connection": {
                                "previous": "Luyện nghe trực tiếp toàn bộ từ vựng Unit 1.1 và 3 thì tương lai phức hợp của Unit 1.2.",
                                "next": "Bài 1.5 thực hành thuyết trình cập nhật lộ trình & viết Executive Summary Email chuẩn B2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U1.4] Tại sao Quang cho rằng không nên gộp tính năng xuất hóa đơn đa tiền tệ vào đợt phát hành Phase 1?",
                                [
                                    "Because doing so is not technically feasible without compromising security checks.",
                                    "Because the sales team cancelled their request last Tuesday.",
                                    "Because twenty partner merchants refused to test the core gateway.",
                                    "Because automated security tests won't start until October.",
                                ],
                                "Because doing so is not technically feasible without compromising security checks.",
                                "Quang nói thẳng: 'delivering multi-currency invoicing in the same release isn't technically feasible without compromising security checks.'",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B2 U1.4] Theo kế hoạch của Quang, hoạt động nào sẽ ĐANG diễn ra vào 'this time next Tuesday'?",
                                [
                                    "Running a closed pilot with twenty partner merchants",
                                    "Launching multi-currency invoicing for all global users",
                                    "Starting automated security tests for the first time",
                                    "Holding the Q4 board review",
                                ],
                                "Running a closed pilot with twenty partner merchants",
                                "Quang dùng Future Continuous: 'this time next Tuesday we'll be running a closed pilot with twenty partner merchants.'",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "[B2 U1.4] Elena quyết định giữ nguyên kế hoạch hứa với đối tác sẽ ra mắt cả hai tính năng trong cùng một đợt vào tháng tới.",
                                False,
                                "Sai — Elena đề xuất 'a clear two-phase roadmap: Phase 1 launches the core gateway next month, and Phase 2 delivers multi-currency invoicing in Q4.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u1-l5-executive-email-speaking-writing",
                        "title": "Bài 1.5: Nói & Viết — Trình bày Lộ trình Ngoại giao & Viết Báo cáo Tóm tắt (Executive Summary)",
                        "skill_focus": "mixed",
                        "objective": "Thuyết trình lộ trình 2 giai đoạn với văn phong ngoại giao chuẩn B2 và viết Executive Summary Email (160–190 từ) giàu cấu trúc Future Perfect/Continuous và Formal Register.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Chuyển tải thông tin khó (giảm phạm vi / dời pha tính năng) một cách minh bạch, khéo léo mà vẫn giữ trọn niềm tin đối tác.",
                                "Viết Executive Summary chuẩn văn phong trang trọng B2 với bố cục rõ ràng: Purpose -> Confirmed Milestones (Future Perfect) -> Scope Adjustment & Rationale -> Next Steps.",
                            ],
                            "introduction": "Báo cáo tóm tắt điều hành (Executive Summary) đòi hỏi văn phong trang trọng, chính xác, không vòng vo và làm rõ ngay cam kết theo từng mốc thời gian. Đây là chuẩn mực viết chuyên nghiệp đầu tiên của CEFR B2.",
                            "speaking": {
                                "topic": "Trình bày đề xuất lộ trình 2 giai đoạn trước đối tác hoặc ban lãnh đạo",
                                "scenario": "Bạn thay mặt nhóm dự án trình bày kế hoạch ra mắt 2 giai đoạn để đảm bảo chất lượng và bảo mật, đồng thời giải đáp câu hỏi từ phía đối tác.",
                                "useful_phrases": [
                                    "To ensure complete transparency across all stakeholders, we propose a two-phase roadmap.",
                                    "By [mốc], our team will have completed..., allowing us to...",
                                    "During [tuần/tháng], we will be running a controlled pilot with...",
                                    "While we fully recognize the value of [tính năng B], rushing it into Phase 1 would compromise...",
                                    "Will you be available on Friday to align on the Phase 2 success criteria?",
                                ],
                                "prompts": [
                                    "State the core objective and two-phase timeline clearly.",
                                    "Justify diplomatically why one secondary feature moves to Phase 2.",
                                    "Close with a polite Future Continuous question confirming the next meeting.",
                                ],
                                "sample_dialogue": [
                                    "Partner: We were hoping multi-currency billing would go live alongside the core portal next month. Why the split?",
                                    "You: We completely understand how valuable multi-currency billing is for your regional branches. To be transparent, bundling both into next month's release wouldn't be feasible without shortening security testing.",
                                    "Partner: So what exactly will be ready by the end of next month?",
                                    "You: By the 25th, we will have completed full security audits and onboarded twenty pilot branches onto the core portal. Meanwhile, throughout Q3 we will be building and stress-testing the currency engine so Phase 2 launches smoothly in Q4.",
                                    "Partner: That sounds much safer than risking downtime. Let's sign off on the two-phase plan.",
                                ],
                                "pronunciation_focus": "Kiểm soát tốc độ nói ổn định ở giọng chuyên nghiệp; nhấn trọng âm vào các mốc cam kết ('By the TWENty-fifth, we will have comPLEted...').",
                                "tips": "Công thức vàng khi nói 'không' với đối tác ở B2: Đồng cảm giá trị yêu cầu -> Minh bạch lý do kỹ thuật/chất lượng -> Đưa ngay giải pháp thay thế có mốc cụ thể.",
                            },
                            "writing": {
                                "task": "Viết một Executive Summary Email (160–190 từ) gửi đối tác hoặc ban lãnh đạo trình bày lộ trình triển khai 2 giai đoạn cho một sáng kiến công nghệ hoặc giáo dục, sử dụng ít nhất 2 câu Future Perfect, 1 câu Future Continuous và văn phong Formal Register.",
                                "word_count_target": "160–190 từ",
                                "structure_guide": [
                                    "Subject: [Project Name] – Two-Phase Roadmap & Feasibility Summary",
                                    "Mở đầu (Formal): Dear [Stakeholders / Board Members], Following our feasibility assessment...",
                                    "Giai đoạn 1 (Milestones): Dùng Future Perfect ('By..., we will have...') & Future Continuous ('During..., we will be...').",
                                    "Điều chỉnh Giai đoạn 2 (Diplomatic rationale): Thừa nhận tầm quan trọng + giải thích minh bạch vì sao tách pha.",
                                    "Kết thư: Đề nghị xác nhận lịch họp đồng bộ ('Will you be attending...?') + Sincerely / Best regards.",
                                ],
                                "checklist": [
                                    "Duy trì nhất quán văn phong trang trọng (không dùng viết tắt thân mật như gonna/wanna hay từ quá suồng sã)?",
                                    "Có ít nhất 2 câu Future Perfect và 1 câu Future Continuous chia đúng ngữ pháp?",
                                    "Có từ vựng Unit 1 (stakeholders, feasibility, transparent, align on, diplomatic)?",
                                ],
                                "sample_answer": "Subject: Regional Payment Portal – Proposed Two-Phase Rollout & Feasibility Summary\n\nDear Partner Representatives,\n\nFollowing our technical feasibility assessment, I am writing to share a transparent two-phase rollout plan designed to align all key stakeholders while protecting system security.\n\nPhase 1 (Core Gateway): By Thursday evening, our engineering team will have completed all automated security audits. Throughout next week, we will be running a closed pilot with twenty partner branches to verify real-world transaction speed before opening general access next month.\n\nPhase 2 (Multi-Currency Invoicing): While we fully recognize the strategic value of multi-currency billing, including it in Phase 1 is not feasible without shortening essential security reviews. Instead, by the end of Q3, our developers will have built the core currency engine and will have been testing it with finance representatives for four weeks, enabling a reliable Q4 launch.\n\nI have attached a one-page summary for your review. Will you be joining Friday's briefing so we can finalize both milestones together?\n\nBest regards,\nElena Tran, Product Director",
                                "sample_vi": "Tiêu đề: Cổng Thanh toán Khu vực – Đề xuất Triển khai Hai Giai đoạn & Tóm tắt Tính khả thi\n\nKính gửi Đại diện các Đối tác,\n\nSau quá trình đánh giá tính khả thi kỹ thuật, tôi viết thư này để chia sẻ kế hoạch triển khai hai giai đoạn minh bạch nhằm đồng bộ toàn bộ các bên liên quan đồng thời bảo vệ an ninh hệ thống.\n\nGiai đoạn 1 (Cổng thanh toán lõi): Đến tối thứ Năm, đội ngũ kỹ sư của chúng tôi sẽ đã hoàn thành toàn bộ kiểm toán bảo mật tự động. Trong suốt tuần tới, chúng tôi sẽ đang vận hành thử nghiệm kín với hai mươi chi nhánh đối tác để xác minh tốc độ giao dịch thực tế trước khi mở rộng toàn hệ thống vào tháng sau.\n\nGiai đoạn 2 (Xuất hóa đơn đa tiền tệ): Dù chúng tôi hoàn toàn ghi nhận giá trị chiến lược của tính năng đa tiền tệ, việc gộp nó vào Giai đoạn 1 không khả thi nếu không rút ngắn các đợt rà soát bảo mật thiết yếu. Thay vào đó, đến cuối quý 3, đội ngũ phát triển sẽ đã xây dựng xong lõi tiền tệ và sẽ đã kiểm thử nó cùng đại diện tài chính suốt bốn tuần, đảm bảo ra mắt tin cậy vào quý 4.\n\nTôi đã đính kèm bản tóm tắt một trang để anh/chị xem xét. Anh/chị có tham dự buổi họp thứ Sáu để chúng ta cùng chốt cả hai cột mốc không?\n\nTrân trọng,\nElena Tran, Giám đốc Sản phẩm",
                                "common_errors": [
                                    "Trộn lẫn văn phong suồng sã ('Hi guys, this won't work lol') vào email gửi lãnh đạo/đối tác.",
                                    "Dùng nhầm 'will' trong mệnh đề 'By the time...'.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra độ trang trọng (Register Audit) trước khi gửi email",
                                "steps": [
                                    "Thay 'check if possible' -> 'assess feasibility'.",
                                    "Thay 'tell you honestly' -> 'to ensure complete transparency'.",
                                    "Thay 'Are you coming on Friday?' -> 'Will you be joining Friday's briefing?'.",
                                ],
                                "worked_example": "Câu hỏi dùng Future Continuous ('Will you be joining...?') luôn nghe lịch sự và chuyên nghiệp hơn Present Continuous thông thường.",
                            },
                            "independent_practice": {
                                "title": "Soạn Executive Summary Email 170 từ của bạn",
                                "task": "Viết email trình bày lộ trình 2 giai đoạn theo structure_guide và kiểm tra 3 tiêu chí checklist.",
                                "self_check": ["Email đã sạch tiếng lóng, đủ 2 câu Future Perfect + 1 câu Future Continuous và rõ lý do minh bạch chưa?"],
                            },
                            "summary": [
                                "Executive communication bậc B2 = Văn phong Formal nhất quán + Minh bạch rủi ro + Mốc cam kết chuẩn bằng Future Perfect & Future Continuous.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng kết toàn bộ Unit 1 (English B2).",
                                "next": "Hoàn thành Unit 1 Assessment rồi chuyển sang Unit 2 về Lãnh đạo, Trách nhiệm & Past Modals of Deduction/Criticism!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U1.5] Câu hỏi nào mang sắc thái lịch sự và trang trọng nhất khi hỏi đối tác có tham dự buổi họp thứ Sáu không?",
                                [
                                    "Will you be joining Friday's executive briefing so we can align on the final milestones?",
                                    "Hey, are you gonna show up to Friday's executive briefing or are you skipping it?",
                                    "By the time Friday will arrive, do you come to the executive briefing with our partners?",
                                    "Will you have join Friday's executive briefing so we can finish the milestone review?",
                                ],
                                "Will you be joining Friday's executive briefing so we can align on the final milestones?",
                                "Future Continuous ('Will you be joining...?') là cách hỏi lịch trình lịch thiệp chuẩn Formal Register B2.",
                                "grammar_practice",
                                10,
                            ),
                            _order(
                                "[B2 U1.5] Sắp xếp thành câu cam kết lộ trình chuẩn Future Perfect:",
                                ["By", "Friday,", "our", "engineers", "will", "have", "completed", "all", "security", "audits."],
                                "Future Perfect: By + mốc thời gian, S + will have + V3.",
                                15,
                            ),
                            _fill(
                                "[B2 U1.5] Điền 1 danh từ nâng cấp văn phong cho 'whether it can work': 'Before signing the contract, both teams completed a technical ____ study.'",
                                ["feasibility"],
                                "'feasibility study' = nghiên cứu tính khả thi.",
                                "11 chữ cái, bắt đầu bằng f",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B2 Unit 1 Assessment] Chọn câu đối chiếu ĐÚNG giữa Future Continuous và Future Perfect:",
                        [
                            "At 2 p.m. tomorrow we will be piloting the portal, and by next Friday we will have gathered feedback from all twenty partners.",
                            "At 2 p.m. tomorrow we will have piloted the portal, and by the time Friday will come we gather feedback.",
                            "By next Friday we will be finalize the pilot study and share every partner summary without compromising security.",
                            "By next October she will has been leading the engineering division and mentoring twenty regional partners for five years.",
                        ],
                        "At 2 p.m. tomorrow we will be piloting the portal, and by next Friday we will have gathered feedback from all twenty partners.",
                        "'At 2 p.m. tomorrow' (đang diễn ra) -> Future Continuous; 'by next Friday' (xong trước mốc) -> Future Perfect.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[B2 Unit 1 Assessment] Chọn câu dùng đúng thuật ngữ văn hóa giao tiếp & văn phong B2:",
                        [
                            "Being transparent about technical feasibility early helps align key stakeholders diplomatically.",
                            "Being blunt with shareholders is always better than assessing feasible.",
                            "High-context colleagues never rely on reading between the lines.",
                            "Shareholders and stakeholders always refer to the exact same group of people.",
                        ],
                        "Being transparent about technical feasibility early helps align key stakeholders diplomatically.",
                        "'transparent about', 'feasibility', 'align key stakeholders' và trạng từ 'diplomatically' chuẩn mực hoàn toàn.",
                        "vocabulary_practice",
                        15,
                    ),
                    _fill(
                        "[B2 Unit 1 Assessment] Chia đúng động từ 'complete' theo Future Perfect (3 từ): 'By the time the new campus opens, the IT team ____ ____ ____ the network upgrade.'",
                        ["will have completed"],
                        "'By the time + Present Simple (opens)' đòi hỏi Future Perfect 'will have completed'.",
                        "will + have + V3",
                        15,
                    ),
                    _tf(
                        "[B2 Unit 1 Assessment] Trong bài đọc về giao tiếp đa văn hóa, câu 'That timeline could be slightly challenging' trong môi trường high-context luôn có nghĩa là lịch trình rất dễ hoàn thành.",
                        False,
                        "Sai — trong văn hóa high-context, cách nói giảm nhẹ đó thường là tín hiệu cảnh báo một rủi ro nghiêm trọng.",
                        15,
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 2: WORKPLACE CHALLENGES, ACCOUNTABILITY & LEADERSHIP
            # -----------------------------------------------------------------
            {
                "title": "Unit 2: Workplace Challenges, Accountability & Leadership",
                "description": "Từ vựng trách nhiệm giải trình – quản trị khủng hoảng – lãnh đạo và làm chủ Past Modals of Deduction & Criticism (must have, can't have, might have, should have, needn't have + V3).",
                "lessons": [
                    {
                        "slug": "en-b2-u2-l1-leadership-accountability-vocab",
                        "title": "Bài 2.1: Trách nhiệm Giải trình, Quản trị Sự cố & Phẩm chất Lãnh đạo",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng thành thạo 5 cụm từ lãnh đạo và xử lý khủng hoảng bậc B2 (accountability, oversight, delegate, constructive criticism, proactive).",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt 'accountability' (trách nhiệm giải trình kết quả cuối cùng) với 'blame' (đổ lỗi) và 'oversight' (sơ suất ngoài ý muốn).",
                                "Sử dụng chuẩn xác động từ và tính từ lãnh đạo: delegate tasks, proactive vs. reactive, constructive criticism, take ownership.",
                            ],
                            "introduction": "Khi một dự án gặp sự cố hoặc trễ hạn, cách một trưởng nhóm phản ứng cho thấy rõ năng lực lãnh đạo: thay vì đổ lỗi, họ đề cao tinh thần chịu trách nhiệm (accountability), tìm ra sơ suất (oversight), biết phân quyền hợp lý (delegate) và đưa góp ý mang tính xây dựng (constructive criticism).",
                            "vocabulary": [
                                {
                                    "word": "accountability / take ownership",
                                    "reading": "/əˌkaʊn.təˈbɪl.ə.ti/ — /teɪk ˈoʊ.nɚ.ʃɪp/",
                                    "pos": "noun / verb phrase",
                                    "meaning": "trách nhiệm giải trình / chủ động nhận trách nhiệm xử lý đến cùng",
                                    "example": "Strong leaders encourage accountability without creating a culture of fear or blame.",
                                    "example_vi": "Những nhà lãnh đạo giỏi khuyến khích tinh thần chịu trách nhiệm mà không tạo ra văn hóa sợ hãi hay đổ lỗi.",
                                    "collocations": ["hold someone accountable", "take ownership of a mistake", "shared accountability"],
                                    "context": "Tính từ là 'accountable' ('accountable for results').",
                                    "common_mistake": "Nhầm 'accountability' (trách nhiệm giải trình) với 'accounting' (ngành kế toán).",
                                },
                                {
                                    "word": "oversight",
                                    "reading": "/ˈoʊ.vɚ.saɪt/",
                                    "pos": "noun",
                                    "meaning": "(1) sơ suất vô tình bỏ sót; (2) sự giám sát quản lý (tùy ngữ cảnh)",
                                    "example": "Leaving the VAT line out of the quote was an honest oversight, not a deliberate error.",
                                    "example_vi": "Bỏ sót dòng thuế VAT trong báo giá là một sơ suất vô tình, không phải lỗi cố ý.",
                                    "collocations": ["an honest oversight", "due to an oversight", "regulatory oversight"],
                                    "context": "Từ cực kỳ tinh tế ở B2: 'an oversight' (đếm được) = sơ suất bỏ sót; 'oversight' (không đếm được) = sự giám sát.",
                                    "common_mistake": "Chỉ biết nghĩa 'giám sát' mà hiểu nhầm khi gặp 'an honest oversight' (sơ suất).",
                                },
                                {
                                    "word": "delegate",
                                    "reading": "/ˈdel.ə.ɡeɪt/",
                                    "pos": "verb",
                                    "meaning": "phân quyền, giao phó công việc cho thành viên phù hợp",
                                    "example": "New managers often burn out because they struggle to delegate routine tasks effectively.",
                                    "example_vi": "Các quản lý mới thường kiệt sức vì chật vật trong việc giao phó các đầu việc thường nhật một cách hiệu quả.",
                                    "collocations": ["delegate tasks to...", "delegate responsibility", "micromanage (trái nghĩa)"],
                                    "context": "Phát âm động từ kết thúc bằng /eɪt/ (/ˈdel.ə.ɡeɪt/); danh từ 'delegate' (đại biểu) kết thúc bằng /ət/.",
                                    "common_mistake": "Nhầm với 'micromanage' (can thiệp tiểu tiết vào từng bước nhỏ của nhân viên).",
                                },
                                {
                                    "word": "proactive",
                                    "reading": "/ˌproʊˈæk.tɪv/",
                                    "pos": "adjective",
                                    "meaning": "chủ động đi trước đón đầu, lường trước và hành động sớm trước khi sự cố xảy ra",
                                    "example": "Taking a proactive approach to customer support prevented dozens of complaints.",
                                    "example_vi": "Áp dụng cách tiếp cận chủ động trong hỗ trợ khách hàng đã ngăn chặn hàng chục khiếu nại.",
                                    "collocations": ["a proactive approach", "proactive measures", "reactive (trái nghĩa: bị động chờ sự cố)"],
                                    "context": "Cặp đối lập kinh điển trong quản trị: proactive (chủ động phòng ngừa) vs. reactive (chờ cháy mới chữa).",
                                    "common_mistake": "Nhầm với 'active' (năng động nói chung — thiếu sắc thái 'đi trước lường rủi ro' của proactive).",
                                },
                                {
                                    "word": "constructive criticism",
                                    "reading": "/kənˈstrʌk.tɪv ˈkrɪt.ɪ.sɪ.zəm/",
                                    "pos": "noun phrase (uncountable)",
                                    "meaning": "phê bình/góp ý mang tính xây dựng giúp người nghe tiến bộ",
                                    "example": "Great mentors offer constructive criticism backed by specific examples and clear next steps.",
                                    "example_vi": "Những người cố vấn giỏi đưa ra góp ý xây dựng đi kèm ví dụ cụ thể và bước cải thiện rõ ràng.",
                                    "collocations": ["offer / receive constructive criticism", "open to constructive feedback"],
                                    "context": "'criticism' là danh từ không đếm được khi nói chung (không dùng 'a constructive criticism').",
                                    "common_mistake": "Viết 'a constructive criticism' -> ✓ 'constructive criticism' hoặc 'a piece of constructive criticism'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Nhớ nhanh 3 cặp đối lập lãnh đạo B2",
                                "steps": [
                                    "proactive (chủ động phòng ngừa) ↔ reactive (bị động xử lý hậu quả).",
                                    "delegate (tin tưởng phân quyền) ↔ micromanage (kiểm soát từng tiểu tiết).",
                                    "accountability (nhận trách nhiệm giải pháp) ↔ blame culture (văn hóa đổ lỗi).",
                                ],
                                "worked_example": "Thay vì kiểm soát tiểu tiết, hãy phân quyền chủ động -> Rather than micromanaging, leaders should delegate proactively.",
                            },
                            "independent_practice": {
                                "title": "Mô tả 2 phẩm chất của một người lãnh đạo tốt",
                                "task": "Viết 3 câu sử dụng 'accountability', 'delegate', 'proactive' và 'constructive criticism'.",
                                "self_check": ["Bạn đã tránh thêm mạo từ 'a' trước 'constructive criticism' và dùng đúng 'delegate ... to ...' chưa?"],
                            },
                            "summary": [
                                "accountability (trách nhiệm giải trình), an honest oversight (sơ suất vô tình), delegate (phân quyền ≠ micromanage), proactive (chủ động phòng ngừa ≠ reactive), constructive criticism (góp ý xây dựng).",
                            ],
                            "knowledge_connection": {
                                "previous": "Tiếp nối Unit 1 (stakeholder alignment) sang nghệ thuật xử lý sự cố và lãnh đạo nhóm.",
                                "next": "Bài 2.2 làm chủ Past Modals (must have, can't have, might have, should have, needn't have + V3) để phân tích sự cố quá khứ!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U2.1] Chọn câu sử dụng từ vựng lãnh đạo & trách nhiệm ĐÚNG hoàn toàn:",
                                [
                                    "Instead of micromanaging, effective leaders delegate tasks clearly and welcome constructive criticism.",
                                    "Instead of delegating, effective leaders encourage accounting and offer a constructive criticism.",
                                    "Waiting until a server crashes to test backups is a proactive strategy.",
                                    "An honest oversight means an employee broke the rule on purpose.",
                                ],
                                "Instead of micromanaging, effective leaders delegate tasks clearly and welcome constructive criticism.",
                                "'delegate tasks' đối lập với 'micromanaging', và 'constructive criticism' dùng không mạo từ 'a'.",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "[B2 U2.1] Điền 1 tính từ trái nghĩa với 'reactive' (chủ động lường trước và hành động sớm): 'Rather than waiting for client complaints, our team took a ____ approach to testing.'",
                                ["proactive"],
                                "'proactive' = chủ động đi trước phòng ngừa vấn đề.",
                                "9 chữ cái, bắt đầu bằng pro...",
                                10,
                            ),
                            _match(
                                "[B2 U2.1] Nối thuật ngữ lãnh đạo B2 với ý nghĩa chính xác:",
                                {
                                    "an honest oversight": "một sơ suất vô tình bỏ sót",
                                    "delegate tasks": "phân quyền giao việc cho đúng người",
                                    "take ownership": "chủ động nhận trách nhiệm xử lý đến cùng",
                                    "micromanage": "can thiệp kiểm soát quá mức từng chi tiết nhỏ",
                                },
                                "Làm chủ 4 khái niệm này giúp bạn thảo luận sâu về môi trường làm việc và quản trị ở bậc B2.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-l02-past-modals-deduction",
                        "title": "Bài 2.2: Ngữ pháp — Suy luận & Phê bình Quá khứ (must have / can't have / might have / should have / needn't have + V3)",
                        "skill_focus": "grammar",
                        "objective": "Phân biệt chuẩn xác Past Modals suy luận nguyên nhân quá khứ (must have / can't have / might have + V3) với phê bình/tiếc nuối quá khứ (should(n't) have + V3) và phân biệt tinh tế needn't have + V3 vs. didn't need to + V.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Suy luận logic về sự việc ĐÃ xảy ra trong quá khứ: must have + V3 (chắc hẳn đã), might/may/could have + V3 (có thể đã), can't/couldn't have + V3 (chắc chắn KHÔNG thể đã).",
                                "Đưa ra phản hồi rút kinh nghiệm hoặc bày tỏ tiếc nuối về quá khứ bằng 'should have + V3' (đáng lẽ nên làm nhưng đã không làm) và 'shouldn't have + V3' (đáng lẽ không nên làm nhưng lỡ làm).",
                                "Phân biệt sắc thái B2 cực tinh tế: 'needn't have + V3' (lỡ làm rồi nhưng hóa ra không cần thiết) ≠ 'didn't need to + V' (biết không cần nên đã không làm).",
                            ],
                            "introduction": "Trong các buổi họp rút kinh nghiệm sau sự cố (post-mortem), Past Modals là công cụ ngữ pháp sắc bén nhất của B2: tách bạch rõ nguyên nhân có bằng chứng ('The server must have overloaded'), giả thuyết ('Someone might have missed a step') và bài học rút ra ('We should have run a load test earlier')!",
                            "grammar": [
                                {
                                    "title": "Past Modals of Deduction, Regret/Criticism & Unnecessary Past Action",
                                    "formula": "Suy luận quá khứ: must / might / may / could / can't + have + V3  |  Hối tiếc/Rút kinh nghiệm: should / shouldn't / ought to + have + V3  |  Lỡ làm việc thừa: needn't + have + V3",
                                    "explanation": "1) Suy luận quá khứ từ bằng chứng hiện tại: 'must have + V3' (~95% chắc chắn đã xảy ra), 'might/may/could have + V3' (có khả năng đã xảy ra), 'can't/couldn't have + V3' (~95% chắc chắn KHÔNG thể đã xảy ra — KHÔNG dùng 'mustn't have'!). 2) Rút kinh nghiệm/phê bình quá khứ: 'should have + V3' (đáng lẽ nên làm), 'shouldn't have + V3' (đáng lẽ không nên làm). 3) 'needn't have + V3' diễn tả việc ta ĐÃ LÀM rồi nhưng sau đó phát hiện ra không cần thiết; còn 'didn't need to + V' nghĩa là biết trước không cần nên KHÔNG làm.",
                                    "affirmative": "The invoice total is double the quote—someone must have entered the quantity twice by oversight.",
                                    "negative": "Lan can't have deleted the folder; she didn't even have admin access yesterday.",
                                    "question": "Could the deployment failure have been caused by an outdated environment variable?",
                                    "comparison": "We needn't have printed 100 handouts (chúng ta đã lỡ in 100 bản, nhưng hóa ra mọi người dùng PDF!) ≠ We didn't need to print handouts because the host emailed the PDF beforehand (biết trước nên đã không in).",
                                    "usage": "Họp phân tích nguyên nhân sự cố (root-cause analysis), viết đánh giá sau dự án và góp ý mang tính xây dựng.",
                                    "examples": [
                                        "Our traffic tripled after the TV feature, so the checkout server must have run out of memory.",
                                        "He can't have read the updated brief—his slides still show last quarter's prices.",
                                        "Looking back, we should have delegated the vendor checks earlier instead of rushing at the last minute.",
                                        "I shouldn't have replied to that angry email immediately; waiting an hour would have been more diplomatic.",
                                    ],
                                    "common_mistakes": [
                                        "Dùng 'mustn't have + V3' cho suy luận phủ định: ✗ 'She mustn't have seen my text' -> ✓ 'She can't have seen my text' hoặc 'She might not have seen my text'.",
                                        "Quên chia V3 sau 'have': ✗ 'We should have went earlier' -> ✓ 'We should have gone earlier'.",
                                        "Dùng 'could' phủ định sai sắc thái hoặc dùng 'should have' thay cho 'must have' (should have = đáng lẽ nên, KHÔNG phải suy luận 'chắc hẳn đã').",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "Phân biệt 4 sắc thái Past Modals chỉ trong 1 tình huống",
                                "steps": [
                                    "Khách hàng chưa nhận được email -> 'It must have landed in their spam folder.' (Chắc hẳn đã rơi vào spam).",
                                    "Có thể một nguyên nhân khác -> 'I might have mistyped their address.' (Có thể đã gõ nhầm).",
                                    "Chắc chắn không phải do mạng -> 'It can't have been a server outage—all other emails went through.'",
                                    "Rút kinh nghiệm -> 'I should have double-checked the recipient list before sending.'",
                                ],
                                "worked_example": "Tôi đã lỡ mang laptop nặng mà hóa ra phòng họp có sẵn máy -> I needn't have carried my heavy laptop.",
                            },
                            "independent_practice": {
                                "title": "Viết 4 câu Past Modals phân tích 1 sự cố nhỏ",
                                "task": "Chọn 1 tình huống (VD: cả đội trễ deadline hoặc mất kết nối trong buổi demo) và viết 4 câu dùng: must have, can't have, should have và needn't have.",
                                "self_check": ["Kiểm tra đã chia đúng V3 sau 'have' và tuyệt đối không viết 'mustn't have' chưa?"],
                            },
                            "summary": [
                                "Suy luận quá khứ: must have + V3 (chắc hẳn đã) ↔ can't have + V3 (chắc chắn không thể đã); might/could have + V3 (có lẽ đã).",
                                "Rút kinh nghiệm quá khứ: should(n't) have + V3 (đáng lẽ nên / không nên làm).",
                                "needn't have + V3 (đã lỡ làm việc hóa ra không cần) ≠ didn't need to + V (không cần nên đã không làm).",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp trực tiếp từ Present Modals of Deduction (B1 Unit 7) lên hệ thống Past Modals toàn diện bậc B2!",
                                "next": "Bài 2.3 đọc nghiên cứu tình huống (case study) về văn hóa 'Blameless Post-Mortem' tại các tổ chức công nghệ hàng đầu.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U2.2] Chọn câu suy luận phủ định quá khứ ĐÚNG ngữ pháp hoàn toàn:",
                                [
                                    "Minh can't have leaked the draft; he was on a flight without Wi-Fi when the link appeared.",
                                    "Minh mustn't have leaked the confidential draft; he was on a long flight without Wi-Fi when it appeared.",
                                    "Minh shouldn't have leak the confidential draft because he was on an international flight without Wi-Fi.",
                                    "Minh couldn't had leaked the draft yesterday afternoon since his phone had zero cellular signal.",
                                ],
                                "Minh can't have leaked the draft; he was on a flight without Wi-Fi when the link appeared.",
                                "Suy luận chắc chắn KHÔNG thể đã xảy ra trong quá khứ dùng 'can't have + V3' (KHÔNG dùng 'mustn't have').",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "[B2 U2.2] Tình huống: Bạn đã tốn 2 tiếng in 50 bản tài liệu giấy, nhưng đến hội thảo mới thấy ban tổ chức đã gửi bản PDF và không ai dùng giấy. Câu nào diễn đạt ĐÚNG sắc thái nhất?",
                                [
                                    "I needn't have printed fifty paper copies—everyone used the PDF instead.",
                                    "I didn't need to print fifty paper copies, so I left the printer off.",
                                    "I mustn't have printed fifty paper copies.",
                                    "I can't have printed fifty paper copies yesterday.",
                                ],
                                "I needn't have printed fifty paper copies—everyone used the PDF instead.",
                                "'needn't have + V3' diễn tả chính xác hành động ĐÃ làm rồi nhưng hóa ra không cần thiết.",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "[B2 U2.2] Chia Past Modal rút kinh nghiệm với 'delegate' (3 từ cách nhau 1 dấu cách): 'Looking back, the manager ____ ____ ____ (should / delegate) the logistics earlier.'",
                                ["should have delegated"],
                                "Rút kinh nghiệm đáng lẽ nên làm trong quá khứ: 'should have + V3' ('should have delegated').",
                                "should + have + V3",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u2-l3-blameless-postmortem-reading",
                        "title": "Bài 2.3: Đọc hiểu — Văn hóa 'Phân tích Sự cố Không Đổ lỗi' (Blameless Post-Mortem)",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài viết quản trị tổ chức bậc B2 (~250 từ), phân biệt giữa trách nhiệm giải trình (accountability) và văn hóa trừng phạt, đồng thời rút ra bài học hệ thống.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Đọc hiểu văn bản phân tích quản trị bậc B2 chứa lập luận nhân–quả sâu và cấu trúc Past Modals.",
                                "Phân biệt hiểu lầm phổ biến ('blameless means zero accountability') với thực tiễn đúng của các tổ chức hiệu suất cao.",
                            ],
                            "introduction": "Khi một lỗi phần mềm hay sai sót vận hành làm gián đoạn khách hàng, phản ứng bản năng của nhiều tổ chức là tìm 'ai đã bấm nút sai'. Bài đọc B2 này lý giải vì sao các đội ngũ hàng đầu lại chuyển sang mô hình 'Blameless Post-Mortem'.",
                            "reading": {
                                "title": "Fixing Systems, Not Scapegoats: The Case for Blameless Post-Mortems",
                                "text": "Whenever a major service outage or costly operational mistake occurs, the instinctive reaction in traditional workplaces is to hunt for a culprit. Someone must have ignored a checklist, managers assume, or an engineer shouldn't have deployed code on a Friday afternoon. Yet research in aviation safety and software engineering reveals a striking paradox: organizations that punish honest oversights actually suffer more repeat failures, not fewer.\n\nWhy? When employees fear humiliation or dismissal, they hide minor warnings until small cracks turn into full-scale crises. To break that cycle, high-reliability teams practice 'blameless post-mortems'—structured review meetings held after an incident. The core assumption is that skilled professionals come to work intending to do a good job; if a single human slip could bring down an entire checkout system, the system itself should have had stronger safeguards, such as automated testing or peer approvals.\n\nCritics sometimes misunderstand the term, worrying that a blameless review eliminates accountability. In reality, the opposite is true. True accountability means taking ownership of documenting exactly what happened, identifying what safeguards might have prevented the failure, and completing proactive fixes so no future teammate can stumble over the same trap. In mature teams, psychological safety and high standards are not opposites—they reinforce each other.",
                                "translation": "Mỗi khi một sự cố gián đoạn dịch vụ lớn hoặc sai sót vận hành tốn kém xảy ra, phản ứng bản năng ở các công sở truyền thống là truy tìm thủ phạm. Các quản lý cho rằng chắc hẳn ai đó đã phớt lờ danh mục kiểm tra, hoặc một kỹ sư đáng lẽ không nên triển khai mã nguồn vào chiều thứ Sáu. Thế nhưng nghiên cứu trong an toàn hàng không và kỹ thuật phần mềm chỉ ra một nghịch lý đáng chú ý: các tổ chức trừng phạt những sơ suất vô tình thực chất lại hứng chịu nhiều lỗi lặp lại hơn, chứ không ít đi.\n\nTại sao? Khi nhân viên sợ bị bẽ mặt hoặc sa thải, họ che giấu các cảnh báo nhỏ cho đến khi những vết nứt nhỏ biến thành khủng hoảng toàn diện. Để phá vỡ vòng lặp đó, các đội ngũ độ tin cậy cao thực hành 'phân tích sau sự cố không đổ lỗi' (blameless post-mortems) — các buổi rà soát có cấu trúc tổ chức sau sự cố. Giả định cốt lõi là các chuyên gia có năng lực đều đi làm với thiện chí hoàn thành tốt công việc; nếu chỉ một cú trượt tay của một cá nhân có thể đánh sập cả hệ thống thanh toán, thì bản thân hệ thống đáng lẽ phải có các hàng rào bảo vệ mạnh hơn, như kiểm thử tự động hoặc phê duyệt chéo.\n\nNgười phản biện đôi khi hiểu nhầm thuật ngữ này, lo rằng rà soát không đổ lỗi sẽ triệt tiêu trách nhiệm giải trình. Trên thực tế, điều ngược lại mới đúng. Trách nhiệm giải trình thực sự nghĩa là chủ động ghi nhận chính xác điều đã xảy ra, xác định những hàng rào nào có thể đã ngăn được lỗi và hoàn tất các bản sửa chủ động để không đồng đội nào trong tương lai vấp phải cái bẫy tương tự. Ở những đội ngũ trưởng thành, an toàn tâm lý và tiêu chuẩn cao không đối lập — chúng củng cố lẫn nhau.",
                                "key_vocabulary": [
                                    {"word": "scapegoat / culprit", "meaning": "người giơ đầu chịu báng / thủ phạm bị quy kết"},
                                    {"word": "striking paradox", "meaning": "nghịch lý đáng chú ý"},
                                    {"word": "safeguard", "meaning": "hàng rào bảo vệ, cơ chế phòng ngừa lỗi"},
                                    {"word": "psychological safety", "meaning": "sự an toàn tâm lý (dám nói thật rủi ro mà không sợ bị trù dập)"},
                                ],
                                "strategy_tips": [
                                    "Chú ý đoạn 3 dùng kỹ thuật phản biện kinh điển của văn học thuật B2: 'Critics sometimes misunderstand..., worrying that... In reality, the opposite is true.'",
                                ],
                                "comprehension_questions": [
                                    "Why do organizations that punish honest oversights often experience more repeat failures?",
                                    "How does the author define 'true accountability' in a blameless post-mortem?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Phân tích mạch lập luận 3 đoạn của bài đọc B2",
                                "steps": [
                                    "Đoạn 1 (Nghịch lý): Phạt sơ suất vô tình -> gây nhiều lỗi lặp lại hơn.",
                                    "Đoạn 2 (Cơ chế & Giải pháp): Sợ bị phạt -> giấu cảnh báo nhỏ -> khủng hoảng -> cần Blameless Post-Mortem gia cố hàng rào hệ thống.",
                                    "Đoạn 3 (Bác bỏ hiểu lầm): Blameless KHÔNG xóa bỏ accountability mà biến nó thành hành động chủ động bảo vệ hệ thống.",
                                ],
                                "worked_example": "Câu chốt B2 xuất sắc: 'Psychological safety and high standards are not opposites—they reinforce each other.'",
                            },
                            "independent_practice": {
                                "title": "Viết 2 câu bình luận về văn hóa không đổ lỗi",
                                "task": "Nêu quan điểm của bạn về Blameless Post-Mortem, sử dụng ít nhất 1 Past Modal ('should have had' / 'might have prevented') và từ 'accountability'.",
                                "self_check": ["Bạn đã tránh nhầm lẫn giữa 'không đổ lỗi' với 'thiếu trách nhiệm' chưa?"],
                            },
                            "summary": [
                                "Văn hóa trừng phạt khiến nhân viên che giấu lỗi nhỏ; văn hóa Blameless Post-Mortem tập trung gia cố hàng rào hệ thống (safeguards) và nâng cao trách nhiệm giải trình thực chất.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp từ vựng Unit 2.1 (oversight, accountability, proactive) và Past Modals Unit 2.2 ('must have ignored', 'shouldn't have deployed', 'might have prevented').",
                                "next": "Bài 2.4 luyện nghe một buổi họp Post-Mortem thật sau sự cố hội thảo trực tuyến.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U2.3] Vì sao các tổ chức trừng phạt sơ suất vô tình lại thường gặp NHIỀU sự cố lặp lại hơn theo đoạn 1–2?",
                                [
                                    "Because employees fear punishment and hide small warning signs until they grow into major crises.",
                                    "Because engineers stop using automated testing whenever managers are strict.",
                                    "Because aviation safety rules do not apply to software teams.",
                                    "Because blameless post-mortems remove all performance standards.",
                                ],
                                "Because employees fear punishment and hide small warning signs until they grow into major crises.",
                                "Đoạn 2 giải thích trực tiếp: 'When employees fear humiliation or dismissal, they hide minor warnings until small cracks turn into full-scale crises.'",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B2 U2.3] Theo tác giả ở đoạn 3, 'trách nhiệm giải trình thực sự' (true accountability) trong blameless post-mortem có nghĩa là gì?",
                                [
                                    "Taking ownership of documenting what happened and implementing proactive safeguards so the error cannot recur",
                                    "Identifying a single junior employee to blame quickly so the executive review meeting concludes on schedule",
                                    "Hiding operational failures and skipping written reviews altogether so team morale stays superficially high",
                                    "Requiring senior directors to execute every routine checklist personally rather than delegating operational tasks",
                                ],
                                "Taking ownership of documenting what happened and implementing proactive safeguards so the error cannot recur",
                                "Đoạn 3 định nghĩa rõ: chủ động ghi nhận sự việc, xác định hàng rào phòng ngừa và hoàn tất bản sửa chủ động.",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "[B2 U2.3] Tác giả cho rằng an toàn tâm lý (psychological safety) và tiêu chuẩn làm việc cao luôn mâu thuẫn không thể cùng tồn tại.",
                                False,
                                "Sai — câu cuối khẳng định: 'psychological safety and high standards are not opposites—they reinforce each other.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u2-l4-incident-review-listening",
                        "title": "Bài 2.4: Luyện nghe — Cuộc họp Rút kinh nghiệm Sau Sự cố (Blameless Post-Mortem)",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu buổi họp phân tích sự cố hội thảo trực tuyến (webinar) ở tốc độ chuẩn B2, phân biệt nguyên nhân bị loại trừ ('can't have been'), nguyên nhân thật ('must have been') và 2 hành động khắc phục.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Theo dõi suy luận loại trừ bằng Past Modals trong đối thoại chuyên môn (can't have caused, must have blocked, should have tested, needn't have paid).",
                                "Ghi nhận chính xác các bước hành động chủ động (proactive safeguards) cho lần tổ chức tiếp theo.",
                            ],
                            "introduction": "Hãy lắng nghe một buổi họp post-mortem mẫu mực sau khi 80 khách mời không vào được phòng webinar đúng giờ — xem trưởng nhóm Thảo và kỹ thuật viên Khải tìm ra nguyên nhân gốc mà không đổ lỗi ra sao!",
                            "listening": _b2_listening(
                                "Thảo (Trưởng ban tổ chức) và Khải (Phụ trách kỹ thuật) tiến hành buổi rà soát không đổ lỗi sau sự cố trễ 12 phút ở buổi hội thảo trực tuyến hôm qua.",
                                "Thao: Thanks for putting together the timeline, Khai. Just to set the tone—we're here to strengthen our checklist, not point fingers. What caused eighty attendees to get locked out for twelve minutes yesterday?\nKhai: At first I worried our video platform must have crashed, but the server logs show 100 percent uptime, so it can't have been a platform outage. Looking closer, the registration link sent in Monday's reminder email still pointed to our old rehearsal room.\nThao: Oh, I see! That must have been an honest oversight when the marketing draft was copied over. Honestly, I take ownership too—I shouldn't have approved the final email without clicking the join link myself from an incognito window.\nKhai: And we should have delegated a dedicated test attendee to verify the full signup flow twenty-four hours in advance. Also, we needn't have paid for the emergency backup streaming tool—switching everyone to the live link solved it in minutes once we spotted the wrong URL.\nThao: Great takeaway. Let's add two proactive safeguards to our standard playbook: first, a mandatory link verification step signed off by two people; second, sending a short apology email with the webinar recording to everyone who waited.",
                                "Thảo: Cảm ơn Khải đã tổng hợp lại mốc thời gian. Để thống nhất tinh thần từ đầu nhé — chúng ta ở đây để củng cố quy trình kiểm tra chứ không chỉ trích cá nhân. Điều gì đã khiến tám mươi người tham dự không vào được phòng suốt mười hai phút hôm qua?\nKhải: Ban đầu em lo nền tảng video chắc hẳn đã bị sập, nhưng nhật ký máy chủ cho thấy hoạt động 100%, nên chắc chắn không thể là lỗi gián đoạn nền tảng. Kiểm tra kỹ hơn thì đường link đăng ký gửi trong email nhắc lịch hôm thứ Hai vẫn trỏ về phòng chạy thử cũ.\nThảo: À, chị hiểu rồi! Đó chắc hẳn là một sơ suất vô tình khi sao chép bản nháp marketing sang. Thật lòng chị cũng nhận trách nhiệm — đáng lẽ chị không nên duyệt email cuối cùng mà chưa tự bấm thử đường link tham gia ở cửa sổ ẩn danh.\nKhải: Và tụi mình cũng đáng lẽ nên phân công riêng một người đóng vai khách mời kiểm tra toàn bộ quy trình đăng ký trước hai mươi bốn giờ. Ngoài ra, tụi mình đã không cần phải trả tiền mua công cụ phát dự phòng khẩn cấp — chỉ cần chuyển mọi người sang link thật là giải quyết xong trong vài phút ngay khi phát hiện sai URL.\nThảo: Bài học rất sắc đáng. Hãy bổ sung hai hàng rào chủ động vào sổ tay quy trình chuẩn: thứ nhất, bước xác minh link bắt buộc có hai người ký duyệt; thứ hai, gửi email xin lỗi ngắn kèm bản ghi hình hội thảo cho tất cả những người đã chờ.",
                                [
                                    "not point fingers (không chỉ trích đổ lỗi cá nhân)",
                                    "100 percent uptime (thời gian hoạt động ổn định 100%)",
                                    "an incognito window (cửa sổ trình duyệt ẩn danh)",
                                    "standard playbook (sổ tay quy trình vận hành chuẩn)",
                                ],
                                "Tách rõ 3 nhóm Past Modals trong bài nghe: [Loại trừ: can't have been platform outage] -> [Nguyên nhân gốc: old rehearsal URL] -> [Lỡ tốn tiền thừa: needn't have paid for backup streaming tool].",
                            ),
                            "guided_practice": {
                                "title": "Báo cáo nhanh Post-Mortem từ bài nghe",
                                "steps": [
                                    "Nguyên nhân bị loại trừ: Nền tảng video sập (uptime 100%).",
                                    "Nguyên nhân thực sự: Email nhắc lịch thứ Hai chép nhầm link phòng chạy thử cũ (honest oversight).",
                                    "Chi phí không cần thiết đã lỡ chi: Emergency backup streaming tool ('needn't have paid').",
                                    "2 hàng rào mới: 2 người xác minh link bắt buộc + gửi email xin lỗi kèm bản ghi hình webinar.",
                                ],
                                "worked_example": "Trưởng nhóm Thảo thể hiện leadership ra sao? -> Tự nhận trách nhiệm ('I shouldn't have approved...') và tập trung sửa quy trình.",
                            },
                            "independent_practice": {
                                "title": "Tóm tắt sự cố trong 3 câu dùng Past Modals",
                                "task": "Dùng 1 câu 'can't have been', 1 câu 'must have been' và 1 câu 'should have' để tóm tắt sự cố webinar trên.",
                                "self_check": ["Tất cả động từ sau 'have' đã ở dạng V3 chuẩn chưa?"],
                            },
                            "summary": [
                                "Cuộc họp Post-Mortem chuẩn B2 tách rõ: bằng chứng loại trừ (can't have) -> nguyên nhân gốc (must have) -> chi phí/việc thừa (needn't have) -> hành động khắc phục (proactive safeguards).",
                            ],
                            "knowledge_connection": {
                                "previous": "Luyện nghe sống động tất cả các Past Modals Unit 2.2 cùng tư duy Blameless Post-Mortem Unit 2.3.",
                                "next": "Bài 2.5 thực hành Nói góp ý xây dựng & Viết Báo cáo Rút kinh nghiệm Sự cố (Incident Review Report) 170 từ.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U2.4] Nguyên nhân gốc rễ thực sự khiến 80 khách mời bị trễ 12 phút là gì?",
                                [
                                    "Monday's reminder email accidentally linked to the old rehearsal room instead of the live room.",
                                    "The video platform experienced a major server outage with zero uptime.",
                                    "Khai forgot to buy an emergency backup streaming tool in time.",
                                    "Eighty attendees typed the wrong password into their browsers.",
                                ],
                                "Monday's reminder email accidentally linked to the old rehearsal room instead of the live room.",
                                "Khải xác nhận server uptime 100% và nguyên nhân là: 'the registration link sent in Monday's reminder email still pointed to our old rehearsal room.'",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B2 U2.4] Khải nhận xét điều gì về công cụ phát dự phòng khẩn cấp (emergency backup streaming tool)?",
                                [
                                    "They paid for it, though it turned out to be unnecessary once they fixed the wrong URL.",
                                    "They avoided paying for it because the operations team negotiated a complimentary emergency trial.",
                                    "It proved to be the only backup platform that prevented the quarterly partner webinar from crashing.",
                                    "They intend to upgrade to a double-capacity subscription for the same streaming tool next month.",
                                ],
                                "They paid for it, though it turned out to be unnecessary once they fixed the wrong URL.",
                                "Khải dùng 'we needn't have paid for the emergency backup streaming tool' — nghĩa là ĐÃ trả tiền nhưng hóa ra không cần thiết.",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "[B2 U2.4] Thảo tự nhận trách nhiệm rằng đáng lẽ chị không nên duyệt email cuối cùng khi chưa tự bấm kiểm tra link.",
                                True,
                                "Đúng — Thảo nói rõ: 'I take ownership too—I shouldn't have approved the final email without clicking the join link myself from an incognito window.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u2-l5-feedback-report-speaking-writing",
                        "title": "Bài 2.5: Nói & Viết — Đưa Góp ý Xây dựng & Viết Báo cáo Rút kinh nghiệm (Incident Report)",
                        "skill_focus": "mixed",
                        "objective": "Đưa ra phản hồi phê bình mang tính xây dựng bằng khung SBI (Situation–Behavior–Impact) và viết báo cáo rút kinh nghiệm ngắn chuẩn B2 (160–190 từ).",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Vận dụng mô hình SBI (Situation – Behavior – Impact) để đưa constructive criticism sắc bén mà vẫn giữ sự an toàn tâm lý.",
                                "Viết Incident Review Report / Post-Mortem Summary chuyên nghiệp gồm 4 mục: Summary, Root Cause (Past Modals), Lessons Learned, Proactive Safeguards.",
                            ],
                            "introduction": "Biết viết một báo cáo rút kinh nghiệm khách quan, không đổ lỗi và đề xuất quy trình phòng ngừa là kỹ năng quản trị đáng giá bậc B2 dùng được ở mọi doanh nghiệp quốc tế.",
                            "speaking": {
                                "topic": "Đưa góp ý mang tính xây dựng cho một thành viên trong nhóm theo mô hình SBI",
                                "scenario": "Một đồng nghiệp gửi báo cáo cho khách hàng mà quên kiểm tra lại số liệu bảng biểu; bạn trao đổi riêng để giúp họ rút kinh nghiệm và gia cố quy trình chung.",
                                "useful_phrases": [
                                    "I'd like to share some constructive feedback about yesterday's client report.",
                                    "First, your analysis section was really clear and well structured.",
                                    "However, one table had outdated Q2 numbers, which might have confused the client.",
                                    "Looking back, we should have built a peer-review step into our schedule before sending.",
                                    "How can we delegate the final data check next time so neither of us misses it?",
                                ],
                                "prompts": [
                                    "Situation: Specify when and where without generalizing ('yesterday's report', not 'you always').",
                                    "Behavior & Impact: Focus on the observable action and its impact on stakeholders.",
                                    "Next step: Propose a shared proactive safeguard rather than blaming.",
                                ],
                                "sample_dialogue": [
                                    "Manager: Hi Nam, thanks for pulling together yesterday's quarterly deck so fast—the visual layout was sharp.",
                                    "Nam: Thanks! Did the client have any questions?",
                                    "Manager: One small thing to flag: slide six still showed last month's budget figure, which might have caused brief confusion before I clarified it.",
                                    "Nam: Oh no, that must have been an oversight when I updated the appendix. I should have double-checked every chart.",
                                    "Manager: I appreciate you taking ownership. Honestly, I shouldn't have asked for it with only two hours' notice either. Going forward, let's build a mandatory 15-minute peer review into our workflow.",
                                    "Nam: That's a great safeguard—I'll add it to our checklist today.",
                                ],
                                "pronunciation_focus": "Đọc mượt dạng rút gọn chuẩn tự nhiên của Past Modals: 'must've' (/ˈmʌs.təv/), 'should've' (/ˈʃʊd.əv/), 'shouldn't have' (/ˈʃʊd.ənt əv/).",
                                "tips": "Tránh từ cực đoan 'always / never' khi góp ý; luôn bám sát sự kiện cụ thể và chốt bằng quy trình phòng ngừa chung.",
                            },
                            "writing": {
                                "task": "Viết một Báo cáo Rút kinh nghiệm sau Sự cố (Incident Review Summary, 160–190 từ) về một sự cố vận hành/hội thảo hoặc giao hàng trễ: nêu tóm tắt tác động, phân tích nguyên nhân gốc bằng Past Modals và đề xuất 2 hàng rào phòng ngừa chủ động.",
                                "word_count_target": "160–190 từ",
                                "structure_guide": [
                                    "Tiêu đề: Incident Review Report – [Tên sự cố & Ngày]",
                                    "1. Incident Summary: Tóm tắt ngắn tác động thực tế (ai bị ảnh hưởng, bao lâu).",
                                    "2. Root Cause Analysis: Dùng Past Modals (can't have been..., must have been...) để loại trừ giả thuyết sai & chỉ rõ nguyên nhân gốc.",
                                    "3. Lessons Learned & Proactive Safeguards: Dùng 'should have + V3' và nêu 2 hành động phòng ngừa cụ thể có người chịu trách nhiệm.",
                                ],
                                "checklist": [
                                    "Giữ giọng văn khách quan, không đổ lỗi cá nhân (blameless)?",
                                    "Sử dụng chính xác ít nhất 3 Past Modals khác nhau (must have, can't have, should have, needn't have)?",
                                    "Độ dài 160–190 từ và có ít nhất 2 hàng rào phòng ngừa cụ thể?",
                                ],
                                "sample_answer": "Incident Review Report – Annual Partner Webinar Access Delay\n\n1. Summary: On Tuesday at 9:00 a.m., eighty registered partners were unable to join our live webinar for twelve minutes. Once the correct link was resent, the session proceeded smoothly and full attendance was restored.\n\n2. Root Cause Analysis: Server telemetry confirmed 100 percent platform uptime, so the delay can't have been caused by a vendor outage. Investigation showed that Monday's reminder email still contained the old rehearsal room URL—an honest oversight during template duplication. Furthermore, we needn't have purchased an emergency backup streaming license, as redirecting users to the live URL resolved the issue immediately.\n\n3. Lessons Learned & Proactive Safeguards: In hindsight, our team should have verified the final email link from an incognito browser and delegated a mock attendee test twenty-four hours beforehand. To uphold real accountability, we are introducing two permanent safeguards this week: mandatory two-person link sign-off before every broadcast, and an automated pre-event checklist owned by the operations lead. Together, these transparent controls will protect future broadcasts and steadily rebuild partner confidence.",
                                "sample_vi": "Báo cáo Rà soát Sự cố – Gián đoạn Truy cập Hội thảo Đối tác Thường niên\n\n1. Tóm tắt: Lúc 9:00 sáng thứ Ba, tám mươi đối tác đã đăng ký không thể tham gia hội thảo trực tuyến trong mười hai phút. Ngay khi đường link đúng được gửi lại, buổi họp diễn ra suôn sẻ và số lượng tham dự được khôi phục hoàn toàn.\n\n2. Phân tích Nguyên nhân Gốc: Dữ liệu máy chủ xác nhận thời gian hoạt động nền tảng đạt 100%, nên sự chậm trễ chắc chắn không thể do lỗi gián đoạn nhà cung cấp. Quá trình rà soát cho thấy email nhắc lịch thứ Hai vẫn chứa URL phòng chạy thử cũ — một sơ suất vô tình khi nhân bản mẫu. Ngoài ra, nhóm đã không cần phải mua gói phát dự phòng khẩn cấp, vì chuyển hướng người dùng sang URL thật đã giải quyết sự cố ngay lập tức.\n\n3. Bài học & Hàng rào Phòng ngừa Chủ động: Nhìn lại, nhóm đáng lẽ nên kiểm tra link email cuối cùng trên trình duyệt ẩn danh và phân công một lượt kiểm thử giả lập khách mời trước hai mươi bốn giờ. Để duy trì trách nhiệm giải trình thực chất, tuần này chúng tôi triển khai hai hàng rào cố định: ký duyệt link bắt buộc bởi hai người trước mọi buổi phát sóng, và danh mục kiểm tra tự động trước sự kiện do trưởng vận hành phụ trách.",
                                "common_errors": [
                                    "Chỉ đích danh đổ lỗi cá nhân ('Lan made a terrible mistake') thay vì tập trung vào lỗi quy trình.",
                                    "Viết sai Past Modal ('can't had been', 'mustn't have been').",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra nhanh 3 cụm dẫn bài học chuẩn B2",
                                "steps": [
                                    "In hindsight, ... should have + V3 (Nhìn lại thì đáng lẽ nên...).",
                                    "Server logs confirmed..., so it can't have been... (Nhật ký xác nhận..., nên chắc chắn không thể do...).",
                                    "To uphold accountability, we are introducing... (Để đề cao trách nhiệm giải trình, chúng tôi triển khai...).",
                                ],
                                "worked_example": "'In hindsight,' là cụm trạng ngữ cực kỳ tự nhiên và học thuật để dẫn sang 'should have + V3'.",
                            },
                            "independent_practice": {
                                "title": "Viết Incident Review Report 175 từ của riêng bạn",
                                "task": "Chọn 1 sự cố nhỏ trong học tập hoặc công việc và viết đủ 3 mục theo structure_guide.",
                                "self_check": ["Báo cáo đã khách quan, không đổ lỗi và sử dụng đúng ít nhất 3 Past Modals chưa?"],
                            },
                            "summary": [
                                "Góp ý xây dựng (SBI) và Báo cáo sự cố không đổ lỗi (Blameless Incident Report) là hai công cụ thực chiến đỉnh cao của tiếng Anh công sở B2.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng kết toàn bộ Unit 2 và Chương 1 (Giao tiếp điều hành & Năng lực lãnh đạo).",
                                "next": "Hoàn thành Unit 2 & Chương 1 Assessment để sang Chương 2 (Vấn đề Xã hội & Đạo đức Công nghệ số)!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U2.5] Câu nào thể hiện tốt nhất giọng văn 'Blameless Post-Mortem' chuẩn B2 trong báo cáo sự cố?",
                                [
                                    "In hindsight, our workflow should have included a mandatory two-person link check before sending the email.",
                                    "Obviously, the junior intern was careless and mustn't have copied the outdated URL into the invitation email.",
                                    "We didn't need to buy an emergency backup streaming tool yesterday, so we bought it by mistake anyway.",
                                    "The broadcast error can't had been caused by our main server because all automated access logs look clean.",
                                ],
                                "In hindsight, our workflow should have included a mandatory two-person link check before sending the email.",
                                "Tập trung cải thiện quy trình ('our workflow should have included...') thay vì công kích cá nhân và chia đúng 'should have + V3'.",
                                "grammar_practice",
                                10,
                            ),
                            _order(
                                "[B2 U2.5] Sắp xếp thành câu phân tích chi phí thừa chuẩn Past Modal:",
                                ["We", "needn't", "have", "purchased", "an", "emergency", "backup", "streaming", "license."],
                                "Cấu trúc 'S + needn't have + V3' cho hành động đã làm nhưng hóa ra không cần thiết.",
                                15,
                            ),
                            _fill(
                                "[B2 U2.5] Điền 1 từ hoàn thành cụm trạng ngữ 'nhìn lại sau sự việc': 'In ____, we should have run a full dress rehearsal two days earlier.'",
                                ["hindsight"],
                                "'In hindsight,' = nhìn lại sau khi sự việc đã xảy ra (cụm cực hay đi với 'should have + V3').",
                                "9 chữ cái, bắt đầu bằng h",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B2 Unit 2 Assessment] Chọn câu sử dụng Past Modals ĐÚNG hoàn toàn ở cả hai vế:",
                        [
                            "The server showed 100% uptime, so it can't have crashed; someone must have pasted the wrong URL by oversight.",
                            "The server showed 100% uptime, so it mustn't have crashed; someone should have pasted the wrong URL.",
                            "We didn't need to print fifty copies, so we printed them anyway and wasted paper.",
                            "She ought to has delegated the testing earlier instead of micromanaging.",
                        ],
                        "The server showed 100% uptime, so it can't have crashed; someone must have pasted the wrong URL by oversight.",
                        "Loại trừ bằng bằng chứng -> 'can't have + V3'; suy luận nguyên nhân hợp lý nhất -> 'must have + V3'.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[B2 Unit 2 Assessment] Chọn câu phân biệt ĐÚNG 'needn't have + V3' vs. 'didn't need to + V':",
                        [
                            "We needn't have rushed to book a courier because the client later accepted a digital signature.",
                            "We needn't have booked an express courier yesterday morning, so we decided not to call one.",
                            "We didn't need to booking a courier yesterday afternoon because the client accepted our emailed PDF.",
                            "We shouldn't had rushed to book a courier before checking whether the client preferred a digital file.",
                        ],
                        "We needn't have rushed to book a courier because the client later accepted a digital signature.",
                        "ĐÃ vội đặt chuyển phát rồi nhưng sau đó mới biết không cần -> dùng 'needn't have + V3'.",
                        "grammar_practice",
                        15,
                    ),
                    _fill(
                        "[B2 Unit 2 Assessment] Điền 1 danh từ nghĩa là 'trách nhiệm giải trình' (KHÔNG phải kế toán): 'Psychological safety strengthens real ____ rather than eliminating it.'",
                        ["accountability"],
                        "'accountability' = trách nhiệm giải trình (khác 'accounting' = kế toán).",
                        "14 chữ cái, bắt đầu bằng a",
                        15,
                    ),
                    _tf(
                        "[B2 Unit 2 Assessment] Trong tiếng Anh, ta có thể nói 'He mustn't have received my message' để suy đoán rằng anh ấy chắc chắn chưa nhận được tin nhắn.",
                        False,
                        "Sai — suy luận phủ định quá khứ phải dùng 'He can't have received my message' (hoặc 'might not have received' nếu chưa chắc chắn).",
                        15,
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[B2 Chương 1] Chọn câu ĐÚNG ngữ pháp hoàn toàn kết hợp Future Perfect & Past Modal:",
                [
                    "We should have aligned stakeholders earlier, yet by next Friday we will have finalized the full feasibility study.",
                    "We should had aligned stakeholders earlier, yet by Friday will arrive we finalize the study.",
                    "The team mustn't have misread the brief, and at 3 p.m. tomorrow we will have piloted it.",
                    "By next month, our director will be led the division for six years.",
                ],
                "We should have aligned stakeholders earlier, yet by next Friday we will have finalized the full feasibility study.",
                "'should have + V3' (rút kinh nghiệm quá khứ) và 'by next Friday + will have + V3' (Future Perfect) hoàn toàn chuẩn xác.",
                "grammar_practice",
                15,
            ),
            _mcq(
                "[B2 Chương 1] Chọn cặp từ hoàn chỉnh: 'Rather than ____ every detail, effective leaders ____ tasks and remain ____ about risks.'",
                ["micromanaging / delegate / transparent", "delegating / micromanage / blunt", "blaming / account / reactive", "aligning / oversee / feasible"],
                "micromanaging / delegate / transparent",
                "Ba thuật ngữ quản trị cốt lõi của Chương 1 khớp hoàn toàn về nghĩa và ngữ pháp.",
                "vocabulary_practice",
                15,
            ),
            _fill(
                "[B2 Chương 1] Điền 2 từ (cách nhau 1 dấu cách, dùng phủ định của should + have): 'Leaving the tax row out was an honest oversight, so we ____ ____ blamed the junior analyst.'",
                ["shouldn't have", "should not have"],
                "Phê bình điều đáng lẽ không nên làm trong quá khứ: 'shouldn't have + V3 (blamed)' (hoặc 'should not have').",
                "dạng phủ định của should + have",
                15,
            ),
            _order(
                "[B2 Chương 1] Sắp xếp thành câu hỏi lịch trình trang trọng chuẩn B2:",
                ["Will", "you", "be", "attending", "Friday's", "stakeholder", "briefing?"],
                "Câu hỏi lịch sự bằng Future Continuous: 'Will you be attending...?'",
                15,
            ),
        ],
    },
    # =========================================================================
    # MODULE 2: SOCIAL ISSUES & DIGITAL SOCIETY (UNITS 3–4)
    # =========================================================================
    {
        "title": "Chương 2: Vấn đề Xã hội & Xã hội Số – Đạo đức Công nghệ",
        "description": "Phân tích chính sách xã hội, bất bình đẳng đô thị bằng Câu bị động nâng cao & Causative (have/get something done), và tranh luận về trí tuệ nhân tạo, quyền dữ liệu bằng Động từ tường thuật chuyên sâu (Reporting Verbs).",
        "objectives": [
            "Sử dụng thành thạo Câu bị động nâng cao (Present/Past Continuous Passive, Future/Modal Passive, Causative 'have/get something done') trong văn bản xã hội – chính sách.",
            "Thay thế 'said/told' đơn điệu bằng hệ thống Reporting Verbs bậc B2 theo đúng cấu trúc động từ (insist on + V-ing, urge someone to V, deny + V-ing, warn against + V-ing, propose that S + (should) + V).",
            "Đọc hiểu bài phân tích xã hội – đạo đức AI, nghe hiểu tọa đàm chuyên đề và viết bài phân tích chính sách chuẩn CEFR B2.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 3: SOCIAL ISSUES, INEQUALITY & CIVIC RESPONSIBILITY
            # -----------------------------------------------------------------
            {
                "title": "Unit 3: Social Issues, Inequality & Civic Responsibility",
                "description": "Từ vựng chính sách xã hội – bình đẳng cơ hội và làm chủ Advanced Passive Constructions (Continuous Passive & Causative have/get something done).",
                "lessons": [
                    {
                        "slug": "en-b2-u3-l1-social-issues-civic-vocab",
                        "title": "Bài 3.1: Vấn đề Xã hội, Bất bình đẳng Cơ hội & Trách nhiệm Công dân",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 5 cụm từ chính sách xã hội bậc B2 (income inequality, affordable housing, social mobility, civic engagement, bridge the gap).",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Thảo luận các vấn đề xã hội hiện đại bằng thuật ngữ chính xác: affordable housing, social mobility, digital divide, civic engagement.",
                                "Sử dụng động từ học thuật chỉ giải pháp chính sách: bridge the gap, allocate funding, address root causes, subsidize.",
                            ],
                            "introduction": "Ở bậc B2, khi bàn về giáo dục, nhà ở hay khoảng cách giàu nghèo, bạn cần vượt xa cụm 'rich and poor people' của sơ cấp để dùng ngôn ngữ chính sách sắc nét như 'bridge the digital divide' hay 'expand affordable housing'.",
                            "vocabulary": [
                                {
                                    "word": "affordable housing",
                                    "reading": "/əˈfɔːr.də.bəl ˈhaʊ.zɪŋ/",
                                    "pos": "noun phrase (uncountable)",
                                    "meaning": "nhà ở giá cả phải chăng phù hợp thu nhập người lao động",
                                    "example": "Rapid urban growth has created a severe shortage of affordable housing near transit hubs.",
                                    "example_vi": "Đô thị hóa nhanh đã tạo ra tình trạng thiếu hụt nghiêm trọng nhà ở giá phải chăng gần các đầu mối giao thông.",
                                    "collocations": ["shortage of affordable housing", "invest in affordable housing"],
                                    "context": "'housing' là danh từ KHÔNG đếm được (KHÔNG viết 'housings').",
                                    "common_mistake": "Viết 'affordable housings' hoặc nhầm 'affordable' (vừa túi tiền) với 'cheap' (rẻ tiền, đôi khi hàm ý kém chất lượng).",
                                },
                                {
                                    "word": "social mobility",
                                    "reading": "/ˌsoʊ.ʃəl moʊˈbɪl.ə.ti/",
                                    "pos": "noun phrase (uncountable)",
                                    "meaning": "dịch chuyển xã hội (khả năng cải thiện mức sống/vị thế qua học vấn và nỗ lực)",
                                    "example": "Accessible public universities play a vital role in boosting upward social mobility.",
                                    "example_vi": "Các trường đại học công lập dễ tiếp cận đóng vai trò thiết yếu trong việc thúc đẩy dịch chuyển xã hội đi lên.",
                                    "collocations": ["upward social mobility", "promote social mobility"],
                                    "context": "Thuật ngữ xã hội học rất đắt giá trong bài luận IELTS/Cambridge B2.",
                                    "common_mistake": "Nhầm với 'mobile phones' hay giao thông đi lại ('mobility' ở đây chỉ sự tiến thân xã hội).",
                                },
                                {
                                    "word": "bridge the gap / digital divide",
                                    "reading": "/brɪdʒ ðə ɡæp/ — /ˈdɪdʒ.ə.təl dɪˈvaɪd/",
                                    "pos": "verb phrase / noun phrase",
                                    "meaning": "thu hẹp khoảng cách / khoảng cách tiếp cận công nghệ số giữa các nhóm xã hội",
                                    "example": "Community libraries are being upgraded to bridge the digital divide in rural provinces.",
                                    "example_vi": "Các thư viện cộng đồng đang được nâng cấp để thu hẹp khoảng cách số ở các tỉnh nông thôn.",
                                    "collocations": ["bridge the income/opportunity gap", "narrow the digital divide"],
                                    "context": "Collocation học thuật cực kỳ tự nhiên ('bridge / narrow the gap').",
                                    "common_mistake": "Dùng 'close the bridge' thay vì 'bridge the gap'.",
                                },
                                {
                                    "word": "civic engagement",
                                    "reading": "/ˈsɪv.ɪk ɪnˈɡeɪdʒ.mənt/",
                                    "pos": "noun phrase (uncountable)",
                                    "meaning": "sự tham gia tích cực của công dân vào các hoạt động cộng đồng và đời sống xã hội",
                                    "example": "Youth volunteer networks encourage civic engagement and neighborhood solidarity.",
                                    "example_vi": "Các mạng lưới tình nguyện thanh niên khuyến khích sự gắn kết công dân và tinh thần đoàn kết khu phố.",
                                    "collocations": ["encourage civic engagement", "civic responsibility"],
                                    "context": "Dùng khi nói về tình nguyện, họp khu phố, sáng kiến vì cộng đồng.",
                                    "common_mistake": "Nhầm 'civic' (thuộc công dân/đô thị) với 'civil' (dân sự/lịch sự).",
                                },
                                {
                                    "word": "allocate funding",
                                    "reading": "/ˈæl.ə.keɪt ˈfʌn.dɪŋ/",
                                    "pos": "verb phrase",
                                    "meaning": "phân bổ ngân sách, nguồn vốn cho mục tiêu cụ thể",
                                    "example": "City councils must allocate funding transparently to both public schools and clinics.",
                                    "example_vi": "Hội đồng thành phố phải phân bổ ngân sách minh bạch cho cả trường công lập lẫn phòng khám.",
                                    "collocations": ["allocate resources/funding to...", "budget allocation"],
                                    "context": "Đi với giới từ 'to' ('allocate funding to rural schools').",
                                    "common_mistake": "Dùng 'give money to' quá đơn điệu trong bài luận chính sách B2.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Nâng cấp từ vựng xã hội từ B1 lên B2",
                                "steps": [
                                    "cheap houses -> affordable housing (không đếm được).",
                                    "reduce the difference -> bridge the gap / narrow the digital divide.",
                                    "give budget -> allocate funding to...",
                                ],
                                "worked_example": "Phân bổ ngân sách cho trường nông thôn giúp thu hẹp khoảng cách số -> Allocating funding to rural schools helps bridge the digital divide.",
                            },
                            "independent_practice": {
                                "title": "Nêu 2 ưu tiên xã hội ở địa phương bạn",
                                "task": "Viết 3 câu đề xuất ưu tiên ngân sách địa phương, dùng 'allocate funding', 'affordable housing' và 'bridge the gap'.",
                                "self_check": ["Bạn đã chắc chắn không thêm -s vào 'housing' và dùng đúng 'allocate ... to' chưa?"],
                            },
                            "summary": [
                                "affordable housing (nhà ở vừa túi tiền), social mobility (dịch chuyển xã hội), bridge the gap / digital divide (thu hẹp khoảng cách số), civic engagement (gắn kết công dân), allocate funding to (phân bổ ngân sách).",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng chủ đề cộng đồng từ B1 Unit 7 lên phân tích chính sách xã hội chuyên sâu B2.",
                                "next": "Bài 3.2 học Advanced Passive Constructions (Continuous Passive & Causative 'have/get something done') để mô tả dự án và chính sách công.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U3.1] Chọn câu sử dụng từ vựng chính sách xã hội ĐÚNG hoàn toàn:",
                                [
                                    "Local authorities are allocating funding to rural libraries to bridge the digital divide.",
                                    "Local authorities are allocating funding for rural libraries to close the digital bridge.",
                                    "Cities need more affordable housings to improve mobile phones.",
                                    "Civic engagement means avoiding all community projects.",
                                ],
                                "Local authorities are allocating funding to rural libraries to bridge the digital divide.",
                                "'allocate funding to...' và 'bridge the digital divide' là hai collocations học thuật chuẩn xác.",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "[B2 U3.1] Điền 1 động từ đúng để hoàn thành thành ngữ chính sách: 'Free coding workshops help ____ the gap between rural and urban youth.'",
                                ["bridge", "narrow"],
                                "Cụm từ chuẩn là 'bridge the gap' (hoặc 'narrow the gap').",
                                "6 chữ cái, nghĩa gốc là 'cây cầu'",
                                10,
                            ),
                            _match(
                                "[B2 U3.1] Nối khái niệm xã hội B2 với giải thích phù hợp:",
                                {
                                    "affordable housing": "nhà ở có mức giá phù hợp thu nhập số đông",
                                    "social mobility": "khả năng cải thiện vị thế kinh tế – xã hội qua học tập, nỗ lực",
                                    "digital divide": "khoảng cách tiếp cận internet và thiết bị số",
                                    "allocate funding": "phân bổ ngân sách cho các hạng mục ưu tiên",
                                },
                                "Ghi nhớ bộ thuật ngữ này để đọc hiểu và viết luận xã hội chuẩn B2.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u3-l2-advanced-passive-causative-grammar",
                        "title": "Bài 3.2: Ngữ pháp — Bị động Tiếp diễn (is/was being + V3) & Thể Sai khiến (have / get something done)",
                        "skill_focus": "grammar",
                        "objective": "Sử dụng chuẩn xác Bị động Tiếp diễn (am/is/are/was/were being + V3), Bị động Tương lai/Khuyết thiếu và Thể Sai khiến (have/get + object + V3) để phân biệt việc tự làm với việc thuê/ủy quyền tổ chức thực hiện.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Chia đúng Continuous Passive (is/are being + V3; was/were being + V3) để mô tả các dự án, chính sách hoặc công trình ĐANG được triển khai.",
                                "Sử dụng đúng cấu trúc Causative Passive: 'S + have / get + something + V3' (nhờ/thuê chuyên gia thực hiện, hoặc trải qua sự cố ngoài ý muốn như 'had his bike stolen').",
                                "Phân biệt chuẩn trật tự từ giữa 'I had my house painted' (thuê thợ sơn nhà) và 'I had painted my house' (Past Perfect — tự mình đã sơn nhà!).",
                            ],
                            "introduction": "Hãy nhìn hai câu cực dễ nhầm ở trình độ B2: 'The city had renovated the clinic' (Past Perfect: thành phố tự cải tạo) vs. 'The city had the clinic renovated' (Causative: thành phố thuê đơn vị thi công cải tạo phòng khám)! Chỉ đổi vị trí tân ngữ là đổi hoàn toàn cấu trúc và sắc thái!",
                            "grammar": [
                                {
                                    "title": "Continuous Passive (be + being + V3) & Causative (have / get + Object + V3)",
                                    "formula": "Continuous Passive: S + am/is/are/was/were + being + V3  |  Causative: S + have / get (chia thì) + Object + V3",
                                    "explanation": "1) Present/Past Continuous Passive nhấn mạnh quá trình ĐANG diễn ra trên đối tượng ('Three new community centers are currently being built'). 2) Causative ('have/get something done') có 2 cách dùng chính: (a) sắp xếp/thuê dịch vụ chuyên nghiệp làm việc gì đó ('The council is having the old bridge inspected by safety engineers'); (b) diễn tả sự cố không mong muốn xảy ra với ai ('Several residents had their accounts hacked'). 'get something done' hơi thân mật hơn 'have something done' một chút.",
                                    "affirmative": "Two thousand affordable apartments are currently being constructed near the new metro line.",
                                    "negative": "Public parks weren't being maintained properly until residents organized a civic committee.",
                                    "question": "How often does the city have its water quality tested by independent labs?",
                                    "comparison": "I had repaired the laptop (Past Perfect: tôi tự sửa laptop trước đó) ≠ I had the laptop repaired (Causative: tôi mang laptop ra tiệm cho thợ sửa!).",
                                    "usage": "Báo cáo tiến độ hạ tầng/chính sách công, mô tả dịch vụ chuyên môn và văn phong tin tức bậc B2.",
                                    "examples": [
                                        "Rural clinics are being equipped with telemedicine terminals to bridge the healthcare gap.",
                                        "When the audit began, the scholarship criteria were still being reviewed by the ministry.",
                                        "The school had solar panels installed on every roof last summer.",
                                        "You should get your eyesight checked annually if you work long hours on screens.",
                                    ],
                                    "common_mistakes": [
                                        "Quên chữ 'being' trong bị động tiếp diễn: ✗ 'New bike lanes are building downtown' -> ✓ 'New bike lanes are being built downtown'.",
                                        "Đặt sai vị trí tân ngữ trong Causative: ✗ 'I had repaired my roof' (thành tự mình sửa!) -> ✓ 'I had my roof repaired'.",
                                        "Dùng V nguyên mẫu thay vì V3 sau tân ngữ vật: ✗ 'We had the library paint' -> ✓ 'We had the library painted'.",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "Kiểm tra nhanh 2 công thức B2 dễ ghi điểm nhất",
                                "steps": [
                                    "Đang được làm (hiện tại/quá khứ) -> am/is/are/was/were + BEING + V3.",
                                    "Thuê/nhờ ai làm gì cho vật của mình -> have/get + [VẬT] + V3.",
                                ],
                                "worked_example": "Hội đồng thành phố đang cho kiểm định lại hệ thống cầu cũ -> The city council is having the old bridges inspected.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu mô tả cải tiến hạ tầng địa phương",
                                "task": "Viết 1 câu Present Continuous Passive ('is/are being + V3'), 1 câu Past Continuous Passive ('was/were being + V3'), và 1 câu Causative ('had/got + O + V3').",
                                "self_check": ["Trong câu Causative, tân ngữ vật đã đứng GIỮA 'have/get' và V3 chưa?"],
                            },
                            "summary": [
                                "Continuous Passive = is/are/was/were + being + V3 (nhấn mạnh quá trình đang diễn ra).",
                                "Causative = have/get + Object + V3 (thuê/sắp xếp dịch vụ chuyên môn làm hoặc trải qua sự cố ngoài ý muốn).",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng Câu bị động nền tảng (B1 Unit 6) sang Bị động tiếp diễn & Thể sai khiến B2 (và chuẩn bị cho Reporting Passive ở Unit 7!).",
                                "next": "Bài 3.3 đọc bài báo phân tích các mô hình thư viện cộng đồng thu hẹp khoảng cách cơ hội ở đô thị.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U3.2] Chọn câu dùng Causative ('thuê đơn vị chuyên môn lắp đặt pin mặt trời cho trường học') ĐÚNG:",
                                [
                                    "The school district had solar panels installed across twelve public buildings last year.",
                                    "The school district had installed solar panels by contractors across twelve buildings.",
                                    "The school district had solar panels install across twelve public buildings last year.",
                                    "The school district was installing solar panels by itself to contractors.",
                                ],
                                "The school district had solar panels installed across twelve public buildings last year.",
                                "Cấu trúc Causative chuẩn: S + had + Object ('solar panels') + V3 ('installed').",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "[B2 U3.2] Chọn câu Bị động Tiếp diễn ĐÚNG ngữ pháp hoàn toàn:",
                                [
                                    "Three historic train stations are currently being converted into free youth learning hubs.",
                                    "Three historic train stations are currently converting into free youth learning hubs.",
                                    "Three historic train stations are currently being convert into youth learning hubs.",
                                    "Three historic train stations have currently being converted into learning hubs.",
                                ],
                                "Three historic train stations are currently being converted into free youth learning hubs.",
                                "Present Continuous Passive số nhiều: 'are (currently) being + V3 (converted)'.",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "[B2 U3.2] Hoàn thành câu Causative (2 từ cách nhau 1 dấu cách): 'Before reopening the community center, the council got the wiring ____ (inspect) by certified engineers.' — Điền dạng đúng của 'inspect' (1 từ):",
                                ["inspected"],
                                "Sau 'got + Object (the wiring)' luôn chia V3 ('inspected').",
                                "V3 của inspect",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u3-l3-public-libraries-reading",
                        "title": "Bài 3.3: Đọc hiểu — Thư viện Cộng đồng Thế kỷ 21: Nơi Thu hẹp Khoảng cách Số & Xã hội",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài phân tích xã hội bậc B2 (~250 từ), đánh giá vai trò đa chức năng của không gian công cộng miễn phí và phân tích các bằng chứng chính sách.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Đọc hiểu văn bản chính sách xã hội có nhiều cấu trúc Bị động tiếp diễn & Causative ('are being transformed', 'had broadband installed').",
                                "Phân biệt luận điểm trung tâm (civic infrastructure) với ví dụ minh họa cụ thể.",
                            ],
                            "introduction": "Nhiều người từng dự đoán rằng khi sách điện tử và điện thoại thông minh phổ biến, thư viện công cộng sẽ biến mất. Bài đọc B2 này giải thích vì sao thực tế lại hoàn toàn ngược lại!",
                            "reading": {
                                "title": "More Than Books: How Modern Public Libraries Bridge Social Divides",
                                "text": "Twenty years ago, tech commentators predicted that public libraries would quickly disappear once books went digital. Yet across cities from Helsinki to Seoul and Ho Chi Minh City, neighborhood libraries are not fading away—they are actively being reimagined as vital centers of civic engagement and social mobility.\n\nWhy do physical libraries remain indispensable in a connected world? Because reliable high-speed internet, quiet study space, and digital coaching are still unevenly distributed. In lower-income neighborhoods where families share cramped apartments, a free, air-conditioned library gives students a fair place to complete homework and prepare for exams. Many municipalities have also had public libraries upgraded with coworking desks, job-application workshops, and device-lending programs so job seekers without personal laptops can still apply online.\n\nEqually important is their role as 'social infrastructure'—rare indoor spaces where citizens of every age and income level are welcomed without being expected to buy anything. While café culture excludes people on tight budgets, a public library brings retirees, freelancers, and schoolchildren under one roof. Critics occasionally question whether scarce tax revenue should be allocated to maintaining physical branches. However, urban sociologists point to strong evidence that every dollar invested in modern libraries generates far greater long-term value through higher literacy, stronger employment outcomes, and more resilient communities.",
                                "translation": "Hai mươi năm trước, các nhà bình luận công nghệ dự đoán thư viện công cộng sẽ nhanh chóng biến mất một khi sách được số hóa. Thế nhưng tại các thành phố từ Helsinki đến Seoul và TP.HCM, các thư viện khu phố không hề lụi tàn — chúng đang tích cực được tái thiết kế thành những trung tâm thiết yếu cho gắn kết công dân và dịch chuyển xã hội.\n\nTại sao thư viện vật lý vẫn không thể thay thế trong một thế giới kết nối? Bởi vì internet tốc độ cao ổn định, không gian học yên tĩnh và hướng dẫn kỹ năng số vẫn phân bổ chưa đồng đều. Ở các khu dân cư thu nhập thấp nơi gia đình sống trong căn hộ chật hẹp, một thư viện miễn phí có điều hòa mang lại cho học sinh không gian công bằng để làm bài tập và ôn thi. Nhiều chính quyền đô thị cũng đã cho nâng cấp thư viện công cộng với bàn làm việc chung, hội thảo hỗ trợ nộp hồ sơ việc làm và chương trình cho mượn thiết bị để người tìm việc không có laptop cá nhân vẫn có thể ứng tuyển trực tuyến.\n\nQuan trọng không kém là vai trò 'hạ tầng xã hội' — những không gian trong nhà hiếm hoi nơi công dân ở mọi độ tuổi và mức thu nhập đều được chào đón mà không bị kỳ vọng phải mua sắm gì. Trong khi văn hóa quán cà phê vô tình loại trừ người có ngân sách eo hẹp, thư viện công cộng kết nối người về hưu, người làm tự do và học sinh dưới cùng một mái nhà. Những người phản biện thỉnh thoảng đặt câu hỏi liệu ngân sách thuế hạn hẹp có nên được phân bổ cho việc duy trì các chi nhánh vật lý hay không. Tuy nhiên, các nhà xã hội học đô thị chỉ ra bằng chứng mạnh mẽ rằng mỗi đô la đầu tư vào thư viện hiện đại tạo ra giá trị dài hạn lớn hơn nhiều thông qua tỷ lệ biết chữ cao hơn, kết quả việc làm tốt hơn và cộng đồng bền vững hơn.",
                                "key_vocabulary": [
                                    {"word": "indispensable", "meaning": "không thể thiếu được, cực kỳ thiết yếu"},
                                    {"word": "unevenly distributed", "meaning": "phân bổ không đồng đều"},
                                    {"word": "social infrastructure", "meaning": "hạ tầng xã hội (không gian nuôi dưỡng kết nối cộng đồng)"},
                                    {"word": "scarce tax revenue", "meaning": "nguồn thu ngân sách thuế hạn hẹp"},
                                ],
                                "strategy_tips": [
                                    "Tìm cụm 'Equally important is...' ở đoạn 3 — đây là dấu hiệu của luận điểm trụ cột thứ hai (social infrastructure — không gian không bắt buộc chi tiền).",
                                ],
                                "comprehension_questions": [
                                    "How do modern libraries help job seekers who do not own personal laptops?",
                                    "Why does the author contrast public libraries with café culture in paragraph 3?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Nhận diện 2 chức năng cốt lõi của thư viện hiện đại trong bài đọc",
                                "steps": [
                                    "1) Thu hẹp khoảng cách số & cơ hội (digital divide): Wi-Fi nhanh, chỗ học yên tĩnh, cho mượn laptop, hướng dẫn xin việc.",
                                    "2) Hạ tầng xã hội (social infrastructure): không gian chung miễn phí chào đón mọi lứa tuổi & thu nhập (khác quán cà phê phải trả tiền).",
                                ],
                                "worked_example": "Câu Causative trong bài: 'have had public libraries upgraded' (chính quyền cho nâng cấp thư viện).",
                            },
                            "independent_practice": {
                                "title": "Phản hồi một ý kiến hoài nghi bằng 2 câu B2",
                                "task": "Giả sử ai đó nói 'Everything is on smartphones now, so we shouldn't fund libraries.' Viết 2 câu phản biện dùng 'digital divide' và 'social infrastructure'.",
                                "self_check": ["Bạn đã sử dụng ít nhất 1 cấu trúc bị động hoặc cụm từ Unit 3 chưa?"],
                            },
                            "summary": [
                                "Thư viện thế kỷ 21 không chỉ lưu giữ sách mà là hạ tầng xã hội không thể thiếu giúp thu hẹp khoảng cách số và thúc đẩy dịch chuyển xã hội.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp từ vựng Unit 3.1 và Advanced Passive/Causative Unit 3.2 ('are being reimagined', 'have had public libraries upgraded', 'without being expected to').",
                                "next": "Bài 3.4 luyện nghe cuộc tọa đàm radio địa phương về chính sách nhà ở và giao thông cho người lao động trẻ.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U3.3] Tại sao tác giả đối chiếu thư viện công cộng với văn hóa quán cà phê ở đoạn 3?",
                                [
                                    "To highlight that libraries welcome people of all ages and incomes without requiring them to spend money",
                                    "To argue that commercial cafés should restrict students and remote workers from occupying tables with laptops",
                                    "To demonstrate that municipal libraries generate higher annual revenue from cafés than from local tax funding",
                                    "To suggest that modern public libraries primarily serve retired residents rather than working-age families",
                                ],
                                "To highlight that libraries welcome people of all ages and incomes without requiring them to spend money",
                                "Đoạn 3 nêu rõ: thư viện đón tiếp mọi tầng lớp 'without being expected to buy anything', trong khi văn hóa quán cà phê loại trừ người ngân sách hạn hẹp.",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B2 U3.3] Các đô thị hiện đại đã bổ sung dịch vụ nào cho thư viện để hỗ trợ người tìm việc không có laptop cá nhân?",
                                [
                                    "Coworking desks, job-application workshops, and device-lending programs",
                                    "Free apartment rentals inside library buildings",
                                    "Paid membership fees that limit access to full-time employees",
                                    "Shutting down physical branches to focus only on mobile apps",
                                ],
                                "Coworking desks, job-application workshops, and device-lending programs",
                                "Đoạn 2 liệt kê trực tiếp: 'coworking desks, job-application workshops, and device-lending programs'.",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "[B2 U3.3] Theo các nhà xã hội học đô thị, đầu tư vào thư viện hiện đại thường mang lại giá trị dài hạn thấp hơn chi phí thuế bỏ ra.",
                                False,
                                "Sai — bài đọc khẳng định ngược lại: 'every dollar invested in modern libraries generates far greater long-term value'.",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u3-l4-civic-policy-panel-listening",
                        "title": "Bài 3.4: Luyện nghe — Tọa đàm Đô thị: Giải bài toán Nhà ở Giá phải chăng cho Người trẻ",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu buổi tọa đàm giữa nhà quy hoạch đô thị và đại diện công dân về nhà ở & hạ tầng giao thông, nắm rõ 2 chính sách đang triển khai và điểm băn khoăn còn lại.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Nghe hiểu bài thảo luận chính sách công dùng nhiều Continuous Passive ('are being built', 'is being tested') và Causative ('have old warehouses converted').",
                                "Phân biệt hai quan điểm bổ sung nhau (nguồn cung nhà ở + kết nối giao thông công cộng).",
                            ],
                            "introduction": "Nhà ở giá hợp lý gần nơi làm việc là nỗi trăn trở chung của người trẻ ở hầu hết các đô thị lớn. Hãy lắng nghe cuộc tọa đàm giữa nhà quy hoạch Tiến sĩ Lan và đại diện thanh niên Huy!",
                            "listening": _b2_listening(
                                "Chương trình phát thanh đô thị phỏng vấn Tiến sĩ Lan (Chuyên gia quy hoạch) và Huy (Đại diện diễn đàn thanh niên) về giải pháp nhà ở cho người lao động trẻ.",
                                "Host: Tonight we're discussing a pressing issue for young workers: rising urban rents. Dr. Lan, what concrete steps are currently being taken?\nDr. Lan: Two major initiatives are already underway. First, several unused industrial warehouses near the eastern metro corridor are being converted into compact, affordable rental apartments. Instead of demolishing everything, the city is having those sound concrete frames renovated, which cuts construction time and carbon emissions sharply.\nHost: Huy, from a young resident's perspective, does building more apartments solve the whole problem?\nHuy: It's definitely a welcome step, yet location and transport matter just as much. In the past, affordable housing projects were built far on the city outskirts without reliable transit, so residents spent three hours a day commuting. Unless housing is paired with frequent buses or metro access, low rent ends up costing people their health and time.\nDr. Lan: I couldn't agree more with Huy. That's precisely why our new policy requires that any subsidized housing block be located within 800 meters of a high-frequency transit stop, and local schools and clinics are being expanded at the same time so new neighborhoods feel genuinely livable.",
                                "Người dẫn: Tối nay chúng ta thảo luận một vấn đề cấp bách với người lao động trẻ: giá thuê nhà đô thị tăng cao. Thưa Tiến sĩ Lan, những bước cụ thể nào hiện đang được triển khai?\nTS. Lan: Hai sáng kiến lớn đã đang đi vào thực tế. Thứ nhất, một số nhà kho công nghiệp bỏ trống gần hành lang tàu điện phía Đông đang được chuyển đổi thành căn hộ cho thuê nhỏ gọn giá phải chăng. Thay vì phá dỡ toàn bộ, thành phố đang cho cải tạo lại các khung bê tông vững chắc đó, giúp giảm mạnh thời gian xây dựng và khí thải carbon.\nNgười dẫn: Huy ơi, từ góc nhìn cư dân trẻ, xây thêm căn hộ có giải quyết trọn vẹn bài toán không?\nHuy: Đó chắc chắn là bước đi rất đáng hoan nghênh, nhưng vị trí và giao thông cũng quan trọng không kém. Trước đây, các dự án nhà ở giá rẻ được xây tận vùng ven không có phương tiện công cộng ổn định, khiến cư dân tốn ba tiếng mỗi ngày di chuyển. Trừ khi nhà ở đi kèm xe buýt dày chuyến hoặc tàu điện, giá thuê thấp cuối cùng lại khiến người dân đánh đổi bằng sức khỏe và thời gian.\nTS. Lan: Tôi hoàn toàn đồng tình với Huy. Đó chính là lý do chính sách mới của chúng tôi quy định mọi khu nhà ở được trợ giá phải nằm trong bán kính 800 mét tính từ trạm giao thông tần suất cao, đồng thời trường học và phòng khám địa phương cũng đang được mở rộng cùng lúc để khu dân cư mới thực sự đáng sống.",
                                [
                                    "a pressing issue (một vấn đề cấp bách)",
                                    "are already underway (đã và đang được tiến hành)",
                                    "high-frequency transit stop (trạm giao thông công cộng tần suất cao)",
                                    "genuinely livable (thực sự đáng sống)",
                                ],
                                "Chú ý sự tương tác giữa 2 khách mời: TS. Lan nêu giải pháp chuyển đổi nhà kho cũ -> Huy bổ sung điều kiện giao thông -> TS. Lan xác nhận quy định bán kính 800m + trường học/phòng khám.",
                            ),
                            "guided_practice": {
                                "title": "Chốt 3 yếu tố của dự án nhà ở bền vững từ tọa đàm",
                                "steps": [
                                    "1) Tận dụng khung nhà kho cũ gần tàu điện -> cải tạo nhanh hơn & giảm khí thải carbon.",
                                    "2) Bài học quá khứ (Huy): nhà ở vùng ven thiếu xe buýt khiến mất 3 tiếng đi lại/ngày.",
                                    "3) Quy chuẩn mới (TS. Lan): nằm trong bán kính 800m từ trạm giao thông tần suất cao + mở rộng trường học & phòng khám đồng thời.",
                                ],
                                "worked_example": "Câu Causative trong bài: 'the city is having those sound concrete frames renovated'.",
                            },
                            "independent_practice": {
                                "title": "Tóm tắt quan điểm của Huy và Tiến sĩ Lan trong 2 câu",
                                "task": "Nói 2 câu tóm lược vì sao giá thuê thấp thôi là chưa đủ nếu thiếu giao thông công cộng.",
                                "self_check": ["Bạn đã sử dụng cụm 'affordable housing' và ít nhất 1 cấu trúc bị động chưa?"],
                            },
                            "summary": [
                                "Khi nghe tọa đàm chính sách B2, luôn chú ý cách khách mời thứ hai mở rộng/bổ sung điều kiện cho giải pháp của khách mời thứ nhất.",
                            ],
                            "knowledge_connection": {
                                "previous": "Luyện nghe trực tiếp Continuous Passive ('are being converted', 'are being expanded') và Causative ('is having ... renovated').",
                                "next": "Bài 3.5 thực hành Nói thảo luận chính sách công & Viết bài phân tích Vấn đề – Giải pháp (Problem–Solution Essay) 180 từ.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U3.4] Vì sao thành phố chọn cải tạo lại khung nhà kho công nghiệp cũ thay vì phá dỡ hoàn toàn?",
                                [
                                    "It cuts both construction time and carbon emissions sharply.",
                                    "Because the warehouses are located far outside the city without transit.",
                                    "Because young workers prefer industrial offices over apartments.",
                                    "Because demolishing concrete buildings is illegal in the eastern district.",
                                ],
                                "It cuts both construction time and carbon emissions sharply.",
                                "TS. Lan giải thích: 'the city is having those sound concrete frames renovated, which cuts construction time and carbon emissions sharply.'",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B2 U3.4] Điều kiện vị trí nào được quy định trong chính sách nhà ở trợ giá mới theo TS. Lan?",
                                [
                                    "Every subsidized housing block must be within 800 meters of a high-frequency transit stop.",
                                    "Every subsidized housing resident must commit to commuting at least ninety minutes by regional bus.",
                                    "New subsidized apartment blocks may only be approved after neighboring public schools are relocated.",
                                    "All publicly funded residential units must be reserved exclusively for retired municipal employees.",
                                ],
                                "Every subsidized housing block must be within 800 meters of a high-frequency transit stop.",
                                "TS. Lan nêu rõ: 'any subsidized housing block be located within 800 meters of a high-frequency transit stop'.",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "[B2 U3.4] TS. Lan phản đối ý kiến của Huy và cho rằng kết nối giao thông không quan trọng bằng giá thuê thấp.",
                                False,
                                "Sai — TS. Lan đáp: 'I couldn't agree more with Huy' và chỉ ra quy chuẩn bán kính 800m từ trạm giao thông.",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u3-l5-social-policy-speaking-writing",
                        "title": "Bài 3.5: Nói & Viết — Thảo luận Chính sách Đô thị & Viết Bài luận Vấn đề – Giải pháp B2",
                        "skill_focus": "mixed",
                        "objective": "Thảo luận đề xuất phân bổ ngân sách công một cách thuyết phục và viết bài luận Problem–Solution chuẩn B2 (170–200 từ) vận dụng Bị động nâng cao & Causative.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Phát triển lập luận chính sách công có chiều sâu (nguyên nhân hệ thống -> giải pháp đa chiều -> tác động dài hạn).",
                                "Viết Problem–Solution Essay chuẩn CEFR B2 (170–200 từ) có sử dụng tự nhiên Continuous Passive và Causative.",
                            ],
                            "introduction": "Bài luận Vấn đề – Giải pháp (Problem–Solution Essay) là một trong những dạng đề kinh điển nhất của CEFR B2 / IELTS Task 2. Kết hợp từ vựng chính sách Unit 3 và cấu trúc bị động nâng cao giúp văn phong của bạn đạt độ khách quan, học thuật rõ rệt.",
                            "speaking": {
                                "topic": "Thảo luận: 'Chính quyền thành phố nên ưu tiên ngân sách cho nhà ở giá phải chăng, thư viện công cộng hay giao thông công cộng?'",
                                "scenario": "Bạn tham gia diễn đàn sinh viên – thanh niên đề xuất ưu tiên đầu tư đô thị cho 5 năm tới.",
                                "useful_phrases": [
                                    "These issues are closely interconnected rather than competing priorities.",
                                    "Across many fast-growing cities, affordable housing is being pushed further from job centers...",
                                    "Municipalities can have underused public buildings converted into...",
                                    "Allocating funding strategically to both transit and community spaces boosts social mobility.",
                                ],
                                "prompts": [
                                    "Explain why affordable housing and public transit must be planned together.",
                                    "Give one concrete example of civic infrastructure (e.g., upgraded libraries).",
                                    "Address one budget limitation realistically.",
                                ],
                                "sample_dialogue": [
                                    "Moderator: If your city had extra infrastructure funding, would you prioritize affordable housing or public libraries?",
                                    "Speaker: Honestly, I see them as complementary rather than mutually exclusive. Affordable housing addresses an immediate economic burden for young families, whereas modern libraries serve as social infrastructure that bridges the digital divide.",
                                    "Moderator: With scarce tax revenue, how could a city afford both?",
                                    "Speaker: Smart reuse is key. Cities can have vacant public warehouses converted into mixed-use blocks—compact rental apartments upstairs, with a free community learning hub and clinic on the ground floor near a transit stop.",
                                    "Moderator: That's a genuinely practical way to maximize civic value.",
                                ],
                                "pronunciation_focus": "Nhấn trọng âm chính xác ở các từ học thuật nhiều âm tiết: in-fra-STRUC-ture, af-FORD-a-ble, mo-BIL-i-ty, AL-lo-cate.",
                                "tips": "Cụm 'complementary rather than mutually exclusive' (bổ trợ nhau thay vì loại trừ nhau) là một dấu ấn tư duy bậc B2 cực kỳ thuyết phục!",
                            },
                            "writing": {
                                "task": "Viết bài luận Problem–Solution (170–200 từ) trả lời câu hỏi: 'Rising living costs and unequal access to digital tools are widening the opportunity gap in many cities. What are the main causes, and what practical policies should be introduced?'",
                                "word_count_target": "170–200 từ",
                                "structure_guide": [
                                    "Đoạn 1 — Mở bài (2–3 câu): Paraphrase bối cảnh & nêu mục đích bài viết (phân tích nguyên nhân + đề xuất giải pháp tích hợp).",
                                    "Đoạn 2 — Phân tích vấn đề/nguyên nhân (4–5 câu): Thiếu affordable housing gần trung tâm & khoảng cách số (digital divide).",
                                    "Đoạn 3 — Giải pháp chính sách (4–5 câu): Dùng Continuous Passive / Causative ('have vacant buildings converted', 'funding should be allocated to...').",
                                    "Đoạn 4 — Kết bài (2 câu): Khẳng định giá trị dài hạn cho social mobility và cộng đồng.",
                                ],
                                "checklist": [
                                    "Độ dài 170–200 từ, bố cục 4 đoạn học thuật rõ ràng?",
                                    "Có ít nhất 2 câu Bị động nâng cao / Causative chia đúng ngữ pháp?",
                                    "Có từ vựng Unit 3 (affordable housing, digital divide, social mobility, allocate funding, bridge the gap)?",
                                ],
                                "sample_answer": "In many rapidly growing cities, rising housing costs and unequal access to technology are widening the opportunity gap for young workers and students. Addressing this challenge requires tackling both urban affordability and digital inclusion together.\n\nTwo structural causes stand out. First, because affordable housing is rarely built near major employment hubs, lower-income commuters face exhausting daily travel that limits time for further study. Second, the digital divide remains real: students in crowded households often lack quiet workspaces, reliable broadband, and personal devices, putting them at a disadvantage compared to wealthier peers.\n\nFortunately, practical civic solutions are already being tested. Municipal governments can have underused industrial buildings converted into compact rental apartments located close to high-frequency transit stops. Simultaneously, public funding should be allocated to upgrading neighborhood libraries with free Wi-Fi, device-lending programs, and career coaching.\n\nBy pairing accessible housing with strong social infrastructure, cities can bridge the opportunity gap and build healthier upward social mobility for the next generation. Crucially, municipal leaders should publish annual equity audits so residents can verify measurable progress over time.",
                                "sample_vi": "Tại nhiều thành phố phát triển nhanh, chi phí nhà ở tăng cao và khả năng tiếp cận công nghệ không đồng đều đang nới rộng khoảng cách cơ hội đối với người lao động trẻ và sinh viên. Giải quyết thách thức này đòi hỏi xử lý đồng thời cả bài toán nhà ở vừa túi tiền lẫn hòa nhập số.\n\nCó hai nguyên nhân mang tính cấu trúc nổi bật. Thứ nhất, vì nhà ở giá phải chăng hiếm khi được xây gần các trung tâm việc làm lớn, người lao động thu nhập thấp phải chịu cảnh đi lại kiệt sức mỗi ngày, thu hẹp thời gian học nâng cao. Thứ hai, khoảng cách số vẫn hiện hữu: học sinh trong các hộ gia đình chật hẹp thường thiếu không gian học yên tĩnh, internet ổn định và thiết bị cá nhân, khiến các em chịu bất lợi so với bạn bè khá giả hơn.\n\nMay mắn thay, những giải pháp đô thị thiết thực đã đang được thử nghiệm. Chính quyền thành phố có thể cho chuyển đổi các tòa nhà công nghiệp ít sử dụng thành căn hộ cho thuê nhỏ gọn nằm gần các trạm giao thông tần suất cao. Đồng thời, ngân sách công nên được phân bổ để nâng cấp thư viện khu phố với Wi-Fi miễn phí, chương trình cho mượn thiết bị và tư vấn nghề nghiệp.\n\nBằng cách kết hợp nhà ở dễ tiếp cận với hạ tầng xã hội vững chắc, các thành phố có thể thu hẹp khoảng cách cơ hội và kiến tạo dịch chuyển xã hội tích cực hơn cho thế hệ tương lai.",
                                "common_errors": [
                                    "Dùng 'I think / In my opinion' lặp đi lặp lại trong bài luận học thuật khách quan — hãy dùng chủ ngữ khách quan ('Two structural causes stand out', 'Municipal governments can...').",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra phong cách học thuật (Impersonal Academic Tone)",
                                "steps": [
                                    "Thay 'I think governments should give money' -> 'Public funding should be allocated to...'.",
                                    "Thay 'Cities are fixing old buildings' -> 'Cities can have underused buildings converted into...'.",
                                ],
                                "worked_example": "Câu mở đầu thân bài khách quan B2: 'Two structural causes stand out.'",
                            },
                            "independent_practice": {
                                "title": "Viết bài luận Problem–Solution 180 từ của bạn",
                                "task": "Soạn đủ 4 đoạn theo structure_guide và kiểm tra 3 tiêu chí checklist.",
                                "self_check": ["Bài viết đã giữ giọng khách quan, có đủ Causative/Passive và từ vựng Unit 3 chưa?"],
                            },
                            "summary": [
                                "Bài luận Problem–Solution bậc B2 tỏa sáng nhờ giọng văn học thuật khách quan, phân tích nguyên nhân cấu trúc và giải pháp đồng bộ bằng Bị động nâng cao & Causative.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng kết toàn bộ Unit 3 về Vấn đề Xã hội & Bị động nâng cao.",
                                "next": "Hoàn thành Unit 3 Assessment rồi sang Unit 4 về Đạo đức AI, Chuyển đổi Số & Động từ tường thuật chuyên sâu (Reporting Verbs)!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U3.5] Câu nào diễn đạt giải pháp chính sách bằng giọng học thuật khách quan và cấu trúc Causative ĐÚNG nhất?",
                                [
                                    "Municipalities can have vacant warehouses converted into mixed-use blocks with affordable apartments and a library.",
                                    "I think cities should have converted vacant warehouses by contractors into affordable housings.",
                                    "Vacant warehouses are currently convert into mixed-use blocks to close the bridge.",
                                    "Cities should give funding for libraries to get devices lend.",
                                ],
                                "Municipalities can have vacant warehouses converted into mixed-use blocks with affordable apartments and a library.",
                                "Causative chuẩn: 'have + Object (vacant warehouses) + V3 (converted)', kết hợp từ vựng học thuật chính xác.",
                                "grammar_practice",
                                10,
                            ),
                            _order(
                                "[B2 U3.5] Sắp xếp thành câu Bị động Tiếp diễn mô tả giải pháp đang thử nghiệm:",
                                ["Practical", "civic", "solutions", "are", "already", "being", "tested", "across", "many", "cities."],
                                "Present Continuous Passive: 'solutions are (already) being tested...'.",
                                15,
                            ),
                            _fill(
                                "[B2 U3.5] Điền 1 từ hoàn thành cụm 'thuế/ngân sách công nên được phân bổ': 'Public funding should be ____ to expanding rural broadband access.'",
                                ["allocated"],
                                "Modal Passive: 'should be + V3 (allocated) to...'.",
                                "V3 của allocate",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B2 Unit 3 Assessment] Chọn câu ĐÚNG ngữ pháp hoàn toàn ở cả Bị động Tiếp diễn và Causative:",
                        [
                            "While the metro station is being expanded, the district is having three old warehouses renovated into affordable apartments.",
                            "While the metro station is expanding by engineers, the district is having renovated three warehouses.",
                            "The city had its water quality test yesterday while new clinics were building.",
                            "Public funding must being allocated to affordable housings immediately.",
                        ],
                        "While the metro station is being expanded, the district is having three old warehouses renovated into affordable apartments.",
                        "'is being expanded' (Present Continuous Passive) và 'is having [three old warehouses] renovated' (Causative) đều chuẩn tuyệt đối.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[B2 Unit 3 Assessment] Chọn cặp nghĩa CHÍNH XÁC phân biệt hai câu: (A) 'The council had audited the budget.' vs. (B) 'The council had the budget audited.'",
                        [
                            "(A) Hội đồng đã tự kiểm toán ngân sách trước đó; (B) Hội đồng đã thuê đơn vị kiểm toán độc lập kiểm tra ngân sách.",
                            "(A) Hội đồng đã thuê đơn vị độc lập kiểm toán ngân sách; (B) Hội đồng đã tự kiểm toán ngân sách nội bộ.",
                            "Cả hai câu đều mang nghĩa hội đồng tự kiểm toán ngân sách và có thể thay thế cho nhau trong mọi ngữ cảnh.",
                            "(A) Hội đồng hiện đang tự kiểm toán ngân sách; (B) Hội đồng dự kiến sẽ kiểm toán ngân sách vào tháng tới.",
                        ],
                        "(A) Hội đồng đã tự kiểm toán ngân sách trước đó; (B) Hội đồng đã thuê đơn vị kiểm toán độc lập kiểm tra ngân sách.",
                        "'had + V3' là Past Perfect chủ động; 'had + Object + V3' là Causative Passive (nhờ/thuê chuyên gia thực hiện).",
                        "grammar_practice",
                        15,
                    ),
                    _fill(
                        "[B2 Unit 3 Assessment] Điền 2 từ (cách nhau 1 dấu cách): 'Rural health clinics are currently ____ ____ (equip) with telemedicine video terminals.'",
                        ["being equipped"],
                        "Present Continuous Passive: 'are currently being equipped' (gấp đôi 'p' ở equipped).",
                        "being + V3 của equip",
                        15,
                    ),
                    _tf(
                        "[B2 Unit 3 Assessment] Danh từ 'affordable housing' là danh từ đếm được nên ta có thể viết 'many affordable housings'.",
                        False,
                        "Sai — 'housing' là danh từ KHÔNG đếm được ('much affordable housing' / 'affordable housing units').",
                        15,
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 4: TECHNOLOGY, AI ETHICS & DIGITAL TRANSFORMATION
            # -----------------------------------------------------------------
            {
                "title": "Unit 4: Technology, AI Ethics & Digital Transformation",
                "description": "Từ vựng trí tuệ nhân tạo – đạo đức dữ liệu – tự động hóa và làm chủ hệ thống Reporting Verbs nâng cao (deny, insist on, warn against, urge, advise, recommend that).",
                "lessons": [
                    {
                        "slug": "en-b2-u4-l1-ai-ethics-digital-vocab",
                        "title": "Bài 4.1: Trí tuệ Nhân tạo, Thiên kiến Thuật toán & Đạo đức Dữ liệu",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 5 khái niệm công nghệ & đạo đức bậc B2 (automation, algorithmic bias, consent, data breach, safeguard / regulation).",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Thảo luận chính xác các chủ đề công nghệ hiện đại bằng thuật ngữ chuẩn: automation, algorithmic bias, informed consent, data breach, ethical guidelines.",
                                "Phân biệt 'bias' (thiên kiến hệ thống) với 'error/bug' và 'consent' (sự đồng thuận có hiểu biết) với 'permission'.",
                            ],
                            "introduction": "Trí tuệ nhân tạo (AI) và chuyển đổi số đang định hình lại giáo dục, y tế và thị trường lao động. Ở bậc B2, bạn cần thảo luận không chỉ AI làm được gì, mà còn về tính công bằng (algorithmic bias), sự đồng thuận dữ liệu (informed consent) và khung pháp lý (regulation).",
                            "vocabulary": [
                                {
                                    "word": "algorithmic bias",
                                    "reading": "/ˌæl.ɡəˈrɪð.mɪk ˈbaɪ.əs/",
                                    "pos": "noun phrase",
                                    "meaning": "thiên kiến thuật toán (hệ thống AI đưa ra kết quả thiên vị do dữ liệu huấn luyện mất cân bằng)",
                                    "example": "Auditors found algorithmic bias in the automated hiring tool because its training data favored male applicants.",
                                    "example_vi": "Các kiểm toán viên phát hiện thiên kiến thuật toán trong công cụ tuyển dụng tự động vì dữ liệu huấn luyện thiên vị ứng viên nam.",
                                    "collocations": ["reduce / mitigate bias", "biased training data", "unbiased"],
                                    "context": "Tính từ là 'biased' ('biased toward / against').",
                                    "common_mistake": "Viết 'a bias tool' -> tính từ đúng phải là 'a biased tool'.",
                                },
                                {
                                    "word": "informed consent",
                                    "reading": "/ɪnˈfɔːrmd kənˈsent/",
                                    "pos": "noun phrase (uncountable)",
                                    "meaning": "sự đồng thuận có đầy đủ thông tin (người dùng hiểu rõ dữ liệu của mình được dùng vào việc gì trước khi đồng ý)",
                                    "example": "Platforms should never train commercial AI models on student essays without informed consent.",
                                    "example_vi": "Các nền tảng không bao giờ nên huấn luyện mô hình AI thương mại trên bài luận học sinh khi chưa có sự đồng thuận rõ ràng.",
                                    "collocations": ["obtain informed consent", "explicit consent", "without consent"],
                                    "context": "'consent' đi với giới từ 'to' ('consent to data collection').",
                                    "common_mistake": "Nhầm 'consent' (sự đồng ý) với 'content' (nội dung).",
                                    "confusable_with": "content (/ˈkɑːn.tent/ — nội dung)",
                                },
                                {
                                    "word": "data breach",
                                    "reading": "/ˈdeɪ.tə briːtʃ/",
                                    "pos": "noun phrase",
                                    "meaning": "sự cố rò rỉ hoặc xâm phạm dữ liệu mật",
                                    "example": "Following the data breach, regulators urged the company to notify affected users within 72 hours.",
                                    "example_vi": "Sau sự cố rò rỉ dữ liệu, cơ quan quản lý đã thúc giục công ty thông báo cho người dùng bị ảnh hưởng trong vòng 72 giờ.",
                                    "collocations": ["suffer a data breach", "prevent data breaches", "breach of privacy"],
                                    "context": "Thuật ngữ tiêu chuẩn trong báo chí và luật công nghệ toàn cầu.",
                                    "common_mistake": "Nói 'data break' -> chuẩn phải là 'data breach' (/briːtʃ/).",
                                },
                                {
                                    "word": "automation",
                                    "reading": "/ˌɔː.təˈmeɪ.ʃən/",
                                    "pos": "noun (uncountable)",
                                    "meaning": "sự tự động hóa (dùng máy móc/phần mềm thực hiện tác vụ lặp lại)",
                                    "example": "While automation handles repetitive data entry, human judgment remains essential for complex decisions.",
                                    "example_vi": "Trong khi tự động hóa xử lý việc nhập liệu lặp lại, sự phán đoán của con người vẫn thiết yếu cho các quyết định phức tạp.",
                                    "collocations": ["workplace automation", "automate routine tasks", "automated screening"],
                                    "context": "Động từ là 'automate'; tính từ là 'automated'.",
                                    "common_mistake": "Nhầm 'automatic' (tự động vận hành như cửa tự động) với 'automated' (được tự động hóa bằng hệ thống/phần mềm).",
                                },
                                {
                                    "word": "regulation / oversight",
                                    "reading": "/ˌreɡ.jəˈleɪ.ʃən/ — /ˈoʊ.vɚ.saɪt/",
                                    "pos": "noun",
                                    "meaning": "quy định pháp lý quản lý ngành / sự giám sát độc lập",
                                    "example": "Technology leaders increasingly agree that rapid AI innovation needs sensible regulation and human oversight.",
                                    "example_vi": "Các lãnh đạo công nghệ ngày càng đồng thuận rằng đổi mới AI nhanh chóng cần khung pháp lý hợp lý và sự giám sát của con người.",
                                    "collocations": ["strict / sensible regulation", "human oversight", "regulatory framework"],
                                    "context": "Ở đây 'oversight' (không đếm được) mang nghĩa 'sự giám sát', khác 'an oversight' (sơ suất) ở Unit 2!",
                                    "common_mistake": "Lẫn lộn hai nghĩa của 'oversight' mà không xem mạo từ và ngữ cảnh.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân biệt 3 cặp từ công nghệ B2 cực hay nhầm",
                                "steps": [
                                    "bias (danh từ: algorithmic bias) vs. biased (tính từ: a biased dataset).",
                                    "consent (đồng thuận: informed consent) vs. content (nội dung).",
                                    "human oversight (không mạo từ = sự giám sát con người) vs. an honest oversight (có 'an' = sơ suất vô tình).",
                                ],
                                "worked_example": "Dữ liệu huấn luyện thiên lệch gây ra thiên kiến thuật toán -> Biased training data causes algorithmic bias.",
                            },
                            "independent_practice": {
                                "title": "Viết 2 câu lập luận về AI trong giáo dục",
                                "task": "Viết 2 câu nêu 1 lợi ích (automation) và 1 yêu cầu đạo đức (informed consent / human oversight) khi ứng dụng AI trong trường học.",
                                "self_check": ["Bạn đã dùng đúng 'biased' (tính từ), 'consent' và 'data breach' chưa?"],
                            },
                            "summary": [
                                "algorithmic bias (thiên kiến thuật toán), informed consent (đồng thuận có hiểu biết), data breach (rò rỉ dữ liệu), automation (tự động hóa), human oversight & regulation (giám sát & khung pháp lý).",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp từ an toàn mạng phổ thông (B1 Unit 6) lên tư duy quản trị & đạo đức AI bậc B2.",
                                "next": "Bài 4.2 làm chủ hệ thống Reporting Verbs bậc B2 để trích dẫn quan điểm chuyên gia, cảnh báo và khuyến nghị chính sách.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U4.1] Chọn câu sử dụng thuật ngữ đạo đức AI & công nghệ ĐÚNG hoàn toàn:",
                                [
                                    "Biased training data can create algorithmic bias, so automated screening tools require human oversight.",
                                    "Bias training data can create algorithm bias, so automatic tools never need informed content.",
                                    "After suffering a data break, the platform asked for an oversight.",
                                    "Informed consent means collecting private data secretly without telling users.",
                                ],
                                "Biased training data can create algorithmic bias, so automated screening tools require human oversight.",
                                "Tính từ 'Biased', cụm 'algorithmic bias', 'automated screening' và 'human oversight' chuẩn xác 100%.",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "[B2 U4.1] Điền 1 từ hoàn thành cụm 'sự đồng thuận có đầy đủ thông tin' (CHÚ Ý không nhầm với content): 'Apps must obtain explicit, informed ____ before sharing health records.'",
                                ["consent"],
                                "'informed consent' = sự đồng thuận khi đã được cung cấp đầy đủ thông tin.",
                                "7 chữ cái, kết thúc bằng nt",
                                10,
                            ),
                            _match(
                                "[B2 U4.1] Nối thuật ngữ AI & bảo mật B2 với định nghĩa chính xác:",
                                {
                                    "data breach": "sự cố rò rỉ hoặc đánh cắp dữ liệu mật",
                                    "algorithmic bias": "kết quả thiên vị phát sinh từ dữ liệu/thuật toán",
                                    "automation": "tự động hóa các tác vụ lặp lại bằng hệ thống",
                                    "human oversight": "sự giám sát kiểm soát của con người",
                                },
                                "4 thuật ngữ này xuất hiện dày đặc trong báo chí công nghệ và đề đọc/viết B2.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u4-l2-reporting-verbs-grammar",
                        "title": "Bài 4.2: Ngữ pháp — Hệ thống Động từ Tường thuật B2 (Reporting Verbs: insist on, deny, warn, urge, advise, recommend that)",
                        "skill_focus": "grammar",
                        "objective": "Sử dụng chính xác 4 nhóm cấu trúc động từ tường thuật bậc B2 (+ to V, + O + to V, + V-ing / prep + V-ing, + that-clause) để tóm lược lập luận chuyên gia sinh động thay cho 'said / told'.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Phân loại và áp dụng chuẩn xác 4 nhóm Reporting Verbs: (1) V + to V (agree, refuse, promise, threaten); (2) V + O + to V (urge, advise, encourage, warn, remind); (3) V + (prep) + V-ing (deny, admit, suggest, insist on, apologize for, accuse someone of); (4) V + that + S + (should) + V (recommend, insist, claim, argue).",
                                "Tránh các lỗi ghép cấu trúc sai kinh điển ở B2 ('suggest someone to do', 'deny to do', 'insist to do', 'accuse someone for').",
                            ],
                            "introduction": "Ở B1 bạn dùng 'He said...', 'She told us...'. Lên B2, một bài báo hay bài phân tích chuyên nghiệp cần truyền tải chính xác SẮC THÁI lập luận của người nói: công ty phủ nhận cáo buộc ('denied selling user data'), chuyên gia thúc giục chính phủ ('urged lawmakers to regulate'), hay ủy ban khăng khăng đòi minh bạch ('insisted on publishing audit results')!",
                            "grammar": [
                                {
                                    "title": "Advanced Reporting Verbs & Verb Patterns",
                                    "formula": "Nhóm 1: verb + to V (refuse/promise/offer) | Nhóm 2: verb + O + (not) to V (urge/warn/advise/persuade) | Nhóm 3: verb + (O + prep) + V-ing (deny/admit/insist on/warn against/accuse O of) | Nhóm 4: verb + that + clause (claim/argue/recommend that S + (should) V)",
                                    "explanation": "Mỗi nhóm Reporting Verb đi kèm một khung ngữ pháp cố định: 1) Hành động cam kết/từ chối của chính người nói -> + to V ('The firm refused to disclose its training dataset'). 2) Tác động tới người khác -> + Object + (not) to V ('Regulators urged platforms to strengthen encryption'). 3) Thừa nhận/phủ nhận/đề xuất/cáo buộc -> + V-ing hoặc Giới từ + V-ing ('The vendor denied storing voice clips'; 'Critics accused the app of tracking students'; 'Experts warned against relying blindly on AI'). 4) Khuyến nghị trang trọng -> 'recommend / insist / propose that + S + V(nguyên mẫu / should V)'.",
                                    "affirmative": "Privacy advocates insisted on publishing independent bias audits before the tool went live.",
                                    "negative": "The startup denied collecting biometric data without informed consent.",
                                    "question": "Did the ethics committee advise universities to ban AI tools or to teach responsible use?",
                                    "comparison": "warn + O + not to V ('warned students not to paste private passwords') = warn (O) against + V-ing ('warned against pasting private passwords'). | accuse O OF V-ing ≠ blame O FOR V-ing!",
                                    "usage": "Trích dẫn lập luận chuyên gia trong bài luận, tóm tắt hội nghị và viết bản tin phân tích công nghệ – xã hội.",
                                    "examples": [
                                        "The European panel urged technology firms to label all AI-generated images clearly.",
                                        "Several researchers warned against replacing human teachers with automated grading alone.",
                                        "The platform admitted failing to notify users quickly after the data breach.",
                                        "The committee recommended that every school adopt clear ethical guidelines on AI.",
                                    ],
                                    "common_mistakes": [
                                        "Dùng 'to V' sau deny / admit / suggest / insist on: ✗ 'He denied to steal data' -> ✓ 'He denied stealing data'.",
                                        "Nhầm giới từ của 'accuse' và 'blame': ✓ 'accuse someone OF + V-ing' ≠ 'blame someone FOR + V-ing'.",
                                        "Dùng 'insist to V': ✗ 'She insisted to review the contract' -> ✓ 'She insisted on reviewing the contract' hoặc 'She insisted that she review...'.",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "Bảng tra nhanh 6 động từ tường thuật hay thi nhất B2",
                                "steps": [
                                    "deny / admit / suggest + V-ing (không dùng 'to V').",
                                    "urge / advise / encourage / persuade + O + to V.",
                                    "insist ON + V-ing | warn (O) AGAINST + V-ing (hoặc warn O not to V).",
                                    "accuse O OF + V-ing | blame O FOR + V-ing.",
                                ],
                                "worked_example": "Họ cáo buộc ứng dụng theo dõi vị trí trái phép -> They accused the app of tracking locations without consent.",
                            },
                            "independent_practice": {
                                "title": "Viết lại 3 câu nói thành câu Reporting Verbs B2",
                                "task": "Chuyển sang câu tường thuật dùng (1) denied, (2) urged, (3) warned against cho 3 câu: 'We didn't sell user data'; 'Please update your privacy law soon!'; 'Don't rely blindly on AI summaries.'",
                                "self_check": ["Kiểm tra lại từng giới từ: denied + V-ing, urged + O + to V, warned against + V-ing!"],
                            },
                            "summary": [
                                "Nhóm V-ing: deny, admit, suggest, insist on, warn against, accuse O of, blame O for.",
                                "Nhóm to V: refuse/promise + to V; urge/advise/warn/persuade + O + (not) to V.",
                                "Thay 'said' bằng Reporting Verbs làm bài viết & bài nói B2 chính xác và giàu sắc thái hơn hẳn.",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp từ Reported Speech nền tảng (B1 Unit 4: say/tell/ask) lên hệ thống Reporting Verbs chuyên sâu B2.",
                                "next": "Bài 4.3 đọc bài phân tích tranh luận toàn cầu về AI trong tuyển dụng và giáo dục.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U4.2] Chọn câu sử dụng Reporting Verbs ĐÚNG cấu trúc ở cả hai vế:",
                                [
                                    "The company denied selling student data and insisted on publishing an independent security audit.",
                                    "The company denied to sell student data and insisted to publish an independent audit.",
                                    "Critics accused the platform for tracking users and urged governments regulating AI.",
                                    "Experts warned students against to paste private passwords into public chatbots.",
                                ],
                                "The company denied selling student data and insisted on publishing an independent security audit.",
                                "'deny + V-ing' (selling) và 'insist on + V-ing' (publishing) hoàn toàn chuẩn xác.",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "[B2 U4.2] Chọn cặp giới từ điền đúng: 'Watchdogs accused the startup ____ hiding the data breach and blamed poor oversight ____ the delay.'",
                                ["of / for", "for / of", "against / on", "on / with"],
                                "of / for",
                                "Cấu trúc cố định: 'accuse someone OF + V-ing/N' và 'blame something/someone FOR + N/V-ing'.",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "[B2 U4.2] Điền 2 từ (cách nhau 1 dấu cách): 'Educators warned ____ ____ (against / rely) blindly on automated essay graders without human review.'",
                                ["against relying"],
                                "'warn against + V-ing' ('warned against relying').",
                                "against + V-ing",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u4-l3-ai-hiring-education-reading",
                        "title": "Bài 4.3: Đọc hiểu — Khi AI Tham gia Tuyển dụng và Chấm bài: Cơ hội hay Rủi ro Thiên kiến?",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài phân tích đạo đức AI bậc B2 (~255 từ), nhận diện các quan điểm khác nhau được trích dẫn qua Reporting Verbs và đánh giá lập luận về 'human-in-the-loop'.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt chính xác lập trường của từng nhóm bên liên quan (doanh nghiệp, nhà nghiên cứu đạo đức, nhà quản lý) qua động từ tường thuật (claim, warn against, urge, insist on).",
                                "Hiểu khái niệm cốt lõi 'human-in-the-loop' trong thiết kế hệ thống AI có trách nhiệm.",
                            ],
                            "introduction": "Hàng nghìn doanh nghiệp lớn đang dùng AI lọc hồ sơ xin việc trong vài giây. Nhưng điều gì xảy ra nếu thuật toán âm thầm sao chép những định kiến lịch sử? Bài đọc B2 này mổ xẻ cả hai mặt của câu chuyện.",
                            "reading": {
                                "title": "Who Decides? The Ethics of Automated Screening in Hiring and Education",
                                "text": "When a multinational company receives ten thousand applications for twenty entry-level positions, manual screening can take weeks. Supporters of workplace automation argue that AI-assisted tools speed up hiring, reduce administrative fatigue, and help recruiters spot qualified candidates from non-traditional backgrounds who might otherwise be overlooked. Several software vendors also claim that well-designed models evaluate every applicant against the same objective criteria.\n\nYet independent audits tell a more cautious story. In several documented cases, researchers accused automated résumé screeners of penalizing career gaps or favoring keywords associated with specific universities—patterns inherited directly from biased historical hiring data. Privacy advocates have likewise warned against video-interview algorithms that claim to score 'enthusiasm' from facial expressions, arguing that such systems unfairly disadvantage neurodivergent or non-native speakers.\n\nRather than calling for a total ban, most technology ethicists urge organizations to adopt a 'human-in-the-loop' model. Under this approach, AI may summarize applications or flag missing qualifications, but final decisions must remain with trained human reviewers. Lawmakers in several regions now insist on clear rules: candidates must be informed whenever automated screening is used, vendors must conduct regular bias audits, and applicants must have the right to request a human review. Innovation works best when efficiency never outruns fairness.",
                                "translation": "Khi một tập đoàn đa quốc gia nhận mười nghìn đơn ứng tuyển cho hai mươi vị trí mới ra trường, việc sàng lọc thủ công có thể mất nhiều tuần. Những người ủng hộ tự động hóa nơi làm việc lập luận rằng các công cụ hỗ trợ AI giúp tăng tốc tuyển dụng, giảm mệt mỏi hành chính và giúp nhà tuyển dụng phát hiện những ứng viên có năng lực từ nền tảng phi truyền thống vốn có thể bị bỏ sót. Một số nhà cung cấp phần mềm cũng tuyên bố rằng các mô hình được thiết kế tốt đánh giá mọi ứng viên theo cùng tiêu chí khách quan.\n\nTuy nhiên, các cuộc kiểm toán độc lập lại kể một câu chuyện thận trọng hơn. Trong nhiều trường hợp được ghi nhận, các nhà nghiên cứu cáo buộc phần mềm sàng lọc CV tự động trừ điểm các khoảng nghỉ nghề nghiệp hoặc ưu ái các từ khóa gắn với một số trường đại học nhất định — những khuôn mẫu thừa hưởng trực tiếp từ dữ liệu tuyển dụng lịch sử bị thiên lệch. Các nhà hoạt động quyền riêng tư cũng cảnh báo chống lại các thuật toán phỏng vấn video tự nhận chấm điểm 'sự nhiệt tình' qua biểu cảm khuôn mặt, lập luận rằng các hệ thống này gây bất lợi bất công cho người có đặc thù thần kinh khác biệt hoặc người không nói tiếng bản xứ.\n\nThay vì kêu gọi cấm hoàn toàn, hầu hết các nhà đạo đức công nghệ thúc giục các tổ chức áp dụng mô hình 'con người trong vòng quyết định' (human-in-the-loop). Theo cách tiếp cận này, AI có thể tóm tắt hồ sơ hoặc gắn cờ các điều kiện còn thiếu, nhưng quyết định cuối cùng phải thuộc về chuyên viên đánh giá con người được đào tạo. Các nhà lập pháp ở nhiều khu vực hiện khăng khăng yêu cầu những quy tắc rõ ràng: ứng viên phải được thông báo mỗi khi sàng lọc tự động được dùng, nhà cung cấp phải tiến hành kiểm toán thiên kiến định kỳ, và ứng viên có quyền yêu cầu con người xem xét lại. Đổi mới hoạt động tốt nhất khi hiệu suất không bao giờ vượt trước sự công bằng.",
                                "key_vocabulary": [
                                    {"word": "human-in-the-loop", "meaning": "mô hình giữ con người trong vòng kiểm soát và ra quyết định cuối cùng"},
                                    {"word": "penalize", "meaning": "trừ điểm, xử bất lợi"},
                                    {"word": "inherited from", "meaning": "thừa hưởng / kế thừa từ (dữ liệu lịch sử)"},
                                    {"word": "outrun", "meaning": "chạy vượt trước, bỏ lại phía sau"},
                                ],
                                "strategy_tips": [
                                    "Chú ý sự khác biệt giữa 'claim' (nhà cung cấp TỰ TUYÊN BỐ — mang sắc thái cần kiểm chứng) với 'documented cases / audits' (bằng chứng thực tế đã kiểm toán).",
                                ],
                                "comprehension_questions": [
                                    "Where did the bias in some automated résumé screeners originally come from?",
                                    "What are the three rules lawmakers are insisting on in paragraph 3?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Đọc sắc thái lập luận qua Reporting Verbs trong bài",
                                "steps": [
                                    "Supporters 'argue' / Vendors 'claim' -> quan điểm ủng hộ (cần đối chiếu bằng chứng).",
                                    "Researchers 'accused ... of penalizing' / Advocates 'warned against' -> phản biện dựa trên kiểm toán.",
                                    "Ethicists 'urge ... to adopt' / Lawmakers 'insist on' -> giải pháp quản trị cân bằng.",
                                ],
                                "worked_example": "Mô hình 'human-in-the-loop': AI hỗ trợ tóm tắt/gắn cờ, CON NGƯỜI giữ quyết định cuối cùng.",
                            },
                            "independent_practice": {
                                "title": "Tóm tắt nguyên tắc 'human-in-the-loop' bằng 2 câu",
                                "task": "Dùng 'urge' hoặc 'insist on' để tóm tắt khuyến nghị của các chuyên gia đạo đức công nghệ trong bài.",
                                "self_check": ["Bạn đã chia đúng cấu trúc ngữ pháp của động từ tường thuật vừa chọn chưa?"],
                            },
                            "summary": [
                                "AI sàng lọc giúp giảm tải hành chính nhưng dễ kế thừa thiên kiến lịch sử; giải pháp tối ưu là 'human-in-the-loop' kèm minh bạch, kiểm toán thiên kiến và quyền yêu cầu con người rà soát.",
                            ],
                            "knowledge_connection": {
                                "previous": "Ứng dụng trọn vẹn từ vựng Unit 4.1 (algorithmic bias, automation, oversight) và Reporting Verbs Unit 4.2.",
                                "next": "Bài 4.4 luyện nghe cuộc tranh luận tại trường đại học về quy định sử dụng AI trong bài tập sinh viên.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U4.3] Theo đoạn 2, vì sao một số hệ thống sàng lọc CV tự động lại có hành vi thiên vị ứng viên?",
                                [
                                    "Because they inherited biased patterns directly from historical hiring data.",
                                    "Because recruiters refused to install high-speed internet.",
                                    "Because automated tools can only process ten applications per week.",
                                    "Because lawmakers banned human reviewers from checking résumés.",
                                ],
                                "Because they inherited biased patterns directly from historical hiring data.",
                                "Đoạn 2 chỉ rõ: 'patterns inherited directly from biased historical hiring data.'",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B2 U4.3] Trong mô hình 'human-in-the-loop' ở đoạn 3, ranh giới vai trò giữa AI và con người được xác định thế nào?",
                                [
                                    "AI may summarize applications or flag missing criteria, while trained human reviewers make final decisions.",
                                    "Automated screening models issue all final rejection notices without disclosing algorithmic scoring to applicants.",
                                    "Organizations prohibit every form of digital resume parsing and require strictly handwritten evaluations.",
                                    "Automated video-interview systems rank candidate tone and facial expressions without periodic bias audits.",
                                ],
                                "AI may summarize applications or flag missing criteria, while trained human reviewers make final decisions.",
                                "Đoạn 3 nêu rõ: 'AI may summarize applications or flag missing qualifications, but final decisions must remain with trained human reviewers.'",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "[B2 U4.3] Hầu hết các nhà đạo đức công nghệ trong bài kêu gọi cấm hoàn toàn mọi công cụ AI trong tuyển dụng.",
                                False,
                                "Sai — đoạn 3 mở đầu: 'Rather than calling for a total ban, most technology ethicists urge organizations to adopt a human-in-the-loop model.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u4-l4-campus-ai-policy-listening",
                        "title": "Bài 4.4: Luyện nghe — Cuộc họp Hội đồng Trường: Xây dựng Quy định Dùng AI Công bằng",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu buổi họp xây dựng chính sách AI tại đại học giữa Phó khoa và đại diện sinh viên, nhận diện các đề xuất, phản biện và 3 nguyên tắc được thông qua.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Bắt chính xác sắc thái đồng thuận và phản đối qua Reporting Verbs & cụm điều chỉnh lập trường trong thảo luận học thuật.",
                                "Ghi chú đầy đủ 3 quy định cuối cùng được hội đồng thống nhất cho học kỳ tới.",
                            ],
                            "introduction": "Trường đại học nên cấm AI hoàn toàn hay hướng dẫn sinh viên dùng AI có trách nhiệm? Hãy nghe buổi họp giữa Phó khoa Trần và đại diện sinh viên Vy để xem hai bên đi đến đồng thuận ra sao!",
                            "listening": _b2_listening(
                                "Phó khoa Trần và đại diện sinh viên Vy thảo luận dự thảo chính sách sử dụng AI trong làm bài tập và nghiên cứu cho học kỳ mới.",
                                "Dean Tran: Vy, thanks for bringing student feedback to our policy committee. Last month, several professors urged the faculty to ban generative AI completely on coursework, arguing it undermines independent writing skills.\nVy: We understand why lecturers are concerned, Dean Tran. Students openly admit relying too heavily on AI summaries can hurt real learning. However, our student council warned against a blanket ban for two reasons: first, AI-detection tools are often inaccurate and sometimes falsely accuse non-native English writers of cheating; second, graduates will be expected to use AI responsibly in modern workplaces.\nDean Tran: Those are very persuasive points—especially regarding false accusations against second-language learners. So what alternative framework does the student council propose?\nVy: We recommend a transparent three-tier guideline. For closed exams, AI remains strictly prohibited. For take-home essays, students may use AI to brainstorm outlines or check grammar, as long as they disclose how it was used in a brief note—and they remain 100 percent accountable for verifying every fact and citation.\nDean Tran: I like that balance. The faculty will also insist on banning the upload of confidential research data or classmates' work into public chatbots without informed consent. Let's present this joint framework at Monday's senate meeting!",
                                "Phó khoa Trần: Cảm ơn Vy đã mang phản hồi sinh viên tới ủy ban chính sách. Tháng trước, một số giảng viên đã thúc giục khoa cấm hoàn toàn AI tạo sinh trong bài tập, lập luận rằng nó làm suy yếu kỹ năng viết độc lập.\nVy: Tụi em hiểu vì sao thầy cô lo lắng ạ. Sinh viên cũng thẳng thắn thừa nhận việc phụ thuộc quá mức vào bản tóm tắt của AI có thể gây hại cho việc học thực chất. Tuy nhiên, hội sinh viên cảnh báo không nên cấm trắng vì hai lý do: thứ nhất, các công cụ phát hiện AI thường thiếu chính xác và đôi khi cáo buộc oan người viết tiếng Anh không phải bản ngữ gian lận; thứ hai, sinh viên ra trường sẽ được kỳ vọng biết dùng AI có trách nhiệm tại nơi làm việc hiện đại.\nPhó khoa Trần: Những lập luận đó rất thuyết phục — đặc biệt là chuyện cáo buộc nhầm sinh viên học tiếng Anh như ngoại ngữ. Vậy hội sinh viên đề xuất khung thay thế nào?\nVy: Tụi em khuyến nghị khung hướng dẫn ba mức minh bạch. Với bài thi đóng, AI vẫn bị cấm nghiêm ngặt. Với bài luận làm ở nhà, sinh viên có thể dùng AI để động não dàn ý hoặc kiểm tra ngữ pháp, miễn là họ công khai cách sử dụng trong một ghi chú ngắn — và chịu trách nhiệm 100% kiểm chứng mọi dữ kiện và trích dẫn.\nPhó khoa Trần: Thầy rất thích sự cân bằng đó. Khoa cũng sẽ kiên quyết cấm việc tải dữ liệu nghiên cứu bảo mật hay bài làm của bạn cùng lớp lên chatbot công khai khi chưa có sự đồng thuận rõ ràng. Hãy cùng trình bày khung chung này tại cuộc họp hội đồng trường thứ Hai nhé!",
                                [
                                    "a blanket ban (lệnh cấm toàn bộ không phân biệt trường hợp)",
                                    "falsely accuse ... of cheating (cáo buộc oan ... gian lận)",
                                    "disclose how it was used (công khai minh bạch cách đã sử dụng)",
                                    "verify every fact and citation (kiểm chứng mọi dữ kiện và trích dẫn)",
                                ],
                                "Lập bảng 3 lớp chính sách được chốt: (1) Closed exams -> Prohibited; (2) Take-home essays -> Brainstorming/grammar allowed WITH disclosure + fact verification; (3) Privacy rule -> No uploading confidential/peer work without informed consent.",
                            ),
                            "guided_practice": {
                                "title": "Phân tích 2 lý do phản đối 'lệnh cấm trắng' của Vy",
                                "steps": [
                                    "Lý do 1: Công cụ dò AI thiếu chính xác, dễ cáo buộc oan người học tiếng Anh không phải bản ngữ.",
                                    "Lý do 2: Thị trường lao động hiện đại kỳ vọng sinh viên tốt nghiệp biết sử dụng AI có trách nhiệm.",
                                ],
                                "worked_example": "Điều kiện dùng AI cho bài luận ở nhà: công khai cách dùng (disclose) + tự chịu trách nhiệm 100% kiểm chứng dữ kiện & trích dẫn.",
                            },
                            "independent_practice": {
                                "title": "Tường thuật lại kết quả buổi họp bằng 3 Reporting Verbs",
                                "task": "Viết hoặc nói 3 câu dùng 'urged', 'warned against' và 'insisted on' để tóm tắt cuộc họp của Phó khoa Trần và Vy.",
                                "self_check": ["Bạn đã chia đúng mẫu động từ cho cả 3 Reporting Verbs chưa?"],
                            },
                            "summary": [
                                "Chính sách AI công bằng bậc đại học cân bằng giữa liêm chính học thuật, minh bạch (disclosure), trách nhiệm kiểm chứng và bảo vệ quyền riêng tư dữ liệu.",
                            ],
                            "knowledge_connection": {
                                "previous": "Luyện nghe trực tiếp đầy đủ Reporting Verbs ('urged ... to ban', 'admit relying', 'warned against', 'accuse ... of cheating', 'insist on banning') và từ vựng Unit 4.",
                                "next": "Bài 4.5 thực hành Nói tranh biện đạo đức công nghệ & Viết Chính sách / Bài luận Phân tích AI 185 từ.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U4.4] Đâu là một trong hai lý do Hội sinh viên cảnh báo KHÔNG nên ban hành 'lệnh cấm trắng' (blanket ban) đối với AI?",
                                [
                                    "AI-detection tools are often inaccurate and can falsely accuse non-native English writers of cheating.",
                                    "Student representatives argue that chatbots should be permitted to draft entire closed-book final exams.",
                                    "Faculty departments have already agreed to eliminate take-home essays across all undergraduate courses.",
                                    "Free public AI chatbots legally guarantee full confidentiality for unpublished university research datasets.",
                                ],
                                "AI-detection tools are often inaccurate and can falsely accuse non-native English writers of cheating.",
                                "Vy chỉ rõ hai lý do: công cụ dò AI dễ cáo buộc oan người viết ngoại ngữ, và nơi làm việc hiện đại đòi hỏi kỹ năng dùng AI có trách nhiệm.",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B2 U4.4] Theo khung đề xuất ba mức, sinh viên PHẢI làm gì nếu dùng AI hỗ trợ dàn ý hoặc kiểm tra ngữ pháp cho bài luận ở nhà?",
                                [
                                    "Disclose how AI was used in a brief note and remain 100% accountable for verifying all facts and citations",
                                    "Upload classmates' unpublished drafts into public chatbots to benchmark writing styles and vocabulary",
                                    "Omit any mention of grammar or outline tools so course instructors assume the draft was entirely manual",
                                    "Extend the same outline-assistant permission automatically to timed closed-book midterm and final exams",
                                ],
                                "Disclose how AI was used in a brief note and remain 100% accountable for verifying all facts and citations",
                                "Vy nêu điều kiện rất rõ: 'disclose how it was used in a brief note—and they remain 100 percent accountable for verifying every fact and citation.'",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "[B2 U4.4] Phó khoa Trần nhấn mạnh sẽ cấm việc tải bài làm của bạn học hoặc dữ liệu nghiên cứu mật lên chatbot công khai khi chưa có sự đồng thuận.",
                                True,
                                "Đúng — Phó khoa Trần nói rõ: 'The faculty will also insist on banning the upload of confidential research data or classmates' work into public chatbots without informed consent.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u4-l5-ai-ethics-speaking-writing",
                        "title": "Bài 4.5: Nói & Viết — Tranh biện Đạo đức AI & Viết Bài phân tích Quan điểm Đa chiều B2",
                        "skill_focus": "mixed",
                        "objective": "Trình bày lập luận có sắc thái về đạo đức công nghệ bằng Reporting Verbs và viết bài luận phân tích hai luồng quan điểm (Discussion Essay, 175–205 từ) chuẩn CEFR B2.",
                        "estimated_minutes": 24,
                        "content": {
                            "learning_objectives": [
                                "Trích dẫn và phản biện quan điểm của nhiều nhóm chuyên gia trong bài nói & viết bằng Reporting Verbs đa dạng (argue, claim, warn against, urge, insist on).",
                                "Viết Discussion Essay ('Discuss both views and give your own opinion') đúng chuẩn học thuật B2: không thiên vị ở phần trình bày hai góc nhìn, rồi chốt quan điểm cân bằng có điều kiện.",
                            ],
                            "introduction": "Dạng bài 'Discuss both views and give your opinion' là thước đo điển hình của trình độ CEFR B2. Sử dụng đúng Reporting Verbs giúp bạn tường thuật công bằng cả hai luồng ý kiến trước khi khẳng định lập trường sắc bén của riêng mình.",
                            "speaking": {
                                "topic": "Tranh biện: 'Các trường đại học nên cấm hay cho phép sử dụng công cụ AI có kiểm soát trong học tập?'",
                                "scenario": "Bạn tham gia phiên tranh biện học thuật 2 phút bảo vệ mô hình sử dụng AI minh bạch, có giám sát con người.",
                                "useful_phrases": [
                                    "Critics rightly warn against over-reliance on automation, arguing that...",
                                    "On the other hand, educators who support guided AI use point out that...",
                                    "Rather than enforcing a blanket ban, institutions should insist on transparency and human oversight.",
                                    "Ultimately, students must remain accountable for verifying every claim and protecting data privacy.",
                                ],
                                "prompts": [
                                    "Summarize the strongest argument for restricting AI in education.",
                                    "Present the strongest counter-argument for guided, responsible use.",
                                    "Conclude with your own balanced policy recommendation.",
                                ],
                                "sample_dialogue": [
                                    "Debater A: Some lecturers urge universities to ban AI tools outright, claiming that students stop developing critical thinking when chatbots draft essays for them.",
                                    "Debater B: That concern is valid, and no one denies the risk of passive copy-pasting. However, many researchers warn against blanket bans because detection tools frequently misfire and falsely accuse second-language learners.",
                                    "Debater A: So how do we protect academic integrity without banning the technology?",
                                    "Debater B: By redesigning assessments and insisting on transparent disclosure—keeping closed exams AI-free while teaching students to use AI critically for brainstorming and always verify citations themselves.",
                                ],
                                "pronunciation_focus": "Nhấn rõ các động từ lập luận mang trọng lượng ('WARN against', 'DENY the risk', 'inSIST on', 'acCOUNTable') để tăng sức thuyết phục khi tranh biện.",
                                "tips": "Trong tranh biện B2, mở đầu câu phản hồi bằng việc công nhận phần hợp lý của đối thủ ('That concern is valid, and no one denies...') luôn tạo ấn tượng chững chạc, thuyết phục hơn là bác bỏ gay gắt.",
                            },
                            "writing": {
                                "task": "Viết bài Discussion Essay (175–205 từ) trả lời đề bài: 'Some experts urge schools and employers to restrict artificial intelligence tools strictly, while others argue that guided AI use prepares people for the future. Discuss both views and give your own opinion.'",
                                "word_count_target": "175–205 từ",
                                "structure_guide": [
                                    "Đoạn 1 — Mở bài (2–3 câu): Giới thiệu cuộc tranh luận và nêu rõ hướng lập trường (tích hợp có giám sát).",
                                    "Đoạn 2 — Góc nhìn 1 (Hạn chế chặt): Dùng 'Critics warn against...' / 'They argue that...' (mất tư duy độc lập, algorithmic bias, data breaches).",
                                    "Đoạn 3 — Góc nhìn 2 (Hướng dẫn có kiểm soát): Dùng 'Proponents insist that...' / 'Educators point out...' (sẵn sàng nghề nghiệp, tránh cáo buộc nhầm).",
                                    "Đoạn 4 — Quan điểm cá nhân & Kết bài (3 câu): Chốt giải pháp human-in-the-loop + minh bạch & kiểm chứng.",
                                ],
                                "checklist": [
                                    "Đạt 175–205 từ và cân đối đầy đủ cả 2 luồng quan điểm + ý kiến cá nhân?",
                                    "Dùng đúng ngữ pháp ít nhất 4 Reporting Verbs B2 (urge, warn against, deny, insist on, argue, claim)?",
                                    "Có từ vựng Unit 4 (automation, algorithmic bias, informed consent, data breach, human oversight)?",
                                ],
                                "sample_answer": "As artificial intelligence spreads rapidly across classrooms and workplaces, a heated debate has emerged over whether institutions should strictly restrict AI tools or integrate them with guidance. While both positions highlight real concerns, transparent regulation offers a far more sustainable path than an outright ban.\n\nThose who urge strict restrictions raise valid warnings. Educators warn against letting students outsource drafting and research to chatbots, arguing that over-reliance weakens independent critical thinking. Privacy advocates also point to documented cases of algorithmic bias and data breaches, insisting that personal records must never be fed into commercial models without informed consent.\n\nConversely, proponents of guided adoption contend that blanket bans are impractical and short-sighted. Employers increasingly expect graduates to collaborate effectively with automation, and unreliable AI detectors often falsely accuse second-language writers of misconduct. Teaching learners how to verify facts and critique machine outputs builds genuine digital literacy.\n\nIn my view, schools and companies should adopt a human-in-the-loop policy: keeping core evaluations AI-free while permitting disclosed assistance elsewhere, ensuring efficiency never replaces fairness or human accountability. Periodic bias reviews will further ensure these institutional standards adapt responsibly as technology evolves.",
                                "sample_vi": "Khi trí tuệ nhân tạo lan rộng nhanh chóng trong lớp học và công sở, một cuộc tranh luận sôi nổi đã nổ ra về việc các tổ chức nên hạn chế nghiêm ngặt công cụ AI hay tích hợp chúng có định hướng. Dù cả hai lập trường đều nêu ra những lo ngại có thật, quy định minh bạch mang lại con đường bền vững hơn nhiều so với lệnh cấm tuyệt đối.\n\nNhững người thúc giục hạn chế chặt chẽ đưa ra những cảnh báo xác đáng. Các nhà giáo dục cảnh báo chống lại việc để học sinh phó mặc khâu viết và nghiên cứu cho chatbot, lập luận rằng sự phụ thuộc quá mức làm suy yếu tư duy phản biện độc lập. Những người bảo vệ quyền riêng tư cũng chỉ ra các vụ thiên kiến thuật toán và rò rỉ dữ liệu đã được ghi nhận, khẳng định dữ liệu cá nhân không bao giờ được đưa vào mô hình thương mại khi chưa có sự đồng thuận đầy đủ.\n\nNgược lại, những người ủng hộ áp dụng có định hướng cho rằng lệnh cấm trắng là thiếu thực tế và thiển cận. Nhà tuyển dụng ngày càng kỳ vọng sinh viên tốt nghiệp biết phối hợp hiệu quả với tự động hóa, còn các công cụ dò AI thiếu tin cậy thường cáo buộc oan người viết ngoại ngữ gian lận. Dạy người học cách kiểm chứng dữ kiện và phản biện đầu ra của máy móc sẽ xây dựng năng lực số thực chất.\n\nTheo quan điểm của tôi, trường học và doanh nghiệp nên áp dụng chính sách con người trong vòng kiểm soát: giữ các kỳ đánh giá cốt lõi không dùng AI đồng thời cho phép hỗ trợ có công khai minh bạch ở các khâu khác, đảm bảo hiệu suất không bao giờ thay thế sự công bằng và trách nhiệm con người.",
                                "common_errors": [
                                    "Quên nêu quan điểm cá nhân rõ ràng trong đề 'Discuss both views and give your own opinion'.",
                                    "Dùng sai mẫu động từ sau 'warn against' hoặc 'insist on'.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra sự đa dạng Reporting Verbs trong bài luận B2",
                                "steps": [
                                    "Đừng lặp lại 'say / think' 5 lần! Thay bằng: urge (thúc giục), warn against (cảnh báo tránh), argue / contend (lập luận), insist (khẳng định/kiên quyết), point to (chỉ ra dẫn chứng).",
                                ],
                                "worked_example": "'Conversely, proponents contend that...' chuyển sang góc nhìn đối lập cực kỳ mượt mà và chuẩn học thuật.",
                            },
                            "independent_practice": {
                                "title": "Viết Discussion Essay 185 từ về đạo đức AI",
                                "task": "Soạn đủ 4 đoạn theo structure_guide và tự chấm theo 3 tiêu chí checklist.",
                                "self_check": ["Bài viết đã công bằng với cả 2 phía, có quan điểm cá nhân rõ và sạch lỗi giới từ Reporting Verbs chưa?"],
                            },
                            "summary": [
                                "Discussion Essay chuẩn B2 dùng Reporting Verbs đa dạng để trình bày hai góc nhìn khách quan trước khi tổng hợp quan điểm cá nhân có điều kiện.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng kết toàn bộ Unit 4 và Chương 2 (Vấn đề Xã hội & Đạo đức Công nghệ số).",
                                "next": "Hoàn thành Unit 4 & Chương 2 Assessment để bước sang Chương 3 (Toàn cầu hóa & Chính sách Môi trường — Mixed Conditionals & Participle Clauses)!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U4.5] Chọn câu chuyển đoạn sang góc nhìn đối lập trong bài Discussion Essay ĐÚNG ngữ pháp và học thuật nhất:",
                                [
                                    "Conversely, proponents of guided AI use warn against blanket bans and insist on teaching fact verification.",
                                    "On the other side, people who like AI warn against to ban it and insist to teach verification.",
                                    "Conversely, proponents deny that teaching digital literacy is useful.",
                                    "In contrast, educators accuse students for using informed content.",
                                ],
                                "Conversely, proponents of guided AI use warn against blanket bans and insist on teaching fact verification.",
                                "'Conversely', 'warn against + N' và 'insist on + V-ing' đều đạt chuẩn học thuật B2.",
                                "grammar_practice",
                                10,
                            ),
                            _order(
                                "[B2 U4.5] Sắp xếp thành câu tường thuật khuyến nghị chính sách chuẩn B2:",
                                ["Technology", "ethicists", "urge", "companies", "to", "conduct", "regular", "bias", "audits."],
                                "Cấu trúc 'urge + Object + to V' ('urge companies to conduct...').",
                                15,
                            ),
                            _fill(
                                "[B2 U4.5] Điền 1 từ hoàn thành cụm 'mô hình con người giữ quyền quyết định cuối cùng': 'Experts recommend a human-in-the-____ framework for automated hiring.'",
                                ["loop"],
                                "Thuật ngữ tiêu chuẩn toàn cầu là 'human-in-the-loop'.",
                                "4 chữ cái, bắt đầu bằng l",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B2 Unit 4 Assessment] Chọn câu sử dụng Reporting Verbs ĐÚNG hoàn toàn ở mọi vị trí:",
                        [
                            "Regulators urged the platform to fix the security flaw after watchdogs accused it of hiding a data breach.",
                            "Regulators urged the platform fixing the flaw after watchdogs accused it for hiding a data break.",
                            "The startup denied to collect private records and insisted to obtain consent.",
                            "Professors warned students against to rely blindly on automated summaries.",
                        ],
                        "Regulators urged the platform to fix the security flaw after watchdogs accused it of hiding a data breach.",
                        "'urge + O + to V' và 'accuse + O + of + V-ing' + 'data breach' hoàn toàn chuẩn xác.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[B2 Unit 4 Assessment] Chọn câu thể hiện ĐÚNG khái niệm đạo đức AI bậc B2:",
                        [
                            "Informed consent ensures users understand how their personal data will be used before agreeing.",
                            "Algorithmic bias never occurs when models learn from historical hiring records.",
                            "A blanket ban encourages students to disclose responsible AI assistance transparently.",
                            "Human oversight means removing humans from every final decision.",
                        ],
                        "Informed consent ensures users understand how their personal data will be used before agreeing.",
                        "Định nghĩa chính xác của 'informed consent' (sự đồng thuận có đầy đủ thông tin).",
                        "vocabulary_practice",
                        15,
                    ),
                    _fill(
                        "[B2 Unit 4 Assessment] Điền dạng đúng của 'store': 'The vendor strongly denied ____ (store) voice recordings without explicit consent.'",
                        ["storing"],
                        "Sau 'deny' luôn dùng V-ing ('storing').",
                        "V-ing của store",
                        15,
                    ),
                    _tf(
                        "[B2 Unit 4 Assessment] Câu 'The panel recommended that every university adopts a transparent AI disclosure rule' (hoặc 'adopt') — dùng nguyên mẫu 'adopt' sau 'recommend that + S' là cấu trúc chuẩn trang trọng trong tiếng Anh.",
                        True,
                        "Đúng — thức giả định trang trọng (mandative subjunctive): 'recommend/insist that + S + (should) + V(bare)' rất phổ biến trong văn bản chính sách B2–C1.",
                        15,
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[B2 Chương 2] Chọn câu ĐÚNG ngữ pháp hoàn toàn kết hợp Bị động nâng cao và Reporting Verb:",
                [
                    "While new privacy laws are being drafted, lawmakers have urged platforms to have their algorithms audited independently.",
                    "While new privacy laws are drafting, lawmakers have urged platforms having their algorithms audit.",
                    "Critics accused the council for ignoring affordable housings and insisted to build libraries.",
                    "The school had installed broadband by contractors without informed content.",
                ],
                "While new privacy laws are being drafted, lawmakers have urged platforms to have their algorithms audited independently.",
                "'are being drafted' (Continuous Passive) + 'urged platforms to have their algorithms audited' (Reporting Verb + Causative) hoàn hảo tuyệt đối.",
                "grammar_practice",
                15,
            ),
            _mcq(
                "[B2 Chương 2] Chọn cặp từ hoàn chỉnh: 'Upgrading rural libraries helps ____ the digital divide and boost upward ____.'",
                ["bridge / social mobility", "breach / automation", "allocate / oversight", "penalize / consent"],
                "bridge / social mobility",
                "'bridge the digital divide' và 'boost upward social mobility' là collocations cốt lõi của Chương 2.",
                "vocabulary_practice",
                15,
            ),
            _fill(
                "[B2 Chương 2] Điền 1 giới từ đúng: 'Data ethicists warned ____ feeding confidential student files into public chatbots.'",
                ["against"],
                "'warn against + V-ing' = cảnh báo tránh làm việc gì.",
                "7 chữ cái",
                15,
            ),
            _order(
                "[B2 Chương 2] Sắp xếp thành câu Causative hoàn chỉnh bậc B2:",
                ["The", "city", "is", "having", "unused", "warehouses", "converted", "into", "apartments."],
                "Present Continuous Causative: 'S + is having + Object + V3'.",
                15,
            ),
        ],
    },
]
