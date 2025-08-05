from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlmodel import Session
from typing import List
import uuid

from app.core.db import get_db
from app.crud import user_crud
from app.schemas import (
    UserCreate, 
    UserResponse, 
    UserListResponse, 
    MessageResponse
)

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    """새 사용자 생성"""
    try:
        user = user_crud.create_user(
            db=db,
            email=user_data.email,
            password=user_data.password
        )
        return user
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create user"
        )

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: uuid.UUID,
    db: Session = Depends(get_db)
):
    """특정 사용자 조회"""
    user = user_crud.get_user_by_id(db=db, user_id=user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="User not found"
        )
    return user

@router.get("/email/{email}", response_model=UserResponse)
async def get_user_by_email(
    email: str,
    db: Session = Depends(get_db)
):
    """이메일로 사용자 조회"""
    user = user_crud.get_user_by_email(db=db, email=email)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="User not found"
        )
    return user

@router.get("/", response_model=UserListResponse)
async def get_users(
    skip: int = Query(0, ge=0, description="건너뛸 레코드 수"),
    limit: int = Query(100, ge=1, le=1000, description="가져올 레코드 수"),
    db: Session = Depends(get_db)
):
    """모든 사용자 조회 (페이지네이션)"""
    users = user_crud.get_users(db=db, skip=skip, limit=limit)
    total = user_crud.get_users_count(db=db)
    
    return UserListResponse(
        users=users,
        total=total,
        skip=skip,
        limit=limit
    )

@router.get("/search/", response_model=UserListResponse)
async def search_users(
    email: str = Query(..., description="검색할 이메일 패턴"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    """이메일 패턴으로 사용자 검색"""
    users = user_crud.search_users_by_email(
        db=db, 
        email_pattern=email,
        skip=skip,
        limit=limit
    )
    
    return UserListResponse(
        users=users,
        total=len(users),
        skip=skip,
        limit=limit
    )

@router.get("/count", response_model=dict)
async def get_users_count(db: Session = Depends(get_db)):
    """전체 사용자 수 조회"""
    count = user_crud.get_users_count(db=db)
    return {"total_users": count} 