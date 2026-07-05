from langchain_community.vectorstores import FAISS
from utils.embeddings import get_embeddings


def create_vector_store(chunks):

    embeddings = get_embeddings()

    vector_db = FAISS.from_documents(
        chunks,
        embeddings
    )

    return vector_db