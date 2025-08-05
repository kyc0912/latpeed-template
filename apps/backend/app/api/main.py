from fastapi import APIRouter

from app.api.routes import agent
from app.core.config import settings

api_router = APIRouter()
api_router.include_router(agent.router)


if settings.ENVIRONMENT == "local":
    pass