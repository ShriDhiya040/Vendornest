import google.generativeai as genai

from app.core.config import GEMINI_API_KEY


genai.configure(
    api_key=GEMINI_API_KEY
)


model = genai.GenerativeModel(
    "gemini-3.5-flash-lite"
)


def evaluate_contract(
    contract_text: str
):

    prompt = f"""
You are a vendor risk analyst.

Analyze the following vendor contract.

Return ONLY valid JSON.

{{
    "risk_score": 0,
    "risk_level": "",
    "strengths": [],
    "weaknesses": [],
    "sla_assessment": "",
    "financial_risk": "",
    "termination_risk": "",
    "recommendation": ""
}}

Scoring Rules:

- 1-3 = Low Risk
- 4-7 = Medium Risk
- 8-10 = High Risk

Analyze:
1. SLA commitments
2. Payment terms
3. Penalties
4. Delivery obligations
5. Termination clauses
6. Financial exposure

Contract:

{contract_text}
"""

    response = model.generate_content(
        prompt
    )

    return response.text