from pydantic import BaseSettings
from functools import lru_cache
from typing import Optional

from pydantic_settings import SettingsConfigDict

class BaseConfig(BaseSettings):
    """Base configuration class for the application."""
    ENV_STATE:Optional[str] = None
    class Config:
        env_file = ".env"

class GlobalConfig(BaseConfig):
    """Global configuration class for the application."""

    DATABASE_URL: Optional[str] = None
    DB_FORCE_ROLLBACK: Optional[bool] = False   

class DevConfig(GlobalConfig):
    """Development configuration class for the application."""
    model_config=SettingsConfigDict(env_prefix="DEV_")

class TestConfig(GlobalConfig):
    """Testing configuration class for the application."""
    DATABASE_URL: str = "sqlite:////test.db"  
    DB_FORCE_ROLLBACK: bool = True 
    #Reason for the Test_DB_URL is hardcoded because this is not a secret and 
    # anyone can run the pytest using that like other developers and 
    # we don't need to pollute the .env file  

    model_config=SettingsConfigDict(env_prefix="TEST_")

class ProdConfig(GlobalConfig):
    model_config=SettingsConfigDict(env_prefix="PROD_")

@lru_cache
def get_config(env_state: str):
    configs={"dev":DevConfig, "prod":ProdConfig, "test":TestConfig}
    return configs[env_state]()

config=get_config(BaseConfig().ENV_STATE)