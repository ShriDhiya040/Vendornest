from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.models.kpi import VendorKPI

router = APIRouter(
    prefix="/kpis",
    tags=["KPIs"]
)


@router.post("/")
def create_kpi(
    vendor_id: int,
    delivery_performance: int,
    quality_score: int,
    sla_compliance: int,
    db: Session = Depends(get_db)
):

    kpi = VendorKPI(
        vendor_id=vendor_id,
        delivery_performance=delivery_performance,
        quality_score=quality_score,
        sla_compliance=sla_compliance
    )

    db.add(kpi)
    db.commit()
    db.refresh(kpi)

    return kpi


@router.get("/")
def get_kpis(
    db: Session = Depends(get_db)
):

    return db.query(VendorKPI).all()