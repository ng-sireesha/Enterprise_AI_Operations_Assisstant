from pydantic import BaseModel
from typing import Optional


class UploadAnswers(BaseModel):
    client: Optional[str] = None
    completion_year: Optional[str] = None
    document_owner: Optional[str] = None
    business_impact: Optional[str] = None


class CompleteUploadRequest(BaseModel):
    upload_id: int
    answers: UploadAnswers


class CompleteUploadResponse(BaseModel):
    status: str
    document_id: str
    chunks: int
    message: str