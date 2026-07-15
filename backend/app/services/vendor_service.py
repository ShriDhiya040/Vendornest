from sqlalchemy.orm import Session

from app.models.vendor import Vendor


def create_vendor(
    db: Session,
    vendor_data
):
    vendor = Vendor(
        vendor_name=vendor_data.vendor_name,
        category=vendor_data.category,
        contact_person=vendor_data.contact_person,
        email=vendor_data.email,
        phone=vendor_data.phone
    )

    db.add(vendor)
    db.commit()
    db.refresh(vendor)

    return vendor


def get_vendors(
    db: Session
):
    return db.query(Vendor).all()


def get_vendor_by_id(
    db: Session,
    vendor_id: int
):
    return (
        db.query(Vendor)
        .filter(Vendor.vendor_id == vendor_id)
        .first()
    )


def update_vendor(
    db: Session,
    vendor_id: int,
    vendor_data
):
    vendor = (
        db.query(Vendor)
        .filter(Vendor.vendor_id == vendor_id)
        .first()
    )

    if not vendor:
        return None

    vendor.vendor_name = vendor_data.vendor_name
    vendor.category = vendor_data.category
    vendor.contact_person = vendor_data.contact_person
    vendor.email = vendor_data.email
    vendor.phone = vendor_data.phone

    db.commit()
    db.refresh(vendor)

    return vendor


def delete_vendor(
    db: Session,
    vendor_id: int
):
    vendor = (
        db.query(Vendor)
        .filter(Vendor.vendor_id == vendor_id)
        .first()
    )

    if not vendor:
        return False

    db.delete(vendor)
    db.commit()

    return True