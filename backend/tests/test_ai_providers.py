"""Unit tests for AI Provider adapters, fallback rules, cooldowns, and security guards."""

import httpx
import pytest

from app.services.ai_providers import (
    AIProviderManager,
    AllProvidersUnavailableError,
    ChatMessage,
    GeminiProvider,
    GroqProvider,
    ProviderAuthError,
    ProviderBadRequestError,
)
from app.services.ai_tutor import sanitize_ai_output, sanitize_user_text


def _mock_client_factory(handler):
    return lambda: httpx.Client(transport=httpx.MockTransport(handler))


def test_gemini_adapter_uses_header_not_url_and_parses_response():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["url"] = str(request.url)
        seen["key_header"] = request.headers.get("x-goog-api-key")
        return httpx.Response(
            200,
            json={
                "candidates": [{"content": {"parts": [{"text": "Hello A1 learner!"}]}}],
                "usageMetadata": {"promptTokenCount": 12, "candidatesTokenCount": 8},
            },
        )

    provider = GeminiProvider(
        api_key="gem-secret-key-1234",
        model="gemini-2.0-flash",
        client_factory=_mock_client_factory(handler),
    )
    res = provider.generate(
        system_prompt="You are an A1 tutor.",
        messages=[ChatMessage(role="user", content="Hi")],
    )
    assert res.text == "Hello A1 learner!"
    assert res.provider == "gemini"
    assert res.prompt_tokens == 12 and res.completion_tokens == 8
    assert seen["key_header"] == "gem-secret-key-1234"
    assert "gem-secret-key-1234" not in seen["url"]


def test_groq_adapter_uses_bearer_header_and_parses_response():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["auth"] = request.headers.get("authorization")
        return httpx.Response(
            200,
            json={
                "choices": [{"message": {"content": "Hi from Groq!"}}],
                "usage": {"prompt_tokens": 10, "completion_tokens": 5},
            },
        )

    provider = GroqProvider(
        api_key="groq-secret-key-5678",
        model="llama-3.1-8b-instant",
        client_factory=_mock_client_factory(handler),
    )
    res = provider.generate(
        system_prompt="You are an A1 tutor.",
        messages=[ChatMessage(role="user", content="Hi")],
    )
    assert res.text == "Hi from Groq!"
    assert res.provider == "groq"
    assert seen["auth"] == "Bearer groq-secret-key-5678"


def test_http_429_triggers_cooldown_and_groq_fallback():
    now_clock = [100.0]
    calls = {"gemini": 0, "groq": 0}

    def gemini_handler(_request: httpx.Request) -> httpx.Response:
        calls["gemini"] += 1
        return httpx.Response(429, json={"error": "quota exceeded"})

    def groq_handler(_request: httpx.Request) -> httpx.Response:
        calls["groq"] += 1
        return httpx.Response(200, json={"choices": [{"message": {"content": "Fallback OK"}}]})

    manager = AIProviderManager(
        providers=[
            GeminiProvider("gem-key", client_factory=_mock_client_factory(gemini_handler)),
            GroqProvider("groq-key", client_factory=_mock_client_factory(groq_handler)),
        ],
        cooldown_seconds=120,
        max_retries=1,
        clock=lambda: now_clock[0],
    )

    first = manager.generate(system_prompt="sys", messages=[ChatMessage("user", "hello")])
    assert first.provider == "groq" and first.used_fallback is True
    assert calls == {"gemini": 1, "groq": 1}

    # During cooldown, Gemini is skipped without wasting a request
    now_clock[0] += 30.0
    second = manager.generate(system_prompt="sys", messages=[ChatMessage("user", "hello again")])
    assert second.provider == "groq" and second.used_fallback is True
    assert calls == {"gemini": 1, "groq": 2}
    assert manager.status()["providers"][0]["in_cooldown"] is True


def test_timeout_retries_once_then_falls_back_to_groq():
    calls = {"gemini": 0, "groq": 0}

    def gemini_timeout(_request: httpx.Request) -> httpx.Response:
        calls["gemini"] += 1
        raise httpx.ReadTimeout("timed out")

    def groq_ok(_request: httpx.Request) -> httpx.Response:
        calls["groq"] += 1
        return httpx.Response(200, json={"choices": [{"message": {"content": "Recovered via Groq"}}]})

    manager = AIProviderManager(
        providers=[
            GeminiProvider("gem-key", client_factory=_mock_client_factory(gemini_timeout)),
            GroqProvider("groq-key", client_factory=_mock_client_factory(groq_ok)),
        ],
        cooldown_seconds=60,
        max_retries=1,
    )
    res = manager.generate(system_prompt="sys", messages=[ChatMessage("user", "hi")])
    assert res.provider == "groq" and res.used_fallback is True
    assert calls == {"gemini": 2, "groq": 1}


def test_invalid_api_key_and_bad_request_do_not_fallback():
    groq_called = [False]

    def groq_handler(_request: httpx.Request) -> httpx.Response:
        groq_called[0] = True
        return httpx.Response(200, json={"choices": [{"message": {"content": "Should not run"}}]})

    # 401 Auth error must NOT fallback
    auth_mgr = AIProviderManager(
        providers=[
            GeminiProvider("bad-key", client_factory=_mock_client_factory(lambda _: httpx.Response(401))),
            GroqProvider("groq-key", client_factory=_mock_client_factory(groq_handler)),
        ]
    )
    with pytest.raises(ProviderAuthError):
        auth_mgr.generate(system_prompt="sys", messages=[ChatMessage("user", "hi")])
    assert groq_called[0] is False

    # 400 Bad request must NOT fallback
    bad_mgr = AIProviderManager(
        providers=[
            GeminiProvider("good-key", client_factory=_mock_client_factory(lambda _: httpx.Response(400))),
            GroqProvider("groq-key", client_factory=_mock_client_factory(groq_handler)),
        ]
    )
    with pytest.raises(ProviderBadRequestError):
        bad_mgr.generate(system_prompt="sys", messages=[ChatMessage("user", "hi")])
    assert groq_called[0] is False


def test_all_providers_unavailable():
    unconfigured = AIProviderManager(providers=[GeminiProvider(""), GroqProvider("")])
    assert unconfigured.status()["available"] is False
    with pytest.raises(AllProvidersUnavailableError):
        unconfigured.generate(system_prompt="sys", messages=[ChatMessage("user", "hi")])

    both_down = AIProviderManager(
        providers=[
            GeminiProvider("g1", client_factory=_mock_client_factory(lambda _: httpx.Response(503))),
            GroqProvider("g2", client_factory=_mock_client_factory(lambda _: httpx.Response(429))),
        ],
        max_retries=0,
    )
    with pytest.raises(AllProvidersUnavailableError):
        both_down.generate(system_prompt="sys", messages=[ChatMessage("user", "hi")])


def test_input_and_output_sanitization():
    assert sanitize_user_text("  Hello\x00world\x07  ") == "Helloworld"
    assert len(sanitize_user_text("a" * 2000, max_length=1500)) == 1500
    redacted = sanitize_ai_output("Key is super-secret-token-999!", secrets=("super-secret-token-999",))
    assert "super-secret-token-999" not in redacted
    assert "[REDACTED]" in redacted
