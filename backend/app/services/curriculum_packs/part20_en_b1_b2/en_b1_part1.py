"""English B1 Master Curriculum — Part 1 (Modules 1-2, Units 1-4, 20 full lessons).

CEFR B1 Independent User — Modules 1 & 2:
- Module 1: Personal Stories & Career Foundations (Unit 1: Turning Points & Narrative Tenses;
  Unit 2: Education, Qualifications & Career Paths)
- Module 2: Professional Communication & Relationships (Unit 3: Workplace Communication & Future Forms;
  Unit 4: Relationships, Social Life & Reported Speech)

Preserves legacy slugs:
- `en-b1-l01-present-perfect-vs-past` (Unit 1)
- `en-b1-present-perfect-career` (Unit 2)
- `en-b1-p18-listening-office-schedule` (Unit 3)
- `en-b1-l02-workplace-emails-updates` (Unit 3)
- `en-b1-l07-reported-speech-basics` (Unit 4)
"""

from __future__ import annotations

from app.services.curriculum_packs.part19_en_master.en_a1_part1 import (
    AUDIO_NOTE,
    _fill,
    _match,
    _mcq,
    _order,
    _tf,
)


def _b1_listening(
    scenario: str,
    transcript: str,
    transcript_vi: str,
    key_expressions: list[str],
    listening_strategy: str,
    speed_hint: str = "Nghe 0.9x lần đầu không xem lời thoại, sau đó nghe 1.0x để kiểm tra chi tiết.",
) -> dict:
    return {
        "audio_status": "tts_only",
        "audio_source": "web_speech_tts",
        "lang_bcp47": "en-US",
        "recommended_rates": [0.75, 0.9, 1.0],
        "audio_notice": AUDIO_NOTE,
        "playback_speed_hint": speed_hint,
        "scenario": scenario,
        "audio_text": transcript.replace("\n", " "),
        "transcript": transcript,
        "transcript_vi": transcript_vi,
        "script": [line for line in transcript.split("\n") if line.strip()],
        "key_expressions": key_expressions,
        "listening_strategy": listening_strategy,
    }


EN_B1_MODULES_1_2: list[dict] = [
    # =========================================================================
    # MODULE 1: PERSONAL STORIES & CAREER FOUNDATIONS (UNITS 1–2)
    # =========================================================================
    {
        "title": "Chương 1: Trải nghiệm Bước ngoặt & Nền tảng Sự nghiệp",
        "description": "Chuyển từ kể chuyện đơn giản (A2) sang tường thuật có chiều sâu thời gian bằng Narrative Tenses (Past Simple, Past Continuous, Past Perfect) và trình bày học vấn, kinh nghiệm nghề nghiệp chuẩn xác với Present Perfect Simple & Continuous.",
        "objectives": [
            "Kể lại bước ngoặt cuộc sống và sự kiện liên tiếp rõ ràng trình tự trước–sau bằng Past Perfect kết hợp Past Simple/Continuous.",
            "Phân biệt chuẩn xác Past Simple, Present Perfect Simple và Present Perfect Continuous khi viết CV và trả lời phỏng vấn.",
            "Đọc hiểu câu chuyện nghề nghiệp, nghe hiểu phỏng vấn thực tế và viết tiểu sử chuyên môn mạch lạc bậc CEFR B1.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 1: PERSONAL EXPERIENCES & TURNING POINTS
            # -----------------------------------------------------------------
            {
                "title": "Unit 1: Personal Experiences & Turning Points",
                "description": "Từ vựng mô tả bước ngoặt cuộc sống, sự kiên trì và làm chủ bộ 3 thì kể chuyện (Narrative Tenses: Past Simple, Past Continuous, Past Perfect).",
                "lessons": [
                    {
                        "slug": "en-b1-u1-l1-turning-points-vocab",
                        "title": "Bài 1.1: Bước ngoặt cuộc sống, Thử thách & Bài học trưởng thành",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng chính xác 5 nhóm từ vựng bậc B1 về thay đổi và vượt qua khó khăn (turning point, overcome, adapt to, setback, rewarding).",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Diễn đạt các cột mốc thay đổi lớn trong cuộc sống bằng từ vựng giàu sắc thái thay cho từ sơ cấp ('big change', 'good').",
                                "Sử dụng đúng giới từ và collocations tự nhiên: overcome an obstacle, adapt to a new environment, recover from a setback.",
                            ],
                            "introduction": "Lên trình độ CEFR B1, người nghe mong đợi bạn không chỉ liệt kê sự việc ('I moved to Hanoi and found a job') mà còn phân tích được đâu là bước ngoặt (turning point), bạn đã vượt qua trở ngại (overcome obstacles) ra sao và vì sao hành trình đó xứng đáng (rewarding).",
                            "vocabulary": [
                                {
                                    "word": "turning point",
                                    "reading": "/ˈtɝː.nɪŋ pɔɪnt/",
                                    "pos": "noun phrase",
                                    "meaning": "bước ngoặt quan trọng làm thay đổi hướng đi",
                                    "example": "Winning a student exchange grant was a major turning point in my life.",
                                    "example_vi": "Nhận được học bổng trao đổi sinh viên là một bước ngoặt lớn trong cuộc đời tôi.",
                                    "collocations": ["a major turning point", "reach a turning point", "turning point in one's career"],
                                    "context": "Dùng trong kể chuyện cá nhân, phỏng vấn và bài luận về trải nghiệm.",
                                    "common_mistake": "Dùng 'changing point' thay vì cụm chuẩn 'turning point'.",
                                },
                                {
                                    "word": "overcome",
                                    "reading": "/ˌoʊ.vɚˈkʌm/",
                                    "pos": "verb (overcome – overcame – overcome)",
                                    "meaning": "vượt qua (khó khăn, nỗi sợ, rào cản)",
                                    "example": "She overcame her fear of public speaking by joining a debate club.",
                                    "example_vi": "Cô ấy đã vượt qua nỗi sợ nói trước đám đông nhờ tham gia câu lạc bộ tranh biện.",
                                    "collocations": ["overcome a challenge", "overcome fear", "overcome language barriers"],
                                    "context": "Động từ bất quy tắc: V2 là 'overcame', V3 quay về 'overcome' (KHÔNG có 'overcomed').",
                                    "common_mistake": "Chia quá khứ sai thành 'overcomed' hoặc thêm giới từ thừa 'overcome from'.",
                                },
                                {
                                    "word": "adapt to",
                                    "reading": "/əˈdæpt tuː/",
                                    "pos": "verb phrase",
                                    "meaning": "thích nghi với (môi trường, hoàn cảnh mới)",
                                    "example": "It took me three months to adapt to the fast pace of working in Singapore.",
                                    "example_vi": "Tôi mất ba tháng để thích nghi với nhịp độ làm việc nhanh ở Singapore.",
                                    "collocations": ["adapt to a new culture", "adapt quickly to change", "adaptable"],
                                    "context": "Luôn đi kèm giới từ 'to' + danh từ hoặc V-ing ('adapt to living alone').",
                                    "common_mistake": "Nhầm 'adapt' (thích nghi) với 'adopt' (nhận nuôi / áp dụng chính sách).",
                                    "confusable_with": "adopt (/əˈdɑːpt/ — nhận nuôi, thông qua một phương pháp)",
                                },
                                {
                                    "word": "setback",
                                    "reading": "/ˈset.bæk/",
                                    "pos": "noun",
                                    "meaning": "trở ngại tạm thời, bước lùi ngoài ý muốn",
                                    "example": "Failing the first interview was a painful setback, but it helped me prepare better.",
                                    "example_vi": "Trượt buổi phỏng vấn đầu tiên là một bước lùi đáng tiếc, nhưng giúp tôi chuẩn bị tốt hơn.",
                                    "collocations": ["suffer a setback", "recover from a setback", "temporary setback"],
                                    "context": "Mang sắc thái trung tính–chuyên nghiệp hơn 'big failure' khi nói về bài học trưởng thành.",
                                    "common_mistake": "Tách rời thành 'set back' (động từ) khi đang cần danh từ ('a setback').",
                                },
                                {
                                    "word": "rewarding",
                                    "reading": "/rɪˈwɔːr.dɪŋ/",
                                    "pos": "adjective",
                                    "meaning": "xứng đáng, mang lại cảm giác thỏa mãn và giá trị",
                                    "example": "Volunteering at a rural school was demanding, yet deeply rewarding.",
                                    "example_vi": "Làm tình nguyện ở trường vùng nông thôn khá vất vả, nhưng vô cùng xứng đáng.",
                                    "collocations": ["a rewarding experience", "rewarding career", "challenging yet rewarding"],
                                    "context": "Thường đi cặp tương phản với 'challenging / demanding' để câu mô tả có chiều sâu bậc B1.",
                                    "common_mistake": "Nhầm với 'awarded' (được trao giải thưởng).",
                                },
                            ],
                            "guided_practice": {
                                "title": "Phân biệt cặp từ dễ nhầm & động từ bất quy tắc",
                                "steps": [
                                    "adapt to (thích nghi hoàn cảnh) vs. adopt (nhận nuôi / áp dụng một giải pháp mới).",
                                    "overcome (V1) -> overcame (V2) -> overcome (V3): tuyệt đối không thêm -ed.",
                                    "Ghép cặp tương phản B1: 'It was challenging, yet deeply rewarding.'",
                                ],
                                "worked_example": "Cô ấy đã vượt qua rào cản ngôn ngữ và thích nghi với môi trường mới -> She overcame the language barrier and adapted to the new environment.",
                            },
                            "independent_practice": {
                                "title": "Kể tóm tắt một bước ngoặt cá nhân",
                                "task": "Viết hoặc nói 3 câu mô tả một thử thách bạn từng gặp, sử dụng ít nhất 3 từ: turning point, overcome, adapt to, setback, rewarding.",
                                "self_check": [
                                    "Bạn đã chia đúng V2 'overcame' thay vì 'overcomed' chưa?",
                                    "Sau 'adapt to' là danh từ hoặc V-ing chưa?",
                                ],
                            },
                            "summary": [
                                "turning point (bước ngoặt), setback (trở ngại tạm thời), rewarding (xứng đáng/ý nghĩa).",
                                "overcome – overcame – overcome (không dùng giới từ phía sau).",
                                "adapt to + N/V-ing (thích nghi) ≠ adopt (nhận nuôi / áp dụng).",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp từ vựng 'challenge / unforgettable' ở A2 Unit 1 lên ngôn ngữ phản ánh trưởng thành bậc B1.",
                                "next": "Bài 1.2 học Narrative Tenses & Past Simple vs. Present Perfect để kể câu chuyện bước ngoặt đúng trình tự thời gian.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U1.1] Chọn câu sử dụng từ vựng và dạng động từ ĐÚNG hoàn toàn:",
                                [
                                    "She overcame several early setbacks and adapted to living abroad.",
                                    "She overcomed several early setbacks and adopted to living abroad.",
                                    "Winning the scholarship was a major changing point in her career.",
                                    "Teaching young learners is exhausting but very awarded.",
                                ],
                                "She overcame several early setbacks and adapted to living abroad.",
                                "Quá khứ của 'overcome' là 'overcame'; thích nghi là 'adapt to + V-ing'.",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U1.1] Điền 1 động từ đúng (adapt hoặc adopt): 'Moving to a new country requires patience so you can ____ to local customs.'",
                                ["adapt"],
                                "'adapt to' nghĩa là thích nghi với hoàn cảnh/phong tục mới; 'adopt' là nhận nuôi hoặc áp dụng.",
                                "5 chữ cái, bắt đầu bằng a",
                                10,
                            ),
                            _match(
                                "[B1 U1.1] Nối cụm từ bậc B1 với nghĩa tiếng Việt chuẩn xác:",
                                {
                                    "turning point": "bước ngoặt làm thay đổi hướng đi",
                                    "recover from a setback": "vực dậy sau một trở ngại tạm thời",
                                    "overcome a barrier": "vượt qua một rào cản",
                                    "deeply rewarding": "mang lại giá trị và sự thỏa mãn sâu sắc",
                                },
                                "Ghi nhớ các collocations tự nhiên này để dùng trong bài nói & viết kể trải nghiệm B1.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-l01-present-perfect-vs-past",
                        "title": "Bài 1.2: Ngữ pháp — Narrative Tenses (Past Perfect) & Đối chiếu Past Simple vs. Present Perfect",
                        "skill_focus": "grammar",
                        "objective": "Phối hợp Past Simple, Past Continuous và Past Perfect (had + V3) để kể sự kiện xảy ra trước một mốc quá khứ, đồng thời phân biệt rành mạch với Present Perfect.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Sử dụng Past Perfect (had + V3/ed) để diễn tả hành động xảy ra TRƯỚC một sự kiện khác trong quá khứ.",
                                "Phân biệt rõ bộ 3 thì kể chuyện: Past Continuous (nền cảnh), Past Simple (sự kiện chính), Past Perfect (hồi tưởng việc đã xong trước đó).",
                                "Không nhầm lẫn giữa Past Simple (mốc thời gian đã đóng) và Present Perfect (trải nghiệm / kết quả còn gắn với hiện tại).",
                            ],
                            "introduction": "Nếu A2 giúp bạn kể chuyện theo đường thẳng ('I arrived, then I checked in'), thì B1 mở khóa chiều sâu thời gian với Past Perfect ('When I arrived at the station, the train had already left') — giúp người nghe biết ngay chuyện gì xảy ra TRƯỚC và chuyện gì xảy ra SAU!",
                            "grammar": [
                                {
                                    "title": "Narrative Tenses (Past Simple / Past Continuous / Past Perfect) vs. Present Perfect",
                                    "formula": "Past Perfect: S + had (not) + V3/ed  |  Past Continuous: was/were + V-ing  |  Present Perfect: have/has + V3/ed",
                                    "explanation": "Trong một câu chuyện quá khứ: (1) Past Continuous vẽ bối cảnh đang diễn ra; (2) Past Simple kể các hành động chính theo trình tự; (3) Past Perfect lùi ngược về một hành động đã hoàn tất TRƯỚC mốc quá khứ đang kể. Còn khi kết nối quá khứ với HIỆN TẠI (chưa có mốc thời gian đóng), ta dùng Present Perfect.",
                                    "affirmative": "By the time I reached the conference hall, the keynote speaker had already started.",
                                    "negative": "I hadn't realized how much work the project required until I joined the team.",
                                    "question": "Had you ever lived away from home before you moved to London?",
                                    "comparison": "Past Perfect: 'She had worked in Hanoi for 3 years before she moved to Tokyo.' (3 năm kết thúc trước mốc quá khứ 'moved') vs. Present Perfect: 'She has worked in Tokyo for 3 years.' (vẫn đang làm đến HIỆN TẠI) vs. Past Simple: 'She worked in Hanoi in 2020.' (mốc quá khứ cụ thể).",
                                    "usage": "Kể lại sự cố, bước ngoặt, giải thích nguyên nhân trong quá khứ (because + had + V3) và trình bày thành tựu nghề nghiệp.",
                                    "examples": [
                                        "While I was preparing for my final exams, my mentor offered me an internship.",
                                        "He felt confident at the interview because he had practiced with his colleagues all week.",
                                        "Before 2023, I had never traveled outside Southeast Asia.",
                                        "I have learned three programming languages since I graduated in 2022.",
                                    ],
                                    "common_mistakes": [
                                        "Dùng Past Simple cho cả hai vế khi cần nhấn mạnh sự việc đã hoàn tất trước: ✗ 'When I arrived, the bus already left' -> ✓ 'When I arrived, the bus had already left'.",
                                        "Dùng Present Perfect với mốc thời gian cụ thể đã kết thúc: ✗ 'I have graduated in 2022' -> ✓ 'I graduated in 2022'.",
                                        "Quên chia V3 sau 'had': ✗ 'She had went home' -> ✓ 'She had gone home'.",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "Quy tắc dòng thời gian 3 tầng cho bài kể chuyện B1",
                                "steps": [
                                    "Tầng 1 (Xảy ra TRƯỚC mốc quá khứ): Past Perfect (had + V3) — thường đi với 'before', 'by the time', 'already', 'because'.",
                                    "Tầng 2 (Sự kiện chính / nền cảnh trong quá khứ): Past Simple (V2) & Past Continuous (was/were + V-ing).",
                                    "Tầng 3 (Kéo dài tới HIỆN TẠI): Present Perfect (have/has + V3) — đi với 'since', 'so far', 'recently'.",
                                ],
                                "worked_example": "Cô ấy quên chìa khóa ở nhà nên không mở được cửa -> She couldn't open the door because she had left her keys at home.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu kể chuyện có chiều sâu thời gian",
                                "task": "Viết 1 câu dùng 'By the time + Past Simple, ... had already + V3', 1 câu dùng 'because + had + V3', và 1 câu Present Perfect nối từ quá khứ đến nay.",
                                "self_check": ["Kiểm tra tất cả dạng V3 bất quy tắc: left, gone, taken, written, begun."],
                            },
                            "summary": [
                                "Past Perfect (had + V3) diễn tả 'quá khứ của quá khứ' — việc đã hoàn tất trước một mốc quá khứ khác.",
                                "Past Simple đi với mốc quá khứ đã đóng (in 2022, yesterday); Present Perfect kết nối với hiện tại.",
                                "Kết hợp Past Continuous + Past Simple + Past Perfect giúp bài kể chuyện đạt chuẩn CEFR B1.",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng từ Past Simple/Continuous (A2 Unit 1) và Present Perfect (A2 Unit 6) sang hệ thống 4 thì quá khứ–hiện tại hoàn chỉnh.",
                                "next": "Bài 1.3 đọc bài tự sự về bước ngoặt chuyển nghề vận dụng trực tiếp Past Perfect.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U1.2] Chọn câu dùng Past Perfect ĐÚNG trình tự thời gian:",
                                [
                                    "By the time we reached the theater, the film had already begun.",
                                    "By the time we had reached the theater, the film already began.",
                                    "By the time we reached the theater, the film has already begun.",
                                    "By the time we reached the theater, the film had already began.",
                                ],
                                "By the time we reached the theater, the film had already begun.",
                                "Phim bắt đầu TRƯỚC lúc chúng tôi tới -> dùng Past Perfect 'had already begun' (V3 của begin là 'begun').",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "[B1 U1.2] Chọn câu đối chiếu ĐÚNG giữa Past Simple và Present Perfect trong CV:",
                                [
                                    "I joined this agency in 2022, and I have managed twelve client campaigns since then.",
                                    "I have joined this agency in 2022, and I managed twelve client campaigns since then.",
                                    "I joined this agency since 2022, and I have manage twelve campaigns.",
                                    "I had joined this agency in 2022, and I manage twelve campaigns since then.",
                                ],
                                "I joined this agency in 2022, and I have managed twelve client campaigns since then.",
                                "Mốc đóng 'in 2022' dùng Past Simple ('joined'); 'since then' (kéo dài đến hiện tại) dùng Present Perfect ('have managed').",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U1.2] Chia Past Perfect của 'forget': 'Nam couldn't board the domestic flight because he ____ his ID card at home.' (2 từ)",
                                ["had forgotten"],
                                "Hành động quên giấy tờ xảy ra TRƯỚC lúc không thể lên máy bay -> 'had forgotten'.",
                                "had + V3 của forget",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u1-l3-career-pivot-reading",
                        "title": "Bài 1.3: Đọc hiểu — Bước ngoặt chuyển ngành ở tuổi 28",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài tự sự dài ~210 từ bậc B1, phân tích trình tự thời gian (Past Perfect vs. Past Simple) và suy luận động lực nhân vật.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Xác định thứ tự thực tế của các sự kiện khi bài đọc không kể theo đúng thứ tự thời gian (dựa vào Past Perfect).",
                                "Phân biệt dữ kiện trực tiếp và suy luận hợp lý về thái độ, bài học của tác giả.",
                            ],
                            "introduction": "Bài đọc B1 thường bắt đầu giữa câu chuyện rồi hồi tưởng về quá khứ trước đó bằng Past Perfect. Hãy tập vẽ dòng thời gian trong đầu khi đọc câu chuyện chuyển ngành của Thảo!",
                            "reading": {
                                "title": "Starting Over at Twenty-Eight: From Accounting to UX Design",
                                "text": "When Thao submitted her resignation letter in March 2023, most of her colleagues were shocked. She had worked as a financial accountant for six years and had recently received a promotion. On paper, her career looked stable and successful. However, while she was reviewing spreadsheets late every evening, she kept feeling that something essential was missing.\n\nThe real turning point had actually happened a year earlier, when her company redesigned its internal expense app. Thao volunteered to test the prototype and realized she loved understanding why users struggled with confusing menus. After work, she enrolled in an evening user-experience design course and spent weekends building case studies. Although she suffered several setbacks—including four rejections after her first interviews—she refused to give up. She asked interviewers for honest feedback, adapted her portfolio, and improved her presentation skills. Eight months later, a health-tech startup offered her a junior UX designer role. Today, Thao admits the transition was financially risky at first, yet she has never regretted making the leap because solving human problems every day feels genuinely rewarding.",
                                "translation": "Khi Thảo nộp đơn xin nghỉ việc vào tháng 3 năm 2023, hầu hết đồng nghiệp đều bất ngờ. Cô đã làm kế toán tài chính suốt sáu năm và vừa mới được thăng chức. Trên giấy tờ, sự nghiệp của cô trông rất ổn định và thành công. Tuy nhiên, trong lúc rà soát bảng tính đến tối muộn mỗi ngày, cô luôn cảm thấy thiếu một điều cốt lõi.\n\nBước ngoặt thực sự lại xảy ra một năm trước đó, khi công ty cô thiết kế lại ứng dụng chi phí nội bộ. Thảo xung phong dùng thử bản mẫu và nhận ra mình cực kỳ thích tìm hiểu lý do người dùng gặp khó với các menu rắc rối. Sau giờ làm, cô đăng ký khóa học thiết kế trải nghiệm người dùng buổi tối và dành cuối tuần xây dựng các dự án mẫu. Dù trải qua nhiều trở ngại — gồm bốn lần bị từ chối sau các buổi phỏng vấn đầu tiên — cô không bỏ cuộc. Cô chủ động xin nhận xét thẳng thắn từ nhà tuyển dụng, điều chỉnh portfolio và cải thiện kỹ năng thuyết trình. Tám tháng sau, một startup công nghệ y tế đã mời cô vào vị trí thiết kế UX mới vào nghề. Hiện tại, Thảo thừa nhận giai đoạn chuyển đổi ban đầu có rủi ro tài chính, nhưng cô chưa từng hối hận khi bước ra khỏi vùng an toàn vì giải quyết vấn đề cho con người mỗi ngày mang lại cảm giác vô cùng ý nghĩa.",
                                "key_vocabulary": [
                                    {"word": "resignation letter", "meaning": "đơn xin nghỉ việc"},
                                    {"word": "on paper", "meaning": "trên giấy tờ / nhìn bề ngoài"},
                                    {"word": "make the leap", "meaning": "dám thực hiện bước nhảy vọt/thay đổi lớn"},
                                    {"word": "genuinely", "meaning": "thực sự, chân thành"},
                                ],
                                "strategy_tips": [
                                    "Chú ý cụm 'had actually happened a year earlier' — sự kiện ở đoạn 2 diễn ra TRƯỚC sự kiện nộp đơn nghỉ việc ở đoạn 1.",
                                    "Khi gặp câu hỏi về thái độ tác giả, tìm các cụm đánh giá ở câu kết đoạn ('never regretted', 'genuinely rewarding').",
                                ],
                                "comprehension_questions": [
                                    "Which happened first: Thao's resignation letter or testing the company's internal expense app?",
                                    "How did Thao respond after failing her first four UX interviews?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Sắp xếp lại dòng thời gian thật của bài đọc",
                                "steps": [
                                    "1) Worked as accountant for 6 years + tested internal expense app (2022 — 'had happened a year earlier').",
                                    "2) Took evening UX course & built portfolio.",
                                    "3) Resigned in March 2023, faced 4 rejections, adapted portfolio.",
                                    "4) Got hired at a health-tech startup 8 months later.",
                                ],
                                "worked_example": "Thao tested the app BEFORE she resigned (dấu hiệu: 'had actually happened a year earlier').",
                            },
                            "independent_practice": {
                                "title": "Phân tích thái độ nhân vật",
                                "task": "Viết 2 câu tiếng Anh tóm tắt điều gì giúp Thảo vượt qua 4 lần bị từ chối.",
                                "self_check": ["Bạn đã tránh chép nguyên văn và dùng từ của chính mình (paraphrase) chưa?"],
                            },
                            "summary": [
                                "Past Perfect trong bài đọc B1 báo hiệu sự kiện hồi tưởng xảy ra trước dòng thời gian chính.",
                                "Thành ngữ tự nhiên: 'on paper' (nhìn bề ngoài), 'make the leap' (dám bứt phá thay đổi).",
                            ],
                            "knowledge_connection": {
                                "previous": "Vận dụng trực tiếp từ vựng Bài 1.1 và Narrative Tenses Bài 1.2 trong ngữ cảnh đọc hiểu dài bậc B1.",
                                "next": "Bài 1.4 luyện nghe cuộc phỏng vấn podcast về hành trình vượt qua trở ngại thực tế.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U1.3] Theo bài đọc, sự kiện nào xảy ra TRƯỚC về mặt thời gian thực?",
                                [
                                    "Thao volunteered to test the company's redesigned expense app.",
                                    "Thao submitted her resignation letter in March 2023.",
                                    "Thao joined a health-tech startup as a junior UX designer.",
                                    "Thao received four rejections after her UX interviews.",
                                ],
                                "Thao volunteered to test the company's redesigned expense app.",
                                "Đoạn 2 dùng Past Perfect: 'The real turning point had actually happened a year earlier, when her company redesigned its internal expense app.'",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U1.3] Thảo đã làm gì sau khi bị từ chối ở 4 buổi phỏng vấn đầu tiên?",
                                [
                                    "She asked for honest feedback, adapted her portfolio, and improved her presentation skills.",
                                    "She gave up on UX design and returned immediately to her previous accounting department.",
                                    "She stopped applying to technology startups because she felt the financial risks were too high.",
                                    "She complained publicly about the hiring panels and refused to revise her initial portfolio.",
                                ],
                                "She asked for honest feedback, adapted her portfolio, and improved her presentation skills.",
                                "Bài đọc nêu rõ Thảo chủ động xin góp ý thẳng thắn, điều chỉnh portfolio và cải thiện kỹ năng thuyết trình.",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U1.3] Thảo bị công ty cũ sa thải vì hiệu suất kế toán kém trước khi chuyển sang UX.",
                                False,
                                "Sai — bài đọc nêu cô 'had recently received a promotion' (vừa được thăng chức) và tự nộp đơn xin nghỉ việc.",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u1-l4-life-story-podcast-listening",
                        "title": "Bài 1.4: Luyện nghe — Phỏng vấn Podcast: Vượt qua cú sốc văn hóa khi du học",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu cuộc phỏng vấn podcast tốc độ tự nhiên (B1), nhận diện cảm xúc thay đổi theo thời gian và chi tiết nguyên nhân–kết quả.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Theo dõi tiến trình thay đổi tâm lý của khách mời từ khó khăn ban đầu đến thích nghi thành công.",
                                "Bắt chính xác chi tiết nguyên nhân nhờ lắng nghe các mệnh đề Past Perfect ('because I had never...').",
                            ],
                            "introduction": "Trong các bài nghe phỏng vấn B1 (như Cambridge B1 Preliminary Part 4), người nói thường kể một cảm xúc ban đầu rồi đảo chiều ở nửa sau. Hãy nghe toàn bộ hội thoại trước khi chốt đáp án!",
                            "listening": _b1_listening(
                                "Host phỏng vấn Đức trên podcast sinh viên về học kỳ đầu tiên đầy thử thách khi anh sang Úc du học.",
                                "Host: Welcome back to Campus Voices! Today we're talking with Duc, who recently completed his master's degree in Melbourne. Duc, what was the hardest part of your first semester?\nDuc: Honestly, it wasn't the academic coursework—it was the quiet evenings. Before I arrived in Melbourne, I had always lived with my big family in Hue, so suddenly cooking alone and managing bills felt overwhelming.\nHost: Did you feel like giving up at any point?\nDuc: Definitely during the second month. I had failed my first group presentation because I was too shy to speak up during brainstorming sessions. That setback really shook my confidence.\nHost: So what turned things around for you?\nDuc: A classmate invited me to join a weekend running group and a university language exchange. Once I started chatting casually with local students outside class, I adapted much faster. By the second semester, I wasn't just surviving—I was actually leading team discussions.",
                                "Host: Chào mừng trở lại với Campus Voices! Hôm nay chúng tôi trò chuyện với Đức, người vừa hoàn thành bằng thạc sĩ tại Melbourne. Đức ơi, phần khó nhất trong học kỳ đầu tiên của bạn là gì?\nĐức: Thật lòng thì không phải bài vở học thuật — mà là những buổi tối yên ắng. Trước khi đến Melbourne, mình luôn sống cùng đại gia đình ở Huế, nên việc đột ngột tự nấu ăn một mình và xoay xở hóa đơn khiến mình choáng ngợp.\nHost: Có lúc nào bạn thấy muốn bỏ cuộc không?\nĐức: Chắc chắn là trong tháng thứ hai. Mình đã trượt bài thuyết trình nhóm đầu tiên vì quá ngại lên tiếng trong các buổi động não. Bước lùi đó thực sự làm lung lay sự tự tin của mình.\nHost: Vậy điều gì đã xoay chuyển tình thế cho bạn?\nĐức: Một bạn cùng lớp rủ mình tham gia nhóm chạy bộ cuối tuần và câu lạc bộ trao đổi ngôn ngữ ở trường. Khi bắt đầu trò chuyện tự nhiên với sinh viên bản địa ngoài giờ học, mình thích nghi nhanh hơn hẳn. Đến học kỳ hai, mình không chỉ trụ lại được — mà còn trực tiếp dẫn dắt các buổi thảo luận nhóm.",
                                [
                                    "felt overwhelming (cảm thấy choáng ngợp)",
                                    "shook my confidence (làm lung lay sự tự tin của tôi)",
                                    "turned things around (xoay chuyển tình thế)",
                                    "speak up during brainstorming (lên tiếng trong buổi động não)",
                                ],
                                "Lắng nghe câu phủ định loại trừ ở đầu ('Honestly, it wasn't the academic coursework—it was...') — đây là bẫy rất hay gặp trong bài nghe B1.",
                            ),
                            "guided_practice": {
                                "title": "Ghi chú nhanh theo 3 giai đoạn câu chuyện",
                                "steps": [
                                    "Khó khăn nhất: quiet evenings / living & cooking alone (KHÔNG phải bài vở học thuật).",
                                    "Bước lùi tháng 2: failed first group presentation vì ngại nói trong brainstorming.",
                                    "Bước ngoặt: tham gia nhóm chạy bộ cuối tuần + language exchange -> học kỳ 2 dẫn dắt thảo luận nhóm.",
                                ],
                                "worked_example": "Hardest part? -> Living alone / quiet evenings (NOT coursework).",
                            },
                            "independent_practice": {
                                "title": "Tóm tắt miệng trong 30 giây",
                                "task": "Tắt transcript và kể lại câu chuyện của Đức bằng 3 câu dùng 'Before he arrived...', 'During the second month...', 'Eventually...'.",
                                "self_check": ["Bạn có nêu đúng lý do Đức trượt bài thuyết trình đầu tiên không?"],
                            },
                            "summary": [
                                "Trong nghe hiểu phỏng vấn B1, chú ý cụm đính chính 'It wasn't X—it was Y' và cụm chuyển hướng 'turned things around'.",
                            ],
                            "knowledge_connection": {
                                "previous": "Thực hành nghe trực tiếp Past Perfect ('had always lived', 'had failed') và từ vựng Bài 1.1.",
                                "next": "Bài 1.5 luyện Nói phỏng vấn hành vi (STAR method) và Viết câu chuyện trải nghiệm cá nhân ~130 từ.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U1.4] Theo Đức, điều khó khăn NHẤT trong học kỳ đầu tiên tại Melbourne là gì?",
                                [
                                    "Living alone and managing daily life after always living with his family",
                                    "Understanding difficult academic coursework in lectures",
                                    "Finding a weekend running group near his apartment",
                                    "Paying university tuition fees on time",
                                ],
                                "Living alone and managing daily life after always living with his family",
                                "Đức nhấn mạnh: 'it wasn't the academic coursework—it was the quiet evenings... suddenly cooking alone and managing bills felt overwhelming.'",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U1.4] Tại sao Đức trượt bài thuyết trình nhóm đầu tiên ở tháng thứ hai?",
                                [
                                    "Because he was too shy to speak up during brainstorming sessions.",
                                    "Because his classmates refused to invite him to meetings.",
                                    "Because he forgot to submit his slides before the deadline.",
                                    "Because he spent too much time at the running club.",
                                ],
                                "Because he was too shy to speak up during brainstorming sessions.",
                                "Đức kể: 'I had failed my first group presentation because I was too shy to speak up during brainstorming sessions.'",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U1.4] Đến học kỳ thứ hai, Đức đã có thể tự tin dẫn dắt các buổi thảo luận nhóm.",
                                True,
                                "Đức kết luận: 'By the second semester, I wasn't just surviving—I was actually leading team discussions.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u1-l5-narrative-speaking-writing",
                        "title": "Bài 1.5: Nói & Viết — Kể chuyện Bước ngoặt theo khung STAR & Bài viết tự sự 130 từ",
                        "skill_focus": "mixed",
                        "objective": "Trình bày câu chuyện vượt khó theo khung STAR khi phỏng vấn/nói và viết bài tự sự hoàn chỉnh (120–150 từ) phối hợp nhuần nhuyễn 3 thì kể chuyện.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Áp dụng mô hình STAR (Situation – Task – Action – Result) để kể trải nghiệm súc tích, thuyết phục trong phỏng vấn hoặc thi nói B1.",
                                "Viết bài tự sự 120–150 từ có mở bài cuốn hút, cao trào dùng Past Perfect/Continuous và kết bài rút ra bài học.",
                            ],
                            "introduction": "Câu hỏi 'Tell me about a challenge you overcame' xuất hiện ở cả kỳ thi B1 lẫn phỏng vấn xin việc. Dùng khung STAR kết hợp Narrative Tenses sẽ khiến câu chuyện của bạn rõ ràng, hấp dẫn và chuyên nghiệp ngay lập tức.",
                            "speaking": {
                                "topic": "Kể lại một thử thách lớn bạn đã vượt qua theo khung STAR",
                                "scenario": "Bạn đang tham gia phỏng vấn học bổng hoặc chia sẻ trải nghiệm trong lớp thảo luận tiếng Anh B1.",
                                "useful_phrases": [
                                    "A real turning point for me happened when...",
                                    "Before that moment, I had never...",
                                    "At first, it felt quite overwhelming because...",
                                    "What really turned things around was...",
                                    "Looking back, it was challenging yet deeply rewarding.",
                                ],
                                "prompts": [
                                    "Situation: Where were you and what had happened before the challenge began?",
                                    "Action: What concrete steps did you take to overcome the setback?",
                                    "Result: What changed afterward and what lesson have you kept since then?",
                                ],
                                "sample_dialogue": [
                                    "Interviewer: Can you tell me about a difficult setback you overcame?",
                                    "Candidate: Sure. Two years ago, I had just become the coordinator of our student volunteer club when half our team dropped out before a charity fair.",
                                    "Interviewer: That sounds stressful! How did you handle it?",
                                    "Candidate: At first, I felt overwhelmed because I had never managed an event alone. However, I split the tasks into small shifts and recruited freshmen who wanted hands-on experience.",
                                    "Interviewer: And what was the outcome?",
                                    "Candidate: We ran the fair smoothly and raised 20% more than our target. Since then, I've become much calmer under pressure.",
                                ],
                                "pronunciation_focus": "Nhấn trọng âm rõ vào từ tương phản ('At FIRST... HOWever... Since THEN...') và đọc mượt dạng rút gọn 'I'd never' (/aɪd ˈnev.ɚ/).",
                                "tips": "Giữ phần Situation dưới 25% thời lượng; dành phần lớn thời gian nói về Action (bạn đã làm gì) và Result (kết quả + bài học).",
                            },
                            "writing": {
                                "task": "Viết một bài kể chuyện (120–150 từ) về một bước ngoặt hoặc thử thách đáng nhớ trong học tập/cuộc sống của bạn, sử dụng ít nhất 2 câu Past Perfect và 1 câu Present Perfect ở phần kết.",
                                "word_count_target": "120–150 từ",
                                "structure_guide": [
                                    "Đoạn 1 — Bối cảnh (2–3 câu): Giới thiệu thời điểm, bối cảnh (Past Continuous) và tình trạng trước đó (Past Perfect).",
                                    "Đoạn 2 — Thử thách & Hành động (4–5 câu): Nêu trở ngại (setback) và các bước cụ thể bạn đã làm (Past Simple).",
                                    "Đoạn 3 — Kết quả & Bài học (2–3 câu): Nêu thay đổi kéo dài tới hôm nay (Present Perfect) và vì sao nó đáng giá (rewarding).",
                                ],
                                "checklist": [
                                    "Có ít nhất 2 câu Past Perfect (had + V3) dùng đúng trình tự thời gian?",
                                    "Có đủ 3 đoạn mạch lạc, độ dài 120–150 từ?",
                                    "Có sử dụng ít nhất 2 từ vựng Unit 1 (turning point, overcome, setback, adapt to, rewarding)?",
                                ],
                                "sample_answer": "Two years ago, while I was preparing for my university entrance exams, I suffered an unexpected setback: I failed two mock English tests in a row. Before that month, I had only memorized isolated vocabulary lists and had never practiced reading full passages under time pressure.\n\nInstead of panicking, I asked my teacher for honest feedback and completely changed my study routine. Every morning, I read one short news article aloud, noted collocations in a notebook, and practiced speaking with a study partner twice a week. Adapting to this active method felt tiring at first, but my comprehension improved steadily.\n\nWhen the official exam finally arrived, I stayed calm and scored 25% higher than before. Looking back, that failure was a real turning point. Since then, I have learned that overcoming setbacks depends less on talent and more on building effective habits.",
                                "sample_vi": "Hai năm trước, trong lúc tôi đang ôn thi đại học, tôi gặp một trở ngại bất ngờ: trượt hai bài thi thử tiếng Anh liên tiếp. Trước tháng đó, tôi chỉ học thuộc các danh sách từ rời rạc và chưa bao giờ luyện đọc cả bài dưới áp lực thời gian.\n\nThay vì hoảng loạn, tôi xin giáo viên nhận xét thẳng thắn và thay đổi hoàn toàn lịch học. Mỗi sáng, tôi đọc to một bài báo ngắn, ghi chép các cụm từ kết hợp vào sổ và luyện nói với bạn học hai lần mỗi tuần. Thích nghi với phương pháp chủ động này lúc đầu khá mệt, nhưng khả năng hiểu của tôi tiến bộ đều đặn.\n\nKhi kỳ thi chính thức đến, tôi giữ bình tĩnh và đạt điểm cao hơn trước 25%. Nhìn lại, thất bại đó là một bước ngoặt thực sự. Kể từ đó, tôi hiểu rằng vượt qua trở ngại phụ thuộc ít vào năng khiếu mà nhiều hơn vào việc xây dựng thói quen hiệu quả.",
                                "common_errors": [
                                    "Lạm dụng Past Perfect cho mọi hành động quá khứ thay vì chỉ dùng cho việc xảy ra TRƯỚC mốc chính.",
                                    "Viết liền một khối không chia đoạn Mở – Thân – Kết.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Rà soát công thức chuyển thì trong bài tự sự B1",
                                "steps": [
                                    "Mở bài: Past Continuous (nền) + Past Simple (sự kiện) + Past Perfect (nguyên nhân trước đó).",
                                    "Thân bài: Chuỗi hành động Past Simple + từ nối (Instead of..., However..., Eventually...).",
                                    "Kết bài: Present Perfect ('Since then, I have learned...') nối sang bài học hiện tại.",
                                ],
                                "worked_example": "Since then, I have realized that setbacks are valuable feedback.",
                            },
                            "independent_practice": {
                                "title": "Viết bài tự sự STAR 130 từ của riêng bạn",
                                "task": "Soạn đủ 3 đoạn theo structure_guide vào khung Luyện viết và đối chiếu 3 tiêu chí checklist.",
                                "self_check": ["Số từ đã nằm trong khoảng 120–150 từ và có ít nhất 2 câu Past Perfect đúng V3 chưa?"],
                            },
                            "summary": [
                                "Khung STAR (Situation – Task – Action – Result) giúp câu chuyện nói và viết ở B1 thuyết phục và có trọng tâm.",
                                "Kết hợp 4 thì (Past Continuous, Past Simple, Past Perfect, Present Perfect) tạo nên chiều sâu thời gian chuẩn CEFR B1.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp trọn vẹn Unit 1 về Bước ngoặt & Narrative Tenses.",
                                "next": "Hoàn thành Unit 1 Assessment rồi chuyển sang Unit 2 về Giáo dục, Bằng cấp & Con đường sự nghiệp!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U1.5] Câu nào mở đầu đoạn kết nối bài học quá khứ với hiện tại tự nhiên nhất?",
                                [
                                    "Looking back, that setback was a turning point, and I have become much more resilient since then.",
                                    "Looking back, that setback had been a turning point, and I became resilient since then.",
                                    "Looking back, that setback was a changing point, and I am become resilient since then.",
                                    "Looking back, that setback has been a turning point two years ago.",
                                ],
                                "Looking back, that setback was a turning point, and I have become much more resilient since then.",
                                "Nhìn lại sự kiện quá khứ dùng Past Simple ('was'); kết quả kéo dài tới hiện tại ('since then') dùng Present Perfect ('have become').",
                                "grammar_practice",
                                10,
                            ),
                            _order(
                                "[B1 U1.5] Sắp xếp thành câu kể chuyện dùng Past Perfect chính xác:",
                                ["Before", "joining", "the", "club,", "I", "had", "never", "spoken", "in", "public."],
                                "Cấu trúc 'Before + V-ing, S + had never + V3' diễn tả trải nghiệm chưa từng có trước một mốc quá khứ.",
                                15,
                            ),
                            _fill(
                                "[B1 U1.5] Điền cụm từ nối thay thế gồm 2 từ (cách nhau 1 dấu cách): '____ ____ panicking, I asked my mentor for honest advice.'",
                                ["Instead of"],
                                "'Instead of + V-ing' (Thay vì...) là cấu trúc mở câu cực kỳ tự nhiên ở bậc B1.",
                                "Thay vì...",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B1 Unit 1 Assessment] Chọn câu phối hợp Narrative Tenses ĐÚNG hoàn toàn:",
                        [
                            "When the power went out, Linh had already saved her presentation, so she didn't lose any data.",
                            "When the power had gone out, Linh already saved her presentation, so she didn't lose any data.",
                            "When the power went out, Linh has already saved her presentation, so she didn't lose any data.",
                            "When the power was go out, Linh had already save her presentation.",
                        ],
                        "When the power went out, Linh had already saved her presentation, so she didn't lose any data.",
                        "Việc lưu file diễn ra TRƯỚC lúc mất điện -> dùng Past Perfect ('had already saved'); mất điện là mốc quá khứ -> Past Simple ('went out').",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[B1 Unit 1 Assessment] Chọn câu dùng đúng 'adapt to' và 'overcome':",
                        [
                            "It took months to adapt to the new city, yet he overcame every obstacle.",
                            "It took months to adopt to the new city, yet he overcomed every obstacle.",
                            "It took months to adapt the new city, yet he overcame from every obstacle.",
                            "It took months to adapting to the new city, yet he was overcome every obstacle.",
                        ],
                        "It took months to adapt to the new city, yet he overcame every obstacle.",
                        "'adapt to + N' (thích nghi với) và V2 bất quy tắc 'overcame' (không kèm 'from').",
                        "vocabulary_practice",
                        15,
                    ),
                    _fill(
                        "[B1 Unit 1 Assessment] Chia Past Perfect của 'prepare': 'She felt calm during the interview because she ____ thoroughly for two weeks.' (2 từ)",
                        ["had prepared"],
                        "Sự chuẩn bị diễn ra trước buổi phỏng vấn -> Past Perfect 'had prepared'.",
                        "had + V3",
                        15,
                    ),
                    _tf(
                        "[B1 Unit 1 Assessment] Trong tiếng Anh, ta có thể nói 'I have graduated from university in 2021' để kể năm tốt nghiệp.",
                        False,
                        "Sai — 'in 2021' là mốc thời gian quá khứ đã đóng nên BẮT BUỘC dùng Past Simple ('I graduated... in 2021').",
                        15,
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 2: EDUCATION, QUALIFICATIONS & CAREER PATHS
            # -----------------------------------------------------------------
            {
                "title": "Unit 2: Education, Qualifications & Career Paths",
                "description": "Từ vựng giáo dục đại học – bằng cấp – phỏng vấn tuyển dụng và làm chủ Present Perfect Simple vs. Present Perfect Continuous.",
                "lessons": [
                    {
                        "slug": "en-b1-u2-l1-education-career-vocab",
                        "title": "Bài 2.1: Bằng cấp, Kỹ năng nghề nghiệp & Phát triển sự nghiệp",
                        "skill_focus": "vocabulary",
                        "objective": "Phân biệt chuẩn xác qualification vs. degree vs. certificate, và dùng thành thạo các cụm động từ nghề nghiệp (specialize in, promote, pursue a career, hands-on experience).",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt các khái niệm dễ nhầm trong hồ sơ xin việc: degree (bằng đại học), certificate (chứng chỉ khóa học), qualification (trình độ/chứng nhận chuyên môn nói chung).",
                                "Sử dụng 5 cụm từ nâng tầm CV và câu trả lời phỏng vấn B1: specialize in, hands-on experience, get promoted, career path, transferable skills.",
                            ],
                            "introduction": "Khi nộp hồ sơ học bổng hay phỏng vấn vào công ty quốc tế, dùng nhầm 'I have a degree of TOEIC' (sai!) thay vì 'a certificate' sẽ làm giảm ngay độ chuyên nghiệp. Bài học này chuẩn hóa toàn bộ vốn từ học vấn & nghề nghiệp bậc B1.",
                            "vocabulary": [
                                {
                                    "word": "degree / qualification / certificate",
                                    "reading": "/dɪˈɡriː/ — /ˌkwɑː.lə.fəˈkeɪ.ʃən/ — /sɚˈtɪf.ə.kət/",
                                    "pos": "noun",
                                    "meaning": "bằng đại học/thạc sĩ / trình độ chuyên môn nói chung / chứng chỉ khóa học hoặc kỳ thi",
                                    "example": "She holds a bachelor's degree in Economics and a certificate in data analytics.",
                                    "example_vi": "Cô ấy có bằng cử nhân Kinh tế và chứng chỉ phân tích dữ liệu.",
                                    "collocations": ["a bachelor's / master's degree in...", "academic qualifications", "earn a certificate"],
                                    "context": "'degree' chỉ cấp bởi đại học (Bachelor's, Master's, PhD); chứng chỉ ngắn hạn dùng 'certificate'.",
                                    "common_mistake": "Nói 'an English degree' cho chứng chỉ ngôn ngữ ngắn hạn -> ✓ 'an English certificate'.",
                                },
                                {
                                    "word": "specialize in",
                                    "reading": "/ˈspeʃ.ə.laɪz ɪn/",
                                    "pos": "verb phrase",
                                    "meaning": "chuyên sâu về (một lĩnh vực, chuyên ngành)",
                                    "example": "Our engineering team specializes in renewable energy solutions.",
                                    "example_vi": "Đội ngũ kỹ sư của chúng tôi chuyên sâu về các giải pháp năng lượng tái tạo.",
                                    "collocations": ["specialize in marketing", "specialize in + V-ing"],
                                    "context": "Luôn đi kèm giới từ 'in' + danh từ hoặc V-ing.",
                                    "common_mistake": "Dùng giới từ sai 'specialize on / at' -> ✓ 'specialize in'.",
                                },
                                {
                                    "word": "hands-on experience",
                                    "reading": "/ˌhændzˈɑːn ɪkˈspɪr.i.əns/",
                                    "pos": "noun phrase",
                                    "meaning": "kinh nghiệm thực hành trực tiếp (không chỉ lý thuyết)",
                                    "example": "The internship gave me valuable hands-on experience with real customers.",
                                    "example_vi": "Kỳ thực tập mang lại cho tôi kinh nghiệm thực hành trực tiếp quý giá với khách hàng thật.",
                                    "collocations": ["gain hands-on experience", "practical / hands-on training"],
                                    "context": "Cụm từ cực kỳ ấn tượng trong phỏng vấn thực tập và việc làm mới ra trường.",
                                    "common_mistake": "Thêm -s vào 'experience' -> ✓ 'hands-on experience' (không đếm được).",
                                },
                                {
                                    "word": "get promoted / promotion",
                                    "reading": "/ɡet prəˈmoʊ.tɪd/ — /prəˈmoʊ.ʃən/",
                                    "pos": "verb phrase / noun",
                                    "meaning": "được thăng chức / sự thăng chức",
                                    "example": "After two years as a junior analyst, Minh got promoted to team leader.",
                                    "example_vi": "Sau hai năm làm chuyên viên phân tích, Minh được thăng chức lên trưởng nhóm.",
                                    "collocations": ["get promoted to + chức danh", "apply for a promotion", "earn a promotion"],
                                    "context": "Dùng giới từ 'to' trước chức danh mới ('promoted to manager').",
                                    "common_mistake": "Nói 'I promoted to manager' (chủ động sai nghĩa) -> ✓ 'I got promoted / was promoted to manager'.",
                                },
                                {
                                    "word": "transferable skills",
                                    "reading": "/trænsˈfɝː.ə.bəl skɪlz/",
                                    "pos": "noun phrase (plural)",
                                    "meaning": "kỹ năng chuyển đổi được sang nhiều ngành nghề (giao tiếp, quản lý thời gian, làm việc nhóm)",
                                    "example": "Working part-time in hospitality taught me transferable skills like conflict resolution.",
                                    "example_vi": "Làm bán thời gian ngành dịch vụ dạy tôi những kỹ năng linh hoạt như giải quyết xung đột.",
                                    "collocations": ["develop transferable skills", "highlight transferable skills on a CV"],
                                    "context": "Khái niệm cốt lõi giúp sinh viên/người chuyển ngành thuyết phục nhà tuyển dụng.",
                                    "common_mistake": "Nhầm với 'technical skills' (kỹ năng chuyên môn kỹ thuật riêng biệt).",
                                },
                            ],
                            "guided_practice": {
                                "title": "Chọn đúng từ cho hồ sơ học vấn & sự nghiệp",
                                "steps": [
                                    "Bằng đại học -> a bachelor's/master's degree IN [ngành].",
                                    "Chứng chỉ khóa học/ngoại ngữ -> a certificate IN [kỹ năng].",
                                    "Được thăng chức -> get/be promoted TO [vị trí] (dạng bị động!).",
                                ],
                                "worked_example": "Tôi chuyên sâu về thiết kế sản phẩm và đã có kinh nghiệm thực chiến -> I specialize in product design and have gained hands-on experience.",
                            },
                            "independent_practice": {
                                "title": "Viết câu giới thiệu chuyên môn 3 dòng (Elevator Pitch)",
                                "task": "Nói 3 câu giới thiệu ngành học/chuyên môn, kỹ năng chuyển đổi và mục tiêu nghề nghiệp của bạn.",
                                "self_check": ["Bạn đã dùng đúng giới từ 'degree in', 'specialize in', 'promoted to' chưa?"],
                            },
                            "summary": [
                                "Phân biệt degree (đại học) ≠ certificate (chứng chỉ ngắn hạn) ≠ qualification (nói chung).",
                                "Collocations chuẩn: specialize in, gain hands-on experience, get promoted to, transferable skills.",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp từ vựng công sở A2 Unit 6 (colleague, deadline, apply for) lên ngôn ngữ phát triển sự nghiệp B1.",
                                "next": "Bài 2.2 đối chiếu Present Perfect Simple và Present Perfect Continuous để nói về quá trình học tập & làm việc.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U2.1] Chọn câu mô tả học vấn và thăng tiến ĐÚNG chuẩn tự nhiên:",
                                [
                                    "She has a bachelor's degree in Finance and got promoted to senior analyst last year.",
                                    "She has a bachelor's certificate on Finance and promoted to senior analyst last year.",
                                    "She specializes on Finance and has many hands-on experiences.",
                                    "She got promoted as senior analyst and earned a university certificate in 4 years.",
                                ],
                                "She has a bachelor's degree in Finance and got promoted to senior analyst last year.",
                                "Bằng đại học là 'degree in...'; được thăng chức là dạng bị động 'got promoted to...'.",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U2.1] Điền 1 giới từ đúng: 'After graduation, Hoang decided to specialize ____ cybersecurity.'",
                                ["in"],
                                "Cụm động từ chuẩn luôn là 'specialize in + lĩnh vực'.",
                                "2 chữ cái",
                                10,
                            ),
                            _match(
                                "[B1 U2.1] Nối thuật ngữ nghề nghiệp với mô tả tương ứng:",
                                {
                                    "bachelor's degree": "bằng đại học chính quy",
                                    "hands-on experience": "kinh nghiệm thực hành trực tiếp",
                                    "transferable skills": "kỹ năng áp dụng được ở nhiều ngành nghề",
                                    "get promoted": "được thăng chức lên vị trí cao hơn",
                                },
                                "Sử dụng chuẩn 4 cụm từ này giúp hồ sơ và câu trả lời phỏng vấn B1 chuyên nghiệp hơn rõ rệt.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-present-perfect-career",
                        "title": "Bài 2.2: Ngữ pháp — Present Perfect Simple vs. Present Perfect Continuous trong Học tập & Sự nghiệp",
                        "skill_focus": "grammar",
                        "objective": "Phân biệt chuẩn xác khi nào dùng Present Perfect Simple (kết quả/số lượng đã hoàn thành, động từ trạng thái) và khi nào dùng Present Perfect Continuous (quá trình đang diễn ra liên tục).",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Chia đúng cấu trúc Present Perfect Continuous (have/has been + V-ing) để nhấn mạnh quá trình kéo dài và sự liên tục đến hiện tại.",
                                "Phân biệt 2 quy tắc vàng: Hỏi 'How many / How much' (kết quả) -> Present Perfect Simple; Hỏi 'How long' cho hành động liên tục -> Present Perfect Continuous.",
                                "Tránh lỗi chia tiếp diễn với động từ trạng thái (stative verbs: know, have/own, believe, like, understand).",
                            ],
                            "introduction": "Cùng nói về việc viết báo cáo, nhưng 'I have been writing this report all morning' (nhấn mạnh sự vất vả, có thể vẫn chưa xong) mang sắc thái khác hẳn 'I have written three reports this week' (nhấn mạnh KẾT QUẢ 3 bản báo cáo đã xong)!",
                            "grammar": [
                                {
                                    "title": "Present Perfect Simple (have/has + V3) vs. Present Perfect Continuous (have/has been + V-ing)",
                                    "formula": "Simple: S + have/has + V3/ed (kết quả, số lượng, stative verbs)  |  Continuous: S + have/has + been + V-ing (quá trình, thời lượng liên tục)",
                                    "explanation": "1) Present Perfect Continuous nhấn mạnh QUÁ TRÌNH và thời gian hành động diễn ra liên tục từ quá khứ đến hiện tại (và có thể tiếp diễn). 2) Present Perfect Simple nhấn mạnh KẾT QUẢ đã đạt được (how many/how much) và là lựa chọn DUY NHẤT cho động từ trạng thái (know, be, own, believe, want). Với 'live' và 'work', cả hai thì đều tự nhiên khi đi với since/for.",
                                    "affirmative": "I have been studying UX design for six months, and I have completed three real projects.",
                                    "negative": "She hasn't been sleeping well lately because she has been preparing for finals.",
                                    "question": "How long have you been working in marketing? / How many clients have you worked with?",
                                    "comparison": "I've been reading this book (đang đọc dở, nhấn mạnh quá trình) vs. I've read this book twice (đã đọc xong hoàn toàn, nhấn mạnh số lần/kết quả).",
                                    "usage": "Giới thiệu kinh nghiệm đang làm (since/for), báo cáo tiến độ công việc tuần này và giải thích dấu hiệu hiện tại ('Why are you tired? — I've been coding since 7 a.m.').",
                                    "examples": [
                                        "Our team has been developing this learning app since January.",
                                        "So far this quarter, we have launched two major features.",
                                        "I have known my professor for four years. (KHÔNG dùng 'have been knowing'!)",
                                        "How long have you been preparing for the B1 exam?",
                                    ],
                                    "common_mistakes": [
                                        "Dùng Continuous với động từ trạng thái: ✗ 'I have been knowing him since 2020' -> ✓ 'I have known him since 2020'.",
                                        "Dùng Continuous khi nêu số lượng cụ thể đã hoàn thành: ✗ 'I have been sending five applications today' -> ✓ 'I have sent five applications today'.",
                                        "Nhầm 'since' và 'for': 'since 2021 / since last May' vs. 'for three years / for six months'.",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "Quy trình 3 bước chọn Simple hay Continuous",
                                "steps": [
                                    "Bước 1: Động từ có phải Stative Verb (know, have/own, believe, like, be)? -> CHẮC CHẮN chọn Simple.",
                                    "Bước 2: Câu có nêu số lượng/kết quả đã xong (3 emails, twice, 10 pages)? -> Chọn Simple.",
                                    "Bước 3: Muốn nhấn mạnh quá trình liên tục kéo dài (all morning, lately, for 2 hours)? -> Chọn Continuous.",
                                ],
                                "worked_example": "Tôi đã học tiếng Anh suốt 2 tiếng nay (quá trình) và đã thuộc 20 từ (kết quả) -> I have been studying English for two hours, and I have learned 20 words.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu cập nhật học tập của bạn",
                                "task": "Viết 1 câu Continuous (quá trình gần đây), 1 câu Simple (số lượng đã hoàn thành) và 1 câu Simple với động từ trạng thái 'know' hoặc 'want'.",
                                "self_check": ["Có vô tình chia 'been knowing' hoặc dùng Continuous với con số kết quả không?"],
                            },
                            "summary": [
                                "Continuous (have/has been + V-ing) = nhấn mạnh quá trình liên tục (How long? / all day / lately).",
                                "Simple (have/has + V3) = nhấn mạnh kết quả/số lượng (How many?) và bắt buộc cho Stative Verbs (know, own, believe).",
                            ],
                            "knowledge_connection": {
                                "previous": "Nâng cấp từ Present Perfect cơ bản (A2 Unit 6) lên phân biệt sắc thái Simple vs. Continuous bậc B1.",
                                "next": "Bài 2.3 đọc bài hướng dẫn viết CV & phỏng vấn việc làm sử dụng cả hai thì này.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U2.2] Chọn câu kết hợp Present Perfect Continuous (quá trình) & Simple (kết quả) ĐÚNG:",
                                [
                                    "She has been applying for jobs all month, and she has already received three interview invitations.",
                                    "She has been applying for jobs all month, and she has already been receiving three interview invitations.",
                                    "She has applied for jobs all month, and she has been knowing the hiring manager since 2022.",
                                    "She is applying for jobs since last month and received three invitations yet.",
                                ],
                                "She has been applying for jobs all month, and she has already received three interview invitations.",
                                "Quá trình nộp đơn suốt cả tháng dùng Continuous ('has been applying'); kết quả số lượng cụ thể 'three invitations' dùng Simple ('has received').",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "[B1 U2.2] Chọn câu ĐÚNG với động từ trạng thái 'know':",
                                [
                                    "I have known my career mentor for nearly five years.",
                                    "I have been knowing my career mentor for nearly five years.",
                                    "I know my career mentor since five years.",
                                    "I have known my career mentor since five years.",
                                ],
                                "I have known my career mentor for nearly five years.",
                                "'know' là stative verb nên không chia tiếp diễn; khoảng thời gian 'nearly five years' đi với 'for'.",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U2.2] Chia Present Perfect Continuous của 'work': 'How long have you ____ ____ on this research project?' (2 từ cách nhau 1 dấu cách)",
                                ["been working"],
                                "Cấu trúc nghi vấn Present Perfect Continuous: Have + you + been + V-ing ('been working').",
                                "been + V-ing",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u2-l3-modern-careers-reading",
                        "title": "Bài 2.3: Đọc hiểu — Vì sao bằng đại học không còn là yếu tố duy nhất khi tuyển dụng?",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài phân tích giáo dục – nghề nghiệp bậc B1 (~215 từ), nhận diện lập luận chính của nhà tuyển dụng và phân biệt quan điểm.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Đọc hiểu bài báo xu hướng nghề nghiệp có lập luận nhiều chiều (bằng cấp + kỹ năng thực hành + tự học).",
                                "Xác định mục đích chính của đoạn văn và nghĩa của cụm từ dựa vào ngữ cảnh.",
                            ],
                            "introduction": "Bài đọc này thảo luận một xu hướng tuyển dụng rất thực tế: 'skills-based hiring' (tuyển dụng dựa trên kỹ năng thực tế). Hãy chú ý cách tác giả cân bằng giữa giá trị của bằng đại học và vai trò của kỹ năng thực hành.",
                            "reading": {
                                "title": "Beyond the Diploma: What Employers Really Look For Today",
                                "text": "For decades, earning a university degree was seen as the safest ticket to a stable career. While academic qualifications still matter—especially in fields like medicine, law, and civil engineering—hiring managers in technology, business, and creative industries have been changing how they evaluate candidates.\n\nIn a recent regional survey of 300 recruiters, more than 70 percent reported that hands-on experience and transferable skills now carry as much weight as formal grades. Recruiters say they look closely at what applicants have actually built, organized, or improved. For instance, a graduate who has volunteered to manage a student club's budget or completed two short industry certificates often stands out more than someone with perfect test scores but zero teamwork experience.\n\nAt the same time, experts warn that formal education is not becoming useless. University teaches learners how to think critically, analyze complex information, and meet demanding deadlines. The most successful young professionals combine both worlds: they use their degree as a strong foundation while continuously updating their practical skills through workshops, internships, and self-directed projects.",
                                "translation": "Trong nhiều thập kỷ, sở hữu tấm bằng đại học được xem là tấm vé an toàn nhất cho một sự nghiệp ổn định. Dù bằng cấp học thuật vẫn rất quan trọng — đặc biệt ở các ngành như y khoa, luật và kỹ thuật xây dựng — các nhà tuyển dụng trong lĩnh vực công nghệ, kinh doanh và sáng tạo đã và đang thay đổi cách đánh giá ứng viên.\n\nTrong một khảo sát khu vực gần đây với 300 nhà tuyển dụng, hơn 70% cho biết kinh nghiệm thực hành trực tiếp và các kỹ năng chuyển đổi hiện có trọng lượng ngang bằng điểm số chính quy. Nhà tuyển dụng quan sát kỹ những gì ứng viên thực sự đã xây dựng, tổ chức hoặc cải tiến. Chẳng hạn, một sinh viên tốt nghiệp từng tình nguyện quản lý ngân sách câu lạc bộ hoặc hoàn thành hai chứng chỉ ngành ngắn hạn thường nổi bật hơn người có điểm thi tuyệt đối nhưng chưa từng có kinh nghiệm làm việc nhóm.\n\nĐồng thời, các chuyên gia cảnh báo rằng giáo dục chính quy không hề trở nên vô dụng. Đại học rèn luyện cho người học cách tư duy phản biện, phân tích thông tin phức tạp và hoàn thành những hạn chót khắt khe. Những chuyên gia trẻ thành công nhất biết kết hợp cả hai: họ dùng bằng cấp làm nền tảng vững chắc đồng thời liên tục cập nhật kỹ năng thực tế qua hội thảo, thực tập và các dự án tự triển khai.",
                                "key_vocabulary": [
                                    {"word": "carry weight", "meaning": "có sức nặng, có tầm ảnh hưởng quan trọng"},
                                    {"word": "stand out", "meaning": "nổi bật hơn so với số đông"},
                                    {"word": "think critically", "meaning": "tư duy phản biện"},
                                    {"word": "self-directed", "meaning": "tự định hướng, chủ động tự làm"},
                                ],
                                "strategy_tips": [
                                    "Chú ý cụm cân bằng quan điểm 'While...' (đoạn 1) và 'At the same time...' (đoạn 3) — tác giả KHÔNG phủ nhận bằng đại học mà khuyên KẾT HỢP cả hai.",
                                ],
                                "comprehension_questions": [
                                    "In which fields do academic qualifications remain especially important according to paragraph 1?",
                                    "Why do experts say formal university education is still valuable?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Nhận diện bẫy 'quá cực đoan' trong câu hỏi đọc hiểu B1",
                                "steps": [
                                    "Các đáp án chứa từ cực đoan ('useless', 'never', 'only') thường SAI khi bài viết có quan điểm cân bằng.",
                                    "Kiểm tra đoạn 3: 'formal education is not becoming useless' -> loại ngay đáp án nói bằng đại học vô dụng!",
                                ],
                                "worked_example": "Quan điểm tác giả: kết hợp nền tảng đại học + kỹ năng thực chiến liên tục.",
                            },
                            "independent_practice": {
                                "title": "Liên hệ bản thân",
                                "task": "Nêu 1 dự án thực tế hoặc kỹ năng chuyển đổi giúp bạn nổi bật ('stand out') khi nộp hồ sơ.",
                                "self_check": ["Bạn đã dùng đúng cụm 'hands-on experience' hoặc 'stand out' chưa?"],
                            },
                            "summary": [
                                "Xu hướng tuyển dụng hiện đại coi trọng sự kết hợp giữa nền tảng đại học và kinh nghiệm thực hành + kỹ năng chuyển đổi.",
                                "Cụm từ học thuật hữu ích: carry weight, stand out, think critically, self-directed.",
                            ],
                            "knowledge_connection": {
                                "previous": "Vận dụng toàn bộ từ vựng Bài 2.1 và Present Perfect Continuous ('have been changing') của Bài 2.2.",
                                "next": "Bài 2.4 luyện nghe cuộc trò chuyện tư vấn hướng nghiệp giữa sinh viên và cố vấn nghề nghiệp.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U2.3] Kết luận chính của bài đọc về mối quan hệ giữa bằng đại học và kỹ năng thực hành là gì?",
                                [
                                    "Formal degrees remain a strong foundation, and combining them with practical skills brings the best results.",
                                    "University degrees have become completely obsolete and offer no measurable advantage in any modern career.",
                                    "Modern recruiters focus exclusively on perfect university exam grades while ignoring project experience.",
                                    "Regulated professions such as medicine and law have replaced formal degrees with short online badges.",
                                ],
                                "Formal degrees remain a strong foundation, and combining them with practical skills brings the best results.",
                                "Đoạn 3 chốt rõ: 'The most successful young professionals combine both worlds: they use their degree as a strong foundation while continuously updating their practical skills.'",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U2.3] Theo khảo sát 300 nhà tuyển dụng, điều gì có trọng lượng tương đương điểm số chính quy?",
                                [
                                    "Hands-on experience and transferable skills",
                                    "The distance between the applicant's home and office",
                                    "How many languages the applicant speaks fluently",
                                    "Only the ranking of the applicant's high school",
                                ],
                                "Hands-on experience and transferable skills",
                                "Đoạn 2 nêu: 'more than 70 percent reported that hands-on experience and transferable skills now carry as much weight as formal grades.'",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U2.3] Bài đọc khẳng định các chuyên gia cho rằng giáo dục đại học đang dần trở nên vô ích.",
                                False,
                                "Sai — bài đọc nói ngược lại: 'experts warn that formal education is not becoming useless.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u2-l4-career-advisor-listening",
                        "title": "Bài 2.4: Luyện nghe — Buổi tư vấn nghề nghiệp & Chỉnh sửa CV",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu buổi trao đổi giữa sinh viên năm cuối và cố vấn nghề nghiệp, xác định điểm mạnh hiện có và 2 điểm cần cải thiện trên CV.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Bắt chính xác góp ý xây dựng (constructive feedback) trong hội thoại học thuật – nghề nghiệp.",
                                "Phân biệt điều sinh viên ĐÃ làm tốt với điều cố vấn ĐỀ XUẤT bổ sung.",
                            ],
                            "introduction": "Khi nghe buổi tư vấn, cố vấn thường khen 1–2 điểm trước rồi mới đưa ra đề xuất sửa ('One thing I'd change is...'). Hãy ghi chú tách biệt 2 cột: Điểm mạnh vs. Việc cần sửa!",
                            "listening": _b1_listening(
                                "Sinh viên năm cuối Bảo gặp cô Hannah — cố vấn nghề nghiệp của trường — để xin góp ý CV trước hội chợ việc làm.",
                                "Advisor: Thanks for bringing your CV, Bao. You've clearly been keeping busy! Your bachelor's degree progress looks solid, and I'm impressed that you've earned a certificate in Excel and SQL.\nBao: Thanks, Ms. Hannah. I've been applying to business analyst internships for six weeks, but I haven't heard back from many companies yet. What am I missing?\nAdvisor: Two things stand out right away. First, your job descriptions only list duties, like 'helped with reports.' Recruiters want measurable results—for example, 'analyzed weekly sales data and cut reporting time by 20 percent.'\nBao: Oh, I see! I definitely have real numbers from my part-time project last summer.\nAdvisor: Great—add those numbers! Second, you've been volunteering as treasurer for the debate club for two years, right? Move that higher up under 'Leadership Experience' because budgeting and communication are strong transferable skills.\nBao: That makes a lot of sense. I'll revise my CV tonight and bring it to Thursday's career fair.",
                                "Cố vấn: Cảm ơn Bảo đã mang CV tới. Rõ ràng em đã rất năng động! Tiến độ bằng cử nhân của em rất vững, và cô ấn tượng khi em đã có chứng chỉ Excel và SQL.\nBảo: Em cảm ơn cô Hannah. Em đã nộp đơn thực tập phân tích kinh doanh suốt sáu tuần nay nhưng chưa thấy nhiều công ty phản hồi. Em đang thiếu gì ạ?\nCố vấn: Có hai điểm nổi bật ngay lập tức. Thứ nhất, phần mô tả công việc của em chỉ liệt kê đầu việc như 'hỗ trợ làm báo cáo'. Nhà tuyển dụng muốn thấy kết quả đo lường được — ví dụ như 'phân tích số liệu bán hàng tuần và giảm 20% thời gian lập báo cáo'.\nBảo: Ồ, em hiểu rồi! Em chắc chắn có số liệu thật từ dự án bán thời gian mùa hè trước.\nCố vấn: Tuyệt — hãy thêm những con số đó vào! Thứ hai, em đã làm thủ quỹ tình nguyện cho câu lạc bộ tranh biện hai năm rồi đúng không? Hãy đưa mục đó lên cao hơn dưới tiêu đề 'Kinh nghiệm Lãnh đạo' vì lập ngân sách và giao tiếp là những kỹ năng chuyển đổi rất mạnh.\nBảo: Nghe hợp lý quá ạ. Tối nay em sẽ sửa lại CV để mang đến hội chợ việc làm thứ Năm.",
                                [
                                    "haven't heard back from (chưa nhận được phản hồi từ)",
                                    "measurable results (kết quả đo lường được)",
                                    "cut reporting time by 20 percent (giảm 20% thời gian lập báo cáo)",
                                    "move that higher up (đưa mục đó lên vị trí cao hơn)",
                                ],
                                "Chú ý từ báo hiệu danh sách 'Two things stand out right away. First,... Second,...' để ghi trọn vẹn cả 2 khuyến nghị.",
                            ),
                            "guided_practice": {
                                "title": "Tổng hợp góp ý CV từ hội thoại",
                                "steps": [
                                    "Điểm mạnh: Bằng cử nhân vững + chứng chỉ Excel & SQL.",
                                    "Cần sửa 1: Thay mô tả chung chung bằng kết quả có con số đo lường được (measurable results).",
                                    "Cần sửa 2: Đưa kinh nghiệm 2 năm thủ quỹ CLB tranh biện lên mục Leadership Experience.",
                                ],
                                "worked_example": "Bao đã nộp đơn bao lâu rồi? -> For six weeks.",
                            },
                            "independent_practice": {
                                "title": "Nâng cấp 1 dòng mô tả công việc của chính bạn",
                                "task": "Chuyển một câu mô tả chung chung ('I helped with...') sang câu có động từ mạnh + kết quả cụ thể.",
                                "self_check": ["Câu viết lại của bạn có dùng động từ quá khứ mạnh (organized, analyzed, improved, led) không?"],
                            },
                            "summary": [
                                "Cụm từ phỏng vấn – tuyển dụng rất hay gặp: hear back from, measurable results, leadership experience, career fair.",
                            ],
                            "knowledge_connection": {
                                "previous": "Áp dụng Present Perfect Continuous ('have been applying', 'have been volunteering') vào hội thoại tư vấn thực tế.",
                                "next": "Bài 2.5 luyện Nói phỏng vấn câu hỏi 'Tell me about your background' và Viết thư ứng tuyển (Cover Letter) ngắn 140 từ.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U2.4] Hai điểm chính cô Hannah khuyên Bảo sửa trên CV là gì?",
                                [
                                    "Add measurable results with numbers and move his club treasurer role higher under Leadership Experience",
                                    "Remove his Excel certificate and hide his part-time project from last summer",
                                    "Apply strictly to large commercial banks and skip Thursday's campus career fair altogether",
                                    "Expand his CV to three full pages by adding detailed paragraphs about his high school hobbies",
                                ],
                                "Add measurable results with numbers and move his club treasurer role higher under Leadership Experience",
                                "Cô Hannah nêu rõ 2 điểm: thêm 'measurable results' và đưa vai trò thủ quỹ CLB lên mục 'Leadership Experience'.",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U2.4] Bảo đã nộp đơn xin thực tập phân tích kinh doanh được bao lâu rồi?",
                                ["For six weeks", "For two years", "Since Thursday", "For six months"],
                                "For six weeks",
                                "Bảo nói: 'I've been applying to business analyst internships for six weeks'.",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U2.4] Bảo chưa có bất kỳ số liệu thực tế nào từ dự án bán thời gian mùa hè trước.",
                                False,
                                "Sai — Bảo xác nhận: 'I definitely have real numbers from my part-time project last summer.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u2-l5-interview-cover-letter",
                        "title": "Bài 2.5: Nói & Viết — Trả lời phỏng vấn nền tảng bản thân & Viết thư ứng tuyển (Cover Letter)",
                        "skill_focus": "mixed",
                        "objective": "Trả lời trôi chảy câu hỏi phỏng vấn 'Tell me about your background' và viết Cover Letter ngắn chuẩn chỉnh (130–160 từ) bằng văn phong bán trang trọng.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Trình bày phần giới thiệu bản thân phỏng vấn theo công thức Present -> Past -> Future trong 60 giây.",
                                "Viết thư ứng tuyển ngắn gọn gồm 4 phần chuẩn mực: vị trí ứng tuyển, học vấn & kỹ năng nổi bật, thành tựu đo lường được và lời kết lịch sự.",
                            ],
                            "introduction": "Cover Letter không phải là bản chép lại CV — nó là cầu nối giải thích VÌ SAO kỹ năng và quá trình học của bạn khớp với vị trí đang ứng tuyển. Đây là kỹ năng viết thiết yếu của bậc CEFR B1.",
                            "speaking": {
                                "topic": "Trả lời câu hỏi phỏng vấn: 'Tell me a little about your background and why you're interested in this role.'",
                                "scenario": "Bạn đang phỏng vấn cho vị trí thực tập sinh hoặc nhân viên mới ra trường tại một công ty quốc tế.",
                                "useful_phrases": [
                                    "I'm currently a final-year student specializing in...",
                                    "Over the past year, I've been developing hands-on experience in...",
                                    "Last summer, I completed a project where I improved... by...",
                                    "I'm particularly excited about this role because it aligns with my goal of...",
                                ],
                                "prompts": [
                                    "Present: What are you currently studying or doing?",
                                    "Past: Highlight one measurable achievement or transferable skill.",
                                    "Future: Explain why this specific position fits your career path.",
                                ],
                                "sample_dialogue": [
                                    "Interviewer: Thanks for coming in, Linh. Could you briefly introduce your background?",
                                    "Linh: Thank you for having me. I'm currently finishing my bachelor's degree in Information Systems, where I specialize in data analysis.",
                                    "Interviewer: What practical experience have you gained so far?",
                                    "Linh: Over the past six months, I've been working part-time as a research assistant. I organized survey data from 400 students and earned an online SQL certificate.",
                                    "Interviewer: Why do you want to join our team?",
                                    "Linh: I admire how your company uses data to improve education, and I'd love to contribute my analytical and teamwork skills here.",
                                ],
                                "pronunciation_focus": "Giữ nhịp nói ổn định, tránh ngập ngừng 'uhm/ah'; nhấn rõ động từ thành tựu ('ORganized', 'EARNed', 'SPEcialize').",
                                "tips": "Áp dụng đúng tỷ lệ Present (20 giây) -> Past achievement (25 giây) -> Future fit (15 giây).",
                            },
                            "writing": {
                                "task": "Viết một thư ứng tuyển ngắn (130–160 từ) xin vị trí thực tập hoặc nhân viên tập sự trong lĩnh vực bạn quan tâm, nêu rõ học vấn, 1 kết quả cụ thể và lý do phù hợp.",
                                "word_count_target": "130–160 từ",
                                "structure_guide": [
                                    "Lời chào trang trọng: Dear Hiring Manager,",
                                    "Đoạn 1: Nêu rõ vị trí ứng tuyển và nền tảng hiện tại (degree / specialize in).",
                                    "Đoạn 2: Nêu kinh nghiệm thực tế gần đây (Present Perfect Continuous / Past Simple) kèm ít nhất 1 kết quả cụ thể.",
                                    "Đoạn 3: Kết nối kỹ năng chuyển đổi với công ty & lời cảm ơn + mong được phỏng vấn.",
                                    "Kết thư: Sincerely, / Kind regards, [Họ tên].",
                                ],
                                "checklist": [
                                    "Dùng văn phong chuyên nghiệp (tránh tiếng lóng, viết tắt quá thân mật)?",
                                    "Phân biệt đúng Present Perfect Simple/Continuous và Past Simple?",
                                    "Có ít nhất 1 kết quả hoặc kỹ năng cụ thể thay vì khen chung chung?",
                                ],
                                "sample_answer": "Dear Hiring Manager,\n\nI am writing to apply for the Junior Marketing Intern position advertised on your company website. I am currently a third-year student pursuing a bachelor's degree in Business Administration, specializing in digital communication.\n\nOver the past year, I have been managing social media campaigns for our university entrepreneurship club. Last semester, my team redesigned our event promotion strategy and increased student attendance by 35 percent. In addition to this hands-on experience, I have recently completed an online certificate in content analytics, which strengthened my writing and reporting skills.\n\nI admire your agency's creative approach to local brands, and I would love to bring my transferable skills in teamwork, research, and bilingual communication to your projects. Thank you for considering my application. I look forward to the opportunity to discuss my background in an interview.\n\nSincerely,\nMinh Tran",
                                "sample_vi": "Kính gửi Bộ phận Tuyển dụng,\n\nTôi viết thư này để ứng tuyển vị trí Thực tập sinh Marketing Tập sự được đăng trên trang web của quý công ty. Hiện tôi là sinh viên năm ba đang theo học bằng cử nhân Quản trị Kinh doanh, chuyên ngành truyền thông số.\n\nTrong suốt một năm qua, tôi đã phụ trách các chiến dịch mạng xã hội cho câu lạc bộ khởi nghiệp của trường. Học kỳ trước, nhóm tôi đã thiết kế lại chiến lược quảng bá sự kiện và tăng lượng sinh viên tham dự lên 35%. Bên cạnh kinh nghiệm thực hành trực tiếp này, tôi vừa hoàn thành chứng chỉ trực tuyến về phân tích nội dung, giúp củng cố kỹ năng viết và báo cáo.\n\nTôi rất ngưỡng mộ cách tiếp cận sáng tạo của công ty đối với các thương hiệu địa phương và mong muốn đóng góp các kỹ năng làm việc nhóm, nghiên cứu và giao tiếp song ngữ vào các dự án của công ty. Cảm ơn anh/chị đã xem xét hồ sơ của tôi. Tôi rất mong có cơ hội trao đổi thêm trong một buổi phỏng vấn.\n\nTrân trọng,\nMinh Tran",
                                "common_errors": [
                                    "Viết 'I look forward to hear from you' -> SAI! Sau 'look forward to' là giới từ 'to' nên BẮT BUỘC dùng V-ing hoặc danh từ ('I look forward to hearing from you' / 'to the opportunity').",
                                ],
                            },
                            "guided_practice": {
                                "title": "Tránh lỗi kinh điển ở câu kết thư trang trọng",
                                "steps": [
                                    "Cụm chuẩn 1: 'I look forward to hearing from you.' (sau 'to' là V-ing!).",
                                    "Cụm chuẩn 2: 'I look forward to the opportunity to discuss...'",
                                    "Mở bằng 'Dear Hiring Manager,' -> Kết bằng 'Sincerely,' hoặc 'Kind regards,'.",
                                ],
                                "worked_example": "✗ I look forward to meet you -> ✓ I look forward to meeting you.",
                            },
                            "independent_practice": {
                                "title": "Soạn Cover Letter 140 từ của chính bạn",
                                "task": "Chọn 1 vị trí thực tập hoặc công việc mơ ước và viết đủ 3 đoạn ngắn theo structure_guide.",
                                "self_check": ["Bạn đã kiểm tra 'look forward to + V-ing/N' và ít nhất 1 thành tựu cụ thể chưa?"],
                            },
                            "summary": [
                                "Phỏng vấn hiệu quả theo trục Present -> Past (có số liệu) -> Future (lý do phù hợp).",
                                "Cover Letter chuẩn B1 cần súc tích (130–160 từ), dùng động từ hành động mạnh và kết thúc bằng 'I look forward to + V-ing/N'.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp toàn bộ Unit 2 và Chương 1 (Trải nghiệm bước ngoặt & Nền tảng sự nghiệp).",
                                "next": "Hoàn thành bài kiểm tra Unit 2 & Chương 1 để sang Chương 2 (Giao tiếp Công sở & Các mối quan hệ xã hội)!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U2.5] Chọn câu kết thư ứng tuyển ĐÚNG ngữ pháp và lịch sự nhất:",
                                [
                                    "Thank you for considering my application. I look forward to hearing from you.",
                                    "Thank you for consider my application. I look forward to hear from you.",
                                    "Thanks for reading this! Call me maybe soon.",
                                    "I am looking forward to meet with you yesterday.",
                                ],
                                "Thank you for considering my application. I look forward to hearing from you.",
                                "Sau giới từ 'for' ('considering') và sau 'look forward to' ('hearing') đều bắt buộc dùng V-ing.",
                                "grammar_practice",
                                10,
                            ),
                            _order(
                                "[B1 U2.5] Sắp xếp thành câu mở đầu thư ứng tuyển chuẩn mực:",
                                ["I", "am", "writing", "to", "apply", "for", "the", "Marketing", "Intern", "position."],
                                "Mẫu câu mở Cover Letter chuẩn: 'I am writing to apply for the [Tên vị trí] position.'",
                                15,
                            ),
                            _fill(
                                "[B1 U2.5] Điền dạng đúng của 'hear': 'I look forward to ____ from your hiring team soon.'",
                                ["hearing"],
                                "'to' trong 'look forward to' là giới từ -> theo sau bằng V-ing ('hearing').",
                                "1 từ dạng V-ing",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B1 Unit 2 Assessment] Chọn câu phân biệt đúng Present Perfect Simple và Continuous:",
                        [
                            "Minh has been coding since 8 a.m., and he has already fixed four critical bugs.",
                            "Minh has been coding since 8 a.m., and he has already been fixing four critical bugs.",
                            "Minh has been knowing his supervisor for three years.",
                            "Minh coded since 8 a.m. and already fixes four bugs.",
                        ],
                        "Minh has been coding since 8 a.m., and he has already fixed four critical bugs.",
                        "Quá trình liên tục từ 8h sáng dùng Continuous ('has been coding'); số lượng kết quả đã hoàn thành 'four critical bugs' dùng Simple ('has fixed').",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[B1 Unit 2 Assessment] Chọn câu dùng đúng từ vựng học vấn – nghề nghiệp:",
                        [
                            "She holds a master's degree in Education and specializes in curriculum design.",
                            "She holds a master's certificate in Education and specializes on curriculum design.",
                            "He promoted to senior designer after gaining many hands-on experiences.",
                            "Transferable skills can only be used in one single technical job.",
                        ],
                        "She holds a master's degree in Education and specializes in curriculum design.",
                        "Bằng thạc sĩ là 'master's degree in...'; chuyên sâu là 'specialize in...'.",
                        "vocabulary_practice",
                        15,
                    ),
                    _fill(
                        "[B1 Unit 2 Assessment] Điền 1 từ: 'Thank you for ____ my application for the analyst role.' (dạng đúng của consider)",
                        ["considering"],
                        "Sau giới từ 'for' luôn dùng V-ing ('considering').",
                        "V-ing của consider",
                        15,
                    ),
                    _tf(
                        "[B1 Unit 2 Assessment] Động từ trạng thái 'know' có thể chia ở thì Present Perfect Continuous ('I have been knowing him for 5 years').",
                        False,
                        "Sai — 'know' là stative verb, KHÔNG chia dạng tiếp diễn; phải dùng 'I have known him for 5 years'.",
                        15,
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[B1 Chương 1] Chọn câu phối hợp Narrative Tenses và từ vựng bước ngoặt ĐÚNG:",
                [
                    "By the time she got promoted, she had already overcome several major setbacks.",
                    "By the time she had got promoted, she already overcomed several setbacks.",
                    "By the time she got promoted, she has already overcome several setbacks.",
                    "By the time she promoted, she had already overcame several setbacks.",
                ],
                "By the time she got promoted, she had already overcome several major setbacks.",
                "Mốc quá khứ 'got promoted' (bị động) + hành động xảy ra trước đó 'had already overcome' (V3 của overcome là 'overcome').",
                "grammar_practice",
                15,
            ),
            _mcq(
                "[B1 Chương 1] Chọn câu ĐÚNG ngữ pháp hoàn toàn:",
                [
                    "I have been studying Spanish for eight months, and I have passed two progress tests so far.",
                    "I have been knowing my colleague since four years ago, and we have worked on three projects.",
                    "I have applied for this internship last Monday, and I already have sent two follow-up emails.",
                    "I look forward to hear from you soon after the final interview for the Spanish coordinator role.",
                ],
                "I have been studying Spanish for eight months, and I have passed two progress tests so far.",
                "Quá trình liên tục -> Continuous ('have been studying'); kết quả số lượng -> Simple ('have passed').",
                "grammar_practice",
                15,
            ),
            _fill(
                "[B1 Chương 1] Điền 1 từ thích hợp: 'It took Lan a few weeks to ____ to the fast pace of her new job.'",
                ["adapt"],
                "Cụm từ chuẩn là 'adapt to' (thích nghi với).",
                "5 chữ cái",
                15,
            ),
            _order(
                "[B1 Chương 1] Sắp xếp thành câu hoàn chỉnh chuẩn B1:",
                ["We", "had", "already", "finished", "the", "slides", "before", "the", "meeting", "started."],
                "Past Perfect ('had already finished') cho hành động hoàn tất trước 'before the meeting started'.",
                15,
            ),
        ],
    },
    # =========================================================================
    # MODULE 2: PROFESSIONAL COMMUNICATION & RELATIONSHIPS (UNITS 3–4)
    # =========================================================================
    {
        "title": "Chương 2: Giao tiếp Công sở & Các mối quan hệ Xã hội",
        "description": "Điều phối lịch làm việc, dự án bằng các thì tương lai nâng cao, viết email cập nhật tiến độ chuyên nghiệp và tường thuật lại trao đổi, yêu cầu bằng Reported Speech.",
        "objectives": [
            "Sử dụng linh hoạt 4 sắc thái tương lai trong công việc (will, be going to, Present Continuous, Present Simple cho thời gian biểu).",
            "Nghe hiểu và xử lý tình huống đổi lịch họp, sắp xếp thứ tự ưu tiên và viết email cập nhật tiến độ chuẩn công sở.",
            "Tường thuật chính xác lời nói, câu hỏi và yêu cầu bằng Reported Speech (say/tell/ask + lùi thì & đổi trạng từ).",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 3: WORKPLACE COMMUNICATION & PROJECT TEAMWORK
            # -----------------------------------------------------------------
            {
                "title": "Unit 3: Workplace Communication & Project Teamwork",
                "description": "Từ vựng quản lý dự án – họp hành, phân biệt 4 dạng diễn đạt tương lai công sở, nghe đổi lịch họp và viết email tiến độ chuyên nghiệp.",
                "lessons": [
                    {
                        "slug": "en-b1-u3-l1-workplace-teamwork-vocab",
                        "title": "Bài 3.1: Quản lý Dự án, Thứ tự Ưu tiên & Hợp tác Công sở",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng thành thạo từ vựng điều phối công việc B1 (prioritize, reschedule, collaborate, agenda, follow up).",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Diễn đạt chính xác các hoạt động điều phối nhóm bằng động từ công sở chuẩn (prioritize, reschedule, collaborate with, follow up on).",
                                "Phân biệt từ vựng họp hành hay dùng: agenda (chương trình họp), minutes (biên bản họp), milestone (cột mốc dự án).",
                            ],
                            "introduction": "Trong môi trường làm việc bằng tiếng Anh, nói rõ ai làm gì, việc nào cần ưu tiên trước (prioritize) và khi nào dời lịch họp (reschedule) giúp cả nhóm tiết kiệm hàng giờ trao đổi qua lại.",
                            "vocabulary": [
                                {
                                    "word": "prioritize",
                                    "reading": "/praɪˈɔːr.ə.taɪz/",
                                    "pos": "verb",
                                    "meaning": "sắp xếp thứ tự ưu tiên, làm việc quan trọng trước",
                                    "example": "With the launch two days away, we need to prioritize fixing critical bugs.",
                                    "example_vi": "Chỉ còn hai ngày nữa là ra mắt, chúng ta cần ưu tiên sửa các lỗi nghiêm trọng trước.",
                                    "collocations": ["prioritize tasks", "top priority", "set clear priorities"],
                                    "context": "Động từ rất hữu ích khi phải chọn việc quan trọng giữa nhiều hạn chót cùng lúc.",
                                    "common_mistake": "Quên cấu trúc danh từ: 'a top priority' (ưu tiên hàng đầu) vs. động từ 'prioritize'.",
                                },
                                {
                                    "word": "reschedule",
                                    "reading": "/ˌriːˈskedʒ.uːl/",
                                    "pos": "verb",
                                    "meaning": "dời lịch sang một thời điểm khác",
                                    "example": "Could we reschedule tomorrow's review meeting to Thursday afternoon?",
                                    "example_vi": "Chúng ta có thể dời cuộc họp duyệt bài ngày mai sang chiều thứ Năm không?",
                                    "collocations": ["reschedule a meeting to...", "reschedule an appointment"],
                                    "context": "Lịch sự và chính xác hơn 'change the meeting'; luôn dùng giới từ 'to' trước thời gian mới.",
                                    "common_mistake": "Dùng 'cancel' (hủy luôn) khi thực ra chỉ muốn 'reschedule' (dời sang giờ khác).",
                                },
                                {
                                    "word": "collaborate",
                                    "reading": "/kəˈlæb.ə.reɪt/",
                                    "pos": "verb",
                                    "meaning": "hợp tác chặt chẽ cùng tạo ra kết quả chung",
                                    "example": "The design team collaborated closely with QA engineers on the mobile layout.",
                                    "example_vi": "Đội thiết kế đã hợp tác chặt chẽ với các kỹ sư QA về bố cục di động.",
                                    "collocations": ["collaborate with someone on something", "cross-team collaboration"],
                                    "context": "Cấu trúc chuẩn: collaborate WITH [ai] ON [dự án/chủ đề].",
                                    "common_mistake": "Viết thừa 'collaborate together' (vì 'collaborate' đã bao hàm nghĩa cùng nhau!).",
                                },
                                {
                                    "word": "agenda",
                                    "reading": "/əˈdʒen.də/",
                                    "pos": "noun",
                                    "meaning": "chương trình nghị sự, danh sách các mục cần bàn trong cuộc họp",
                                    "example": "Please send the meeting agenda at least two hours before we start.",
                                    "example_vi": "Vui lòng gửi chương trình cuộc họp trước khi bắt đầu ít nhất hai tiếng.",
                                    "collocations": ["on the agenda", "set the agenda", "stick to the agenda"],
                                    "context": "Phân biệt với 'meeting minutes' (biên bản ghi lại kết quả SAU cuộc họp).",
                                    "common_mistake": "Nhầm 'agenda' (kế hoạch TRƯỚC họp) với 'minutes' (tóm tắt SAU họp).",
                                },
                                {
                                    "word": "follow up",
                                    "reading": "/ˈfɑː.loʊ ʌp/",
                                    "pos": "phrasal verb",
                                    "meaning": "theo sát, hỏi lại hoặc gửi thông tin tiếp theo sau cuộc trao đổi trước",
                                    "example": "I'm writing to follow up on the budget proposal we discussed on Monday.",
                                    "example_vi": "Tôi viết email này để theo sát đề xuất ngân sách mà chúng ta đã bàn hôm thứ Hai.",
                                    "collocations": ["follow up on an email/request", "follow up with a client", "a follow-up meeting"],
                                    "context": "follow up ON [việc/đề xuất] vs. follow up WITH [người/khách hàng].",
                                    "common_mistake": "Quên giới từ 'on/with': ✗ 'follow up the client' -> ✓ 'follow up with the client'.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Ghép đúng giới từ cho 4 động từ công sở B1",
                                "steps": [
                                    "reschedule [cuộc họp] TO [thời điểm mới].",
                                    "collaborate WITH [đồng nghiệp] ON [dự án].",
                                    "follow up ON [vấn đề] / follow up WITH [người].",
                                ],
                                "worked_example": "Tôi đang theo sát bản đề xuất với khách hàng -> I'm following up on the proposal with the client.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 dòng tin nhắn Slack/Teams công sở",
                                "task": "Viết 1 tin nhắn xin dời họp (reschedule), 1 tin nhắn gửi agenda, và 1 tin nhắn hỏi tiến độ (follow up on).",
                                "self_check": ["Bạn đã tránh lỗi thừa từ 'collaborate together' và dùng đúng giới từ chưa?"],
                            },
                            "summary": [
                                "prioritize (ưu tiên), reschedule to (dời lịch sang), collaborate with... on... (hợp tác), agenda (chương trình họp), follow up on/with (theo sát).",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết nối từ vựng văn phòng A2 (colleague, deadline) lên ngôn ngữ điều phối dự án chuyên nghiệp B1.",
                                "next": "Bài 3.2 hệ thống hóa 4 thì tương lai trong lịch trình & cam kết công việc.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U3.1] Chọn câu công sở sử dụng đúng từ vựng và giới từ:",
                                [
                                    "I'm emailing to follow up on the agenda we need to finalize before Thursday.",
                                    "I'm emailing to follow up the agenda and collaborate together on it.",
                                    "Could we cancel the meeting to 3 p.m. instead of 10 a.m.?",
                                    "Before the meeting starts, please send everyone the meeting minutes.",
                                ],
                                "I'm emailing to follow up on the agenda we need to finalize before Thursday.",
                                "'follow up on + sự việc' chuẩn xác; trước cuộc họp gửi 'agenda' (không phải 'minutes'); dời giờ dùng 'reschedule'.",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U3.1] Điền 1 động từ đúng: 'Because the client is traveling, we need to ____ the workshop to next Tuesday.'",
                                ["reschedule"],
                                "'reschedule ... to ...' nghĩa là dời lịch sang thời điểm khác.",
                                "Bắt đầu bằng re...",
                                10,
                            ),
                            _match(
                                "[B1 U3.1] Nối cụm từ công sở với mục đích sử dụng đúng:",
                                {
                                    "agenda": "danh sách các nội dung sẽ thảo luận trong họp",
                                    "prioritize": "xác định và làm việc quan trọng nhất trước",
                                    "collaborate with": "hợp tác cùng đồng nghiệp hoặc nhóm khác",
                                    "follow up on": "nhắc lại và kiểm tra tiến độ một vấn đề đã trao đổi",
                                },
                                "Làm chủ 4 từ này giúp giao tiếp bằng email và họp nhóm tự nhiên ở bậc B1.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u3-l2-future-forms-workplace-grammar",
                        "title": "Bài 3.2: Ngữ pháp — 4 Sắc thái Tương lai trong Công việc (Present Simple / Continuous / going to / will)",
                        "skill_focus": "grammar",
                        "objective": "Chọn chính xác 1 trong 4 dạng tương lai theo mức độ cố định của lịch trình, kế hoạch, lời hứa và mệnh đề thời gian (when / as soon as / until).",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt chuẩn xác Present Simple cho thời gian biểu cố định ('The flight departs at 6:30') với Present Continuous cho lịch hẹn cá nhân ('I'm meeting the client at 2').",
                                "Phân biệt 'be going to' (dự định/kế hoạch nhóm + dự đoán có bằng chứng) với 'will' (lời hứa, đề nghị giúp, quyết định ngay lúc họp).",
                                "Áp dụng quy tắc mệnh đề thời gian tương lai: sau when, as soon as, before, after, until LUÔN chia Hiện tại đơn (KHÔNG dùng 'will').",
                            ],
                            "introduction": "Trong phòng họp, nói 'I'll send you the file right away' (lời hứa tức thời) khác hẳn 'I'm meeting the designer at 3 p.m.' (lịch đã chốt) và 'The webinar starts at 9:00 a.m.' (lịch phát sóng cố định). Bài học này giúp bạn chọn chính xác từng sắc thái!",
                            "grammar": [
                                {
                                    "title": "4 Future Forms & Future Time Clauses (when / as soon as / until)",
                                    "formula": "Lịch cố định: Present Simple | Lịch hẹn đã chốt: Present Continuous | Dự định/Bằng chứng: be going to | Tức thời/Lời hứa: will | Mệnh đề thời gian: when/as soon as/until + Present Simple",
                                    "explanation": "1) Present Simple dùng cho giờ tàu xe, giờ hội thảo, lịch mở cửa cố định. 2) Present Continuous dùng cho cuộc hẹn đã chốt thời gian với người khác. 3) 'be going to' dùng cho kế hoạch đã bàn trước hoặc dự đoán dựa trên dấu hiệu thấy rõ. 4) 'will' dùng cho lời hứa, quyết định nảy ra ngay trong cuộc nói chuyện, hoặc dự đoán theo ý kiến ('I think/expect... will'). 5) Trong mệnh đề bắt đầu bằng when, as soon as, until, before, after nói về tương lai, ta dùng HIỆN TẠI ĐƠN.",
                                    "affirmative": "As soon as the designer finishes the mockups, I'll share them with the client.",
                                    "negative": "We won't launch the update until QA approves the final checklist.",
                                    "question": "What time does the keynote session start tomorrow? / Are you attending the sprint review at 3?",
                                    "comparison": "Look at the bug list—we're going to miss Friday's deadline (có bằng chứng rõ trước mắt) vs. Don't worry, I'll stay an extra hour to help you fix it (đề nghị giúp ngay lúc nói).",
                                    "usage": "Điều phối lịch họp, cam kết giao việc và viết kế hoạch triển khai dự án.",
                                    "examples": [
                                        "The quarterly town hall begins at 10:00 a.m. sharp on Monday.",
                                        "I'm having a one-on-one review with my manager this afternoon.",
                                        "Our team is going to redesign the onboarding screen next month.",
                                        "I'll email you the updated agenda as soon as I return to my desk.",
                                    ],
                                    "common_mistakes": [
                                        "Dùng 'will' sau as soon as / when / until: ✗ 'I'll call you as soon as I will arrive' -> ✓ 'I'll call you as soon as I arrive'.",
                                        "Dùng Present Simple cho quyết định tức thời: ✗ 'Wait, I carry that projector for you' -> ✓ 'Wait, I'll carry that projector for you'.",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "Bản đồ quyết định nhanh chọn dạng Tương lai",
                                "steps": [
                                    "Giờ tàu/máy bay/hội thảo cố định -> Present Simple ('starts', 'leaves').",
                                    "Cuộc hẹn đã lên lịch với người khác -> Present Continuous ('I'm meeting...').",
                                    "Kế hoạch/dự định sẵn hoặc dấu hiệu rõ -> be going to.",
                                    "Lời hứa/giúp ngay lúc nói -> will.",
                                    "Sau when / as soon as / until -> LUÔN chia Hiện tại đơn!",
                                ],
                                "worked_example": "Ngay khi báo cáo sẵn sàng, tôi sẽ gửi cho bạn -> As soon as the report is ready, I'll send it to you.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu kế hoạch công việc ngày mai",
                                "task": "Dùng 1 câu Present Simple (giờ họp cố định), 1 câu Present Continuous (hẹn ai đó) và 1 câu có 'as soon as + Present Simple, I'll...'.",
                                "self_check": ["Kiểm tra xem có từ 'will' nào lọt vào sau 'as soon as / until / when' không?"],
                            },
                            "summary": [
                                "4 sắc thái tương lai công sở: Timetable (Present Simple) -> Arrangement (Present Continuous) -> Intention/Evidence (going to) -> Promise/Instant decision (will).",
                                "Mệnh đề thời gian tương lai (when, as soon as, until, before) luôn dùng Present Simple.",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng kiến thức 3 dạng tương lai A2 Unit 9 thêm Present Simple lịch cố định và mệnh đề thời gian (as soon as/until).",
                                "next": "Bài 3.3 đọc bài viết về kỹ năng họp hành hiệu quả tại doanh nghiệp hiện đại.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U3.2] Chọn câu dùng mệnh đề thời gian tương lai ĐÚNG ngữ pháp:",
                                [
                                    "I'll forward the revised budget as soon as the finance lead approves it.",
                                    "I'll forward the revised budget as soon as the finance lead will approve it.",
                                    "I forward the revised budget as soon as the finance lead will approve it.",
                                    "I'll forward the revised budget until the finance lead will approves it.",
                                ],
                                "I'll forward the revised budget as soon as the finance lead approves it.",
                                "Sau 'as soon as' nói về tương lai phải chia Hiện tại đơn ('approves'), không dùng 'will'.",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "[B1 U3.2] 'Excuse me, what time ____ the product demo ____ tomorrow morning?' — Chọn đáp án đúng cho lịch cố định:",
                                ["does / start", "will / starting", "is / start", "do / starts"],
                                "does / start",
                                "Lịch trình/chương trình cố định dùng Hiện tại đơn: 'what time does the product demo start?'.",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U3.2] Chia dạng đúng của 'finish': 'We won't publish the article until the editor ____ checking the facts.'",
                                ["finishes"],
                                "Sau 'until' nói về tương lai dùng Hiện tại đơn với ngôi 3 số ít 'the editor' -> 'finishes'.",
                                "1 từ",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u3-l3-effective-meetings-reading",
                        "title": "Bài 3.3: Đọc hiểu — Tại sao nhiều cuộc họp gây lãng phí thời gian và cách khắc phục",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài viết quản trị công sở bậc B1 (~210 từ), nhận diện nguyên nhân – giải pháp và trả lời câu hỏi suy luận.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Nhận diện cấu trúc bài viết Vấn đề – Giải pháp (Problem–Solution) phổ biến trong văn bản doanh nghiệp.",
                                "Hiểu nghĩa từ vựng quản trị theo ngữ cảnh: async update, action item, keep on track, wrap up.",
                            ],
                            "introduction": "Bạn đã từng tham gia một cuộc họp kéo dài một tiếng mà cuối cùng không ai biết ai phải làm gì chưa? Bài đọc B1 này phân tích 3 nguyên tắc vàng giúp cuộc họp ngắn gọn và ra việc ngay.",
                            "reading": {
                                "title": "Fewer Meetings, Better Results: Three Rules for Productive Teams",
                                "text": "Ask almost any office worker what drains their energy most during a busy week, and 'too many pointless meetings' will probably top the list. When calendars are packed with back-to-back calls, employees struggle to find uninterrupted time for deep focus. Yet the problem is rarely communication itself—it is poor preparation.\n\nHigh-performing teams follow three simple habits. First, they never schedule a meeting without a written agenda sent in advance. If a topic only requires sharing status updates, they replace the call with a short written summary so teammates can read it whenever it suits them. Second, they invite only the people whose decisions or expertise are genuinely needed, keeping the group small enough for honest discussion. Third, they reserve the final five minutes to wrap up clear action items: who owns each task, what the exact deadline is, and how the group will follow up.\n\nAs soon as teams adopt these habits, meetings become shorter and far more purposeful. Employees leave the room knowing exactly what to prioritize next instead of scheduling another meeting just to clarify the first one.",
                                "translation": "Hãy hỏi hầu như bất kỳ nhân viên văn phòng nào điều gì rút cạn năng lượng của họ nhất trong một tuần bận rộn, và 'quá nhiều cuộc họp vô nghĩa' nhiều khả năng sẽ đứng đầu danh sách. Khi lịch làm việc dày đặc các cuộc gọi nối tiếp nhau, nhân viên chật vật tìm khoảng thời gian không bị gián đoạn để tập trung sâu. Tuy nhiên vấn đề hiếm khi nằm ở bản thân việc giao tiếp — mà ở sự chuẩn bị kém.\n\nCác đội nhóm hiệu suất cao tuân thủ ba thói quen đơn giản. Thứ nhất, họ không bao giờ đặt lịch họp mà không có chương trình họp bằng văn bản gửi trước. Nếu một chủ đề chỉ cần cập nhật tiến độ, họ thay cuộc gọi bằng bản tóm tắt ngắn để đồng đội đọc vào lúc thuận tiện. Thứ hai, họ chỉ mời những người thực sự cần ra quyết định hoặc đóng góp chuyên môn, giữ quy mô nhóm đủ nhỏ để thảo luận thẳng thắn. Thứ ba, họ dành năm phút cuối để chốt rõ các đầu việc cần hành động: ai chịu trách nhiệm từng việc, hạn chót chính xác là khi nào và nhóm sẽ theo sát ra sao.\n\nNgay khi các nhóm áp dụng những thói quen này, các cuộc họp trở nên ngắn gọn và có mục đích hơn hẳn. Nhân viên rời phòng họp với nhận thức rõ ràng cần ưu tiên làm gì tiếp theo thay vì phải đặt thêm một cuộc họp nữa chỉ để làm rõ cuộc họp đầu tiên.",
                                "key_vocabulary": [
                                    {"word": "back-to-back", "meaning": "liên tiếp nối đuôi nhau không có khoảng nghỉ"},
                                    {"word": "action item", "meaning": "đầu việc cụ thể cần thực hiện sau cuộc họp"},
                                    {"word": "wrap up", "meaning": "tóm gọn và kết thúc (một cuộc họp/buổi học)"},
                                    {"word": "purposeful", "meaning": "có mục đích rõ ràng, hiệu quả"},
                                ],
                                "strategy_tips": [
                                    "Chú ý câu chuyển ý cuối đoạn 1 ('Yet the problem is rarely... it is...') — đây là luận điểm trung tâm của bài.",
                                ],
                                "comprehension_questions": [
                                    "When should a team replace a meeting with a short written summary?",
                                    "What three details should be confirmed during the final five minutes of a meeting?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Tóm tắt cấu trúc Problem – Solution của bài đọc",
                                "steps": [
                                    "Vấn đề: Lịch họp dày đặc (back-to-back) làm mất thời gian tập trung sâu; nguyên nhân gốc: chuẩn bị kém.",
                                    "3 giải pháp: (1) Gửi agenda trước / thay họp cập nhật bằng văn bản; (2) Chỉ mời đúng người; (3) Chốt action items 5 phút cuối.",
                                ],
                                "worked_example": "5 phút cuối cần chốt: owner (ai làm), deadline (khi nào xong), follow-up (theo dõi thế nào).",
                            },
                            "independent_practice": {
                                "title": "Đề xuất 1 thay đổi cho nhóm học/làm việc của bạn",
                                "task": "Viết 2 câu tiếng Anh nêu thói quen bạn thấy hữu ích nhất từ bài đọc và lý do.",
                                "self_check": ["Bạn đã sử dụng từ vựng bài học (agenda, action items, prioritize, wrap up) chưa?"],
                            },
                            "summary": [
                                "3 nguyên tắc họp hiệu quả: Written agenda -> Right attendees -> Clear action items (owner + deadline + follow-up).",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp từ vựng Bài 3.1 và cấu trúc 'As soon as + Present Simple' từ Bài 3.2.",
                                "next": "Bài 3.4 luyện nghe cuộc trao đổi trực tiếp tại văn phòng về dời lịch họp & ưu tiên dự án.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U3.3] Theo bài đọc, nguyên nhân gốc rễ khiến các cuộc họp gây lãng phí thời gian là gì?",
                                [
                                    "Poor preparation before meetings rather than communication itself",
                                    "Because employees refuse to collaborate with other departments",
                                    "Because written summaries take too long to read",
                                    "Because teams invite too few people to discuss ideas",
                                ],
                                "Poor preparation before meetings rather than communication itself",
                                "Đoạn 1 chỉ rõ: 'Yet the problem is rarely communication itself—it is poor preparation.'",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U3.3] Trong trường hợp nào bài viết khuyên nên thay cuộc gọi bằng một bản tóm tắt viết ngắn?",
                                [
                                    "When a topic only requires sharing status updates",
                                    "When the team needs to resolve a major disagreement",
                                    "When five minutes are left in a workshop",
                                    "When no one has a written deadline",
                                ],
                                "When a topic only requires sharing status updates",
                                "Đoạn 2 nêu: 'If a topic only requires sharing status updates, they replace the call with a short written summary.'",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U3.3] Tác giả khuyên nên mời toàn bộ nhân viên công ty vào mọi cuộc họp để đảm bảo minh bạch.",
                                False,
                                "Sai — đoạn 2 khuyên: 'invite only the people whose decisions or expertise are genuinely needed'.",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-p18-listening-office-schedule",
                        "title": "Bài 3.4: Luyện nghe — Đổi lịch họp & Sắp xếp Ưu tiên Dự án Công sở",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu hội thoại công sở về việc dời lịch họp, xác định chính xác giờ mới, lý do thay đổi và nhiệm vụ phân công cho từng đồng nghiệp.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Bắt chính xác thay đổi lịch họp (giờ cũ -> giờ mới) và lý do thực tế từ khách hàng.",
                                "Nhận diện đầu việc phân công cho thành viên thứ ba (Lan từ bộ phận QA) và ghi chú action items.",
                            ],
                            "introduction": "Trong công việc hằng ngày, lịch họp thường thay đổi gấp khi khách hàng yêu cầu cập nhật tài liệu. Hãy nghe kỹ cuộc trao đổi giữa Quản lý và Minh để nắm trọn giờ mới, người tham gia và tài liệu cần mang theo!",
                            "listening": _b1_listening(
                                "Quản lý trao đổi nhanh với Minh để dời lịch họp duyệt thiết kế ngày mai và chuẩn bị tài liệu cho khách hàng.",
                                "Manager: Hi Minh, could we reschedule tomorrow's design review from 10:00 a.m. to 2:30 p.m.? The client just asked for updated budget slides before we sign off.\nMinh: Sure, 2:30 works for me. I'll send out a calendar update right away and attach the revised agenda. Should I also invite Lan from QA?\nManager: Yes, please! Ask her to bring the mobile test report so we can prioritize any remaining layout issues.\nMinh: Got it. And as soon as finance sends the updated numbers, I'll add them to the budget slides and share a preview before lunch.\nManager: Perfect—thanks for handling that so quickly, Minh.",
                                "Quản lý: Chào Minh, chúng ta có thể dời buổi duyệt thiết kế ngày mai từ 10:00 sáng sang 2:30 chiều được không? Khách hàng vừa yêu cầu bản slide ngân sách cập nhật trước khi chốt duyệt.\nMinh: Được ạ, 2:30 phù hợp với em. Em sẽ gửi cập nhật lịch họp ngay và đính kèm chương trình họp mới. Em có nên mời thêm Lan bên QA không ạ?\nQuản lý: Có nhé! Nhờ cô ấy mang theo báo cáo kiểm thử trên di động để chúng ta ưu tiên xử lý các vấn đề bố cục còn sót lại.\nMinh: Em nắm rõ rồi ạ. Và ngay khi bên tài chính gửi số liệu cập nhật, em sẽ thêm vào slide ngân sách và gửi bản xem trước trước bữa trưa.\nQuản lý: Tuyệt vời — cảm ơn Minh đã xử lý nhanh gọn nhé.",
                                [
                                    "2:30 works for me (2 giờ 30 phù hợp với tôi)",
                                    "before we sign off (trước khi chốt duyệt chính thức)",
                                    "send out a calendar update (gửi thông báo cập nhật lịch họp)",
                                    "share a preview before lunch (gửi bản xem trước trước bữa trưa)",
                                ],
                                "Lập nhanh bảng 3 dòng khi nghe: [Giờ mới] — [Lý do] — [Đầu việc của Minh & Lan].",
                            ),
                            "vocabulary": [
                                {
                                    "word": "design review",
                                    "reading": "/dɪˈzaɪn rɪˈvjuː/",
                                    "pos": "noun phrase",
                                    "meaning": "buổi họp duyệt thiết kế",
                                    "example": "We rescheduled the design review to 2:30 p.m.",
                                    "example_vi": "Chúng tôi đã dời buổi duyệt thiết kế sang 14:30.",
                                    "collocations": ["hold a design review", "reschedule the design review"],
                                    "context": "Thuật ngữ quen thuộc trong ngành công nghệ và sản phẩm.",
                                },
                                {
                                    "word": "sign off on",
                                    "reading": "/saɪn ɔːf ɑːn/",
                                    "pos": "phrasal verb",
                                    "meaning": "ký duyệt, chấp thuận chính thức để triển khai",
                                    "example": "The client needs updated slides before they sign off on the budget.",
                                    "example_vi": "Khách hàng cần slide cập nhật trước khi phê duyệt ngân sách.",
                                    "collocations": ["sign off on a budget/plan"],
                                    "context": "Dùng trong môi trường dự án chuyên nghiệp bậc B1–B2.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Chốt nhanh Action Items sau khi nghe",
                                "steps": [
                                    "Lịch mới: 2:30 p.m. ngày mai (thay cho 10:00 a.m.).",
                                    "Minh: gửi calendar update + revised agenda; cập nhật budget slides & gửi bản xem trước trước bữa trưa.",
                                    "Lan (QA): tham gia họp và mang theo mobile test report.",
                                ],
                                "worked_example": "Ai mang báo cáo kiểm thử di động? -> Lan from QA.",
                            },
                            "independent_practice": {
                                "title": "Đóng vai gửi lời nhắn cho Lan (QA)",
                                "task": "Nói thành tiếng 2 câu báo cho Lan biết giờ họp mới (2:30 p.m.) và tài liệu cô ấy cần mang theo.",
                                "self_check": ["Bạn đã nói đúng giờ mới 2:30 p.m. và đúng tên tài liệu 'mobile test report' chưa?"],
                            },
                            "summary": [
                                "Nghe đổi lịch họp luôn kiểm tra đủ 4 thông tin: giờ mới, lý do, người tham gia mới và hành động tiếp theo (action items).",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết nối trực tiếp từ bài đọc về email & điều phối công sở (Bài 3.3) với đầy đủ từ vựng & ngữ pháp Unit 3.",
                                "next": "Bài 3.5 thực hành viết Email cập nhật tiến độ & trao đổi phản hồi chuyên nghiệp.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[Listening EN B1] Cuộc họp duyệt thiết kế ngày mai được dời sang mấy giờ?",
                                ["10:00 a.m.", "12:30 p.m.", "2:30 p.m.", "4:00 p.m."],
                                "2:30 p.m.",
                                "Quản lý hỏi: 'could we reschedule tomorrow's design review from 10:00 a.m. to 2:30 p.m.?'",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "[Listening EN B1] Vì sao quản lý muốn dời cuộc họp?",
                                [
                                    "Minh called in sick before the afternoon session",
                                    "The client asked for updated budget slides",
                                    "Lan is away on an overseas business trip",
                                    "The main meeting room is booked for repairs",
                                ],
                                "The client asked for updated budget slides",
                                "Lý do nêu trực tiếp: 'The client just asked for updated budget slides before we sign off.'",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "[Listening EN B1] Đúng hay Sai: Quản lý nhờ Lan mang theo báo cáo kiểm thử trên di động (mobile test report).",
                                True,
                                "Đúng — quản lý nói: 'Ask her to bring the mobile test report so we can prioritize any remaining layout issues.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-l02-workplace-emails-updates",
                        "title": "Bài 3.5: Nói & Viết — Báo cáo Tiến độ & Viết Email Cập nhật Dự án Chuyên nghiệp",
                        "skill_focus": "writing",
                        "objective": "Báo cáo tiến độ rõ ràng trong họp nhóm và viết email cập nhật dự án chuẩn công sở (120–150 từ) có đủ hạng mục đã xong, rủi ro và bước tiếp theo.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Viết email công sở mạch lạc với tiêu đề rõ ràng, gạch đầu dòng dễ quét mắt (scannable) và lời kêu gọi hành động (CTA) lịch sự.",
                                "Trình bày tình trạng dự án gồm 3 phần: Completed (Đã xong) -> Blockers/Changes (Thay đổi/Lưu ý) -> Next Steps (Kế hoạch tiếp theo).",
                            ],
                            "introduction": "Một email công sở tốt giúp quản lý nắm toàn bộ tình hình chỉ trong 20 giây đọc lướt. Ở bài này bạn sẽ nâng cấp từ email ngắn A2 lên cấu trúc cập nhật dự án chuẩn B1 dùng trong môi trường quốc tế.",
                            "speaking": {
                                "topic": "Báo cáo nhanh 60 giây trong buổi họp nhóm (Status Update)",
                                "scenario": "Bạn cập nhật tiến độ công việc tuần này cho trưởng nhóm và đề xuất dời 1 hạng mục nhỏ.",
                                "useful_phrases": [
                                    "Quick update on the project: we've already completed...",
                                    "We ran into a minor delay with..., so we're prioritizing...",
                                    "As soon as we receive..., we'll move to the next stage.",
                                    "Could you confirm whether Friday at 3 p.m. works for the review?",
                                ],
                                "prompts": [
                                    "Share two completed milestones from this week.",
                                    "Explain one small challenge calmly without blaming teammates.",
                                    "Propose clear next steps and ask for confirmation.",
                                ],
                                "sample_dialogue": [
                                    "Lead: Hi Trang, how is the website redesign coming along?",
                                    "Trang: Overall, we're on track. We've already finished the desktop layout and completed user testing with ten volunteers.",
                                    "Lead: Great news! Are there any blockers?",
                                    "Trang: One small issue: the updated product photos won't arrive until Wednesday morning, so we're prioritizing the mobile menu first.",
                                    "Lead: Smart call. Let's review the full preview on Thursday afternoon.",
                                    "Trang: Sounds good—I'll send a calendar invite and the agenda right after this call.",
                                ],
                                "pronunciation_focus": "Ngắt nhịp rõ ở các cụm chuyển ý ('Overall,... One small issue:... Smart call.') để giọng báo cáo điềm tĩnh, tự tin.",
                                "tips": "Luôn bắt đầu bằng bức tranh tổng thể ('Overall, we're on track') trước khi đi vào chi tiết nhỏ.",
                            },
                            "writing": {
                                "task": "Viết một email cập nhật tiến độ dự án (120–150 từ) gửi quản lý hoặc khách hàng: nêu rõ 2 hạng mục đã xong, 1 thay đổi nhỏ về lịch trình và yêu cầu xác nhận thời gian họp.",
                                "word_count_target": "120–150 từ",
                                "structure_guide": [
                                    "Subject: [Tên dự án] Weekly Progress Update – [Ngày]",
                                    "Mở đầu: Dear [Tên], I'm writing to share a brief update on...",
                                    "Thân bài (gạch đầu dòng rõ ràng): Completed items / Current focus / Proposed schedule change.",
                                    "Hành động cần xác nhận: Could you please let me know if...?",
                                    "Kết thư: Best regards, [Tên bạn].",
                                ],
                                "checklist": [
                                    "Tiêu đề email rõ ngữ cảnh và dễ tìm lại?",
                                    "Có dùng cấu trúc gạch đầu dòng giúp người nhận đọc nhanh?",
                                    "Có dùng từ vựng Unit 3 (prioritize, reschedule, agenda, follow up) và câu yêu cầu lịch sự ('Could you please...?')?",
                                ],
                                "sample_answer": "Subject: Mobile App Redesign – Weekly Progress Update\n\nDear Ms. Claire,\n\nI am writing to share a brief progress update on the mobile app redesign before Thursday's review.\n\n- Completed: Our design team has finalized the onboarding screens, and QA has already completed initial testing on three mobile devices.\n- In progress: We are currently updating the budget slides based on the client's comments from Tuesday.\n- Schedule note: Because finance will send the final figures tomorrow morning, could we reschedule tomorrow's review from 10:00 a.m. to 2:30 p.m.?\n\nAs soon as you confirm the new time, I will send out the updated calendar invite and meeting agenda. Please let me know if you would like us to prioritize any additional items.\n\nBest regards,\nMinh Nguyen",
                                "sample_vi": "Tiêu đề: Thiết kế lại Ứng dụng Di động – Cập nhật Tiến độ Tuần\n\nKính gửi chị Claire,\n\nEm viết email này để gửi bản cập nhật nhanh về dự án thiết kế lại ứng dụng di động trước buổi duyệt bài thứ Năm.\n\n- Đã hoàn thành: Đội thiết kế đã chốt xong màn hình chào mừng và bộ phận QA đã hoàn tất kiểm thử bước đầu trên ba thiết bị di động.\n- Đang thực hiện: Nhóm hiện đang cập nhật các slide ngân sách theo góp ý hôm thứ Ba của khách hàng.\n- Lưu ý lịch trình: Vì bộ phận tài chính sẽ gửi số liệu cuối vào sáng mai, chúng ta có thể dời buổi duyệt ngày mai từ 10:00 sáng sang 2:30 chiều không ạ?\n\nNgay khi chị xác nhận giờ mới, em sẽ gửi lời mời lịch cập nhật cùng chương trình họp. Chị vui lòng cho em biết nếu cần nhóm ưu tiên thêm hạng mục nào nhé.\n\nTrân trọng,\nMinh Nguyen",
                                "common_errors": [
                                    "Dùng giọng ra lệnh ('Tell me if 2:30 is ok') thay vì câu lịch sự ('Could you please let me know if 2:30 works for you?').",
                                    "Quên viết dòng Subject cụ thể hoặc để trống.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Làm mềm lời yêu cầu trong email công sở",
                                "steps": [
                                    "Trực tiếp (cứng): 'Move the meeting to 2:30.' -> Lịch sự B1: 'Could we reschedule the meeting to 2:30?'",
                                    "Trực tiếp (cứng): 'Send me the file today.' -> Lịch sự B1: 'Would you mind sending the file by 5 p.m. today?'",
                                ],
                                "worked_example": "Could you please confirm whether Thursday afternoon works for you?",
                            },
                            "independent_practice": {
                                "title": "Soạn email cập nhật tiến độ 130 từ",
                                "task": "Viết email cập nhật tiến độ một dự án học tập hoặc công việc của bạn theo đúng 5 mục structure_guide.",
                                "self_check": ["Email đã có Subject, gạch đầu dòng rõ ràng và ít nhất 1 câu đề nghị lịch sự chưa?"],
                            },
                            "summary": [
                                "Email cập nhật chuẩn công sở luôn có Subject cụ thể, chia mục Completed / In progress / Next steps và dùng câu hỏi lịch sự ('Could we...?', 'Please let me know if...').",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp trọn vẹn Unit 3 (Từ vựng dự án, 4 dạng tương lai, bài nghe đổi lịch họp).",
                                "next": "Hoàn thành Unit 3 Assessment rồi sang Unit 4 về Mối quan hệ Xã hội & Câu tường thuật (Reported Speech)!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U3.5] Câu đề nghị dời lịch họp nào mang sắc thái chuyên nghiệp và lịch sự nhất trong email?",
                                [
                                    "Could we reschedule tomorrow's review to 2:30 p.m. so we can include the updated figures?",
                                    "Move tomorrow's review to 2:30 p.m. right now because I want updated figures.",
                                    "Tomorrow we cancel the meeting to 2:30 p.m., okay?",
                                    "I am telling you that the meeting will moving to 2:30 p.m.",
                                ],
                                "Could we reschedule tomorrow's review to 2:30 p.m. so we can include the updated figures?",
                                "'Could we reschedule... so we can...' thể hiện sự tôn trọng, giải thích lý do rõ ràng và chuẩn giọng công sở B1.",
                                "vocabulary_practice",
                                10,
                            ),
                            _order(
                                "[B1 U3.5] Sắp xếp thành câu mở đầu email theo sát tiến độ chuẩn mực:",
                                ["I", "am", "writing", "to", "follow", "up", "on", "our", "Monday", "discussion."],
                                "Mẫu câu công sở kinh điển: 'I am writing to follow up on + danh từ'.",
                                15,
                            ),
                            _fill(
                                "[B1 U3.5] Điền 1 từ lịch sự hoàn chỉnh câu kết email: 'Please ____ me know if you need any additional details.'",
                                ["let"],
                                "Cụm từ chuẩn là 'Please let me know if...' (Vui lòng cho tôi biết nếu...).",
                                "3 chữ cái",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B1 Unit 3 Assessment] Chọn câu ĐÚNG ngữ pháp về thì tương lai và mệnh đề thời gian:",
                        [
                            "As soon as the client approves the draft, our team will start the development phase.",
                            "As soon as the client will approve the draft, our team starts the development phase.",
                            "Our webinar is starting at 9 a.m. every Tuesday, so I will attending it.",
                            "Don't worry about the agenda—I am write it for you right now.",
                        ],
                        "As soon as the client approves the draft, our team will start the development phase.",
                        "Mệnh đề 'As soon as' chia Hiện tại đơn ('approves'); mệnh đề chính chia tương lai ('will start').",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[B1 Unit 3 Assessment] Chọn câu sử dụng từ vựng công sở CHÍNH XÁC nhất:",
                        [
                            "Let's collaborate with the design team on the agenda and prioritize the three urgent tasks.",
                            "Let's collaborate together with the design team about the minutes before the meeting.",
                            "Could we cancel the appointment to next Friday morning?",
                            "I'm following up the client without any agenda.",
                        ],
                        "Let's collaborate with the design team on the agenda and prioritize the three urgent tasks.",
                        "'collaborate with [ai] on [việc]' (không thêm 'together') và 'prioritize + tasks'.",
                        "vocabulary_practice",
                        15,
                    ),
                    _fill(
                        "[B1 Unit 3 Assessment] Điền dạng đúng của 'arrive': 'Please call me when the guest speaker ____ at reception.'",
                        ["arrives"],
                        "Sau 'when' nói về tương lai dùng Hiện tại đơn ('arrives' cho ngôi 3 số ít).",
                        "1 từ",
                        15,
                    ),
                    _tf(
                        "[B1 Unit 3 Assessment] 'Meeting minutes' là danh sách các mục cần thảo luận được gửi TRƯỚC khi cuộc họp bắt đầu.",
                        False,
                        "Sai — danh sách gửi TRƯỚC cuộc họp là 'agenda'; 'meeting minutes' là biên bản tóm tắt ghi lại kết quả SAU cuộc họp.",
                        15,
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 4: RELATIONSHIPS, SOCIAL LIFE & REPORTED SPEECH
            # -----------------------------------------------------------------
            {
                "title": "Unit 4: Relationships, Social Life & Reported Speech",
                "description": "Từ vựng duy trì mối quan hệ – giải quyết bất đồng và làm chủ Câu tường thuật cơ bản (Reported Speech: statements, questions, requests).",
                "lessons": [
                    {
                        "slug": "en-b1-u4-l1-relationships-social-vocab",
                        "title": "Bài 4.1: Quan hệ Xã hội, Tin cậy & Giải quyết Hiểu lầm",
                        "skill_focus": "vocabulary",
                        "objective": "Sử dụng thành thạo các cụm động từ và tính từ về mối quan hệ bậc B1 (get along with, keep in touch, misunderstanding, compromise, trustworthy).",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Dùng chính xác 3 cụm động từ cốt lõi về quan hệ: get along with (hòa hợp), keep in touch with (giữ liên lạc), fall out with (cãi nhau/rạn nứt).",
                                "Diễn đạt cách xử lý bất đồng văn minh bằng misunderstanding, compromise, apologetic, trustworthy.",
                            ],
                            "introduction": "Ở bậc A1–A2 bạn chỉ nói 'He is my good friend.' Lên B1, bạn cần mô tả sắc thái sâu hơn của các mối quan hệ: tại sao hai người hòa hợp (get along well), cách hóa giải một hiểu lầm (clear up a misunderstanding) và đạt được sự thỏa hiệp (reach a compromise).",
                            "vocabulary": [
                                {
                                    "word": "get along with",
                                    "reading": "/ɡet əˈlɔːŋ wɪð/",
                                    "pos": "phrasal verb",
                                    "meaning": "hòa hợp, có mối quan hệ tốt với ai",
                                    "example": "I get along really well with my roommates because we respect each other's space.",
                                    "example_vi": "Tôi rất hòa hợp với các bạn cùng phòng vì chúng tôi tôn trọng không gian riêng của nhau.",
                                    "collocations": ["get along well with", "get on well with (Anh-Anh)"],
                                    "context": "Anh-Mỹ hay dùng 'get along with'; Anh-Anh hay dùng 'get on with' — cả hai đều tự nhiên.",
                                    "common_mistake": "Quên giới từ 'with' khi có tên người phía sau ('get along my boss' -> ✓ 'get along with my boss').",
                                },
                                {
                                    "word": "keep in touch / lose touch",
                                    "reading": "/kiːp ɪn tʌtʃ/ — /luːz tʌtʃ/",
                                    "pos": "verb phrase",
                                    "meaning": "giữ liên lạc / mất liên lạc",
                                    "example": "Even though we live in different cities now, we still keep in touch every week.",
                                    "example_vi": "Dù giờ chúng tôi sống ở các thành phố khác nhau, chúng tôi vẫn giữ liên lạc mỗi tuần.",
                                    "collocations": ["keep/stay in touch with", "lose touch with old classmates"],
                                    "context": "Đi với giới từ 'with' trước đối tượng liên lạc.",
                                    "common_mistake": "Nói 'keep contact with' (kém tự nhiên hơn 'keep in touch with' / 'stay in contact with').",
                                },
                                {
                                    "word": "misunderstanding",
                                    "reading": "/ˌmɪs.ʌn.dɚˈstæn.dɪŋ/",
                                    "pos": "noun",
                                    "meaning": "sự hiểu lầm",
                                    "example": "A quick phone call cleared up the misunderstanding in five minutes.",
                                    "example_vi": "Một cuộc gọi nhanh đã hóa giải sự hiểu lầm chỉ trong năm phút.",
                                    "collocations": ["clear up a misunderstanding", "a minor misunderstanding", "avoid misunderstandings"],
                                    "context": "'clear up a misunderstanding' là cụm cực hay khi nói về giao tiếp chín chắn.",
                                    "common_mistake": "Dùng 'wrong understanding' -> ✓ 'a misunderstanding'.",
                                },
                                {
                                    "word": "compromise",
                                    "reading": "/ˈkɑːm.prə.maɪz/",
                                    "pos": "noun / verb",
                                    "meaning": "sự thỏa hiệp / nhượng bộ đôi bên cùng có lợi",
                                    "example": "Good teammates listen carefully and reach a fair compromise when they disagree.",
                                    "example_vi": "Những đồng đội tốt biết lắng nghe kỹ và đạt được thỏa hiệp công bằng khi bất đồng.",
                                    "collocations": ["reach a compromise", "make a compromise", "compromise on something"],
                                    "context": "Danh từ đi với động từ 'reach' hoặc 'make'; động từ đi với giới từ 'on'.",
                                    "common_mistake": "Nhầm với 'promise' (lời hứa).",
                                },
                                {
                                    "word": "trustworthy",
                                    "reading": "/ˈtrʌstˌwɝː.ði/",
                                    "pos": "adjective",
                                    "meaning": "đáng tin cậy",
                                    "example": "Lan is the most trustworthy friend I know—she never breaks a promise.",
                                    "example_vi": "Lan là người bạn đáng tin cậy nhất tôi biết — cô ấy không bao giờ thất hứa.",
                                    "collocations": ["a trustworthy friend/colleague", "build trust", "reliable and trustworthy"],
                                    "context": "Tính từ bậc B1 rất tốt để khen phẩm chất con người thay cho mỗi từ 'good/nice'.",
                                    "common_mistake": "Dùng 'trustful' (hay tin người khác) thay vì 'trustworthy' (đáng để người khác tin).",
                                },
                            ],
                            "guided_practice": {
                                "title": "Ghép đúng cụm động từ về quan hệ",
                                "steps": [
                                    "Hòa hợp -> get along (well) with someone.",
                                    "Giữ liên lạc -> keep/stay in touch with someone.",
                                    "Hóa giải hiểu lầm -> clear up a misunderstanding.",
                                    "Đạt thỏa hiệp -> reach a compromise.",
                                ],
                                "worked_example": "Chúng tôi đã nói chuyện thẳng thắn để hóa giải hiểu lầm -> We talked honestly to clear up the misunderstanding.",
                            },
                            "independent_practice": {
                                "title": "Mô tả 1 tình bạn bền vững của bạn",
                                "task": "Nói 3 câu về một người bạn thân hoặc đồng nghiệp tốt, sử dụng 'get along with', 'keep in touch' và 'trustworthy'.",
                                "self_check": ["Bạn đã dùng đúng giới từ 'with' sau get along / keep in touch chưa?"],
                            },
                            "summary": [
                                "get along with (hòa hợp), keep/lose touch with (giữ/mất liên lạc), clear up a misunderstanding (hóa giải hiểu lầm), reach a compromise (đạt thỏa hiệp), trustworthy (đáng tin cậy).",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng chủ đề bạn bè & giao tiếp xã hội từ A2 Unit 8 lên chiều sâu tâm lý và giải quyết bất đồng B1.",
                                "next": "Bài 4.2 học Reported Speech để tường thuật lại những lời nói, câu hỏi và lời hứa trong các mối quan hệ.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U4.1] Chọn câu sử dụng từ vựng về mối quan hệ ĐÚNG chuẩn tự nhiên:",
                                [
                                    "They talked calmly to clear up the misunderstanding and reached a fair compromise.",
                                    "They talked calmly to clean the wrong understanding and reached a fair promise.",
                                    "I get along my roommates very good and keep contact them.",
                                    "He is very trustful because everyone can trust him with secrets.",
                                ],
                                "They talked calmly to clear up the misunderstanding and reached a fair compromise.",
                                "Cụm chuẩn là 'clear up a misunderstanding' và 'reach a compromise'; đáng tin cậy là 'trustworthy' (không phải 'trustful').",
                                "vocabulary_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U4.1] Điền 1 từ hoàn thành cụm 'giữ liên lạc': 'Social media makes it easier to keep in ____ with former classmates.'",
                                ["touch"],
                                "Cụm cố định là 'keep in touch with' (giữ liên lạc với).",
                                "5 chữ cái",
                                10,
                            ),
                            _match(
                                "[B1 U4.1] Nối cụm từ với nghĩa tiếng Việt đúng:",
                                {
                                    "get along with": "hòa hợp, ăn ý với ai đó",
                                    "lose touch with": "mất liên lạc theo thời gian",
                                    "reach a compromise": "đạt được sự thỏa hiệp đôi bên",
                                    "trustworthy": "đáng tin cậy",
                                },
                                "Ghi nhớ các cụm này để viết và nói sâu sắc hơn về mối quan hệ xã hội ở bậc B1.",
                                15,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-l07-reported-speech-basics",
                        "title": "Bài 4.2: Ngữ pháp — Câu Tường Thuật (Reported Speech: Statements, Questions & Requests)",
                        "skill_focus": "grammar",
                        "objective": "Chuyển đổi chính xác lời nói trực tiếp sang gián tiếp (lùi thì, đổi đại từ, trạng từ thời gian), phân biệt say vs. tell và tường thuật câu hỏi/yêu cầu.",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt tuyệt đối 'say (that)...' (KHÔNG có tân ngữ người ngay sau) với 'tell + someone + (that)...' (BẮT BUỘC có tân ngữ người).",
                                "Áp dụng chuẩn quy tắc lùi 1 bậc thì: Present Simple -> Past Simple, Present Continuous -> Past Continuous, Past Simple/Present Perfect -> Past Perfect, will -> would, can -> could.",
                                "Tường thuật đúng câu hỏi (đưa về trật tự S + V, KHÔNG đảo trợ động từ do/does/did!) và yêu cầu ('asked/told someone to V').",
                            ],
                            "introduction": "Kể lại lời sếp dặn hay bạn bè nói gì là kỹ năng cực kỳ quen thuộc ở bậc B1. Chỉ cần nắm chắc 3 nguyên tắc (say vs. tell, lùi thì, giữ trật tự S + V trong câu hỏi tường thuật), bạn sẽ không bao giờ bị rối Reported Speech!",
                            "grammar": [
                                {
                                    "title": "Reported Speech: Statements, Questions & Requests",
                                    "formula": "Trần thuật: S + said (that) / told + O + (that) + S + V(lùi thì)  |  Câu hỏi: S + asked (+ O) + if/whether/Wh- + S + V(lùi thì)  |  Yêu cầu: S + asked/told + O + (not) to V",
                                    "explanation": "1) Khi động từ tường thuật ở quá khứ (said, told, asked), động từ trong mệnh đề phụ thường lùi 1 bậc thì, và đổi trạng từ (today -> that day, tomorrow -> the next day, yesterday -> the day before). 2) Với câu hỏi tường thuật, TUYỆT ĐỐI bỏ trợ động từ do/does/did và giữ nguyên trật tự câu trần thuật (S + V), KHÔNG đặt dấu chấm hỏi ở cuối! 3) Với lời nhờ/mệnh lệnh ('Please wait' / 'Don't be late'), dùng 'asked/told + someone + (not) to V'.",
                                    "affirmative": "Direct: 'I will call you tomorrow.' -> Reported: She told me (that) she would call me the next day.",
                                    "negative": "Direct: 'Don't share this draft yet.' -> Reported: The manager told us not to share that draft yet.",
                                    "question": "Direct: 'Where do you live?' -> Reported: He asked me where I lived. | Direct: 'Are you free?' -> Reported: She asked if I was free.",
                                    "comparison": "say vs. tell: 'He said that he was busy.' (✓) | 'He told me that he was busy.' (✓) | ✗ 'He said me...' / ✗ 'He told that...'.",
                                    "usage": "Kể lại nội dung cuộc họp, truyền đạt yêu cầu từ khách hàng/bạn bè và tường thuật câu hỏi phỏng vấn.",
                                    "examples": [
                                        "Lan said she was working on a new community project.",
                                        "My roommate told me he had already paid the electricity bill.",
                                        "The interviewer asked me whether I had worked in a multicultural team before.",
                                        "The doctor asked him to rest for two days and not to lift heavy boxes.",
                                    ],
                                    "common_mistakes": [
                                        "Nhầm say và tell: ✗ 'She said me she was tired' -> ✓ 'She told me she was tired' hoặc 'She said to me...'.",
                                        "Đảo ngữ trong câu hỏi tường thuật: ✗ 'He asked me where did I work' -> ✓ 'He asked me where I worked'.",
                                        "Đặt 'not' sai chỗ trong yêu cầu phủ định: ✗ 'told me to not go' -> ✓ 'told me not to go'.",
                                    ],
                                }
                            ],
                            "guided_practice": {
                                "title": "Kiểm tra 4 điểm vàng khi chuyển sang Reported Speech",
                                "steps": [
                                    "1. Kiểm tra say (không tân ngữ người) vs. tell + người.",
                                    "2. Lùi 1 bậc thì (is -> was, will -> would, can -> could, have done -> had done).",
                                    "3. Đổi đại từ & mốc thời gian (I -> he/she, tomorrow -> the next day).",
                                    "4. Câu hỏi -> bỏ do/does/did, đặt S trước V ('asked me if I liked...', KHÔNG có '?').",
                                ],
                                "worked_example": "'Do you enjoy working remotely?' -> She asked me if I enjoyed working remotely.",
                            },
                            "independent_practice": {
                                "title": "Chuyển 3 câu nói thật sang Reported Speech",
                                "task": "Chuyển 1 câu trần thuật ('I can help you tomorrow'), 1 câu hỏi ('Where did you study?') và 1 yêu cầu ('Don't forget the tickets') sang lời tường thuật.",
                                "self_check": ["Câu hỏi tường thuật đã bỏ chữ 'did' và chuyển sang 'had studied' / 'studied' theo trật tự S + V chưa?"],
                            },
                            "summary": [
                                "say + (that) S + V  ≠  tell + O + (that) S + V.",
                                "Reported questions luôn theo trật tự S + V (dùng if/whether cho Yes/No, không dùng do/does/did).",
                                "Reported requests: ask / tell + someone + (not) to V.",
                            ],
                            "knowledge_connection": {
                                "previous": "Ứng dụng kiến thức các thì quá khứ từ Unit 1 để thực hiện phép lùi thì chuẩn xác.",
                                "next": "Bài 4.3 đọc bài phân tích giao tiếp trong các mối quan hệ đa văn hóa.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U4.2] Chuyển câu hỏi trực tiếp sang tường thuật ĐÚNG: 'Did you enjoy the workshop?' -> Anna asked me...",
                                [
                                    "if I had enjoyed the workshop.",
                                    "if did I enjoy the workshop?",
                                    "whether had I enjoyed the workshop.",
                                    "that I enjoyed the workshop.",
                                ],
                                "if I had enjoyed the workshop.",
                                "Câu hỏi Yes/No dùng 'if/whether' + trật tự S + V (không đảo ngữ, không dùng 'did') và lùi Past Simple -> Past Perfect.",
                                "grammar_practice",
                                10,
                            ),
                            _mcq(
                                "[B1 U4.2] Chọn câu dùng 'say / tell' và yêu cầu phủ định ĐÚNG hoàn toàn:",
                                [
                                    "My teammate told me not to worry because he said he would handle the slides.",
                                    "My teammate said me to not worry because he told he would handle the slides.",
                                    "My teammate told that don't worry because he said me he will handle the slides.",
                                    "My teammate asked me don't worry because he will handle the slides.",
                                ],
                                "My teammate told me not to worry because he said he would handle the slides.",
                                "'tell + me + not to V' và 'say + (that) S + would V' đều hoàn toàn chuẩn xác.",
                                "grammar_practice",
                                10,
                            ),
                            _fill(
                                "[B1 U4.2] Điền 'said' hoặc 'told': 'Minh ____ us that he was moving to Da Nang next month.'",
                                ["told"],
                                "Phía sau có tân ngữ chỉ người 'us' ngay lập tức -> bắt buộc dùng 'told'.",
                                "4 chữ cái",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u4-l3-friendship-communication-reading",
                        "title": "Bài 4.3: Đọc hiểu — Nghệ thuật lắng nghe chủ động trong các mối quan hệ hiện đại",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bài viết tâm lý giao tiếp bậc B1 (~215 từ), phân biệt nghe thụ động với lắng nghe chủ động và hiểu các ví dụ tường thuật.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Đọc hiểu văn bản giải thích khái niệm tâm lý đời sống (active listening) với dẫn chứng cụ thể.",
                                "Phân biệt lời khuyên thực tế mà tác giả ủng hộ với các thói quen giao tiếp gây hiểu lầm.",
                            ],
                            "introduction": "Nhiều cuộc tranh cãi giữa bạn bè, đồng nghiệp hay người thân không đến từ sự thiếu quan tâm, mà từ việc ta bận chuẩn bị câu trả lời thay vì thực sự lắng nghe. Bài đọc này giải thích kỹ thuật 'Active Listening'.",
                            "reading": {
                                "title": "Why Active Listening Saves Relationships",
                                "text": "Most people believe they are good listeners, yet psychologists report that we often listen just enough to plan our own reply. When a close friend shares a frustrating day at work, our first instinct is frequently to interrupt with quick advice or tell a similar story about ourselves. Although we mean well, the speaker can easily feel unheard.\n\nCommunication coaches recommend practicing 'active listening' instead. Active listening means giving the other person your full attention—putting your phone face down, maintaining comfortable eye contact, and letting them finish without jumping in. A powerful technique is paraphrasing: briefly repeating the speaker's main feeling in your own words. For example, instead of immediately saying, 'You should talk to your boss,' you might say, 'It sounds like you felt overwhelmed because the deadline changed suddenly.'\n\nIn a workshop last year, one participant told the trainer that simply summarizing her brother's concern before offering her own view had cleared up a month-long misunderstanding in ten minutes. Active listening does not mean you always have to agree. Rather, it builds trust and creates space where two people can reach a fair compromise.",
                                "translation": "Hầu hết mọi người đều tin mình biết lắng nghe, nhưng các nhà tâm lý học báo cáo rằng ta thường chỉ nghe vừa đủ để chuẩn bị sẵn câu đáp của mình. Khi một người bạn thân chia sẻ một ngày làm việc bực bội, bản năng đầu tiên của ta hay là ngắt lời bằng lời khuyên nhanh hoặc kể một câu chuyện tương tự về bản thân. Dù có ý tốt, người nói rất dễ cảm thấy không được thấu hiểu.\n\nCác chuyên gia giao tiếp khuyên nên thực hành 'lắng nghe chủ động'. Lắng nghe chủ động nghĩa là dành toàn bộ sự chú ý cho đối phương — úp điện thoại xuống, giữ giao tiếp ánh mắt thoải mái và để họ nói hết ý mà không chen ngang. Một kỹ thuật rất hiệu quả là diễn giải lại (paraphrasing): tóm tắt ngắn cảm xúc chính của người nói bằng lời của bạn. Chẳng hạn, thay vì nói ngay 'Cậu nên nói chuyện với sếp đi', bạn có thể nói 'Nghe có vẻ cậu đã thấy quá tải vì hạn chót đổi đột ngột.'\n\nTrong một buổi hội thảo năm ngoái, một học viên kể với giảng viên rằng chỉ riêng việc tóm tắt nỗi băn khoăn của anh trai trước khi nêu ý mình đã hóa giải hiểu lầm kéo dài cả tháng chỉ trong mười phút. Lắng nghe chủ động không có nghĩa bạn luôn phải đồng ý. Thay vào đó, nó xây dựng niềm tin và tạo không gian để hai người đạt được thỏa hiệp công bằng.",
                                "key_vocabulary": [
                                    {"word": "mean well", "meaning": "có ý tốt"},
                                    {"word": "jump in", "meaning": "chen ngang, nhảy vào lời người khác"},
                                    {"word": "paraphrase", "meaning": "diễn đạt lại ý của ai đó bằng ngôn từ của mình"},
                                    {"word": "feel unheard", "meaning": "cảm thấy không được lắng nghe/thấu hiểu"},
                                ],
                                "strategy_tips": [
                                    "Chú ý đoạn 3 có ví dụ tường thuật ('told the trainer that... had cleared up...') và câu làm rõ hiểu lầm phổ biến ('Active listening does not mean...').",
                                ],
                                "comprehension_questions": [
                                    "Why can giving quick advice immediately make a friend feel unheard?",
                                    "Does active listening require you to agree with everything the speaker says?",
                                ],
                            },
                            "guided_practice": {
                                "title": "Thực hành kỹ thuật Paraphrasing trong 1 câu",
                                "steps": [
                                    "Khi bạn kể: 'My teammate didn't send his part on time, so I stayed up until midnight!'",
                                    "Đáp kiểu Active Listening: 'It sounds like you felt really stressed because you had to finish his part late at night.'",
                                ],
                                "worked_example": "Thừa nhận cảm xúc TRƯỚC -> góp ý giải pháp SAU.",
                            },
                            "independent_practice": {
                                "title": "Viết 1 câu phản hồi lắng nghe chủ động",
                                "task": "Bạn của bạn nói: 'I'm nervous because I haven't spoken English in an interview before.' Viết 1 câu phản hồi bắt đầu bằng 'It sounds like...'.",
                                "self_check": ["Bạn đã tránh ngắt lời bằng mệnh lệnh mà thể hiện sự đồng cảm trước chưa?"],
                            },
                            "summary": [
                                "Lắng nghe chủ động gồm: chú ý trọn vẹn (không xem điện thoại), không ngắt lời, và diễn giải lại cảm xúc (paraphrasing).",
                                "Lắng nghe chủ động không đồng nghĩa phải đồng ý 100%, mà giúp xây niềm tin để thỏa hiệp.",
                            ],
                            "knowledge_connection": {
                                "previous": "Ứng dụng từ vựng Unit 4.1 (misunderstanding, compromise, trust) và Reported Speech Unit 4.2.",
                                "next": "Bài 4.4 luyện nghe cuộc trò chuyện kể lại một vụ hiểu lầm giữa hai người bạn cùng phòng.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U4.3] Kỹ thuật 'paraphrasing' trong lắng nghe chủ động có nghĩa là gì theo bài đọc?",
                                [
                                    "Briefly repeating the speaker's main feeling or idea in your own words",
                                    "Giving immediate advice before the speaker finishes talking",
                                    "Agreeing with everything the speaker says to avoid conflict",
                                    "Telling a longer story about your own experience",
                                ],
                                "Briefly repeating the speaker's main feeling or idea in your own words",
                                "Đoạn 2 định nghĩa rõ: 'paraphrasing: briefly repeating the speaker's main feeling in your own words.'",
                                "reading_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U4.3] Câu chuyện của người tham gia hội thảo ở đoạn 3 chứng minh điều gì?",
                                [
                                    "Summarizing the other person's concern first can quickly resolve a long misunderstanding.",
                                    "Brothers and sisters should never discuss disagreements in person.",
                                    "Active listening takes at least a month to show any effect.",
                                    "You should always agree with family members to keep peace.",
                                ],
                                "Summarizing the other person's concern first can quickly resolve a long misunderstanding.",
                                "Đoạn 3 nêu: 'simply summarizing her brother's concern before offering her own view had cleared up a month-long misunderstanding in ten minutes.'",
                                "reading_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U4.3] Theo bài đọc, lắng nghe chủ động đồng nghĩa với việc bạn luôn phải đồng ý với quan điểm của người nói.",
                                False,
                                "Sai — bài nêu rõ: 'Active listening does not mean you always have to agree.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u4-l4-resolving-conflict-listening",
                        "title": "Bài 4.4: Luyện nghe — Kể lại một hiểu lầm & Tìm giải pháp thỏa hiệp",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu hội thoại có nhiều câu tường thuật (Reported Speech), xác định nguyên nhân thực sự của hiểu lầm và thỏa hiệp cuối cùng.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Theo dõi chính xác ai đã nói gì trong hội thoại tường thuật giữa ba nhân vật (Vy, Nam và bạn cùng phòng Tuấn).",
                                "Xác định thỏa hiệp cụ thể mà các nhân vật thống nhất ở cuối hội thoại.",
                            ],
                            "introduction": "Khi bạn bè kể lại một xích mích, họ dùng rất nhiều 'He said...', 'I told him...', 'He asked if...'. Hãy nghe kỹ xem điều gì đã gây hiểu lầm giữa Vy và bạn cùng phòng nhé!",
                            "listening": _b1_listening(
                                "Vy kể với Nam về vụ hiểu lầm nhỏ giữa cô và bạn cùng phòng Mai, và cách hai người đã thỏa hiệp ổn thỏa.",
                                "Nam: Hey Vy, you look much happier today! Did you and your roommate Mai clear up that misunderstanding about the apartment chores?\nVy: Yes, finally! Last week I felt frustrated because the kitchen sink was always full. When I texted her about it, she didn't reply for two days, so I assumed she was ignoring me.\nNam: Oh, what had actually happened?\nVy: Yesterday evening we sat down over tea. She told me she hadn't meant to ignore my message—she said she had been working overtime all week and hadn't even opened our group chat. Then she asked me whether we could create a simple weekend cleaning schedule instead of arguing over texts.\nNam: That's a really mature compromise! What did you agree on?\nVy: She offered to cook dinner on Tuesdays and Thursdays since I have late classes, and I told her I would handle kitchen cleanup and grocery shopping on weekends. Honestly, talking face-to-face worked ten times better than texting.",
                                "Nam: Này Vy, hôm nay trông cậu vui hẳn lên đấy! Cậu với bạn cùng phòng Mai đã hóa giải hiểu lầm vụ việc nhà trong căn hộ rồi à?\nVy: Ừ, cuối cùng cũng xong! Tuần trước tớ thấy bực vì bồn rửa chén lúc nào cũng đầy. Khi tớ nhắn tin nhắc, cậu ấy không trả lời suốt hai ngày nên tớ tưởng cậu ấy phớt lờ mình.\nNam: Ồ, thế thực ra chuyện gì đã xảy ra?\nVy: Tối qua hai đứa ngồi uống trà nói chuyện. Cậu ấy bảo với tớ rằng không hề cố ý lơ tin nhắn — cậu ấy nói cả tuần tăng ca suốt và thậm chí còn chưa mở nhóm chat. Rồi cậu ấy hỏi tớ liệu tụi mình có thể lập một lịch dọn dẹp cuối tuần đơn giản thay vì tranh cãi qua tin nhắn không.\nNam: Đúng là thỏa hiệp trưởng thành thật đấy! Hai cậu đã chốt phương án gì?\nVy: Cậu ấy đề nghị nấu bữa tối thứ Ba và thứ Năm vì tớ có lớp muộn, còn tớ bảo mình sẽ lo dọn bếp và đi chợ vào cuối tuần. Thật lòng thì nói chuyện trực tiếp hiệu quả gấp mười lần nhắn tin.",
                                [
                                    "assumed she was ignoring me (cứ tưởng cậu ấy phớt lờ mình)",
                                    "hadn't meant to (không hề cố ý)",
                                    "working overtime (làm thêm giờ / tăng ca)",
                                    "talk face-to-face (nói chuyện trực tiếp mặt đối mặt)",
                                ],
                                "Tách bạch 2 lớp thông tin: (1) Vy NGHĨ gì ban đầu ('assumed she was ignoring me') vs. (2) Sự thật Mai KỂ LẠI ('working overtime all week').",
                            ),
                            "guided_practice": {
                                "title": "Kiểm tra phân công thỏa hiệp từ bài nghe",
                                "steps": [
                                    "Hiểu lầm: Vy tưởng Mai phớt lờ tin nhắn; thực tế Mai tăng ca suốt tuần chưa mở nhóm chat.",
                                    "Thỏa hiệp: Mai nấu ăn tối thứ Ba & thứ Năm; Vy dọn bếp & đi chợ cuối tuần.",
                                ],
                                "worked_example": "Vì sao Mai không trả lời tin nhắn 2 ngày? -> Because she had been working overtime and hadn't opened the group chat.",
                            },
                            "independent_practice": {
                                "title": "Tường thuật lại thỏa hiệp của Vy và Mai",
                                "task": "Nói thành tiếng 2 câu tường thuật bắt đầu bằng 'Mai told Vy that...' và 'Vy told Mai that...'.",
                                "self_check": ["Bạn đã lùi thì chuẩn trong cả hai câu tường thuật chưa?"],
                            },
                            "summary": [
                                "Nghe hiểu Reported Speech cần chú ý phân biệt suy đoán ban đầu ('assumed') với sự thật được tường thuật lại ('told me she hadn't meant to...').",
                            ],
                            "knowledge_connection": {
                                "previous": "Luyện nghe thực tế Reported Speech + Past Perfect Continuous ('had been working overtime') + từ vựng Unit 4.",
                                "next": "Bài 4.5 thực hành Nói hóa giải hiểu lầm & Viết email/tin nhắn giải quyết bất đồng tinh tế.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U4.4] Nguyên nhân thực sự khiến Mai không trả lời tin nhắn của Vy suốt hai ngày là gì?",
                                [
                                    "She had been working overtime all week and hadn't opened the group chat.",
                                    "She was angry about the kitchen schedule and deliberately ignored Vy.",
                                    "She had lost her phone during a weekend trip.",
                                    "She wanted to move out of the apartment immediately.",
                                ],
                                "She had been working overtime all week and hadn't opened the group chat.",
                                "Vy tường thuật lại lời Mai: 'she said she had been working overtime all week and hadn't even opened our group chat.'",
                                "listening_comprehension",
                                10,
                            ),
                            _mcq(
                                "[B1 U4.4] Theo thỏa hiệp mới, Vy phụ trách những công việc nào?",
                                [
                                    "Kitchen cleanup and grocery shopping on weekends",
                                    "Cooking dinner on Tuesdays and Thursdays",
                                    "Paying all the apartment bills alone",
                                    "Cleaning the living room every morning",
                                ],
                                "Kitchen cleanup and grocery shopping on weekends",
                                "Vy nói: 'I told her I would handle kitchen cleanup and grocery shopping on weekends.'",
                                "listening_comprehension",
                                10,
                            ),
                            _tf(
                                "[B1 U4.4] Vy nhận thấy nhắn tin qua nhóm chat giúp giải quyết bất đồng hiệu quả hơn nói chuyện trực tiếp.",
                                False,
                                "Sai — Vy kết luận ngược lại: 'talking face-to-face worked ten times better than texting.'",
                                10,
                            ),
                        ],
                    },
                    {
                        "slug": "en-b1-u4-l5-conflict-resolution-speaking-writing",
                        "title": "Bài 4.5: Nói & Viết — Giải quyết Hiểu lầm Lịch sự & Viết Email Xin lỗi / Đề xuất Thỏa hiệp",
                        "skill_focus": "mixed",
                        "objective": "Xử lý cuộc trò chuyện hóa giải bất đồng bằng ngôn ngữ không đổ lỗi ('I-statements') và viết tin nhắn/email xin lỗi + đề xuất giải pháp (120–150 từ).",
                        "estimated_minutes": 22,
                        "content": {
                            "learning_objectives": [
                                "Áp dụng công thức 'I-statements' ('I felt concerned when...' thay vì 'You always...') để giải quyết bất đồng mà không làm căng thẳng leo thang.",
                                "Viết email xin lỗi chuyên nghiệp hoặc hòa giải bạn bè gồm 4 bước: thừa nhận -> giải thích ngắn (không đổ lỗi) -> đề xuất giải pháp -> cam kết tương lai.",
                            ],
                            "introduction": "Cách bạn viết một lời xin lỗi hay đề xuất thỏa hiệp thể hiện bản lĩnh giao tiếp ở trình độ B1. Thay vì buộc tội đối phương, hãy tập trung vào giải pháp chung!",
                            "speaking": {
                                "topic": "Hóa giải hiểu lầm với đồng đội hoặc bạn cùng nhóm học",
                                "scenario": "Đồng đội của bạn quên gửi phần bài thuyết trình đúng hẹn khiến cả nhóm phải làm gấp; hai bạn trao đổi thẳng thắn nhưng tôn trọng để rút kinh nghiệm.",
                                "useful_phrases": [
                                    "Can we talk for a few minutes to clear up a small misunderstanding?",
                                    "I felt a bit stressed when the draft arrived late, because we needed time to review.",
                                    "I completely understand that you had a busy week.",
                                    "How about we set an internal check-in two days before the deadline next time?",
                                ],
                                "prompts": [
                                    "Open the conversation calmly without blaming.",
                                    "Use an 'I-statement' to describe the impact.",
                                    "Listen to the other person's perspective and propose a fair compromise.",
                                ],
                                "sample_dialogue": [
                                    "A: Hey Khoa, do you have a minute? I'd like to clear up what happened with yesterday's group slides.",
                                    "B: Sure, and I'm really sorry I sent my section so late. I didn't mean to put extra pressure on you.",
                                    "A: Thanks for saying that. I felt stressed because we only had an hour left to edit, though I know you've been busy with exams.",
                                    "B: You're right, I should have told you earlier that I was falling behind.",
                                    "A: No hard feelings! Next time, how about we agree to share a rough outline two days early?",
                                    "B: That's a great compromise—I'll definitely stick to it.",
                                ],
                                "pronunciation_focus": "Giữ ngữ điệu nhẹ nhàng, tránh lên giọng gay gắt ở các câu hỏi mở ('Do you have a minute?').",
                                "tips": "Cụm 'No hard feelings!' (Không có gì để bụng đâu!) là cách khép lại bất đồng cực kỳ tự nhiên và thân thiện.",
                            },
                            "writing": {
                                "task": "Viết một email hoặc tin nhắn dài (120–150 từ) gửi một người bạn hoặc đồng nghiệp để xin lỗi về một hiểu lầm/sự chậm trễ gần đây, tường thuật lại ngắn gọn điều đã xảy ra và đề xuất phương án khắc phục.",
                                "word_count_target": "120–150 từ",
                                "structure_guide": [
                                    "Mở đầu: Nêu thẳng mục đích xin lỗi / hóa giải hiểu lầm một cách chân thành.",
                                    "Giải thích ngắn: Tường thuật bối cảnh (dùng Past Simple/Past Perfect hoặc Reported Speech) — KHÔNG đổ lỗi.",
                                    "Đề xuất giải pháp/thỏa hiệp: Nêu bước khắc phục cụ thể ngay lúc này.",
                                    "Kết thúc: Cam kết cải thiện và bày tỏ sự trân trọng mối quan hệ.",
                                ],
                                "checklist": [
                                    "Có lời xin lỗi trực tiếp và chân thành ('I'm truly sorry for...')?",
                                    "Có đề xuất giải pháp cụ thể để lấy lại niềm tin?",
                                    "Có dùng đúng Reported Speech hoặc từ vựng Unit 4 (misunderstanding, compromise, trustworthy)?",
                                ],
                                "sample_answer": "Hi David,\n\nI'm writing to sincerely apologize for the misunderstanding about our team presentation yesterday. I realize that missing our 4:00 p.m. check-in caused unnecessary stress for you and the rest of the group.\n\nEarlier in the afternoon, my supervisor asked me to help solve an urgent customer issue, and I wrongly assumed my short text in the chat had gone through. When I finally checked my phone, I saw that you had been waiting for my slides for over an hour. I should have called you directly instead of relying on a quick message.\n\nTo make sure this never happens again, I've already finalized my slides and added speaker notes for tomorrow. Going forward, how about we confirm every schedule change with a quick call? I really value our collaboration and appreciate your patience.\n\nBest,\nTuan",
                                "sample_vi": "Chào David,\n\nMình viết thư này để chân thành xin lỗi về sự hiểu lầm liên quan đến bài thuyết trình nhóm hôm qua. Mình hiểu rằng việc lỡ buổi rà soát lúc 4 giờ chiều đã gây căng thẳng không đáng có cho cậu và cả nhóm.\n\nĐầu buổi chiều, cấp trên nhờ mình xử lý một vấn đề khẩn của khách hàng, và mình đã nhầm tưởng tin nhắn ngắn mình gửi trong nhóm đã đi. Khi kiểm tra lại điện thoại, mình mới thấy cậu đã chờ slide của mình hơn một tiếng. Đáng lẽ mình nên gọi trực tiếp cho cậu thay vì chỉ dựa vào một tin nhắn vội.\n\nĐể chuyện này không bao giờ lặp lại, mình đã hoàn thiện xong toàn bộ slide và thêm ghi chú thuyết trình cho ngày mai. Từ giờ trở đi, chúng ta xác nhận mọi thay đổi lịch bằng một cuộc gọi nhanh nhé? Mình thực sự trân trọng sự hợp tác của tụi mình và cảm ơn sự kiên nhẫn của cậu.\n\nThân mến,\nTuấn",
                                "common_errors": [
                                    "Xin lỗi kiểu đổ lỗi ('I'm sorry you felt angry' -> thiếu chân thành; hãy nói 'I'm sorry for missing the check-in').",
                                ],
                            },
                            "guided_practice": {
                                "title": "Chuyển câu buộc tội sang 'I-statement' văn minh",
                                "steps": [
                                    "Buộc tội: 'You never reply on time!' -> I-statement: 'I felt worried when I didn't hear back before the deadline.'",
                                    "Xin lỗi hời hợt: 'Sorry, I was busy.' -> Chân thành: 'I'm truly sorry for the delay; I've already completed my part.'",
                                ],
                                "worked_example": "I really value our friendship, so let's clear this up calmly.",
                            },
                            "independent_practice": {
                                "title": "Viết tin nhắn hòa giải 130 từ của riêng bạn",
                                "task": "Soạn email/tin nhắn theo 4 bước structure_guide và tự kiểm tra theo checklist.",
                                "self_check": ["Lời xin lỗi có nhận trách nhiệm rõ ràng và có giải pháp cụ thể chưa?"],
                            },
                            "summary": [
                                "Giải quyết mâu thuẫn chuẩn B1: thừa nhận tác động -> giải thích ngắn gọn không đổ lỗi -> đề xuất thỏa hiệp cụ thể -> khẳng định sự trân trọng mối quan hệ.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng kết toàn bộ Unit 4 và Chương 2 (Giao tiếp công sở & Mối quan hệ xã hội).",
                                "next": "Hoàn thành Unit 4 & Chương 2 Assessment rồi chuyển sang Chương 3 (Du lịch – Văn hóa & Truyền thông – Công nghệ)!",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "[B1 U4.5] Câu nào là một 'I-statement' lịch sự giúp hạ nhiệt hiểu lầm tốt nhất?",
                                [
                                    "I felt concerned when the slides arrived late because we had very little time left to edit.",
                                    "You always ruin our team presentations by waiting until the final hour to send your slides!",
                                    "I'm sorry you got so upset over a tiny delay when there was really no good reason to panic.",
                                    "You told me don't worry yesterday afternoon, so this entire scheduling mess is completely your fault.",
                                ],
                                "I felt concerned when the slides arrived late because we had very little time left to edit.",
                                "Nêu cảm nhận cá nhân ('I felt concerned when...') + lý do khách quan giúp mở đối thoại xây dựng mà không công kích cá nhân.",
                                "vocabulary_practice",
                                10,
                            ),
                            _order(
                                "[B1 U4.5] Sắp xếp thành câu tường thuật lại yêu cầu của cấp trên:",
                                ["My", "supervisor", "asked", "me", "to", "solve", "an", "urgent", "issue."],
                                "Cấu trúc yêu cầu tường thuật: S + asked + O + to V ('asked me to solve...').",
                                15,
                            ),
                            _fill(
                                "[B1 U4.5] Điền 1 giới từ thích hợp: 'I am writing to sincerely apologize ____ the delay in sending my report.'",
                                ["for"],
                                "Cấu trúc chuẩn là 'apologize to [ai] FOR [việc gì]'.",
                                "3 chữ cái",
                                10,
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "[B1 Unit 4 Assessment] Chuyển câu sau sang Reported Speech ĐÚNG: 'Where did you meet your business partner?' -> She asked me...",
                        [
                            "where I had met my business partner.",
                            "where did I meet my business partner?",
                            "where had I met my business partner.",
                            "if where I met my business partner.",
                        ],
                        "where I had met my business partner.",
                        "Câu hỏi có từ để hỏi Wh- giữ nguyên từ 'where' + trật tự S + V (không đảo ngữ, không dùng 'did') và lùi Past Simple -> Past Perfect.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "[B1 Unit 4 Assessment] Chọn câu dùng ĐÚNG 'say/tell' và từ vựng Unit 4:",
                        [
                            "She told me she wanted to clear up the misunderstanding and keep in touch.",
                            "She said me she wanted to clean the misunderstanding and keep contact.",
                            "He told that he got along his colleagues very good.",
                            "She asked him to not lose touch with his family.",
                        ],
                        "She told me she wanted to clear up the misunderstanding and keep in touch.",
                        "'told me' (có tân ngữ người), 'clear up the misunderstanding' và 'keep in touch' đều chuẩn xác.",
                        "grammar_practice",
                        15,
                    ),
                    _fill(
                        "[B1 Unit 4 Assessment] Điền 2 từ (cách nhau 1 dấu cách) cho yêu cầu phủ định: 'The coach told us ____ ____ interrupt each other during discussions.'",
                        ["not to"],
                        "Yêu cầu phủ định dùng 'tell + O + not to + V' (KHÔNG phải 'to not').",
                        "2 từ",
                        15,
                    ),
                    _tf(
                        "[B1 Unit 4 Assessment] Trong câu tường thuật 'He asked me if did I finish the task', cấu trúc ngữ pháp đã chính xác.",
                        False,
                        "Sai — câu hỏi tường thuật KHÔNG dùng trợ động từ đảo ngữ 'did'; đúng phải là 'He asked me if I had finished the task.'",
                        15,
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "[B1 Chương 2] Chọn câu ĐÚNG ngữ pháp hoàn toàn:",
                [
                    "The manager told us she would send the agenda as soon as the client confirmed the time.",
                    "The manager said us she will send the agenda as soon as the client will confirm the time.",
                    "The manager asked us when does the meeting start tomorrow?",
                    "The manager told us to not reschedule the review.",
                ],
                "The manager told us she would send the agenda as soon as the client confirmed the time.",
                "Tường thuật quá khứ chuẩn xác: 'told us' + 'would send' + 'as soon as ... confirmed'.",
                "grammar_practice",
                15,
            ),
            _mcq(
                "[B1 Chương 2] Chọn cặp từ hoàn chỉnh: 'Let's ____ with QA on the test report and ____ the critical bugs first.'",
                ["collaborate / prioritize", "reschedule / compromise", "apologize / trust", "follow / ignore"],
                "collaborate / prioritize",
                "'collaborate with [nhóm] on [tài liệu]' và 'prioritize + [việc quan trọng]'.",
                "vocabulary_practice",
                15,
            ),
            _fill(
                "[B1 Chương 2] Điền 1 từ: 'Good colleagues listen patiently so they can reach a fair ____ when they disagree.'",
                ["compromise"],
                "Cụm từ chuẩn là 'reach a compromise' (đạt được thỏa hiệp).",
                "10 chữ cái, bắt đầu bằng c",
                15,
            ),
            _order(
                "[B1 Chương 2] Sắp xếp thành câu tường thuật câu hỏi Yes/No chuẩn:",
                ["She", "asked", "me", "whether", "I", "could", "attend", "the", "review."],
                "Câu hỏi tường thuật Yes/No: S + asked + O + whether/if + S + could + V.",
                15,
            ),
        ],
    },
]
