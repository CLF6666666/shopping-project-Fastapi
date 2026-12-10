import os
from pydantic_settings import BaseSettings, SettingsConfigDict


class BaseConfig(BaseSettings):
    app_name: str
    debug: bool
    database_url: str
    test_database_url: str
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int


class DevSettings(BaseConfig):
    model_config = SettingsConfigDict(
        env_file=".env.dev",
        env_file_encoding="utf-8",
        extra="ignore",
    )


class TestSettings(BaseConfig):
    model_config = SettingsConfigDict(
        env_file=".env.test",
        env_file_encoding="utf-8",
        extra="ignore",
    )


env = os.getenv("APP_ENV", "dev")
settings = TestSettings() if env == "test" else DevSettings()
