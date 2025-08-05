from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional
from datetime import datetime
import uuid

class UserCreate(BaseModel):
    """사용자 생성 요청 스키마"""
    email: EmailStr = Field(..., description="사용자 이메일")
    password: str = Field(..., min_length=6, description="비밀번호 (최소 6자)")

class UserResponse(BaseModel):
    """사용자 응답 스키마"""
    id: uuid.UUID
    email: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class UserListResponse(BaseModel):
    """사용자 목록 응답 스키마"""
    users: List[UserResponse]
    total: int
    skip: int
    limit: int

class MessageResponse(BaseModel):
    """메시지 응답 스키마"""
    message: str
    user_id: Optional[uuid.UUID] = None 