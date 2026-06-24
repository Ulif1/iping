from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List, Optional
import os

class Settings(BaseSettings):
    CHECK_INTERVAL: int = 60
    SOURCES: List[str] = ["https://ifconfig.me", "https://api.ipify.org"]
    ENABLE_IPV4: bool = True
    ENABLE_IPV6: bool = False
    WEBHOOK_URL: Optional[str] = None
    DISCORD_WEBHOOK_URL: Optional[str] = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()
