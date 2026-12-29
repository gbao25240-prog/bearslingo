"""Part 18 Tests: Multilingual AI Tutor (7 languages x 41 levels), Error Memory, Listening & Speaking Security."""

from __future__ import annotations

import httpx
import pytest
from sqlalchemy import select

from app.api.ai_tutor import get_provider_manager
from app.db.session import SessionLocal
from app.main import app
from app.models.curriculum import CurriculumExercise, CurriculumLesson
from app.services.ai_providers import AIProviderManager, GeminiProvider, GroqProvider
from tests.test_auth import clean, signed_in  # noqa: F401
from tests.test_study import API

AI_URL = f"{API}/ai-tutor"
CURR_URL = f"{API}/curriculum"


def _mock_manager(reply_text: str = "Phản hồi kiểm thử đa ngôn ngữ.") -> AIProviderManager:
    def ok(_req: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={"candidates": [{"content": {"parts": [{"text": reply_text}]}}]})

    return AIProviderManager(
        providers=[
            GeminiProvider("gem-secret-part18-key", client_factory=lambda: httpx.Client(transport=httpx.MockTransport(ok))),
            GroqProvider("groq-secret-part18-key"),
        ]
    )


@pytest.fixture(autouse=True)
def reset_overrides():
    yield
    app.dependency_overrides.clear()


def test_part18_status_exposes_all_7_languages_and_41_levels_without_secrets():
    app.dependency_overrides[get_provider_manager] = lambda: _mock_manager()
    c = signed_in("p18_status@example.com")
    # Trigger seed
    assert c.get(f"{CURR_URL}/coverage").status_code == 200

    res = c.get(f"{AI_URL}/status?language_code=ja&level_code=N4")
    assert res.status_code == 200
    assert "gem-secret-part18-key" not in res.text
    assert "groq-secret-part18-key" not in res.text
    body = res.json()
    assert body["multilingual_enabled"] is True
    assert len(body["languages"]) == 7
    total_levels = sum(len(lg["levels"]) for lg in body["languages"])
    assert total_levels == 41
    assert body["learner_context"]["language_code"] == "ja"
    assert body["learner_context"]["level_code"] == "N4"
    assert body["learner_context"]["framework"] == "JLPT"


@pytest.mark.parametrize(
    "lang,level_in,expected_level,mode",
    [
        ("en", "B2", "B2", "explain"),
        ("zh", "HSK3", "HSK 3", "practice"),
        ("ja", "N4", "N4", "conversation"),
        ("ko", "TOPIK2", "TOPIK 2", "grammar"),
        ("fr", "C1", "C1", "correct"),
        ("de", "B1", "B1", "vocabulary"),
        ("es", "A2", "A2", "lesson_assistant"),
    ],
)
def test_part18_multilingual_conversations_all_7_languages_and_modes(lang, level_in, expected_level, mode):
    app.dependency_overrides[get_provider_manager] = lambda: _mock_manager(f"Reply for {lang} {expected_level}")
    c = signed_in(f"p18_{lang}@example.com")
    assert c.get(f"{CURR_URL}/coverage").status_code == 200

    payload = {"mode": mode, "language_code": lang, "level_code": level_in}
    if mode == "conversation":
        payload["topic"] = "travel"

    created = c.post(f"{AI_URL}/conversations", json=payload)
    assert created.status_code == 201, created.text
    conv = created.json()
    assert conv["language_code"] == lang
    assert conv["level_code"] == expected_level
    assert conv["mode"] == mode

    turn = c.post(f"{AI_URL}/conversations/{conv['id']}/messages", json={"content": "Giải thích giúp mình với!"})
    assert turn.status_code == 200
    assert f"Reply for {lang} {expected_level}" in turn.json()["assistant_message"]["content"]


def test_part18_rejects_mismatched_framework_levels_and_cross_language_lesson_binding():
    c = signed_in("p18_sec_bind@example.com")
    assert c.get(f"{CURR_URL}/coverage").status_code == 200

    # Chinese cannot use CEFR B2; Japanese cannot use HSK 1
    assert c.post(f"{AI_URL}/conversations", json={"mode": "explain", "language_code": "zh", "level_code": "B2"}).status_code == 422
    assert c.post(f"{AI_URL}/conversations", json={"mode": "explain", "language_code": "ja", "level_code": "HSK 1"}).status_code == 422
    assert c.post(f"{AI_URL}/conversations", json={"mode": "explain", "language_code": "xx", "level_code": "A1"}).status_code == 422

    # Cannot bind a Japanese lesson to a French conversation
    with SessionLocal() as db:
        ja_lesson = db.scalar(select(CurriculumLesson).where(CurriculumLesson.slug == "ja-n4-p18-listening-station"))
        assert ja_lesson is not None
        ja_lid = ja_lesson.id

    bad_bind = c.post(
        f"{AI_URL}/conversations",
        json={"mode": "lesson_assistant", "language_code": "fr", "level_code": "A2", "lesson_id": ja_lid},
    )
    assert bad_bind.status_code == 422


def test_part18_listening_all_7_languages_grading_error_tracking_and_isolation():
    a = signed_in("p18_listen_a@example.com")
    b = signed_in("p18_listen_b@example.com")

    res = a.get(f"{CURR_URL}/listening")
    assert res.status_code == 200
    body = res.json()
    assert body["audio_pipeline"] == "web_speech_tts"
    langs_covered = {item["language_code"] for item in body["items"]}
    assert langs_covered == {"en", "zh", "ja", "ko", "fr", "de", "es"}

    # Pick Korean TOPIK 2 listening lesson, verify no correct_answer leak, submit 1 wrong answer
    ko_item = next(i for i in body["items"] if i["language_code"] == "ko")
    ld = a.get(f"{CURR_URL}/lessons/{ko_item['lesson_id']}").json()
    assert all("correct_answer" not in e for e in ld["exercises"])
    assert ld["content"]["listening"]["audio_source"] == "web_speech_tts"

    # Submit wrong answers deliberately to trigger UserLearningMistake tracking
    wrong_answers = {str(e["id"]): "__wrong__" for e in ld["exercises"]}
    sub = a.post(
        f"{CURR_URL}/lessons/{ko_item['lesson_id']}/submit",
        json={"answers": wrong_answers, "idempotency_key": "p18-ko-wrong"},
    )
    assert sub.status_code == 200
    assert sub.json()["passed"] is False

    # User A sees recorded mistakes; User B cannot see User A's mistakes (strict isolation)
    mistakes_a = a.get(f"{AI_URL}/mistakes?language_code=ko").json()
    assert len(mistakes_a) >= 1
    assert any(m["category"] == "listening" for m in mistakes_a)
    assert b.get(f"{AI_URL}/mistakes?language_code=ko").json() == []


def test_part18_speaking_feedback_is_honest_about_no_acoustic_pronunciation():
    app.dependency_overrides[get_provider_manager] = lambda: _mock_manager("Nhận xét ngữ pháp & diễn đạt tự nhiên.")
    c = signed_in("p18_speak@example.com")
    assert c.get(f"{CURR_URL}/coverage").status_code == 200

    res = c.post(
        f"{AI_URL}/speaking/feedback",
        json={
            "transcript": "Yesterday I go to the station and buy a ticket.",
            "target_prompt": "Describe your last trip.",
            "language_code": "en",
            "level_code": "A2",
        },
    )
    assert res.status_code == 200
    body = res.json()
    assert body["pronunciation_evaluated"] is False
    assert body["evaluation_scope"] == "text_grammar_vocabulary_expression"
    assert "không" in body["disclaimer"].lower() or "chưa" in body["disclaimer"].lower()
