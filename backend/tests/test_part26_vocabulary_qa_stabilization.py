"""Part 26 – Regression & security tests for Vocabulary Experience QA & Stabilization."""

from __future__ import annotations

from fastapi.testclient import TestClient
from sqlalchemy import select

from app.core import ratelimit
from app.core.security import hasher
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.main import app
from app.models.admin_cms import AdminAuditLog
from app.models.curriculum import Curriculum, CurriculumLesson, CurriculumModule, CurriculumUnit, ProficiencyLevel
from app.models.user import User, now
from app.models.vocabulary import VocabularyEntry
from app.services.curriculum_seed import ensure_curriculum_seeded
from app.services.vocabulary_migration import extract_language_metadata


def _reset_db() -> None:
    assert engine.url.database.endswith("_test")
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    ratelimit.hits.clear()


def _create_user_client(email: str, role: str = "user") -> tuple[int, TestClient]:
    with SessionLocal() as db:
        u = User(
            email=email,
            password_hash=hasher.hash("StrongPass!26"),
            display_name=email.split("@")[0],
            email_verified=True,
            is_active=True,
            role=role,
            created_at=now(),
        )
        db.add(u)
        db.commit()
        uid = u.id
    client = TestClient(app)
    r = client.post("/api/v1/auth/login", json={"email": email, "password": "StrongPass!26"})
    assert r.status_code == 200
    return uid, client


def test_learning_status_new_filter_returns_untouched_entries_and_excludes_reviewed():
    """DEF-26-01: Filtering Vocabulary Bank by learning_status=new must include untouched published entries."""
    _reset_db()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        ja_ids = list(
            db.scalars(
                select(VocabularyEntry.id).where(
                    VocabularyEntry.language_code == "ja",
                    VocabularyEntry.status == "published",
                )
            ).all()
        )
        assert len(ja_ids) >= 5

    _, client = _create_user_client("filter_new@example.com")

    # Initially ALL published Japanese entries are "new"
    r_all = client.get("/api/v1/vocabulary", params={"language": "ja", "page_size": 50})
    r_new = client.get("/api/v1/vocabulary", params={"language": "ja", "learning_status": "new", "page_size": 50})
    assert r_all.status_code == 200 and r_new.status_code == 200
    assert r_new.json()["total"] == r_all.json()["total"] == len(ja_ids)

    # Review one Japanese entry -> learning_status becomes "learning", so "new" count drops by 1
    reviewed_id = ja_ids[0]
    assert client.post(
        f"/api/v1/vocabulary/{reviewed_id}/review",
        json={"rating": "good", "idempotency_key": "p26-new-1"},
    ).status_code == 200

    r_new_after = client.get("/api/v1/vocabulary", params={"language": "ja", "learning_status": "new", "page_size": 50})
    assert r_new_after.status_code == 200
    assert r_new_after.json()["total"] == len(ja_ids) - 1
    assert all(item["id"] != reviewed_id for item in r_new_after.json()["items"])


def test_states_endpoint_filters_by_level_code_and_updates_summary():
    """DEF-26-02: GET /api/v1/vocabulary/states must respect level_code for both items and summary."""
    _reset_db()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        en_a1 = db.scalar(
            select(VocabularyEntry.id).where(
                VocabularyEntry.language_code == "en",
                VocabularyEntry.difficulty_level == "A1",
                VocabularyEntry.status == "published",
            ).limit(1)
        )
        en_b2 = db.scalar(
            select(VocabularyEntry.id).where(
                VocabularyEntry.language_code == "en",
                VocabularyEntry.difficulty_level == "B2",
                VocabularyEntry.status == "published",
            ).limit(1)
        )
        assert en_a1 is not None and en_b2 is not None

    _, client = _create_user_client("states_lvl@example.com")
    assert client.put(f"/api/v1/vocabulary/{en_a1}/favorite", json={"is_favorite": True}).status_code == 200
    assert client.put(f"/api/v1/vocabulary/{en_b2}/favorite", json={"is_favorite": True}).status_code == 200

    r_all_en = client.get("/api/v1/vocabulary/states", params={"language": "en"})
    assert r_all_en.status_code == 200
    assert r_all_en.json()["total"] == 2
    assert r_all_en.json()["summary"]["favorites"] == 2

    r_b2 = client.get("/api/v1/vocabulary/states", params={"language": "en", "level_code": "B2"})
    assert r_b2.status_code == 200
    body = r_b2.json()
    assert body["total"] == 1
    assert body["summary"]["favorites"] == 1
    assert body["items"][0]["id"] == en_b2
    assert body["items"][0]["difficulty_level"] == "B2"


def test_cross_language_lesson_link_rejected_whitespace_validated_and_audit_logged():
    """DEF-26-03 & DEF-26-11: Reject cross-language link, reject whitespace word/meaning, allow clearing level_id, log audit."""
    _reset_db()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        en_lesson_id = db.scalar(
            select(CurriculumLesson.id)
            .join(CurriculumUnit, CurriculumUnit.id == CurriculumLesson.unit_id)
            .join(CurriculumModule, CurriculumModule.id == CurriculumUnit.module_id)
            .join(Curriculum, Curriculum.id == CurriculumModule.curriculum_id)
            .where(Curriculum.language_code == "en")
            .limit(1)
        )
        ja_vocab_id = db.scalar(
            select(VocabularyEntry.id).where(VocabularyEntry.language_code == "ja").limit(1)
        )
        ko_lv_id = db.scalar(
            select(ProficiencyLevel.id).where(ProficiencyLevel.language_code == "ko").limit(1)
        )
        assert en_lesson_id and ja_vocab_id and ko_lv_id

    _, admin_client = _create_user_client("admin_audit@example.com", role="admin")

    # 1. Cross-language link (Japanese word -> English lesson) MUST return 422
    r_cross = admin_client.post(
        f"/api/v1/vocabulary/lessons/{en_lesson_id}/link",
        json={"vocabulary_id": ja_vocab_id, "teaching_order": 1, "role": "required"},
    )
    assert r_cross.status_code == 422

    # 2. Whitespace-only word/meaning MUST return 422
    r_ws = admin_client.post(
        "/api/v1/vocabulary",
        json={"language_code": "ko", "word": "   ", "meaning": "test"},
    )
    assert r_ws.status_code == 422

    # 3. Create valid entry with level_id, then explicitly clear level_id to None, then archive/delete
    r_create = admin_client.post(
        "/api/v1/vocabulary",
        json={
            "language_code": "ko",
            "level_id": ko_lv_id,
            "word": "도서관 연습",
            "meaning": "luyện tập thư viện",
            "pos": "phrase",
            "status": "draft",
        },
    )
    assert r_create.status_code == 201
    vid = r_create.json()["id"]
    assert r_create.json()["level_id"] == ko_lv_id

    r_upd = admin_client.put(f"/api/v1/vocabulary/{vid}", json={"level_id": None, "meaning": "luyện tập tại thư viện"})
    assert r_upd.status_code == 200
    assert r_upd.json()["level_id"] is None

    # Whitespace update rejected
    assert admin_client.put(f"/api/v1/vocabulary/{vid}", json={"word": "   "}).status_code == 422

    assert admin_client.delete(f"/api/v1/vocabulary/{vid}").status_code == 200

    # Verify AdminAuditLog captured create, update, and delete
    with SessionLocal() as db:
        actions = list(
            db.scalars(
                select(AdminAuditLog.action).where(AdminAuditLog.target_type == "vocabulary_entry")
            ).all()
        )
        assert "vocab_create" in actions
        assert "vocab_update" in actions
        assert "vocab_delete" in actions


def test_japanese_metadata_kana_vs_romaji_and_like_escape_and_pagination():
    """DEF-26-08 & Phase C/E: Japanese romaji is not labeled kana; LIKE wildcards escaped; pagination exact."""
    # Unit test extract_language_metadata directly
    pron, phon, meta = extract_language_metadata("ja", "わたし", "watashi")
    assert meta.get("kana") is None
    assert meta.get("romaji") == "watashi"
    assert phon == "watashi"

    pron2, phon2, meta2 = extract_language_metadata("ja", "図書館", "としょかん (toshokan)")
    assert meta2.get("kana") == "としょかん"
    assert meta2.get("romaji") == "toshokan"
    assert meta2.get("kanji") == "図書館"
    assert pron2 == "としょかん" and phon2 == "toshokan"

    _reset_db()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        ja_watashi = db.scalar(
            select(VocabularyEntry).where(VocabularyEntry.language_code == "ja", VocabularyEntry.word == "わたし")
        )
        assert ja_watashi is not None
        assert "kana" not in (ja_watashi.language_metadata or {})
        assert (ja_watashi.language_metadata or {}).get("romaji") == "watashi"

    _, client = _create_user_client("multi_pag@example.com")

    # LIKE wildcard "%" must be escaped literally (never matching all 738 entries)
    r_pct = client.get("/api/v1/vocabulary", params={"q": "%"})
    assert r_pct.status_code == 200
    assert r_pct.json()["total"] < 10
    for it in r_pct.json()["items"]:
        combined = f"{it['word']} {it['meaning']} {it['pronunciation']}".lower()
        assert "%" in combined
    r_wild = client.get("/api/v1/vocabulary", params={"q": "%___%"})
    assert r_wild.status_code == 200
    assert r_wild.json()["total"] == 0

    # Seven-language Unicode search works cleanly
    for lang, query in [
        ("en", "good morning"),
        ("zh", "你好"),
        ("ja", "図書館"),
        ("ko", "안녕하세요"),
        ("fr", "Bonjour"),
        ("de", "Guten Tag"),
        ("es", "Hola"),
    ]:
        r = client.get("/api/v1/vocabulary", params={"language": lang, "q": query})
        assert r.status_code == 200, f"Failed for {lang}"
        assert r.json()["total"] >= 1, f"No match for {lang}:{query}"

    # Pagination across all German entries yields zero duplicates and zero omissions
    seen_ids: list[int] = []
    page = 1
    expected_total = None
    while True:
        r = client.get("/api/v1/vocabulary", params={"language": "de", "page": page, "page_size": 7})
        assert r.status_code == 200
        body = r.json()
        expected_total = body["total"]
        seen_ids.extend(item["id"] for item in body["items"])
        if not body["has_more"]:
            break
        page += 1
    assert len(seen_ids) == expected_total
    assert len(set(seen_ids)) == expected_total


def test_user_isolation_and_rbac_enforcement_for_anonymous_user_and_moderator():
    """Phase E: Unauthenticated -> 401; User B isolated from User A; User & Moderator blocked from CMS mutations."""
    _reset_db()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        vid = db.scalar(select(VocabularyEntry.id).where(VocabularyEntry.status == "published").limit(1))

    anon = TestClient(app)
    assert anon.get("/api/v1/vocabulary").status_code == 401
    assert anon.get("/api/v1/vocabulary/due").status_code == 401
    assert anon.post(f"/api/v1/vocabulary/{vid}/review", json={"rating": "good"}).status_code == 401

    _, client_a = _create_user_client("iso_a@example.com", role="user")
    _, client_b = _create_user_client("iso_b@example.com", role="user")
    _, client_mod = _create_user_client("iso_mod@example.com", role="moderator")

    # Learner A favorites and reviews a word
    assert client_a.put(f"/api/v1/vocabulary/{vid}/favorite", json={"is_favorite": True}).status_code == 200
    assert client_a.post(f"/api/v1/vocabulary/{vid}/review", json={"rating": "again", "idempotency_key": "iso-1"}).status_code == 200

    # Learner B sees completely clean state (zero leakage)
    r_b_det = client_b.get(f"/api/v1/vocabulary/{vid}")
    assert r_b_det.status_code == 200
    b_state = r_b_det.json()["user_state"]
    assert b_state["is_favorite"] is False
    assert b_state["learning_status"] == "new"
    assert b_state["incorrect_count"] == 0
    assert client_b.get("/api/v1/vocabulary/states").json()["total"] == 0
    assert client_b.get("/api/v1/vocabulary/due").json()["total_due"] == 0

    # Both normal user and moderator are strictly blocked from content staff CMS operations
    for c in (client_a, client_mod):
        assert c.get("/api/v1/vocabulary", params={"include_unpublished": "true"}).status_code == 403
        assert c.get("/api/v1/vocabulary/lessons/search").status_code == 403
        assert c.post(
            "/api/v1/vocabulary",
            json={"language_code": "en", "word": "forbidden_word", "meaning": "blocked"},
        ).status_code == 403
        assert c.put(f"/api/v1/vocabulary/{vid}", json={"meaning": "hacked"}).status_code == 403
        assert c.delete(f"/api/v1/vocabulary/{vid}").status_code == 403
