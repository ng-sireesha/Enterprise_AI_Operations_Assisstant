from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

from app.core.config import settings


class VectorStoreManager:

    def __init__(self):

        self.client = QdrantClient(
            host=settings.QDRANT_HOST,
            port=settings.QDRANT_PORT
        )

    def initialize(self):

        collections = self.client.get_collections().collections

        names = [collection.name for collection in collections]

        if settings.COLLECTION_NAME not in names:

            self.client.create_collection(
                collection_name=settings.COLLECTION_NAME,
                vectors_config=VectorParams(
                    size=settings.VECTOR_DIMENSION,
                    distance=Distance.COSINE
                )
            )

            print("Collection Created")

        else:

            print("Collection Already Exists")