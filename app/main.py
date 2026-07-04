"""
WebsitePulseAI

Application Entry Point

This module creates the FastAPI application,
registers routers,
configures startup events,
and exposes the health endpoint.

Author: Ayush
Project: WebsitePulseAI
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.router import router
from app.core.config import settings
from app.core.logging import app_logger

# ------------------------------------------------------------------
# Application Lifespan
# ------------------------------------------------------------------

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Runs once during application startup
    and once during shutdown.

    Future modules will initialize resources here,
    such as:
        - Database connections
        - Monitoring scheduler
        - Background workers
        - Alert engine
    """

    app_logger.info("Starting WebsitePulseAI.....")
    app_logger.info(f"Environment : {settings.app_env}")
    app_logger.info(f"Version : {settings.app_version}")

    yield

    app_logger.info("Shutting down WebsitePulseAI..")

# ------------------------------------------------------------------
# Create FastAPI Application
# ------------------------------------------------------------------

app = FastAPI(
    title = settings.app_name,
    version = settings.app_version,
    description = "Production-grade Async Website Monitoring Platform",
    lifespan = lifespan,
)

app.include_router(router)

# ------------------------------------------------------------------
# Health Check Endpoint
# ------------------------------------------------------------------

@app.get("/health", tags=["Health"])
async def health_check():
    """
    Basic health endpoint.

    This endpoint confirms that the API is running.
    It does not check database connectivity yet;
    that will be added in Module 1.
    """
    return {
        "status" : "healthy",
        "application" : settings.app_name,
        "version" : settings.app_version,
        "environment" : settings.app_env,
    }
