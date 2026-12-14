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

    CLOUD_SQL_INSTANCE_CONNECTION_NAME: str
    DB_NAME: str
    DB_USER: str
    DB_PASSWORD: str

    PROJECT_ID : str
    SUBSCRIPTION_ID : str
    KEY_PATH : str
    SERVICE_ACCOUNT : str
    REDIS_URL : str

    OLLAMA_HOST : str
    MODEL_NAME : str

settings = Settings()
