from fastapi import APIRouter

from app.services.rag_service import (
    ask_contracts
)

router = APIRouter(
    prefix="/rag",
    tags=["RAG Q&A"]
)


@router.get("/")
def ask_question(
    question: str
):

    return ask_contracts(
        question
    )