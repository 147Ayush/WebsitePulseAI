from fastapi import APIRouter
from app.api.routes import auth, websites, monitoring
api_router=APIRouter()
api_router.include_router(auth.router,prefix="/auth",tags=["auth"])
api_router.include_router(websites.router,prefix="/websites",tags=["websites"])
api_router.include_router(monitoring.router,prefix="/monitoring",tags=["monitoring"])
