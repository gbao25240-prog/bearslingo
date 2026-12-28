from datetime import date, timedelta

from sqlalchemy import select, update

from app.db.session import SessionLocal
from app.models.analytics import StudyDay
from app.models.user import now
from app.services.analytics import skill_summary, streaks
from tests.test_auth import clean, signed_in  # noqa: F401
from tests.test_study import API, answers, learner

URL = f"{API}/analytics"


def test_streaks_and_skill_thresholds():
    today = date(2026, 3, 10)
    days = {today - timedelta(days=n) for n in (1, 2, 5, 6, 7)}
    assert streaks(days, today) == (2, 3)
    assert streaks(set(), today) == (0, 0)
    summary = skill_summary([{"skill": "reading", "score": 3, "total": 5}, {"skill": "writing", "score": 4, "total": 4}])
    assert summary["reading"] == {"accuracy": 60, "questions": 5, "status": "weak"}
    assert summary["writing"]["status"] == "insufficient"


def test_empty_validation_and_auth():
    c = signed_in()
    data = c.get(URL).json()
    assert data["accuracy"] is None and data["streak"] == 0 and data["usual_time"] is None
    assert data["recommendations"][0]["link"] == "/dashboard" and len(data["daily"]) == 28
    assert c.get(f"{URL}?tz=9999").status_code == 422
    assert c.post(f"{URL}/ping", json={"tz": 0, "seconds": 999}).status_code == 422
    c.post(f"{API}/auth/logout")
    assert c.get(URL).status_code == 401 and c.post(f"{URL}/ping", json={"tz": 0}).status_code == 401


def test_time_is_measured_by_server():
    c = signed_in()

    def ping_after(seconds):
        with SessionLocal.begin() as db:
            db.execute(update(StudyDay).values(last_ping=now() - timedelta(seconds=seconds)))
        c.post(f"{URL}/ping", json={"tz": 0})
        with SessionLocal() as db:
            return db.scalar(select(StudyDay.seconds))

    c.post(f"{URL}/ping", json={"tz": 0})
    assert ping_after(30) == 30
    assert ping_after(3600) == 30


def test_real_records_and_isolation():
    a, b = learner(), learner("b@example.com")
    a.post(f"{API}/study/en/quiz", json={"answers": answers(("en", "CEFR", "A1"))})
    a.post(f"{API}/study/words/en:water/review", json={"rating": "good"})
    data = a.get(f"{URL}?tz=420").json()
    assert (data["accuracy"], data["words"], data["streak"]) == (100, 1, 1)
    assert data["skills"]["grammar"]["status"] == "strong" and data["daily"][-1]["activities"] == 2
    assert len(data["history"]) == 2
    other = b.get(URL).json()
    assert other["history"] == [] and other["words"] == 0
