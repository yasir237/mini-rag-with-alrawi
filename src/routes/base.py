from fastapi import APIRouter, Depends

from helpers.config import Settings, get_settings

base_router = APIRouter(
    prefix="/api/v1",
    tags=["api_v1"],
)


@base_router.get("/")
async def welcome(settings: Settings = Depends(get_settings)):
    return {
        "message": "Welcome to mini-rag",
        "app_name": settings.APP_NAME,
        "app_version": settings.APP_VERSION,
    }
