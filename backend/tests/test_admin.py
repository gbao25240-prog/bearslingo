"""Comprehensive PostgreSQL RBAC, security, CMS, and audit-log tests for BEARLINGO Part 13."""

from fastapi.testclient import TestClient
from sqlalchemy import update

from app.db.session import SessionLocal
from app.main import app
from app.models.user import User
from tests.test_auth import clean, login, signed_in  # noqa: F401
from tests.test_study import API

ADMIN = f"{API}/admin"


def _promote(email: str, role: str = "admin") -> None:
    with SessionLocal.begin() as db:
        db.execute(update(User).where(User.email == email).values(role=role))


def test_rbac_blocks_anonymous_normal_user_and_self_escalation():
    anon = TestClient(app)
    assert anon.get(f"{ADMIN}/dashboard").status_code == 401
    assert anon.get(f"{ADMIN}/users").status_code == 401

    normal = signed_in("normal@example.com")
    # Self-escalation via profile update is rejected
    assert normal.patch(f"{API}/users/me", json={"display_name": "Hack", "role": "admin"}).status_code == 422
    # All admin routes return 403 for normal user
    assert normal.get(f"{ADMIN}/dashboard").status_code == 403
    assert normal.get(f"{ADMIN}/users").status_code == 403
    assert normal.get(f"{ADMIN}/courses").status_code == 403
    assert normal.get(f"{ADMIN}/audit-logs").status_code == 403
    assert normal.get(f"{ADMIN}/settings").status_code == 403

    # content_manager can manage courses but cannot access admin-only user/audit/settings routes
    cm = signed_in("cm@example.com")
    _promote("cm@example.com", "content_manager")
    assert cm.get(f"{ADMIN}/dashboard").status_code == 200
    assert cm.get(f"{ADMIN}/courses").status_code == 200
    assert cm.get(f"{ADMIN}/users").status_code == 403
    assert cm.get(f"{ADMIN}/audit-logs").status_code == 403
    assert cm.get(f"{ADMIN}/settings").status_code == 403


def test_user_management_lock_unlock_and_last_admin_protection():
    admin = signed_in("boss@example.com")
    _promote("boss@example.com", "admin")
    victim = signed_in("victim@example.com")

    admin_id = admin.get(f"{API}/users/me").json()["id"]
    victim_id = victim.get(f"{API}/users/me").json()["id"]

    # Listing never leaks password_hash
    res = admin.get(f"{ADMIN}/users?search=victim")
    assert res.status_code == 200 and "password_hash" not in res.text
    assert res.json()["total"] == 1

    # Last active admin cannot lock or demote themselves
    assert admin.patch(f"{ADMIN}/users/{admin_id}/status", json={"is_active": False, "reason": "test"}).status_code == 409
    assert admin.patch(f"{ADMIN}/users/{admin_id}/role", json={"role": "user"}).status_code == 409

    # Locking victim immediately revokes their session and blocks login
    assert admin.patch(f"{ADMIN}/users/{victim_id}/status", json={"is_active": False, "reason": "abuse"}).status_code == 200
    assert victim.get(f"{API}/users/me").status_code == 401
    assert login(victim, "victim@example.com").status_code == 403

    # Unlocking restores login
    assert admin.patch(f"{ADMIN}/users/{victim_id}/status", json={"is_active": True, "reason": "resolved"}).status_code == 200
    assert login(victim, "victim@example.com").status_code == 200


def test_courses_lessons_publish_validation_reorder_and_safe_archive():
    admin = signed_in("cms@example.com")
    _promote("cms@example.com", "admin")

    # Create draft course without description -> publish blocked with 422
    c = admin.post(
        f"{ADMIN}/courses",
        json={"code": "en-a1-comm", "language": "en", "framework": "CEFR", "cefr_level": "A1", "title": "Giao tiếp A1"},
    )
    assert c.status_code == 201
    cid = c.json()["id"]
    assert admin.patch(f"{ADMIN}/courses/{cid}/status", json={"status": "published"}).status_code == 422

    # Update with description -> publish succeeds; deleting published course archives it safely
    assert admin.put(
        f"{ADMIN}/courses/{cid}",
        json={"code": "en-a1-comm", "language": "en", "framework": "CEFR", "cefr_level": "A1", "title": "Giao tiếp A1", "description": "Khóa học A1"},
    ).status_code == 200
    assert admin.patch(f"{ADMIN}/courses/{cid}/status", json={"status": "published"}).status_code == 200

    # Create & reorder lessons
    l1 = admin.post(f"{ADMIN}/courses/{cid}/lessons", json={"title": "Bài 1", "lesson_type": "vocab", "sort_order": 0, "content": {"body": "Hi"}}).json()["id"]
    l2 = admin.post(f"{ADMIN}/courses/{cid}/lessons", json={"title": "Bài 2", "lesson_type": "grammar", "sort_order": 1, "content": {"body": "To be"}}).json()["id"]
    assert admin.put(f"{ADMIN}/courses/{cid}/lessons/reorder", json={"lesson_ids": [l2, l1]}).status_code == 200
    ordered = admin.get(f"{ADMIN}/courses/{cid}/lessons").json()
    assert [x["id"] for x in ordered] == [l2, l1]

    # Deleting published course archives instead of hard-deleting
    del_res = admin.delete(f"{ADMIN}/courses/{cid}").json()
    assert del_res["status"] == "archived"


def test_vocab_skills_questions_import_export_and_placement():
    admin = signed_in("editor@example.com")
    _promote("editor@example.com", "admin")

    # Vocabulary CRUD, duplicate check, import & export
    assert admin.post(f"{ADMIN}/vocabularies", json={"word": "apple", "meaning": "quả táo", "topic": "food"}).status_code == 201
    assert admin.post(f"{ADMIN}/vocabularies", json={"word": "apple", "meaning": "trùng"}).status_code == 409
    imp = admin.post(
        f"{ADMIN}/vocabularies/import",
        json={"items": [{"word": "apple", "meaning": "dup"}, {"word": "banana", "meaning": "quả chuối"}]},
    ).json()
    assert imp["inserted"] == 1 and imp["skipped_duplicates"] == ["apple"]
    assert admin.get(f"{ADMIN}/vocabularies/export").json()["count"] == 2

    # Listening rejects insecure http:// audio_url and validates before publish
    assert admin.post(f"{ADMIN}/skills/listening", json={"title": "Bad", "audio_url": "http://evil.com/a.mp3"}).status_code == 422
    g = admin.post(f"{ADMIN}/skills/grammar", json={"title": "Present Simple", "explanation": "Basic A1 tense"}).json()
    assert admin.patch(f"{ADMIN}/skills/grammar/{g['id']}/status", json={"status": "published"}).status_code == 200

    # Question Bank & Placement validation + import/export
    q = admin.post(
        f"{ADMIN}/questions",
        json={"bank_type": "placement", "skill": "grammar", "difficulty": 1, "prompt": "She ___ happy.", "options": ["am", "is", "are"], "correct_answer": "is"},
    ).json()
    assert admin.patch(f"{ADMIN}/questions/{q['id']}/status", json={"status": "published"}).status_code == 200
    assert admin.get(f"{ADMIN}/placement/overview").json()["cms_placement_questions"] == 1
    assert admin.get(f"{ADMIN}/questions/export?bank_type=placement").json()["count"] == 1


def test_ai_gamification_broadcast_settings_and_immutable_audit_logs():
    admin = signed_in("super@example.com")
    _promote("super@example.com", "admin")
    learner_c = signed_in("student@example.com")
    learner_id = learner_c.get(f"{API}/users/me").json()["id"]

    # AI overview & settings never expose secret keys
    ai_res = admin.get(f"{ADMIN}/ai-tutor/overview")
    assert ai_res.status_code == 200 and "api_key" not in ai_res.text.lower()
    set_res = admin.get(f"{ADMIN}/settings")
    assert set_res.status_code == 200 and "database_url" not in set_res.text.lower()

    # Audited XP adjustment & system broadcast
    adj = admin.post(f"{ADMIN}/gamification/xp-adjust", json={"user_id": learner_id, "amount": 50, "reason": "Bonus sự kiện"})
    assert adj.status_code == 200 and adj.json()["awarded"] is True
    assert learner_c.get(f"{API}/gamification/summary").json()["total_xp"] == 50

    bcast = admin.post(f"{ADMIN}/notifications/system-broadcast", json={"title": "Bảo trì", "message": "Hệ thống nâng cấp lúc 23:00."})
    assert bcast.status_code == 200 and bcast.json()["sent"] >= 1

    # Audit logs recorded and immutable (no delete route)
    logs = admin.get(f"{ADMIN}/audit-logs").json()
    actions = {x["action"] for x in logs["items"]}
    assert "gamification.xp_adjust" in actions and "notification.broadcast" in actions
    assert admin.delete(f"{ADMIN}/audit-logs/{logs['items'][0]['id']}").status_code in (404, 405)
