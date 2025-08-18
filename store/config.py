import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Configurações da aplicação"""
    
    # MongoDB
    mongodb_url: str = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
    database_name: str = os.getenv("DATABASE_NAME", "store_db")
    
    # API
    api_title: str = "Store API"
    api_description: str = "API de loja desenvolvida com TDD"
    api_version: str = "1.0.0"
    
    class Config:
        env_file = ".env"


settings = Settings()

