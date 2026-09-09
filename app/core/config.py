from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    app_name: str = "WebsitePulseAI"
    environment: str = "development"
    debug: bool = False
    secret_key: str = Field(min_length=16)
    database_url: str
    host: str = "0.0.0.0"
    port: int = 8000
    log_level: str = "INFO"
    session_cookie: str = "websitepulseai_session"
    session_max_age: int = 86400
    monitor_enabled: bool = True
    monitor_interval_seconds: int = 60
    monitor_concurrency: int = 20
    http_timeout_seconds: int = 20
    user_agent: str = "WebsitePulseAI/1.0"
    smtp_host: str = ""
    smtp_port: int = 587
    smtp_username: str = ""
    smtp_password: str = ""
    smtp_from: str = ""
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
