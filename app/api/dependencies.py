from fastapi import Depends, Header, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database.session import get_db
from app.database.models import User, APIKey
from app.core.security import read_session, verify_password

async def current_user(request:Request, db:AsyncSession=Depends(get_db)):
    token=request.cookies.get("websitepulseai_session")
    user_id=read_session(token) if token else None
    if not user_id: raise HTTPException(401,"Authentication required")
    user=await db.get(User,user_id)
    if not user or not user.is_active: raise HTTPException(401,"Invalid user")
    return user

async def api_user(x_api_key: str|None=Header(default=None), db:AsyncSession=Depends(get_db)):
    if not x_api_key: raise HTTPException(401,"X-API-Key header required")
    keys=(await db.execute(select(APIKey).where(APIKey.is_active==True))).scalars()
    for key in keys:
        if verify_password(x_api_key,key.key_hash):
            user=await db.get(User,key.user_id)
            if user and user.is_active: return user
    raise HTTPException(401,"Invalid API key")
