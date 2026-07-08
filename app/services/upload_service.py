from pathlib import Path

from app.utils.file_utils import save_uploaded_file
from app.loaders.pdf_loader import PDFLoader
from app.chunking.text_splitter import TextSplitter
from app.vector_store.qdrant_service import QdrantService

UPLOAD_DIR = Path("uploads")


class UploadService:

    @staticmethod
    def upload(file):

        destination = UPLOAD_DIR / file.filename

        save_uploaded_file(file, destination)

        documents = PDFLoader.load(destination)

        chunks = TextSplitter.split(documents)

        QdrantService().add_documents(chunks)

        print(f"Documents: {len(documents)}")
        print(f"Chunks: {len(chunks)}")

        return chunks