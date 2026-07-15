import os

from app.services.contract_reader import (
    extract_contract_text
)

from app.services.embedding_service import (
    generate_embedding
)

from app.services.chroma_service import (
    collection
)


CONTRACT_FOLDER = "../contracts"

files = os.listdir(
    CONTRACT_FOLDER
)

for file_name in files:

    if not file_name.endswith(
        ".docx"
    ):
        continue

    file_path = os.path.join(
        CONTRACT_FOLDER,
        file_name
    )

    text = extract_contract_text(
        file_path
    )

    embedding = generate_embedding(
        text
    )

    collection.add(
        ids=[file_name],
        documents=[text],
        embeddings=[embedding],
        metadatas=[
            {
                "file_name": file_name
            }
        ]
    )

    print(
        f"Loaded: {file_name}"
    )

print(
    "All contracts loaded successfully."
)