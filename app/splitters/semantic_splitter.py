from langchain_experimental.text_splitter import SemanticChunker

from app.embeddings.embedding_service import EmbeddingService


class SemanticSplitter:

    embeddings = EmbeddingService().get_model()

    splitter = SemanticChunker(
        embeddings=embeddings,
        breakpoint_threshold_type="percentile",
        breakpoint_threshold_amount=95,
    )

    @classmethod
    def split(cls, documents):

        return cls.splitter.split_documents(documents)