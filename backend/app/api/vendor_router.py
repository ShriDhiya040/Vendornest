from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.schemas.vendor import VendorCreate

from app.services.vendor_service import (
    create_vendor,
    get_vendors,
    get_vendor_by_id,
    update_vendor,
    delete_vendor
)

router = APIRouter(
    prefix="/vendors",
    tags=["Vendors"]
)


@router.post("/")
def add_vendor(
    vendor: VendorCreate,
    db: Session = Depends(get_db)
):
    return create_vendor(
        db,
        vendor
    )


@router.get("/")
def list_vendors(
    db: Session = Depends(get_db)
):
    return get_vendors(db)


@router.get("/{vendor_id}")
def get_vendor(
    vendor_id: int,
    db: Session = Depends(get_db)
):
    vendor = get_vendor_by_id(
        db,
        vendor_id
    )

    if not vendor:
        return {
            "message": "Vendor not found"
        }

    return vendor


@router.put("/{vendor_id}")
def edit_vendor(
    vendor_id: int,
    vendor: VendorCreate,
    db: Session = Depends(get_db)
):
    updated_vendor = update_vendor(
        db,
        vendor_id,
        vendor
    )

    if not updated_vendor:
        return {
            "message": "Vendor not found"
        }

    return updated_vendor


@router.delete("/{vendor_id}")
def remove_vendor(
    vendor_id: int,
    db: Session = Depends(get_db)
):
    deleted = delete_vendor(
        db,
        vendor_id
    )

    if not deleted:
        return {
            "message": "Vendor not found"
        }

    return {
        "message": "Vendor deleted successfully"
    }