from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.core.config import settings
from app.core.logging import configure_logging
from app.database.session import init_db
from app.monitor.scheduler import monitor_scheduler
from app.api.router import api_router
from app.dashboard.routes import dashboard_router

configure_logging()

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    if settings.monitor_enabled:
        await monitor_scheduler.start()
    yield
    await monitor_scheduler.stop()

app = FastAPI(title=settings.app_name, version="1.0.0", lifespan=lifespan)
app.mount("/static", StaticFiles(directory="app/dashboard/static"), name="static")
app.include_router(api_router, prefix="/api")
app.include_router(dashboard_router)

@app.get("/health", tags=["system"])
async def health():
    return {"status": "ok", "service": settings.app_name}
