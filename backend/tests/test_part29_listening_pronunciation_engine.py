"""Part 29 – Comprehensive tests for Listening & Pronunciation Engine, Extensible Audio Registry & Honest STT."""

from __future__ import annotations

from pathlib import Path

from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
import pytest
from sqlalchemy import func, select, text

from app.core import ratelimit
from app.core.security import hasher
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.main import app
from app.models.admin_cms import AdminAuditLog
from app.models.curriculum import CurriculumLesson
from app.models.gamification import XPTransaction
from app.models.listening import (
    AudioAsset,
    ListeningActivity,
    PronunciationItem,
    UserListeningAttempt,
    UserPronunciationAttempt,
)
from app.models.user import User, now
from app.services.curriculum_seed import ensure_curriculum_seeded
from app.services.listening import STT_DISCLAIMER_VI, evaluate_stt_lexical_match
from app.services.listening_packs import (
    sync_part29_listening_and_pronunciation,
    validate_part29_packs,
)


def _alembic_cfg() -> Config:
    backend_root = Path(__file__).resolve().parents[1]
    cfg = Config(str(backend_root / "alembic.ini"))
    cfg.set_main_option("script_location", str(backend_root / "alembic"))
    return cfg


def _reset_fast() -> None:
    assert engine.url.database.endswith("_test")
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    ratelimit.hits.clear()


def _create_user_and_client(email: str, role: str = "user") -> tuple[int, TestClient]:
    with SessionLocal() as db:
        u = User(
            email=email,
            password_hash=hasher.hash("StrongPass!123"),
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
    r = client.post("/api/v1/auth/login", json={"email": email, "password": "StrongPass!123"})
    assert r.status_code == 200
    return uid, client


def test_part29_pack_validation_all_7_languages_41_levels():
    report = validate_part29_packs()
    assert report["valid"] is True
    assert report["errors"] == []
    assert report["listening_activities"] == 47
    assert report["pronunciation_items"] == 47
    assert report["listening_levels_covered"] == 41
    assert report["pronunciation_levels_covered"] == 41
    assert report["listening_questions"] >= 82


def test_part29_alembic_upgrade_downgrade_guard_and_idempotent_seed(monkeypatch):
    assert engine.url.database.endswith("_test")
    with engine.begin() as conn:
        conn.execute(text("DROP SCHEMA public CASCADE; CREATE SCHEMA public;"))
    command.upgrade(_alembic_cfg(), "k9f3c75d2b86")
    monkeypatch.delenv("ALLOW_DESTRUCTIVE_DOWNGRADE", raising=False)

    with engine.connect() as conn:
        assert conn.execute(text("SELECT version_num FROM alembic_version")).scalar_one() == "k9f3c75d2b86"

    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        # Running sync a second time must be 100% idempotent
        run2 = sync_part29_listening_and_pronunciation(db, commit=True)
        assert run2["audio_assets_created"] == 0
        assert run2["listening_activities_created"] == 0
        assert run2["pronunciation_items_created"] == 0

        assert db.scalar(select(func.count(AudioAsset.id))) == 94
        assert db.scalar(select(func.count(ListeningActivity.id))) == 47
        assert db.scalar(select(func.count(PronunciationItem.id))) == 47
        # Every seeded item must honestly mark source_type='browser_tts' and audio_url=None (no fake native audio)
        fake_native = db.scalar(
            select(func.count(AudioAsset.id)).where(
                (AudioAsset.source_type != "browser_tts") | (AudioAsset.audio_url.is_not(None))
            )
        )
        assert fake_native == 0

        user = User(
            email="p29_guard@example.com",
            password_hash=hasher.hash("StrongPass!123"),
            display_name="Guard QA",
            email_verified=True,
            is_active=True,
            role="user",
            created_at=now(),
        )
        db.add(user)
        db.flush()
        act = db.scalar(select(ListeningActivity).order_by(ListeningActivity.id))
        assert act is not None
        db.add(
            UserListeningAttempt(
                user_id=user.id,
                activity_id=act.id,
                answers_json=["a"],
                results_json=[],
                score=1,
                total=1,
                score_percent=100,
                passed=True,
                created_at=now(),
            )
        )
        db.commit()

    # Destructive downgrade must be blocked by default when attempt data exists
    with pytest.raises(RuntimeError, match="DESTRUCTIVE DOWNGRADE BLOCKED"):
        command.downgrade(_alembic_cfg(), "-1")

    monkeypatch.setenv("ALLOW_DESTRUCTIVE_DOWNGRADE", "true")
    command.downgrade(_alembic_cfg(), "-1")
    with engine.connect() as conn:
        assert conn.execute(text("SELECT version_num FROM alembic_version")).scalar_one() == "j8e2b64c1a75"

    command.upgrade(_alembic_cfg(), "k9f3c75d2b86")
    with engine.connect() as conn:
        assert conn.execute(text("SELECT version_num FROM alembic_version")).scalar_one() == "k9f3c75d2b86"

    command.upgrade(_alembic_cfg(), "head")


def test_audio_asset_validation_and_staff_authorization():
    _reset_fast()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)

    unauth = TestClient(app)
    r_unauth = unauth.get("/api/v1/listening/activities")
    assert r_unauth.status_code == 401

    _uid, user_client = _create_user_and_client("p29_learner@example.com", role="user")
    _sid, staff_client = _create_user_and_client("p29_staff@example.com", role="content_manager")

    valid_native = {
        "asset_key": "native:en:a1:demo-recording",
        "language_code": "en",
        "source_type": "native_recorded",
        "provider": "bearlingo_studio",
        "audio_url": "https://cdn.bearlingo-media.net/audio/en-a1-demo.mp3",
        "voice_name": "Studio Speaker UK",
        "accent": "en-GB",
        "transcript": "Good morning! Welcome to Bearlingo.",
        "transcript_translation": "Chào buổi sáng! Chào mừng đến với Bearlingo.",
        "duration_seconds": 6,
        "license_info": "Bearlingo Studio Original Recording (All Rights Reserved)",
        "quality_status": "verified",
    }

    # Normal user cannot create audio assets
    assert user_client.post("/api/v1/listening/audio-assets", json=valid_native).status_code == 403

    # Reject placeholder host
    bad_placeholder = {**valid_native, "asset_key": "bad:placeholder", "audio_url": "https://example.com/fake.mp3"}
    assert staff_client.post("/api/v1/listening/audio-assets", json=bad_placeholder).status_code == 422

    # Reject insecure HTTP URL
    bad_http = {**valid_native, "asset_key": "bad:http", "audio_url": "http://cdn.bearlingo-media.net/a.mp3"}
    assert staff_client.post("/api/v1/listening/audio-assets", json=bad_http).status_code == 422

    # Reject missing license for native_recorded
    bad_license = {**valid_native, "asset_key": "bad:license", "license_info": ""}
    assert staff_client.post("/api/v1/listening/audio-assets", json=bad_license).status_code == 422

    # Reject fake audio_url on browser_tts
    bad_tts_url = {
        **valid_native,
        "asset_key": "bad:tts_url",
        "source_type": "browser_tts",
        "audio_url": "https://cdn.bearlingo-media.net/fake-tts.mp3",
    }
    assert staff_client.post("/api/v1/listening/audio-assets", json=bad_tts_url).status_code == 422

    # Valid native asset creation succeeds and writes AdminAuditLog
    created = staff_client.post("/api/v1/listening/audio-assets", json=valid_native)
    assert created.status_code == 201
    body = created.json()
    assert body["is_native_audio"] is True
    assert body["source_type"] == "native_recorded"

    # Duplicate asset_key returns 409
    assert staff_client.post("/api/v1/listening/audio-assets", json=valid_native).status_code == 409

    with SessionLocal() as db:
        audit = db.scalar(select(AdminAuditLog).where(AdminAuditLog.action == "audio_asset_create"))
        assert audit is not None


def test_listening_anti_spoiler_transcript_policy_and_direct_asset_gate():
    _reset_fast()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)

    _uid, client = _create_user_and_client("p29_spoiler@example.com")

    # 1. List endpoint hides transcript before submission
    lst = client.get("/api/v1/listening/activities?language=en&level_code=A1")
    assert lst.status_code == 200
    items = lst.json()["items"]
    assert len(items) >= 1
    act = items[0]
    assert act["transcript_policy"] == "after_submit"
    assert act["transcript_unlocked"] is False
    assert act["audio_asset"]["transcript"] is None
    assert act["audio_asset"]["is_native_audio"] is False

    # 2. Detail endpoint hides transcript AND strips correct_answer/explanation
    detail_r = client.get(f"/api/v1/listening/activities/{act['id']}")
    assert detail_r.status_code == 200
    detail = detail_r.json()
    assert detail["transcript_unlocked"] is False
    assert detail["audio_asset"]["transcript"] is None
    for q in detail["questions"]:
        assert "correct_answer" not in q
        assert "accepted_answers" not in q
        assert "explanation" not in q

    # 3. Direct /audio-assets/{id} endpoint MUST NOT leak transcript to non-staff before submit!
    asset_id = act["audio_asset"]["id"]
    asset_r = client.get(f"/api/v1/listening/audio-assets/{asset_id}")
    assert asset_r.status_code == 200
    assert asset_r.json()["transcript"] is None

    # 4. Playback cue endpoint returns speech segments for TTS player without answer keys
    cue_r = client.post(f"/api/v1/listening/activities/{act['id']}/playback")
    assert cue_r.status_code == 200
    cue = cue_r.json()
    assert cue["source_type"] == "browser_tts"
    assert len(cue["speech_segments"]) >= 1
    assert cue["speech_lang"] == "en-US"

    # 5. Submit answers -> unlocks transcript on response, detail, AND direct asset lookup
    answers = [q["options"][0] if q["options"] else "test" for q in detail["questions"]]
    sub_r = client.post(
        f"/api/v1/listening/activities/{act['id']}/submit",
        json={"answers": answers, "play_count": 2, "playback_rate_used": "0.9", "idempotency_key": "spoiler-key-1"},
    )
    assert sub_r.status_code == 200
    sub = sub_r.json()
    assert sub["transcript_unlocked"] is True
    assert bool(sub["transcript"])
    assert bool(sub["transcript_translation"])

    detail_after = client.get(f"/api/v1/listening/activities/{act['id']}").json()
    assert detail_after["transcript_unlocked"] is True
    assert bool(detail_after["audio_asset"]["transcript"])

    asset_after = client.get(f"/api/v1/listening/audio-assets/{asset_id}").json()
    assert bool(asset_after["transcript"])


def test_listening_server_grading_progress_and_duplicate_xp_protection():
    _reset_fast()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        # Fetch EN A1 exact answers directly from DB to verify exact server grading
        en_a1 = db.scalar(
            select(ListeningActivity).where(
                ListeningActivity.language_code == "en",
                ListeningActivity.difficulty_level == "A1",
            )
        )
        assert en_a1 is not None
        en_a1_id = en_a1.id
        correct_answers = [str(q["correct_answer"]) for q in en_a1.questions_json]

        ja_n5 = db.scalar(
            select(ListeningActivity).where(
                ListeningActivity.language_code == "ja",
                ListeningActivity.difficulty_level == "N5",
            )
        )
        assert ja_n5 is not None
        ja_n5_id = ja_n5.id
        ja_wrong_answers = ["__wrong_answer__" for _ in ja_n5.questions_json]

    uid, client = _create_user_and_client("p29_grade@example.com")

    # Wrong answer length -> 422
    bad_len = client.post(
        f"/api/v1/listening/activities/{en_a1_id}/submit",
        json={"answers": ["only-one"]},
    )
    assert bad_len.status_code == 422

    # Perfect submission on EN A1 with idempotency_key
    r1 = client.post(
        f"/api/v1/listening/activities/{en_a1_id}/submit",
        json={"answers": correct_answers, "play_count": 1, "idempotency_key": "idem-en-a1-1"},
    )
    assert r1.status_code == 200
    d1 = r1.json()
    assert d1["score"] == d1["total"]
    assert d1["score_percent"] == 100
    assert d1["passed"] is True
    assert d1["idempotent_replay"] is False
    assert d1["xp_awarded"] > 0

    with SessionLocal() as db:
        xp_before_replay = db.scalar(select(func.count(XPTransaction.id)).where(XPTransaction.user_id == uid))
        listening_xp_cnt = db.scalar(
            select(func.count(XPTransaction.id)).where(
                XPTransaction.user_id == uid,
                XPTransaction.source == "listening",
            )
        )
        assert listening_xp_cnt == 1

    # Duplicate replay with same idempotency_key -> zero duplicate XP, zero duplicate attempt row
    r2 = client.post(
        f"/api/v1/listening/activities/{en_a1_id}/submit",
        json={"answers": correct_answers, "play_count": 1, "idempotency_key": "idem-en-a1-1"},
    )
    assert r2.status_code == 200
    d2 = r2.json()
    assert d2["attempt_id"] == d1["attempt_id"]
    assert d2["idempotent_replay"] is True
    assert d2["xp_awarded"] == 0

    with SessionLocal() as db:
        att_cnt = db.scalar(
            select(func.count(UserListeningAttempt.id)).where(
                UserListeningAttempt.user_id == uid,
                UserListeningAttempt.activity_id == en_a1_id,
            )
        )
        xp_after_replay = db.scalar(select(func.count(XPTransaction.id)).where(XPTransaction.user_id == uid))
        assert att_cnt == 1
        assert xp_after_replay == xp_before_replay

    # Failing attempt on JA N5 -> shows up in weak_areas & recommended_reviews
    r_fail = client.post(
        f"/api/v1/listening/activities/{ja_n5_id}/submit",
        json={"answers": ja_wrong_answers, "play_count": 1, "idempotency_key": "idem-ja-fail"},
    )
    assert r_fail.status_code == 200
    assert r_fail.json()["passed"] is False
    assert r_fail.json()["score_percent"] == 0

    prog = client.get("/api/v1/listening/progress").json()
    assert prog["listening_attempts"] == 2
    assert prog["listening_activities_completed"] == 1
    assert any(w["language_code"] == "ja" for w in prog["weak_areas"])
    assert any(rec["id"] == ja_n5_id and rec["type"] == "listening" for rec in prog["recommended_reviews"])


def test_pronunciation_stt_lexical_comparison_and_honest_fallbacks():
    _reset_fast()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)

    # Unit checks for honest lexical tokenizer across Latin, CJK (zh/ja) & Hangul (ko)
    en_eval = evaluate_stt_lexical_match(
        target_text="I think three ships leave at six.",
        recognized_text="I think free sheep leave at six",
        language_code="en",
    )
    assert 0 < en_eval["match_ratio"] < 100
    assert en_eval["exact_match"] is False
    assert len(en_eval["substituted_tokens"]) >= 1

    zh_eval = evaluate_stt_lexical_match(
        target_text="请问去火车站怎么走？",
        recognized_text="请问去火车站怎么走",
        language_code="zh",
    )
    assert zh_eval["match_ratio"] == 100
    assert zh_eval["exact_match"] is True

    ja_eval = evaluate_stt_lexical_match(
        target_text="きってを三枚ください。",
        recognized_text="きてを三枚ください",
        language_code="ja",
    )
    assert ja_eval["match_ratio"] < 100
    assert "っ" in ja_eval["missing_tokens"]

    ko_eval = evaluate_stt_lexical_match(
        target_text="한국어를 공부합니다.",
        recognized_text="한국어를 공부합니다",
        language_code="ko",
    )
    assert ko_eval["exact_match"] is True

    uid, client = _create_user_and_client("p29_pron@example.com")

    # Verify all 7 languages have pronunciation items available
    for lang in ("en", "zh", "ja", "ko", "fr", "de", "es"):
        res = client.get(f"/api/v1/listening/pronunciation?language={lang}")
        assert res.status_code == 200
        assert res.json()["total"] >= 5

    en_item = client.get("/api/v1/listening/pronunciation?language=en&level_code=A1").json()["items"][0]
    assert en_item["stt_disclaimer"] == STT_DISCLAIMER_VI
    assert len(en_item["minimal_pairs"]) >= 1

    # 1. speech_recognition mode requires recognized_text
    assert (
        client.post(
            f"/api/v1/listening/pronunciation/{en_item['id']}/attempt",
            json={"practice_mode": "speech_recognition"},
        ).status_code
        == 422
    )

    # 2. Valid speech_recognition submission returns honest stt_lexical_match + disclaimer
    stt_res = client.post(
        f"/api/v1/listening/pronunciation/{en_item['id']}/attempt",
        json={
            "practice_mode": "speech_recognition",
            "recognized_text": en_item["target_text"],
            "idempotency_key": "pron-stt-1",
        },
    )
    assert stt_res.status_code == 200
    stt_body = stt_res.json()
    assert stt_body["assessment_type"] == "stt_lexical_match"
    assert stt_body["match_ratio"] == 100
    assert stt_body["disclaimer"] == STT_DISCLAIMER_VI

    # Replay with same key returns idempotent_replay=True & xp_awarded=0
    stt_replay = client.post(
        f"/api/v1/listening/pronunciation/{en_item['id']}/attempt",
        json={
            "practice_mode": "speech_recognition",
            "recognized_text": en_item["target_text"],
            "idempotency_key": "pron-stt-1",
        },
    ).json()
    assert stt_replay["idempotent_replay"] is True
    assert stt_replay["xp_awarded"] == 0

    # 3. Shadowing fallback (when browser STT unsupported or mic denied) MUST NOT fabricate a score!
    shadow_res = client.post(
        f"/api/v1/listening/pronunciation/{en_item['id']}/attempt",
        json={
            "practice_mode": "shadowing_fallback",
            "self_rating": 2,
            "idempotency_key": "pron-shadow-1",
        },
    )
    assert shadow_res.status_code == 200
    shadow_body = shadow_res.json()
    assert shadow_body["assessment_type"] == "self_practice_fallback"
    assert shadow_body["match_ratio"] is None
    assert shadow_body["self_rating"] == 2

    # 4. Self-recording fallback also keeps match_ratio=None
    rec_res = client.post(
        f"/api/v1/listening/pronunciation/{en_item['id']}/attempt",
        json={
            "practice_mode": "self_recording",
            "self_rating": 3,
            "idempotency_key": "pron-rec-1",
        },
    ).json()
    assert rec_res["assessment_type"] == "self_practice_fallback"
    assert rec_res["match_ratio"] is None

    with SessionLocal() as db:
        cnt = db.scalar(select(func.count(UserPronunciationAttempt.id)).where(UserPronunciationAttempt.user_id == uid))
        assert cnt == 3


def test_curriculum_lesson_integration_and_user_isolation():
    _reset_fast()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        linked_act = db.scalar(
            select(ListeningActivity).where(ListeningActivity.lesson_id.is_not(None)).order_by(ListeningActivity.id)
        )
        assert linked_act is not None
        lesson_id = linked_act.lesson_id
        assert lesson_id is not None
        act_id = linked_act.id
        answers = [str(q["correct_answer"]) for q in linked_act.questions_json]

    _uid_a, client_a = _create_user_and_client("p29_user_a@example.com")
    _uid_b, client_b = _create_user_and_client("p29_user_b@example.com")

    # Lesson integration endpoint returns linked listening & pronunciation items
    lesson_r = client_a.get(f"/api/v1/listening/lessons/{lesson_id}")
    assert lesson_r.status_code == 200
    lesson_data = lesson_r.json()
    assert lesson_data["lesson_id"] == lesson_id
    assert lesson_data["listening_directly_linked"] is True
    assert len(lesson_data["listening_activities"]) >= 1
    assert len(lesson_data["pronunciation_items"]) >= 1
    assert lesson_data["listening_activities"][0]["transcript_unlocked"] is False

    # User A submits the listening activity -> unlocks for User A only
    sub_a = client_a.post(
        f"/api/v1/listening/activities/{act_id}/submit",
        json={"answers": answers, "idempotency_key": "iso-a-1"},
    )
    assert sub_a.status_code == 200

    # User A sees unlocked transcript & progress; User B MUST still see locked transcript & zero progress
    det_a = client_a.get(f"/api/v1/listening/activities/{act_id}").json()
    det_b = client_b.get(f"/api/v1/listening/activities/{act_id}").json()
    assert det_a["transcript_unlocked"] is True
    assert det_a["user_progress"]["attempts_count"] == 1
    assert det_b["transcript_unlocked"] is False
    assert det_b["audio_asset"]["transcript"] is None
    assert det_b["user_progress"]["attempts_count"] == 0

    prog_a = client_a.get("/api/v1/listening/progress").json()
    prog_b = client_b.get("/api/v1/listening/progress").json()
    assert prog_a["listening_attempts"] == 1
    assert prog_b["listening_attempts"] == 0

    # Verify non-existent lesson returns 404
    assert client_a.get("/api/v1/listening/lessons/999999").status_code == 404


@pytest.mark.parametrize("language,target,recognized", [
    ("en", "Good morning", "Good very morning everyone"),
    ("ja", "おはようございます", "おはようございますね"),
    ("zh", "你好", "你好啊"),
    ("ko", "한국어를 공부합니다", "저는 한국어를 공부합니다"),
    ("en", " ".join(["word"] * 220), " ".join(["word"] * 221)),
])
def test_stt_extra_tokens_are_not_exact_match(language, target, recognized):
    result = evaluate_stt_lexical_match(
        target_text=target, recognized_text=recognized, language_code=language
    )
    assert result["exact_match"] is False
    assert 0 < result["match_ratio"] < 100
    assert "ngoài câu mẫu" in result["feedback_summary"]
