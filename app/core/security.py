import secrets
from passlib.context import CryptContext
from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired
from app.core.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
serializer = URLSafeTimedSerializer(settings.secret_key, salt="websitepulseai-session")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(password: str, password_hash: str) -> bool:
    return pwd_context.verify(password, password_hash)

def generate_api_key() -> tuple[str, str]:
    raw = "wpa_" + secrets.token_urlsafe(32)
    return raw, hash_password(raw)

def sign_session(user_id: int) -> str:
    return serializer.dumps({"user_id": user_id})

def read_session(value: str) -> int | None:
    try:
        data = serializer.loads(value, max_age=settings.session_max_age)
        return int(data["user_id"])
    except (BadSignature, SignatureExpired, KeyError, TypeError, ValueError):
        return None
