from pathlib import Path
from pydantic_settings import BaseSettings
from pydantic import ConfigDict

BASE_PATH = Path(__file__).resolve().parent.parent.parent


class Setting(BaseSettings):
    model_config = ConfigDict(env_file = BASE_PATH / ".env")
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    REDIS_URL: str = "redis://localhost:6379/0"
    CACHE_TTL_BOOKS: int = 60
    DATABASE_URL: str = f"sqlite+aiosqlite:///{BASE_PATH}/books.db"
    CELERY_BROKER_URL: str = "amqp://guest:guest@localhost:5672//"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/1"
    SMTP_USER: str = "test@test.ru"
    SMTP_PASS: str = "XXX"
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 465
    # @property
    # def db_url(self) -> str:
    #     return self.DATABASE_URL


setting = Setting()