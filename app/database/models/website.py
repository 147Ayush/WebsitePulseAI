from sqlalchemy import String, Boolean, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

class Website(Base):
    __tablename__="websites"
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    name: Mapped[str] = mapped_column(String(150))
    url: Mapped[str] = mapped_column(String(2048))
    check_interval: Mapped[int] = mapped_column(Integer, default=60)
    timeout: Mapped[int] = mapped_column(Integer, default=20)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    user = relationship("User", back_populates="websites")
    checks = relationship("WebsiteCheck", back_populates="website", cascade="all, delete-orphan")
    ssl_checks = relationship("SSLCheck", back_populates="website", cascade="all, delete-orphan")
    dns_checks = relationship("DNSCheck", back_populates="website", cascade="all, delete-orphan")
    alerts = relationship("Alert", back_populates="website", cascade="all, delete-orphan")
