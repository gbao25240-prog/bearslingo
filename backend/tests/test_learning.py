from fastapi.testclient import TestClient

from app.main import app
from tests.test_auth import clean, login, signed_in  # noqa: F401

API = "/api/v1"
CHOICE = {"framework": "JLPT", "level": "N5", "daily_minutes": 20, "goal": "Đọc truyện"}


def path(c, lang="ja"):
    return c.get(f"{API}/learning/{lang}/path")


def finish(c, key):
    return c.post(f"{API}/learning/ja/complete", json={"lesson_key": key})


def test_choose_validate_and_multiple_languages():
    c = signed_in()
    assert len(c.get(f"{API}/languages").json()) == 7
    assert c.get(f"{API}/learning").json() == []
    assert c.put(f"{API}/learning/ja", json=CHOICE).status_code == 200
    assert c.put(f"{API}/learning/zh", json={**CHOICE, "framework": "HSK 3.0", "level": "HSK 9"}).status_code == 200
    for bad in ({"level": "A1"}, {"framework": "CEFR"}, {"daily_minutes": 0}, {"user_id": 1}):
        assert c.put(f"{API}/learning/ja", json={**CHOICE, **bad}).status_code == 422
    assert [x["language"] for x in c.get(f"{API}/learning").json()] == ["zh", "ja"]


def test_unlock_order_and_persistence_after_relogin():
    c = signed_in()
    c.put(f"{API}/learning/ja", json=CHOICE)
    lessons = path(c).json()["lessons"]
    assert [x["status"] for x in lessons[:2]] == ["open", "locked"]
    assert finish(c, lessons[1]["key"]).status_code == 409
    assert finish(c, "fake").status_code == 404
    assert finish(c, lessons[0]["key"]).status_code == 200
    assert finish(c, lessons[0]["key"]).status_code == 200
    c.post(f"{API}/auth/logout")
    assert path(c).status_code == 401
    login(c)
    assert path(c).json()["completed"] == 1
    c.put(f"{API}/learning/ja", json={**CHOICE, "level": "N4"})
    assert path(c).json()["completed"] == 0
    c.put(f"{API}/learning/ja", json=CHOICE)
    assert path(c).json()["completed"] == 1


def test_accounts_are_isolated():
    a, b = signed_in(), signed_in("b@example.com")
    a.put(f"{API}/learning/ja", json=CHOICE)
    key = path(a).json()["lessons"][0]["key"]
    assert b.get(f"{API}/learning").json() == []
    assert path(b).status_code == 404 and finish(b, key).status_code == 404
    b.put(f"{API}/learning/ja", json=CHOICE)
    finish(b, key)
    assert path(a).json()["completed"] == 0
    assert TestClient(app).get(f"{API}/languages").status_code == 401
