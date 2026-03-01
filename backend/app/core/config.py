from pydantic_settings import BaseSettings
from typing import List, Optional


class Settings(BaseSettings):
    APP_NAME: str = "Application Backend API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    DATABASE_URL: str = "sqlite:///./database.sqlite"
    
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_HOURS: int = 24
    
    CORS_ORIGINS: List[str] = ["*"]
    
    MOONSHOT_API_KEY: Optional[str] = None
    MOONSHOT_MODEL: str = "moonshot-v1-8k"
    OPENAI_API_KEY: Optional[str] = None
    TAVILY_API_KEY: Optional[str] = None
    EMBEDDING_MODEL_NAME_PATH: Optional[str] = None
    EMBEDDING_MODEL_CACHE_PATH: Optional[str] = None
    API_custom_model_url: Optional[str] = None
    API_custom_model_username: Optional[str] = None
    API_custom_model_password: Optional[str] = None
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"


settings = Settings()
