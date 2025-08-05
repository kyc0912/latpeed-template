import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlmodel import Session
from dotenv import load_dotenv
from app.core.config import settings

load_dotenv()

# PostgreSQL 연결 설정
engine = create_engine(
    settings.POSTGRES_URL,
    echo=settings.DEBUG,  # 디버그 모드에서 SQL 쿼리 출력
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db() -> Session:
    """데이터베이스 세션 의존성"""
    db = Session(engine)
    try:
        yield db
    finally:
        db.close()

# 기존 Supabase 코드는 유지 (필요시)
# url: str = os.environ.get("SUPABASE_URL")
# key: str = os.environ.get("SUPABASE_SERVICE_ROLE_KEY")

# if not url or not key:
#     raise ValueError("SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY must be set")

# supabase: Client = create_client(url, key)

# def get_supabase_client() -> Client:
#     return supabase 