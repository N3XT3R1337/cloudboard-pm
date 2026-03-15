from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "CloudBoard PM"
    DATABASE_URL: str = "sqlite+aiosqlite:///./cloudboard.db"
    SECRET_KEY: str = "super-secret-key-change-in-production-abc123xyz"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440
    UPLOAD_DIR: str = "./uploads"

    class Config:
        env_file = ".env"


settings = Settings()
