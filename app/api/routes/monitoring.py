from fastapi import APIRouter, Depends
from app.api.dependencies import current_user
from app.database.session import AsyncSessionLocal
from app.monitor.checker import check_website
from app.repositories.website_repository import WebsiteRepository
router=APIRouter()
@router.post("/websites/{website_id}/check")
async def run_check(website_id:int,user=Depends(current_user)):
    async with AsyncSessionLocal() as db:
        w=await WebsiteRepository(db).get(website_id,user.id)
        if not w: return {"error":"Website not found"}
        result=await check_website(w)
        await db.commit()
        return result
