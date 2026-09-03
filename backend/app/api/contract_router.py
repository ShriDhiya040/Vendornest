import os
import shutil

from fastapi import APIRouter
from fastapi import Depends
from fastapi import File
from fastapi import UploadFile
from fastapi import Form

from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.models.contract import Contract


router = APIRouter(
    prefix="/contracts",
    tags=["Contracts"]
)


UPLOAD_DIR = "../contracts"


@router.post("/upload")
def upload_contract(
    vendor_id: int = Form(...),
    version: int = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    if version < 1:
        return {
            "message": "Contract version must be 1 or greater"
        }

    os.makedirs(
        UPLOAD_DIR,
        exist_ok=True
    )

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    with open(
        file_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    contract = Contract(
        vendor_id=vendor_id,
        file_name=file.filename,
        file_path=file_path,
        version=version
    )

    db.add(contract)
    db.commit()
    db.refresh(contract)

    return {
        "message": "Contract uploaded successfully",
        "contract_id": contract.contract_id,
        "vendor_id": contract.vendor_id,
        "version": contract.version
    }


@router.get("/")
def get_contracts(
    db: Session = Depends(get_db)
):

    return db.query(
        Contract
    ).all()


@router.get("/{contract_id}")
def get_contract(
    contract_id: int,
    db: Session = Depends(get_db)
):

    return (
        db.query(Contract)
        .filter(
            Contract.contract_id == contract_id
        )
        .first()
    )


@router.delete("/{contract_id}")
def delete_contract(
    contract_id: int,
    db: Session = Depends(get_db)
):

    contract = (
        db.query(Contract)
        .filter(
            Contract.contract_id == contract_id
        )
        .first()
    )

    if not contract:
        return {
            "message": "Contract not found"
        }

    if os.path.exists(
        contract.file_path
    ):
        os.remove(
            contract.file_path
        )

    db.delete(contract)
    db.commit()

    return {
        "message": "Contract deleted successfully"
    }