from pathlib import Path

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.loaders.document_loader import DocumentLoader
from app.services.upload_service import UploadService

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


@router.post("/upload")
def upload_document(file: UploadFile = File(...)):

    extension = Path(file.filename).suffix.lower()

    if extension not in DocumentLoader.SUPPORTED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type: {extension}"
        )

    return UploadService.upload(file)