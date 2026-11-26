from fastapi import APIRouter
from app.api.v1.search import router as search_router

routers = APIRouter()
routers.include_router(search_router)