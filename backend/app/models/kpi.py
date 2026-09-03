from datetime import datetime

from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy import Integer

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.models.base import Base


class VendorKPI(Base):

    __tablename__ = "vendor_kpis"

    kpi_id: Mapped[int] = mapped_column(
        primary_key=True
    )

    vendor_id: Mapped[int] = mapped_column(
        ForeignKey("vendors.vendor_id"),
        nullable=False
    )

    delivery_performance: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    quality_score: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    sla_compliance: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    evaluation_date: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )