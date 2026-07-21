from langchain_qdrant import QdrantVectorStore

from qdrant_client import QdrantClient
from qdrant_client.http.models import (
    Filter,
    FieldCondition,
    MatchValue,
)

from app.core.config import settings
from app.embeddings.embedding_service import EmbeddingService


class QdrantService:

    def __init__(self):

        self.store = QdrantVectorStore.from_existing_collection(
            embedding=EmbeddingService().get_model(),
            collection_name=settings.COLLECTION_NAME,
            url=f"http://{settings.QDRANT_HOST}:{settings.QDRANT_PORT}"
        )

    # ---------------------------------------------------
    # Add Documents
    # ---------------------------------------------------

    def add_documents(self, documents):

        self.store.add_documents(documents)

    # ---------------------------------------------------
    # Build Metadata Filter
    # ---------------------------------------------------

    def build_filter(self, filters: dict | None):

        if not filters:
            return None

        conditions = []

        for key, value in filters.items():

            if value is not None:

                conditions.append(
                    FieldCondition(
                        #key=key,
                        key=f"metadata.{key}",
                        match=MatchValue(value=value),
                    )
                )

        if not conditions:
            return None
        # -------------------------------
        # DEBUG
        # -------------------------------
        print("\n========== GENERATED FILTER ==========")
        print(conditions)
        print("======================================")

        return Filter(
            must=conditions
        )

    # ---------------------------------------------------
    # Similarity Search
    # ---------------------------------------------------

    def similarity_search(
        self,
        query,
        filters=None,
    ):

        search_filter = self.build_filter(filters)

        return self.store.similarity_search(
            query=query,
            k=settings.TOP_K_RESULTS,
            filter=search_filter,
        )

    # ---------------------------------------------------
    # Similarity Search With Score
    # ---------------------------------------------------

    def similarity_search_with_score(
        self,
        query,
        filters=None,
    ):

        search_filter = self.build_filter(filters)

        return self.store.similarity_search_with_score(
            query=query,
            k=settings.TOP_K_RESULTS,
            filter=search_filter,
        )

    # ---------------------------------------------------
    # Debug Payload
    # ---------------------------------------------------

    def debug_payload(self, filename: str):

        client = QdrantClient(
        url=f"http://{settings.QDRANT_HOST}:{settings.QDRANT_PORT}"
        )

        points, _ = client.scroll(
        collection_name=settings.COLLECTION_NAME,
        limit=100,
        with_payload=True,
        with_vectors=False,
        )

        print("\n========== SEARCHING PAYLOAD ==========")

        found = False

        for point in points:

            payload = point.payload

            metadata = payload.get("metadata", {})

            if metadata.get("filename") == filename:

                print(payload)

                found = True

                break

        if not found:
            print("Document not found.")

        print("=======================================")