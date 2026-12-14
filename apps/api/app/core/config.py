from typing import Literal
from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file="../../.env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    environment: Literal["development", "staging", "production"] = "development"
    app_name: str = "HarmonyDent API"

    database_url: SecretStr
    redis_url: SecretStr

    jwt_secret_key: SecretStr = Field(min_length=32)
    field_encryption_key: SecretStr = Field(min_length=32)

    cors_origins: list[str] = ["http://localhost:3000"]

    @property
    def is_production(self) -> bool:
        return self.environment == "production"


settings = Settings()