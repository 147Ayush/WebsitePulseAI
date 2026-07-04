"""
Central API Router

All API endpoints should be registered here.

As the project grows, routers from different modules
(websites, dashboard, alerts, statistics, etc.)
will be included here.
"""

from fastapi import APIRouter

router = APIRouter()