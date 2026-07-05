from sqlalchemy import BigInteger, Boolean, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base

class Website(Base):
    """
    ORM model representing a website to be monitored.

    Each record in this table represents one website that
    WebsitePulseAI periodically checks for uptime,
    response time, SSL validity, and DNS information.
    """
    __tablename__ = "website"

    id: Mapped[int] = mapped_column(
        BigInteger,
        Primary_key=True,
        autoincrement=True,
    )

    name: Mapped[str] = mapped_column(
        String(255),
        nullable = False,
    )

    url: Mapped[str]  = mapped_column(
        String(2048),
        nullable = False,
        unique = True,
        index = True,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default = True,
        nullable = False,
    )

    checked_interval: Mapped[int] = mapped_column(
        Integer,
        default = 60,
        nullable = False,
    )

