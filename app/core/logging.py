"""
WebsitePulseAI Logging Configuration

This module configures the application's logging using Loguru.

Features:
- Console logging
- File logging
- Automatic log rotation
- Automatic log retention
- Configurable log level

Every module in the application should import the logger
from this module instead of using print().

Author: Ayush
Project: WebsitePulseAI
"""

from pathlib import Path

from loguru import logger

from app.core.config import settings


# ------------------------------------------------------------------
# Create logs directory if it doesn't exist
# ------------------------------------------------------------------

log_directory = Path("logs")
log_directory.mkdir(exist_ok=True)


# ------------------------------------------------------------------
# Remove Loguru's default logger
# We'll configure our own handlers.
# ------------------------------------------------------------------

logger.remove()


# ------------------------------------------------------------------
# Console Logger
# ------------------------------------------------------------------

logger.add(
    sink=lambda message: print(message, end=""),
    level=settings.log_level,
    colorize=True,
    format=(
        "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
        "<level>{level:<8}</level> | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
        "<level>{message}</level>"
    ),
)


# ------------------------------------------------------------------
# File Logger
# ------------------------------------------------------------------

logger.add(
    settings.log_file,
    level=settings.log_level,
    rotation="10 MB",
    retention="30 days",
    compression="zip",
    enqueue=True,
    backtrace=True,
    diagnose=True,
    format=(
        "{time:YYYY-MM-DD HH:mm:ss} | "
        "{level:<8} | "
        "{name}:{function}:{line} | "
        "{message}"
    ),
)


# ------------------------------------------------------------------
# Export logger
# ------------------------------------------------------------------

app_logger = logger