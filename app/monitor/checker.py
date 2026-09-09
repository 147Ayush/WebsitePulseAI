import time
from datetime import datetime, timezone
import aiohttp
from app.core.config import settings
from app.database.models import WebsiteCheck
async def check_website(website):
    started=time.perf_counter(); status=None; error=None; up=False
    timeout=aiohttp.ClientTimeout(total=min(website.timeout,settings.http_timeout_seconds))
    try:
        async with aiohttp.ClientSession(timeout=timeout,headers={"User-Agent":settings.user_agent}) as session:
            async with session.get(website.url,allow_redirects=True,ssl=True) as response:
                status=response.status; up=200<=status<400; await response.read()
    except Exception as exc: error=str(exc)
    elapsed=(time.perf_counter()-started)*1000
    row=WebsiteCheck(website_id=website.id,checked_at=datetime.now(timezone.utc),is_up=up,status_code=status,response_time_ms=elapsed,error_message=error)
    website.checks.append(row)
    return {"website_id":website.id,"is_up":up,"status_code":status,"response_time_ms":round(elapsed,2),"error":error}
