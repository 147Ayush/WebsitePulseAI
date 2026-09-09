from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from app.database.session import AsyncSessionLocal
from app.api.dependencies import current_user
from app.core.security import read_session
from app.repositories.website_repository import WebsiteRepository
router=APIRouter()
templates=Jinja2Templates(directory="app/dashboard/templates")
@router.get("/",response_class=HTMLResponse)
async def home(request:Request):
    token=request.cookies.get("websitepulseai_session"); uid=read_session(token) if token else None
    if not uid: return RedirectResponse("/login")
    async with AsyncSessionLocal() as db:
        websites=await WebsiteRepository(db).list_for_user(uid)
    return templates.TemplateResponse("dashboard.html",{"request":request,"websites":websites})
@router.get("/login",response_class=HTMLResponse)
async def login_page(request:Request): return templates.TemplateResponse("login.html",{"request":request})
