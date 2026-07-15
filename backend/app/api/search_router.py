from fastapi import APIRouter

from app.services.search_service import (
    semantic_search
)

router = APIRouter(
    prefix="/search",
    tags=["Semantic Search"]
)


@router.get("/")
def search_contracts(
    query: str
):

    results = semantic_search(
        query
    )

    return results