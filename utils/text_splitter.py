from langchain_core.documents import Document


def split_text(text, chunk_size=500, overlap=100):
    """
    Splits text into Document chunks.
    """

    documents = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        documents.append(
            Document(page_content=chunk)
        )

        start += chunk_size - overlap

    return documents