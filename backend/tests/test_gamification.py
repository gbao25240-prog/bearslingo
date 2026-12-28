"""Comprehensive PostgreSQL tests for BEARLINGO Part 12 – Gamification & Achievements."""

from datetime import date

from fastapi.testclient import TestClient

from app.db.session import SessionLocal
from app.main import app
from app.services import gamification as gam_svc
from app.services.catalog import lesson_keys
from app.services.gamification import (
    award_xp,
    calculate_level_progress,
    update_streak,
)
from tests.test_auth import clean, signed_in  # noqa: F401
from tests.test_study import API, answers, learner

URL = f"{API}/gamification"


def test_level_formula_and_multi_level_jump():
    assert calculate_level_progress(0)["level"] == 1
    assert calculate_level_progress(99)["level"] == 1
    assert calculate_level_progress(100)["level"] == 2
    assert calculate_level_progress(250)["level"] == 3
    # Multi-level jump from 0 -> 500 XP reaches Level 4 cleanly
    lv4 = calculate_level_progress(500)
    assert lv4["level"] == 4 and lv4["xp_in_current_level"] == 50 and lv4["xp_for_next_level"] == 250


def test_gamification_requires_auth_and_blocks_client_tampering():
    anon = TestClient(app)
    assert anon.get(f"{URL}/summary").status_code == 401
    assert anon.get(f"{URL}/achievements").status_code == 401
    assert anon.get(f"{URL}/challenges").status_code == 401
    assert anon.get(f"{URL}/xp-history").status_code == 401
    assert anon.get(f"{URL}/leaderboard").status_code == 401
    assert anon.put(f"{URL}/privacy", json={"leaderboard_visible": False}).status_code == 401

    c = signed_in("tamper@example.com")
    # Extra fields like total_xp or level are rejected by Strict schema
    assert c.put(f"{URL}/privacy", json={"leaderboard_visible": False, "total_xp": 99999}).status_code == 422


def test_xp_idempotency_anti_farm_challenges_and_achievements():
    c = learner("hero@example.com", "en", "CEFR", "A1")

    # Viewing pages or failing a quiz awards 0 XP and 0 streak
    c.get(f"{API}/learning/en/path")
    c.get(f"{API}/study/en")
    c.post(f"{API}/study/en/quiz", json={"answers": ["wrong"] * 5})
    s0 = c.get(f"{URL}/summary").json()
    assert s0["total_xp"] == 0 and s0["current_streak"] == 0

    # Complete first lesson -> 40 (lesson) + 30 (daily_lesson) + 25 (first_step) = 95 XP
    first = lesson_keys("en", "CEFR", "A1")[0]
    assert c.post(f"{API}/learning/en/complete", json={"lesson_key": first}).status_code == 200
    s1 = c.get(f"{URL}/summary").json()
    assert s1["total_xp"] == 95 and s1["current_streak"] == 1 and s1["challenges_completed"] == 1

    # Duplicate completion call must NOT award duplicate XP
    assert c.post(f"{API}/learning/en/complete", json={"lesson_key": first}).status_code == 200
    assert c.get(f"{URL}/summary").json()["total_xp"] == 95

    # Review same word twice in same day -> anti-farm idempotency awards XP only once
    c.post(f"{API}/study/words/en:mother/review", json={"rating": "good"})
    xp_after_one = c.get(f"{URL}/summary").json()["total_xp"]
    c.post(f"{API}/study/words/en:mother/review", json={"rating": "good"})
    assert c.get(f"{URL}/summary").json()["total_xp"] == xp_after_one

    # Pass quiz 100% + listening 100% + reading 100% -> unlocks perfect_practice, listening_beginner, reading_beginner
    c.post(f"{API}/study/en/quiz", json={"answers": answers(("en", "CEFR", "A1"))})
    c.post(f"{API}/skills/en/listening/lunch", json={"answers": ["Cơm và cá", "water"]})
    c.post(f"{API}/skills/en/reading/family", json={"answers": ["Y tá", "brother"]})

    ach = c.get(f"{URL}/achievements").json()
    unlocked_codes = {x["code"] for x in ach["items"] if x["unlocked"]}
    assert {"first_step", "vocabulary_starter", "perfect_practice", "listening_beginner", "reading_beginner"}.issubset(
        unlocked_codes
    )

    # XP history records every transaction cleanly
    hist = c.get(f"{URL}/xp-history").json()
    assert hist["total"] >= 6
    assert sum(tx["amount"] for tx in hist["items"]) <= c.get(f"{URL}/summary").json()["total_xp"]


def test_streak_timezone_safety_and_longest_record():
    c = signed_in("streak@example.com")
    uid = c.get(f"{API}/users/me").json()["id"]

    with SessionLocal() as db:
        assert update_streak(db, user_id=uid, local_day=date(2026, 12, 20)) == (1, 1)
        # Same day does not double-count
        assert update_streak(db, user_id=uid, local_day=date(2026, 12, 20)) == (1, 1)
        # Consecutive days increment streak
        assert update_streak(db, user_id=uid, local_day=date(2026, 12, 21)) == (2, 2)
        assert update_streak(db, user_id=uid, local_day=date(2026, 12, 22)) == (3, 3)
        # Switching to western timezone (earlier local date) preserves streak safely
        assert update_streak(db, user_id=uid, local_day=date(2026, 12, 21)) == (3, 3)
        # Gap of 2 days resets current streak to 1 while keeping longest_streak=3
        assert update_streak(db, user_id=uid, local_day=date(2026, 12, 25)) == (1, 3)
        db.commit()


def test_leaderboard_ranking_pagination_and_privacy_isolation():
    a, b = learner("alice@example.com"), learner("bob@example.com")
    uid_a = a.get(f"{API}/users/me").json()["id"]
    uid_b = b.get(f"{API}/users/me").json()["id"]

    with SessionLocal() as db:
        award_xp(db, user_id=uid_a, source="adjustment", amount=300, idempotency_key="seed:a", description="Seed A")
        award_xp(db, user_id=uid_b, source="adjustment", amount=120, idempotency_key="seed:b", description="Seed B")
        db.commit()

    board = a.get(f"{URL}/leaderboard?limit=10&offset=0")
    assert board.status_code == 200
    # Privacy: emails must NEVER leak in leaderboard response
    assert "alice@example.com" not in board.text and "bob@example.com" not in board.text
    data = board.json()
    assert data["current_user_rank"] == 1
    assert data["items"][0]["total_xp"] == 300 and data["items"][0]["is_current_user"] is True
    assert data["items"][1]["total_xp"] == 120

    # Alice hides herself from leaderboard
    assert a.put(f"{URL}/privacy", json={"leaderboard_visible": False}).status_code == 200
    hidden_board = a.get(f"{URL}/leaderboard").json()
    assert hidden_board["current_user_visible"] is False
    assert hidden_board["current_user_rank"] is None
    assert len(hidden_board["items"]) == 1
    assert b.get(f"{URL}/leaderboard").json()["current_user_rank"] == 1


def test_gamification_failure_never_breaks_primary_learning(monkeypatch):
    c = learner("resilient@example.com", "en", "CEFR", "A1")

    def boom(*_args, **_kwargs):
        raise RuntimeError("Simulated gamification failure")

    monkeypatch.setattr(gam_svc, "award_xp", boom)
    first = lesson_keys("en", "CEFR", "A1")[0]
    assert c.post(f"{API}/learning/en/complete", json={"lesson_key": first}).status_code == 200
    path = c.get(f"{API}/learning/en/path").json()
    assert path["completed"] == 1
