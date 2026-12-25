from typing import Optional

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    DATABASE_URL: Optional[str] = None
    DB_LOGS: bool = False
    DB_POOL_SIZE: int = 5
    DB_MAX_OVERFLOW: int = 10
    DB_POOL_TIMEOUT: int = 30
    DB_POOL_RECYCLE: int = 1800

    CLOUD_SQL_INSTANCE_CONNECTION_NAME: Optional[str] = None
    DB_NAME: Optional[str] = None
    DB_USER: Optional[str] = None
    DB_PASSWORD: Optional[str] = None

    PROJECT_ID: Optional[str] = None
    SUBSCRIPTION_ID: Optional[str] = None
    KEY_PATH: Optional[str] = None
    SERVICE_ACCOUNT: Optional[str] = None
    REDIS_URL: Optional[str] = None

    OLLAMA_HOST: Optional[str] = None
    MODEL_NAME: Optional[str] = None

    PUBSUB_PUSH_AUDIENCE: Optional[str] = None
    PUBSUB_PUSH_SA_EMAIL: Optional[str] = None


settings = Settings()
