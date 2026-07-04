"""
WebsitePulseAI Configuration

This module is responsible for loading and validating all application
configuration from environment variables.

Configuration values are read from the `.env` file using Pydantic Settings.

Author: Ayush
Project: WebsitePulseAI
"""

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Central application settings.

    Every configuration value used by the application should be defined here.
    Pydantic automatically loads matching values from the `.env` file.
    """

    # ------------------------------------------------------------------
    # Application
    # ------------------------------------------------------------------
    app_name: str = Field(default="WebsitePulseAI")
    app_version: str = Field(default="1.0.0")
    app_env: str = Field(default="development")
    debug: bool = Field(default=True)

    # ------------------------------------------------------------------
    # Server
    # ------------------------------------------------------------------
    host: str = Field(default="127.0.0.1")
    port: int = Field(default=8000)

    # ------------------------------------------------------------------
    # Logging
    # ------------------------------------------------------------------
    log_level: str = Field(default="INFO")
    log_file: str = Field(default="logs/application.log")

    # ------------------------------------------------------------------
    # Monitoring
    # ------------------------------------------------------------------
    check_interval: int = Field(default=60)
    max_concurrent_checks: int = Field(default=100)

    # ------------------------------------------------------------------
    # Pydantic Settings Configuration
    # ------------------------------------------------------------------
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """
    Return a cached Settings instance.

    Using @lru_cache ensures the configuration is loaded only once during
    application startup, avoiding repeated reads of the .env file.
    """
    return Settings()


# Singleton settings object used throughout the application.
settings = get_settings()