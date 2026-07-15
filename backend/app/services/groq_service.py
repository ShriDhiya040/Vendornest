from groq import Groq

from app.core.config import GROQ_API_KEY

client = Groq(
    api_key=GROQ_API_KEY
)


def analyze_contract_risk(contract_text: str):

    prompt = f"""
Analyze the following vendor contract.

Return ONLY in this format:

Risk Score: <number between 1 and 10>

Summary:
<2-3 sentence summary>

Key Risks:
- Risk 1
- Risk 2

Recommendation:
<recommendation>

Contract:
{contract_text}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content