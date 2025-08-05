from typing import List, Optional
from sqlmodel import Session, select
from app.models import User
import uuid
from datetime import datetime
from passlib.context import CryptContext

# 비밀번호 해싱 설정
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class UserCRUD:
    """User 모델에 대한 CRUD 작업"""
    
    def get_password_hash(self, password: str) -> str:
        """비밀번호 해시화"""
        return pwd_context.hash(password)
    
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """비밀번호 검증"""
        return pwd_context.verify(plain_password, hashed_password)
    
    def create_user(self, db: Session, email: str, password: str) -> User:
        """새 사용자 생성"""
        # 이메일 중복 체크
        existing_user = self.get_user_by_email(db, email)
        if existing_user:
            raise ValueError("Email already registered")
        
        # 비밀번호 해시화
        hashed_password = self.get_password_hash(password)
        
        # 사용자 생성
        db_user = User(
            email=email,
            password=hashed_password,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    
    def get_user_by_id(self, db: Session, user_id: uuid.UUID) -> Optional[User]:
        """ID로 사용자 조회"""
        statement = select(User).where(User.id == user_id)
        return db.exec(statement).first()
    
    def get_user_by_email(self, db: Session, email: str) -> Optional[User]:
        """이메일로 사용자 조회"""
        statement = select(User).where(User.email == email)
        return db.exec(statement).first()
    
    def get_users(
        self, 
        db: Session, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[User]:
        """모든 사용자 조회 (페이지네이션)"""
        statement = select(User).offset(skip).limit(limit)
        return db.exec(statement).all()
    
    def get_users_count(self, db: Session) -> int:
        """전체 사용자 수 조회"""
        statement = select(User)
        return len(db.exec(statement).all())
    
    def search_users_by_email(
        self, 
        db: Session, 
        email_pattern: str,
        skip: int = 0,
        limit: int = 100
    ) -> List[User]:
        """이메일 패턴으로 사용자 검색"""
        statement = select(User).where(
            User.email.ilike(f"%{email_pattern}%")
        ).offset(skip).limit(limit)
        return db.exec(statement).all()

# CRUD 인스턴스 생성
user_crud = UserCRUD()
