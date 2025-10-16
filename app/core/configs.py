from typing import List, Optional
from pydantic_settings import BaseSettings
from pydantic import field_validator

class Settings(BaseSettings):
    '''Settings for the application.'''
    # API
    VERSION: str = "1.0.0"

    # Database Configurations
    DATABASE: Optional[str] = None

    @field_validator('DATABASE')
    def validate_database_url(cls, v):
        if not v:
            raise ValueError("DATABASE must be set")
        return v

    # Security Configurations
    SECRET_KEY: Optional[str] = None
    ALGORITHM: str = "HS256"
    TOKEN_EXPIRATION: int = 7

    @field_validator('SECRET_KEY')
    def validate_secret_key(cls, v):
        if not v or len(v) < 32:
            raise ValueError("SECRET_KEY must be at least 32 characters")
        return v

    # CORS
    ALLOWED_ORIGINS: List[str] = [
      "http://localhost",
      "http://localhost:*",
      "https://localhost",
      "https://localhost:*",
    ]

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
