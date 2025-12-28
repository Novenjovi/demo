from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    # App
    app_name: str = "Adaptive Learning Platform"
    debug: bool = False
    api_prefix: str = "/api"
    
    # Database
    database_url: str = "postgresql+asyncpg://postgres:password@localhost:5432/adaptive_learning"
    
    # JWT
    secret_key: str = "super-secret-key-change-this-in-production-32-chars-minimum"
    access_token_expire_minutes: int = 30
    algorithm: str = "HS256"
    
    # CORS
    cors_origins: List[str] = [
        "http://localhost:4200",
        "http://localhost:3000",
        "http://10.0.2.2:4200"
    ]
    
    # Ollama (FREE AI)
    ollama_api_url: str = "http://localhost:11434"
    ollama_model: str = "tinyllama"
    
    # Gamification
    points_per_correct_answer: int = 10
    points_per_incorrect_answer: int = -2
    challenge_points_multiplier: float = 1.5
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False
        extra = "ignore"  # Ignore unknown .env fields

settings = Settings()
