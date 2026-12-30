"""English B2 Master Curriculum — Part 3 (Module 5, Units 9–10, 10 full lessons + Final Assessment).

CEFR B2 Upper-Intermediate — Module 5:
- Module 5: Critical Thinking, Argumentation & Academic Mastery
  - Unit 9: Critical Thinking, Concession & Balanced Argumentation
    (preserves legacy slug `en-b2-concession-writing`)
  - Unit 10: Academic & Formal Communication — CEFR B2 Capstone
    (preserves legacy slug `en-b2-l04-counterargument-essay-writing`)
- `EN_B2_FINAL_ASSESSMENT`: 12 varied capstone questions covering all 10 B2 Units & 4 skills.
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

EN_B2_MODULE_5: list[dict] = [
    # =========================================================================
    # MODULE 5: CRITICAL THINKING, ARGUMENTATION & ACADEMIC MASTERY (UNITS 9–10)
    # =========================================================================
    {
        "title": "Chương 5: Tư duy Phản biện, Lập luận Nhượng bộ & Tổng kết Học thuật B2",
        "description": "Hoàn thiện đỉnh cao CEFR B2: nhận diện ngụy biện và thiên kiến, lập luận đa chiều bằng cấu trúc nhượng bộ tinh tế (Although / Despite / Albeit / Much as / Nonetheless), danh từ hóa học thuật (Nominalization), mệnh đề phân từ (Participle Clauses), diễn đạt thận trọng (Hedging) và viết bài luận phản biện hoàn chỉnh.",
        "objectives": [
            "Sử dụng chính xác cấu trúc nhượng bộ và tương phản nâng cao: Although / Even though / Whereas vs. Despite / In spite of (+ N/V-ing/the fact that) vs. Albeit / Much as / Nonetheless.",
            "Áp dụng danh từ hóa (nominalization), mệnh đề phân từ (participle clauses) và ngôn ngữ thận trọng (hedging) để nâng chuẩn văn phong học thuật và báo cáo chính sách B2.",
            "Viết bài luận phản biện có luận điểm đối lập – bác bỏ (counterargument & rebuttal) 220–260 từ và hoàn thành kỳ kiểm tra Tổng kết CEFR B2.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 9: CRITICAL THINKING, CONCESSION & BALANCED ARGUMENTATION
            # -----------------------------------------------------------------
            {
                "title": "Unit 9: Critical Thinking, Concession & Balanced Argumentation",
                "description": "Từ vựng tư duy phản biện – dẫn chứng và hệ thống liên từ/giới từ nhượng bộ bậc B2 để lập luận cân bằng, thuyết phục.",
                "lessons": [
                    {
                        "slug": "en-b2-u9-l1-critical-thinking-vocab",
                        "title": "Bài 9.1: Tư duy Phản biện, Dẫn chứng & Thiên kiến Lập luận",
                        "skill_focus": "vocabulary",
                        "objective": "Vận dụng chính xác từ vựng tư duy phản biện bậc B2 (fallacy, nuance, substantiate, premise, counterargument, bias) để đánh giá lập luận khách quan.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt và sử dụng chính xác 6 từ lõi phản biện: fallacy, nuance, substantiate, premise, counterargument, bias.",
                                "Ghép cụm học thuật tự nhiên (logical fallacy, substantiate a claim, flawed premise, confirmation bias) trong tranh luận và bài luận B2.",
                            ],
                            "introduction": "Ở trình độ B2, một lập luận thuyết phục không phải là lập luận 'nói to nhất', mà là lập luận có dẫn chứng xác thực (substantiated claims), nhìn nhận được sắc thái tinh tế (nuance) và chủ động xử lý ý kiến trái chiều (counterarguments) mà không rơi vào ngụy biện (fallacies).",
                            "vocabulary": [
                                {
                                    "word": "substantiate",
                                    "reading": "/səbˈstæn.ʃi.eɪt/",
                                    "pos": "verb",
                                    "meaning": "chứng minh, củng cố (một nhận định) bằng bằng chứng cụ thể",
                                    "example": "Journalists must substantiate every major allegation with at least two independent sources.",
                                    "example_vi": "Nhà báo phải chứng minh mọi cáo buộc lớn bằng ít nhất hai nguồn độc lập.",
                                    "collocations": ["substantiate a claim", "unsubstantiated rumor", "substantiated by data"],
                                    "context": "Nâng cấp trang trọng của 'prove with evidence'; dạng phủ định rất hay gặp là tính từ 'unsubstantiated' (vô căn cứ).",
                                    "common_mistake": "Viết sai 'substantiate about a claim' — động từ này là ngoại động từ trực tiếp: 'substantiate a claim' (không có 'about').",
                                },
                                {
                                    "word": "fallacy",
                                    "reading": "/ˈfæl.ə.si/",
                                    "pos": "noun",
                                    "meaning": "ngụy biện, lập luận sai lầm về mặt logic",
                                    "example": "Assuming that correlation automatically implies causation is a classic logical fallacy.",
                                    "example_vi": "Cho rằng sự tương quan mặc nhiên đồng nghĩa với quan hệ nhân quả là một lỗi ngụy biện logic kinh điển.",
                                    "collocations": ["logical fallacy", "fall into the fallacy of", "common fallacy"],
                                    "context": "Khác với 'lie' (lời nói dối cố ý): 'fallacy' nhấn mạnh lỗi suy luận sai cấu trúc logic.",
                                    "common_mistake": "Nhầm 'fallacy' (lỗi suy luận logic) với 'fantasy' (tưởng tượng/ảo mộng).",
                                    "confusable_with": "fantasy (/ˈfæn.tə.si/ — sự tưởng tượng)",
                                },
                                {
                                    "word": "premise",
                                    "reading": "/ˈprem.ɪs/",
                                    "pos": "noun",
                                    "meaning": "tiền đề, giả định nền tảng làm cơ sở cho lập luận",
                                    "example": "The entire policy rests on the questionable premise that longer hours always boost output.",
                                    "example_vi": "Toàn bộ chính sách dựa trên tiền đề đáng ngờ rằng làm việc nhiều giờ hơn luôn tăng năng suất.",
                                    "collocations": ["flawed premise", "rest on the premise that", "basic premise"],
                                    "context": "Số nhiều 'premises' khi chỉ cơ sở vật chất/khuôn viên công ty ('on the company premises') mang nghĩa hoàn toàn khác!",
                                    "common_mistake": "Nhầm 'premise' (tiền đề lập luận, đếm được) với 'premises' (khuôn viên/mặt bằng tòa nhà, luôn số nhiều).",
                                    "confusable_with": "premises (khuôn viên, mặt bằng)",
                                },
                                {
                                    "word": "nuance",
                                    "reading": "/ˈnuː.ɑːns/",
                                    "pos": "noun",
                                    "meaning": "sắc thái tinh tế, sự khác biệt nhỏ nhưng quan trọng trong ý nghĩa hoặc quan điểm",
                                    "example": "Oversimplified headlines often strip away the essential nuance of economic debates.",
                                    "example_vi": "Những tiêu đề đơn giản hóa quá mức thường xóa sạch sắc thái thiết yếu của các cuộc tranh luận kinh tế.",
                                    "collocations": ["subtle nuance", "nuanced argument", "capture the nuance"],
                                    "context": "Tính từ 'nuanced' (/ˈnuː.ɑːnst/) rất hữu ích để khen bài viết/góc nhìn có chiều sâu ('a nuanced perspective').",
                                    "common_mistake": "Dùng danh từ 'a nuance view' -> ✓ 'a nuanced view' (cần tính từ 'nuanced').",
                                },
                                {
                                    "word": "counterargument",
                                    "reading": "/ˈkaʊn.tɚˌɑːrɡ.jə.mənt/",
                                    "pos": "noun",
                                    "meaning": "luận điểm phản bác / ý kiến đối lập",
                                    "example": "Addressing the strongest counterargument directly makes your essay far more persuasive.",
                                    "example_vi": "Xử lý trực tiếp luận điểm đối lập mạnh nhất khiến bài luận của bạn thuyết phục hơn nhiều.",
                                    "collocations": ["address a counterargument", "refute a counterargument", "compelling counterargument"],
                                    "context": "Bắt buộc xuất hiện trong tiêu chí chấm bài viết lập luận B2 (Cambridge B2 First / IELTS Task 2).",
                                    "common_mistake": "Tránh né counterargument vì sợ làm yếu bài; thực tế thừa nhận rồi phản biện (concede & refute) mới đạt điểm B2 cao.",
                                },
                                {
                                    "word": "bias",
                                    "reading": "/ˈbaɪ.əs/",
                                    "pos": "noun / verb",
                                    "meaning": "thiên kiến, sự thiên vị (làm sai lệch phán đoán khách quan)",
                                    "example": "Confirmation bias leads readers to trust articles that reinforce what they already believe.",
                                    "example_vi": "Thiên kiến xác nhận khiến độc giả tin vào các bài viết củng cố điều họ vốn đã tin sẵn.",
                                    "collocations": ["confirmation bias", "unconscious bias", "free from bias", "biased against/toward"],
                                    "context": "Tính từ là 'biased' (có thiên kiến) — nhớ có đuôi '-ed': 'a biased report', không nói 'a bias report'.",
                                    "common_mistake": "Thiếu đuôi '-ed' ở tính từ: 'This article is very bias' -> ✓ 'This article is very biased'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân tích sắc thái lập luận phản biện B2",
                                "steps": [
                                    "Phân tích câu: 'Although the speaker's conclusion sounds appealing, her argument rests on a flawed premise that cannot be substantiated by current census data.' — xác định 2 từ lõi B2 và vai trò logic của chúng.",
                                    "Sửa lỗi từ loại trong hai câu: (1) 'The survey methodology was clearly bias.' -> 'biased'. (2) 'We need a more nuance approach to regulation.' -> 'nuanced'.",
                                ],
                                "worked_example": "The report's flawed premise cannot be substantiated, revealing clear confirmation bias.",
                            },
                            "independent_practice": {
                                "title": "Viết bình luận đánh giá lập luận xã hội",
                                "task": "Viết 3 câu bình luận về một tranh luận xã hội (ví dụ: mạng xã hội và giới trẻ), bắt buộc dùng 'confirmation bias', 'substantiate a claim' và 'nuanced perspective'.",
                                "self_check": [
                                    "Dùng đúng tính từ có '-ed' ('biased', 'nuanced') khi đứng trước danh từ hoặc sau 'be'.",
                                    "Không dùng giới từ 'about' sau ngoại động từ 'substantiate'.",
                                ],
                            },
                            "summary": [
                                "6 từ lõi phản biện (substantiate, fallacy, premise, nuance, counterargument, bias) giúp phân tích chất lượng lập luận một cách khách quan.",
                                "Phân biệt chuẩn các cặp dễ nhầm: premise (tiền đề) vs. premises (khuôn viên); fallacy (ngụy biện) vs. fantasy; biased/nuanced (tính từ -ed).",
                            ],
                            "knowledge_connection": {
                                "previous": "Tiếp nối chủ đề tranh luận môi trường – đô thị ở Chương 4 với chiều sâu đánh giá dẫn chứng.",
                                "next": "Mở đường trực tiếp cho Bài 9.2: Cấu trúc nhượng bộ Although / Despite / Albeit / Much as / Nonetheless.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U9.1] Chọn động từ học thuật phù hợp nhất: 'Before publishing the report, the editors asked the author to ___ every statistical claim with primary sources.'",
                                ["substantiate", "speculate", "fabricate", "exaggerate"],
                                "substantiate",
                                "'substantiate a claim' = củng cố/chứng minh một nhận định bằng nguồn bằng chứng đáng tin cậy.",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[B2 U9.1] Điền dạng tính từ đúng của 'bias': 'Critics argued that the selection committee was unfairly ___ toward internal candidates.'",
                                ["biased"],
                                "Tính từ mô tả sự thiên vị phải có đuôi '-ed': 'biased toward/against'.",
                                hint="Tính từ đuôi -ed của 'bias'",
                            ),
                            _match(
                                "[B2 U9.1] Nối thuật ngữ tư duy phản biện với định nghĩa chính xác:",
                                {
                                    "fallacy": "lỗi suy luận sai về mặt logic",
                                    "premise": "tiền đề nền tảng của một lập luận",
                                    "nuance": "sắc thái tinh tế, khác biệt nhỏ nhưng quan trọng",
                                    "counterargument": "luận điểm đối lập cần xem xét hoặc bác bỏ",
                                },
                                "Nắm chuẩn định nghĩa 4 khái niệm cốt lõi giúp phân tích bài đọc và viết luận B2 sắc bén.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u9-l2-concession-contrast-clauses",
                        "title": "Bài 9.2: Cấu trúc Nhượng bộ & Tương phản B2 (Although / Despite / Albeit / Much as / Nonetheless)",
                        "skill_focus": "grammar",
                        "objective": "Phân biệt chuẩn xác ngữ pháp của liên từ nhượng bộ (+ mệnh đề), giới từ nhượng bộ (+ danh từ/V-ing/the fact that), 'albeit' và trạng từ chuyển tiếp 'nonetheless/nevertheless'.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt dứt điểm cấu trúc sau Although / Even though / Whereas (+ S + V) với Despite / In spite of (+ Noun / V-ing / the fact that + S + V).",
                                "Mở rộng sang các công cụ nhượng bộ chuẩn B2: 'Albeit + Adj/Adv/Prep phrase', 'Much as + S + V', và trạng từ nối câu 'Nonetheless / Nevertheless'.",
                                "Tránh triệt để lỗi kép 'Although ... but ...' và lỗi dùng 'Despite + S + V' không có 'the fact that'.",
                            ],
                            "introduction": "Nhượng bộ (Concession) là 'vũ khí' tạo sự cân bằng trong văn viết và thuyết trình B2: bạn thừa nhận một sự thật ở vế A nhưng vẫn khẳng định kết quả hoặc lập trường chính ở vế B. Chọn sai loại từ (liên từ vs. giới từ vs. trạng từ nối) là lỗi ngữ pháp phổ biến nhất khiến người học mất điểm B2.",
                            "grammar": [
                                {
                                    "title": "1. Liên từ (+ Mệnh đề S+V) vs. Giới từ (+ Cụm danh từ / V-ing)",
                                    "formula": "Although / Even though / Though / Whereas + S + V  |  Despite / In spite of + Noun / V-ing / the fact that + S + V",
                                    "usage": "Dùng 'Although / Even though' (mạnh hơn) khi theo sau có đầy đủ Chủ ngữ + Động từ. Dùng 'Despite / In spite of' khi theo sau là danh từ, V-ing (cùng chủ ngữ) hoặc thêm 'the fact that' trước một mệnh đề.",
                                    "examples": [
                                        "Even though initial infrastructure costs are substantial, the long-term savings justify the investment.",
                                        "Despite facing stiff opposition from local retailers, the pedestrian zone boosted foot traffic by 30%.",
                                        "In spite of the fact that remote teams span four time zones, project delivery remains punctual.",
                                    ],
                                    "common_mistakes": [
                                        "Sai: 'Although it was expensive, but we bought it.' -> ✓ Bỏ 'but': 'Although it was expensive, we bought it.'",
                                        "Sai: 'Despite of the rain' / 'Despite it rained' -> ✓ 'Despite the rain' / 'In spite of the rain' / 'Despite the fact that it rained'.",
                                    ],
                                },
                                {
                                    "title": "2. Nhượng bộ tinh tế bậc B2: Albeit, Much as, & Nonetheless / Nevertheless",
                                    "formula": "Albeit + Adj / Adv / Prepositional phrase (KHÔNG đi với mệnh đề có động từ chia thì) | Much as + S + V, S + V | Clause 1; nonetheless / nevertheless, Clause 2.",
                                    "usage": "'Albeit' (= although it be) chèn điều kiện giới hạn gọn gàng trong cụm bổ nghĩa. 'Much as' nhấn mạnh sự công nhận sâu sắc (thường đi với động từ cảm xúc/đánh giá như admire, respect, appreciate). 'Nonetheless / Nevertheless' là trạng từ nối hai mệnh đề độc lập (có dấu chấm hoặc chấm phẩy).",
                                    "examples": [
                                        "The startup achieved steady, albeit modest, growth throughout its first fiscal year.",
                                        "Much as I admire the ambition of this reform, its timeline strikes me as unrealistic.",
                                        "The proposed subsidy could strain municipal budgets; nonetheless, the social benefits outweigh the cost.",
                                    ],
                                    "common_mistakes": [
                                        "Sai: 'He succeeded, albeit he had little support.' -> ✓ 'He succeeded, albeit with little support.' (sau albeit không dùng mệnh đề S+V đầy đủ).",
                                        "Sai: 'The data is limited, nonetheless we can act.' (lỗi comma splice) -> ✓ Dùng chấm phẩy hoặc tách câu: '...limited; nonetheless, we can act.'",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Chuyển đổi 3 tầng cấu trúc nhượng bộ",
                                "steps": [
                                    "Viết lại cùng một ý bằng 3 cấu trúc: (a) 'Although the sample size was small, the findings were significant.' -> (b) 'Despite the small sample size, ...' -> (c) 'The sample size was small; nevertheless, ...'",
                                    "Kiểm tra cấu trúc 'albeit': chọn giữa 'The intervention was effective, albeit costly.' và 'albeit it was costly' -> chọn 'costly' (không dùng mệnh đề S+V).",
                                ],
                                "worked_example": "Despite facing tight margins, the cooperative expanded steadily, albeit gradually.",
                            },
                            "independent_practice": {
                                "title": "Viết 4 câu nhượng bộ đa công cụ",
                                "task": "Viết 4 câu về chủ đề AI trong giáo dục, mỗi câu dùng đúng một công cụ khác nhau: (1) Even though, (2) Despite + V-ing, (3) Albeit + Adj, (4) ...; nonetheless, ...",
                                "self_check": [
                                    "Không viết câu kép sai ngữ pháp 'Although ... but ...'.",
                                    "Đặt dấu chấm hoặc chấm phẩy trước 'nonetheless / nevertheless' khi nối 2 mệnh đề độc lập.",
                                ],
                            },
                            "summary": [
                                "Liên từ mệnh đề: Although / Even though / Whereas / Much as + S + V.",
                                "Giới từ nhượng bộ: Despite / In spite of + Noun / V-ing / the fact that + S + V.",
                                "Nhượng bộ rút gọn & trạng từ nối: Albeit + Adj/Adv/Prep; Clause 1; nonetheless / nevertheless, Clause 2.",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp trực tiếp từ liên từ cơ bản A2–B1 (although/however) và kết hợp từ vựng phản biện Bài 9.1.",
                                "next": "Ứng dụng ngay để giải mã cấu trúc lập luận trong bài xã luận báo chí ở Bài 9.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U9.2] Chọn phương án đúng ngữ pháp nhất: '___ the tight deadline, the design team delivered a thorough prototype.'",
                                ["Despite", "Although", "Even though", "Whereas"],
                                "Despite",
                                "'the tight deadline' là cụm danh từ nên cần giới từ 'Despite' (không dùng liên từ mệnh đề như Although/Even though/Whereas).",
                                "grammar_practice",
                            ),
                            _fill(
                                "[B2 U9.2] Điền MỘT từ nhượng bộ bậc B2 phù hợp trước tính từ 'gradual': 'The transition to cleaner public transit has been steady, ___ gradual.'",
                                ["albeit"],
                                "'albeit + adjective' (= mặc dù có phần...) là cấu trúc nhượng bộ gọn gàng bậc B2 không cần động từ chia thì.",
                                hint="Từ đồng nghĩa gọn gàng của 'although it is' đứng trước tính từ",
                            ),
                            _order(
                                "[B2 U9.2] Sắp xếp các cụm thành câu nhượng bộ chuẩn với 'Much as':",
                                ["Much as", "I respect", "her analysis,", "I cannot", "endorse", "the proposal."],
                                "'Much as + S + V, S + V' dùng để thừa nhận lịch sự trước khi nêu quan điểm phản biện.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u9-l3-critical-reading-editorial",
                        "title": "Bài 9.3: Đọc hiểu Xã luận Phản biện — Beyond the Headlines",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài xã luận B2 (~225 từ), nhận diện luận điểm chính, thái độ của tác giả và phân biệt bằng chứng hệ thống với bằng chứng giai thoại (anecdotal evidence).",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt dẫn chứng hệ thống (empirical/longitudinal data) với bằng chứng giai thoại (anecdotal evidence) và thiên kiến sống sót (survivorship bias).",
                                "Đọc hiểu giọng điệu phê bình khách quan và các liên từ nhượng bộ trong bài xã luận báo chí chuẩn CEFR B2.",
                            ],
                            "introduction": "Bài đọc xã luận bậc B2 thường không dừng ở việc tường thuật sự kiện, mà chất vấn cách công chúng và truyền thông diễn giải số liệu. Hãy chú ý cách tác giả thừa nhận giá trị cảm xúc của câu chuyện cá nhân trước khi chỉ ra giới hạn của chúng trong hoạch định chính sách.",
                            "reading": {
                                "title": "Beyond the Headlines: Why Anecdotal Evidence Misleads Policy Debates",
                                "passage": (
                                    "Whenever a controversial public policy is proposed—whether a four-day workweek or a congestion charge—social media feeds rapidly fill with vivid personal stories. "
                                    "One small-business owner warns that the measure will force layoffs; another celebrates higher morale and lower turnover. "
                                    "Much as these accounts capture genuine human experiences, relying on anecdotal evidence alone is a hazardous way to evaluate large-scale reforms.\n\n"
                                    "The core problem lies in two cognitive traps: availability bias and survivorship bias. "
                                    "Dramatic outcomes, albeit statistically rare, attract far more attention than routine results, leading observers to overestimate their frequency. "
                                    "Similarly, profiling three entrepreneurs who succeeded after dropping out of university obscures the thousands who struggled without a degree. "
                                    "Despite the fact that personal narratives make complex issues relatable, they cannot reveal whether an effect is typical or merely an outlier.\n\n"
                                    "Sound policymaking therefore demands a dual lens. Quantitative studies—such as controlled pilot programs and longitudinal surveys—establish overall trends and filter out cherry-picked exceptions. "
                                    "Qualitative interviews, meanwhile, explain why certain groups respond differently on the ground. "
                                    "Neither method is flawless on its own; nonetheless, combining rigorous data with representative human stories allows societies to debate solutions with both empathy and intellectual honesty."
                                ),
                                "translation": (
                                    "Mỗi khi một chính sách công gây tranh cãi được đề xuất—dù là tuần làm việc bốn ngày hay phí chống ùn tắc—mạng xã hội lập tức tràn ngập những câu chuyện cá nhân sống động. "
                                    "Một chủ doanh nghiệp nhỏ cảnh báo biện pháp này sẽ buộc họ phải sa thải nhân viên; một người khác lại ca ngợi tinh thần làm việc cao hơn và tỷ lệ nghỉ việc thấp hơn. "
                                    "Dù những câu chuyện này phản ánh trải nghiệm con người rất thật, việc chỉ dựa vào bằng chứng giai thoại là cách đầy rủi ro để đánh giá các cải cách quy mô lớn.\n\n"
                                    "Vấn đề cốt lõi nằm ở hai cái bẫy nhận thức: thiên kiến sẵn có và thiên kiến sống sót. "
                                    "Những kết quả kịch tính, dù hiếm về mặt thống kê, lại thu hút nhiều sự chú ý hơn hẳn các kết quả bình thường, khiến người quan sát đánh giá quá cao tần suất của chúng. "
                                    "Tương tự, việc khắc họa ba doanh nhân thành công sau khi bỏ đại học đã che khuất hàng nghìn người gặp khó khăn vì thiếu bằng cấp. "
                                    "Mặc dù câu chuyện cá nhân giúp các vấn đề phức tạp trở nên gần gũi, chúng không thể cho thấy một tác động là phổ biến hay chỉ là ngoại lệ.\n\n"
                                    "Vì thế, hoạch định chính sách đúng đắn đòi hỏi góc nhìn kép. Các nghiên cứu định lượng—như chương trình thí điểm có đối chứng và khảo sát theo chiều dọc—xác lập xu hướng tổng thể và loại bỏ các ngoại lệ được chọn lọc thiên vị. "
                                    "Trong khi đó, phỏng vấn định tính giải thích vì sao một số nhóm phản ứng khác nhau ngoài thực tế. "
                                    "Không phương pháp nào hoàn hảo nếu đứng một mình; tuy nhiên, kết hợp dữ liệu chặt chẽ với những câu chuyện đại diện cho phép xã hội tranh luận giải pháp bằng cả sự thấu cảm lẫn tính trung thực trí tuệ."
                                ),
                                "strategy_tips": [
                                    "Để ý cấu trúc nhượng bộ mà tác giả dùng để giữ giọng văn cân bằng: 'Much as these accounts capture...', 'albeit statistically rare', 'Despite the fact that...', '; nonetheless, ...'.",
                                    "Không chọn đáp án cực đoan như 'personal stories have zero value' — tác giả khẳng định rõ cần kết hợp cả định lượng và định tính ('dual lens').",
                                ],
                                "key_vocabulary": [
                                    {"word": "anecdotal evidence", "meaning": "bằng chứng giai thoại, cá biệt rời rạc"},
                                    {"word": "survivorship bias", "meaning": "thiên kiến sống sót (chỉ nhìn trường hợp thành công)"},
                                    {"word": "outlier", "meaning": "giá trị / trường hợp ngoại lệ"},
                                    {"word": "cherry-picked exceptions", "meaning": "các ngoại lệ được chọn lọc thiên vị"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Đọc sâu thái độ & cấu trúc dẫn chứng tác giả",
                                "steps": [
                                    "Xác định câu chủ đề (thesis) của đoạn 3: vì sao tác giả đề xuất 'a dual lens' thay vì loại bỏ hoàn toàn câu chuyện cá nhân?",
                                    "Giải thích ví dụ 'three entrepreneurs who dropped out of university' minh họa cho khái niệm nào trong đoạn 2.",
                                ],
                                "worked_example": "The author rejects extreme positions: quantitative data reveals trends, while qualitative interviews clarify human context.",
                            },
                            "independent_practice": {
                                "title": "Tóm tắt bài xã luận cân bằng 3 câu",
                                "task": "Tóm tắt bài xã luận 'Beyond the Headlines' bằng tiếng Anh trong đúng 3 câu (55–65 từ), giữ nguyên tinh thần kết hợp dữ liệu định lượng và định tính của tác giả.",
                                "self_check": [
                                    "Dùng ít nhất 1 cấu trúc nhượng bộ ('Although / Despite / Nonetheless').",
                                    "Không diễn giải cực đoan sai lập trường cân bằng của bài đọc.",
                                ],
                            },
                            "summary": [
                                "Đọc hiểu xã luận B2 đòi hỏi nhận diện sắc thái thái độ tác giả qua các tín hiệu nhượng bộ (Much as, albeit, nonetheless).",
                                "Phân biệt rõ bằng chứng giai thoại (anecdotal) với bằng chứng định lượng hệ thống và vai trò bổ trợ của phỏng vấn định tính.",
                            ],
                            "knowledge_connection": {
                                "previous": "Áp dụng trực tiếp từ vựng phản biện (Bài 9.1) và cấu trúc nhượng bộ (Bài 9.2) vào bài báo chí dài.",
                                "next": "Chuyển sang kỹ năng nghe nhận diện tín hiệu nhượng bộ trong tọa đàm trực tiếp ở Bài 9.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U9.3] Theo bài đọc, vì sao chỉ dựa vào 'anecdotal evidence' lại dễ gây sai lệch khi đánh giá chính sách lớn?",
                                [
                                    "Vì các câu chuyện kịch tính dễ thu hút chú ý hơn nhưng không chứng minh được kết quả đó là phổ biến hay chỉ là ngoại lệ.",
                                    "Vì người chia sẻ câu chuyện cá nhân trên mạng xã hội luôn cố tình bịa đặt số liệu.",
                                    "Vì các doanh nghiệp gia đình quy mô nhỏ hiếm khi chịu tác động trực tiếp từ bất kỳ thay đổi chính sách công nào.",
                                    "Vì các khảo sát định lượng quy mô lớn đã hoàn toàn đầy đủ mà không cần bất kỳ bối cảnh đời sống con người nào.",
                                ],
                                "Vì các câu chuyện kịch tính dễ thu hút chú ý hơn nhưng không chứng minh được kết quả đó là phổ biến hay chỉ là ngoại lệ.",
                                "Đoạn 2 giải thích rõ availability bias và việc câu chuyện cá nhân 'cannot reveal whether an effect is typical or merely an outlier'.",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[B2 U9.3] Tác giả đề xuất cách tiếp cận nào trong đoạn cuối để xây dựng chính sách hiệu quả?",
                                [
                                    "Kết hợp nghiên cứu định lượng có kiểm soát với phỏng vấn định tính có tính đại diện.",
                                    "Chỉ sử dụng khảo sát định lượng và cấm hoàn toàn câu chuyện cá nhân.",
                                    "Ưu tiên các bài đăng mạng xã hội có lượng tương tác cao nhất.",
                                    "Hoãn mọi cải cách cho đến khi tìm được phương pháp nghiên cứu không có sai số.",
                                ],
                                "Kết hợp nghiên cứu định lượng có kiểm soát với phỏng vấn định tính có tính đại diện.",
                                "Đoạn 3 nêu rõ 'a dual lens': kết hợp dữ liệu định lượng chặt chẽ và phỏng vấn định tính đại diện.",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[B2 U9.3] Đúng hay Sai: Theo bài đọc, các cuộc phỏng vấn định tính giúp giải thích nguyên nhân vì sao một số nhóm đối tượng phản ứng khác nhau ngoài thực tế.",
                                True,
                                "Đúng — câu 'Qualitative interviews, meanwhile, explain why certain groups respond differently on the ground' khẳng định trực tiếp điều này.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u9-l4-debate-concession-listening",
                        "title": "Bài 9.4: Luyện nghe Hội thảo Phản biện — Automation & Retraining Policy",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu cuộc trao đổi phản biện học thuật B2 về tự động hóa và đào tạo lại lao động, nhận diện tín hiệu nhượng bộ (Granted..., Valid as that point may be...) và điểm đồng thuận cuối cùng.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Nhận diện các cụm tín hiệu nhượng bộ khi nghe thảo luận tốc độ tự nhiên: 'Granted, ...', 'Valid as that point may be, ...', 'Fair enough, yet ...'.",
                                "Phân biệt quan điểm của từng diễn giả (Dr. Patel vs. Prof. Lind) và xác định giải pháp dung hòa mà cả hai cùng đồng ý.",
                            ],
                            "introduction": "Trong các buổi hội thảo và tranh luận học thuật bậc B2, diễn giả hiếm khi bác bỏ thẳng thừng bằng 'You are wrong'. Thay vào đó, họ thừa nhận một phần lý lẽ của đối phương ('Granted, ...') rồi ngay lập tức đảo chiều trọng tâm bằng 'yet / nevertheless / still'. Hãy tập bắt chính xác điểm chuyển ý này.",
                            "listening": _b2_listening(
                                scenario="Buổi tọa đàm đại học về tác động của tự động hóa AI đối với thị trường lao động và vai trò của quỹ đào tạo lại kỹ năng (retraining).",
                                transcript=(
                                    "Moderator: Welcome back to our policy forum. Dr. Patel, you argue that governments should fund mid-career retraining rather than imposing an automation tax. Why?\n"
                                    "Dr. Patel: Thanks, Claire. Granted, taxing automated systems might generate short-term revenue for social safety nets. Nevertheless, penalizing productivity gains could discourage local firms from modernizing, which eventually costs even more jobs when they lose global competitiveness. Publicly funded micro-credentials, by contrast, help workers move into emerging roles quickly.\n"
                                    "Prof. Lind: Valid as that competitiveness point may be, Dr. Patel, training vouchers alone rarely reach workers in rural regions who cannot afford to take unpaid leave while studying. Despite generous subsidies in several pilot cities, enrollment among displaced manufacturing workers stayed below twenty-five percent.\n"
                                    "Dr. Patel: Fair enough—and I'd concede that unpaid study time is a genuine bottleneck. That is precisely why I favor pairing tuition subsidies with modest income stipends co-funded by employers who automate routine tasks.\n"
                                    "Prof. Lind: Now that is a middle ground I can endorse. If companies share the transition cost while keeping incentives to innovate, both productivity and worker security can advance together."
                                ),
                                transcript_vi=(
                                    "Điều phối viên: Chào mừng trở lại diễn đàn chính sách. Tiến sĩ Patel, ông cho rằng chính phủ nên tài trợ đào tạo lại giữa sự nghiệp thay vì áp thuế tự động hóa. Vì sao vậy?\n"
                                    "Tiến sĩ Patel: Cảm ơn Claire. Công nhận rằng đánh thuế hệ thống tự động có thể tạo nguồn thu ngắn hạn cho lưới an sinh xã hội. Tuy nhiên, việc phạt các bước tiến năng suất có thể khiến doanh nghiệp nội địa ngại hiện đại hóa, và rốt cuộc còn làm mất nhiều việc làm hơn khi họ giảm sức cạnh tranh toàn cầu. Ngược lại, các chứng chỉ ngắn hạn do nhà nước tài trợ giúp người lao động chuyển sang vị trí mới nhanh chóng.\n"
                                    "Giáo sư Lind: Dù luận điểm về sức cạnh tranh đó rất có cơ sở, thưa Tiến sĩ Patel, riêng phiếu hỗ trợ học phí hiếm khi chạm tới lao động ở vùng nông thôn—những người không đủ khả năng nghỉ không lương để đi học. Dù mức trợ cấp rất hào phóng ở nhiều thành phố thí điểm, tỷ lệ ghi danh ở công nhân sản xuất mất việc vẫn dưới 25%.\n"
                                    "Tiến sĩ Patel: Hoàn toàn hợp lý—và tôi thừa nhận thời gian học không lương là một nút thắt có thật. Chính vì thế tôi ủng hộ việc kết hợp trợ cấp học phí với khoản hỗ trợ thu nhập vừa phải, do các doanh nghiệp tự động hóa công việc lặp lại cùng đồng tài trợ.\n"
                                    "Giáo sư Lind: Đó mới là điểm dung hòa tôi có thể tán thành. Nếu doanh nghiệp chia sẻ chi phí chuyển dịch trong khi vẫn giữ động lực đổi mới, cả năng suất lẫn an sinh của người lao động đều có thể cùng tiến bước."
                                ),
                                key_expressions=[
                                    "Granted, ... Nevertheless, ... (Công nhận rằng..., tuy nhiên...)",
                                    "Valid as that point may be, ... (Dù luận điểm đó có cơ sở đến đâu...)",
                                    "Fair enough—and I'd concede that... (Hợp lý thôi—và tôi thừa nhận rằng...)",
                                    "a middle ground I can endorse (điểm dung hòa tôi có thể ủng hộ)",
                                ],
                                listening_strategy="Lần 1 nghe toàn bộ để nắm lập trường ban đầu của Dr. Patel và phản biện của Prof. Lind. Lần 2 chú ý câu 'Fair enough' — đây là bước ngoặt dẫn đến đề xuất dung hòa cuối cùng.",
                            ),
                            "guided_practice": {
                                "title": "Bắt tín hiệu chuyển ý & điểm dung hòa khi nghe",
                                "steps": [
                                    "Nghe lại lời Prof. Lind: con số 'below twenty-five percent' được đưa ra để chứng minh lỗ hổng nào của mô hình phiếu học phí đơn thuần?",
                                    "Ghi lại 3 cụm từ nhượng bộ lịch sự ('Granted...', 'Valid as that point may be...', 'Fair enough...') và tập nhấn nhịp tự nhiên.",
                                ],
                                "worked_example": "Turn point: 'Fair enough—and I'd concede that...' -> signals readiness for compromise (stipends co-funded by employers).",
                            },
                            "independent_practice": {
                                "title": "Thu âm lượt phản biện ngoại giao 45 giây",
                                "task": "Tự thu âm 45 giây phản hồi một đồng nghiệp về đề xuất đào tạo lại nhân sự, dùng ít nhất 2 cụm nghe được: 'Valid as that point may be, ...' và 'That is precisely why I favor ...'.",
                                "self_check": [
                                    "Thừa nhận phần hợp lý của người đối diện trước khi nêu điều kiện bổ sung.",
                                    "Giữ ngữ điệu bình tĩnh, nhấn rõ liên từ chuyển hướng ('nevertheless / yet').",
                                ],
                            },
                            "summary": [
                                "Tín hiệu nhượng bộ trong tranh luận thực tế B2: Granted..., Valid as that point may be..., Fair enough—and I'd concede that...",
                                "Khi nghe thảo luận hai chiều, luôn tách rõ lập trường mở đầu, phản biện có số liệu và điểm dung hòa cuối cùng (middle ground).",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng khả năng nhận diện cấu trúc nhượng bộ từ bài đọc (Bài 9.3) sang hội thoại nghe trực tiếp.",
                                "next": "Chuẩn bị trực tiếp cho Bài 9.5: Luyện nói phản biện và viết đoạn văn nhượng bộ cân bằng B2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U9.4] Lo ngại chính của Tiến sĩ Patel đối với việc áp thuế tự động hóa là gì?",
                                [
                                    "Nó có thể làm doanh nghiệp nội địa ngại hiện đại hóa và mất sức cạnh tranh toàn cầu về dài hạn.",
                                    "Nó hoàn toàn không thể tạo ra bất kỳ nguồn thu ngân sách ngắn hạn nào để hỗ trợ quỹ đào tạo nghề.",
                                    "Nó buộc toàn bộ công nhân sản xuất đô thị phải rời bỏ nhà máy và chuyển về khu vực nông thôn.",
                                    "Nó làm suy giảm trực tiếp chất lượng giảng dạy của các chương trình chứng chỉ kỹ năng ngắn hạn.",
                                ],
                                "Nó có thể làm doanh nghiệp nội địa ngại hiện đại hóa và mất sức cạnh tranh toàn cầu về dài hạn.",
                                "Dr. Patel nói rõ: 'penalizing productivity gains could discourage local firms from modernizing, which eventually costs even more jobs when they lose global competitiveness.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[B2 U9.4] Hai diễn giả cuối cùng đồng thuận với giải pháp dung hòa nào?",
                                [
                                    "Kết hợp trợ cấp học phí với khoản hỗ trợ thu nhập vừa phải có doanh nghiệp đồng tài trợ.",
                                    "Áp thuế tự động hóa thật cao để thay thế hoàn toàn mọi chương trình đào tạo.",
                                    "Chỉ cấp phiếu học phí và yêu cầu người lao động tự xin nghỉ không lương.",
                                    "Cấm doanh nghiệp tự động hóa các công việc lặp lại ở khu vực nông thôn.",
                                ],
                                "Kết hợp trợ cấp học phí với khoản hỗ trợ thu nhập vừa phải có doanh nghiệp đồng tài trợ.",
                                "Dr. Patel đề xuất 'pairing tuition subsidies with modest income stipends co-funded by employers', và Prof. Lind đồng tình ('a middle ground I can endorse').",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[B2 U9.4] Đúng hay Sai: Theo Giáo sư Lind, tại nhiều thành phố thí điểm, hơn một nửa số công nhân sản xuất mất việc đã đăng ký học nhờ phiếu trợ cấp học phí.",
                                False,
                                "Sai — Prof. Lind nêu tỷ lệ ghi danh ở dưới mức 25% ('stayed below twenty-five percent').",
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-concession-writing",
                        "title": "Bài 9.5: Lập luận Nhượng bộ Cân bằng — Nói Phản biện & Viết Đoạn Văn B2",
                        "skill_focus": "writing",
                        "objective": "Sử dụng thành thạo cấu trúc nhượng bộ (Although / Even though vs. Despite / In spite of / Nonetheless) trong đoạn văn lập luận cân bằng 110–140 từ và lượt phản biện nói trang trọng.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Viết được đoạn văn lập luận cân bằng (110–140 từ) vận dụng chính xác đồng thời mệnh đề nhượng bộ (Although/Even though) và cụm giới từ nhượng bộ (Despite/In spite of).",
                                "Trình bày lượt nói phản biện lịch sự theo khung 3 bước: Acknowledge (Thừa nhận) -> Pivot (Chuyển hướng) -> Substantiate (Đưa bằng chứng).",
                            ],
                            "introduction": "Bài học tổng hợp toàn bộ Unit 9 vào sản phẩm đầu ra thực tế: viết đoạn phân tích hai chiều và trả lời phản biện miệng. Khác với trình độ B1 chỉ liệt kê ưu – nhược điểm tách rời, người viết B2 dệt sự nhượng bộ ngay trong cấu trúc câu để lập luận sắc nét và mạch lạc.",
                            "grammar": [
                                {
                                    "title": "Ôn tập chuẩn xác: Although / Even though vs. Despite / In spite of",
                                    "formula": "Although / Even though + Clause (S + V)  |  Despite / In spite of + Noun / V-ing / the fact that + Clause",
                                    "usage": "Giúp tạo câu phức có chiều sâu lập luận trong bài luận và báo cáo B2 mà không bị lặp 'but' liên tục.",
                                    "examples": [
                                        "Although remote work saves commuting time, it can erode spontaneous team cohesion if poorly managed.",
                                        "Despite working across three continents, the editorial team maintained strict quality standards.",
                                        "In spite of the initial setup costs, hybrid learning widens access for working adults.",
                                    ],
                                    "common_mistakes": [
                                        "Sai: 'Despite it rained, we continued.' -> ✓ 'Despite the rain / Despite the fact that it rained, we continued.'",
                                        "Sai: 'Although flexible hours help parents, but managers worry about coordination.' -> ✓ Bỏ 'but'.",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Phản biện lịch sự về tương lai của lớp học trực tuyến",
                                "scenario": "Tranh luận nhanh trong buổi họp nhóm: một đồng nghiệp cho rằng học trực tuyến 100% sẽ sớm thay thế hoàn toàn lớp học trực tiếp. Bạn cần phản hồi cân bằng trong 60–90 giây.",
                                "sample_dialogue": [
                                    "Colleague: Online courses are cheaper and scalable, so physical classrooms will probably become obsolete within five years.",
                                    "You: Granted, online platforms offer unmatched flexibility and lower costs, especially for learners outside major cities. Even though digital tools excel at delivering lectures and instant quizzes, face-to-face seminars still foster spontaneous debate and accountability that screens struggle to replicate. Despite the rapid growth of virtual degrees, I believe a hybrid model will outperform purely online learning in the long run.",
                                ],
                                "useful_phrases": [
                                    "Granted, ... offers undeniable advantages; nonetheless, ...",
                                    "Even though ... works well for ..., it falls short when ...",
                                    "Despite the convenience of ..., we cannot overlook ...",
                                ],
                                "pronunciation_focus": "Tạo khoảng dừng ngắn (0.3 giây) sau dấu phẩy của mệnh đề nhượng bộ ('Although online learning saves time, [pause] it demands...') để người nghe cảm nhận rõ nhịp đảo ý.",
                            },
                            "writing": {
                                "prompt": "Viết một đoạn văn lập luận cân bằng (110–140 từ) phân tích ưu và nhược điểm của mô hình học trực tuyến (online learning) đối với người đi làm.",
                                "word_count_target": "110–140 từ",
                                "instructions": "Sử dụng ít nhất 1 câu với 'Although / Even though', 1 câu với 'Despite / In spite of' (+ Noun hoặc V-ing) và 1 câu có trạng từ nối 'Nonetheless / Nevertheless' hoặc 'Albeit'.",
                                "sample_answer": (
                                    "Although online learning offers remarkable flexibility for full-time professionals, it demands far greater self-discipline than traditional classrooms. "
                                    "Employees can review recorded seminars after work without commuting, making continuous upskilling realistic even during peak project seasons. "
                                    "Despite the convenience of studying from home, however, many learners report a subtle sense of isolation when peer discussion is reduced to text forums. "
                                    "In spite of completing modules on schedule, participants may miss the immediate nuance of live mentorship. "
                                    "Self-paced platforms are therefore effective, albeit incomplete on their own; nonetheless, pairing structured digital coursework with weekly live coaching sessions allows working adults to benefit from both autonomy and human accountability. This balanced blended approach steadily sustains motivation across demanding professional schedules."
                                ),
                                "rubric": [
                                    "Dùng đúng 100% ngữ pháp Although/Even though (+ Clause) và Despite/In spite of (+ Noun/V-ing), không mắc lỗi kép 'Although... but'.",
                                    "Quan điểm cân bằng hai chiều, có lập trường tổng kết rõ ràng ở câu cuối.",
                                    "Sử dụng tối thiểu 3 từ vựng học thuật B2 tự nhiên (ví dụ: flexibility, self-discipline, nuance, accountability, upskilling).",
                                ],
                            },
                            "guided_practice": {
                                "title": "Soát cấu trúc nhượng bộ trong bài mẫu",
                                "steps": [
                                    "Đọc bài mẫu (sample_answer): gạch chân các từ nối nhượng bộ ('Although', 'Despite', 'In spite of', 'albeit', 'nonetheless') và kiểm tra thành phần ngữ pháp đứng ngay sau mỗi từ.",
                                    "Luyện nói to đoạn sample_dialogue hai lần, giữ giọng khách quan khi chuyển từ thừa nhận sang phản biện.",
                                ],
                                "worked_example": "In spite of completing modules on schedule (= V-ing), participants may miss live mentorship.",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn văn nhượng bộ 110–140 từ",
                                "task": "Viết đoạn văn 110–140 từ về 'Làm việc 4 ngày/tuần' hoặc 'Học trực tuyến cho người đi làm', tự đối chiếu từng tiêu chí trong rubric.",
                                "self_check": [
                                    "Có ít nhất 1 câu Although/Even though (+ S+V) và 1 câu Despite/In spite of (+ Noun/V-ing).",
                                    "Câu kết tổng hợp được quan điểm rõ ràng thay vì bỏ lửng.",
                                ],
                            },
                            "summary": [
                                "Viết và nói lập luận cân bằng theo khung 3 bước: Acknowledge (Thừa nhận) -> Pivot (Nhượng bộ chuyển hướng) -> Substantiate (Chứng minh lập trường).",
                                "Kiểm tra kỹ lỗi ngữ pháp sau 'Despite / In spite of' (chỉ nhận Noun, V-ing hoặc 'the fact that + Clause').",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp trọn vẹn từ vựng, ngữ pháp, đọc hiểu và nghe hiểu của Unit 9 thành sản phẩm Nói – Viết thực tế.",
                                "next": "Hoàn thành Unit 9 Assessment rồi bước sang Unit 10: Văn phong Học thuật & Bài luận Counterargument Capstone.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U9.5] Chọn từ đúng hoàn thành câu lập luận: '___ the heavy traffic, she arrived at the conference on time.'",
                                ["Despite", "Although", "Even though", "Whereas"],
                                "Despite",
                                "'the heavy traffic' là cụm danh từ nên phải dùng giới từ 'Despite'.",
                                "grammar_practice",
                            ),
                            _tf(
                                "[B2 U9.5] Đúng hay Sai: Câu 'In spite of working late, he finished the proposal with zero errors.' dùng chuẩn cấu trúc nhượng bộ.",
                                True,
                                "Đúng — 'In spite of' đi với V-ing ('working late') khi cùng chủ ngữ 'he' ở mệnh đề chính.",
                            ),
                            _fill(
                                "[B2 U9.5] Điền từ nối nhượng bộ (2 từ) để giữ nguyên mệnh đề có động từ 'was': '___ ___ the budget was reduced by 15%, the research team completed every milestone.'",
                                ["Even though", "even though"],
                                "'Even though' (2 từ) theo sau là mệnh đề đầy đủ 'the budget was reduced...'.",
                                hint="Cụm liên từ nhượng bộ 2 từ mạnh hơn 'Although'",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B2 Unit 9 Assessment] Chọn từ đúng để hoàn thành câu: 'The report's central claim remains ___ because the authors cited no independent data.'",
                        ["unsubstantiated", "unprecedented", "unanimous", "unbiased"],
                        "unsubstantiated",
                        "'unsubstantiated' = chưa được chứng minh bằng dẫn chứng xác thực.",
                    ),
                    _fill(
                        "[B2 Unit 9 Assessment] Điền MỘT từ vào chỗ trống: 'In spite of the ___ that hybrid work improves retention, some executives still insist on full-time attendance.'",
                        ["fact"],
                        "Cấu trúc 'In spite of / Despite the fact that + Clause' dùng để nối giới từ nhượng bộ với mệnh đề đầy đủ.",
                        hint="Cụm cố định: the ___ that",
                    ),
                    _tf(
                        "[B2 Unit 9 Assessment] Đúng hay Sai: Câu 'The software upgrade was worthwhile, albeit it took three weekends to deploy.' đúng chuẩn ngữ pháp 'albeit'.",
                        False,
                        "Sai — sau 'albeit' KHÔNG dùng mệnh đề đầy đủ có chủ ngữ và động từ chia thì ('it took...'); phải sửa thành 'albeit time-consuming' hoặc dùng 'although it took...'.",
                    ),
                    _order(
                        "[B2 Unit 9 Assessment] Sắp xếp các cụm từ thành câu hoàn chỉnh:",
                        ["Despite", "facing", "initial skepticism,", "the pilot program", "exceeded", "every target."],
                        "'Despite + V-ing' dùng chính xác khi cùng chủ ngữ 'the pilot program'.",
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 10: ACADEMIC & FORMAL COMMUNICATION — CEFR B2 CAPSTONE
            # -----------------------------------------------------------------
            {
                "title": "Unit 10: Academic & Formal Communication — CEFR B2 Capstone",
                "description": "Tổng hợp học thuật đỉnh cao CEFR B2: từ vựng chính sách – phân tích, danh từ hóa (Nominalization), mệnh đề phân từ (Participle Clauses), ngôn ngữ thận trọng (Hedging) và bài luận Counterargument Capstone.",
                "lessons": [
                    {
                        "slug": "en-b2-u10-l1-academic-register-nominalization-vocab",
                        "title": "Bài 10.1: Từ vựng Học thuật & Chính sách Cấp cao (B2 Capstone Vocabulary)",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 6 động từ – danh từ – tính từ học thuật cấp B2 cao (synthesize, ramification, mitigate, unprecedented, corroborate, pragmatic) đúng sắc thái và collocation.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Nắm vững 6 từ học thuật giàu sức nặng biểu đạt: synthesize, ramification, mitigate, unprecedented, corroborate, pragmatic.",
                                "Phân biệt sắc thái gần nghĩa (mitigate vs. eliminate, corroborate vs. repeat, pragmatic vs. idealistic) trong báo cáo và bài luận B2.",
                            ],
                            "introduction": "Để khép lại trình độ B2 và sẵn sàng chạm ngưỡng C1, vốn từ của bạn cần độ chính xác cao về sắc thái: không nói chung chung 'make the problem smaller' mà nói 'mitigate the risk'; không nói 'big bad results' mà nói 'far-reaching ramifications'.",
                            "vocabulary": [
                                {
                                    "word": "mitigate",
                                    "reading": "/ˈmɪt.ə.ɡeɪt/",
                                    "pos": "verb",
                                    "meaning": "giảm nhẹ, làm dịu bớt (rủi ro, thiệt hại, tác động tiêu cực)",
                                    "example": "Urban tree canopies significantly mitigate extreme summer temperatures in dense districts.",
                                    "example_vi": "Tán cây đô thị làm giảm đáng kể nhiệt độ khắc nghiệt mùa hè tại các quận đông đúc.",
                                    "collocations": ["mitigate risks", "mitigate the impact of", "mitigating factors"],
                                    "context": "Chỉ giảm mức độ nghiêm trọng chứ không xóa sổ hoàn toàn ('eliminate'). Luôn đi với tân ngữ mang nghĩa tiêu cực (risk, harm, damage, impact).",
                                    "common_mistake": "Dùng 'mitigate' với điều tích cực ('mitigate benefits' -> SAI) hoặc nhầm với 'militate against'.",
                                },
                                {
                                    "word": "ramification",
                                    "reading": "/ˌræm.ə.fəˈkeɪ.ʃən/",
                                    "pos": "noun (often plural: ramifications)",
                                    "meaning": "hệ lụy sâu rộng, kết quả phức tạp kéo theo sau một quyết định",
                                    "example": "Regulators must examine the legal and ethical ramifications of biometric surveillance.",
                                    "example_vi": "Cơ quan quản lý phải xem xét các hệ lụy pháp lý và đạo đức của việc giám sát sinh trắc học.",
                                    "collocations": ["far-reaching ramifications", "serious ramifications", "economic ramifications"],
                                    "context": "Thường dùng ở số nhiều ('ramifications') và nhấn mạnh chuỗi hệ quả phức tạp, không lường hết ngay lập tức.",
                                    "common_mistake": "Nhầm với 'benefit' — 'ramifications' thường mang sắc thái phức tạp hoặc cảnh báo hệ quả khó lường.",
                                },
                                {
                                    "word": "synthesize",
                                    "reading": "/ˈsɪn.θə.saɪz/",
                                    "pos": "verb",
                                    "meaning": "tổng hợp (nhiều nguồn thông tin/góc nhìn thành một bức tranh mạch lạc mới)",
                                    "example": "A strong literature review synthesizes competing studies rather than merely listing summaries.",
                                    "example_vi": "Một bài tổng quan tài liệu tốt tổng hợp các nghiên cứu đối lập thay vì chỉ liệt kê các bản tóm tắt.",
                                    "collocations": ["synthesize findings", "synthesize data", "a clear synthesis"],
                                    "context": "Danh từ là 'synthesis' (/ˈsɪn.θə.sɪs/, số nhiều 'syntheses'). Sâu hơn 'summarize' (tóm tắt một nguồn).",
                                    "common_mistake": "Viết nhầm danh từ thành 'synthesization' -> ✓ 'synthesis'.",
                                },
                                {
                                    "word": "corroborate",
                                    "reading": "/kəˈrɑː.bə.reɪt/",
                                    "pos": "verb",
                                    "meaning": "xác nhận thêm, củng cố (một kết luận/lời khai bằng nguồn độc lập khác)",
                                    "example": "Satellite measurements corroborated the field scientists' warnings about glacier retreat.",
                                    "example_vi": "Các phép đo vệ tinh đã xác nhận thêm cảnh báo của các nhà khoa học thực địa về sự tan rút của sông băng.",
                                    "collocations": ["corroborate a theory", "corroborating evidence", "corroborate witness accounts"],
                                    "context": "Khác với 'collaborate' (hợp tác làm việc cùng ai) — hai từ này cực kỳ dễ nhầm chính tả và nghĩa!",
                                    "common_mistake": "Nhầm 'corroborate' (xác nhận/củng cố bằng chứng) với 'collaborate' (hợp tác cùng nhau).",
                                    "confusable_with": "collaborate (/kəˈlæb.ə.reɪt/ — hợp tác)",
                                },
                                {
                                    "word": "unprecedented",
                                    "reading": "/ʌnˈpres.ə.den.tɪd/",
                                    "pos": "adjective",
                                    "meaning": "chưa từng có tiền lệ trong lịch sử",
                                    "example": "Coastal cities now face unprecedented pressure to redesign drainage systems.",
                                    "example_vi": "Các thành phố ven biển hiện đối mặt với áp lực chưa từng có tiền lệ trong việc thiết kế lại hệ thống thoát nước.",
                                    "collocations": ["at an unprecedented scale", "unprecedented pace", "unprecedented demand"],
                                    "context": "Trọng âm rơi vào âm tiết thứ 2: un-PRE-ce-den-ted. Dùng tiết chế trong bài viết học thuật để tránh phóng đại.",
                                    "common_mistake": "Đọc sai trọng âm thành 'un-pre-CE-den-ted' hoặc viết thừa 'more unprecedented' (tính từ tuyệt đối hiếm dùng so sánh hơn).",
                                },
                                {
                                    "word": "pragmatic",
                                    "reading": "/præɡˈmæt.ɪk/",
                                    "pos": "adjective",
                                    "meaning": "thực tế, thực dụng theo hướng khả thi (chú trọng hiệu quả thực thi hơn lý thuyết suông)",
                                    "example": "Rather than waiting for a perfect treaty, mayors adopted a pragmatic regional transit plan.",
                                    "example_vi": "Thay vì chờ một hiệp ước hoàn hảo, các thị trưởng đã thông qua một kế hoạch giao thông vùng mang tính thực tế cao.",
                                    "collocations": ["pragmatic approach", "pragmatic compromise", "pragmatic solution"],
                                    "context": "Mang sắc thái tích cực trong tiếng Anh chuyên ngành (đối lập với 'idealistic' — lý tưởng hóa hoặc 'dogmatic' — giáo điều).",
                                    "common_mistake": "Hiểu nhầm 'pragmatic' theo nghĩa tiêu cực là 'thực dụng ích kỷ' (nghĩa tiêu cực đó là 'materialistic' hoặc 'opportunistic').",
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân biệt sắc thái & nâng cấp cụm học thuật B2",
                                "steps": [
                                    "Phân biệt cặp dễ nhầm trong ngữ cảnh: (1) 'Two research labs ___ on the vaccine trial.' -> collaborated. (2) 'Independent lab tests ___ the initial hypothesis.' -> corroborated.",
                                    "Thay cụm thân mật bằng từ học thuật B2: 'make the damage less severe' -> 'mitigate the damage'; 'complex long-term consequences' -> 'far-reaching ramifications'.",
                                ],
                                "worked_example": "Independent telemetry corroborated the report and pushed planners toward a pragmatic strategy to mitigate flood risks.",
                            },
                            "independent_practice": {
                                "title": "Viết khuyến nghị chính sách với từ vựng B2 Capstone",
                                "task": "Viết 3 câu khuyến nghị chính sách về biến đổi khí hậu hoặc chuyển đổi số sử dụng 'mitigate', 'pragmatic' và 'ramifications'.",
                                "self_check": [
                                    "Dùng 'mitigate' kèm tân ngữ tiêu cực (risks/harm/disruptions).",
                                    "Không nhầm lẫn giữa 'corroborate' (xác nhận bằng chứng) và 'collaborate' (hợp tác).",
                                ],
                            },
                            "summary": [
                                "6 từ học thuật Capstone (mitigate, ramification, synthesize, corroborate, unprecedented, pragmatic) nâng cao độ chính xác sắc thái ở ngưỡng B2–C1.",
                                "Chú ý trọng âm un-PRE-ce-den-ted và cặp dễ nhầm corroborate vs. collaborate.",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng vốn từ phản biện từ Unit 9 sang từ vựng hoạch định chính sách và học thuật tổng hợp.",
                                "next": "Kết hợp trực tiếp với Bài 10.2: Nominalization, Participle Clauses và Hedging.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U10.1] Chọn động từ đúng trong cặp dễ nhầm: 'Independent financial audits ___ the whistleblower's claims about accounting irregularities.'",
                                ["corroborated", "collaborated", "commemorated", "compensated"],
                                "corroborated",
                                "'corroborate' = xác nhận, củng cố lời khai/nhận định bằng chứng cứ độc lập (khác với 'collaborate' = hợp tác).",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "[B2 U10.1] Điền động từ B2 mang nghĩa 'giảm nhẹ tác động tiêu cực': 'Coastal wetlands help ___ flood damage during severe storms.'",
                                ["mitigate"],
                                "'mitigate damage/risks/impact' là collocation học thuật chuẩn B2.",
                                hint="Động từ 8 chữ cái bắt đầu bằng 'm'",
                            ),
                            _match(
                                "[B2 U10.1] Nối từ vựng học thuật B2 với nghĩa tiếng Việt chính xác:",
                                {
                                    "synthesize": "tổng hợp nhiều nguồn thành bức tranh mạch lạc",
                                    "ramification": "hệ lụy sâu rộng kéo theo sau một quyết định",
                                    "unprecedented": "chưa từng có tiền lệ trước đây",
                                    "pragmatic": "thực tế, chú trọng giải pháp khả thi",
                                },
                                "Ghi nhớ chuẩn nghĩa và sắc thái giúp dùng từ đúng văn phong học thuật B2.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u10-l2-nominalization-cohesion-emphasis",
                        "title": "Bài 10.2: Danh từ hóa (Nominalization), Mệnh đề Phân từ & Ngôn ngữ Thận trọng (Hedging)",
                        "skill_focus": "grammar",
                        "objective": "Sử dụng thành thạo 3 kỹ thuật nâng văn phong B2: Danh từ hóa (Nominalization), Mệnh đề phân từ (Participle Clauses) tránh lỗi chủ ngữ treo (dangling modifier), và Hedging học thuật.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Chuyển đổi mệnh đề động từ dài dòng sang cụm danh từ hóa súc tích (ví dụ: 'Because cities expanded rapidly' -> 'Rapid urban expansion').",
                                "Rút gọn câu mượt mà bằng Present, Past và Perfect Participle Clauses ('Having reviewed the data, the committee...') với cùng chủ ngữ.",
                                "Áp dụng ngôn ngữ thận trọng (Hedging: tend to, appear to, is likely to, arguably) để tránh khái quát hóa cực đoan.",
                            ],
                            "introduction": "Điều gì khiến một bài báo cáo hay bài luận đọc lên 'ra chất học thuật chuẩn B2'? Đó là ba kỹ thuật cấu trúc câu: Danh từ hóa để cô đọng ý tưởng, Mệnh đề phân từ để kết nối nguyên nhân – trình tự mượt mà, và Hedging để giữ lập luận chặt chẽ, khó bị bắt bẻ.",
                            "grammar": [
                                {
                                    "title": "1. Nominalization (Danh từ hóa) & Hedging (Diễn đạt thận trọng)",
                                    "formula": "Verb/Adj -> Noun phrase (e.g., implement -> the implementation of; expand -> expansion) | Hedging: tend to / appear to / may well / is likely to / arguably",
                                    "usage": "Nominalization giúp tập trung vào khái niệm/quá trình thay vì lặp lại 'people do X, then people do Y'. Hedging bảo vệ lập luận trước ngoại lệ: thay vì nói 'Remote work always reduces creativity', viết 'Remote work may occasionally dampen spontaneous collaboration'.",
                                    "examples": [
                                        "Informal: Because the city built more bike lanes, people drove less. -> Formal: The expansion of cycling infrastructure contributed to a measurable decline in private car usage.",
                                        "Unhedged: Strict regulation kills innovation. -> Hedged: Overly rigid regulation tends to slow early-stage innovation.",
                                    ],
                                    "common_mistakes": [
                                        "Lạm dụng danh từ hóa quá mức khiến câu nặng nề — mỗi câu chỉ cần 1–2 cụm danh từ hóa kết hợp động từ chính sắc nét ('drive', 'accelerate', 'curb').",
                                        "Khẳng định tuyệt đối bằng 'always / never / proves beyond doubt' khi bằng chứng chỉ ở mức xu hướng.",
                                    ],
                                },
                                {
                                    "title": "2. Participle Clauses (Mệnh đề Phân từ: V-ing / V3 / Having + V3)",
                                    "formula": "V-ing (chủ động, đồng thời/nguyên nhân) | V3 (bị động) | Having + V3 (hành động xảy ra trước) + , + S (PHẢI CÙNG CHỦ NGỮ) + V",
                                    "usage": "Tạo sự liên kết mạch lạc, tránh lặp 'Because / After / When + S + V' quá nhiều lần trong văn viết B2.",
                                    "examples": [
                                        "Having analyzed five years of transit records, the planners proposed dynamic bus lanes.",
                                        "Driven by rising housing costs, many young families are relocating to satellite towns.",
                                        "Facing tighter emissions rules, manufacturers invested heavily in battery research.",
                                    ],
                                    "common_mistakes": [
                                        "Lỗi chủ ngữ treo (Dangling participle): Sai 'Having analyzed the survey, the policy was revised.' (chính sách không thể tự phân tích khảo sát!) -> ✓ 'Having analyzed the survey, the ministry revised the policy.'",
                                    ],
                                },
                            ],
                            "guided_practice": {
                                "title": "Sửa lỗi chủ ngữ treo & thêm hedging học thuật",
                                "steps": [
                                    "Sửa lỗi chủ ngữ treo: 'Designed for dense neighborhoods, commuters praised the new tram line.' -> 'Designed for dense neighborhoods, the new tram line quickly earned praise from commuters.'",
                                    "Thêm hedging vào câu quá cực đoan: 'AI tutoring completely replaces human teachers.' -> 'AI tutoring appears likely to supplement, rather than replace, human teachers.'",
                                ],
                                "worked_example": "Having audited three transit corridors, the ministry proposed a phased expansion of shaded bus lanes.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu học thuật theo 3 kỹ thuật cấu trúc B2",
                                "task": "Viết 3 câu hoàn chỉnh về giao thông hoặc giáo dục: (1) 'Having + V3, ...', (2) 'Driven by / Faced with..., ...', (3) Câu có Nominalization kết hợp Hedging ('tend to' hoặc 'is likely to').",
                                "self_check": [
                                    "Kiểm tra chủ ngữ ngay sau dấu phẩy của Participle Clause có đúng là chủ thể hành động không.",
                                    "Tránh khẳng định tuyệt đối ('always / completely') khi diễn đạt xu hướng.",
                                ],
                            },
                            "summary": [
                                "Nominalization giúp cô đọng quá trình thành cụm danh từ học thuật; Hedging (tend to, appear to, is likely to) tăng độ tin cậy lập luận.",
                                "Participle Clauses (V-ing / V3 / Having + V3) luôn đòi hỏi chủ ngữ mệnh đề chính khớp chính xác với chủ thể của phân từ.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết nối từ vựng học thuật Bài 10.1 vào cấu trúc câu súc tích chuẩn B2.",
                                "next": "Giải mã văn bản tóm lược chính sách đô thị hội tụ đầy đủ ngữ pháp B2 ở Bài 10.3.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U10.2] Chọn câu dùng Participle Clause ĐÚNG (không mắc lỗi chủ ngữ treo):",
                                [
                                    "Having reviewed all three audits, the board approved the revised compliance framework.",
                                    "Having reviewed all three audits, the revised compliance framework was approved.",
                                    "Reviewed all three audits, the board approved the revised compliance framework.",
                                    "Having reviewing all three audits, the board approved the revised compliance framework.",
                                ],
                                "Having reviewed all three audits, the board approved the revised compliance framework.",
                                "Chủ ngữ của mệnh đề chính ('the board') khớp với chủ thể thực hiện hành động 'Having reviewed' (hành động hoàn tất trước khi phê duyệt).",
                                "grammar_practice",
                            ),
                            _fill(
                                "[B2 U10.2] Điền dạng phân từ quá khứ (V3) của 'drive' để mở đầu câu bị động rút gọn: '___ by rising energy bills, homeowners increasingly install heat pumps.'",
                                ["Driven", "driven"],
                                "Chủ ngữ 'homeowners' chịu tác động thúc đẩy từ hóa đơn điện tăng cao -> dùng Past Participle 'Driven by...'.",
                                hint="Phân từ 2 (V3) của động từ 'drive'",
                            ),
                            _order(
                                "[B2 U10.2] Sắp xếp các cụm thành câu có Nominalization và Hedging chuẩn B2:",
                                ["The rapid adoption", "of electric buses", "is likely to", "significantly reduce", "urban noise."],
                                "Cụm danh từ hóa 'The rapid adoption of electric buses' làm chủ ngữ kết hợp hedging 'is likely to'.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u10-l3-academic-policy-brief-reading",
                        "title": "Bài 10.3: Đọc hiểu Tóm lược Chính sách Học thuật — Cooling Megacities",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu văn bản chính sách học thuật B2 (~240 từ) tổng hợp Nominalization, Participle Clauses, Hedging, Nhượng bộ và Điều kiện hỗn hợp.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Giải mã văn bản chính sách có mật độ danh từ hóa và mệnh đề phân từ cao mà không bị mất mạch logic.",
                                "Xác định bằng chứng thực nghiệm, giới hạn của giải pháp đơn lẻ và khuyến nghị tổng hợp của tác giả.",
                            ],
                            "introduction": "Bài đọc cuối khóa này mô phỏng một bản Tóm lược Chính sách (Policy Brief) thực tế ở chuẩn đầu ra CEFR B2. Hãy quan sát cách tác giả kết nối nguyên nhân – giải pháp – đánh đổi một cách chặt chẽ và thận trọng.",
                            "reading": {
                                "title": "Navigating Urban Heat Islands: Evidence-Based Infrastructure Reform",
                                "passage": (
                                    "Driven by decades of rapid urbanization, metropolitan centers increasingly trap heat through dark asphalt roads and concrete towers—a phenomenon known as the urban heat island effect. "
                                    "During severe summer heatwaves, nighttime temperatures in dense commercial districts can remain up to five degrees Celsius higher than in surrounding rural areas, placing unprecedented strain on power grids and public health services.\n\n"
                                    "Having evaluated interventions across twelve cities, urban climatologists emphasize that no single technology can eliminate the problem alone. "
                                    "Reflective 'cool roofs' and pale road coatings tend to lower peak surface heat rapidly at a modest upfront cost; nevertheless, their benefits decline if dust accumulates or if nearby high-rise glass facades reflect sunlight back onto sidewalks. "
                                    "Expanding shaded green corridors and permeable parks appears to deliver more durable cooling while simultaneously mitigating flash flooding. "
                                    "Had municipal planners preserved natural waterways fifty years ago, several coastal capitals would face far lower adaptation bills today.\n\n"
                                    "Even though retrofitting older districts involves substantial coordination and short-term disruption, postponing action is likely to prove costlier over the next two decades. "
                                    "A pragmatic roadmap therefore synthesizes quick physical upgrades—such as reflective rooftops on public schools—with long-term zoning reforms that require shaded walkways in every new development. "
                                    "Corroborated by hospital admission records, cities adopting this blended strategy report measurably fewer heat-related emergencies."
                                ),
                                "translation": (
                                    "Chịu tác động từ nhiều thập kỷ đô thị hóa nhanh chóng, các trung tâm đô thị ngày càng giữ nhiệt thông qua mặt đường nhựa tối màu và các tòa tháp bê tông—một hiện tượng gọi là hiệu ứng đảo nhiệt đô thị. "
                                    "Trong các đợt nắng nóng mùa hè khắc nghiệt, nhiệt độ ban đêm ở các quận thương mại đông đúc có thể duy trì cao hơn tới năm độ C so với vùng nông thôn lân cận, tạo áp lực chưa từng có lên lưới điện và dịch vụ y tế công.\n\n"
                                    "Sau khi đánh giá các biện pháp can thiệp tại mười hai thành phố, các nhà khí hậu học đô thị nhấn mạnh rằng không một công nghệ đơn lẻ nào có thể xóa bỏ hoàn toàn vấn đề. "
                                    "Mái nhà phản xạ nhiệt và lớp phủ mặt đường sáng màu có xu hướng hạ nhiệt bề mặt đỉnh nhanh với chi phí ban đầu vừa phải; tuy nhiên, hiệu quả của chúng giảm đi nếu bụi tích tụ hoặc nếu mặt kính của các tòa nhà cao tầng lân cận phản chiếu ánh nắng ngược xuống vỉa hè. "
                                    "Việc mở rộng các hành lang xanh có bóng mát và công viên thấm nước dường như mang lại khả năng làm mát bền vững hơn đồng thời giảm nhẹ ngập úng đột ngột. "
                                    "Giá như các nhà quy hoạch đô thị bảo tồn các tuyến kênh tự nhiên cách đây năm mươi năm, nhiều thủ đô ven biển hôm nay đã phải đối mặt với hóa đơn thích ứng thấp hơn nhiều.\n\n"
                                    "Mặc dù việc cải tạo các quận cũ đòi hỏi phối hợp lớn và gây gián đoạn ngắn hạn, việc trì hoãn hành động nhiều khả năng sẽ tốn kém hơn trong hai thập kỷ tới. "
                                    "Do đó, một lộ trình thực tế sẽ tổng hợp các nâng cấp vật lý nhanh—như mái phản xạ trên trường công—với cải cách quy hoạch dài hạn yêu cầu lối đi có bóng mát ở mọi dự án mới. "
                                    "Được xác nhận thêm bởi hồ sơ nhập viện, các thành phố áp dụng chiến lược kết hợp này ghi nhận ít ca cấp cứu liên quan đến sốc nhiệt hơn một cách rõ rệt."
                                ),
                                "strategy_tips": [
                                    "Nhận diện toàn bộ ngữ pháp B2 hội tụ trong văn bản: 'Driven by...', 'Having evaluated...', 'tend to / appears to / is likely to', 'Had municipal planners preserved..., ... would face... today' (đảo ngữ điều kiện hỗn hợp!), 'Even though...', '; nevertheless, ...'.",
                                    "Chú ý bằng chứng thực tế xác nhận hiệu quả ở câu cuối: 'Corroborated by hospital admission records'.",
                                ],
                                "key_vocabulary": [
                                    {"word": "urban heat island effect", "meaning": "hiệu ứng đảo nhiệt đô thị"},
                                    {"word": "permeable parks", "meaning": "công viên có bề mặt thấm nước giúp giảm ngập"},
                                    {"word": "retrofitting older districts", "meaning": "cải tạo hạ tầng các quận cũ"},
                                    {"word": "zoning reforms", "meaning": "cải cách quy hoạch phân khu đô thị"},
                                ],
                            },
                            "guided_practice": {
                                "title": "Giải mã cấu trúc hội tụ trong Policy Brief",
                                "steps": [
                                    "Phân tích câu 'Had municipal planners preserved natural waterways fifty years ago, several coastal capitals would face far lower adaptation bills today.' — xác định dạng điều kiện hỗn hợp (Unit 5).",
                                    "Tìm 2 cụm Hedging trong đoạn 2–3 và giải thích vì sao tác giả không khẳng định tuyệt đối.",
                                ],
                                "worked_example": "Mixed conditional inversion: 'Had planners preserved...' (past unreal) -> '...would face lower bills today' (present consequence).",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn khuyến nghị hạ tầng đô thị 70–90 từ",
                                "task": "Viết 1 đoạn khuyến nghị 70–90 từ cho thành phố nơi bạn sống dựa trên chiến lược kết hợp trong bài đọc, có ít nhất 1 câu dùng Participle Clause và 1 cụm Hedging.",
                                "self_check": [
                                    "Nêu rõ cả giải pháp ngắn hạn và cải cách dài hạn.",
                                    "Không mắc lỗi chủ ngữ treo trong Participle Clause.",
                                ],
                            },
                            "summary": [
                                "Văn bản Policy Brief tổng hợp toàn diện ngữ pháp CEFR B2: Participle Clauses, Hedging, Concession và Mixed Conditionals.",
                                "Kỹ năng đọc học thuật B2: phân tách hạn chế của giải pháp đơn lẻ và bằng chứng thực nghiệm xác nhận giải pháp kết hợp.",
                            ],
                            "knowledge_connection": {
                                "previous": "Vận dụng từ vựng (Bài 10.1) và ngữ pháp học thuật (Bài 10.2) vào văn bản chính sách thực tế.",
                                "next": "Nghe phần Hỏi – Đáp hội nghị quốc tế về cùng chủ đề hạ tầng bền vững ở Bài 10.4.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U10.3] Theo đoạn 2, hạn chế nào có thể làm giảm hiệu quả của mái phản xạ nhiệt và mặt đường sáng màu?",
                                [
                                    "Bụi tích tụ hoặc mặt kính nhà cao tầng lân cận phản xạ ánh nắng xuống vỉa hè.",
                                    "Chi phí lắp đặt ban đầu cao hơn gấp mười lần so với xây công viên mới.",
                                    "Chúng làm tăng nguy cơ ngập úng đột ngột vào mùa mưa.",
                                    "Chúng chỉ hoạt động vào ban đêm ở khu vực nông thôn.",
                                ],
                                "Bụi tích tụ hoặc mặt kính nhà cao tầng lân cận phản xạ ánh nắng xuống vỉa hè.",
                                "Đoạn 2 nêu rõ: 'their benefits decline if dust accumulates or if nearby high-rise glass facades reflect sunlight back onto sidewalks.'",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "[B2 U10.3] Bằng chứng nào trong đoạn 3 củng cố hiệu quả của chiến lược kết hợp?",
                                [
                                    "Hồ sơ nhập viện cho thấy số ca cấp cứu liên quan đến sốc nhiệt giảm rõ rệt.",
                                    "Khảo sát mạng xã hội về mức độ hài lòng của du khách quốc tế.",
                                    "Báo cáo doanh thu của các công ty xây dựng tòa tháp kính.",
                                    "Dự báo thời tiết ngắn hạn trong một tuần mùa hè.",
                                ],
                                "Hồ sơ nhập viện cho thấy số ca cấp cứu liên quan đến sốc nhiệt giảm rõ rệt.",
                                "Câu cuối nêu: 'Corroborated by hospital admission records, cities adopting this blended strategy report measurably fewer heat-related emergencies.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "[B2 U10.3] Đúng hay Sai: Bài viết khẳng định việc cải tạo các quận cũ sẽ không gây ra bất kỳ gián đoạn ngắn hạn nào.",
                                False,
                                "Sai — đoạn 3 thừa nhận rõ 'Even though retrofitting older districts involves substantial coordination and short-term disruption...'.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-u10-l4-conference-keynote-qa-listening",
                        "title": "Bài 10.4: Luyện nghe Hỏi – Đáp Hội nghị Quốc tế — Handling Tough Q&A",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu phiên Hỏi – Đáp hội nghị chuẩn B2, nhận diện cách diễn giả xử lý câu hỏi chất vấn khéo léo bằng kỹ thuật công nhận – định khung lại – dẫn chứng.",
                        "estimated_minutes": 25,
                        "content": {
                            "learning_objectives": [
                                "Nghe hiểu câu hỏi chất vấn phức tạp về ngân sách và tính công bằng trong phiên Q&A hội nghị quốc tế.",
                                "Nắm vững 3 bước trả lời chất vấn đẳng cấp B2: Validate the question -> Clarify scope with hedging -> Offer concrete phased evidence.",
                            ],
                            "introduction": "Phiên Hỏi – Đáp (Q&A) sau bài thuyết trình là thử thách giao tiếp thực tế khó nhất ở bậc B2: bạn không được chuẩn bị trước câu hỏi nhưng vẫn phải giữ bình tĩnh, dùng văn phong ngoại giao và đưa dẫn chứng thuyết phục. Hãy nghe cách diễn giả Elena xử lý hai câu hỏi hóc búa từ khán giả.",
                            "listening": _b2_listening(
                                scenario="Phiên Hỏi – Đáp tại Diễn đàn Phát triển Đô thị Bền vững quốc tế sau bài thuyết trình của kiến trúc sư quy hoạch Elena Kovacs.",
                                transcript=(
                                    "Host: Thank you, Elena, for that illuminating keynote. We have time for two questions from the floor. Yes, the gentleman in the third row.\n"
                                    "Audience Member 1: Thank you. Your phased green-corridor proposal sounds admirable on paper, yet many mid-sized municipalities already face severe debt. Isn't it unrealistic to expect them to fund multi-year street redesigns?\n"
                                    "Elena: That is an entirely fair concern, and I would never suggest treating every city as if it had an unlimited budget. What our comparative data suggests, however, is that cities do not need to overhaul every boulevard at once. By prioritizing the three hottest transit corridors first—and tying cool-pavement upgrades to scheduled road maintenance—municipalities cut incremental costs by nearly forty percent.\n"
                                    "Audience Member 2: Follow-up question: how do you ensure that greening a lower-income district does not inadvertently drive up rents and displace long-term residents?\n"
                                    "Elena: I'm really glad you raised that point, because climate adaptation without housing equity can backfire. In Vienna and Singapore, planners paired neighborhood cooling projects with rent-stabilization incentives and community land trusts. Albeit complex to negotiate upfront, coupling environmental upgrades with tenant protections is the most pragmatic way to make sure the people who need cooler streets most can actually afford to stay."
                                ),
                                transcript_vi=(
                                    "Người dẫn chương trình: Cảm ơn Elena vì bài diễn thuyết rất sâu sắc. Chúng ta còn thời gian cho hai câu hỏi từ khán phòng. Vâng, mời quý ông ở hàng ghế thứ ba.\n"
                                    "Khán giả 1: Cảm ơn bà. Đề xuất hành lang xanh theo giai đoạn của bà nghe rất đáng ngưỡng mộ trên giấy, nhưng nhiều đô thị cỡ vừa vốn đã gánh nợ công nặng nề. Liệu có thiếu thực tế không khi kỳ vọng họ tài trợ cho việc thiết kế lại đường phố kéo dài nhiều năm?\n"
                                    "Elena: Đó là mối bận tâm hoàn toàn chính đáng, và tôi sẽ không bao giờ đề xuất đối xử với mọi thành phố như thể họ có ngân sách vô hạn. Tuy nhiên, điều dữ liệu so sánh của chúng tôi cho thấy là các thành phố không cần cải tạo toàn bộ các đại lộ cùng lúc. Bằng cách ưu tiên ba tuyến hành lang giao thông nóng nhất trước—và lồng ghép nâng cấp mặt đường mát vào lịch bảo trì đường định kỳ—các đô thị giảm được chi phí phát sinh gần bốn mươi phần trăm.\n"
                                    "Khán giả 2: Câu hỏi nối tiếp: làm sao bà đảm bảo việc xanh hóa một khu dân cư thu nhập thấp không vô tình đẩy giá thuê nhà lên cao và buộc cư dân lâu năm phải rời đi?\n"
                                    "Elena: Tôi rất vui vì bạn đã nêu vấn đề này, bởi thích ứng khí hậu thiếu công bằng nhà ở có thể phản tác dụng. Tại Vienna và Singapore, các nhà quy hoạch đã kết hợp dự án làm mát khu dân cư với các gói ưu đãi bình ổn giá thuê và quỹ đất cộng đồng. Dù phức tạp khi thương lượng ban đầu, việc gắn nâng cấp môi trường với bảo vệ người thuê nhà là cách thực tế nhất để đảm bảo những người cần đường phố mát mẻ nhất thực sự đủ khả năng ở lại."
                                ),
                                key_expressions=[
                                    "That is an entirely fair concern, and I would never suggest... (Đó là mối lo hoàn toàn chính đáng, và tôi không bao giờ cho rằng...)",
                                    "incremental costs (chi phí phát sinh tăng thêm)",
                                    "inadvertently drive up rents (vô tình đẩy giá thuê nhà lên cao)",
                                    "coupling environmental upgrades with tenant protections (gắn nâng cấp môi trường với bảo vệ người thuê nhà)",
                                ],
                                listening_strategy="Ghi chú song song 2 cột khi nghe: Cột 1 = Câu hỏi chất vấn (Ngân sách / Giá thuê nhà), Cột 2 = Giải pháp cụ thể Elena đưa ra (tỷ lệ % tiết kiệm, tên thành phố ví dụ).",
                            ),
                            "guided_practice": {
                                "title": "Phân tích chiến lược ứng phó Q&A ngoại giao",
                                "steps": [
                                    "Xác định cách Elena mở đầu cả hai câu trả lời ('That is an entirely fair concern...', 'I'm really glad you raised that point...') để tránh tâm thế phòng thủ.",
                                    "Nghe lại con số 'nearly forty percent' và ghi chính xác hai biện pháp giúp giảm chi phí phát sinh.",
                                ],
                                "worked_example": "3-step Q&A move: Validate concern -> Reframe with phased scope -> Anchor in concrete city examples (Vienna, Singapore).",
                            },
                            "independent_practice": {
                                "title": "Thực hành trả lời câu hỏi chất vấn 60 giây",
                                "task": "Đóng vai diễn giả trả lời câu hỏi chất vấn trong 60 giây: 'Won't training employees on AI tools just encourage them to rely less on critical thinking?' theo đúng khung 3 bước của Elena.",
                                "self_check": [
                                    "Mở đầu bằng cụm công nhận ngoại giao trước khi đưa dẫn chứng.",
                                    "Có ít nhất 1 giải pháp thực thi cụ thể thay vì trả lời chung chung.",
                                ],
                            },
                            "summary": [
                                "Khung trả lời chất vấn Q&A chuẩn B2: Validate (Công nhận) -> Reframe with Hedging (Định khung) -> Substantiate (Dẫn chứng thực tế).",
                                "Ghi chú 2 cột (Câu hỏi chất vấn vs. Bằng chứng giải pháp) giúp nghe hiểu phiên Q&A tốc độ tự nhiên không bị sót chi tiết.",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng chủ đề làm mát đô thị từ bản Policy Brief (Bài 10.3) sang tương tác hội nghị quốc tế.",
                                "next": "Bước cuối cùng của toàn giáo trình B2: Bài 10.5 — Bài luận Counterargument & Rebuttal Capstone.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U10.4] Theo Elena, các đô thị cỡ vừa có thể giảm gần 40% chi phí phát sinh bằng cách nào?",
                                [
                                    "Ưu tiên ba tuyến hành lang nóng nhất trước và lồng ghép nâng cấp vào lịch bảo trì đường định kỳ.",
                                    "Tạm dừng toàn bộ kế hoạch duy tu và nâng cấp hạ tầng đường phố đô thị trong suốt năm năm liên tiếp.",
                                    "Thu thêm khoản phụ phí môi trường bắt buộc từ các hộ dân thu nhập thấp để bù đắp thâm hụt ngân sách.",
                                    "Chỉ tập trung xây dựng các cao ốc mặt kính phản quang mới thay vì đầu tư mở rộng hành lang cây xanh.",
                                ],
                                "Ưu tiên ba tuyến hành lang nóng nhất trước và lồng ghép nâng cấp vào lịch bảo trì đường định kỳ.",
                                "Elena giải thích rõ: 'prioritizing the three hottest transit corridors first—and tying cool-pavement upgrades to scheduled road maintenance—municipalities cut incremental costs by nearly forty percent.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "[B2 U10.4] Khán giả thứ hai nêu ra rủi ro xã hội nào khi xanh hóa các khu dân cư thu nhập thấp?",
                                [
                                    "Giá thuê nhà có thể vô tình tăng lên và khiến cư dân lâu năm buộc phải chuyển đi.",
                                    "Tán cây xanh dày đặc sẽ che khuất toàn bộ hệ thống biển báo giao thông dọc các đại lộ chính.",
                                    "Các giải pháp làm mát đô thị sẽ làm tăng đột biến hóa đơn tiền điện sưởi ấm vào mùa đông.",
                                    "Phần lớn cư dân lâu năm sẽ phản đối việc lồng ghép cải tạo hạ tầng vào lịch bảo trì định kỳ.",
                                ],
                                "Giá thuê nhà có thể vô tình tăng lên và khiến cư dân lâu năm buộc phải chuyển đi.",
                                "Khán giả 2 hỏi: 'how do you ensure that greening a lower-income district does not inadvertently drive up rents and displace long-term residents?'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "[B2 U10.4] Đúng hay Sai: Elena đề xuất tách biệt hoàn toàn chính sách bảo vệ người thuê nhà khỏi các dự án nâng cấp môi trường vì thương lượng ban đầu quá phức tạp.",
                                False,
                                "Sai — cô ấy khẳng định ngược lại: dù phức tạp lúc đầu ('Albeit complex to negotiate upfront'), việc gắn kết hai yếu tố đó ('coupling environmental upgrades with tenant protections') là cách thực tế nhất.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-b2-l04-counterargument-essay-writing",
                        "title": "Bài 10.5: Capstone CEFR B2 — Bài luận Phản biện (Counterargument Essay) & Bảo vệ Quan điểm",
                        "skill_focus": "writing",
                        "objective": "Hoàn thành bài luận lập luận có đoạn phản biện – bác bỏ (Counterargument & Rebuttal) chuẩn CEFR B2 (220–260 từ) kết hợp bảo vệ quan điểm bằng lời nói 2 phút.",
                        "estimated_minutes": 30,
                        "content": {
                            "learning_objectives": [
                                "Xây dựng cấu trúc bài luận học thuật B2 4 đoạn chặt chẽ: Introduction (bối cảnh + luận điểm rõ) -> Body 1 (luận điểm chính + bằng chứng) -> Body 2 (luận điểm đối lập + nhượng bộ + bác bỏ) -> Conclusion (tổng hợp thực tế).",
                                "Tích hợp tự nhiên các cấu trúc lõi của cả giáo trình B2: Concession, Nominalization, Participle Clauses, Hedging và từ vựng học thuật.",
                                "Thuyết trình bảo vệ luận điểm chính trong 2 phút với ngữ điệu tự tin và ngoại giao.",
                            ],
                            "introduction": "Đây là bài Capstone tổng kết toàn bộ hành trình 50 bài học CEFR B2 của bạn. Điểm cốt lõi phân biệt bài viết B2 thực thụ với B1 là Đoạn Phản biện (Counterargument Paragraph): thay vì phớt lờ phe đối lập, bạn trình bày công bằng lý lẽ mạnh nhất của họ ('Critics contend that...'), công nhận phần hợp lý ('Granted,...') rồi bác bỏ bằng lập luận chặt chẽ hơn ('Nevertheless,...').",
                            "grammar": [
                                {
                                    "title": "Kiến trúc đoạn Counterargument & Rebuttal chuẩn CEFR B2",
                                    "formula": "1. Introduce opposing view (Critics argue / Admittedly, ...) -> 2. Concede partial merit (While this concern is valid, ...) -> 3. Refute with evidence (Nevertheless, ... / Yet this overlooks ...) -> 4. Reconnect to thesis.",
                                    "usage": "Giúp bài luận đạt chiều sâu tư duy phản biện, tránh thiên kiến một chiều và thể hiện khả năng điều khiển liên kết diễn ngôn (cohesion & coherence) ở ngưỡng B2–C1.",
                                    "examples": [
                                        "Critics contend that mandatory digital literacy classes crowd out core subjects such as mathematics.",
                                        "Granted, curriculum time is finite; nevertheless, integrating critical media analysis directly into existing history and language lessons resolves this trade-off without extending the school day.",
                                    ],
                                    "common_mistakes": [
                                        "Dựng 'người rơm' (strawman — trình bày ý kiến đối lập một cách ngớ ngẩn rồi bác bỏ dễ dàng) thay vì phản biện lý lẽ thực sự đáng gờm.",
                                        "Quay xe 180 độ ở kết bài khiến người đọc không rõ lập trường cuối cùng của tác giả là gì.",
                                    ],
                                }
                            ],
                            "speaking": {
                                "topic": "Bảo vệ luận điểm Capstone CEFR B2 (2 phút)",
                                "scenario": "Bạn đứng trước hội đồng nhà trường trình bày quan điểm về việc có nên đưa kỹ năng đánh giá thông tin AI và truyền thông số thành môn học bắt buộc ở bậc trung học hay không.",
                                "sample_dialogue": [
                                    "Opening: Good afternoon, everyone. Having observed how rapidly AI-generated content shapes everyday decisions, I firmly believe that critical digital literacy should become a core component of secondary education.",
                                    "Main Argument: Equipping teenagers to verify sources, spot logical fallacies, and distinguish empirical data from anecdotal claims is no longer optional—it directly protects both academic integrity and civic participation.",
                                    "Counterargument & Rebuttal: Granted, many educators rightly worry that an already crowded timetable leaves little room for another standalone subject. Nevertheless, digital evaluation does not require replacing literature or science; it can be woven into existing research assignments so students practice verifying claims in authentic contexts.",
                                    "Closing: In short, integrating critical media literacy is a pragmatic investment whose long-term benefits far outweigh the modest cost of teacher training. Thank you—I'd be glad to take your questions.",
                                ],
                                "useful_phrases": [
                                    "Having observed how rapidly..., I firmly believe that...",
                                    "Critics rightly point out that...; nevertheless, ...",
                                    "A pragmatic compromise is to weave ... into ...",
                                    "Its long-term benefits far outweigh the modest upfront cost.",
                                ],
                                "pronunciation_focus": "Giữ tốc độ nói điềm tĩnh, nhấn mạnh các từ chuyển ý cấu trúc ('First', 'Granted', 'Nevertheless', 'In short') để hội đồng dễ dàng theo dõi khung lập luận 4 phần của bạn.",
                            },
                            "writing": {
                                "prompt": "Viết bài luận phản biện chuẩn CEFR B2 (220–260 từ) cho đề tài: 'Should secondary schools make critical digital and AI literacy a mandatory part of the curriculum?'",
                                "word_count_target": "220–260 từ",
                                "instructions": "Chia đủ 4 đoạn (Mở bài có thesis rõ, Thân bài 1 luận điểm ủng hộ, Thân bài 2 nêu counterargument + rebuttal, Kết bài tổng hợp). Bắt buộc sử dụng ít nhất: 1 cấu trúc nhượng bộ (Although/Despite/Nonetheless), 1 Participle Clause, 1 biểu đạt Hedging (tend to / is likely to) và 3 từ vựng học thuật B2.",
                                "sample_answer": (
                                    "Driven by the rapid proliferation of generative AI and algorithmic news feeds, young people now encounter more unverified claims in a single afternoon than previous generations met in a month. "
                                    "While traditional subjects remain indispensable, secondary schools should make critical digital and AI literacy a mandatory component of the curriculum.\n\n"
                                    "First, systematic training in source verification helps students navigate information overload responsibly. "
                                    "Without structured guidance, adolescents tend to fall prey to confirmation bias, mistaking polished presentation for factual accuracy. "
                                    "Teaching learners to corroborate statistics, identify logical fallacies, and evaluate how algorithms curate content strengthens not only academic research but also informed civic participation.\n\n"
                                    "Admittedly, critics raise a pragmatic concern: school timetables are already overcrowded, and adding another standalone course could divert hours from mathematics or science. "
                                    "Valid as this objection may be, digital literacy need not compete with core disciplines. "
                                    "Rather than creating an isolated syllabus, educators can embed verification tasks directly into history essays, science lab reports, and language classes, thereby reinforcing subject mastery while minimizing disruption.\n\n"
                                    "In conclusion, despite the initial effort required to train teachers and update materials, postponing reform carries far greater social ramifications. "
                                    "Integrating critical digital literacy across existing subjects offers a realistic, sustainable way to prepare students for an increasingly complex media landscape. By adopting this integrated design, schools empower young citizens to evaluate evidence independently without sacrificing foundational mastery in core subjects."
                                ),
                                "rubric": [
                                    "Cấu trúc 4 đoạn rõ ràng, luận điểm (thesis) xuyên suốt từ mở bài đến kết bài (220–260 từ).",
                                    "Có đoạn Counterargument & Rebuttal công bằng, sắc bén (tránh lập luận một chiều).",
                                    "Sử dụng chuẩn ngữ pháp bậc B2 (Concession, Participle Clause, Hedging, Nominalization) không lỗi chủ ngữ treo hoặc lỗi comma splice.",
                                    "Từ vựng học thuật chính xác, đúng collocation (corroborate, confirmation bias, pragmatic, ramifications).",
                                ],
                            },
                            "guided_practice": {
                                "title": "Mổ xẻ kiến trúc bài luận Capstone B2 mẫu",
                                "steps": [
                                    "Đánh dấu 4 đoạn chức năng trong bài mẫu: Thesis (Đoạn 1), Main Argument (Đoạn 2), Counterargument + Rebuttal (Đoạn 3), Conclusion (Đoạn 4).",
                                    "Chỉ ra cụm Participle Clause mở đầu ('Driven by...'), cụm Hedging ('tend to') và bước chuyển Rebuttal ('Valid as this objection may be, ...').",
                                ],
                                "worked_example": "Rebuttal core: 'Valid as this objection may be, digital literacy need not compete with core disciplines.'",
                            },
                            "independent_practice": {
                                "title": "Hoàn thành bài luận Counterargument 220–260 từ & Bảo vệ 2 phút",
                                "task": "Viết bài luận 220–260 từ cho đề tài trên (hoặc đề tài thay thế: 'Should cities prioritize public transit funding over expanding urban highways?'), tự chấm theo rubric rồi thuyết trình lại dàn ý trong 2 phút.",
                                "self_check": [
                                    "Độ dài đạt 220–260 từ, luận điểm nhất quán xuyên suốt 4 đoạn.",
                                    "Có ít nhất 1 cấu trúc nhượng bộ, 1 Participle Clause đúng chủ ngữ, 1 Hedging và 3 từ vựng B2.",
                                ],
                            },
                            "summary": [
                                "Chúc mừng hoàn thành 50 bài học English B2: bạn đã tích hợp trọn vẹn Concession, Counterargument & Rebuttal, Nominalization, Participle Clauses và Hedging.",
                                "Kiểm chứng năng lực đầu ra bằng Unit 10 Assessment, Module 5 Assessment và Final Assessment CEFR B2 (đạt >= 70%).",
                            ],
                            "knowledge_connection": {
                                "previous": "Hội tụ toàn bộ kỹ năng từ Unit 1 đến Unit 10 thành sản phẩm bài luận và thuyết trình Capstone chuẩn CEFR B2.",
                                "next": "Hoàn thành Final Assessment CEFR B2 để sẵn sàng bước lên English C1 (Diễn ngôn chuyên sâu, Đảo ngữ & Tu từ học thuật).",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B2 U10.5] Trong cấu trúc đoạn Counterargument & Rebuttal chuẩn B2, trình tự nào tạo sức thuyết phục cao nhất?",
                                [
                                    "Nêu công bằng luận điểm đối lập -> Thừa nhận phần hợp lý -> Phản biện bằng bằng chứng/giải pháp vượt trội -> Kết nối lại luận điểm chính.",
                                    "Chỉ trích gay gắt động cơ của người có ý kiến trái chiều -> Bỏ qua lý lẽ trọng tâm của họ -> Lặp lại nguyên văn đoạn mở bài.",
                                    "Đồng ý hoàn toàn với phe đối lập ở cuối thân bài 2 mà không giải thích vì sao vẫn giữ kết bài cũ.",
                                    "Chỉ liệt kê liên tiếp năm ví dụ cảm tính cá nhân xuyên suốt thân bài mà không đề cập bất kỳ quan điểm phản biện nào.",
                                ],
                                "Nêu công bằng luận điểm đối lập -> Thừa nhận phần hợp lý -> Phản biện bằng bằng chứng/giải pháp vượt trội -> Kết nối lại luận điểm chính.",
                                "Cấu trúc Acknowledge -> Concede -> Refute -> Reconnect là tiêu chuẩn vàng của bài viết lập luận CEFR B2.",
                                "grammar_practice",
                            ),
                            _fill(
                                "[B2 U10.5] Điền từ học thuật (số nhiều) mang nghĩa 'những hệ lụy sâu rộng': 'Postponing curriculum reform carries serious long-term ___ for civic trust.'",
                                ["ramifications"],
                                "'long-term ramifications' = những hệ lụy lâu dài và sâu rộng.",
                                hint="Số nhiều của 'ramification'",
                            ),
                            _order(
                                "[B2 U10.5] Sắp xếp các cụm thành câu chuyển ý phản biện (rebuttal) chuẩn B2:",
                                ["Valid as", "that objection", "may be,", "integrating verification", "into core subjects", "resolves the trade-off."],
                                "'Valid as + Noun + may be, ...' là cấu trúc nhượng bộ trang trọng rất hiệu quả để mở đầu bước bác bỏ trong bài luận B2.",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B2 Unit 10 Assessment] Chọn câu sử dụng Nominalization và sắc thái trang trọng tốt nhất cho báo cáo chính sách:",
                        [
                            "The rapid expansion of public transit contributed to a measurable decline in commuter emissions.",
                            "Because the city made buses way bigger really fast, people stopped driving so much.",
                            "Expanding public transit totally fixed every single pollution problem forever.",
                            "Having expanded public transit, commuter emissions dropped by itself.",
                        ],
                        "The rapid expansion of public transit contributed to a measurable decline in commuter emissions.",
                        "Câu A kết hợp danh từ hóa tự nhiên ('The rapid expansion', 'a measurable decline'), tránh phóng đại cực đoan và không mắc lỗi chủ ngữ treo như câu D.",
                    ),
                    _fill(
                        "[B2 Unit 10 Assessment] Điền MỘT động từ học thuật phù hợp (tổng hợp nhiều nguồn): 'The final chapter aims to ___ findings from all six regional case studies.'",
                        ["synthesize", "synthesise"],
                        "'synthesize findings' = tổng hợp các phát hiện nghiên cứu từ nhiều nguồn thành kết luận thống nhất.",
                        hint="Động từ học thuật bắt đầu bằng 'syn...'",
                    ),
                    _tf(
                        "[B2 Unit 10 Assessment] Đúng hay Sai: Câu 'Having completed the feasibility study, the construction permit was issued by the city.' tránh được lỗi chủ ngữ treo (dangling modifier).",
                        False,
                        "Sai — 'the construction permit' (giấy phép xây dựng) không thể tự hoàn thành nghiên cứu khả thi! Phải đổi mệnh đề chính thành chủ động với đúng chủ thể ('the developers received the construction permit' hoặc 'the city issued...').",
                    ),
                    _order(
                        "[B2 Unit 10 Assessment] Sắp xếp thành câu mở đầu dùng Perfect Participle Clause chuẩn xác:",
                        ["Having examined", "the hospital records,", "the researchers", "corroborated", "the cooling effect."],
                        "'Having examined...' diễn tả hành động xảy ra trước, khớp đúng chủ ngữ 'the researchers'.",
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[B2 Module 5 Assessment] Chọn phương án đúng ngữ pháp nhất: '___ the fact that initial setup costs are high, the blended curriculum pays off within three years.'",
                ["Despite", "Although", "Whereas", "Albeit"],
                "Despite",
                "Chỉ giới từ 'Despite' (hoặc 'In spite of') đi với cụm 'the fact that + Clause'.",
            ),
            _fill(
                "[B2 Module 5 Assessment] Điền động từ đúng (giảm nhẹ rủi ro): 'Diversifying suppliers is a pragmatic strategy to ___ supply-chain disruptions.'",
                ["mitigate"],
                "'mitigate disruptions/risks' = giảm nhẹ tác động tiêu cực của gián đoạn chuỗi cung ứng.",
                hint="Động từ B2 đồng nghĩa trang trọng của 'reduce the severity of'",
            ),
            _tf(
                "[B2 Module 5 Assessment] Đúng hay Sai: Trong bài luận học thuật B2, việc sử dụng hedging như 'tends to' hoặc 'is likely to' giúp lập luận khách quan và khó bị bác bỏ bởi ngoại lệ hơn.",
                True,
                "Đúng — Hedging giúp tránh các khẳng định tuyệt đối thiếu căn cứ và thể hiện tư duy học thuật chuẩn xác.",
            ),
            _order(
                "[B2 Module 5 Assessment] Sắp xếp các cụm từ thành câu hoàn chỉnh chuẩn B2:",
                ["The policy", "achieved steady,", "albeit modest,", "improvements", "in rural retention."],
                "'albeit modest' chèn gọn gàng giữa hai dấu phẩy trước danh từ 'improvements' để biểu đạt sắc thái nhượng bộ tinh tế.",
            ),
        ],
    }
]


EN_B2_FINAL_ASSESSMENT: list[dict] = [
    # Q1 — Unit 1: Future Perfect
    _mcq(
        "[B2 Final Q1 — Unit 1] Chọn thì đúng để diễn tả cột mốc đã hoàn tất trước một thời điểm tương lai: 'By the end of Q4, the engineering division ___ the entire legacy billing platform.'",
        ["will have migrated", "will be migrating", "has migrated", "migrates"],
        "will have migrated",
        "Dấu hiệu 'By the end of Q4' kết hợp hành động hoàn tất trước mốc tương lai -> Future Perfect: 'will have + V3'.",
        "grammar_practice",
    ),
    # Q2 — Unit 2: Past Modals of Deduction & Criticism
    _mcq(
        "[B2 Final Q2 — Unit 2] Chọn Past Modal đúng sắc thái: 'The server log shows zero login attempts from that IP, so the breach ___ come from an external hacker.'",
        ["can't have", "must have", "shouldn't have", "needn't have"],
        "can't have",
        "'can't have + V3' diễn tả suy luận phủ định gần như chắc chắn dựa trên bằng chứng rõ ràng trong quá khứ.",
        "grammar_practice",
    ),
    # Q3 — Unit 2: Needn't have vs. Didn't need to
    _fill(
        "[B2 Final Q3 — Unit 2] Điền 2 từ hoàn thành câu diễn tả việc ĐÃ làm nhưng thực ra không cần thiết: 'You ___ ___ printed fifty copies; every attendee received the PDF yesterday.'",
        ["needn't have", "need not have"],
        "'needn't have + V3' = đã làm rồi nhưng hóa ra không cần thiết.",
        hint="needn't + trợ động từ hoàn thành (2 từ)",
    ),
    # Q4 — Unit 3: Impersonal Passive & Causative
    _mcq(
        "[B2 Final Q4 — Unit 3] Chọn cấu trúc Bị động Khách quan (Impersonal Passive) chuẩn xác nhất: 'The new battery design ___ reduce charging times by nearly half.'",
        ["is reported to", "is reporting to", "reported to", "is reported that"],
        "is reported to",
        "Cấu trúc Impersonal Passive nâng cao: 'Subject + is/are + reported/believed/expected + to + V-bare'.",
        "grammar_practice",
    ),
    # Q5 — Unit 4: Reporting Verbs Patterns
    _mcq(
        "[B2 Final Q5 — Unit 4] Chọn dạng động từ đúng sau động từ tường thuật 'accuse': 'Consumer advocates accused the platform ___ user preferences without explicit consent.'",
        ["of tracking", "to track", "for tracking", "that it tracked"],
        "of tracking",
        "Cấu trúc chuẩn: 'accuse somebody of + V-ing'.",
        "grammar_practice",
    ),
    # Q6 — Unit 5: Mixed Conditionals (Past -> Present)
    _mcq(
        "[B2 Final Q6 — Unit 5] Chọn câu Điều kiện Hỗn hợp (nguyên nhân quá khứ -> hệ quả hiện tại) chuẩn xác: 'If the municipality ___ in flood barriers twenty years ago, coastal homes wouldn't face such severe insurance rates today.'",
        ["had invested", "invested", "would invest", "has invested"],
        "had invested",
        "Điều kiện hỗn hợp (Type 3 + Type 2): 'If + Past Perfect (had + V3), S + would/wouldn't + V-bare (today)'.",
        "grammar_practice",
    ),
    # Q7 — Unit 6: Wish / If only (Past Regret)
    _fill(
        "[B2 Final Q7 — Unit 6] Chia động từ trong ngoặc để diễn tả sự tiếc nuối về quá khứ: 'If only we ___ (consult) local residents before finalizing the bus route last year.'",
        ["had consulted"],
        "'If only + Past Perfect (had + V3)' diễn tả sự tiếc nuối về một việc đã không xảy ra trong quá khứ.",
        hint="Past Perfect của 'consult'",
    ),
    # Q8 — Unit 7: Negotiation & Modals of Expectation
    _order(
        "[B2 Final Q8 — Unit 7] Sắp xếp các cụm thành câu đề xuất thương lượng ngoại giao chuẩn B2:",
        ["We would be", "prepared to", "extend the warranty", "provided that", "the order volume", "increases by 20%."],
        "Cấu trúc thương lượng có điều kiện 'be prepared to + V + provided that + Clause' rất lịch sự và chặt chẽ.",
    ),
    # Q9 — Unit 8: Non-defining Relative Clause with Preposition
    _mcq(
        "[B2 Final Q9 — Unit 8] Chọn đại từ quan hệ trang trọng đứng sau giới từ: 'The audit uncovered three compliance gaps, none of ___ had been disclosed in the quarterly briefing.'",
        ["which", "that", "who", "what"],
        "which",
        "Sau giới từ ('none of ___') chỉ vật trong mệnh đề quan hệ không xác định chỉ dùng 'which' (KHÔNG bao giờ dùng 'that').",
        "grammar_practice",
    ),
    # Q10 — Unit 9: Concession & Vocabulary Precision
    _mcq(
        "[B2 Final Q10 — Unit 9] Chọn cặp từ hoàn chỉnh đúng ngữ pháp và ngữ nghĩa học thuật: '___ the findings are preliminary, they strongly ___ the earlier clinical observations.'",
        [
            "Although / corroborate",
            "Despite / corroborate",
            "Although / collaborate",
            "Albeit / collaborate",
        ],
        "Although / corroborate",
        "Vế 1 có mệnh đề đầy đủ ('the findings are preliminary') -> cần liên từ 'Although'; vế 2 cần động từ 'corroborate' (xác nhận thêm bằng chứng), không phải 'collaborate' (hợp tác).",
        "vocabulary_practice",
    ),
    # Q11 — Unit 10: Participle Clauses & Dangling Modifier Check
    _tf(
        "[B2 Final Q11 — Unit 10] Đúng hay Sai: Câu 'Having synthesized feedback from twelve regional offices, the leadership team issued a pragmatic transition roadmap.' hoàn toàn chuẩn ngữ pháp B2 và không mắc lỗi chủ ngữ treo.",
        True,
        "Đúng — chủ ngữ 'the leadership team' khớp chính xác với hành động 'Having synthesized...', kết hợp chính xác từ vựng học thuật 'synthesize' và 'pragmatic'.",
    ),
    # Q12 — Integrated B2 Reading Comprehension
    _mcq(
        "[B2 Final Q12 — Đọc hiểu Tổng hợp] Đọc đoạn ngắn sau và chọn nhận định đúng nhất: 'Even though automated customer portals resolve routine inquiries in seconds, complex billing disputes still require empathetic human specialists. Rather than replacing support staff outright, forward-looking firms tend to redeploy experienced agents to high-stakes cases, achieving both faster response times and stronger client loyalty.' — Ý chính của đoạn văn là gì?",
        [
            "Doanh nghiệp nên kết hợp cổng tự động cho yêu cầu đơn giản với nhân sự giàu kinh nghiệm cho các vụ việc phức tạp thay vì thay thế hoàn toàn con người.",
            "Các cổng hỗ trợ tự động hóa luôn xử lý tranh chấp hóa đơn phức tạp nhanh chóng và thấu cảm hơn hẳn nhân viên con người.",
            "Các công ty tiên tiến đã loại bỏ hoàn toàn hệ thống hỗ trợ tự động để giữ lòng trung thành khách hàng.",
            "Nhân viên chăm sóc khách hàng giàu kinh nghiệm không cần điều chuyển sang các hồ sơ phức tạp dù công nghệ tự động hóa thay đổi.",
        ],
        "Doanh nghiệp nên kết hợp cổng tự động cho yêu cầu đơn giản với nhân sự giàu kinh nghiệm cho các vụ việc phức tạp thay vì thay thế hoàn toàn con người.",
        "Đoạn văn dùng cấu trúc nhượng bộ ('Even though...') và giải pháp kết hợp ('Rather than replacing... tend to redeploy...') để chỉ ra giá trị của mô hình phối hợp người – máy.",
        "reading_comprehension",
    ),
]
