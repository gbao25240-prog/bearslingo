"""Danh mục ngôn ngữ và khung chương trình. Thêm ngôn ngữ: thêm một mục vào LANGUAGES."""
CEFR = ["A1", "A2", "B1", "B2", "C1", "C2"]
HSK = [f"HSK {n}" for n in range(1, 10)]

LANGUAGES = {
    "en": ("Tiếng Anh", {"CEFR": CEFR}),
    "zh": ("Tiếng Trung", {"HSK 2.0": HSK[:6], "HSK 3.0": HSK}),
    "ja": ("Tiếng Nhật", {"JLPT": ["N5", "N4", "N3", "N2", "N1"]}),
    "ko": ("Tiếng Hàn", {"TOPIK": [f"TOPIK {n}" for n in range(1, 7)]}),
    "fr": ("Tiếng Pháp", {"CEFR (DELF/DALF)": CEFR}),
    "de": ("Tiếng Đức", {"CEFR": CEFR}),
    "es": ("Tiếng Tây Ban Nha", {"CEFR (DELE)": CEFR}),
}
TOPICS = {"daily": "Đời sống hằng ngày", "work": "Học tập và công việc", "culture": "Văn hoá và xã hội"}
UNITS = {"1": "Làm quen", "2": "Vận dụng"}
LESSONS = {"vocab": "Từ vựng", "grammar": "Ngữ pháp", "practice": "Thực hành"}


def lesson_keys(language: str, framework: str, level: str) -> list[str]:
    """Danh sách bài theo đúng thứ tự học."""
    return [f"{language}|{framework}|{level}|{t}|{u}|{x}" for t in TOPICS for u in UNITS for x in LESSONS]
