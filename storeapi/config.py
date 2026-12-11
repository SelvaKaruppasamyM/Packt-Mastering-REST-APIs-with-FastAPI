from pydantic import BaseSettings
from typing import Optional

class BaseConfig(BaseSettings):
    """Base configuration class for the application."""

    class Config:
        env_file = ".env"

class GlobalConfig(BaseConfig):
    """Global configuration class for the application."""

    DATABASE_URL: Optional[str] = None
    DB_FORCE_ROLLBACK: Optional[bool] = False   