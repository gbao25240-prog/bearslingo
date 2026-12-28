from app.services.content import COURSES
from tests.test_auth import clean, login, signed_in  # noqa: F401

API = "/api/v1"


def learner(email="a@example.com", language="en", framework="CEFR", level="A1"):
    c = signed_in(email)
    c.put(f"{API}/learning/{language}", json={"framework": framework, "level": level, "daily_minutes": 10})
    return c


def answers(key):
    out = []
    for x in COURSES[key]["grammar"]["questions"]:
        a = x["answer"]
        out.append("|".join(a) if x["type"] == "match" else a[0] if isinstance(a, list) else a)
    return out


def test_review_favorite_persist_and_isolation():
    a, b = learner(), learner("b@example.com")
    url = f"{API}/study/words/en:water"
    assert len(a.get(f"{API}/study/en").json()["words"]) == 5
    assert a.post(f"{url}/review", json={"rating": "good"}).status_code == 200
    assert a.put(f"{url}/favorite", json={"favorite": True}).status_code == 200
    a.post(f"{API}/auth/logout")
    assert a.get(f"{API}/study/en").status_code == 401
    login(a)
    word = a.get(f"{API}/study/en").json()["words"][2]
    assert word["favorite"] and not word["due"]
    assert a.get(f"{API}/study/progress").json()["languages"][0]["words"] == 1
    other = b.get(f"{API}/study/en").json()["words"][2]
    assert other["due"] and not other["favorite"]
    assert b.get(f"{API}/study/progress").json()["history"] == []
    assert a.post(f"{API}/study/words/ja:水/review", json={"rating": "good"}).status_code == 404


def test_every_course_quiz_grades_all_types():
    for i, key in enumerate(COURSES):
        language, framework, level = key
        c = learner(f"u{i}@example.com", language, framework, level)
        url = f"{API}/study/{language}"
        shown = c.get(url).json()["grammar"]
        assert "answer" not in shown["questions"][0] and not shown["completed"]
        wrong = c.post(f"{url}/quiz", json={"answers": ["x"] * 5}).json()
        right = c.post(f"{url}/quiz", json={"answers": answers(key)}).json()
        assert wrong["score"] == 0 and right["score"] == right["total"] == 5
        assert c.get(url).json()["grammar"]["completed"]
        assert c.post(f"{url}/quiz", json={"answers": []}).status_code == 422


def test_level_without_content_is_empty():
    assert learner(level="C2").get(f"{API}/study/en").json()["words"] == []
