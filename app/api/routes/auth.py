from fastapi import APIRouter, Depends, HTTPException, Response
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.services.auth_service import AuthService
from app.core.security import sign_session, generate_api_key
from app.database.models import APIKey
from app.api.dependencies import current_user
router=APIRouter()
class RegisterIn(BaseModel): email:EmailStr; password:str=Field(min_length=8); full_name:str|None=None
class LoginIn(BaseModel): email:EmailStr; password:str
@router.post("/register")
async def register(data:RegisterIn,db:AsyncSession=Depends(get_db)):
    try:
        user=await AuthService(db).register(data.email,data.password,data.full_name); await db.commit(); return {"id":user.id,"email":user.email}
    except ValueError as e: await db.rollback(); raise HTTPException(409,str(e))
@router.post("/login")
async def login(data:LoginIn,response:Response,db:AsyncSession=Depends(get_db)):
    user=await AuthService(db).authenticate(data.email,data.password)
    if not user: raise HTTPException(401,"Invalid credentials")
    response.set_cookie("websitepulseai_session",sign_session(user.id),httponly=True,max_age=86400,samesite="lax")
    return {"message":"logged in","user_id":user.id}
@router.post("/logout")
async def logout(response:Response): response.delete_cookie("websitepulseai_session"); return {"message":"logged out"}
@router.post("/api-keys")
async def create_api_key(name:str="default",user=Depends(current_user),db:AsyncSession=Depends(get_db)):
    raw,hashed=generate_api_key(); item=APIKey(user_id=user.id,name=name,key_hash=hashed,prefix=raw[:12]); db.add(item); await db.commit(); return {"id":item.id,"name":name,"api_key":raw}
