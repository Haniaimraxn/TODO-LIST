from pydantic_settings import BaseSettings
import os


class Settings(BaseSettings):
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")
    secret_key: str = os.getenv("BETTER_AUTH_SECRET", "dev-secret-key-change-in-production")
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30  # 30 minutes for access token
    db_echo: bool = False  # Set to True to see SQL queries in logs
    
    class Config:
        env_file = ".env"


settings = Settings()