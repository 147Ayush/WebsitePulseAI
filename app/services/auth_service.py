from app.core.security import hash_password, verify_password
from app.repositories.user_repository import UserRepository
class AuthService:
    def __init__(self,db): self.users=UserRepository(db)
    async def register(self,email,password,full_name=None):
        if await self.users.get_by_email(email): raise ValueError("Email is already registered")
        return await self.users.create(email,hash_password(password),full_name)
    async def authenticate(self,email,password):
        user=await self.users.get_by_email(email)
        if not user or not user.is_active or not verify_password(password,user.password_hash): return None
        return user
