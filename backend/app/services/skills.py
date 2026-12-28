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
}
