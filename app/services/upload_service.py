from pathlib import Path

from fastapi import HTTPException

from app.utils.file_utils import save_uploaded_file
from app.utils.hash_utils import calculate_file_hash

from app.loaders.document_loader import DocumentLoader

from app.database.crud import DocumentCRUD

from app.agents.metadata_agent import MetadataAgent
from app.agents.question_agent import QuestionAgent

from app.services.pending_upload_service import PendingUploadService


UPLOAD_DIR = Path("uploads")


class UploadService:

    @staticmethod
    def upload(file):

        destination = UPLOAD_DIR / file.filename

        save_uploaded_file(file, destination)

        file_hash = calculate_file_hash(destination)

        existing_document = DocumentCRUD.get_by_hash(file_hash)

        if existing_document:
            raise HTTPException(
                status_code=409,
                detail="This document has already been uploaded."
            )

        # ---------------------------------------------------
        # Load document (PDF, Word, PPT, Excel, etc.)
        # ---------------------------------------------------

        documents = DocumentLoader.load(destination)

        text = "\n".join(
            doc.page_content
            for doc in documents
        )

        # ---------------------------------------------------
        # Extract metadata
        # ---------------------------------------------------

        metadata = MetadataAgent().extract(text)

        print(metadata.model_dump())

        # ---------------------------------------------------
        # Generate clarification questions
        # ---------------------------------------------------

        questions = QuestionAgent().generate_questions(
            text,
            metadata,
        )

        pending_upload = PendingUploadService.create(
            filename=file.filename,
            filepath=str(destination),
            text=text,
            metadata=metadata.model_dump(),
            questions=questions,
        )

        return {
            "status": "needs_input",
            "upload_id": pending_upload.id,
            "metadata": metadata.model_dump(),
            "questions": questions,
        }