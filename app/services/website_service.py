from app.repositories.website_repository import WebsiteRepository
class WebsiteService:
    def __init__(self,db): self.repo=WebsiteRepository(db)
    async def create(self,user_id,data):
        if not data.url.startswith(("http://","https://")): raise ValueError("URL must start with http:// or https://")
        return await self.repo.create(user_id,**data.model_dump())
    async def list(self,user_id): return await self.repo.list_for_user(user_id)
