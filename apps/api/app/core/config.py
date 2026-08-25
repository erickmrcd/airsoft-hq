from functools import lru_cache
from typing import Literal, Self

from pydantic import SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env", "../../.env"),
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    app_env: Literal["development", "test", "production"] = "development"
    app_debug: bool = False
    database_url_override: str | None = None
    app_secret: SecretStr = SecretStr("demo-secret-change-in-production")
    cors_origins: str = (
        "http://localhost:5173,http://127.0.0.1:5173,"
        "http://localhost:3000,http://127.0.0.1:3000,http://localhost:8080"
    )

    postgres_db: str = "airsoft_hq"
    postgres_user: str = "airsoft"
    postgres_password: SecretStr = SecretStr("change-me")
    postgres_host: str = "postgres"
    postgres_port: int = 5432

    @model_validator(mode="after")
    def validate_production_settings(self) -> Self:
        if self.app_env != "production":
            return self
        if self.app_debug:
            raise ValueError("APP_DEBUG must be false in production")
        if self.postgres_password.get_secret_value() == "change-me":
            raise ValueError("POSTGRES_PASSWORD must be changed in production")
        return self

    @property
    def database_url(self) -> str:
        if self.database_url_override:
            return self.database_url_override
        return URL.create(
            drivername="postgresql+psycopg",
            username=self.postgres_user,
            password=self.postgres_password.get_secret_value(),
            host=self.postgres_host,
            port=self.postgres_port,
            database=self.postgres_db,
        ).render_as_string(hide_password=False)


@lru_cache
def get_settings() -> Settings:
    return Settings()
