"""Bài 4 kỹ năng. Thêm bài: thêm một mục vào danh sách của khoá học."""
from app.services.content import q


def item(id, title, lines, questions):
    return {"id": id, "title": title, "lines": lines, "questions": questions}


def task(id, kind, prompt, minimum, required):
    return {"id": id, "kind": kind, "prompt": prompt, "minimum": minimum, "required": required}


SKILLS = {
    ("en", "CEFR", "A1"): {
        "listening": [item("lunch", "Bữa trưa", ["What do you eat for lunch?", "I eat rice and fish.", "Do you drink milk?", "No, I drink water."], [
            q("choice", "Người thứ hai ăn gì vào bữa trưa?", "Cơm và cá", "I eat rice and fish.", ["Bánh mì", "Cơm và cá", "Mì"]),
            q("fill", "No, I drink ___.", "water", "Người đó uống nước, không uống sữa.")])],
        "reading": [item("family", "My family", ["My name is Lan.", "My mother is a nurse.", "I have one brother.", "We eat rice at home."], [
            q("choice", "Mẹ của Lan làm nghề gì?", "Y tá", "nurse là y tá.", ["Giáo viên", "Y tá", "Đầu bếp"]),
            q("fill", "Lan has one ___.", "brother", "I have one brother.")])],
        "writing": [task("sentence", "Câu", "Viết một câu về mẹ của bạn.", 4, ["mother"]),
                    task("paragraph", "Đoạn văn", "Giới thiệu gia đình và món bạn ăn (ít nhất 20 từ).", 20, ["eat"])],
    },
    ("en", "CEFR", "A2"): {
        "listening": [item("station", "At the station", ["Excuse me, when does the train arrive?", "It arrives at ten thirty.", "Where can I buy a ticket?", "At the desk near the entrance."], [
            q("choice", "Tàu đến lúc mấy giờ?", "10:30", "It arrives at ten thirty.", ["9:30", "10:30", "11:00"]),
            q("fill", "Where can I buy a ___?", "ticket", "Người hỏi muốn mua vé.")])],
        "reading": [item("trip", "A weekend trip", ["Last Saturday, Minh went to Da Lat by bus.", "He stayed at a quiet hotel near the lake.", "His luggage was light, so he walked everywhere."], [
            q("choice", "Minh đi Đà Lạt bằng phương tiện gì?", "Xe buýt", "went to Da Lat by bus.", ["Tàu hỏa", "Xe buýt", "Máy bay"]),
            q("fill", "He stayed at a quiet ___ near the lake.", "hotel", "stayed at a quiet hotel.")])],
        "writing": [task("sentence", "Câu", "Viết một câu kể về chuyến đi có dùng từ hotel.", 5, ["hotel"]),
                    task("paragraph", "Đoạn văn", "Kể lại một chuyến đi gần đây của bạn (ít nhất 25 từ).", 25, ["ticket"])],
    },
    ("en", "CEFR", "B1"): {
        "listening": [item("meeting", "Project update", ["Have you prepared the slides for Friday?", "Yes, my colleague and I finished them yesterday.", "Great, we are right on schedule for the deadline."], [
            q("choice", "Họ hoàn thành slide khi nào?", "Hôm qua", "finished them yesterday.", ["Hôm nay", "Hôm qua", "Thứ Sáu"]),
            q("fill", "We are right on ___ for the deadline.", "schedule", "on schedule nghĩa là đúng tiến độ.")])],
        "reading": [item("habit", "Improving at work", ["Linh has worked at a tech company since 2023.", "Every morning she reviews her schedule before talking with colleagues.", "This habit helped her improve her focus and meet every deadline."], [
            q("choice", "Linh làm việc tại công ty công nghệ từ năm nào?", "2023", "since 2023.", ["2021", "2023", "2025"]),
            q("fill", "This habit helped her ___ her focus.", "improve", "helped her improve her focus.")])],
        "writing": [task("sentence", "Câu", "Viết một câu về công việc có dùng từ deadline.", 6, ["deadline"]),
                    task("paragraph", "Đoạn văn", "Mô tả cách bạn quản lý lịch trình học tập hoặc làm việc (ít nhất 30 từ).", 30, ["schedule"])],
    },
    ("ja", "JLPT", "N5"): {
        "listening": [item("intro", "Làm quen", ["学生ですか。", "はい、学生です。", "先生は日本人ですか。", "はい、日本人です。"], [
            q("choice", "Người trả lời là ai?", "Sinh viên", "はい、学生です。", ["Giáo viên", "Sinh viên", "Bác sĩ"]),
            q("fill", "先生は ___ です。", ["日本人", "にほんじん"], "Giáo viên là người Nhật.")])],
        "reading": [item("self", "自己紹介", ["私は学生です。", "これは私の本です。", "毎日、水を飲みます。"], [
            q("choice", "Người viết là ai?", "Sinh viên", "私は学生です。", ["Sinh viên", "Giáo viên", "Nhân viên"]),
            q("fill", "毎日、___ を飲みます。", ["水", "みず"], "Uống nước mỗi ngày.")])],
        "writing": [task("sentence", "Câu", "Viết một câu nói bạn là sinh viên.", 5, ["です"]),
                    task("paragraph", "Đoạn văn", "Tự giới thiệu (ít nhất 20 ký tự).", 20, ["私", "です"])],
    },
    ("ja", "JLPT", "N4"): {
        "listening": [item("train", "Đi tàu điện", ["すみません、切符はどこで買いますか。", "駅の入り口の機械で買えます。", "電車は何時に来ますか。", "十時に来ます。"], [
            q("choice", "Tàu điện đến lúc mấy giờ?", "10 giờ", "十時に来ます。", ["9 giờ", "10 giờ", "11 giờ"]),
            q("fill", "___ はどこで買いますか。", ["切符", "きっぷ"], "Người nói hỏi chỗ mua vé.")])],
        "reading": [item("plan", "週末の計画", ["土曜日に友達と約束があります。", "電車で京都へ旅行したいです。", "駅で切符を買います。"], [
            q("choice", "Người viết muốn đi đâu cùng bạn?", "Kyoto", "京都へ旅行したいです。", ["Tokyo", "Kyoto", "Osaka"]),
            q("fill", "土曜日に友達と ___ があります。", ["約束", "やくそく"], "Có hẹn với bạn vào thứ Bảy.")])],
        "writing": [task("sentence", "Câu", "Viết một câu về nơi bạn muốn đi du lịch.", 6, ["たい"]),
                    task("paragraph", "Đoạn văn", "Viết kế hoạch cuối tuần của bạn (ít nhất 25 ký tự).", 25, ["駅", "です"])],
    },
    ("zh", "HSK 2.0", "HSK 1"): {
        "listening": [item("drink", "Uống gì", ["你喝什么？", "我喝水。", "你是老师吗？", "不是，我是学生。"], [
            q("choice", "Người thứ hai uống gì?", "Nước", "我喝水。", ["Trà", "Nước", "Sữa"]),
            q("fill", "不是，我是 ___。", "学生", "Người đó là sinh viên.")])],
        "reading": [item("me", "我的书", ["我是学生。", "这是我的书。", "我的老师很好。"], [
            q("choice", "Quyển sách là của ai?", "Của người viết", "这是我的书。", ["Của giáo viên", "Của người viết", "Của bạn bè"]),
            q("fill", "我的 ___ 很好。", "老师", "Giáo viên của tôi rất tốt.")])],
        "writing": [task("sentence", "Câu", "Viết một câu nói bạn là sinh viên.", 4, ["是"]),
                    task("paragraph", "Đoạn văn", "Tự giới thiệu (ít nhất 15 ký tự).", 15, ["我", "是"])],
    },
    ("zh", "HSK 2.0", "HSK 2"): {
        "listening": [item("weather", "Thời tiết hôm nay", ["今天天气怎么样？", "今天天气很好，不冷也不热。", "你准备做什么？", "我准备去公园运动。"], [
            q("choice", "Người thứ hai chuẩn bị làm gì?", "Tập thể thao ở công viên", "我准备去公园运动。", ["Đi mua sắm", "Tập thể thao ở công viên", "Ở nhà đọc sách"]),
            q("fill", "今天 ___ 很好。", "天气", "Thời tiết hôm nay rất đẹp.")])],
        "reading": [item("travel", "准备旅游", ["下个月我准备去上海旅游。", "我已经买了便宜的火车票。", "每天我都在家运动，准备走很多路。"], [
            q("choice", "Người viết định đi đâu tháng sau?", "Thượng Hải", "去上海旅游。", ["Bắc Kinh", "Thượng Hải", "Quảng Châu"]),
            q("fill", "我买了 ___ 的火车票。", "便宜", "Đã mua vé tàu giá rẻ.")])],
        "writing": [task("sentence", "Câu", "Viết một câu về thời tiết hôm nay.", 5, ["天气"]),
                    task("paragraph", "Đoạn văn", "Kể về kế hoạch du lịch hoặc tập thể thao của bạn (ít nhất 20 ký tự).", 20, ["准备"])],
    },
}
