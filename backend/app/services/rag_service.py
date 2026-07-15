import google.generativeai as genai

from app.core.config import GEMINI_API_KEY
from app.services.embedding_service import generate_embedding
from app.services.chroma_service import collection

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel(
    "gemini-flash-latest"
)


def ask_contracts(question: str):

    embedding = generate_embedding(question)

    results = collection.query(
        query_embeddings=[embedding],
        n_results=3
    )

    context = "\n\n".join(
        results["documents"][0]
    )

    prompt = f"""
    Answer the question using only the contract information below.

    CONTRACTS:
    {context}

    QUESTION:
    {question}

    ANSWER:
    """

    response = model.generate_content(
        prompt
    )

    return {
        "question": question,
        "answer": response.text
    }