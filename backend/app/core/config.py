from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    cors_origins: list[str] = ["http://localhost:5173"]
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


settings = Settings()
