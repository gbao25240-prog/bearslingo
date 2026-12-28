"""Pure analytics rules: everything here is computed from stored records."""
from datetime import date, timedelta

MIN_QUESTIONS = 5
WEAK, STRONG = 70, 80


def streaks(days: set[date], today: date) -> tuple[int, int]:
    longest = run = 0
    previous = None
    for d in sorted(days):
        run = run + 1 if previous and d - previous == timedelta(days=1) else 1
        longest, previous = max(longest, run), d
    cursor = today if today in days else today - timedelta(days=1)
    current = 0
    while cursor in days:
        current, cursor = current + 1, cursor - timedelta(days=1)
    return current, longest


def skill_summary(events: list[dict]) -> dict:
    out = {}
    for skill in ("vocabulary", "grammar", "listening", "reading", "writing"):
        mine = [e for e in events if e["skill"] == skill]
        total = sum(e["total"] for e in mine)
        accuracy = round(100 * sum(e["score"] for e in mine) / total) if total else None
        if total < MIN_QUESTIONS:
            status = "insufficient"
        else:
            status = "weak" if accuracy < WEAK else "strong" if accuracy >= STRONG else "fair"
        out[skill] = {"accuracy": accuracy, "questions": total, "status": status}
    return out


def recommend(skills: dict, due: int, minutes_today: int, goal: dict | None, placed: set[str]) -> list[dict]:
    def tip(title, reason, link):
        return {"title": title, "reason": reason, "link": link}

    if not goal:
        return [tip("Tạo lộ trình học", "Bạn chưa chọn ngôn ngữ và trình độ.", "/dashboard")]
    names = {"vocabulary": "từ vựng", "grammar": "ngữ pháp", "listening": "nghe", "reading": "đọc", "writing": "viết"}
    pages = {"vocabulary": "/study", "grammar": "/study"}
    tips = []
    if due:
        tips.append(tip(f"Ôn {due} từ đến hạn", "Lịch ôn ngắt quãng của các từ này đã tới.", "/study"))
    weak = sorted((s["accuracy"], k) for k, s in skills.items() if s["status"] == "weak")
    if weak:
        accuracy, skill = weak[0]
        tips.append(tip(f"Luyện thêm {names[skill]}", f"Độ chính xác {accuracy}%, dưới ngưỡng {WEAK}%.", pages.get(skill, "/skills")))
    missing = [k for k, s in skills.items() if s["status"] == "insufficient"]
    if missing:
        tips.append(tip(f"Làm thêm bài {names[missing[0]]}", f"Chưa đủ {MIN_QUESTIONS} câu để đánh giá.", pages.get(missing[0], "/skills")))
    if minutes_today < goal["daily_minutes"]:
        left = goal["daily_minutes"] - minutes_today
        why = f"Mục tiêu {goal['daily_minutes']} phút mỗi ngày" + (f" cho: {goal['goal']}" if goal["goal"] else "") + "."
        tips.append(tip(f"Học thêm {left} phút hôm nay", why, "/study"))
    if goal["language"] == "en" and "en" not in placed:
        tips.append(tip("Làm bài xếp lớp", "Bạn chưa có kết quả ước tính trình độ tiếng Anh.", "/placement"))
    return tips
