from fastapi import APIRouter, UploadFile, File

from app.schemas.upload import UploadResponse

from app.services.upload_service import UploadService

router = APIRouter(prefix="/documents", tags=["Documents"])


@router.post("/upload", response_model=UploadResponse)
def upload_document(file: UploadFile = File(...)):

    UploadService.upload(file)

    return UploadResponse(
        filename=file.filename,
        message="File uploaded successfully"
    )