from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, HttpUrl, Field
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.api.dependencies import current_user
from app.services.website_service import WebsiteService
from app.repositories.website_repository import WebsiteRepository
router=APIRouter()
class WebsiteCreate(BaseModel): name:str=Field(min_length=1,max_length=150); url:HttpUrl; check_interval:int=Field(default=60,ge=15,le=86400); timeout:int=Field(default=20,ge=3,le=120)
@router.get("")
async def list_websites(user=Depends(current_user),db:AsyncSession=Depends(get_db)):
    return await WebsiteService(db).list(user.id)
@router.post("")
async def create_website(data:WebsiteCreate,user=Depends(current_user),db:AsyncSession=Depends(get_db)):
    try:
        w=await WebsiteService(db).create(user.id,data); await db.commit(); return w
    except ValueError as e: await db.rollback(); raise HTTPException(400,str(e))
@router.get("/{website_id}/checks")
async def checks(website_id:int,user=Depends(current_user),db:AsyncSession=Depends(get_db)):
    w=await WebsiteRepository(db).get(website_id,user.id)
    if not w: raise HTTPException(404,"Website not found")
    return await WebsiteRepository(db).recent_checks(website_id)
@router.delete("/{website_id}")
async def delete_website(website_id:int,user=Depends(current_user),db:AsyncSession=Depends(get_db)):
    w=await WebsiteRepository(db).get(website_id,user.id)
    if not w: raise HTTPException(404,"Website not found")
    await db.delete(w); await db.commit(); return {"message":"deleted"}
