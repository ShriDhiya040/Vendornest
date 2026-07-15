from docx import Document


def extract_contract_text(
    file_path: str
):

    document = Document(
        file_path
    )

    paragraphs = []

    for paragraph in document.paragraphs:

        paragraphs.append(
            paragraph.text
        )

    return "\n".join(
        paragraphs
    )