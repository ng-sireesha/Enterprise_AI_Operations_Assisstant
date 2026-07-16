from pathlib import Path

from app.utils.file_utils import save_uploaded_file
from app.loaders.pdf_loader import PDFLoader
from app.chunking.text_splitter import TextSplitter
from app.vector_store.qdrant_service import QdrantService
from uuid import uuid4
from datetime import datetime

UPLOAD_DIR = Path("uploads")


class UploadService:

    @staticmethod
    def upload(file):

        destination = UPLOAD_DIR / file.filename

        save_uploaded_file(file, destination)

        document_id = str(uuid4())
        uploaded_at = datetime.utcnow().isoformat()

        for chunk in chunks:
            chunk.metadata["document_id"] = document_id
            chunk.metadata["uploaded_at"] = uploaded_at 
            chunk.metadata["filename"] = file.filename

        QdrantService().add_documents(chunks)

        print(f"Documents: {len(documents)}")
        print(f"Chunks: {len(chunks)}")

        return chunks