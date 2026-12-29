"""Group 6: Korean TOPIK (Levels 1-6) Core Curriculum Expansion (aligned with NIIED TOPIK & KSIF)."""

from __future__ import annotations

from app.services.curriculum_packs.part16_groups.helpers import (
    fill,
    grammar,
    lesson,
    match_ex,
    mcq,
    tf,
    vocab,
)

GROUP6_KO_TOPIK: dict[str, dict] = {
    "ko-topik1-starter": {
        "modules": [
            {
                "title": "Chương 2: Đuôi câu lịch sự -아요/어요 & Trợ từ Địa điểm 에/에서 (TOPIK 1)",
                "description": "Chia đúng đuôi câu thân mật lịch sự -아요/어요 và phân biệt trợ từ 에 (đích đến/tồn tại) với 에서 (nơi thực hiện hành động).",
                "objectives": ["Chia chuẩn quy tắc nguyên âm dương (ㅏ/ㅗ → 아요) và nguyên âm âm (→ 어요), 하다 → 해요", "Phân biệt 에 vs 에서 trong câu giao tiếp hằng ngày"],
                "units": [
                    {
                        "title": "Unit 2.1: Chia -아요/어요 & Phân biệt 에/에서",
                        "description": "Xương sống ngữ pháp TOPIK I Level 1.",
                        "lessons": [
                            lesson(
                                "ko-topik1-l01-ayo-eoyo-e-eseo",
                                "Đuôi câu -아요/어요 & Phân biệt trợ từ 에 / 에서",
                                "grammar",
                                "Chia động từ/tính từ ở thì hiện tại lịch sự và chọn đúng trợ từ địa điểm 에 hay 에서.",
                                {
                                    "vocabulary": [
                                        vocab("도서관", "doseogwan", "noun", "thư viện", "도서관에서 한국어를 공부해요.", "Tôi học tiếng Hàn ở thư viện."),
                                        vocab("시장", "sijang", "noun", "chợ", "주말에 시장에 가요.", "Cuối tuần tôi đi chợ."),
                                        vocab("마시다", "masida", "verb", "uống", "카페에서 커피를 마셔요.", "Tôi uống cà phê ở quán."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Phân biệt 에 và 에서 (TOPIK 1)",
                                            "N + 에 + 가다/오다/있다/없다 | N + 에서 + động từ hành động (먹다, 공부하다, 일하다)",
                                            "Giống に vs で trong tiếng Nhật: nơi diễn ra hành động dùng 에서; đích đến hoặc vị trí tồn tại dùng 에.",
                                            ["집에 있어요. (Ở nhà)", "식당에서 비빔밥을 먹어요. (Ăn cơm trộn ở nhà hàng)"],
                                            ["Sai: 카페에 커피를 마셔요 → Đúng: 카페에서 커피를 마셔요."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn trợ từ địa điểm đúng: '회사___ 한국어를 배워요.' (Học tiếng Hàn ở công ty)", ["에", "에서", "을", "는"], "에서", "Hành động học (배우다) diễn ra tại công ty nên dùng 에서.", "grammar_practice"),
                                    mcq("Chia động từ 먹다 (ăn) sang đuôi -아요/어요:", ["먹아요", "먹어요", "먹해요", "먹예요"], "먹어요", "Gốc động từ 먹 có nguyên âm ㅓ (không phải ㅏ/ㅗ) nên cộng với 어요 → 먹어요.", "grammar_practice"),
                                    fill("저는 매일 아침 공원______ 운동해요. (tại công viên)", ["에서"], "Hành động tập thể dục (운동하다) diễn ra tại công viên dùng 에서.", "eseo"),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 TOPIK 1] Chọn câu đúng hoàn toàn:", ["학교에서 가요.", "식당에 점심을 먹어요.", "도서관에서 책을 읽어요.", "집에서 있어요."], "도서관에서 책을 읽어요.", "Hành động đọc sách tại thư viện dùng 에서; đi/tồn tại dùng 에."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final TOPIK 1] 내일 친구하고 영화관___ 가요.", ["에서", "에", "을", "이"], "에", "Động từ di chuyển đích đến 가다 đi với trợ từ 에."),
        ],
    },
    "ko-topik2-past-reasons": {
        "modules": [
            {
                "title": "Chương 2: Liên kết Nguyên nhân (-아/어서 vs -(으)니까) & Tương lai (TOPIK 2)",
                "description": "Phân biệt chuẩn xác hai mẫu nguyên nhân hay thi nhất TOPIK I Cấp 2 và diễn đạt kế hoạch tương lai -(으)ㄹ 거예요.",
                "objectives": ["Phân biệt -아/어서 (không dùng với câu mệnh lệnh/rủ rê) với -(으)니까 (dùng được với -(으)세요 / -(으)ㅂ시다)", "Chia chính xác thì tương lai -(으)ㄹ 거예요"],
                "units": [
                    {
                        "title": "Unit 2.1: -아/어서 vs -(으)니까 trong giao tiếp thực tế",
                        "description": "Tránh lỗi ngữ pháp phổ biến nhất khi thi TOPIK I.",
                        "lessons": [
                            lesson(
                                "ko-topik2-l01-eoseo-vs-nikka",
                                "Phân biệt -아/어서 và -(으)니까 khi đưa đề nghị / lời khuyên",
                                "grammar",
                                "Sử dụng đúng -(으)니까 trước câu mệnh lệnh -(으)세요 và câu rủ rê -(으)ㅂ시다.",
                                {
                                    "vocabulary": [
                                        vocab("우산", "usan", "noun", "cái ô (dù)", "비가 오니까 우산을 가져가세요.", "Vì trời mưa nên hãy mang theo ô nhé."),
                                        vocab("늦다", "neutda", "verb", "trễ, muộn", "길이 막혀서 조금 늦었어요.", "Vì tắc đường nên tôi hơi muộn."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Quy tắc vàng -아/어서 vs -(으)니까",
                                            "-아/어서: KHÔNG chia quá khứ phía trước & KHÔNG đi với câu mệnh lệnh/rủ rê | -(으)니까: DÙNG ĐƯỢC với -(으)세요, -(으)ㅂ시다",
                                            "Khi vế sau là lời khuyên, yêu cầu hoặc rủ rê, bắt buộc chọn -(으)니까.",
                                            ["날씨가 추우니까 따뜻한 옷을 입으세요.", "배가 아파서 병원에 갔어요."],
                                            ["Sai: 비가 와서 우산을 쓰세요 → Đúng: 비가 오니까 우산을 쓰세요."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn ngữ pháp đúng trước câu mệnh lệnh -(으)세요: '시간이 없___ 빨리 택시를 탑시다.'", ["어서", "으니까", "지만", "고"], "으니까", "Vế sau là câu rủ rê -(으)ㅂ시다 ('chúng ta hãy đi taxi nhanh lên') nên bắt buộc dùng -(으)니까.", "grammar_practice"),
                                    mcq("Chọn câu chia đúng với -아/어서:", ["어제 피곤했어서 일찍 잤어요.", "어제 피곤해서 일찍 잤어요.", "어제 피곤하니까 일찍 잤어요 (văn nói chào hỏi).", "어제 피곤해서 일찍 자세요."], "어제 피곤해서 일찍 잤어요.", "Trước -아/어서 không chia quá khứ -았/었- ('피곤했어서' là sai).", "grammar_practice"),
                                    tf("Đúng hay Sai: Với lời chào cảm ơn/xin lỗi (만나서 반가워요 / 늦어서 죄송해요), tiếng Hàn luôn dùng -아/어서.", "늦어서 죄송해요", True, "Đúng — cảm ơn/xin lỗi luôn cố định dùng -아/어서."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 TOPIK 2] 내일 시험이 있___ 오늘 밤에 일찍 주무세요.", ["어서", "으니까", "지만", "거나"], "으니까", "Vế sau là câu mệnh lệnh lịch sự -(으)세요 nên dùng -(으)니까."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final TOPIK 2] 이번 주말에 가족하고 제주도에 ___.", ["갈 거예요", "갔을 거예요", "가서요", "가니까요"], "갈 거예요", "Kế hoạch tương lai 'cuối tuần này sẽ đi Jeju' dùng -(으)ㄹ 거예요 (가다 → 갈 거예요)."),
        ],
    },
    "ko-topik3-indirect-speech": {
        "modules": [
            {
                "title": "Chương 2: Câu gián tiếp (-다고 / -(으)라고 / -자고) & Văn viết -다 (TOPIK 3)",
                "description": "Chuyển đổi chính xác 4 loại câu trích dẫn gián tiếp và bước đầu làm quen văn viết trung lập -ㄴ/는다 cho TOPIK II.",
                "objectives": ["Phân biệt đuôi gián tiếp cho câu trần thuật, nghi vấn, mệnh lệnh và rủ rê", "Đọc hiểu thông báo và đoạn văn TOPIK II cấp 3"],
                "units": [
                    {
                        "title": "Unit 2.1: Hệ thống Trích dẫn Gián tiếp (간접화법)",
                        "description": "Nền tảng đọc hiểu và viết câu 51–52 trong đề TOPIK II.",
                        "lessons": [
                            lesson(
                                "ko-topik3-l01-indirect-quotation-4types",
                                "4 Dạng Câu Trích dẫn Gián tiếp (-다고, -냐고, -(으)라고, -자고)",
                                "grammar",
                                "Thuật lại chính xác lời kể, câu hỏi, yêu cầu và lời rủ rê của người khác.",
                                {
                                    "vocabulary": [
                                        vocab("전하다", "jeonhada", "verb", "chuyển lời, truyền đạt", "민수 씨가 내일 못 온다고 전해 달래요.", "Minsu nhờ chuyển lời là ngày mai anh ấy không đến được."),
                                        vocab("제안하다", "jeanhada", "verb", "đề xuất", "팀장님이 회의를 연기하자고 제안했어요.", "Trưởng nhóm đã đề xuất hoãn cuộc họp."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "4 Dạng Gián tiếp TOPIK 3",
                                            "Kể: -ㄴ/는다고 하다 (động từ) / -다고 하다 (tính từ) | Hỏi: -(으)냐고 하다 | Mệnh lệnh: -(으)라고 하다 | Rủ rê: -자고 하다",
                                            "Chú ý chia đúng hiện tại của động từ (-ㄴ/는다고) khác với tính từ (-다고).",
                                            ["친구가 한국 음식이 맛있다고 했어요.", "선생님이 숙제를 꼭 내라고 하셨어요."],
                                            ["Sai: 친구가 지금 간다고 → Đúng (가다 → 간다고); Sai: 바쁜다고 → Đúng: 바쁘다고 (tính từ không thêm ㄴ)."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Thuật lại lời rủ rê của bạn '같이 점심을 먹읍시다' ('Hãy cùng ăn trưa'):", ["친구가 같이 점심을 먹는다고 했어요.", "친구가 같이 점심을 먹으라고 했어요.", "친구가 같이 점심을 먹자고 했어요.", "친구가 같이 점심을 먹냐고 했어요."], "친구가 같이 점심을 먹자고 했어요.", "Câu rủ rê (-읍시다) chuyển sang gián tiếp dùng -자고 하다.", "grammar_practice"),
                                    mcq("Thuật lại lời yêu cầu '여기에 앉으세요' ('Hãy ngồi ở đây'):", ["여기에 앉자고 했어요.", "여기에 앉으라고 했어요.", "여기에 앉는다고 했어요.", "여기에 앉냐고 했어요."], "여기에 앉으라고 했어요.", "Câu mệnh lệnh/yêu cầu chuyển sang gián tiếp dùng -(으)라고 하다.", "grammar_practice"),
                                    match_ex("Nối loại câu gốc với đuôi trích dẫn gián tiếp đúng:", {"Trần thuật (tính từ)": "-다고 하다", "Câu hỏi": "-냐고 하다", "Mệnh lệnh": "-(으)라고 하다", "Rủ rê": "-자고 하다"}, "Hệ thống 4 đuôi gián tiếp bắt buộc nắm chắc ở TOPIK 3."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 TOPIK 3] 의사 선생님이 물을 많이 ___ 하셨어요.", ["마시라고", "마시자고", "마시냐고", "마신다고"], "마시라고", "Lời khuyên/chỉ định của bác sĩ ('hãy uống nhiều nước') dùng -(으)라고 하다."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final TOPIK 3] 수진 씨가 이번 주 금요일에 시간이 ___ 물어봤어요.", ["있냐고", "있으라고", "있자고", "있다고"], "있냐고", "Động từ tường thuật 물어보다 (hỏi) đi với đuôi câu hỏi gián tiếp -냐고."),
        ],
    },
    "ko-topik4-cause-contrast": {
        "modules": [
            {
                "title": "Chương 2: Viết Biểu đồ Câu 53 & Liên kết Văn viết TOPIK 4",
                "description": "Làm chủ từ vựng mô tả xu hướng biểu đồ (증가하다, 감소하다, 차지하다) và cấu trúc nguyên nhân/tương phản -(으)므로, -는 반면에.",
                "objectives": ["Viết mô tả số liệu biểu đồ theo chuẩn Câu 53 TOPIK II", "Dùng -는 반면에 (ngược lại) và -(으)므로 (vì vậy) đúng văn phong viết -다"],
                "units": [
                    {
                        "title": "Unit 2.1: Ngôn ngữ Biểu đồ & Văn viết Trung cấp TOPIK 4",
                        "description": "Chuẩn bị trực tiếp cho kỹ năng Đọc & Viết TOPIK II Cấp 4.",
                        "lessons": [
                            lesson(
                                "ko-topik4-l01-chart-writing-contrast",
                                "Mô tả Biểu đồ (TOPIK II Câu 53) & Cấu trúc -는 반면에",
                                "writing",
                                "Sử dụng động từ xu hướng và liên từ tương phản -는 반면에 bằng đuôi văn viết -다.",
                                {
                                    "vocabulary": [
                                        vocab("증가하다 / 감소하다", "jeunggahada / gamsohada", "verb", "tăng lên / giảm xuống", "온라인 학습자 수가 크게 증가했다.", "Số lượng người học trực tuyến đã tăng mạnh."),
                                        vocab("차지하다", "chajihada", "verb", "chiếm (tỷ lệ)", "20대가 전체의 45%를 차지했다.", "Nhóm tuổi 20 chiếm 45% tổng số."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "Văn viết -는 반면에 (Ngược lại / Trong khi)",
                                            "V + -는 반면에 | A + -(으)ㄴ 반면에",
                                            "Cực kỳ hữu ích trong Câu 53 TOPIK II khi so sánh hai nhóm số liệu trái ngược nhau.",
                                            ["종이책 판매량은 줄어든 반면에 전자책 이용자는 꾸준히 늘었다."],
                                            ["Sai: Viết đuôi -아요/어요 trong bài Câu 53 → Đúng: Luôn viết đuôi -ㄴ/는다 / -았/었다."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Chọn động từ mô tả đúng cho 'Nhóm sinh viên chiếm 60% tổng số người tham gia':", ["증가했다", "감소했다", "차지했다", "연기했다"], "차지했다", "Động từ chuẩn đi với tỷ lệ phần trăm (%) trong TOPIK II là 차지하다.", "vocabulary_practice"),
                                    mcq("Điền liên từ tương phản đúng trong bài phân tích biểu đồ: '대도시 인구는 늘어난 ___ 농촌 인구는 감소했다.'", ["반면에", "덕분에", "때문에", "듯이"], "반면에", "Hai xu hướng ngược chiều (tăng ↔ giảm) nối bằng -(으)ㄴ/는 반면에.", "grammar_practice"),
                                    tf("Đúng hay Sai: Trong bài viết Câu 53 & 54 TOPIK II, phải thống nhất dùng thể văn viết trang trọng (-ㄴ/는다, -았다/었다) thay vì -아요/어요.", "TOPIK II Writing uses -다 style.", True, "Đúng — đây là tiêu chí chấm điểm bắt buộc của NIIED TOPIK II."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 TOPIK 4] 재택근무는 출퇴근 시간을 줄여 주는 ___ 소통이 어려워질 수 있다.", ["반면에", "까닭에", "바람에", "채로"], "반면에", "Nêu mặt ưu điểm và nhược điểm đối lập dùng -는 반면에."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final TOPIK 4] 최근 5년간 스마트폰 결제 비율이 30%에서 75%로 크게 ___.", ["증가했다", "차지했다", "감소했다", "포기했다"], "증가했다", "Từ 30% lên 75% là xu hướng tăng mạnh → 크게 증가했다."),
        ],
    },
    "ko-topik5-academic-writing": {
        "modules": [
            {
                "title": "Chương 2: Lập luận Nghị luận Câu 54 & Ngữ pháp Báo chí TOPIK 5",
                "description": "Vận dụng các cấu trúc học thuật đặc trưng TOPIK 5 (-기 마련이다, -(으)ㄹ 뿐만 아니라, -는 데에 그치지 않고) trong đọc báo và viết luận.",
                "objectives": ["Xây dựng luận điểm chặt chẽ với -기 마련이다 (tất yếu sẽ)", "Đọc hiểu bài bình luận kinh tế–xã hội TOPIK 5"],
                "units": [
                    {
                        "title": "Unit 2.1: Ngữ pháp Nghị luận Học thuật TOPIK 5",
                        "description": "Nâng cấp mạch lập luận từ mô tả (Cấp 4) lên phân tích xã hội (Cấp 5).",
                        "lessons": [
                            lesson(
                                "ko-topik5-l01-academic-argument-grammar",
                                "Cấu trúc Nghị luận: -기 마련이다 & -는 데에 그치지 않고",
                                "reading",
                                "Sử dụng cấu trúc quy luật tất yếu và mở rộng phạm vi lập luận trong văn nghị luận TOPIK 5.",
                                {
                                    "vocabulary": [
                                        vocab("기 마련이다", "gi maryeonida", "grammar", "tất yếu sẽ, đương nhiên sẽ", "무리한 계획은 실패하기 마련이다.", "Kế hoạch quá sức tất yếu sẽ thất bại."),
                                        vocab("그치지 않고", "geuchiji anko", "grammar", "không chỉ dừng lại ở... mà còn", "이 정책은 비용 절감에 그치지 않고 환경 보호에도 기여한다.", "Chính sách này không chỉ dừng ở tiết kiệm chi phí mà còn góp phần bảo vệ môi trường."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "-기 마련이다 (Quy luật tất yếu)",
                                            "V/A + -기 마련이다",
                                            "Dùng để khẳng định một hệ quả tự nhiên, khó tránh khỏi trong văn nghị luận TOPIK 5.",
                                            ["꾸준히 노력하면 언젠가 성과가 나타나기 마련이다."],
                                            ["Lưu ý: Không dùng với mệnh lệnh hoặc mong muốn cá nhân trực tiếp."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Điền cấu trúc hợp lý: '기초가 부족하면 고급 단계에서 한계에 부딪히___.'", ["기 마련이다", "는 척하다", "기 일쑤이다 (chỉ thói quen xấu lặp lại của cá nhân)", "을 뻔했다"], "기 마련이다", "Nêu quy luật tất yếu ('thiếu nền tảng thì lên cao cấp tất yếu gặp giới hạn') → -기 마련이다.", "grammar_practice"),
                                    mcq("Câu '독서는 지식 습득에 그치지 않고 사고력 향상으로 이어진다' có nghĩa là:", ["Đọc sách chỉ để thu nạp kiến thức", "Đọc sách không chỉ dừng ở thu nạp kiến thức mà còn nâng cao tư duy", "Đọc sách làm gián đoạn tư duy", "Đọc sách không giúp ích cho kiến thức"], "Đọc sách không chỉ dừng ở thu nạp kiến thức mà còn nâng cao tư duy", "N에 그치지 않고 = không chỉ dừng lại ở N mà còn tiến xa hơn.", "reading_comprehension"),
                                    fill("기술 발전은 편리함을 가져다줄 뿐만 ______ 새로운 윤리 문제도 제기한다.", ["아니라"], "Cặp cố định 'không những... mà còn...': -(으)ㄹ 뿐만 아니라.", "anira"),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 TOPIK 5] 지나친 경쟁은 단기 효율을 높일 수는 있으나 결국 신뢰를 약화시키___.", ["기 마련이다", "고자 한다", "는 법이 없다", "는 탓이다"], "기 마련이다", "Khẳng định hệ quả tất yếu trong bài luận xã hội: -기 마련이다."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final TOPIK 5] 이번 연구는 현황 분석에 ___ 실질적인 대안을 제시했다는 점에서 의의가 크다.", ["그치지 않고", "불구하고", "비해", "대신에"], "그치지 않고", "Không chỉ dừng lại ở phân tích thực trạng mà còn đưa ra giải pháp thiết thực → -에 그치지 않고."),
        ],
    },
    "ko-topik6-mastery-rhetoric": {
        "modules": [
            {
                "title": "Chương 2: Thành ngữ Hán-Hàn (사자성어) & Tu từ Học thuật TOPIK 6",
                "description": "Sử dụng sắc sảo thành ngữ bốn chữ và cấu trúc nhấn mạnh cao cấp (-기 이를 데 없다, -(으)ㄹ 따름이다, -는 바이다) trong diễn ngôn chuyên sâu.",
                "objectives": ["Vận dụng thành ngữ Hán-Hàn chuẩn ngữ cảnh học thuật", "Hiểu sắc thái trang trọng cực đại trong bài xã luận và phát biểu TOPIK 6"],
                "units": [
                    {
                        "title": "Unit 2.1: 사자성어 & Cấu trúc Cao cấp TOPIK 6",
                        "description": "Đạt độ tinh tế về ngữ nghĩa và thanh ghi văn bản bậc cao nhất TOPIK 6.",
                        "lessons": [
                            lesson(
                                "ko-topik6-l01-sajaseongeo-rhetoric",
                                "Thành ngữ 4 chữ (사자성어) & Cấu trúc Trang trọng -는 바이다 / -(으)ㄹ 따름이다",
                                "reading",
                                "Nhận diện và sử dụng chính xác thành ngữ Hán-Hàn cùng cấu trúc văn viết cao cấp bậc TOPIK 6.",
                                {
                                    "vocabulary": [
                                        vocab("일석이조", "ilseokijo (一石二鳥)", "idiom", "một mũi tên trúng hai đích", "자전거로 출퇴근하면 건강과 비용 절감이라는 일석이조의 효과를 얻는다.", "Đi làm bằng xe đạp đạt hiệu quả một công đôi việc: sức khỏe và tiết kiệm chi phí."),
                                        vocab("설상가상", "seolsanggasang (雪上加霜)", "idiom", "họa vô đơn chí, tuyết rơi thêm sương", "경기 침체에 물가 상승까지 겹쳐 설상가상의 상황이 되었다.", "Kinh tế suy thoái lại thêm vật giá leo thang, rơi vào cảnh họa vô đơn chí."),
                                    ],
                                    "grammar": [
                                        grammar(
                                            "-(으)ㄹ 따름이다 & -는 바이다 (TOPIK 6)",
                                            "V + -(으)ㄹ 따름이다 (chỉ còn biết / chỉ đơn thuần là) | V + -는 바이다 (là điều mà... — kết luận trang trọng)",
                                            "Thường xuất hiện ở phần kết luận bài phát biểu chính thức, tuyên bố chính sách hoặc xã luận cao cấp.",
                                            ["관계자 여러분의 노고에 깊이 감사드리는 바입니다.", "최선을 다한 만큼 좋은 결과를 기다릴 따름이다."],
                                            ["Lưu ý: Chỉ dùng trong bối cảnh trang trọng/học thuật, tránh dùng trong hội thoại suồng sã."],
                                        )
                                    ],
                                },
                                [
                                    mcq("Điền thành ngữ Hán-Hàn phù hợp: '가뭄이 계속되는 가운데 태풍 피해까지 겹쳐 ___의 위기를 맞았다.'", ["일석이조", "설상가상", "금상첨화", "대동소이"], "설상가상", "Hạn hán kéo dài lại thêm thiệt hại do bão (xấu chồng xấu) → 설상가상 (Tuyết thượng gia sương).", "vocabulary_practice"),
                                    mcq("Câu kết bài phát biểu trang trọng 'Tôi xin bày tỏ lòng biết ơn sâu sắc' chuẩn TOPIK 6 là:", ["깊이 감사드리는 바입니다.", "깊이 감사드려요 바입니다.", "깊이 감사드릴 따름이에요.", "깊이 감사하는 척합니다."], "깊이 감사드리는 바입니다.", "-는 바입니다 là cấu trúc kết luận trang trọng chuẩn bậc TOPIK 6.", "grammar_practice"),
                                    match_ex("Nối 사자성어 với nghĩa tiếng Việt chính xác:", {"일석이조": "Một công đôi việc", "설상가상": "Họa vô đơn chí", "금상첨화": "Tốt càng thêm tốt", "대동소이": "Đại đồng tiểu dị (gần giống nhau)"}, "4 thành ngữ Hán-Hàn kinh điển xuất hiện dày đặc trong đề TOPIK 6."),
                                ],
                            ),
                        ],
                    },
                ],
                "chapter_assessment": [
                    mcq("[Kiểm tra Chương 2 TOPIK 6] 두 보고서의 세부 표현은 다르지만 핵심 결론은 ___하다.", ["대동소이", "설상가상", "일석이조", "진퇴양난"], "대동소이", "Diễn đạt chi tiết khác nhau nhưng kết luận cốt lõi gần như giống hệt → 대동소이 (Đại đồng tiểu dị)."),
                ],
            },
        ],
        "final_assessment": [
            mcq("[Final TOPIK 6] 본 위원회는 모든 절차의 투명성을 강화할 것을 강력히 권고하는 ___.", ["바이다", "셈이다", "터이다", "뿐이다"], "바이다", "Tuyên bố/khuyến nghị chính thức cấp ủy ban dùng -는 바이다."),
        ],
    },
}
