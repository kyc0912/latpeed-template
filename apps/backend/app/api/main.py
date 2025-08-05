from fastapi import APIRouter

from app.api.routes import agent, users
from app.core.config import settings

api_router = APIRouter()

# 기존 라우터
api_router.include_router(agent.router)

# User 라우터 추가
api_router.include_router(users.router)

if settings.ENVIRONMENT == "local":
    pass