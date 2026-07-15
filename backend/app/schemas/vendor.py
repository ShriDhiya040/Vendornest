from pydantic import BaseModel, EmailStr


class VendorCreate(BaseModel):
    vendor_name: str
    category: str
    contact_person: str
    email: EmailStr
    phone: str


class VendorResponse(VendorCreate):
    vendor_id: int

    class Config:
        from_attributes = True