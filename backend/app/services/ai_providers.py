"""Provider-independent AI client abstraction with Gemini primary and Groq fallback.

Design rules:
- All API calls happen strictly server-side via httpx.
- API keys are sent in request headers only (never in URL query strings, logs, or API responses).
- Fallback only triggers for eligible temporary failures (HTTP 429 / quota exhaustion,
  5xx transient outages, timeouts, network errors) or when the primary is unconfigured/in cooldown.
- Permanent configuration/request errors (HTTP 401/403 invalid API key, HTTP 400/422 malformed
  request) fail fast and do NOT switch providers.
"""

from __future__ import annotations

import logging
import time
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, Callable

import httpx

logger = logging.getLogger("bearlingo.ai")


@dataclass(frozen=True)
class ChatMessage:
    role: str  # "user" | "assistant"
    content: str


@dataclass(frozen=True)
class ProviderResponse:
    text: str
    provider: str
    model: str
    prompt_tokens: int = 0
    completion_tokens: int = 0
    latency_ms: int = 0
    used_fallback: bool = False


class AIProviderError(Exception):
    """Base error for AI provider failures."""

    def __init__(self, message: str, provider: str, status_code: int | None = None):
        super().__init__(message)
        self.provider = provider
        self.status_code = status_code


class ProviderNotConfiguredError(AIProviderError):
    """Provider has no API key configured."""


class ProviderAuthError(AIProviderError):
    """HTTP 401/403 invalid API key or permission error (do NOT fallback)."""


class ProviderBadRequestError(AIProviderError):
    """HTTP 400/422 malformed payload or unsupported parameters (do NOT fallback)."""


class ProviderRateLimitError(AIProviderError):
    """HTTP 429 rate limit or quota exhausted (eligible for cooldown + fallback)."""


class ProviderTransientError(AIProviderError):
    """HTTP 5xx, timeout, or transient network error (eligible for limited retry + fallback)."""


class AllProvidersUnavailableError(Exception):
    """Raised when no configured provider can currently serve the request."""


def _classify_http_error(provider: str, status_code: int) -> AIProviderError:
    if status_code in (401, 403):
        return ProviderAuthError(
            f"Provider {provider} rejected authentication (HTTP {status_code}).",
            provider=provider,
            status_code=status_code,
        )
    if status_code == 429:
        return ProviderRateLimitError(
            f"Provider {provider} rate limit or quota exceeded (HTTP 429).",
            provider=provider,
            status_code=429,
        )
    if status_code in (400, 404, 422):
        return ProviderBadRequestError(
            f"Provider {provider} rejected request (HTTP {status_code}).",
            provider=provider,
            status_code=status_code,
        )
    if status_code >= 500 or status_code == 408:
        return ProviderTransientError(
            f"Provider {provider} temporary server error (HTTP {status_code}).",
            provider=provider,
            status_code=status_code,
        )
    return ProviderTransientError(
        f"Provider {provider} unexpected error (HTTP {status_code}).",
        provider=provider,
        status_code=status_code,
    )


class BaseAIProvider(ABC):
    name: str
    model: str

    @property
    @abstractmethod
    def is_configured(self) -> bool:
        """Whether this provider has a non-empty API key configured."""

    @abstractmethod
    def generate(
        self,
        *,
        system_prompt: str,
        messages: list[ChatMessage],
        max_tokens: int = 700,
        temperature: float = 0.4,
    ) -> ProviderResponse:
        """Send a completion request and return a normalized ProviderResponse."""


class GeminiProvider(BaseAIProvider):
    """Google Gemini REST API adapter (primary provider)."""

    name = "gemini"

    def __init__(
        self,
        api_key: str,
        model: str = "gemini-flash-lite-latest",
        base_url: str = "https://generativelanguage.googleapis.com/v1beta",
        timeout: float = 20.0,
        client_factory: Callable[[], httpx.Client] | None = None,
    ):
        self._api_key = (api_key or "").strip()
        self.model = model
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout
        self._client_factory = client_factory

    @property
    def is_configured(self) -> bool:
        return bool(self._api_key)

    def _client(self) -> httpx.Client:
        if self._client_factory is not None:
            return self._client_factory()
        return httpx.Client(timeout=self._timeout)

    def generate(
        self,
        *,
        system_prompt: str,
        messages: list[ChatMessage],
        max_tokens: int = 700,
        temperature: float = 0.4,
    ) -> ProviderResponse:
        if not self.is_configured:
            raise ProviderNotConfiguredError("Gemini API key is not configured.", provider=self.name)

        url = f"{self._base_url}/models/{self.model}:generateContent"
        contents = [
            {
                "role": "model" if m.role == "assistant" else "user",
                "parts": [{"text": m.content}],
            }
            for m in messages
        ]
        payload: dict[str, Any] = {
            "system_instruction": {"parts": [{"text": system_prompt}]},
            "contents": contents,
            "generationConfig": {
                "temperature": temperature,
                "maxOutputTokens": max_tokens,
            },
        }
        headers = {
            "Content-Type": "application/json",
            "x-goog-api-key": self._api_key,
        }

        started = time.monotonic()
        try:
            with self._client() as client:
                resp = client.post(url, json=payload, headers=headers)
        except httpx.TimeoutException as exc:
            raise ProviderTransientError("Gemini request timed out.", provider=self.name) from exc
        except httpx.HTTPError as exc:
            raise ProviderTransientError("Gemini network error.", provider=self.name) from exc

        latency_ms = int((time.monotonic() - started) * 1000)
        if resp.status_code != 200:
            raise _classify_http_error(self.name, resp.status_code)

        try:
            data = resp.json()
            candidates = data.get("candidates") or []
            parts = candidates[0]["content"]["parts"]
            text = "".join(p.get("text", "") for p in parts).strip()
        except (ValueError, KeyError, IndexError, TypeError) as exc:
            raise ProviderTransientError("Gemini returned an unreadable response.", provider=self.name) from exc

        if not text:
            raise ProviderTransientError("Gemini returned an empty response.", provider=self.name)

        usage = data.get("usageMetadata") or {}
        return ProviderResponse(
            text=text,
            provider=self.name,
            model=self.model,
            prompt_tokens=int(usage.get("promptTokenCount") or 0),
            completion_tokens=int(usage.get("candidatesTokenCount") or 0),
            latency_ms=latency_ms,
        )


class GroqProvider(BaseAIProvider):
    """Groq OpenAI-compatible REST API adapter (backup provider)."""

    name = "groq"

    def __init__(
        self,
        api_key: str,
        model: str = "openai/gpt-oss-20b",
        base_url: str = "https://api.groq.com/openai/v1",
        timeout: float = 20.0,
        client_factory: Callable[[], httpx.Client] | None = None,
    ):
        self._api_key = (api_key or "").strip()
        self.model = model
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout
        self._client_factory = client_factory

    @property
    def is_configured(self) -> bool:
        return bool(self._api_key)

    def _client(self) -> httpx.Client:
        if self._client_factory is not None:
            return self._client_factory()
        return httpx.Client(timeout=self._timeout)

    def generate(
        self,
        *,
        system_prompt: str,
        messages: list[ChatMessage],
        max_tokens: int = 700,
        temperature: float = 0.4,
    ) -> ProviderResponse:
        if not self.is_configured:
            raise ProviderNotConfiguredError("Groq API key is not configured.", provider=self.name)

        url = f"{self._base_url}/chat/completions"
        oai_messages = [{"role": "system", "content": system_prompt}] + [
            {"role": "assistant" if m.role == "assistant" else "user", "content": m.content}
            for m in messages
        ]
        payload = {
            "model": self.model,
            "messages": oai_messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self._api_key}",
        }

        started = time.monotonic()
        try:
            with self._client() as client:
                resp = client.post(url, json=payload, headers=headers)
        except httpx.TimeoutException as exc:
            raise ProviderTransientError("Groq request timed out.", provider=self.name) from exc
        except httpx.HTTPError as exc:
            raise ProviderTransientError("Groq network error.", provider=self.name) from exc

        latency_ms = int((time.monotonic() - started) * 1000)
        if resp.status_code != 200:
            raise _classify_http_error(self.name, resp.status_code)

        try:
            data = resp.json()
            text = (data["choices"][0]["message"]["content"] or "").strip()
        except (ValueError, KeyError, IndexError, TypeError) as exc:
            raise ProviderTransientError("Groq returned an unreadable response.", provider=self.name) from exc

        if not text:
            raise ProviderTransientError("Groq returned an empty response.", provider=self.name)

        usage = data.get("usage") or {}
        return ProviderResponse(
            text=text,
            provider=self.name,
            model=self.model,
            prompt_tokens=int(usage.get("prompt_tokens") or 0),
            completion_tokens=int(usage.get("completion_tokens") or 0),
            latency_ms=latency_ms,
        )


class AIProviderManager:
    """Manages ordered providers with cooldowns, bounded retries, and strict fallback rules."""

    def __init__(
        self,
        providers: list[BaseAIProvider],
        *,
        cooldown_seconds: int = 120,
        max_retries: int = 1,
        clock: Callable[[], float] = time.monotonic,
    ):
        self._providers = providers
        self._cooldown_seconds = max(0, cooldown_seconds)
        self._max_retries = max(0, max_retries)
        self._clock = clock
        self._cooldown_until: dict[str, float] = {}

    def reset_cooldowns(self) -> None:
        self._cooldown_until.clear()

    def _in_cooldown(self, name: str) -> bool:
        return self._clock() < self._cooldown_until.get(name, 0.0)

    def _trip_cooldown(self, name: str) -> None:
        if self._cooldown_seconds > 0:
            self._cooldown_until[name] = self._clock() + self._cooldown_seconds

    def status(self) -> dict[str, Any]:
        """Return safe, key-free status of all providers."""
        now_t = self._clock()
        items = []
        any_available = False
        for p in self._providers:
            until = self._cooldown_until.get(p.name, 0.0)
            rem = max(0, int(round(until - now_t)))
            available = p.is_configured and rem == 0
            any_available = any_available or available
            items.append({
                "name": p.name,
                "model": p.model,
                "configured": p.is_configured,
                "in_cooldown": rem > 0,
                "cooldown_remaining_seconds": rem,
                "available": available,
            })
        return {"available": any_available, "providers": items}

    def generate(
        self,
        *,
        system_prompt: str,
        messages: list[ChatMessage],
        max_tokens: int = 700,
        temperature: float = 0.4,
    ) -> ProviderResponse:
        configured = [p for p in self._providers if p.is_configured]
        if not configured:
            raise AllProvidersUnavailableError(
                "AI Tutor hiện chưa được cấu hình khóa API trên máy chủ."
            )

        primary_name = self._providers[0].name if self._providers else ""
        last_error: AIProviderError | None = None

        for provider in configured:
            if self._in_cooldown(provider.name):
                logger.info("Skipping AI provider %s (in cooldown).", provider.name)
                continue

            attempts = 0
            while attempts <= self._max_retries:
                attempts += 1
                try:
                    res = provider.generate(
                        system_prompt=system_prompt,
                        messages=messages,
                        max_tokens=max_tokens,
                        temperature=temperature,
                    )
                    return ProviderResponse(
                        text=res.text,
                        provider=res.provider,
                        model=res.model,
                        prompt_tokens=res.prompt_tokens,
                        completion_tokens=res.completion_tokens,
                        latency_ms=res.latency_ms,
                        used_fallback=(provider.name != primary_name),
                    )
                except (ProviderAuthError, ProviderBadRequestError) as exc:
                    # Permanent config/request error: fail fast, DO NOT switch providers
                    logger.error(
                        "Permanent error from AI provider %s (status=%s); fallback disabled.",
                        provider.name,
                        exc.status_code,
                    )
                    raise
                except ProviderRateLimitError as exc:
                    # Eligible temporary quota/rate limit: trip cooldown and fallback immediately
                    logger.warning("AI provider %s hit HTTP 429; entering cooldown.", provider.name)
                    self._trip_cooldown(provider.name)
                    last_error = exc
                    break
                except ProviderTransientError as exc:
                    logger.warning(
                        "Transient error from AI provider %s (attempt %d/%d).",
                        provider.name,
                        attempts,
                        self._max_retries + 1,
                    )
                    last_error = exc
                    if attempts > self._max_retries:
                        self._trip_cooldown(provider.name)
                        break

        raise AllProvidersUnavailableError(
            "Dịch vụ AI Tutor hiện đang tạm thời quá tải hoặc không khả dụng. Vui lòng thử lại sau ít phút."
        ) from last_error


def build_default_manager(app_settings: Any) -> AIProviderManager:
    """Construct the default Gemini (primary) -> Groq (backup) provider manager from Settings."""
    return AIProviderManager(
        providers=[
            GeminiProvider(
                api_key=app_settings.gemini_api_key,
                model=app_settings.gemini_model,
                base_url=app_settings.gemini_base_url,
                timeout=app_settings.ai_timeout_seconds,
            ),
            GroqProvider(
                api_key=app_settings.groq_api_key,
                model=app_settings.groq_model,
                base_url=app_settings.groq_base_url,
                timeout=app_settings.ai_timeout_seconds,
            ),
        ],
        cooldown_seconds=app_settings.ai_cooldown_seconds,
        max_retries=app_settings.ai_max_retries,
    )
