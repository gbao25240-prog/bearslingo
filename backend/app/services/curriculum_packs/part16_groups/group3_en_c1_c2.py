"""Group 3: English CEFR C1 & C2 Core Curriculum Expansion."""

from __future__ import annotations

from app.services.curriculum_packs.part16_groups.helpers import (
    fill,
    grammar,
    lesson,
    match_ex,
    mcq,
    order_ex,
    tf,
    vocab,
)

GROUP3_EN_C1_C2: dict[str, dict] = {
    "en-c1-nuanced-discourse": {
        "modules": [
            {
                "title": "Chương 2: Câu chẻ, Phân từ rút gọn & Sắc thái Học thuật (Hedging)",
                "description": "Kiểm soát trọng tâm thông tin bằng Cleft Sentences, Participle Clauses và ngôn ngữ thận trọng học thuật (Hedging).",
                "objectives": ["Dùng It-cleft và Wh-cleft để nhấn mạnh thông tin", "Rút gọn mệnh đề bằng phân từ hiện tại/quá khứ mà tránh lỗi dangling participle"],
                "units": [
                    {
                        "title": "Unit 2.1: Cleft Sentences & Participle Clauses",
                        "description": "Tối ưu hóa độ súc tích và nhấn mạnh trong bài thuyết trình và báo cáo C1.",
                        "lessons": [
                            lesson(
                                "en-c1-l01-cleft-sentences-emphasis",
                                "Câu chẻ (It-cleft & What-cleft) để nhấn mạnh trọng tâm",
                                "grammar",
                                "Sử dụng linh hoạt cấu trúc 'It is/was ... that/who' và 'What ... is' để điều hướng sự chú ý của người đọc/nghe.",
                                {
                                    "vocabulary": [
                                        vocab("catalyst", "/ˈkætəlɪst/", "noun", "chất xúc tác, động lực thúc đẩy", "What truly acted as a catalyst was open data sharing.", "Điều thực sự đóng vai trò chất xúc tác là việc chia sẻ dữ liệu mở."),
                                        vocab("underscores", "/ˌʌndəˈskɔːz/", "verb", "nhấn mạnh, làm nổi bật", "This finding underscores the need for early intervention.", "Phát hiện này nhấn mạnh nhu cầu can thiệp sớm."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "It-cleft & What-cleft Sentences",
                                            "It + is/was + [focus] + that/who + clause | What + S + V + is/was + [focus]",
                                            "Dùng trong tranh luận, thuyết trình và viết học thuật để làm nổi bật nguyên nhân, thời điểm hoặc giải pháp cốt lõi.",
                                            ["It was poor communication, rather than budget cuts, that stalled the launch.", "What learners need most at C1 is authentic exposure to nuance."],
                                            ["Sai: What I need it is clarity → Đúng: What I need is clarity."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn câu chẻ (Wh-cleft) đúng ngữ pháp và tự nhiên nhất:", ["What the audit revealed it was a billing gap.", "What the audit revealed was a systemic billing gap.", "What did the audit reveal was a billing gap.", "That the audit revealed was a billing gap."], "What the audit revealed was a systemic billing gap.", "Mệnh đề danh ngữ 'What the audit revealed' đóng vai trò chủ ngữ, không lặp đại từ 'it'.", "grammar_practice"),
                                    order_ex("Sắp xếp câu chẻ nhấn mạnh:", ["that", "It was", "the delay", "triggered", "the review", "."], ["It was", "the delay", "that", "triggered", "the review", "."], "Cấu trúc It-cleft: It was + [trọng tâm] + that + động từ."),
                                    fill("______ truly distinguishes this proposal is its measurable timeline. (What / Which)", ["What", "what"], "Dùng 'What' (= The thing that) mở đầu câu chẻ Wh-cleft.", "W..."),
                                ],
                            ),
                            lesson(
                                "en-c1-l02-participle-clauses-hedging",
                                "Mệnh đề phân từ (Participle Clauses) & Hedging Học thuật",
                                "writing",
                                "Rút gọn mệnh đề trạng ngữ bằng V-ing/V3 đồng chủ ngữ và dùng hedging để diễn đạt nhận định khoa học chuẩn xác.",
                                {
                                    "vocabulary": [
                                        vocab("plausible", "/ˈplɔːzəbl/", "adjective", "hợp lý, có cơ sở", "A more plausible explanation involves seasonal demand.", "Một cách giải thích hợp lý hơn liên quan đến nhu cầu theo mùa."),
                                        vocab("preliminary", "/prɪˈlɪmɪnəri/", "adjective", "sơ bộ, bước đầu", "Preliminary evidence suggests a moderate correlation.", "Bằng chứng sơ bộ gợi ý một mối tương quan vừa phải."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Participle Clauses & Academic Hedging",
                                            "V-ing / V3 / Having + V3, S + V (bắt buộc cùng chủ ngữ) | Hedging: tends to, appears to, suggests that, is likely to",
                                            "Mệnh đề phân từ tạo văn phong súc tích; Hedging tránh khái quát hóa cực đoan trong báo cáo nghiên cứu.",
                                            ["Having reviewed the transcripts, the committee issued three recommendations.", "The data appear to indicate a gradual shift in commuter habits."],
                                            ["Sai (Dangling participle): Walking through the gallery, the paintings amazed me → Đúng: Walking through the gallery, I was amazed by the paintings."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn câu KHÔNG mắc lỗi phân từ treo (dangling participle):", ["Having analyzed the dataset, a clear pattern emerged.", "Having analyzed the dataset, the researchers identified a clear pattern.", "Driving along the coast, the sunset looked breathtaking.", "Written in 1980, the author revised the book."], "Having analyzed the dataset, the researchers identified a clear pattern.", "Chủ ngữ của mệnh đề chính ('the researchers') phải là người thực hiện hành động 'Having analyzed'.", "grammar_practice"),
                                    mcq("Câu nào sử dụng academic hedging phù hợp nhất cho báo cáo nghiên cứu?", ["Remote learning always destroys student focus.", "Remote learning may reduce sustained focus among younger learners.", "Remote learning obviously ruins every classroom.", "Everybody knows remote learning fails."], "Remote learning may reduce sustained focus among younger learners.", "Dùng 'may' và giới hạn phạm vi 'among younger learners' giúp nhận định khách quan, có kiểm chứng.", "multiple_choice"),
                                    fill("______ (Design) for low-bandwidth regions, the platform loads in under two seconds.", ["Designed"], "Nghĩa bị động ('Được thiết kế cho...') nên dùng quá khứ phân từ 'Designed'.", "D..."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 C1] ___ by rising energy costs, several manufacturers accelerated automation.", ["Prompting", "Prompted", "Having prompt", "To prompting"], "Prompted", "Nghĩa bị động ('Bị thúc đẩy bởi...') và đồng chủ ngữ 'several manufacturers' → 'Prompted'."),
                    mcq("[Kiểm tra Chương 2 C1] ___ makes the policy viable is its phased rollout.", ["That", "What", "Which", "Who"], "What", "Câu chẻ Wh-cleft: 'What makes ... is ...'."),
                ],
            },
            {
                "title": "Chương 3: Danh từ hóa (Nominalization) & Diễn ngôn Chuyên môn",
                "description": "Chuyển đổi mệnh đề động từ sang cụm danh từ học thuật để tăng mật độ thông tin trong báo cáo và tổng hợp.",
                "objectives": ["Áp dụng Nominalization hợp lý mà không làm câu nặng nề", "Đọc hiểu hàm ý và giọng điệu tác giả trong bài bình luận chuyên sâu"],
                "units": [
                    {
                        "title": "Unit 3.1: Nominalization & Implicit Meaning",
                        "description": "Tổng hợp thông tin học thuật và nhận diện lập trường tác giả.",
                        "lessons": [
                            lesson(
                                "en-c1-l03-nominalization-cohesion",
                                "Danh từ hóa (Nominalization) & Liên kết Văn bản C1",
                                "reading",
                                "Biến đổi động từ/tính từ sang cụm danh từ học thuật để liên kết mạch lập luận giữa các đoạn văn.",
                                {
                                    "vocabulary": [
                                        vocab("implementation", "/ˌɪmplɪmenˈteɪʃn/", "noun", "sự triển khai thực thi", "Rapid implementation required cross-team alignment.", "Việc triển khai nhanh đòi hỏi sự đồng bộ liên nhóm."),
                                        vocab("mitigate", "/ˈmɪtɪɡeɪt/", "verb", "giảm nhẹ (rủi ro/tác động)", "Early audits help mitigate compliance risks.", "Kiểm toán sớm giúp giảm nhẹ rủi ro tuân thủ."),
                                    ],
                                    "reading": {
                                        "passage": "While the rapid proliferation of generative tools has streamlined routine drafting, its broader pedagogical impact remains contested. Rather than treating automation as a substitute for foundational mastery, educators increasingly advocate structured integration that preserves analytical rigor.",
                                        "translation_hint": "Dù sự lan rộng nhanh của công cụ tạo sinh giúp tinh gọn việc soạn thảo thường lệ, tác động sư phạm sâu rộng hơn vẫn còn tranh luận; các nhà giáo dục ủng hộ tích hợp có cấu trúc để giữ vững tính chặt chẽ phân tích.",
                                    },
                                },
                                [
                                    mcq("Từ 'contested' trong đoạn văn trên gần nghĩa nhất với:", ["universally accepted", "actively debated", "completely abandoned", "legally banned"], "actively debated", "'remains contested' = vẫn đang được tranh luận/chưa ngã ngũ.", "reading_comprehension"),
                                    mcq("Câu nào danh từ hóa tự nhiên và chuẩn học thuật nhất từ 'The team failed to verify the figures, which delayed approval'?", ["The team's failure to verify the figures delayed approval.", "The failing of team verify figures made delay.", "Verification failure of team was delay.", "Because failing to verify, approval was delayed."], "The team's failure to verify the figures delayed approval.", "Chuyển 'failed to verify' → cụm danh từ gọn 'The team's failure to verify' làm chủ ngữ.", "grammar_practice"),
                                    fill("Targeted training can help ______ (giảm nhẹ) operational errors during migration.", ["mitigate"], "'mitigate' là động từ học thuật chuẩn cho việc giảm nhẹ rủi ro/lỗi.", "m..."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 3 C1] Seldom ___ such a transparent synthesis of competing viewpoints.", ["we encounter", "do we encounter", "we have encountered", "did we encountered"], "do we encounter", "Đảo ngữ phủ định với 'Seldom' ở đầu câu: Seldom + trợ động từ + S + V."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final English C1] Under no circumstances ___ confidential learner records be shared externally.", ["should", "they should", "will they", "must they to"], "should", "Cụm phủ định 'Under no circumstances' đứng đầu câu bắt buộc đảo trợ động từ 'should' lên trước chủ ngữ."),
            mcq("[Final English C1] ___ thoroughly reviewed by legal counsel, the agreement was finally ratified.", ["Having been", "Having", "Being have", "Been"], "Having been", "Phân từ hoàn thành bị động ('Sau khi đã được rà soát kỹ lưỡng...'): Having been + V3."),
        ],
    },
    "en-c2-rhetoric-precision": {
        "modules": [
            {
                "title": "Chương 2: Tu từ học, Lược bỏ (Ellipsis) & Kiểm soát Sắc thái C2",
                "description": "Tinh chỉnh văn phong bậc tinh thông thông qua đảo ngữ điều kiện, lược bỏ ngữ pháp, và biên tập sắc thái từ vựng.",
                "objectives": ["Vận dụng đảo ngữ câu điều kiện (Had/Were/Should) trong văn bản chính sách", "Sử dụng Ellipsis & Substitution tránh lặp từ tự nhiên như người bản xứ"],
                "units": [
                    {
                        "title": "Unit 2.1: Inverted Conditionals & Ellipsis/Substitution",
                        "description": "Nâng cao độ trang trọng, nhịp điệu và tính kinh tế của câu chữ bậc C2.",
                        "lessons": [
                            lesson(
                                "en-c2-l01-inverted-conditionals",
                                "Đảo ngữ Câu điều kiện Trang trọng (Should / Were / Had)",
                                "grammar",
                                "Thay thế mệnh đề 'If' bằng đảo ngữ 'Should / Were ... to / Had' trong hợp đồng, văn bản chính sách và hùng biện.",
                                {
                                    "vocabulary": [
                                        vocab("stipulate", "/ˈstɪpjuleɪt/", "verb", "quy định rõ (trong điều khoản)", "Should the terms stipulate a notice period, both parties must comply.", "Nếu điều khoản quy định thời hạn báo trước, hai bên phải tuân thủ."),
                                        vocab("unforeseen", "/ˌʌnfɔːˈsiːn/", "adjective", "không lường trước được", "Were unforeseen disruptions to occur, contingency funds would activate.", "Nếu xảy ra gián đoạn ngoài dự kiến, quỹ dự phòng sẽ được kích hoạt."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Formal Conditional Inversion",
                                            "Type 1: Should + S + V | Type 2: Were + S + to V | Type 3: Had + S + V3 (phủ định: Had + S + not + V3, KHÔNG rút gọn 'Hadn't S')",
                                            "Tạo sắc thái trang trọng, súc tích cao trong văn bản pháp lý, học thuật và diễn văn.",
                                            ["Should any discrepancy arise, please notify the audit office immediately.", "Had the board not intervened, the deficit would have widened."],
                                            ["Sai: Hadn't they acted quickly... → Đúng: Had they not acted quickly..."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn câu đảo ngữ điều kiện loại 3 phủ định chuẩn bậc C2:", ["Hadn't the regulator intervened, the crisis would have deepened.", "Had the regulator not intervened, the crisis would have deepened.", "If had the regulator not intervened, the crisis would have deepened.", "Did the regulator not intervene, the crisis would have deepened."], "Had the regulator not intervened, the crisis would have deepened.", "Trong đảo ngữ điều kiện phủ định, KHÔNG viết tắt 'Hadn't' lên đầu câu; đặt 'not' sau chủ ngữ.", "grammar_practice"),
                                    mcq("___ further funding to become available, the institute would expand its rural archive.", ["Should", "Were", "Had", "Would"], "Were", "Cấu trúc đảo ngữ loại 2: 'Were + S + to V' (= If further funding became available).", "grammar_practice"),
                                    fill("______ any technical fault occur during testing, log the exact timestamp.", ["Should", "should"], "Đảo ngữ điều kiện loại 1 trang trọng: 'Should + S + V(bare)'.", "S..."),
                                ],
                            ),
                            lesson(
                                "en-c2-l02-rhetorical-editing-precision",
                                "Biên tập Sắc thái (Register Precision) & Phản biện Học thuật",
                                "writing",
                                "Phát hiện sự lệch thanh ghi (register mismatch), lược bỏ dư thừa (wordiness) và tinh chỉnh lập luận bậc C2.",
                                {
                                    "vocabulary": [
                                        vocab("untenable", "/ʌnˈtenəbl/", "adjective", "không thể đứng vững (lập luận/vị thế)", "Once the baseline data were corrected, the original hypothesis became untenable.", "Khi dữ liệu gốc được hiệu chỉnh, giả thuyết ban đầu không còn đứng vững."),
                                        vocab("nuanced", "/ˈnjuːɑːnst/", "adjective", "tinh tế, nhiều sắc thái", "A nuanced appraisal distinguishes correlation from causation.", "Một đánh giá tinh tế phân biệt rõ tương quan với nhân quả."),
                                    ],
                                    "writing": {
                                        "prompt": "Biên tập đoạn văn dài dòng thành 2 câu C2 súc tích, giữ nguyên đủ ý lập luận và sắc thái học thuật.",
                                        "instructions": "Loại bỏ cụm từ rườm rà ('due to the fact that', 'in order to be able to'), sử dụng danh từ hóa hoặc mệnh đề phân từ.",
                                        "sample_answer": "Given the persistent mismatch between curriculum pacing and assessment rigor, incremental adjustments have proved insufficient. Only through coherent alignment across pedagogy, feedback, and evaluation can durable proficiency be achieved.",
                                        "rubric": ["Loại bỏ 100% từ thừa", "Kiểm soát thanh ghi trang trọng nhất quán", "Vận dụng chính xác đảo ngữ/câu phức"],
                                    },
                                },
                                [
                                    mcq("Chọn phương án biên tập súc tích và chuẩn sắc thái C2 nhất thay cho 'Due to the fact that the evidence was super weak, the theory totally fell apart':", ["Because the evidence was super weak, the theory fell apart.", "Given the paucity of corroborating evidence, the hypothesis proved untenable.", "The evidence was weak so the theory broke down a lot.", "Due to weak evidence, the theory was not good."], "Given the paucity of corroborating evidence, the hypothesis proved untenable.", "Chuyển đổi chính xác từ văn nói suồng sã sang thanh ghi học thuật tinh chuẩn C2.", "multiple_choice"),
                                    match_ex("Nối cấu trúc C2 với chức năng tu từ:", {"Had we known...": "Điều kiện loại 3 đảo ngữ", "It is vital that he attend": "Mandative Subjunctive", "Never before have we...": "Đảo ngữ phủ định nhấn mạnh", "Were it to fail...": "Giả định loại 2 trang trọng"}, "Nhận diện chuẩn xác 4 cấu trúc trụ cột của tiếng Anh C2."),
                                    tf("Đúng hay Sai: Trong câu 'The committee recommended that the clause be amended', dạng động từ 'be' là chuẩn của Mandative Subjunctive.", "The committee recommended that the clause be amended.", True, "Đúng — Mandative Subjunctive luôn dùng nguyên mẫu không chia ('be') cho cả chủ động và bị động."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 C2] Had the oversight committee ___ earlier, the discrepancy would have been contained.", ["not been alerted", "been alerted", "alerted", "be alerted"], "been alerted", "Nghĩa bị động đảo ngữ loại 3: Had + S + been + V3."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final English C2] Little ___ that the pilot study would reshape national assessment policy.", ["the authors realized", "did the authors realize", "realized the authors", "have the authors realize"], "did the authors realize", "'Little' mang nghĩa phủ định đứng đầu câu kéo theo đảo ngữ: Little + did + S + V(bare)."),
            mcq("[Final English C2] The charter stipulates that every member state ___ annual compliance metrics.", ["submits", "submit", "submitted", "submitting"], "submit", "Mandative Subjunctive sau 'stipulates that' dùng nguyên mẫu không -s: 'submit'."),
        ],
    },
}
