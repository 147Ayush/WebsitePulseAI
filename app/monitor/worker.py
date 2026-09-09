import asyncio, logging
from app.database.session import AsyncSessionLocal
from app.repositories.website_repository import WebsiteRepository
from app.monitor.checker import check_website
logger=logging.getLogger(__name__)
class MonitorWorker:
    async def run_once(self):
        async with AsyncSessionLocal() as db:
            from sqlalchemy import select
            from app.database.models import Website
            websites=list((await db.execute(select(Website).where(Website.is_active==True))).scalars())
            sem=asyncio.Semaphore(20)
            async def one(w):
                async with sem:
                    try: await check_website(w)
                    except Exception: logger.exception("Check failed for %s",w.id)
            await asyncio.gather(*(one(w) for w in websites)); await db.commit()
