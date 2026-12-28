"""PostgreSQL integration, security, isolation, and mode tests for /api/v1/ai-tutor."""

from concurrent.futures import ThreadPoolExecutor
import time

import httpx
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select

from app.api.ai_tutor import get_provider_manager
from app.core.config import settings
from app.db.session import SessionLocal
from app.main import app
from app.models.ai_tutor import AIConversation, AIMessage, AIUsageLog
from app.services.ai_providers import AIProviderManager, GeminiProvider, GroqProvider
from tests.test_auth import clean, signed_in  # noqa: F401
from tests.test_study import API, learner

URL = f"{API}/ai-tutor"


def _client_factory(handler):
    return lambda: httpx.Client(transport=httpx.MockTransport(handler))


def _override_manager(manager: AIProviderManager):
    app.dependency_overrides[get_provider_manager] = lambda: manager


@pytest.fixture(autouse=True)
def reset_overrides():
    yield
    app.dependency_overrides.clear()


def test_ai_tutor_requires_authentication():
    anon = TestClient(app)
    assert anon.get(f"{URL}/status").status_code == 401
    assert anon.get(f"{URL}/conversations").status_code == 401
    assert anon.post(f"{URL}/conversations", json={"mode": "chat"}).status_code == 401
    assert anon.post(f"{URL}/writing/check", json={"text": "Hello"}).status_code == 401
    assert anon.post(f"{URL}/vocabulary/practice", json={"word": "mother"}).status_code == 401


def test_status_exposes_no_secrets_and_loads_real_a1_context():
    manager = AIProviderManager(
        providers=[
            GeminiProvider("secret-gemini-key-xyz"),
            GroqProvider("secret-groq-key-xyz"),
        ]
    )
    _override_manager(manager)
    c = learner("a1@example.com", "en", "CEFR", "A1")
    c.post(f"{API}/study/words/en:mother/review", json={"rating": "again"})

    r = c.get(f"{URL}/status")
    assert r.status_code == 200
    body = r.json()
    raw = r.text
    assert "secret-gemini-key-xyz" not in raw
    assert "secret-groq-key-xyz" not in raw
    assert body["cefr_scope"] == "A1"
    assert body["provider_status"]["available"] is True
    assert len(body["learner_context"]["official_a1_words"]) == 5


def test_primary_gemini_persistence_and_strict_user_isolation():
    def gemini_ok(_req: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json={"candidates": [{"content": {"parts": [{"text": "A1 reply: 'is' goes with 'she'."}]}}]},
        )

    _override_manager(
        AIProviderManager(
            providers=[
                GeminiProvider("gem-test-key", client_factory=_client_factory(gemini_ok)),
                GroqProvider("groq-test-key"),
            ]
        )
    )
    a, b = signed_in("a@example.com"), signed_in("b@example.com")

    # Reject non-A1 CEFR scope and invalid conversation topic
    assert a.post(f"{URL}/conversations", json={"mode": "chat", "cefr_level": "B2"}).status_code == 422
    assert a.post(f"{URL}/conversations", json={"mode": "conversation", "topic": "invalid_topic"}).status_code == 422

    conv = a.post(f"{URL}/conversations", json={"mode": "chat"}).json()
    cid = conv["id"]

    turn = a.post(f"{URL}/conversations/{cid}/messages", json={"content": "Khi nào dùng is?"})
    assert turn.status_code == 200
    data = turn.json()
    assert data["used_fallback"] is False
    assert data["assistant_message"]["provider"] == "gemini"
    assert data["usage"]["used_today"] == 1

    # Conversation detail persisted in DB
    detail = a.get(f"{URL}/conversations/{cid}").json()
    assert len(detail["messages"]) == 2

    # User B cannot read, message, or delete User A's conversation
    assert b.get(f"{URL}/conversations").json() == []
    assert b.get(f"{URL}/conversations/{cid}").status_code == 404
    assert b.post(f"{URL}/conversations/{cid}/messages", json={"content": "hack"}).status_code == 404
    assert b.delete(f"{URL}/conversations/{cid}").status_code == 404

    # User A can delete their own conversation
    assert a.delete(f"{URL}/conversations/{cid}").status_code == 200
    assert a.get(f"{URL}/conversations/{cid}").status_code == 404


def test_groq_fallback_writing_and_vocabulary_modes():
    def gemini_429(_req: httpx.Request) -> httpx.Response:
        return httpx.Response(429)

    def groq_ok(_req: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json={"choices": [{"message": {"content": "Corrected: She is my mother."}}]},
        )

    _override_manager(
        AIProviderManager(
            providers=[
                GeminiProvider("gem-key", client_factory=_client_factory(gemini_429)),
                GroqProvider("groq-key", client_factory=_client_factory(groq_ok)),
            ],
            cooldown_seconds=120,
        )
    )
    c = learner("writer@example.com", "en", "CEFR", "A1")

    w = c.post(f"{URL}/writing/check", json={"text": "She am my mother."})
    assert w.status_code == 200
    w_data = w.json()
    assert w_data["used_fallback"] is True
    assert w_data["assistant_message"]["provider"] == "groq"
    assert w_data["conversation"]["mode"] == "writing"

    v = c.post(f"{URL}/vocabulary/practice", json={"word": "mother"})
    assert v.status_code == 200
    assert v.json()["conversation"]["mode"] == "vocabulary"

    with SessionLocal() as db:
        statuses = list(db.scalars(select(AIUsageLog.status)))
        assert statuses == ["fallback", "fallback"]


def test_all_providers_unavailable_prevents_duplicate_messages():
    _override_manager(AIProviderManager(providers=[GeminiProvider(""), GroqProvider("")]))
    c = signed_in("down@example.com")
    cid = c.post(f"{URL}/conversations", json={"mode": "learning"}).json()["id"]

    res = c.post(f"{URL}/conversations/{cid}/messages", json={"content": "Giải thích thì hiện tại đơn"})
    assert res.status_code == 503

    # No orphaned or duplicate user message should be persisted when provider fails
    with SessionLocal() as db:
        assert db.scalars(select(AIMessage)).all() == []


def test_input_validation_rate_limit_and_daily_limit(monkeypatch):
    def gemini_ok(_req: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json={"candidates": [{"content": {"parts": [{"text": "OK A1"}]}}]},
        )

    _override_manager(
        AIProviderManager(
            providers=[GeminiProvider("gem-key", client_factory=_client_factory(gemini_ok))]
        )
    )
    c = signed_in("limits@example.com")
    cid = c.post(f"{URL}/conversations", json={"mode": "chat"}).json()["id"]

    # Empty or oversized content rejected with 422
    assert c.post(f"{URL}/conversations/{cid}/messages", json={"content": "   "}).status_code == 422
    assert c.post(f"{URL}/conversations/{cid}/messages", json={"content": "a" * 1501}).status_code == 422

    # Enforce daily usage limit
    monkeypatch.setattr(settings, "ai_daily_message_limit", 2)
    monkeypatch.setattr(settings, "ai_rate_limit_per_minute", 10)
    assert c.post(f"{URL}/conversations/{cid}/messages", json={"content": "msg 1"}).status_code == 200
    assert c.post(f"{URL}/conversations/{cid}/messages", json={"content": "msg 2"}).status_code == 200
    assert c.post(f"{URL}/conversations/{cid}/messages", json={"content": "msg 3"}).status_code == 429

    # Enforce per-minute rate limit with accurate 1-minute message
    c2 = signed_in("rate@example.com")
    cid2 = c2.post(f"{URL}/conversations", json={"mode": "chat"}).json()["id"]
    monkeypatch.setattr(settings, "ai_daily_message_limit", 50)
    monkeypatch.setattr(settings, "ai_rate_limit_per_minute", 2)
    assert c2.post(f"{URL}/conversations/{cid2}/messages", json={"content": "r1"}).status_code == 200
    assert c2.post(f"{URL}/conversations/{cid2}/messages", json={"content": "r2"}).status_code == 200
    r3 = c2.post(f"{URL}/conversations/{cid2}/messages", json={"content": "r3"})
    assert r3.status_code == 429
    assert "1 phút" in r3.json()["detail"]
    assert "15 phút" not in r3.json()["detail"]


def test_concurrent_requests_cannot_bypass_daily_quota(monkeypatch):
    def slow_gemini(_req: httpx.Request) -> httpx.Response:
        time.sleep(0.12)
        return httpx.Response(
            200,
            json={"candidates": [{"content": {"parts": [{"text": "Concurrent OK"}]}}]},
        )

    _override_manager(
        AIProviderManager(
            providers=[GeminiProvider("gem-key", client_factory=_client_factory(slow_gemini))]
        )
    )
    c = signed_in("race@example.com")
    cookie = c.cookies.get("session")
    cid = c.post(f"{URL}/conversations", json={"mode": "chat"}).json()["id"]

    monkeypatch.setattr(settings, "ai_daily_message_limit", 2)
    monkeypatch.setattr(settings, "ai_rate_limit_per_minute", 20)

    def fire(idx: int) -> int:
        client = TestClient(app)
        client.cookies.set("session", cookie)
        return client.post(f"{URL}/conversations/{cid}/messages", json={"content": f"ping {idx}"}).status_code

    with ThreadPoolExecutor(max_workers=5) as pool:
        codes = list(pool.map(fire, range(5)))

    assert codes.count(200) == 2
    assert codes.count(429) == 3
    assert c.get(f"{URL}/status").json()["usage"]["used_today"] == 2


def test_failed_writing_and_vocab_leave_no_orphan_conversations_or_quota_charge():
    _override_manager(AIProviderManager(providers=[GeminiProvider(""), GroqProvider("")]))
    c = signed_in("noorphan@example.com")

    assert c.post(f"{URL}/writing/check", json={"text": "She am happy."}).status_code == 503
    assert c.post(f"{URL}/vocabulary/practice", json={"word": "mother"}).status_code == 503
    assert c.get(f"{URL}/status").json()["usage"]["used_today"] == 0

    with SessionLocal() as db:
        assert db.scalars(select(AIConversation)).all() == []
        assert db.scalars(select(AIMessage)).all() == []

