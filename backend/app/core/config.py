import os

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    cors_origins: list[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]
    log_level: str = "INFO"
    environment: str = "production"
    database_url: str
    database_url_unpooled: str = ""
    frontend_url: str = "http://localhost:5173"
    cookie_secure: bool = True
    session_days: int = 7
    smtp_host: str = ""
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    mail_from: str = ""
    # AI Tutor (Part 10) — API keys must only live in backend environment variables
    gemini_api_key: str = ""
    gemini_model: str = "gemini-flash-lite-latest"
    gemini_base_url: str = "https://generativelanguage.googleapis.com/v1beta"
    groq_api_key: str = ""
    groq_model: str = "openai/gpt-oss-20b"
    groq_base_url: str = "https://api.groq.com/openai/v1"
    ai_timeout_seconds: float = 20.0
    ai_cooldown_seconds: int = 120
    ai_max_retries: int = 1
    ai_rate_limit_per_minute: int = 12
    ai_daily_message_limit: int = 50
    ai_max_context_messages: int = 12
    # Notifications & Reminder Scheduler (Part 11)
    scheduler_enabled: bool = not bool(os.getenv("VERCEL"))
    scheduler_interval_seconds: int = 60
    default_timezone: str = "Asia/Ho_Chi_Minh"
    # Serverless schema bootstrap (off locally; enable via AUTO_MIGRATE=true on Vercel)
    auto_migrate: bool = False
    # Opt-in auto-verification ONLY when SMTP is not configured
    auto_verify_when_no_smtp: bool = False

    @field_validator("database_url", "database_url_unpooled")
    @classmethod
    def normalize_database_url(cls, url: str) -> str:
        if not url:
            return url
        # Normalize standard postgres(ql):// URLs to psycopg 3 driver
        if url.startswith("postgres://"):
            url = "postgresql+psycopg://" + url.removeprefix("postgres://")
        elif url.startswith("postgresql://"):
            url = "postgresql+psycopg://" + url.removeprefix("postgresql://")
        if (".supabase." in url or ".neon.tech" in url) and "sslmode=" not in url:
            url += ("&" if "?" in url else "?") + "sslmode=require"
        return url

    @property
    def is_serverless_production(self) -> bool:
        return bool(os.getenv("VERCEL")) and self.environment == "production"

    @property
    def smtp_configured(self) -> bool:
        return bool(self.smtp_host.strip())


settings = Settings()
