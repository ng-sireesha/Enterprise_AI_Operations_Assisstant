from fastapi import APIRouter

from app.schemas.complete_upload import CompleteUploadRequest
from app.services.complete_upload_service import CompleteUploadService

router = APIRouter(
    prefix="/documents",
    tags=["Documents"],
)


@router.post("/complete-upload")
def complete_upload(request: CompleteUploadRequest):

    return CompleteUploadService.complete(
        upload_id=request.upload_id,
        answers=request.answers.model_dump(exclude_none=True),
    )