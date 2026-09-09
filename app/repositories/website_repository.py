from datetime import datetime, timedelta, timezone
from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.models import Website, WebsiteCheck
class WebsiteRepository:
    def __init__(self,db:AsyncSession): self.db=db
    async def get(self, website_id:int, user_id:int): return (await self.db.execute(select(Website).where(Website.id==website_id,Website.user_id==user_id))).scalar_one_or_none()
    async def list_for_user(self,user_id:int): return list((await self.db.execute(select(Website).where(Website.user_id==user_id).order_by(Website.created_at.desc()))).scalars())
    async def create(self,user_id:int,**data):
        w=Website(user_id=user_id,**data); self.db.add(w); await self.db.flush(); return w
    async def recent_checks(self,website_id:int,limit=100): return list((await self.db.execute(select(WebsiteCheck).where(WebsiteCheck.website_id==website_id).order_by(desc(WebsiteCheck.checked_at)).limit(limit))).scalars())
