from pydantic import BaseSettings

class Settings(BaseSettings):
    telegram_token: str
    database_url: str = "sqlite:///./data/db.sqlite3"
    default_locale: str = "ar"
    media_path: str = "./media"

    class Config:
        env_file = ".env"

settings = Settings()
