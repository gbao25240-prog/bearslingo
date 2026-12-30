"""English A1 Master Curriculum — Part 1 (Modules 1-2, Units 1-4, 20 full lessons).

Preserves existing legacy slug `en-a1-greetings-to-be` inside Unit 1 so existing
learner progress is never orphaned.
"""

from __future__ import annotations

import hashlib
import random

AUDIO_NOTE = (
    "Chưa có file thu âm phòng thu; hiện hỗ trợ giọng đọc TTS trình duyệt kèm transcript đầy đủ."
)


def _mcq(prompt: str, options: list[str], answer: str, explanation: str, ex_type: str = "multiple_choice", points: int = 10) -> dict:
    return {
        "exercise_type": ex_type,
        "prompt": prompt,
        "payload": {"options": options},
        "correct_answer": {"value": answer},
        "explanation": explanation,
        "points": points,
    }


def _fill(prompt: str, accepted: list[str], explanation: str, hint: str = "", points: int = 10) -> dict:
    deduped: list[str] = []
    seen_low: set[str] = set()
    for a in accepted:
        low = str(a).strip().lower()
        if low not in seen_low:
            seen_low.add(low)
            deduped.append(a)
    return {
        "exercise_type": "fill_blank",
        "prompt": prompt,
        "payload": {"hint": hint} if hint else {},
        "correct_answer": {"value": deduped[0], "accepted": deduped},
        "explanation": explanation,
        "points": points,
    }


def _order(prompt: str, words: list[str], explanation: str, points: int = 10) -> dict:
    # Pure-stdlib deterministic non-cyclic Fisher-Yates shuffle so canonical payload.words never leaks order
    n = len(words)
    if n <= 1:
        shuffled = list(words)
    else:
        digest = hashlib.sha256(f"bearlingo:pack_so:{prompt}|{' '.join(words)}".encode("utf-8")).digest()
        rng = random.Random(int.from_bytes(digest[:16], "big"))
        shuffled = list(words)
        for _ in range(32):
            cand = list(words)
            rng.shuffle(cand)
            is_bad = cand == words or (
                n >= 4 and (cand == list(reversed(words)) or any(cand == words[k:] + words[:k] for k in range(1, n)))
            )
            if not is_bad:
                shuffled = cand
                break
        else:
            if n >= 4:
                shuffled[0], shuffled[2] = shuffled[2], shuffled[0]
                shuffled[1], shuffled[-1] = shuffled[-1], shuffled[1]
            else:
                shuffled[0], shuffled[1] = shuffled[1], shuffled[0]
    return {
        "exercise_type": "sentence_ordering",
        "prompt": prompt,
        "payload": {"words": shuffled},
        "correct_answer": {"order": words},
        "explanation": explanation,
        "points": points,
    }


def _tf(prompt: str, is_true: bool, explanation: str, points: int = 10) -> dict:
    return {
        "exercise_type": "true_false",
        "prompt": prompt,
        "payload": {"statement": prompt},
        "correct_answer": {"value": "true" if is_true else "false"},
        "explanation": explanation,
        "points": points,
    }


def _match(prompt: str, pairs: dict[str, str], explanation: str, points: int = 15) -> dict:
    left = list(pairs.keys())
    right = list(reversed(list(pairs.values())))
    return {
        "exercise_type": "matching",
        "prompt": prompt,
        "payload": {"left": left, "right": right},
        "correct_answer": {"pairs": pairs},
        "explanation": explanation,
        "points": points,
    }


EN_A1_MODULES_1_2: list[dict] = [
    # =========================================================================
    # MODULE 1: FIRST CONTACT & PERSONAL IDENTITY (UNITS 1–2)
    # =========================================================================
    {
        "title": "Chương 1: Chào hỏi, Phát âm & Thông tin cá nhân",
        "description": "Xây dựng nền tảng giao tiếp đầu tiên cho người học từ con số 0: bảng chữ cái, chào hỏi, động từ To Be, quốc tịch và nghề nghiệp.",
        "objectives": [
            "Đánh vần tên riêng, chào hỏi lịch sự theo thời điểm trong ngày và tạm biệt tự nhiên.",
            "Sử dụng chính xác động từ To Be (am/is/are) ở thể khẳng định, phủ định và câu hỏi.",
            "Hỏi và trả lời thông tin cá nhân cơ bản: tên, tuổi, quốc tịch, thành phố và nghề nghiệp.",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 1: ALPHABET, SOUNDS & BASIC GREETINGS
            # -----------------------------------------------------------------
            {
                "title": "Unit 1: Alphabet, Sounds & Basic Greetings",
                "description": "Làm quen 26 chữ cái tiếng Anh, cách đánh vần tên, lời chào theo buổi và động từ To Be căn bản.",
                "lessons": [
                    {
                        "slug": "en-a1-u1-l1-alphabet-greetings",
                        "title": "Bài 1.1: Bảng chữ cái, Đánh vần & Lời chào cơ bản",
                        "skill_focus": "vocabulary",
                        "objective": "Nhận diện 26 chữ cái tiếng Anh, đánh vần tên riêng và dùng lời chào phù hợp hoàn cảnh.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt nhóm chữ cái dễ nhầm khi nghe đánh vần (A/E/I, G/J, B/P).",
                                "Sử dụng lời chào thân mật và lịch sự (Hello, Good morning/afternoon/evening, Goodbye).",
                                "Biết cách hỏi và trả lời khi cần đánh vần tên riêng: 'How do you spell your name?'",
                            ],
                            "introduction": "Khi gặp người nước ngoài lần đầu hoặc làm thủ tục tại sân bay, khách sạn, hai việc đầu tiên bạn luôn làm là chào hỏi và đánh vần tên mình. Bài học này giúp bạn làm chủ bảng chữ cái tiếng Anh cùng các lời chào tự nhiên nhất ở trình độ A1.",
                            "vocabulary": [
                                {
                                    "word": "good morning",
                                    "reading": "/ɡʊd ˈmɔːr.nɪŋ/",
                                    "pos": "phrase",
                                    "meaning": "chào buổi sáng (trước 12 giờ trưa)",
                                    "example": "Good morning, everyone. Welcome to English class.",
                                    "example_vi": "Chào buổi sáng mọi người. Chào mừng đến với lớp tiếng Anh.",
                                    "collocations": ["say good morning", "good morning sir/ma'am"],
                                    "context": "Dùng trong môi trường lịch sự, lớp học, công sở hoặc khi gặp người lớn tuổi.",
                                    "common_mistake": "Dùng 'Good morning' vào buổi chiều (sau 12h phải dùng 'Good afternoon').",
                                    "confusable_with": "Good night (chỉ dùng khi chúc ngủ ngon hoặc tạm biệt buổi tối muộn, không dùng để chào mở đầu).",
                                },
                                {
                                    "word": "good afternoon",
                                    "reading": "/ɡʊd ˌæf.tɚˈnuːn/",
                                    "pos": "phrase",
                                    "meaning": "chào buổi chiều (khoảng 12h–18h)",
                                    "example": "Good afternoon, Ms. Lan. How are you today?",
                                    "example_vi": "Chào buổi chiều cô Lan. Hôm nay cô có khỏe không ạ?",
                                    "collocations": ["good afternoon everyone"],
                                    "context": "Giao tiếp lịch sự vào buổi chiều tại văn phòng, cửa hàng, cuộc hẹn.",
                                    "common_mistake": "Quên trọng âm ở âm tiết 'noon' (/ˌæf.tɚˈnuːn/).",
                                },
                                {
                                    "word": "spell",
                                    "reading": "/spel/",
                                    "pos": "verb",
                                    "meaning": "đánh vần từng chữ cái",
                                    "example": "Could you spell your last name, please? — N-G-U-Y-E-N.",
                                    "example_vi": "Bạn có thể đánh vần họ của mình không? — N-G-U-Y-E-N.",
                                    "collocations": ["spell a word", "spell your name"],
                                    "context": "Cực kỳ hữu ích khi đặt bàn, đăng ký tài khoản hoặc nghe điện thoại.",
                                    "common_mistake": "Nhầm 'spell' (đánh vần) với 'read' (đọc cả từ).",
                                },
                                {
                                    "word": "nice to meet you",
                                    "reading": "/naɪs tuː miːt juː/",
                                    "pos": "phrase",
                                    "meaning": "rất vui được gặp bạn (lần đầu)",
                                    "example": "Hi, I'm Minh. Nice to meet you!",
                                    "example_vi": "Chào bạn, mình là Minh. Rất vui được gặp bạn!",
                                    "collocations": ["Nice to meet you, too."],
                                    "context": "Chỉ dùng ở lần gặp đầu tiên; gặp lại người quen dùng 'Nice to see you again'.",
                                    "common_mistake": "Dùng 'Nice to meet you' với người đã gặp nhiều lần.",
                                    "confusable_with": "Nice to see you (dùng khi gặp lại người đã quen).",
                                },
                                {
                                    "word": "see you later",
                                    "reading": "/siː juː ˈleɪ.tɚ/",
                                    "pos": "phrase",
                                    "meaning": "hẹn gặp lại bạn sau nhé",
                                    "example": "Bye, Hoa! See you later at school.",
                                    "example_vi": "Tạm biệt Hoa nhé! Hẹn gặp lại cậu ở trường.",
                                    "collocations": ["see you tomorrow", "see you soon"],
                                    "context": "Lời tạm biệt thân mật với bạn bè, đồng nghiệp.",
                                    "common_mistake": "Nói 'See you again' khi chỉ tạm biệt ngắn trong ngày (tự nhiên hơn là 'See you later').",
                                },
                            ],
                            "guided_practice": {
                                "title": "Luyện đánh vần theo nhóm âm vần",
                                "steps": [
                                    "Nhóm vần /eɪ/: A, H, J, K — đọc kéo nhẹ âm /eɪ/.",
                                    "Nhóm vần /iː/: B, C, D, E, G, P, T, V, Z (Anh-Mỹ).",
                                    "Nhóm vần /e/: F, L, M, N, S, X — chú ý âm đầu /e/ ngắn.",
                                    "Thực hành đánh vần tên của chính bạn thành tiếng 3 lần thật rõ từng chữ cái.",
                                ],
                                "worked_example": "A: How do you spell your first name? -> B: It's L-I-N-H.",
                            },
                            "independent_practice": {
                                "title": "Tự giới thiệu & đánh vần tên trong 3 câu",
                                "task": "Chọn thời điểm hiện tại, nói lời chào phù hợp, giới thiệu tên của bạn và đánh vần họ của bạn bằng tiếng Anh.",
                                "self_check": [
                                    "Đã chọn đúng Good morning / Good afternoon / Good evening theo giờ chưa?",
                                    "Đã phân biệt rõ âm G (/dʒiː/) và J (/dʒeɪ/) nếu tên có chữ này chưa?",
                                ],
                            },
                            "summary": [
                                "Chào lịch sự theo buổi: Good morning (<12h), Good afternoon (12h–18h), Good evening (>18h); Good night dùng để chúc ngủ ngon/tạm biệt tối.",
                                "Gặp lần đầu nói 'Nice to meet you' — đáp lại 'Nice to meet you, too'.",
                                "Hỏi đánh vần: 'How do you spell your name?'",
                            ],
                            "knowledge_connection": {
                                "previous": "Bài mở đầu của toàn bộ giáo trình English A1 — không yêu cầu kiến thức nền.",
                                "next": "Bài 1.2 sẽ ghép lời chào với động từ To Be (am/is/are) để tạo câu giới thiệu hoàn chỉnh.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Bây giờ là 9 giờ sáng và bạn gặp thầy giáo lần đầu trong ngày. Lời chào nào lịch sự và đúng thời điểm nhất?",
                                ["Good morning, teacher!", "Good night, teacher!", "Good afternoon, teacher!", "See you later, teacher!"],
                                "Good morning, teacher!",
                                "Trước 12 giờ trưa ta dùng 'Good morning'. 'Good night' chỉ dùng để tạm biệt buổi tối hoặc chúc ngủ ngon.",
                                "vocabulary_practice",
                            ),
                            _match(
                                "Nối mỗi tình huống giao tiếp với câu tiếng Anh phù hợp nhất:",
                                {
                                    "Chào lúc 3 giờ chiều": "Good afternoon",
                                    "Lần đầu gặp bạn mới": "Nice to meet you",
                                    "Hỏi cách đánh vần tên": "How do you spell your name?",
                                    "Tạm biệt bạn cùng lớp": "See you later",
                                },
                                "Mỗi lời chào gắn với thời điểm hoặc mức độ quen biết cụ thể.",
                            ),
                            _fill(
                                "Điền 1 từ còn thiếu để hỏi cách đánh vần tên: 'How do you ____ your name?'",
                                ["spell"],
                                "Động từ 'spell' có nghĩa là đánh vần từng chữ cái.",
                                "Động từ bắt đầu bằng chữ s (5 chữ cái)",
                            ),
                            _order(
                                "Sắp xếp thành câu đáp lời chào làm quen lần đầu:",
                                ["Nice", "to", "meet", "you,", "too!"],
                                "Khi gặp lần đầu, ta đáp lại 'Nice to meet you' bằng 'Nice to meet you, too!'.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-greetings-to-be",
                        "title": "Bài 1.2: Động từ To Be (am / is / are) & Câu giới thiệu",
                        "skill_focus": "grammar",
                        "objective": "Chia đúng động từ To Be (am, is, are) ở thể khẳng định, phủ định và câu hỏi Yes/No.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Ghép đúng đại từ nhân xưng chủ ngữ (I, you, he, she, it, we, they) với am, is, are.",
                                "Đặt câu phủ định (I'm not / isn't / aren't) và câu hỏi Yes/No (Are you...? / Is she...?).",
                                "Tránh lỗi bỏ quên động từ To Be khi dịch từ tiếng Việt sang tiếng Anh.",
                            ],
                            "introduction": "Trong tiếng Việt ta nói 'Tôi là học sinh' hoặc 'Cô ấy vui' (không cần 'là'). Nhưng trong tiếng Anh, MỌI câu mô tả tên, nghề nghiệp, tính chất hay vị trí đều BẮT BUỘC có động từ To Be (am / is / are).",
                            "vocabulary": [
                                {
                                    "word": "student",
                                    "reading": "/ˈstuː.dənt/",
                                    "pos": "noun",
                                    "meaning": "học sinh, sinh viên",
                                    "example": "I am a university student in Hanoi.",
                                    "example_vi": "Tôi là sinh viên đại học ở Hà Nội.",
                                    "collocations": ["a good student", "a university student"],
                                    "context": "Dùng cho cả học sinh phổ thông lẫn sinh viên đại học.",
                                    "common_mistake": "Quên mạo từ 'a' trước danh từ nghề nghiệp số ít ('I am student' -> sai).",
                                },
                                {
                                    "word": "teacher",
                                    "reading": "/ˈtiː.tʃɚ/",
                                    "pos": "noun",
                                    "meaning": "giáo viên",
                                    "example": "She is an English teacher.",
                                    "example_vi": "Cô ấy là giáo viên tiếng Anh.",
                                    "collocations": ["an English teacher", "primary school teacher"],
                                    "context": "Khi đứng sau 'English' (bắt đầu bằng nguyên âm /ɪ/), mạo từ là 'an'.",
                                    "common_mistake": "Viết 'a English teacher' thay vì 'an English teacher'.",
                                },
                                {
                                    "word": "ready",
                                    "reading": "/ˈred.i/",
                                    "pos": "adjective",
                                    "meaning": "sẵn sàng",
                                    "example": "Are you ready for the first lesson?",
                                    "example_vi": "Bạn đã sẵn sàng cho bài học đầu tiên chưa?",
                                    "collocations": ["be ready for", "get ready"],
                                    "context": "Tính từ luôn đi cùng To Be (am/is/are ready).",
                                    "common_mistake": "Nói 'You ready?' trong văn viết chuẩn thay vì 'Are you ready?'.",
                                },
                            ],
                            "grammar": [
                                {
                                    "title": "Động từ To Be ở thì hiện tại đơn (am / is / are)",
                                    "explanation": "To Be nối chủ ngữ với tên gọi, nghề nghiệp, tính từ mô tả hoặc địa điểm. Dạng rút gọn ('m, 's, 're) rất phổ biến trong văn nói tự nhiên.",
                                    "formula": "(+) S + am/is/are + N/Adj  |  (-) S + am not / isn't / aren't + N/Adj  |  (?) Am/Is/Are + S + N/Adj?",
                                    "usage": "I -> am ('m) | He, She, It, danh từ số ít -> is ('s) | You, We, They, danh từ số nhiều -> are ('re).",
                                    "conditions": "Dùng cho sự thật ở hiện tại, tên, tuổi, nghề nghiệp, cảm xúc và vị trí.",
                                    "affirmative": ["I am (I'm) Minh.", "She is (She's) a teacher.", "They are (They're) from Vietnam."],
                                    "negative": ["I am not (I'm not) tired.", "He is not (isn't) a doctor.", "We are not (aren't) late."],
                                    "question": ["Are you a student? — Yes, I am. / No, I'm not.", "Is Nam in class? — Yes, he is. / No, he isn't."],
                                    "examples": [
                                        "I am Lan, and this is my friend Hoa.",
                                        "Are they in Room 201? — No, they aren't.",
                                    ],
                                    "common_mistakes": [
                                        "✗ I a student. -> ✓ I am a student. (Thiếu động từ To Be)",
                                        "✗ Yes, I'm. -> ✓ Yes, I am. (Không rút gọn To Be trong câu trả lời ngắn khẳng định)",
                                        "✗ He are happy. -> ✓ He is happy. (Chủ ngữ số ít He đi với is)",
                                    ],
                                    "comparison": "Khác với tiếng Việt ('Cô ấy đẹp' không có 'là'), tiếng Anh bắt buộc có To Be trước tính từ: 'She is beautiful'.",
                                }
                            ],
                            "guided_practice": {
                                "title": "Chuyển đổi 3 thể câu với To Be",
                                "steps": [
                                    "Bước 1: Xác định chủ ngữ (I / số ít / số nhiều) để chọn am, is hoặc are.",
                                    "Bước 2: Để tạo phủ định, thêm 'not' ngay sau am/is/are.",
                                    "Bước 3: Để tạo câu hỏi Yes/No, đảo am/is/are lên đầu câu trước chủ ngữ.",
                                ],
                                "worked_example": "(+) She is a nurse. -> (-) She isn't a nurse. -> (?) Is she a nurse?",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu giới thiệu bản thân",
                                "task": "Tự viết 1 câu khẳng định về tên/nghề nghiệp, 1 câu phủ định về điều không đúng về bạn, và 1 câu hỏi Yes/No dành cho bạn học.",
                                "self_check": [
                                    "Mọi câu đều có am/is/are đúng ngôi chưa?",
                                    "Danh từ nghề nghiệp số ít đã có mạo từ a/an chưa?",
                                ],
                            },
                            "summary": [
                                "I + am | He/She/It + is | You/We/They + are.",
                                "Không bao giờ rút gọn câu trả lời ngắn khẳng định: dùng 'Yes, I am.' (không viết 'Yes, I'm.').",
                                "Đảo To Be lên đầu câu để đặt câu hỏi Yes/No.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết nối trực tiếp với lời chào ở Bài 1.1 để giới thiệu bản thân hoàn chỉnh.",
                                "next": "Bài 1.3 áp dụng lời chào và To Be vào một đoạn hội thoại đọc hiểu ngày đầu nhập học.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu đúng ngữ pháp: 'Mai và Nam ____ bạn cùng lớp.'",
                                ["Mai and Nam are classmates.", "Mai and Nam is classmates.", "Mai and Nam am classmates.", "Mai and Nam classmates."],
                                "Mai and Nam are classmates.",
                                "Chủ ngữ 'Mai and Nam' gồm 2 người (số nhiều -> tương đương they) nên phải dùng 'are'.",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp các từ thành câu hỏi Yes/No đúng chuẩn:",
                                ["Are", "you", "a", "new", "student?"],
                                "Câu hỏi Yes/No với To Be đưa 'Are' lên trước chủ ngữ 'you'.",
                            ),
                            _mcq(
                                "A: 'Are you from Da Nang?' — Câu trả lời ngắn khẳng định nào đúng chuẩn?",
                                ["Yes, I am.", "Yes, I'm.", "Yes, you are.", "Yes, am I."],
                                "Yes, I am.",
                                "Trong câu trả lời ngắn khẳng định không dùng dạng rút gọn 'I'm'.",
                                "grammar_practice",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u1-l3-reading-first-day",
                        "title": "Bài 1.3: Đọc hiểu — Ngày đầu tiên ở lớp tiếng Anh",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu đoạn giới thiệu ngắn (60–80 từ) và xác định thông tin tên, lớp học, giáo viên.",
                        "estimated_minutes": 15,
                        "content": {
                            "learning_objectives": [
                                "Đọc lấy thông tin cụ thể (scanning): tên người, tên phòng học, vai trò (giáo viên/học viên).",
                                "Nhận diện động từ To Be và lời chào trong văn cảnh tự nhiên.",
                            ],
                            "introduction": "Bài đọc đầu tiên giúp bạn làm quen với việc đọc đoạn văn tiếng Anh ngắn mà không cần dịch từng chữ. Hãy chú ý các từ khóa viết hoa (tên riêng, địa điểm) và số phòng.",
                            "reading": {
                                "objective": "Đọc đoạn giới thiệu của Hoa trong ngày đầu học tiếng Anh và trả lời câu hỏi chi tiết.",
                                "context": "Bảng giới thiệu thành viên mới tại trung tâm ngoại ngữ Bearlingo.",
                                "passage": "Good morning! My name is Hoa. I am a new student in Class A1. Our classroom is Room 104. Our teacher is Mr. David. He is from Canada, and he is very friendly. My classmate is Tuan. He is from Hue, and he is a college student. We are happy to study English together.",
                                "vocabulary_highlights": [
                                    "classroom (/ˈklæs.ruːm/) — phòng học",
                                    "friendly (/ˈfrend.li/) — thân thiện",
                                    "classmate (/ˈklæs.meɪt/) — bạn cùng lớp",
                                    "together (/təˈɡeð.ɚ/) — cùng nhau",
                                ],
                                "translation_hint": "Hoa là học viên mới ở lớp A1 (phòng 104). Thầy David người Canada rất thân thiện. Bạn cùng lớp là Tuấn đến từ Huế, là sinh viên cao đẳng/đại học.",
                            },
                            "guided_practice": {
                                "title": "Kỹ thuật đọc tìm từ khóa (Scanning)",
                                "steps": [
                                    "Đọc câu hỏi trước để biết cần tìm gì (tên, số phòng hay đất nước).",
                                    "Lướt mắt tìm chữ viết hoa (Mr. David, Canada, Hue) hoặc con số (104, A1).",
                                    "Đọc trọn vẹn câu chứa từ khóa đó để xác nhận đúng/sai.",
                                ],
                                "worked_example": "Câu hỏi: 'Where is Mr. David from?' -> Tìm 'Mr. David' -> 'He is from Canada.' -> Đáp án: Canada.",
                            },
                            "independent_practice": {
                                "title": "Đọc thành tiếng & tóm tắt bằng 3 gạch đầu dòng",
                                "task": "Đọc to đoạn văn một lần với tốc độ chậm rõ, sau đó tự ghi lại 3 thông tin chính về Hoa, thầy David và Tuấn.",
                                "self_check": [
                                    "Bạn đã hiểu nghĩa đoạn văn mà không cần mở gợi ý dịch ngay từ lần đọc đầu tiên chưa?",
                                ],
                            },
                            "summary": [
                                "Scanning giúp tìm tên riêng, số phòng và thông tin cụ thể rất nhanh ở trình độ A1.",
                                "Chú ý đại từ thay thế: 'He' thay cho Mr. David hoặc Tuan, 'We' chỉ Hoa và Tuan.",
                            ],
                            "knowledge_connection": {
                                "previous": "Vận dụng lời chào (Bài 1.1) và To Be (Bài 1.2) trong ngữ cảnh đoạn văn thật.",
                                "next": "Bài 1.4 chuyển sang kỹ năng nghe hiểu và thực hành hội thoại làm quen trực tiếp.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Theo đoạn văn, phòng học của lớp A1 là phòng nào?",
                                ["Room 104", "Room 101", "Room 401", "Room 140"],
                                "Room 104",
                                "Đoạn văn nêu rõ: 'Our classroom is Room 104.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Thầy David đến từ Huế.",
                                False,
                                "Sai. Thầy David đến từ Canada ('He is from Canada'); Tuấn mới là người đến từ Huế.",
                            ),
                            _mcq(
                                "Tính từ nào trong bài dùng để miêu tả thầy David?",
                                ["friendly", "tired", "strict", "quiet"],
                                "friendly",
                                "Câu trong bài: 'He is from Canada, and he is very friendly.'",
                                "reading_comprehension",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u1-l4-listening-speaking-intro",
                        "title": "Bài 1.4: Nghe & Nói — Làm quen bạn mới tại quầy lễ tân",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu hội thoại chào hỏi, đánh vần tên tại quầy lễ tân và thực hành đóng vai giới thiệu bản thân.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Nghe bắt được tên riêng, cách đánh vần và số lớp trong hội thoại ngắn tốc độ chậm.",
                                "Thực hành tự giới thiệu và đáp lại lời chào lịch sự trong hội thoại 4 lượt.",
                            ],
                            "introduction": "Khi bước vào một lớp học mới hay trung tâm ngoại ngữ, nhân viên lễ tân sẽ hỏi tên và cách đánh vần tên của bạn. Hãy nghe đoạn hội thoại (tốc độ 0.75x hoặc 0.9x) trước khi mở transcript.",
                            "listening": {
                                "objective": "Nghe hiểu tên học viên, cách đánh vần họ và tên lớp học.",
                                "audio_status": "tts_only",
                                "audio_note": AUDIO_NOTE,
                                "audio_text": "Good morning! Welcome to Bearlingo Center. What is your name, please? Good morning. My name is Linh Pham. How do you spell your last name? P-H-A-M. Thank you, Linh. You are in Class A1, Room 202. Nice to meet you! Nice to meet you, too. Thank you!",
                                "script": [
                                    "Receptionist: Good morning! Welcome to Bearlingo Center. What is your name, please?",
                                    "Linh: Good morning. My name is Linh Pham.",
                                    "Receptionist: How do you spell your last name?",
                                    "Linh: P-H-A-M.",
                                    "Receptionist: Thank you, Linh. You are in Class A1, Room 202. Nice to meet you!",
                                    "Linh: Nice to meet you, too. Thank you!",
                                ],
                                "key_phrases": [
                                    "Welcome to... — Chào mừng đến với...",
                                    "What is your name, please? — Xin hỏi tên bạn là gì?",
                                    "last name — họ (surname)",
                                    "Nice to meet you, too. — Rất vui được gặp bạn.",
                                ],
                                "speaker_notes": "Hội thoại giữa lễ tân và học viên mới Linh Pham; khuyến nghị nghe lần 1 ở tốc độ 0.9x không xem lời thoại.",
                            },
                            "speaking": {
                                "topic": "Check-in tại lớp tiếng Anh ngày đầu tiên",
                                "situation": "Bạn đến quầy lễ tân nhận lớp học tiếng Anh và tự giới thiệu với nhân viên.",
                                "objective": "Chào hỏi, nói đầy đủ họ tên và đánh vần họ của bạn rõ ràng.",
                                "useful_expressions": [
                                    "Good morning / Good afternoon.",
                                    "My name is [First name] [Last name].",
                                    "It's [A-B-C...].",
                                    "Nice to meet you, too. Thank you!",
                                ],
                                "sample_dialogue": [
                                    "Staff: Good afternoon! What is your name, please?",
                                    "You: Good afternoon. My name is An Tran.",
                                    "Staff: How do you spell your last name?",
                                    "You: T-R-A-N.",
                                    "Staff: Great, welcome to Class A1!",
                                ],
                                "guided_task": "Đọc theo vai 'You' trong hội thoại mẫu nhưng thay bằng họ tên thật của chính bạn.",
                                "independent_task": "Tự đóng cả 2 vai (lễ tân và học viên) trong 4 lượt nói mà không nhìn màn hình, hoặc mở AI Tutor để nhập vai.",
                                "prompts": [
                                    "Say hello and give your full name.",
                                    "Spell your last name clearly letter by letter.",
                                    "Thank the receptionist and reply to 'Nice to meet you'.",
                                ],
                                "evaluation_criteria": [
                                    "Chào đúng ngữ cảnh lịch sự và có 'Thank you / please'.",
                                    "Đánh vần đủ và đúng các chữ cái trong họ của mình.",
                                    "Dùng đúng 'My name is...' và 'Nice to meet you, too.'",
                                ],
                                "tips": "Ngắt nhẹ 0.5 giây giữa mỗi chữ cái khi đánh vần để người nghe dễ ghi lại.",
                            },
                            "guided_practice": {
                                "title": "Nghe 2 lần có chiến lược",
                                "steps": [
                                    "Lần 1 (ẩn lời thoại): Nghe và đoán tên học viên + số phòng.",
                                    "Lần 2 (mở lời thoại): Đối chiếu từng chữ cái P-H-A-M và đọc nhẩm theo ngữ điệu lên giọng ở câu hỏi.",
                                ],
                                "worked_example": "Nghe 'P-H-A-M' -> Ghi nhanh từng ký tự -> Pham.",
                            },
                            "independent_practice": {
                                "title": "Thực hành Shadowing 1 phút",
                                "task": "Bật TTS ở tốc độ 0.9x và đọc đuổi theo nhân vật Linh, chú ý nối âm nhẹ ở 'Nice to meet you'.",
                                "self_check": [
                                    "Bạn đã nghe ra số phòng 202 mà chưa mở transcript chưa?",
                                ],
                            },
                            "summary": [
                                "Cụm từ lễ tân hay hỏi: 'What is your name, please?' và 'How do you spell your last name?'",
                                "Trong tiếng Anh, 'first name' là tên gọi (Linh), 'last name' là họ (Pham).",
                            ],
                            "knowledge_connection": {
                                "previous": "Áp dụng trực tiếp kỹ năng đánh vần (Bài 1.1) và đọc hiểu lớp học (Bài 1.3) vào tình huống nghe – nói.",
                                "next": "Bài 1.5 hoàn tất Unit 1 bằng bài viết thẻ giới thiệu bản thân ngắn.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Trong đoạn nghe, họ (last name) của Linh được đánh vần là gì?",
                                ["P-H-A-M", "P-A-H-M", "T-R-A-N", "P-H-A-N"],
                                "P-H-A-M",
                                "Linh đánh vần rõ: 'P-H-A-M' (Pham).",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "Linh được xếp vào phòng học nào?",
                                ["Room 202", "Room 104", "Room 201", "Room 102"],
                                "Room 202",
                                "Lễ tân nói: 'You are in Class A1, Room 202.'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Cuộc hội thoại diễn ra vào buổi tối.",
                                False,
                                "Sai. Cả hai người đều chào 'Good morning' nên cuộc hội thoại diễn ra vào buổi sáng.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u1-l5-writing-intro-card",
                        "title": "Bài 1.5: Viết & Ôn tập Unit 1 — Viết thẻ giới thiệu bản thân",
                        "skill_focus": "writing",
                        "objective": "Viết đoạn giới thiệu bản thân 4–5 câu đúng chính tả, viết hoa và chia động từ To Be.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Áp dụng quy tắc viết hoa cơ bản trong tiếng Anh (đầu câu, đại từ 'I', tên riêng, tên đất nước).",
                                "Viết hoàn chỉnh thẻ giới thiệu bản thân 4–5 câu kết hợp lời chào và động từ To Be.",
                            ],
                            "introduction": "Để kết thúc Unit 1, bạn sẽ viết một thẻ giới thiệu bản thân (Profile Card) giống như khi tham gia nhóm học tiếng Anh trực tuyến. Đây là bài tổng hợp toàn bộ từ vựng chào hỏi và ngữ pháp To Be bạn đã học.",
                            "writing": {
                                "objective": "Viết 4–5 câu giới thiệu tên, vai trò/nghề nghiệp, quê quán và lời chào làm quen.",
                                "prompt": "Viết một đoạn ngắn (4–5 câu) tự giới thiệu bản thân trong nhóm lớp tiếng Anh A1 mới.",
                                "instructions": "Sử dụng ít nhất 1 lời chào, 3 câu với động từ To Be (am/is/are), và kết thúc bằng lời chúc làm quen lịch sự.",
                                "structure": [
                                    "Câu 1 — Lời chào: Hello / Good morning everyone!",
                                    "Câu 2 — Tên & vai trò: My name is ... / I am a student.",
                                    "Câu 3 — Quê quán: I am from ... (Vietnam / Hanoi / ...).",
                                    "Câu 4 — Cảm xúc/mục tiêu: I am happy to be in Class A1.",
                                    "Câu 5 — Kết đoạn: Nice to meet you all!",
                                ],
                                "key_language": [
                                    "Good morning / Hello",
                                    "My name is... / I am a...",
                                    "I am from...",
                                    "Nice to meet you!",
                                ],
                                "sample_answer": "Hello everyone! My name is Khoa Tran. I am a student from Ho Chi Minh City, Vietnam. I am in Class A1, and I am ready to learn English. Nice to meet you all!",
                                "rubric": [
                                    "Đủ 4–5 câu hoàn chỉnh, có dấu chấm/chấm than cuối câu.",
                                    "Đại từ 'I' và tên riêng/thành phố đều được viết hoa đúng chuẩn.",
                                    "Không bỏ quên động từ To Be (am/is/are) và mạo từ a/an trước nghề nghiệp.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra lỗi viết hoa & dấu câu trước khi nộp",
                                "steps": [
                                    "Rà soát mọi chữ 'I' đứng một mình: luôn viết hoa ('I am', không viết 'i am').",
                                    "Kiểm tra tên thành phố và quốc gia viết hoa chữ đầu (Hanoi, Vietnam, English).",
                                ],
                                "worked_example": "✗ hello. i am nam from vietnam. -> ✓ Hello! I am Nam from Vietnam.",
                            },
                            "independent_practice": {
                                "title": "Tự viết Profile Card của bạn",
                                "task": "Nhập đoạn giới thiệu 4–5 câu của riêng bạn vào ô Luyện viết bên dưới, sau đó đối chiếu với 3 tiêu chí rubric.",
                                "self_check": [
                                    "Mỗi câu có đủ Chủ ngữ + Động từ To Be chưa?",
                                    "Đã dùng đúng dấu câu và viết hoa chưa?",
                                ],
                            },
                            "summary": [
                                "Đại từ nhân xưng 'I' luôn luôn viết hoa ở mọi vị trí trong câu tiếng Anh.",
                                "Đoạn giới thiệu A1 tốt chỉ cần ngắn, rõ, đúng To Be và lịch sự.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp toàn bộ kiến thức Unit 1 (Bài 1.1–1.4).",
                                "next": "Unit 2 sẽ mở rộng thông tin cá nhân với Quốc tịch, Nghề nghiệp và câu hỏi Wh-questions.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Câu nào tự giới thiệu đầy đủ và chia động từ To Be ĐÚNG hoàn toàn?",
                                [
                                    "Hello! I am Linh, and I am from Vietnam.",
                                    "Hello! I is Linh, and I am from Vietnam.",
                                    "Hello! I Linh, and I from Vietnam.",
                                    "Hello! My name are Linh from Vietnam.",
                                ],
                                "Hello! I am Linh, and I am from Vietnam.",
                                "Chủ ngữ 'I' luôn đi với 'am' (không được bỏ động từ To Be và không dùng 'I is' hay 'My name are').",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp thành câu giới thiệu tự nhiên:",
                                ["I", "am", "happy", "to", "meet", "you."],
                                "Cấu trúc chuẩn: S (I) + To Be (am) + Adj (happy) + to V (to meet you).",
                            ),
                            _fill(
                                "Điền động từ To Be phù hợp: 'My name ____ Tuan, and I ____ a student.' (viết 2 từ cách nhau 1 dấu cách)",
                                ["is am"],
                                "'My name' là số ít đi với 'is'; 'I' đi với 'am'.",
                                "2 động từ To Be (am/is/are), cách nhau 1 dấu cách",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "Chọn cặp đối thoại tự nhiên nhất khi gặp người mới lần đầu vào lúc 8 giờ sáng:",
                        [
                            "Good morning! Nice to meet you. — Good morning! Nice to meet you, too.",
                            "Good night! Nice to meet you today. — Thank you, see you tomorrow evening.",
                            "Good afternoon! I new student in Class A1. — Yes, I'm very happy.",
                            "Hello! How spell your family name today? — Yes, I am from Vietnam.",
                        ],
                        "Good morning! Nice to meet you. — Good morning! Nice to meet you, too.",
                        "8 giờ sáng dùng Good morning; gặp lần đầu dùng Nice to meet you / Nice to meet you, too.",
                        "multiple_choice",
                        15,
                    ),
                    _fill(
                        "Điền dạng phủ định viết tắt của To Be: 'She ____ a teacher. She is a student.'",
                        ["isn't", "is not"],
                        "Chủ ngữ số ít 'She' dùng phủ định 'isn't' (hoặc 'is not').",
                        "dạng phủ định của To Be đi với 'She'",
                        15,
                    ),
                    _order(
                        "Sắp xếp câu hỏi đánh vần tên lịch sự:",
                        ["How", "do", "you", "spell", "your", "name?"],
                        "Cấu trúc cố định: How do you spell your name?",
                        15,
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 2: PERSONAL INFORMATION, COUNTRIES & JOBS
            # -----------------------------------------------------------------
            {
                "title": "Unit 2: Personal Information, Countries & Jobs",
                "description": "Hỏi và trả lời thông tin cá nhân với Wh-questions (What, Where, Who), quốc gia – quốc tịch, nghề nghiệp và tính từ sở hữu.",
                "lessons": [
                    {
                        "slug": "en-a1-u2-l1-countries-jobs-vocab",
                        "title": "Bài 2.1: Quốc gia, Quốc tịch & Nghề nghiệp phổ biến",
                        "skill_focus": "vocabulary",
                        "objective": "Phân biệt tên quốc gia (Country) với quốc tịch (Nationality) và gọi tên các nghề nghiệp thông dụng với a/an.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt cấu trúc 'be from + Country' và 'be + Nationality'.",
                                "Sử dụng đúng mạo từ 'a' và 'an' trước danh từ nghề nghiệp số ít.",
                            ],
                            "introduction": "Một lỗi rất phổ biến của người mới học là nói 'I am from Vietnamese' (sai!). Trong tiếng Anh, sau 'from' luôn là tên đất nước (Vietnam), còn đứng trực tiếp sau To Be là quốc tịch (Vietnamese).",
                            "vocabulary": [
                                {
                                    "word": "Vietnamese",
                                    "reading": "/ˌvjet.nəˈmiːz/",
                                    "pos": "adjective",
                                    "meaning": "thuộc Việt Nam / người Việt Nam",
                                    "example": "I am from Vietnam. I am Vietnamese.",
                                    "example_vi": "Tôi đến từ Việt Nam. Tôi là người Việt Nam.",
                                    "collocations": ["Vietnamese food", "Vietnamese language"],
                                    "context": "Viết hoa chữ cái đầu cho mọi quốc gia, quốc tịch và ngôn ngữ.",
                                    "common_mistake": "Nói 'I am from Vietnamese' thay vì 'I am from Vietnam'.",
                                    "confusable_with": "Vietnam (tên nước) vs. Vietnamese (quốc tịch/ngôn ngữ).",
                                },
                                {
                                    "word": "Japanese",
                                    "reading": "/ˌdʒæp.əˈniːz/",
                                    "pos": "adjective",
                                    "meaning": "thuộc Nhật Bản / người Nhật",
                                    "example": "Kenji is from Japan. He is Japanese.",
                                    "example_vi": "Kenji đến từ Nhật Bản. Anh ấy là người Nhật.",
                                    "collocations": ["Japanese culture", "Japanese tea"],
                                    "context": "Đuôi -ese có trọng âm rơi ngay vào âm tiết '-ese'.",
                                    "common_mistake": "Nhầm 'Japan' (quốc gia) với 'Japanese' (quốc tịch).",
                                },
                                {
                                    "word": "engineer",
                                    "reading": "/ˌen.dʒɪˈnɪr/",
                                    "pos": "noun",
                                    "meaning": "kỹ sư",
                                    "example": "My brother is an engineer.",
                                    "example_vi": "Anh trai tôi là một kỹ sư.",
                                    "collocations": ["a software engineer", "a civil engineer"],
                                    "context": "Bắt đầu bằng nguyên âm /e/ nên dùng mạo từ 'an engineer'.",
                                    "common_mistake": "Viết 'a engineer' thay vì 'an engineer'.",
                                },
                                {
                                    "word": "nurse",
                                    "reading": "/nɝːs/",
                                    "pos": "noun",
                                    "meaning": "y tá, điều dưỡng",
                                    "example": "My aunt is a nurse at a city hospital.",
                                    "example_vi": "Dì tôi là y tá tại một bệnh viện thành phố.",
                                    "collocations": ["hospital nurse", "kind nurse"],
                                    "context": "Dùng cho cả nam và nữ làm nghề điều dưỡng.",
                                    "common_mistake": "Đọc sai nguyên âm dài /ɝː/ thành /u/.",
                                },
                                {
                                    "word": "office worker",
                                    "reading": "/ˈɑː.fɪs ˈwɝː.kɚ/",
                                    "pos": "noun phrase",
                                    "meaning": "nhân viên văn phòng",
                                    "example": "She is an office worker in Hanoi.",
                                    "example_vi": "Cô ấy là nhân viên văn phòng ở Hà Nội.",
                                    "collocations": ["full-time office worker"],
                                    "context": "Cụm từ cực kỳ thông dụng khi giới thiệu nghề nghiệp ở Việt Nam.",
                                    "common_mistake": "Quên mạo từ 'an' vì 'office' bắt đầu bằng âm nguyên âm /ɑː/.",
                                },
                            ],
                            "guided_practice": {
                                "title": "Quy tắc chọn 'a' hay 'an' theo âm phát âm",
                                "steps": [
                                    "Dùng 'an' trước từ bắt đầu bằng âm nguyên âm (a, e, i, o, u): an engineer, an office worker, an actor.",
                                    "Dùng 'a' trước từ bắt đầu bằng âm phụ âm: a doctor, a nurse, a teacher, a university student (âm /j/).",
                                ],
                                "worked_example": "Japan -> He is from Japan. He is Japanese. | engineer -> He is an engineer.",
                            },
                            "independent_practice": {
                                "title": "Ghép 3 cặp Quốc gia – Quốc tịch – Nghề nghiệp",
                                "task": "Tự đặt 3 cặp câu theo mẫu: '[Name] is from [Country]. He/She is [Nationality] and is a/an [Job].'",
                                "self_check": [
                                    "Đã dùng tên quốc gia sau 'from' và quốc tịch đứng trực tiếp sau To Be chưa?",
                                    "Đã chọn đúng a/an theo âm đầu tiên của nghề nghiệp chưa?",
                                ],
                            },
                            "summary": [
                                "be from + Country (Vietnam, Japan, France) ≠ be + Nationality (Vietnamese, Japanese, French).",
                                "Nghề nghiệp số ít luôn cần a/an: a nurse, a doctor, an engineer, an office worker.",
                            ],
                            "knowledge_connection": {
                                "previous": "Mở rộng câu giới thiệu To Be ở Unit 1 sang thông tin quê quán và nghề nghiệp.",
                                "next": "Bài 2.2 dạy cách đặt câu hỏi Wh-questions và dùng tính từ sở hữu (my, your, his, her).",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu ĐÚNG về quốc gia và quốc tịch:",
                                [
                                    "She is from Japan. She is Japanese.",
                                    "She is from Japanese. She is Japan.",
                                    "She from Japan. She Japanese.",
                                    "She is Japan. She is from Japanese.",
                                ],
                                "She is from Japan. She is Japanese.",
                                "Sau 'from' là tên quốc gia (Japan); đứng ngay sau 'is' là tính từ quốc tịch (Japanese).",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "Điền mạo từ 'a' hoặc 'an': 'My sister is ____ engineer.'",
                                ["an"],
                                "'engineer' bắt đầu bằng nguyên âm /e/ nên phải dùng 'an'.",
                                "a hoặc an",
                            ),
                            _match(
                                "Nối mỗi quốc gia với quốc tịch tương ứng:",
                                {
                                    "Vietnam": "Vietnamese",
                                    "Japan": "Japanese",
                                    "Korea": "Korean",
                                    "France": "French",
                                },
                                "Mỗi quốc gia có dạng tính từ quốc tịch riêng và luôn viết hoa chữ cái đầu.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u2-l2-wh-questions-possessives",
                        "title": "Bài 2.2: Câu hỏi Wh-questions & Tính từ sở hữu (my, your, his, her)",
                        "skill_focus": "grammar",
                        "objective": "Đặt câu hỏi thông tin với What/Where/Who + To Be và sử dụng chính xác tính từ sở hữu.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Đặt đúng trật tự câu hỏi Wh-word + am/is/are + Subject.",
                                "Phân biệt đại từ nhân xưng (I, he, she, they) với tính từ sở hữu (my, his, her, their).",
                            ],
                            "introduction": "Để trò chuyện hai chiều thay vì chỉ trả lời Có/Không, bạn cần câu hỏi Wh-questions (What, Where, Who) và tính từ sở hữu để hỏi tên, nghề nghiệp, quê quán của người khác.",
                            "grammar": [
                                {
                                    "title": "Câu hỏi Wh-questions với To Be & Tính từ sở hữu",
                                    "explanation": "Từ để hỏi (What, Where, Who, How old) luôn đứng đầu câu, theo sau ngay lập tức là động từ To Be (am/is/are), rồi mới tới chủ ngữ.",
                                    "formula": "Wh-word + am/is/are + S (+ ...)?  |  Possessive Adjective + Noun (my/your/his/her/our/their + N)",
                                    "usage": "What (cái gì/nghề gì), Where (ở đâu/từ đâu), Who (ai), How old (bao nhiêu tuổi).",
                                    "conditions": "Tính từ sở hữu LUÔN đứng trước danh từ (my job, her email, his phone number).",
                                    "affirmative": ["My job is interesting.", "His email is nam@example.com.", "Their hometown is Hue."],
                                    "negative": ["Her phone number isn't here.", "Our address isn't far."],
                                    "question": ["Where are you from?", "What is his job?", "Who is your teacher?", "How old is she?"],
                                    "examples": [
                                        "What's your email address? — It's linh@mail.com.",
                                        "Where is her office? — It's in District 1.",
                                    ],
                                    "common_mistakes": [
                                        "✗ Where you are from? -> ✓ Where are you from? (Quên đảo To Be lên trước chủ ngữ)",
                                        "✗ She name is Mai. -> ✓ Her name is Mai. (Dùng đại từ chủ ngữ thay vì tính từ sở hữu)",
                                        "✗ What is your job? — I'm doctor. -> ✓ I'm a doctor.",
                                    ],
                                    "comparison": "He (anh ấy — chủ ngữ: He is a doctor) vs. His (của anh ấy — trước danh từ: His job is a doctor / His name is Nam).",
                                }
                            ],
                            "guided_practice": {
                                "title": "Biến câu trả lời thành câu hỏi Wh-question",
                                "steps": [
                                    "Xác định thông tin bị ẩn (tên -> What, nơi chốn -> Where, người -> Who).",
                                    "Đặt Wh-word ở đầu, đảo is/are lên trước chủ ngữ.",
                                ],
                                "worked_example": "Trả lời: 'Her name is Anna.' -> Câu hỏi: 'What is her name?'",
                            },
                            "independent_practice": {
                                "title": "Tạo phiếu phỏng vấn 4 câu hỏi",
                                "task": "Viết 4 câu hỏi tiếng Anh để phỏng vấn một người bạn mới về: tên, quê quán, nghề nghiệp và địa chỉ email.",
                                "self_check": [
                                    "Cả 4 câu hỏi đều có is/are đứng ngay sau What/Where chưa?",
                                    "Đã dùng 'your' trước danh từ (your name, your email) chưa?",
                                ],
                            },
                            "summary": [
                                "Trật tự bắt buộc: Wh-word + is/are + Subject (Where are you from? / What is her job?).",
                                "Tính từ sở hữu luôn đi kèm danh từ: my, your, his, her, its, our, their.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp từ vựng quốc gia & nghề nghiệp (Bài 2.1) vào câu hỏi thông tin thực tế.",
                                "next": "Bài 2.3 đọc hồ sơ thành viên quốc tế chứa đầy đủ thông tin cá nhân.",
                            },
                        },
                        "exercises": [
                            _order(
                                "Sắp xếp các từ thành câu hỏi quê quán đúng chuẩn:",
                                ["Where", "are", "you", "from?"],
                                "Câu hỏi Wh-question với To Be luôn đặt 'are' trước chủ ngữ 'you'.",
                            ),
                            _mcq(
                                "Chọn tính từ sở hữu đúng: 'This is my friend Mai. ____ job is very interesting.'",
                                ["Her", "She", "His", "Their"],
                                "Her",
                                "'Mai' là nữ và đứng trước danh từ 'job' nên phải dùng tính từ sở hữu 'Her'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "Điền 1 từ để hỏi phù hợp: '____ is your English teacher? — Mr. David.'",
                                ["Who"],
                                "Hỏi về người ta dùng từ để hỏi 'Who'.",
                                "Từ để hỏi chỉ người (3 chữ cái)",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u2-l3-reading-member-profiles",
                        "title": "Bài 2.3: Đọc hiểu — Hồ sơ 3 thành viên câu lạc bộ tiếng Anh",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu bảng hồ sơ cá nhân của nhiều người và so sánh quốc tịch, tuổi, nghề nghiệp.",
                        "estimated_minutes": 15,
                        "content": {
                            "learning_objectives": [
                                "Đọc hiểu thông tin cá nhân của 3 nhân vật khác nhau mà không nhầm lẫn chi tiết.",
                                "Nhận diện tính từ sở hữu (his/her) và cấu trúc quốc gia/quốc tịch trong đoạn văn.",
                            ],
                            "introduction": "Trong môi trường quốc tế, bạn thường đọc phần giới thiệu ngắn (bio) của đồng nghiệp hoặc bạn học mới. Hãy đọc kỹ hồ sơ 3 thành viên dưới đây để phân biệt từng người.",
                            "reading": {
                                "objective": "Xác định chính xác quốc tịch, nghề nghiệp và thành phố của từng thành viên.",
                                "context": "Trang giới thiệu thành viên câu lạc bộ giao tiếp Bearlingo.",
                                "passage": "Meet three members of our English club! First, Anna is from Germany. She is German, and she is twenty-four years old. Her job is graphic design — she is a designer in Berlin. Second, Minho is Korean. He is from Busan, and he is an engineer. Finally, Bao is Vietnamese. He is from Can Tho, and he is a university student. His dream is to travel around Asia.",
                                "vocabulary_highlights": [
                                    "member (/ˈmem.bɚ/) — thành viên",
                                    "designer (/dɪˈzaɪ.nɚ/) — nhà thiết kế",
                                    "dream (/driːm/) — ước mơ",
                                    "travel (/ˈtræv.əl/) — đi du lịch",
                                ],
                                "translation_hint": "Anna (24 tuổi, người Đức, nhà thiết kế ở Berlin); Minho (người Hàn Quốc từ Busan, kỹ sư); Bảo (người Việt Nam từ Cần Thơ, sinh viên đại học, ước mơ du lịch châu Á).",
                            },
                            "guided_practice": {
                                "title": "Lập bảng tóm tắt nhanh khi đọc nhiều nhân vật",
                                "steps": [
                                    "Gạch tên 3 nhân vật: Anna | Minho | Bao.",
                                    "Gắn 2 từ khóa dưới mỗi tên: Quốc tịch + Nghề nghiệp.",
                                ],
                                "worked_example": "Minho -> Korean + engineer (Busan).",
                            },
                            "independent_practice": {
                                "title": "Tự đặt 2 câu hỏi kiểm tra bạn học",
                                "task": "Dựa trên đoạn văn, tự viết 2 câu hỏi Wh-questions (ví dụ về Anna hoặc Bao) và tự trả lời bằng câu đầy đủ.",
                                "self_check": [
                                    "Câu trả lời có phân biệt đúng tên nước và quốc tịch không?",
                                ],
                            },
                            "summary": [
                                "Khi đọc hồ sơ nhiều người, lập ghi chú theo từng tên giúp tránh nhầm thông tin.",
                                "Từ nối thứ tự 'First, Second, Finally' giúp theo dõi mạch đoạn văn rất rõ.",
                            ],
                            "knowledge_connection": {
                                "previous": "Củng cố từ vựng quốc gia/nghề nghiệp (Bài 2.1) và tính từ sở hữu (Bài 2.2).",
                                "next": "Bài 2.4 thực hành nghe – nói điền biểu mẫu đăng ký thành viên.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Nghề nghiệp của Minho là gì?",
                                ["An engineer", "A designer", "A university student", "A teacher"],
                                "An engineer",
                                "Bài đọc ghi rõ: 'Minho is Korean. He is from Busan, and he is an engineer.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Anna đến từ Berlin và là người Đức.",
                                True,
                                "Đúng. 'Anna is from Germany. She is German... she is a designer in Berlin.'",
                            ),
                            _mcq(
                                "Ai là sinh viên đại học đến từ Cần Thơ?",
                                ["Bao", "Anna", "Minho", "Mr. David"],
                                "Bao",
                                "Câu trong bài: 'Bao is Vietnamese. He is from Can Tho, and he is a university student.'",
                                "reading_comprehension",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u2-l4-listening-speaking-registration",
                        "title": "Bài 2.4: Nghe & Nói — Hỏi đáp thông tin đăng ký câu lạc bộ",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu hội thoại đăng ký thông tin cá nhân (quê quán, nghề nghiệp, email) và hỏi đáp trực tiếp.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Nghe hiểu cách đọc địa chỉ email tiếng Anh ('at' = @, 'dot' = .).",
                                "Hỏi và cung cấp thông tin cá nhân tự nhiên trong tình huống đăng ký.",
                            ],
                            "introduction": "Khi đọc địa chỉ email bằng tiếng Anh, ký hiệu '@' đọc là 'at' và dấu '.' đọc là 'dot'. Hãy luyện nghe đoạn hội thoại đăng ký thành viên câu lạc bộ sau đây.",
                            "listening": {
                                "objective": "Bắt chính xác quê quán, nghề nghiệp và địa chỉ email trong hội thoại.",
                                "audio_status": "tts_only",
                                "audio_note": AUDIO_NOTE,
                                "audio_text": "Hi! Let's complete your club card. Where are you from? I am from Da Nang, Vietnam. Great! What is your job? I am a nurse at a local clinic. And what is your email address? It is mai.le at bearlingo dot com. Thank you, Mai. Welcome to the club!",
                                "script": [
                                    "Host: Hi! Let's complete your club card. Where are you from?",
                                    "Mai: I am from Da Nang, Vietnam.",
                                    "Host: Great! What is your job?",
                                    "Mai: I am a nurse at a local clinic.",
                                    "Host: And what is your email address?",
                                    "Mai: It is mai.le at bearlingo dot com.",
                                    "Host: Thank you, Mai. Welcome to the club!",
                                ],
                                "key_phrases": [
                                    "email address — địa chỉ email",
                                    "at (@) / dot (.) — cách đọc ký hiệu trong email",
                                    "local clinic — phòng khám địa phương",
                                ],
                                "speaker_notes": "Chú ý cách đọc 'mai.le at bearlingo dot com' -> mai.le@bearlingo.com.",
                            },
                            "speaking": {
                                "topic": "Đăng ký thẻ thành viên câu lạc bộ",
                                "situation": "Nhân viên câu lạc bộ hỏi quê quán, nghề nghiệp và email của bạn để lập thẻ.",
                                "objective": "Trả lời trôi chảy 3 câu hỏi thông tin cá nhân và đọc đúng địa chỉ email.",
                                "useful_expressions": [
                                    "I am from [City], Vietnam.",
                                    "I am a/an [job].",
                                    "My email address is [name] at [domain] dot com.",
                                ],
                                "sample_dialogue": [
                                    "A: Where are you from?",
                                    "B: I'm from Hai Phong, Vietnam.",
                                    "A: What is your job?",
                                    "B: I'm an office worker.",
                                    "A: What is your email address?",
                                    "B: It's nam.tran at mail dot com.",
                                ],
                                "guided_task": "Đọc thành tiếng địa chỉ email của bạn (hoặc email giả định) dùng đúng 'at' và 'dot'.",
                                "independent_task": "Đóng vai trả lời trọn vẹn 3 câu hỏi: Where are you from? / What is your job? / What is your email address?",
                                "prompts": [
                                    "Answer where you are from.",
                                    "Say your job using a/an.",
                                    "Read an email address aloud using 'at' and 'dot'.",
                                ],
                                "evaluation_criteria": [
                                    "Đọc đúng 'at' cho @ và 'dot' cho dấu chấm.",
                                    "Chia đúng To Be và mạo từ a/an trước nghề nghiệp.",
                                ],
                                "tips": "Đọc chậm từng phần trước và sau chữ 'at' để đối phương gõ lại không bị nhầm.",
                            },
                            "guided_practice": {
                                "title": "Chuyển đổi email viết -> email đọc",
                                "steps": [
                                    "Ký hiệu '@' luôn đọc là 'at'.",
                                    "Dấu chấm '.' luôn đọc là 'dot'.",
                                    "Dấu gạch dưới '_' đọc là 'underscore'.",
                                ],
                                "worked_example": "lan.nguyen@mail.com -> 'lan dot nguyen at mail dot com'.",
                            },
                            "independent_practice": {
                                "title": "Tự đọc 2 địa chỉ email",
                                "task": "Đọc thành tiếng 2 email sau: (1) minh@school.vn (2) hoa.pham@work.com.",
                                "self_check": ["Bạn đã đọc 'dot' thay vì 'point' chưa?"],
                            },
                            "summary": [
                                "Trong địa chỉ email tiếng Anh: '@' = at, '.' = dot.",
                                "Bộ 3 câu hỏi thông tin cốt lõi: Where are you from? / What is your job? / What is your email address?",
                            ],
                            "knowledge_connection": {
                                "previous": "Biến thông tin hồ sơ từ bài đọc 2.3 thành hội thoại hỏi đáp trực tiếp.",
                                "next": "Bài 2.5 hướng dẫn viết hoàn chỉnh biểu mẫu & đoạn giới thiệu cá nhân Unit 2.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Trong đoạn nghe, địa chỉ email chính xác của Mai là gì?",
                                ["mai.le@bearlingo.com", "maile@bearlingo.vn", "mai.at@bearlingo.com", "mai.le@clinic.com"],
                                "mai.le@bearlingo.com",
                                "'mai.le at bearlingo dot com' tương ứng với mai.le@bearlingo.com.",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "Mai làm nghề gì và ở đâu?",
                                ["Y tá tại một phòng khám địa phương", "Giáo viên tiểu học ở trung tâm Đà Nẵng", "Kỹ sư xây dựng tại một công ty Hà Nội", "Sinh viên đại học năm cuối ở Huế"],
                                "Y tá tại một phòng khám địa phương",
                                "Mai nói: 'I am a nurse at a local clinic.'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Trong địa chỉ email tiếng Anh, ký hiệu '@' được đọc là 'at'.",
                                True,
                                "Đúng. '@' đọc là 'at' và dấu '.' đọc là 'dot'.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u2-l5-writing-personal-profile",
                        "title": "Bài 2.5: Viết & Ôn tập Unit 2 — Viết hồ sơ cá nhân đầy đủ",
                        "skill_focus": "writing",
                        "objective": "Viết đoạn hồ sơ cá nhân 5–6 câu nêu tên, quốc tịch, thành phố, nghề nghiệp và giới thiệu 1 người bạn dùng his/her.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Kết hợp giới thiệu bản thân (I/my) và giới thiệu một người thứ ba (he/his hoặc she/her).",
                                "Áp dụng chính xác quốc gia, quốc tịch, nghề nghiệp và quy tắc a/an.",
                            ],
                            "introduction": "Ở bài viết cuối Unit 2, bạn sẽ nâng cấp đoạn giới thiệu của mình lên 5–6 câu bằng cách giới thiệu thêm một người bạn hoặc đồng nghiệp bằng đại từ ngôi thứ 3 (he/she) và tính từ sở hữu (his/her).",
                            "writing": {
                                "objective": "Viết đoạn văn ngắn 5–6 câu giới thiệu bản thân và một người bạn.",
                                "prompt": "Viết hồ sơ cá nhân (5–6 câu) gồm: tên, quê quán/quốc tịch, nghề nghiệp của bạn, và 2 câu giới thiệu tên + nghề nghiệp của một người bạn.",
                                "instructions": "Sử dụng ít nhất 1 cặp Country/Nationality và 1 tính từ sở hữu ngôi thứ 3 (his hoặc her).",
                                "structure": [
                                    "Phần 1 (Bản thân — 3 câu): Tên, quốc gia/quốc tịch, nghề nghiệp.",
                                    "Phần 2 (Bạn bè — 2–3 câu): Giới thiệu bạn (This is my friend...), tên/quê quán (His/Her name is...) và nghề nghiệp.",
                                ],
                                "key_language": [
                                    "I am from Vietnam. I am Vietnamese.",
                                    "I am a/an ...",
                                    "This is my friend ... His/Her job is ...",
                                ],
                                "sample_answer": "Hello! My name is Duc. I am from Vietnam, so I am Vietnamese. I live in Hanoi, and I am an office worker. This is my friend Kenji. He is from Japan, and he is an engineer. His work is very interesting!",
                                "rubric": [
                                    "Đủ 5–6 câu rõ ràng, không thiếu động từ To Be.",
                                    "Phân biệt đúng Country vs. Nationality và dùng đúng a/an.",
                                    "Dùng đúng his/her khi nói về người bạn.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Chuyển đổi từ ngôi 1 sang ngôi 3",
                                "steps": [
                                    "Ngôi 1: I am from Vietnam. My job is... -> Ngôi 3 (nam): He is from Vietnam. His job is...",
                                    "Ngôi 3 (nữ): She is from France. Her job is...",
                                ],
                                "worked_example": "I am a nurse. -> She is a nurse. Her clinic is in Hue.",
                            },
                            "independent_practice": {
                                "title": "Viết & tự rà lỗi",
                                "task": "Viết đoạn hồ sơ 5–6 câu vào khung Luyện viết và tự kiểm tra từng chữ a/an và his/her.",
                                "self_check": [
                                    "Có dùng sai 'He name' hay 'She job' không?",
                                    "Tên quốc gia & quốc tịch đã viết hoa chưa?",
                                ],
                            },
                            "summary": [
                                "Giới thiệu người thứ 3 giúp đoạn văn A1 phong phú và tự nhiên hơn nhiều.",
                                "Luôn kiểm tra 3 điểm: To Be (am/is/are), mạo từ (a/an) và tính từ sở hữu (my/his/her).",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp toàn bộ kiến thức Unit 2 (Quốc gia, Quốc tịch, Nghề nghiệp, Wh-questions, Tính từ sở hữu).",
                                "next": "Module 2 (Unit 3) sẽ hướng dẫn Số đếm, Tuổi tác, Giờ giấc và Ngày tháng.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu đúng hoàn toàn về ngôi thứ 3:",
                                [
                                    "This is Linh. She is Vietnamese, and her job is a teacher.",
                                    "This is Linh. She Vietnamese, and she job is teacher.",
                                    "This is Linh. Her is Vietnamese, and she job is a teacher.",
                                    "This is Linh. She is Vietnam, and her job is an teacher.",
                                ],
                                "This is Linh. She is Vietnamese, and her job is a teacher.",
                                "Chủ ngữ dùng 'She is Vietnamese', trước danh từ 'job' dùng tính từ sở hữu 'her', và 'teacher' dùng mạo từ 'a'.",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp thành câu giới thiệu bạn đúng trật tự:",
                                ["His", "name", "is", "Minh", "and", "he", "is", "an", "engineer."],
                                "'His name is Minh' dùng tính từ sở hữu 'His'; 'he is an engineer' dùng 'an' trước nguyên âm /e/.",
                            ),
                            _fill(
                                "Điền 1 tính từ sở hữu phù hợp: 'Anna is from Germany. ____ city is Berlin.'",
                                ["Her"],
                                "Anna là nữ -> tính từ sở hữu trước 'city' là 'Her'.",
                                "Tính từ sở hữu của She",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "Chọn câu hỏi đúng để hỏi nghề nghiệp của một người đàn ông:",
                        ["What is his job?", "What his job is?", "Where is he job?", "Who is his job?"],
                        "What is his job?",
                        "Hỏi nghề nghiệp dùng 'What is + tính từ sở hữu + job?'.",
                        "multiple_choice",
                        15,
                    ),
                    _fill(
                        "Điền quốc tịch đúng: 'Kenji is from Japan. He is ____.'",
                        ["Japanese"],
                        "Quốc tịch của Japan là Japanese (viết hoa chữ J).",
                        "Viết hoa chữ cái đầu",
                        15,
                    ),
                    _mcq(
                        "Cách đọc địa chỉ email 'an.vu@bearlingo.com' nào đúng?",
                        [
                            "an dot vu at bearlingo dot com",
                            "an point vu and bearlingo point com",
                            "an at vu dot bearlingo at com",
                            "an slash vu at bearlingo dot com",
                        ],
                        "an dot vu at bearlingo dot com",
                        "Dấu '.' đọc là 'dot' và ký hiệu '@' đọc là 'at'.",
                        "multiple_choice",
                        15,
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "Chọn câu trả lời phù hợp nhất cho câu hỏi: 'Where are you from?'",
                ["I am from Vietnam.", "I am from Vietnamese.", "Yes, I am.", "My name is Nam."],
                "I am from Vietnam.",
                "Câu hỏi 'Where... from?' yêu cầu tên quốc gia hoặc thành phố sau 'from'.",
                "multiple_choice",
                15,
            ),
            _mcq(
                "Câu nào dưới đây KHÔNG có lỗi ngữ pháp?",
                [
                    "She isn't a doctor. She is an engineer.",
                    "She not a doctor. She is a engineer.",
                    "She aren't a doctor. She is an engineer.",
                    "She isn't doctor. She is engineer.",
                ],
                "She isn't a doctor. She is an engineer.",
                "She đi với isn't/is; 'a doctor' và 'an engineer' đều có mạo từ đúng.",
                "grammar_practice",
                15,
            ),
            _fill(
                "Điền 1 từ còn thiếu: 'Good ____, Mr. Nam!' (lúc 2 giờ chiều)",
                ["afternoon"],
                "2 giờ chiều (14:00) dùng lời chào 'Good afternoon'.",
                "Buổi chiều",
                15,
            ),
            _order(
                "Sắp xếp thành câu giới thiệu hoàn chỉnh:",
                ["Nice", "to", "meet", "you,", "too."],
                "Câu đáp lại lịch sự khi lần đầu gặp gỡ: 'Nice to meet you, too.'",
                15,
            ),
        ],
    },
    # =========================================================================
    # MODULE 2: NUMBERS, TIME, DATES & FAMILY LIFE (UNITS 3–4)
    # =========================================================================
    {
        "title": "Chương 2: Số đếm, Thời gian & Gia đình",
        "description": "Làm chủ số đếm, cách nói giờ, ngày trong tuần, tháng trong năm, tuổi tác, từ vựng gia đình và sở hữu cách ('s).",
        "objectives": [
            "Nghe và nói chính xác số đếm 0–100, số điện thoại, giờ giấc và ngày tháng.",
            "Sử dụng giới từ thời gian căn bản (at / on / in) không bị nhầm lẫn.",
            "Giới thiệu thành viên gia đình bằng have/has got (hoặc have/has) và sở hữu cách ('s).",
        ],
        "units": [
            # -----------------------------------------------------------------
            # UNIT 3: NUMBERS, TIME & DATES
            # -----------------------------------------------------------------
            {
                "title": "Unit 3: Numbers, Time & Dates",
                "description": "Số đếm 0–100, phân biệt -teen/-ty, cách xem giờ, thứ ngày tháng và giới từ thời gian at/on/in.",
                "lessons": [
                    {
                        "slug": "en-a1-u3-l1-numbers-time-vocab",
                        "title": "Bài 3.1: Số đếm 0–100, Số điện thoại & Cách nói giờ",
                        "skill_focus": "vocabulary",
                        "objective": "Phân biệt chính xác cặp số -teen và -ty (13/30, 15/50), đọc số điện thoại và nói giờ cơ bản.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt rõ trọng âm của nhóm -teen (thirteen /ˌθɝːˈtiːn/) và -ty (thirty /ˈθɝː.ti/).",
                                "Nói giờ chẵn (o'clock), giờ rưỡi (half past / thirty) và giờ kém/hơn cơ bản.",
                                "Đọc số điện thoại từng chữ số (0 đọc là 'oh' hoặc 'zero').",
                            ],
                            "introduction": "Nhầm 15 (fifteen) với 50 (fifty) có thể khiến bạn trễ xe buýt hoặc trả sai tiền! Bài học này tập trung xử lý dứt điểm cặp số dễ nhầm và cách nói giờ hằng ngày.",
                            "vocabulary": [
                                {
                                    "word": "fifteen / fifty",
                                    "reading": "/ˌfɪfˈtiːn/ vs. /ˈfɪf.ti/",
                                    "pos": "number",
                                    "meaning": "mười lăm (15) / năm mươi (50)",
                                    "example": "The bus arrives in fifteen minutes, at seven fifty.",
                                    "example_vi": "Xe buýt sẽ đến trong 15 phút nữa, lúc 7 giờ 50.",
                                    "collocations": ["fifteen minutes", "fifty thousand dong"],
                                    "context": "Cặp số dễ nghe nhầm nhất khi nói tuổi, giờ và giá tiền.",
                                    "common_mistake": "Đọc sai trọng âm khiến người nghe không phân biệt được 15 và 50.",
                                    "confusable_with": "thirteen (13) vs. thirty (30); fourteen (14) vs. forty (40 — không có chữ u).",
                                },
                                {
                                    "word": "o'clock",
                                    "reading": "/əˈklɑːk/",
                                    "pos": "adverb",
                                    "meaning": "giờ đúng",
                                    "example": "Our English class starts at eight o'clock.",
                                    "example_vi": "Lớp tiếng Anh của chúng ta bắt đầu lúc 8 giờ đúng.",
                                    "collocations": ["at seven o'clock", "at nine o'clock sharp"],
                                    "context": "Chỉ dùng cho giờ chẵn (:00), không dùng kèm số phút.",
                                    "common_mistake": "Nói 'eight thirty o'clock' (sai! Phải bỏ o'clock khi có phút).",
                                },
                                {
                                    "word": "half past",
                                    "reading": "/hæf pæst/",
                                    "pos": "phrase",
                                    "meaning": "giờ rưỡi (30 phút qua giờ...)",
                                    "example": "It is half past six (6:30).",
                                    "example_vi": "Bây giờ là sáu giờ rưỡi.",
                                    "collocations": ["half past seven", "half past ten"],
                                    "context": "Cách nói tự nhiên tương đương 'six thirty' trong giao tiếp hằng ngày.",
                                    "common_mistake": "Đọc âm /l/ trong 'half' (chữ 'l' là âm câm: /hæf/).",
                                },
                                {
                                    "word": "quarter past / quarter to",
                                    "reading": "/ˈkwɔːr.tɚ pæst/ — /ˈkwɔːr.tɚ tuː/",
                                    "pos": "phrase",
                                    "meaning": "hơn 15 phút / kém 15 phút",
                                    "example": "It's a quarter to nine (8:45).",
                                    "example_vi": "Bây giờ là chín giờ kém mười lăm (8:45).",
                                    "collocations": ["a quarter past eight (8:15)", "a quarter to ten (9:45)"],
                                    "context": "'quarter' là một phần tư (15 phút của 1 giờ).",
                                    "common_mistake": "Nhầm 'quarter to nine' thành 9:15 (đúng phải là 8:45).",
                                },
                                {
                                    "word": "weekday / weekend",
                                    "reading": "/ˈwiːk.deɪ/ — /ˌwiːkˈend/",
                                    "pos": "noun",
                                    "meaning": "ngày trong tuần (T2–T6) / cuối tuần (T7–CN)",
                                    "example": "I study on weekdays and relax on the weekend.",
                                    "example_vi": "Tôi học vào các ngày trong tuần và thư giãn vào cuối tuần.",
                                    "collocations": ["on weekdays", "at/on the weekend"],
                                    "context": "Dùng xuyên suốt khi nói lịch học và thời gian biểu.",
                                    "common_mistake": "Nhầm 'weekday' với 'day of the week' (cả 7 ngày).",
                                },
                            ],
                            "guided_practice": {
                                "title": "Đọc giờ theo 2 cách chuẩn A1",
                                "steps": [
                                    "Cách số học (đơn giản nhất): giờ + phút -> 7:15 = seven fifteen, 8:45 = eight forty-five.",
                                    "Cách đồng hồ truyền thống: phút + past/to + giờ -> 7:15 = a quarter past seven, 8:45 = a quarter to nine.",
                                ],
                                "worked_example": "9:30 -> 'nine thirty' HOẶC 'half past nine'.",
                            },
                            "independent_practice": {
                                "title": "Nói 3 mốc giờ trong ngày của bạn",
                                "task": "Nói thành tiếng giờ thức dậy, giờ ăn trưa và giờ đi ngủ của bạn bằng cả cách số học và cách half past/o'clock.",
                                "self_check": [
                                    "Có bỏ 'o'clock' khi giờ có số phút không?",
                                    "Viết số 40 là 'forty' (không có chữ u) đúng chưa?",
                                ],
                            },
                            "summary": [
                                "Nhóm -teen nhấn âm cuối (fifteen); nhóm -ty nhấn âm đầu (fifty). Số 40 viết là 'forty'.",
                                "o'clock chỉ dùng cho giờ chẵn (:00); half past = :30; quarter past = :15; quarter to = kém 15.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp với tuổi tác và thông tin cá nhân ở Unit 2.",
                                "next": "Bài 3.2 dạy quy tắc giới từ thời gian at / on / in và cách viết ngày tháng.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Đồng hồ chỉ 8:45. Cách nói nào sau đây ĐÚNG?",
                                ["It's a quarter to nine.", "It's a quarter past nine.", "It's half past eight.", "It's eight forty-five o'clock."],
                                "It's a quarter to nine.",
                                "8:45 là 9 giờ kém 15 phút -> 'a quarter to nine'. Không dùng 'o'clock' khi có phút.",
                                "vocabulary_practice",
                            ),
                            _fill(
                                "Viết bằng chữ tiếng Anh số 40 (chú ý chính tả đặc biệt):",
                                ["forty"],
                                "Số 4 là four, 14 là fourteen, nhưng 40 là 'forty' (không có chữ u).",
                                "5 chữ cái, không có chữ u",
                            ),
                            _match(
                                "Nối mốc giờ với cách đọc tương ứng:",
                                {
                                    "7:00": "seven o'clock",
                                    "7:15": "a quarter past seven",
                                    "7:30": "half past seven",
                                    "7:45": "a quarter to eight",
                                },
                                "Ghi nhớ: past = giờ hơn, to = giờ kém, half = 30 phút, quarter = 15 phút.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u3-l2-prepositions-time-dates",
                        "title": "Bài 3.2: Giới từ thời gian (at / on / in) & Cách nói ngày tháng",
                        "skill_focus": "grammar",
                        "objective": "Chọn chính xác giới từ at, on, in trước giờ, thứ/ngày và tháng/buổi trong ngày.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Áp dụng kim tự tháp thời gian: AT (giờ cụ thể) → ON (thứ & ngày cụ thể) → IN (tháng, năm, mùa, buổi).",
                                "Đọc và viết ngày sinh nhật dùng số thứ tự (first, second, third, fourth...).",
                            ],
                            "introduction": "Trong tiếng Việt ta chỉ dùng một chữ 'vào' ('vào 7 giờ', 'vào thứ Hai', 'vào tháng Năm'), nhưng tiếng Anh chia rất chặt thành 3 giới từ: AT, ON và IN.",
                            "grammar": [
                                {
                                    "title": "Giới từ chỉ thời gian: AT / ON / IN",
                                    "explanation": "Hãy nhớ quy tắc từ nhỏ đến lớn: AT cho điểm giờ nhỏ nhất, ON cho 1 ngày/thứ cụ thể, IN cho khoảng thời gian dài (tháng, mùa, năm, buổi trong ngày).",
                                    "formula": "at + giờ / night  |  on + thứ / ngày-tháng  |  in + buổi / tháng / mùa / năm",
                                    "usage": "at 7:30, at noon, at night | on Monday, on May 15th | in the morning, in July, in 2026.",
                                    "conditions": "Chú ý ngoại lệ quan trọng: dùng 'at night' (không dùng in night) và 'on Monday morning' (có thứ đi kèm nên dùng on).",
                                    "affirmative": ["My class starts at 8:00 a.m.", "Our exam is on Friday.", "My birthday is in October."],
                                    "negative": ["The library isn't open on Sunday.", "We don't have class in the evening."],
                                    "question": ["What time is the meeting?", "When is your birthday? — It's on April 3rd."],
                                    "examples": [
                                        "The shop opens at nine o'clock on weekdays.",
                                        "My birthday is on July 12th, in summer.",
                                    ],
                                    "common_mistakes": [
                                        "✗ in Monday -> ✓ on Monday (Thứ trong tuần luôn dùng ON)",
                                        "✗ on the morning -> ✓ in the morning (Buổi trong ngày dùng IN)",
                                        "✗ in 7 o'clock -> ✓ at 7 o'clock (Giờ cụ thể luôn dùng AT)",
                                    ],
                                    "comparison": "in July (chỉ có tháng -> IN) vs. on July 5th (có thêm ngày cụ thể -> ON).",
                                }
                            ],
                            "guided_practice": {
                                "title": "Mẹo quyết định AT / ON / IN trong 2 giây",
                                "steps": [
                                    "Có con số giờ (7:00, 9:30) hoặc 'night/noon'? -> Chọn AT.",
                                    "Có tên Thứ (Monday...) hoặc Ngày cụ thể (May 2nd)? -> Chọn ON.",
                                    "Chỉ có Tháng, Năm, Mùa hoặc in the morning/afternoon/evening? -> Chọn IN.",
                                ],
                                "worked_example": "___ May -> in May | ___ May 10th -> on May 10th | ___ 10:00 a.m. -> at 10:00 a.m.",
                            },
                            "independent_practice": {
                                "title": "Viết 3 câu về lịch cá nhân dùng đủ at, on, in",
                                "task": "Viết 1 câu dùng AT (giờ học), 1 câu dùng ON (ngày sinh nhật của bạn), 1 câu dùng IN (buổi bạn thích học tiếng Anh).",
                                "self_check": [
                                    "Ngày sinh nhật có kèm ngày cụ thể đã dùng ON chưa?",
                                    "Tên thứ và tháng đã viết hoa chữ cái đầu chưa (Monday, August)?",
                                ],
                            },
                            "summary": [
                                "AT + giờ / noon / night | ON + thứ / ngày cụ thể | IN + tháng / năm / mùa / the morning-afternoon-evening.",
                                "Tên các thứ (Monday–Sunday) và 12 tháng (January–December) luôn viết hoa chữ cái đầu.",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp cách nói giờ ở Bài 3.1 với giới từ chuẩn xác.",
                                "next": "Bài 3.3 đọc thời khóa biểu lớp học chứa đủ giờ, thứ và ngày thi.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn giới từ đúng: 'My English test is ____ Monday ____ 9:30 a.m.'",
                                ["on / at", "in / on", "at / in", "on / in"],
                                "on / at",
                                "Trước thứ trong tuần (Monday) dùng 'on'; trước giờ cụ thể (9:30 a.m.) dùng 'at'.",
                                "grammar_practice",
                            ),
                            _fill(
                                "Điền 1 giới từ (at/on/in): 'Her birthday is ____ December.'",
                                ["in"],
                                "Khi chỉ có tên tháng (không có ngày cụ thể), ta dùng giới từ 'in'.",
                                "at, on hoặc in",
                            ),
                            _mcq(
                                "Câu nào dùng giới từ thời gian SAI?",
                                ["I study English on the morning.", "My class is at 7 p.m.", "My birthday is on May 1st.", "It is cold in December."],
                                "I study English on the morning.",
                                "Buổi trong ngày phải dùng 'in the morning' (chỉ dùng 'on' khi có thứ đi kèm như 'on Monday morning').",
                                "grammar_practice",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u3-l3-reading-class-schedule",
                        "title": "Bài 3.3: Đọc hiểu — Thời khóa biểu trung tâm ngoại ngữ",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu lịch học theo tuần, xác định đúng ngày giờ khai giảng, phòng học và ngày nghỉ.",
                        "estimated_minutes": 15,
                        "content": {
                            "learning_objectives": [
                                "Đọc thông báo lịch học thực tế chứa thứ, ngày, giờ a.m./p.m.",
                                "Phân biệt khung giờ sáng (a.m.) và chiều/tối (p.m.).",
                            ],
                            "introduction": "Biết đọc thông báo lịch học hoặc lịch hẹn bằng tiếng Anh giúp bạn không bao giờ đi nhầm buổi. Hãy đọc thông báo lịch tuần này của lớp A1.",
                            "reading": {
                                "objective": "Tìm đúng giờ học, ngày thi và giờ mở cửa thư viện trong thông báo.",
                                "context": "Bảng tin tuần của Trung tâm Bearlingo.",
                                "passage": "Welcome to Week 3! Our English A1 classes are on Monday, Wednesday, and Friday from 6:30 p.m. to 8:00 p.m. On Tuesday and Thursday, the study room is open from 9:00 a.m. to 5:00 p.m. for free practice. Please note: our short quiz is on Friday, October 16th, at 7:15 p.m. The center is closed on Sunday.",
                                "vocabulary_highlights": [
                                    "study room (/ˈstʌd.i ruːm/) — phòng tự học",
                                    "free practice — luyện tập miễn phí",
                                    "quiz (/kwɪz/) — bài kiểm tra ngắn",
                                    "closed (/kloʊzd/) — đóng cửa",
                                ],
                                "translation_hint": "Lớp A1 học thứ 2, 4, 6 từ 6:30 tối đến 8:00 tối. Thứ 3 và thứ 5 phòng tự học mở từ 9:00 sáng đến 5:00 chiều. Bài kiểm tra ngắn vào thứ 6 ngày 16/10 lúc 7:15 tối. Chủ nhật trung tâm đóng cửa.",
                            },
                            "guided_practice": {
                                "title": "Phân biệt a.m. và p.m.",
                                "steps": [
                                    "a.m. = từ 0:00 nửa đêm đến 11:59 trưa (buổi sáng).",
                                    "p.m. = từ 12:00 trưa đến 11:59 tối (buổi chiều và tối).",
                                ],
                                "worked_example": "6:30 p.m. = 18:30 (6 giờ 30 tối), không phải 6 giờ 30 sáng.",
                            },
                            "independent_practice": {
                                "title": "Kiểm tra nhanh lịch cá nhân",
                                "task": "Giả sử bạn chỉ rảnh vào sáng thứ Ba lúc 10 giờ. Theo thông báo trên, bạn có thể đến phòng tự học không? Giải thích bằng 1 câu tiếng Anh.",
                                "self_check": ["Đã đối chiếu đúng ngày Tuesday và khung giờ 9:00 a.m.–5:00 p.m. chưa?"],
                            },
                            "summary": [
                                "Cấu trúc khoảng thời gian: 'from [giờ đầu] to [giờ cuối]'.",
                                "Luôn kiểm tra kỹ a.m. (sáng) và p.m. (chiều/tối) trong mọi lịch hẹn.",
                            ],
                            "knowledge_connection": {
                                "previous": "Áp dụng giờ giấc (3.1) và at/on/in (3.2) vào thông báo lịch thực tế.",
                                "next": "Bài 3.4 luyện nghe và hỏi giờ hẹn qua điện thoại.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Lớp English A1 học vào những ngày nào trong tuần?",
                                ["Thứ Hai, Thứ Tư và Thứ Sáu", "Thứ Ba và Thứ Năm", "Thứ Bảy và Chủ Nhật", "Tất cả các ngày trong tuần"],
                                "Thứ Hai, Thứ Tư và Thứ Sáu",
                                "Thông báo ghi: 'on Monday, Wednesday, and Friday from 6:30 p.m. to 8:00 p.m.'",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "Bài kiểm tra ngắn (quiz) diễn ra lúc mấy giờ?",
                                ["7:15 p.m.", "6:30 p.m.", "9:00 a.m.", "8:00 p.m."],
                                "7:15 p.m.",
                                "Thông báo nêu rõ: 'our short quiz is on Friday, October 16th, at 7:15 p.m.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Trung tâm mở cửa vào Chủ Nhật.",
                                False,
                                "Sai. Câu cuối ghi: 'The center is closed on Sunday.'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u3-l4-listening-speaking-appointments",
                        "title": "Bài 3.4: Nghe & Nói — Hỏi giờ mở cửa và đặt lịch hẹn",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu giờ hẹn, ngày trong tuần và thực hành hỏi giờ mở cửa / xác nhận cuộc hẹn.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Nghe bắt chính xác ngày, giờ và số điện thoại trong hội thoại đặt lịch.",
                                "Hỏi giờ ('What time...?') và xác nhận lịch hẹn ngắn gọn.",
                            ],
                            "introduction": "Khi gọi điện đặt lịch khám, hẹn gặp giáo viên hay hỏi giờ mở cửa cửa hàng, bạn cần nghe chính xác con số và xác nhận lại thông tin.",
                            "listening": {
                                "objective": "Nghe đúng ngày hẹn, giờ hẹn và số điện thoại liên hệ.",
                                "audio_status": "tts_only",
                                "audio_note": AUDIO_NOTE,
                                "audio_text": "Hello, City Dental Clinic. How can I help you? Hi, I would like an appointment with Dr. Binh. Sure! Is Thursday at half past three okay? Let me check. Yes, Thursday at three thirty p.m. is great. Can I have your phone number, please? Yes, it is zero nine one two, three four five, six seven eight. Thank you! See you on Thursday at three thirty.",
                                "script": [
                                    "Receptionist: Hello, City Dental Clinic. How can I help you?",
                                    "Caller: Hi, I would like an appointment with Dr. Binh.",
                                    "Receptionist: Sure! Is Thursday at half past three okay?",
                                    "Caller: Let me check. Yes, Thursday at three thirty p.m. is great.",
                                    "Receptionist: Can I have your phone number, please?",
                                    "Caller: Yes, it is 0912-345-678.",
                                    "Receptionist: Thank you! See you on Thursday at three thirty.",
                                ],
                                "key_phrases": [
                                    "How can I help you? — Tôi có thể giúp gì cho bạn?",
                                    "I would like an appointment — Tôi muốn đặt một cuộc hẹn",
                                    "Let me check — Để tôi kiểm tra nhé",
                                ],
                                "speaker_notes": "Chú ý cách lễ tân nói 'half past three' và khách xác nhận lại là 'three thirty p.m.' — cùng là 3:30 chiều.",
                            },
                            "speaking": {
                                "topic": "Hỏi giờ & đặt lịch hẹn đơn giản",
                                "situation": "Bạn gọi đến thư viện hoặc phòng khám để hỏi giờ mở cửa và đặt lịch hẹn.",
                                "objective": "Hỏi được giờ mở cửa và xác nhận đúng thứ + giờ hẹn.",
                                "useful_expressions": [
                                    "What time does the library open?",
                                    "Is Thursday at 3:30 p.m. okay?",
                                    "Yes, that's great. / Sorry, I'm busy on Thursday.",
                                    "My phone number is...",
                                ],
                                "sample_dialogue": [
                                    "A: Excuse me, what time is our English club?",
                                    "B: It's on Saturday at 9:15 a.m.",
                                    "A: Great! See you on Saturday.",
                                ],
                                "guided_task": "Luyện nói lại lượt của Caller và thay đổi thời gian thành Friday at 10:00 a.m.",
                                "independent_task": "Đặt 1 lịch hẹn học nhóm với bạn cùng lớp (nêu rõ thứ, giờ và số điện thoại liên lạc).",
                                "prompts": [
                                    "Ask for an appointment politely.",
                                    "Confirm the day and time using on + day, at + time.",
                                    "Say a phone number digit by digit.",
                                ],
                                "evaluation_criteria": [
                                    "Dùng đúng 'on' cho thứ và 'at' cho giờ.",
                                    "Đọc rõ từng chữ số điện thoại theo cụm 3–4 số.",
                                ],
                                "tips": "Lặp lại giờ hẹn để xác nhận ('Thursday at 3:30 p.m.') là thói quen giao tiếp cực tốt ở mọi trình độ.",
                            },
                            "guided_practice": {
                                "title": "Nghe chép số điện thoại theo nhóm 3–4 số",
                                "steps": [
                                    "Không cố nhớ cả 10 chữ số cùng lúc; chia làm 3 nhịp: 0912 - 345 - 678.",
                                    "Trong tiếng Anh, số 0 trong số điện thoại có thể đọc 'zero' hoặc 'oh'.",
                                ],
                                "worked_example": "0912 -> zero nine one two (hoặc oh nine one two).",
                            },
                            "independent_practice": {
                                "title": "Đọc to số điện thoại giả định",
                                "task": "Đọc to 2 số điện thoại: 0905-248-119 và 0388-710-452 theo đúng nhịp 3 cụm.",
                                "self_check": ["Bạn đã phát âm rõ đuôi của 'five', 'eight', 'nine' chưa?"],
                            },
                            "summary": [
                                "'half past three' và 'three thirty' đều chỉ 3:30.",
                                "Đọc số điện thoại từng chữ số theo nhóm 3–4 số giúp người nghe dễ ghi chính xác.",
                            ],
                            "knowledge_connection": {
                                "previous": "Đưa kỹ năng đọc lịch (3.3) sang hội thoại nghe nói đặt hẹn thực tế.",
                                "next": "Bài 3.5 thực hành viết tin nhắn xác nhận lịch hẹn ngắn gọn.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Cuộc hẹn với bác sĩ Bình được đặt vào lúc nào?",
                                ["Thứ Năm lúc 3:30 chiều", "Thứ Ba lúc 3:30 chiều", "Thứ Năm lúc 3:15 chiều", "Thứ Sáu lúc 3:30 sáng"],
                                "Thứ Năm lúc 3:30 chiều",
                                "Hội thoại xác nhận: 'Thursday at three thirty p.m.' (half past three).",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "Cụm từ 'Let me check' trong hội thoại có nghĩa là gì?",
                                ["Để tôi kiểm tra nhé", "Để tôi về nhà", "Tôi không đồng ý", "Hẹn gặp lại sau"],
                                "Để tôi kiểm tra nhé",
                                "'Let me check' dùng rất phổ biến khi bạn cần xem lại lịch hoặc thông tin.",
                                "listening_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: 'half past three' và 'three thirty' chỉ cùng một mốc giờ.",
                                True,
                                "Đúng. Cả hai cách diễn đạt đều chỉ 3:30.",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u3-l5-writing-schedule-note",
                        "title": "Bài 3.5: Viết & Ôn tập Unit 3 — Viết tin nhắn hẹn giờ & lịch tuần",
                        "skill_focus": "writing",
                        "objective": "Viết tin nhắn hẹn học nhóm ngắn (4–5 câu) nêu rõ ngày, giờ, địa điểm và dùng đúng at/on/in.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Viết tin nhắn ngắn, rõ thời gian (ngày, giờ, buổi) cho bạn học hoặc đồng nghiệp.",
                                "Tổng hợp và tự sửa lỗi giới từ thời gian at/on/in và cách viết giờ.",
                            ],
                            "introduction": "Hằng ngày chúng ta gửi rất nhiều tin nhắn hẹn gặp bạn bè hoặc báo lịch họp. Một tin nhắn A1 chuẩn chỉ cần 4–5 câu nhưng phải có đủ 3 yếu tố: Ngày (ON), Giờ (AT) và Địa điểm.",
                            "writing": {
                                "objective": "Viết tin nhắn 4–5 câu rủ bạn cùng lớp đi học nhóm tiếng Anh cuối tuần này.",
                                "prompt": "Viết một tin nhắn ngắn cho bạn học để hẹn buổi ôn tập tiếng Anh (ghi rõ ngày, giờ bắt đầu – kết thúc và địa điểm).",
                                "instructions": "Sử dụng ít nhất 1 giới từ 'on' (thứ/ngày), 1 giới từ 'at' (giờ) và 1 giới từ 'in' (buổi/tháng).",
                                "structure": [
                                    "Mở tin nhắn: Hi [Name]!",
                                    "Đề xuất ngày & buổi: Let's study English on [Day] in the [morning/afternoon].",
                                    "Giờ cụ thể: Our study session is at [time] / from [time] to [time].",
                                    "Địa điểm & kết tin nhắn: We meet at [place]. See you then!",
                                ],
                                "key_language": [
                                    "on Saturday / on Sunday",
                                    "at 9:30 a.m. / from 9:00 a.m. to 11:00 a.m.",
                                    "in the morning / in the afternoon",
                                    "See you on [Day]!",
                                ],
                                "sample_answer": "Hi Lan! Let's review Unit 3 together on Saturday. Our study group starts at 9:30 a.m. in the morning and finishes at 11:00 a.m. We are in Room 202 at the library. See you on Saturday!",
                                "rubric": [
                                    "Có đủ thông tin Thứ/Ngày, Giờ và Địa điểm.",
                                    "Dùng đúng 100% giới từ at (giờ), on (thứ/ngày), in (buổi).",
                                    "Viết hoa đúng tên thứ trong tuần và ký hiệu a.m./p.m. rõ ràng.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra nhanh 3 lỗi phổ biến khi viết lịch",
                                "steps": [
                                    "Lỗi 1: viết thường tên thứ ('saturday' -> 'Saturday').",
                                    "Lỗi 2: dùng sai giới từ ('in Saturday' -> 'on Saturday').",
                                    "Lỗi 3: thiếu a.m./p.m. khiến người đọc không rõ sáng hay tối.",
                                ],
                                "worked_example": "✗ See you in friday at 8. -> ✓ See you on Friday at 8:00 a.m.",
                            },
                            "independent_practice": {
                                "title": "Soạn tin nhắn hẹn thật của bạn",
                                "task": "Viết tin nhắn hẹn học nhóm vào khung Luyện viết và đối chiếu 3 tiêu chí rubric.",
                                "self_check": [
                                    "Người nhận đọc tin nhắn xong có biết chính xác ngày, giờ, nơi gặp không?",
                                ],
                            },
                            "summary": [
                                "Tin nhắn hẹn chuẩn gồm: Ngày (on) + Giờ (at / from... to...) + Địa điểm.",
                                "Ôn chắc kim tự tháp AT – ON – IN là chìa khóa cho mọi bài nói/viết về thời gian.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp toàn bộ số đếm, giờ, ngày tháng và giới từ thời gian của Unit 3.",
                                "next": "Unit 4 chuyển sang chủ đề Gia đình & Mối quan hệ với have/has và sở hữu cách ('s).",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Câu tin nhắn hẹn nào ĐÚNG ngữ pháp và rõ nghĩa nhất?",
                                [
                                    "Let's meet on Sunday at 10:00 a.m. at the library.",
                                    "Let's meet in Sunday on 10:00 a.m. at the library.",
                                    "Let's meet at Sunday in 10:00 a.m. at the library.",
                                    "Let's meet on sunday at 10:00 o'clock a.m.",
                                ],
                                "Let's meet on Sunday at 10:00 a.m. at the library.",
                                "Thứ viết hoa dùng 'on' (on Sunday), giờ cụ thể dùng 'at' (at 10:00 a.m.).",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp thành câu báo giờ mở cửa chuẩn:",
                                ["The", "library", "is", "open", "from", "8:00", "to", "5:00."],
                                "Cấu trúc khoảng thời gian chuẩn: from [giờ bắt đầu] to [giờ kết thúc].",
                            ),
                            _fill(
                                "Điền giới từ đúng: 'See you ____ Wednesday ____ half past four.' (2 từ cách nhau 1 dấu cách)",
                                ["on at"],
                                "Trước thứ (Wednesday) dùng 'on', trước giờ (half past four) dùng 'at'.",
                                "2 giới từ thời gian (at/on/in), cách nhau 1 dấu cách",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "Chọn câu đúng về ngày sinh nhật:",
                        ["My birthday is on May 12th.", "My birthday is in May 12th.", "My birthday is at May 12th.", "My birthday on May 12th."],
                        "My birthday is on May 12th.",
                        "Có ngày cụ thể (May 12th) phải dùng giới từ 'on' và động từ 'is'.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "9:15 được đọc là gì theo cách đồng hồ truyền thống?",
                        ["a quarter past nine", "a quarter to nine", "half past nine", "nine quarter"],
                        "a quarter past nine",
                        "9:15 là hơn 9 giờ 15 phút -> 'a quarter past nine'.",
                        "vocabulary_practice",
                        15,
                    ),
                    _fill(
                        "Điền giới từ thích hợp: 'I usually read books ____ night.'",
                        ["at"],
                        "Cụm cố định trong tiếng Anh là 'at night' (ngoại lệ so với in the morning/afternoon/evening).",
                        "at, on hoặc in",
                        15,
                    ),
                ],
            },
            # -----------------------------------------------------------------
            # UNIT 4: FAMILY & RELATIONSHIPS
            # -----------------------------------------------------------------
            {
                "title": "Unit 4: Family, Friends & Relationships",
                "description": "Từ vựng thành viên gia đình, tính từ miêu tả tính cách/ngoại hình cơ bản, động từ have/has và sở hữu cách ('s).",
                "lessons": [
                    {
                        "slug": "en-a1-u4-l1-family-members-vocab",
                        "title": "Bài 4.1: Thành viên gia đình & Tính từ miêu tả người",
                        "skill_focus": "vocabulary",
                        "objective": "Gọi tên chính xác các thành viên gia đình hạt nhân và mở rộng, kết hợp tính từ miêu tả đơn giản.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Phân biệt chính xác parents, siblings, cousins, uncle, aunt, grandparents.",
                                "Dùng 5+ tính từ cơ bản (kind, funny, tall, young, friendly) miêu tả người thân.",
                            ],
                            "introduction": "Gia đình là chủ đề giao tiếp gần gũi nhất khi kết bạn quốc tế. Lưu ý trong tiếng Anh không phân biệt 'anh trai / em trai' bằng từ riêng mà dùng thêm 'older/younger' (older brother / younger brother).",
                            "vocabulary": [
                                {
                                    "word": "parents",
                                    "reading": "/ˈper.ənts/",
                                    "pos": "noun (plural)",
                                    "meaning": "bố mẹ (cả cha và mẹ)",
                                    "example": "My parents live in Hue.",
                                    "example_vi": "Bố mẹ tôi sống ở Huế.",
                                    "collocations": ["both parents", "my parents' house"],
                                    "context": "Số nhiều 'parents' = cả bố và mẹ; số ít 'a parent' = bố HOẶC mẹ.",
                                    "common_mistake": "Viết 'My parent are kind' (quên thêm -s vào parents khi nói cả hai người).",
                                },
                                {
                                    "word": "older brother / younger sister",
                                    "reading": "/ˈoʊl.dɚ ˈbrʌð.ɚ/ — /ˈjʌŋ.ɡɚ ˈsɪs.tɚ/",
                                    "pos": "noun phrase",
                                    "meaning": "anh trai / em gái",
                                    "example": "I have one older brother and one younger sister.",
                                    "example_vi": "Tôi có một anh trai và một em gái.",
                                    "collocations": ["big brother", "little sister"],
                                    "context": "Dùng older/younger để nói rõ thứ tự trong gia đình như tiếng Việt.",
                                    "common_mistake": "Dịch từng chữ 'small sister' thay vì 'younger sister / little sister'.",
                                },
                                {
                                    "word": "cousin",
                                    "reading": "/ˈkʌz.ən/",
                                    "pos": "noun",
                                    "meaning": "anh/chị/em họ (cả nam và nữ)",
                                    "example": "My cousin Linh is twenty years old.",
                                    "example_vi": "Chị họ Linh của tôi hai mươi tuổi.",
                                    "collocations": ["close cousin", "visit my cousins"],
                                    "context": "Một từ 'cousin' dùng chung cho mọi anh chị em họ.",
                                    "common_mistake": "Đọc sai thành /ˈkuː.zɪn/ (đúng là /ˈkʌz.ən/).",
                                },
                                {
                                    "word": "grandparents",
                                    "reading": "/ˈɡræn.per.ənts/",
                                    "pos": "noun (plural)",
                                    "meaning": "ông bà (grandfather & grandmother)",
                                    "example": "We visit our grandparents on Sundays.",
                                    "example_vi": "Chúng tôi thăm ông bà vào các ngày Chủ Nhật.",
                                    "collocations": ["grandmother (grandma)", "grandfather (grandpa)"],
                                    "context": "Trong gia đình thường gọi thân mật là grandma / grandpa.",
                                    "common_mistake": "Phát âm nặng chữ 'd' trong grandparents (chữ d thường đọc rất nhẹ hoặc lược).",
                                },
                                {
                                    "word": "kind / funny",
                                    "reading": "/kaɪnd/ — /ˈfʌn.i/",
                                    "pos": "adjective",
                                    "meaning": "tốt bụng / hài hước",
                                    "example": "My grandfather is very kind and funny.",
                                    "example_vi": "Ông nội tôi rất tốt bụng và hài hước.",
                                    "collocations": ["a kind person", "funny stories"],
                                    "context": "Tính từ miêu tả tính cách đứng sau To Be hoặc trước danh từ.",
                                    "common_mistake": "Nhầm 'funny' (hài hước, gây cười) với 'fun' (vui vẻ, thú vị — dùng cho hoạt động).",
                                    "confusable_with": "funny (hài hước) vs. fun (thú vị).",
                                },
                            ],
                            "guided_practice": {
                                "title": "Vẽ nhanh sơ đồ gia đình 3 thế hệ",
                                "steps": [
                                    "Thế hệ 1: grandfather & grandmother (grandparents).",
                                    "Thế hệ 2: father & mother (parents), uncle & aunt.",
                                    "Thế hệ 3: me, older/younger brother/sister, cousin.",
                                ],
                                "worked_example": "My mother's brother is my uncle. My uncle's child is my cousin.",
                            },
                            "independent_practice": {
                                "title": "Kể tên 4 người thân + 1 tính từ cho mỗi người",
                                "task": "Nói thành tiếng 4 câu giới thiệu 4 người trong gia đình bạn kèm 1 tính từ (kind, funny, tall, friendly, young).",
                                "self_check": [
                                    "Đã dùng 'older/younger' chính xác cho anh chị em chưa?",
                                ],
                            },
                            "summary": [
                                "parents (bố mẹ), grandparents (ông bà), cousin (anh/chị/em họ), uncle (chú/bác/cậu), aunt (cô/dì/mợ).",
                                "Phân biệt funny (hài hước) với fun (vui vẻ).",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết hợp số đếm và tuổi (Unit 3) để nói gia đình có mấy người và mỗi người bao nhiêu tuổi.",
                                "next": "Bài 4.2 dạy động từ have/has và sở hữu cách ('s) để nói về quan hệ gia đình.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Con của chú hoặc dì (your uncle's or aunt's child) gọi bằng tiếng Anh là gì?",
                                ["cousin", "brother", "parent", "grandparent"],
                                "cousin",
                                "'cousin' dùng chung cho anh, chị, em họ (con của cô, dì, chú, bác, cậu).",
                                "vocabulary_practice",
                            ),
                            _match(
                                "Nối từ tiếng Anh với nghĩa tiếng Việt chính xác:",
                                {
                                    "parents": "bố mẹ",
                                    "younger sister": "em gái",
                                    "grandparents": "ông bà",
                                    "kind": "tốt bụng",
                                },
                                "Ghi nhớ: parents luôn có -s khi chỉ cả bố và mẹ.",
                            ),
                            _fill(
                                "Điền 1 từ phù hợp: 'My mother and father are my ____.'",
                                ["parents"],
                                "Cả mẹ và bố gọi chung là 'parents'.",
                                "Danh từ số nhiều bắt đầu bằng p",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u4-l2-have-has-possessive-s",
                        "title": "Bài 4.2: Động từ Have / Has & Sở hữu cách ('s)",
                        "skill_focus": "grammar",
                        "objective": "Sử dụng đúng have/has (và don't have / doesn't have) cùng sở hữu cách ('s) để giới thiệu gia đình.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Chia đúng have (I/you/we/they) và has (he/she/it) ở khẳng định, phủ định và câu hỏi.",
                                "Dùng sở hữu cách ('s) để diễn đạt quan hệ và quyền sở hữu (Nam's sister, my parents' house).",
                            ],
                            "introduction": "Để nói 'Tôi có hai em gái' hay 'Tên của mẹ Minh là Lan', bạn cần 2 công cụ ngữ pháp cực kỳ thiết yếu của A1: động từ have/has và dấu sở hữu cách ('s).",
                            "grammar": [
                                {
                                    "title": "Have / Has & Sở hữu cách ('s)",
                                    "explanation": "'Have/Has' diễn đạt sự sở hữu hoặc mối quan hệ gia đình. Sở hữu cách ('s) đặt sau danh từ chỉ người sở hữu và đứng TRƯỚC danh từ bị sở hữu.",
                                    "formula": "I/You/We/They + have (don't have) | He/She/It + has (doesn't have) | Person's + Noun",
                                    "usage": "Dùng 'Do you have...?' / 'Does she have...?' để hỏi; dùng 's sau danh từ số ít (Lan's brother) và dấu ' sau danh từ số nhiều có sẵn -s (my parents' car).",
                                    "conditions": "Lưu ý cực quan trọng: sau 'doesn't' hoặc 'Does + S', động từ PHẢI quay về nguyên mẫu 'have' (KHÔNG viết 'doesn't has').",
                                    "affirmative": ["I have two brothers.", "She has a big family.", "Nam's father is a doctor."],
                                    "negative": ["I don't have any sisters.", "He doesn't have a car."],
                                    "question": ["Do you have any brothers or sisters?", "Does Linh have a cousin in Hanoi?"],
                                    "examples": [
                                        "My mother's name is Huong.",
                                        "My parents' house is near the park.",
                                    ],
                                    "common_mistakes": [
                                        "✗ He doesn't has a sister. -> ✓ He doesn't have a sister. (Sau doesn't dùng nguyên mẫu have)",
                                        "✗ The name of Nam -> ✓ Nam's name (Với người, luôn ưu tiên sở hữu cách 's)",
                                        "✗ My sister's is tall -> ✓ My sister is tall ('s trong 'She's tall' là viết tắt của is, không phải sở hữu cách)",
                                    ],
                                    "comparison": "Phân biệt 2 nghĩa của 's: 'Nam's a student' (= Nam is a student) vs. 'Nam's sister is a student' (= chị/em gái của Nam).",
                                }
                            ],
                            "guided_practice": {
                                "title": "Thực hành phân biệt have / has và 's",
                                "steps": [
                                    "Kiểm tra chủ ngữ: He/She/It/1 người -> has; câu phủ định/câu hỏi dùng doesn't/does + have.",
                                    "Khi nói 'X của Y (người)', đặt Y's lên trước X: mẹ của Hoa -> Hoa's mother.",
                                ],
                                "worked_example": "công việc của anh trai tôi -> my brother's job.",
                            },
                            "independent_practice": {
                                "title": "Đặt 3 câu dùng have/has và 's",
                                "task": "Viết 1 câu dùng have, 1 câu dùng doesn't have, và 1 câu dùng sở hữu cách ('s) để nói về nghề nghiệp của bố hoặc mẹ bạn.",
                                "self_check": [
                                    "Sau 'doesn't' bạn có dùng nguyên mẫu 'have' chưa?",
                                ],
                            },
                            "summary": [
                                "He/She/It + has | Phủ định: doesn't have | Câu hỏi: Does + S + have...?",
                                "Sở hữu cách với người: [Người]'s + [Danh từ] (Lan's mother); số nhiều kết thúc bằng -s chỉ thêm dấu ' (my parents' house).",
                            ],
                            "knowledge_connection": {
                                "previous": "Kết nối trực tiếp từ vựng gia đình (Bài 4.1) thành câu ngữ pháp hoàn chỉnh.",
                                "next": "Bài 4.3 đọc bài mô tả bức ảnh gia đình có đầy đủ have/has và sở hữu cách.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Chọn câu dùng have/has và doesn't have ĐÚNG ngữ pháp:",
                                [
                                    "Minh doesn't have any sisters, but he has one brother.",
                                    "Minh doesn't has any sisters, but he have one brother.",
                                    "Minh don't have any sisters, but he has one brother.",
                                    "Minh doesn't have any sisters, but he have one brother.",
                                ],
                                "Minh doesn't have any sisters, but he has one brother.",
                                "Chủ ngữ số ít 'Minh' đi với 'doesn't have' (nguyên mẫu) và 'he has'.",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp thành câu dùng sở hữu cách đúng:",
                                ["My", "father's", "name", "is", "Hung."],
                                "Sở hữu cách đặt 'father's' trước danh từ 'name': tên của bố tôi.",
                            ),
                            _fill(
                                "Điền 'have' hoặc 'has': 'Does your sister ____ a dog?'",
                                ["have"],
                                "Trong câu hỏi với trợ động từ 'Does', động từ chính luôn ở dạng nguyên mẫu 'have'.",
                                "have hoặc has",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u4-l3-reading-family-photo",
                        "title": "Bài 4.3: Đọc hiểu — Bức ảnh gia đình của Bảo",
                        "skill_focus": "reading",
                        "objective": "Đọc hiểu đoạn văn mô tả các thành viên trong ảnh gia đình, nắm bắt tuổi tác, nghề nghiệp và mối quan hệ.",
                        "estimated_minutes": 15,
                        "content": {
                            "learning_objectives": [
                                "Theo dõi quan hệ sở hữu ('s) để xác định ai là ai trong gia đình.",
                                "Đọc hiểu câu mô tả tuổi, nghề nghiệp và tính cách cơ bản.",
                            ],
                            "introduction": "Khi xem ảnh gia đình cùng bạn bè, người bản xứ thường chỉ từng người và kể ngắn về tuổi, nghề và tính cách. Hãy đọc đoạn giới thiệu bức ảnh gia đình của Bảo.",
                            "reading": {
                                "objective": "Xác định số thành viên, nghề nghiệp của từng người và chi tiết về vật nuôi trong nhà.",
                                "context": "Bài viết giới thiệu ảnh gia đình trên blog học tiếng Anh A1.",
                                "passage": "Look at this photo of my family! There are five people in my family: my parents, my older sister, my younger brother, and me. My father's name is Quang. He is fifty years old, and he is a bus driver. My mother is forty-seven, and she is a shop owner. She is very kind. My older sister, Trang, is twenty-two. She has a job as a nurse in Da Nang. My younger brother, Bi, is only nine. He is funny and loves football. We also have a small white cat named Miu.",
                                "vocabulary_highlights": [
                                    "bus driver (/ˈbʌs ˌdraɪ.vɚ/) — tài xế xe buýt",
                                    "shop owner (/ʃɑːp ˈoʊ.nɚ/) — chủ cửa hàng",
                                    "only (/ˈoʊn.li/) — chỉ mới",
                                    "named (/neɪmd/) — tên là",
                                ],
                                "translation_hint": "Gia đình Bảo có 5 người: bố Quang (50 tuổi, tài xế xe buýt), mẹ (47 tuổi, chủ cửa hàng, rất tốt bụng), chị Trang (22 tuổi, y tá ở Đà Nẵng), em Bi (9 tuổi, hài hước, thích bóng đá) và mèo trắng tên Miu.",
                            },
                            "guided_practice": {
                                "title": "Đọc kỹ câu có 'There are...'",
                                "steps": [
                                    "'There are five people in my family' là mẫu câu vàng để mở đầu khi giới thiệu gia đình.",
                                    "Đếm lại danh sách sau dấu hai chấm để kiểm tra đủ 5 người (parents = 2 người!).",
                                ],
                                "worked_example": "parents (2) + older sister (1) + younger brother (1) + me (1) = 5 people.",
                            },
                            "independent_practice": {
                                "title": "Đếm và đối chiếu chi tiết",
                                "task": "Không nhìn phần gợi ý dịch, hãy trả lời: Bố Bảo bao nhiêu tuổi? Chị Trang làm việc ở thành phố nào?",
                                "self_check": ["Bạn đã hiểu 'fifty' = 50 và 'forty-seven' = 47 ngay khi đọc chưa?"],
                            },
                            "summary": [
                                "Mẫu câu mở đầu chuẩn A1: 'There are [số] people in my family.'",
                                "Kết hợp tuổi (Unit 3) + nghề nghiệp (Unit 2) + tính cách (Unit 4) tạo thành đoạn miêu tả trọn vẹn.",
                            ],
                            "knowledge_connection": {
                                "previous": "Liên kết số tuổi (Unit 3), nghề nghiệp (Unit 2) và sở hữu cách/have-has (Bài 4.2).",
                                "next": "Bài 4.4 luyện nghe và nói chuyện về gia đình với bạn mới.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Gia đình của Bảo có tổng cộng bao nhiêu người?",
                                ["5 người", "4 người", "6 người", "3 người"],
                                "5 người",
                                "Bài đọc nêu: 'There are five people in my family.'",
                                "reading_comprehension",
                            ),
                            _mcq(
                                "Chị gái của Bảo (Trang) làm nghề gì?",
                                ["Y tá ở Đà Nẵng", "Chủ cửa hàng", "Tài xế xe buýt", "Học sinh lớp 4"],
                                "Y tá ở Đà Nẵng",
                                "Bài đọc ghi: 'My older sister, Trang, is twenty-two. She has a job as a nurse in Da Nang.'",
                                "reading_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Gia đình Bảo nuôi một chú chó màu trắng.",
                                False,
                                "Sai. Gia đình Bảo nuôi một chú mèo trắng nhỏ ('a small white cat named Miu').",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u4-l4-listening-speaking-family-chat",
                        "title": "Bài 4.4: Nghe & Nói — Trò chuyện về gia đình với bạn học",
                        "skill_focus": "listening",
                        "objective": "Nghe hiểu hội thoại hỏi thăm về anh chị em, nghề nghiệp người thân và thực hành kể về gia đình mình.",
                        "estimated_minutes": 18,
                        "content": {
                            "learning_objectives": [
                                "Nghe nhận diện số lượng anh chị em và câu hỏi 'Do you have a big family?'.",
                                "Thực hành trả lời tự nhiên về số thành viên, anh chị em và sở thích của người thân.",
                            ],
                            "introduction": "Khi trò chuyện với bạn mới, câu hỏi 'Do you have a big family?' hoặc 'Do you have any brothers or sisters?' xuất hiện rất thường xuyên. Hãy luyện nghe hội thoại giữa Hoa và Tom.",
                            "listening": {
                                "objective": "Nghe chính xác quy mô gia đình của Tom, số anh chị em và nghề của chị gái Tom.",
                                "audio_status": "tts_only",
                                "audio_note": AUDIO_NOTE,
                                "audio_text": "Tom, do you have a big family? Not really. There are four people in my family: my parents, my older sister, and me. What is your sister's name? Her name is Sarah. She is twenty-six and she is a teacher. What about you, Hoa? Do you have any brothers or sisters? Yes, I have one younger brother. He is fifteen years old.",
                                "script": [
                                    "Hoa: Tom, do you have a big family?",
                                    "Tom: Not really. There are four people in my family: my parents, my older sister, and me.",
                                    "Hoa: What is your sister's name?",
                                    "Tom: Her name is Sarah. She is twenty-six and she is a teacher.",
                                    "Tom: What about you, Hoa? Do you have any brothers or sisters?",
                                    "Hoa: Yes, I have one younger brother. He is fifteen years old.",
                                ],
                                "key_phrases": [
                                    "Not really — Không hẳn vậy",
                                    "What about you? — Còn bạn thì sao?",
                                    "Do you have any brothers or sisters? — Bạn có anh chị em nào không?",
                                ],
                                "speaker_notes": "Chú ý cụm chuyển lượt tự nhiên 'What about you?' để giữ cuộc hội thoại không bị cụt.",
                            },
                            "speaking": {
                                "topic": "Kể về gia đình của bạn",
                                "situation": "Bạn cùng lớp hỏi bạn về gia đình và anh chị em trong giờ nghỉ giải lao.",
                                "objective": "Giới thiệu gia đình trong 4–5 câu và biết hỏi lại đối phương bằng 'What about you?'.",
                                "useful_expressions": [
                                    "There are [number] people in my family.",
                                    "I have one older brother / I'm an only child.",
                                    "My mother's name is... She is a...",
                                    "What about you? Do you have a big family?",
                                ],
                                "sample_dialogue": [
                                    "A: Do you have a big family?",
                                    "B: Yes, there are five people in my family. I have two younger sisters.",
                                    "A: That's nice! How old are they?",
                                    "B: They are twelve and eight. What about you?",
                                ],
                                "guided_task": "Trả lời to 3 câu hỏi: (1) How many people are in your family? (2) Do you have any brothers or sisters? (3) What is your mother's or father's job?",
                                "independent_task": "Nói liền mạch 30 giây giới thiệu gia đình bạn, kết thúc bằng câu hỏi ngược lại cho người nghe.",
                                "prompts": [
                                    "State how many people are in your family.",
                                    "Mention at least two family members with ages or jobs.",
                                    "Ask your partner back using 'What about you?'.",
                                ],
                                "evaluation_criteria": [
                                    "Dùng đúng 'There are...' và 'I have... / I don't have...'.",
                                    "Có câu hỏi tương tác ngược lại đối phương.",
                                ],
                                "tips": "Nếu bạn là con một, hãy dùng cụm tự nhiên 'I am an only child.'",
                            },
                            "guided_practice": {
                                "title": "Cách giữ hội thoại tiếp diễn bằng 'What about you?'",
                                "steps": [
                                    "Bước 1: Trả lời trực tiếp câu hỏi của đối phương (1–2 câu).",
                                    "Bước 2: Hỏi lại bằng 'What about you?' hoặc 'And you?' để đối phương có cơ hội chia sẻ.",
                                ],
                                "worked_example": "A: Do you have any brothers? -> B: Yes, I have one younger brother. What about you?",
                            },
                            "independent_practice": {
                                "title": "Luyện nói cặp câu hỏi – đáp",
                                "task": "Thử trả lời tình huống: bạn là con một và sống cùng bố mẹ (dùng 'an only child').",
                                "self_check": ["Bạn đã nói đủ 'an only child' chứ không thiếu 'an' chưa?"],
                            },
                            "summary": [
                                "Cụm phản hồi nhẹ nhàng: 'Not really.' (Không hẳn vậy).",
                                "Cụm hỏi lại cực kỳ hữu ích: 'What about you?'",
                            ],
                            "knowledge_connection": {
                                "previous": "Chuyển cấu trúc bài đọc ảnh gia đình (4.3) thành hội thoại tự nhiên.",
                                "next": "Bài 4.5 hoàn thiện Unit 4 bằng đoạn văn viết về gia đình của chính bạn.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Gia đình Tom có bao nhiêu người?",
                                ["4 người", "5 người", "3 người", "6 người"],
                                "4 người",
                                "Tom trả lời: 'There are four people in my family: my parents, my older sister, and me.'",
                                "listening_comprehension",
                            ),
                            _mcq(
                                "Chị gái của Tom (Sarah) bao nhiêu tuổi và làm nghề gì?",
                                ["26 tuổi, giáo viên", "15 tuổi, học sinh", "26 tuổi, y tá", "24 tuổi, kỹ sư"],
                                "26 tuổi, giáo viên",
                                "Tom nói: 'Her name is Sarah. She is twenty-six and she is a teacher.'",
                                "listening_comprehension",
                            ),
                            _tf(
                                "Đúng hay Sai: Hoa có một em trai 15 tuổi.",
                                True,
                                "Đúng. Hoa nói: 'Yes, I have one younger brother. He is fifteen years old.'",
                            ),
                        ],
                    },
                    {
                        "slug": "en-a1-u4-l5-writing-my-family",
                        "title": "Bài 4.5: Viết & Ôn tập Unit 4 — Viết đoạn văn về gia đình em",
                        "skill_focus": "writing",
                        "objective": "Viết đoạn văn mạch lạc 6–7 câu mô tả gia đình kết hợp There are, have/has, sở hữu cách ('s) và tính từ.",
                        "estimated_minutes": 20,
                        "content": {
                            "learning_objectives": [
                                "Viết đoạn văn ngắn có câu mở đầu, phần thân mô tả từng thành viên và câu kết cảm xúc.",
                                "Tổng hợp toàn bộ ngữ pháp Chương 1–2 (To Be, a/an, tuổi, have/has, 's).",
                            ],
                            "introduction": "Đây là bài viết hoàn chỉnh khép lại Chương 2. Hãy áp dụng đúng bố cục 3 phần để bài viết tiếng Anh A1 của bạn rõ ràng, mạch lạc như một đoạn văn thực thụ.",
                            "writing": {
                                "objective": "Viết đoạn văn 6–7 câu giới thiệu gia đình bạn (số thành viên, tên, tuổi, nghề nghiệp và tính cách).",
                                "prompt": "Viết đoạn văn 6–7 câu với chủ đề 'My Family' giới thiệu ít nhất 3 thành viên trong gia đình bạn.",
                                "instructions": "Sử dụng: 'There are... people in my family', ít nhất 1 câu với 'have/has', 1 sở hữu cách ('s) và 2 tính từ miêu tả.",
                                "structure": [
                                    "Mở đoạn (1 câu): There are [number] people in my family.",
                                    "Thân đoạn (4–5 câu): Giới thiệu bố, mẹ và anh/chị/em (tên, tuổi, nghề nghiệp, tính cách).",
                                    "Kết đoạn (1 câu): I love my family very much! / We are a happy family.",
                                ],
                                "key_language": [
                                    "There are ... people in my family.",
                                    "My father's / mother's name is ...",
                                    "He/She is ... years old and is a/an ...",
                                    "kind, funny, friendly, tall, warm",
                                ],
                                "sample_answer": "There are four people in my family: my parents, my younger sister, and me. My father's name is Tuan. He is forty-eight years old, and he is an engineer. My mother is forty-five, and she is a kind teacher. I have one younger sister named Vy. She is twelve years old, and she is very funny. We are a happy family!",
                                "rubric": [
                                    "Đủ 6–7 câu theo bố cục Mở – Thân – Kết.",
                                    "Dùng đúng To Be, have/has và ít nhất 1 sở hữu cách ('s).",
                                    "Chính tả số tuổi và mạo từ a/an chính xác.",
                                ],
                            },
                            "guided_practice": {
                                "title": "Kiểm tra sự đa dạng câu trong đoạn văn",
                                "steps": [
                                    "Tránh lặp mọi câu bằng 'My father is... My mother is... My sister is...'.",
                                    "Xen kẽ 'My father's name is...', 'I have...', 'She is...' để câu tự nhiên hơn.",
                                ],
                                "worked_example": "Thay 'My sister is Vy' bằng 'I have one younger sister named Vy.'",
                            },
                            "independent_practice": {
                                "title": "Viết đoạn văn My Family của bạn",
                                "task": "Viết 6–7 câu về gia đình bạn vào khung Luyện viết và tự chấm điểm theo 3 tiêu chí rubric.",
                                "self_check": [
                                    "Bạn đã dùng đúng 'There are' (số nhiều) thay vì 'There is' chưa?",
                                    "Có câu nào quên động từ 'is/are/have/has' không?",
                                ],
                            },
                            "summary": [
                                "Một đoạn văn A1 tốt luôn có 3 phần: Câu mở đầu + Chi tiết từng thành viên + Câu kết cảm xúc.",
                                "Xen kẽ To Be, There are, have/has và sở hữu cách giúp văn phong tự nhiên hơn.",
                            ],
                            "knowledge_connection": {
                                "previous": "Tổng hợp trọn vẹn Unit 4 và toàn bộ Chương 1–2.",
                                "next": "Chương 3 (Unit 5) bắt đầu với Động từ hành động và thì Hiện tại đơn cho thói quen hằng ngày.",
                            },
                        },
                        "exercises": [
                            _mcq(
                                "Câu mở đầu nào đúng chuẩn để nói gia đình có 4 người?",
                                [
                                    "There are four people in my family.",
                                    "There is four people in my family.",
                                    "Have four people in my family.",
                                    "My family have four peoples.",
                                ],
                                "There are four people in my family.",
                                "'four people' là số nhiều nên dùng 'There are'. Lưu ý 'people' đã là số nhiều, không thêm -s.",
                                "grammar_practice",
                            ),
                            _order(
                                "Sắp xếp thành câu hoàn chỉnh về mẹ:",
                                ["My", "mother", "is", "a", "very", "kind", "teacher."],
                                "Tính từ 'kind' đứng trước danh từ 'teacher' và sau trạng từ chỉ mức độ 'very'.",
                            ),
                            _fill(
                                "Điền 1 động từ phù hợp (have/has/is/are): 'My sister ____ twenty years old and ____ a small cat.' (2 từ cách nhau 1 dấu cách)",
                                ["is has"],
                                "Nói tuổi dùng To Be ('is'), nói sở hữu thú cưng dùng 'has' (chủ ngữ số ít My sister).",
                                "2 động từ (To Be và have/has), cách nhau 1 dấu cách",
                            ),
                        ],
                    },
                ],
                "unit_assessment": [
                    _mcq(
                        "Chọn câu đúng ngữ pháp với 'doesn't':",
                        [
                            "Lan doesn't have an older brother.",
                            "Lan doesn't has an older brother.",
                            "Lan don't have an older brother.",
                            "Lan not have an older brother.",
                        ],
                        "Lan doesn't have an older brother.",
                        "Chủ ngữ số ít Lan -> doesn't + động từ nguyên mẫu 'have'.",
                        "grammar_practice",
                        15,
                    ),
                    _mcq(
                        "Cách viết sở hữu cách nào đúng cho 'ngôi nhà của bố mẹ tôi'?",
                        ["my parents' house", "my parent's house", "the house of my parents's", "my parents house"],
                        "my parents' house",
                        "'parents' là danh từ số nhiều kết thúc sẵn bằng -s nên chỉ thêm dấu nháy đơn (') ở cuối.",
                        "grammar_practice",
                        15,
                    ),
                    _fill(
                        "Điền 1 từ để hoàn thành câu: 'My uncle's son is my ____.'",
                        ["cousin"],
                        "Con trai của chú/bác là anh/em họ -> 'cousin'.",
                        "Danh từ chỉ anh chị em họ",
                        15,
                    ),
                ],
            },
        ],
        "chapter_assessment": [
            _mcq(
                "Chọn câu đúng với giới từ thời gian:",
                [
                    "We visit our grandparents on Sunday at 10:00 a.m.",
                    "We visit our grandparents in Sunday at 10:00 a.m.",
                    "We visit our grandparents on Sunday in 10:00 a.m.",
                    "We visit our grandparents at Sunday on 10:00 a.m.",
                ],
                "We visit our grandparents on Sunday at 10:00 a.m.",
                "Thứ dùng 'on' (on Sunday), giờ cụ thể dùng 'at' (at 10:00 a.m.).",
                "grammar_practice",
                15,
            ),
            _mcq(
                "Trong câu 'Minh's sister is fifteen', dấu 's là gì?",
                ["Sở hữu cách (chị/em gái của Minh)", "Dạng viết tắt của động từ 'is'", "Dạng viết tắt của động từ 'has'", "Dạng danh từ số nhiều của Minh"],
                "Sở hữu cách (chị/em gái của Minh)",
                "'Minh's' đứng trước danh từ 'sister' biểu thị mối quan hệ sở hữu.",
                "grammar_practice",
                15,
            ),
            _fill(
                "Điền 1 từ thích hợp: 'It is 7:30. It is ____ past seven.'",
                ["half"],
                "30 phút (giờ rưỡi) đọc là 'half past'.",
                "4 chữ cái",
                15,
            ),
            _order(
                "Sắp xếp thành câu hỏi về anh chị em:",
                ["Do", "you", "have", "any", "brothers", "or", "sisters?"],
                "Câu hỏi Yes/No với động từ thường 'have' dùng trợ động từ 'Do' ở đầu câu.",
                15,
            ),
        ],
    },
]
