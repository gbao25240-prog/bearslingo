"""Production readiness, security headers, readiness probe, and full E2E journey tests."""

from fastapi.testclient import TestClient
from sqlalchemy import update

from app.db.session import SessionLocal
from app.main import app
from app.models.user import User
from app.services.catalog import lesson_keys
from tests.test_auth import clean, signed_in  # noqa: F401
from tests.test_study import API, answers


def test_security_headers_and_request_id():
    c = TestClient(app)
    r = c.get(f"{API}/health")
    assert r.status_code == 200
    assert r.headers.get("x-content-type-options") == "nosniff"
    assert r.headers.get("x-frame-options") == "DENY"
    assert r.headers.get("referrer-policy") == "strict-origin-when-cross-origin"
    assert "x-request-id" in r.headers


def test_readiness_probe_verifies_database():
    c = TestClient(app)
    r = c.get(f"{API}/ready")
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "ready" and body["database"] == "ok"


def test_end_to_end_learner_and_admin_journey():
    # 1. Register, verify, login
    c = signed_in("e2e@example.com")
    # 2. Enroll English A1
    assert c.put(f"{API}/learning/en", json={"framework": "CEFR", "level": "A1", "daily_minutes": 15, "goal": "Giao tiếp"}).status_code == 200
    # 3. Complete first lesson
    first_lesson = lesson_keys("en", "CEFR", "A1")[0]
    assert c.post(f"{API}/learning/en/complete", json={"lesson_key": first_lesson}).status_code == 200
    # 4. Review vocabulary + pass grammar quiz + listening + reading
    assert c.post(f"{API}/study/words/en:mother/review", json={"rating": "good"}).status_code == 200
    assert c.post(f"{API}/study/en/quiz", json={"answers": answers(("en", "CEFR", "A1"))}).json()["score"] == 5
    assert c.post(f"{API}/skills/en/listening/lunch", json={"answers": ["Cơm và cá", "water"]}).json()["score"] == 2
    assert c.post(f"{API}/skills/en/reading/family", json={"answers": ["Y tá", "brother"]}).json()["score"] == 2
    # 5. Analytics & Recommendations reflect real activity
    assert c.get(f"{API}/analytics?tz=420").json()["lessons"] == 1
    assert c.get(f"{API}/recommendations?language=en").json()["language"] == "en"
    # 6. Notifications & Weekly Summary reflect real activity
    assert c.get(f"{API}/notifications/unread-count").json()["unread_count"] >= 1
    assert c.get(f"{API}/notifications/weekly-summary").json()["lessons_completed"] == 1
    # 7. Gamification awards XP, streak, and achievements
    gam = c.get(f"{API}/gamification/summary").json()
    assert gam["total_xp"] > 0 and gam["current_streak"] == 1 and gam["achievements_unlocked"] >= 3
    # 8. Normal user blocked from Admin; promoted Admin accesses dashboard
    assert c.get(f"{API}/admin/dashboard").status_code == 403
    with SessionLocal.begin() as db:
        db.execute(update(User).where(User.email == "e2e@example.com").values(role="admin"))
    dash = c.get(f"{API}/admin/dashboard").json()
    assert dash["users"]["total"] == 1 and dash["learning"]["lessons_completed"] == 1
