from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/agriguard"
    REDIS_URL: str = "redis://localhost:6379/0"
    YOLO_MODEL_PATH: str = "app/ml/models/best.pt"
    YOLO_CONFIDENCE_THRESHOLD: float = 0.45
    SECRET_KEY: str = "change-this-in-production"
    ENVIRONMENT: str = "development"
    CORS_ORIGINS: List[str] = ["http://localhost:3000"]
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()