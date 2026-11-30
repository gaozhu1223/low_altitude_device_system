
from sqlalchemy import BigInteger, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Device(Base):
    __tablename__ = "devices"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )

    device_code: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )

    device_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )
