from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    cors_origins: list[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]
    log_level: str = "INFO"
    environment: str = "production"
    database_url: str
    frontend_url: str = "http://localhost:5173"
    cookie_secure: bool = True
    session_days: int = 7
    smtp_host: str = ""
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    mail_from: str = ""

    @field_validator("database_url")
    @classmethod
    def normalize_database_url(cls, url: str) -> str:
        # Chuỗi Supabase bắt đầu bằng postgresql://, còn dự án dùng driver psycopg 3
        if url.startswith("postgresql://"):
            url = "postgresql+psycopg://" + url.removeprefix("postgresql://")
        if ".supabase." in url and "sslmode=" not in url:
            url += ("&" if "?" in url else "?") + "sslmode=require"
        return url


settings = Settings()
