from langchain_qdrant import QdrantVectorStore

from app.core.config import settings
from app.embeddings.embedding_service import EmbeddingService


class QdrantService:

    def __init__(self):

        self.store = QdrantVectorStore.from_existing_collection(
            embedding=EmbeddingService().get_model(),
            collection_name=settings.COLLECTION_NAME,
            url=f"http://{settings.QDRANT_HOST}:{settings.QDRANT_PORT}"
        )

    def add_documents(self, documents):

        self.store.add_documents(documents)

    def similarity_search(self, query):

        return self.store.similarity_search(
            query=query,
            k=settings.TOP_K_RESULTS
        )

    def similarity_search_with_score(self, query):

        return self.store.similarity_search_with_score(
            query=query,
            k=settings.TOP_K_RESULTS
        )