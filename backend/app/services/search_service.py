from app.services.embedding_service import (
    generate_embedding
)

from app.services.chroma_service import (
    collection
)


def semantic_search(
    query: str
):

    embedding = generate_embedding(
        query
    )

    results = collection.query(
        query_embeddings=[
            embedding
        ],
        n_results=3
    )

    return results