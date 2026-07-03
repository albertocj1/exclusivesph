import os
from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings

load_dotenv()


class Settings(BaseSettings):
    SUPABASE_URL: str = Field(
        default_factory=lambda: os.getenv("SUPABASE_URL", "")
    )
    # Automatically map SUPABASE_SERVICE_ROLE_KEY from .env to SUPABASE_KEY
    SUPABASE_KEY: str = Field(
        default_factory=lambda: os.getenv("SUPABASE_SERVICE_ROLE_KEY", ""),
        validation_alias="SUPABASE_SERVICE_ROLE_KEY",
    )

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()