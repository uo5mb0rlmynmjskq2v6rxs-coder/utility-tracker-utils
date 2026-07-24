from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "Utility Tracker"
    secret_key: str
    database_url: str
    admin_username: str = "admin"
    admin_email: str = "admin@example.local"
    admin_password: str
    session_https_only: bool = False
    bills_path: str = "/data/bills"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

@lru_cache
def get_settings():
    return Settings()
settings = get_settings()
