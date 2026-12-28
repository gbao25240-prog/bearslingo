"""Ngân hàng câu hỏi. Mỗi dòng: kỹ năng, bậc, đề, đáp án đúng, nhiễu 1, nhiễu 2, giải thích, lời đọc (bài nghe)."""

import random

SKILLS = ["vocabulary", "grammar", "reading", "listening"]
PER_SKILL = 3

_EN = [
    ("vocabulary", 0, "“cat” nghĩa là gì?", "con mèo", "con chó", "con cá", "cat là con mèo."),
    ("vocabulary", 0, "Which one do you drink?", "milk", "bread", "chair", "milk (sữa) là đồ uống."),
    ("vocabulary", 1, "You buy medicine at a ___.", "pharmacy", "library", "bakery", "pharmacy là hiệu thuốc."),
    ("vocabulary", 1, "The opposite of “cheap” is ___.", "expensive", "heavy", "early", "Trái nghĩa của rẻ là đắt."),
    ("vocabulary", 2, "We had to ___ the meeting until Friday because the boss was ill.", "postpone", "invite", "borrow", "postpone là hoãn lại."),
    ("vocabulary", 2, "She is very ___: she always arrives on time.", "punctual", "generous", "curious", "punctual là đúng giờ."),
    ("grammar", 0, "He ___ a doctor.", "is", "are", "am", "He đi với is."),
    ("grammar", 0, "I ___ two sisters.", "have", "has", "having", "I đi với have."),
    ("grammar", 1, "Yesterday we ___ to the park.", "went", "go", "gone", "Quá khứ của go là went."),
    ("grammar", 1, "This bag is ___ than that one.", "cheaper", "cheap", "cheapest", "So sánh hơn đi với than."),
    ("grammar", 2, "I have lived here ___ 2019.", "since", "for", "from", "since đi với mốc thời gian."),
    ("grammar", 2, "If it rains tomorrow, we ___ at home.", "will stay", "stayed", "would have stayed", "Câu điều kiện loại 1."),
    ("reading", 0, "“Tom is ten. He has a dog.” What pet does Tom have?", "A dog", "A cat", "A bird", "He has a dog."),
    ("reading", 0, "“The shop opens at nine.” When does it open?", "At 9", "At 7", "At 10", "nine là 9."),
    ("reading", 1, "“Mai missed the bus, so she walked to school.” How did she get there?", "On foot", "By bus", "By bike", "walked là đi bộ."),
    ("reading", 1, "“The museum is closed on Mondays but open at weekends.” When can’t you visit?", "Monday", "Saturday", "Sunday", "closed on Mondays."),
    ("reading", 2, "“Although the film received poor reviews, the cinema was full every night.”", "Many people watched it despite bad reviews", "Critics loved the film", "Nobody went to see it", "Although chỉ sự tương phản."),
    ("reading", 2, "“Nam used to drive to work, but now he cycles to save money.”", "He no longer usually drives", "He still drives every day", "He cannot ride a bike", "used to nói thói quen đã bỏ."),
    ("listening", 0, "Where is Anna from?", "Canada", "Japan", "France", "I am from Canada.", "My name is Anna. I am from Canada."),
    ("listening", 0, "How many books?", "Three", "Two", "Thirteen", "three là 3.", "I have three books."),
    ("listening", 1, "What time does the train leave?", "6:30", "5:30", "7:30", "half past six là 6:30.", "The train to London leaves at half past six."),
    ("listening", 1, "What drink does the speaker order?", "Orange juice", "Coffee", "Water", "an orange juice.", "I'd like a chicken sandwich and an orange juice, please."),
    ("listening", 2, "How did the speaker travel?", "In a neighbour’s car", "By bus", "On foot", "offered me a lift là cho đi nhờ xe.", "I was going to take the bus, but my neighbour offered me a lift."),
    ("listening", 2, "What does the speaker want?", "Order more paper", "Repair the printer", "Print on Monday", "run out of là hết.", "We've run out of printer paper. Could you order some before Monday?"),
]

BANKS = {"en": {"framework": "CEFR", "levels": ["A1", "A2", "B1"], "questions": {
    f"en{i}": {"skill": r[0], "level": r[1], "prompt": r[2], "options": list(r[3:6]), "why": r[6], "audio": r[7] if len(r) > 7 else ""}
    for i, r in enumerate(_EN)}}}


def next_question(bank: dict, answers: list[dict]) -> str | None:
    """Mỗi kỹ năng bắt đầu ở bậc giữa; đúng thì tăng bậc, sai thì giảm."""
    if len(answers) >= len(SKILLS) * PER_SKILL:
        return None
    skill = SKILLS[len(answers) // PER_SKILL]
    level = 1
    for a in answers:
        if bank["questions"][a["q"]]["skill"] == skill:
            level = max(0, min(2, level + (1 if a["ok"] else -1)))
    used = {a["q"] for a in answers}
    pool = [(abs(x["level"] - level), i) for i, x in bank["questions"].items() if x["skill"] == skill and i not in used]
    best = min(distance for distance, _ in pool)
    return random.choice([i for distance, i in pool if distance == best])


def estimate(bank: dict, answers: list[dict]) -> dict:
    """Đạt một bậc khi số câu đúng ở bậc đó nhiều hơn số câu sai. -1 là chưa đạt bậc thấp nhất."""
    skills = {}
    for skill in SKILLS:
        mine = [(bank["questions"][a["q"]]["level"], a["ok"]) for a in answers if bank["questions"][a["q"]]["skill"] == skill]
        passed = [lv for lv in range(3) if sum(1 if ok else -1 for level, ok in mine if level == lv) > 0]
        skills[skill] = {"level": max(passed, default=-1), "correct": sum(ok for _, ok in mine), "total": len(mine)}
    return {"skills": skills, "overall": sorted(s["level"] for s in skills.values())[1]}
