
from langchain_community.vectorstores import FAISS
from app.services.embedding_service import get_embeddings


def create_vector_store(chunks):
    embeddings = get_embeddings()

    vector_store = FAISS.from_texts(
        texts=chunks,
        embedding=embeddings
    )

    return vector_store


def search_relevant_content(vector_store, query, k=4):
    results = vector_store.similarity_search(
        query,
        k=k
    )

    return [document.page_content for document in results]
