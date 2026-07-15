from sqlalchemy import ForeignKey
from sqlalchemy import Text

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.models.base import Base


class VendorScore(Base):

    __tablename__ = "vendor_scores"

    score_id: Mapped[int] = mapped_column(
        primary_key=True
    )

    vendor_id: Mapped[int] = mapped_column(
        ForeignKey("vendors.vendor_id")
    )

    score: Mapped[int]

    summary: Mapped[str] = mapped_column(
        Text
    )