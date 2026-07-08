from langchain_huggingface import HuggingFaceEmbeddings
from app.core.config import settings


class EmbeddingService:
    """
    Handles embedding model initialization.
    """

    def __init__(self):
        self.model = HuggingFaceEmbeddings(
            model_name=settings.EMBEDDING_MODEL
        )

    def get_model(self):
        return self.model