"""Environment/settings loader. Reads from .env via pydantic-settings."""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    FIREBASE_PROJECT_ID: str = "risklens-nagpur"
    FIREBASE_CREDENTIALS_PATH: str = "./firebase-service-account.json"
    FIREBASE_STORAGE_BUCKET: str = "risklens-nagpur.appspot.com"

    JWT_SECRET: str = "change-me"
    JWT_EXPIRY_MINUTES: int = 1440

    LLM_API_KEY: str = ""
    LLM_MODEL: str = ""
    AI_CONFIDENCE_HIGH_THRESHOLD: float = 0.85
    AI_CONFIDENCE_LOW_THRESHOLD: float = 0.50

    FRONTEND_URL: str = "http://localhost:3000"

    class Config:
        env_file = ".env"


settings = Settings()
