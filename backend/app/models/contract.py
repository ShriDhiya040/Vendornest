from datetime import datetime

from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy import String

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.models.base import Base


class Contract(Base):

    __tablename__ = "contracts"

    contract_id: Mapped[int] = mapped_column(
        primary_key=True
    )

    vendor_id: Mapped[int] = mapped_column(
        ForeignKey("vendors.vendor_id")
    )

    file_name: Mapped[str] = mapped_column(
        String(255)
    )

    file_path: Mapped[str] = mapped_column(
        String(500)
    )

    version: Mapped[int] = mapped_column(
        default=1
    )

    upload_date: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )