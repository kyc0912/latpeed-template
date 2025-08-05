import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # 환경 설정
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    POSTGRES_URL: str = os.getenv("POSTGRES_URL")
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings() 