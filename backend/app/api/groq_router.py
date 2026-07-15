import re

from fastapi import APIRouter

from app.core.database import SessionLocal

from app.models.contract import Contract
from app.models.vendor_score import VendorScore

from app.services.contract_reader import extract_contract_text
from app.services.groq_service import analyze_contract_risk

router = APIRouter(
    prefix="/risk",
    tags=["Risk Assessment"]
)


@router.get("/{contract_id}")
def assess_risk(contract_id: int):

    db = SessionLocal()

    try:

        contract = (
            db.query(Contract)
            .filter(
                Contract.contract_id == contract_id
            )
            .first()
        )

        if not contract:
            return {
                "error": "Contract not found"
            }

        contract_text = extract_contract_text(
            contract.file_path
        )

        risk_analysis = analyze_contract_risk(
            contract_text
        )

        score_match = re.search(
            r"Risk Score:\s*(\d+)",
            risk_analysis,
            re.IGNORECASE
        )

        risk_score = (
            int(score_match.group(1))
            if score_match
            else 5
        )

        existing_score = (
            db.query(VendorScore)
            .filter(
                VendorScore.vendor_id
                == contract.vendor_id
            )
            .first()
        )

        if existing_score:

            existing_score.score = risk_score
            existing_score.summary = risk_analysis

        else:

            vendor_score = VendorScore(
                vendor_id=contract.vendor_id,
                score=risk_score,
                summary=risk_analysis
            )

            db.add(vendor_score)

        db.commit()

        return {
            "contract_id": contract_id,
            "vendor_id": contract.vendor_id,
            "risk_score": risk_score,
            "risk_analysis": risk_analysis
        }

    finally:

        db.close()