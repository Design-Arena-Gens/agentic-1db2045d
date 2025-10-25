from pydantic_settings import BaseSettings
from pydantic import AnyUrl
from typing import Optional

class Settings(BaseSettings):
    app_name: str = "JEWELIA API"
    environment: str = "development"
    secret_key: str = "change-me"
    access_token_expire_minutes: int = 60 * 24

    # Use /tmp for serverless write access by default
    database_url: str = "sqlite:////tmp/app.sqlite"

    # CORS
    cors_origins: str = "*"

    # Pagination defaults
    default_page_size: int = 20
    max_page_size: int = 100

    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()