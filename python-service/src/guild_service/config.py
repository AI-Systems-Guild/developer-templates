from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="GUILD_", case_sensitive=False, extra="ignore")

    service_name: str = "guild-python-service"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"
    otel_enabled: bool = False
    otlp_endpoint: str | None = None


@lru_cache
def get_settings() -> Settings:
    return Settings()
