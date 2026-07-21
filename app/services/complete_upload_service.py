import json
from uuid import uuid4
from datetime import datetime
from pathlib import Path

from fastapi import HTTPException

from app.services.pending_upload_service import PendingUploadService

from app.loaders.document_loader import DocumentLoader
from app.chunking.text_splitter import TextSplitter
from app.vector_store.qdrant_service import QdrantService

from app.database.models import Document
from app.database.crud import DocumentCRUD

from app.utils.hash_utils import calculate_file_hash


class CompleteUploadService:

    @staticmethod
    def complete(upload_id: int, answers: dict):

        print("\n========== COMPLETE UPLOAD START ==========")

        print("Step 1 : Fetch pending upload")
        pending_upload = PendingUploadService.get(upload_id)

        if pending_upload is None:
            raise HTTPException(
                status_code=404,
                detail="Pending upload not found."
            )

        print("Pending Upload Found:", pending_upload.filename)

        print("Step 2 : Merge metadata")

        metadata = json.loads(pending_upload.metadata_json)

        metadata.update(answers)

        print(metadata)

        print("Step 3 : Load Document")

        filepath = Path(pending_upload.filepath)

        documents = DocumentLoader.load(filepath)

        print(f"Loaded {len(documents)} pages")

        print("Step 4 : Split into chunks")

        chunks = TextSplitter.split(documents)
        print("\nSemantic Chunks")
        print("=" * 70)

        for i, chunk in enumerate(chunks, 1):
            print(f"\nChunk {i}")
            print("-" * 50)
            print(chunk.page_content[:300])

        print(f"Chunks Created : {len(chunks)}")

        print("Step 5 : Generate IDs")

        document_id = str(uuid4())

        uploaded_at = datetime.utcnow().isoformat()

        file_hash = calculate_file_hash(filepath)

        print(document_id)

        print("Step 6 : Add metadata to chunks")

        for chunk in chunks:

            chunk.metadata.update(metadata)

            chunk.metadata["document_id"] = document_id

            chunk.metadata["uploaded_at"] = uploaded_at

            chunk.metadata["filename"] = pending_upload.filename

        print("Metadata added")

        print("\n========== FIRST CHUNK METADATA ==========")
        print(chunks[0].metadata)
        print("==========================================\n")

        print("Step 7 : Store in Qdrant")

        qdrant = QdrantService()
        qdrant.add_documents(chunks)

        print("Stored in Qdrant")
        qdrant.debug_payload(pending_upload.filename)

        print("Step 8 : Save document")

        document = Document(
            document_id=document_id,
            filename=pending_upload.filename,
            file_hash=file_hash,
            uploaded_at=uploaded_at,
        )

        DocumentCRUD.create(document)

        print("Saved in SQLite")

        print("Step 9 : Delete Pending Upload")

        PendingUploadService.delete(upload_id)

        print("Delete Completed")

        print("========== COMPLETE UPLOAD END ==========\n")

        return {

            "status": "success",

            "document_id": document_id,

            "chunks": len(chunks),

            "message": "Document uploaded successfully."
        }