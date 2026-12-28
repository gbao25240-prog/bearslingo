"""Comprehensive PostgreSQL tests for BEARLINGO Part 11 – Notifications & Learning Reminders."""

from datetime import datetime, timezone

from fastapi.testclient import TestClient

from app.db.session import SessionLocal
from app.main import app
from app.services.catalog import lesson_keys
from app.services.notifications import (
    create_notification,
    process_due_reminders,
    process_weekly_summaries,
    run_scheduled_cycle,
)
from tests.test_auth import clean, signed_in  # noqa: F401
from tests.test_study import API, answers, learner

URL = f"{API}/notifications"


def test_notifications_require_authentication():
    anon = TestClient(app)
    assert anon.get(URL).status_code == 401
    assert anon.get(f"{URL}/unread-count").status_code == 401
    assert anon.post(f"{URL}/read-all").status_code == 401
    assert anon.get(f"{URL}/preferences").status_code == 401
    assert anon.put(f"{URL}/preferences", json={"preferred_timezone": "UTC"}).status_code == 401
    assert anon.get(f"{URL}/reminder").status_code == 401
    assert anon.put(f"{URL}/reminder", json={"enabled": True}).status_code == 401
    assert anon.get(f"{URL}/weekly-summary").status_code == 401


def test_notification_center_crud_pagination_and_user_isolation():
    a, b = signed_in("a@example.com"), signed_in("b@example.com")
    user_a_id = a.get(f"{API}/users/me").json()["id"]

    with SessionLocal() as db:
        for i in range(3):
            create_notification(
                db,
                user_id=user_a_id,
                notif_type="system",
                title=f"Notice {i}",
                message=f"Body {i}",
                dedupe_key=f"sys:{i}",
                commit=True,
            )
        # Duplicate dedupe_key must be ignored
        assert (
            create_notification(
                db,
                user_id=user_a_id,
                notif_type="system",
                title="Duplicate",
                message="Should not insert",
                dedupe_key="sys:0",
                commit=True,
            )
            is False
        )

    assert a.get(f"{URL}/unread-count").json()["unread_count"] == 3
    page1 = a.get(f"{URL}?limit=2&offset=0").json()
    assert len(page1["items"]) == 2 and page1["has_more"] is True and page1["total"] == 3
    first_id = page1["items"][0]["id"]

    # User B cannot see, mark read, or delete User A's notifications
    assert b.get(f"{URL}/unread-count").json()["unread_count"] == 0
    assert b.get(URL).json()["items"] == []
    assert b.patch(f"{URL}/{first_id}/read").status_code == 404
    assert b.delete(f"{URL}/{first_id}").status_code == 404

    # Mark one read, then mark all read, then delete
    marked = a.patch(f"{URL}/{first_id}/read").json()
    assert marked["is_read"] is True and marked["read_at"] is not None
    assert a.get(f"{URL}/unread-count").json()["unread_count"] == 2

    assert a.post(f"{URL}/read-all").json()["updated"] == 2
    assert a.get(f"{URL}/unread-count").json()["unread_count"] == 0

    assert a.delete(f"{URL}/{first_id}").status_code == 200
    assert a.get(URL).json()["total"] == 2


def test_learning_events_generate_notifications_and_respect_preferences():
    c = learner("events@example.com", "en", "CEFR", "A1")

    # Failed quiz (0/5) must NOT generate a notification
    c.post(f"{API}/study/en/quiz", json={"answers": ["wrong"] * 5})
    assert c.get(f"{URL}/unread-count").json()["unread_count"] == 0

    # Passed quiz (5/5) generates practice + Perfect Practice achievement notifications, deduplicated on repeat
    c.post(f"{API}/study/en/quiz", json={"answers": answers(("en", "CEFR", "A1"))})
    count_after_first = c.get(URL).json()["total"]
    assert count_after_first >= 1
    c.post(f"{API}/study/en/quiz", json={"answers": answers(("en", "CEFR", "A1"))})
    items = c.get(URL).json()["items"]
    assert len(items) == count_after_first and all(x["type"] == "learning_progress" for x in items)

    # Completing a lesson generates 1 lesson_completed notification
    first_lesson = lesson_keys("en", "CEFR", "A1")[0]
    assert c.post(f"{API}/learning/en/complete", json={"lesson_key": first_lesson}).status_code == 200
    after_lesson = c.get(URL).json()
    assert any(x["type"] == "lesson_completed" for x in after_lesson["items"])
    total_before_disable = after_lesson["total"]

    # Disabling in_app_enabled stops new event notifications
    assert (
        c.put(
            f"{URL}/preferences",
            json={
                "in_app_enabled": False,
                "learning_reminder_enabled": True,
                "weekly_summary_enabled": True,
                "preferred_timezone": "Asia/Ho_Chi_Minh",
            },
        ).status_code
        == 200
    )
    second_lesson = lesson_keys("en", "CEFR", "A1")[1]
    assert c.post(f"{API}/learning/en/complete", json={"lesson_key": second_lesson}).status_code == 200
    assert c.get(URL).json()["total"] == total_before_disable


def test_reminders_timezone_dst_disabled_and_deduplication():
    c = learner("tz@example.com", "en", "CEFR", "A1")

    # Default timezone is Asia/Ho_Chi_Minh
    assert c.get(f"{URL}/reminder").json()["timezone"] == "Asia/Ho_Chi_Minh"

    # Validation rejects invalid timezone, bad time, or empty days when enabled
    assert c.put(f"{URL}/reminder", json={"enabled": True, "reminder_time": "09:00", "reminder_days": [0], "timezone": "Invalid/Zone"}).status_code == 422
    assert c.put(f"{URL}/reminder", json={"enabled": True, "reminder_time": "25:99", "reminder_days": [0], "timezone": "UTC"}).status_code == 422
    assert c.put(f"{URL}/reminder", json={"enabled": True, "reminder_time": "09:00", "reminder_days": [], "timezone": "UTC"}).status_code == 422

    # Set America/New_York at 09:00 on Wednesdays (weekday=2)
    res = c.put(
        f"{URL}/reminder",
        json={"enabled": True, "reminder_time": "09:00", "reminder_days": [2], "timezone": "America/New_York"},
    )
    assert res.status_code == 200

    # Summer DST (EDT = UTC-4): Wednesday 2026-07-08 12:30 UTC is 08:30 local -> must NOT fire
    with SessionLocal() as db:
        assert process_due_reminders(db, now_utc=datetime(2026, 7, 8, 12, 30, tzinfo=timezone.utc)) == 0
        # 13:05 UTC is 09:05 EDT -> MUST fire once
        assert process_due_reminders(db, now_utc=datetime(2026, 7, 8, 13, 5, tzinfo=timezone.utc)) == 1
        # Running again same day must NOT duplicate
        assert process_due_reminders(db, now_utc=datetime(2026, 7, 8, 15, 0, tzinfo=timezone.utc)) == 0

    # Winter standard time (EST = UTC-5): Wednesday 2026-01-07 13:30 UTC is 08:30 EST -> must NOT fire
    with SessionLocal() as db:
        assert process_due_reminders(db, now_utc=datetime(2026, 1, 7, 13, 30, tzinfo=timezone.utc)) == 0
        # 14:05 UTC is 09:05 EST -> MUST fire once
        assert process_due_reminders(db, now_utc=datetime(2026, 1, 7, 14, 5, tzinfo=timezone.utc)) == 1

    # Disabling reminder stops future firing
    assert c.put(f"{URL}/reminder", json={"enabled": False, "reminder_time": "09:00", "reminder_days": [2], "timezone": "America/New_York"}).status_code == 200
    with SessionLocal() as db:
        assert process_due_reminders(db, now_utc=datetime(2026, 7, 15, 14, 0, tzinfo=timezone.utc)) == 0

    # Advisory-lock coordinated cycle executes cleanly
    cycle = run_scheduled_cycle(now_utc=datetime(2026, 7, 15, 14, 0, tzinfo=timezone.utc))
    assert cycle["skipped_lock"] == 0 and cycle.get("error", 0) == 0


def test_weekly_summary_real_metrics_and_scheduler_dedupe():
    c = learner("weekly@example.com", "en", "CEFR", "A1")

    # Empty state before any activity
    empty = c.get(f"{URL}/weekly-summary").json()
    assert empty["has_activity"] is False
    assert empty["lessons_completed"] == 0
    assert empty["tracked_minutes"] is None

    # Perform real learning activities
    c.post(f"{API}/learning/en/complete", json={"lesson_key": lesson_keys("en", "CEFR", "A1")[0]})
    c.post(f"{API}/study/en/quiz", json={"answers": answers(("en", "CEFR", "A1"))})
    c.post(f"{API}/study/words/en:mother/review", json={"rating": "again"})

    summary = c.get(f"{URL}/weekly-summary").json()
    assert summary["has_activity"] is True
    assert summary["lessons_completed"] == 1
    assert summary["breakdown"]["grammar_quizzes"] == 1
    assert summary["breakdown"]["vocabulary_reviews"] == 1
    assert summary["total_activities"] == 3

    # Opt-in preference + Sunday 19:00 Asia/Ho_Chi_Minh (12:00 UTC) triggers 1 deduplicated weekly summary
    c.put(
        f"{URL}/preferences",
        json={
            "in_app_enabled": True,
            "learning_reminder_enabled": True,
            "weekly_summary_enabled": True,
            "preferred_timezone": "Asia/Ho_Chi_Minh",
        },
    )
    sunday_evening_utc = datetime(2026, 12, 27, 12, 0, tzinfo=timezone.utc)  # 19:00 +07 on Sunday
    with SessionLocal() as db:
        assert process_weekly_summaries(db, now_utc=sunday_evening_utc) == 1
        assert process_weekly_summaries(db, now_utc=sunday_evening_utc) == 0
