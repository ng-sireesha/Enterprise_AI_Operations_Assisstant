from app.vector_store.qdrant_service import QdrantService


class RetrievalService:

    def __init__(self):

        self.vector_store = QdrantService()

    def retrieve(self, question):

        return self.vector_store.similarity_search(question)