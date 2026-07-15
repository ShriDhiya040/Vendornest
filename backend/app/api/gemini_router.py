from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_db

from app.models.contract import Contract

from app.services.contract_reader import (
    extract_contract_text
)

from app.services.gemini_service import (
    evaluate_contract
)

router = APIRouter(
    prefix="/ai",
    tags=["AI Evaluation"]
)


@router.get("/evaluate-contract/{contract_id}")
def evaluate_contract_ai(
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

    contract_text = extract_contract_text(
        contract.file_path
    )

    evaluation = evaluate_contract(
        contract_text
    )

    return {
        "contract_id": contract.contract_id,
        "file_name": contract.file_name,
        "evaluation": evaluation
    }