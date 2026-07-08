from fastapi import APIRouter
from app.schemas.common import HealthResponse
from app.services.health_service import HealthService

router = APIRouter()

@router.get("/health", response_model=HealthResponse)
def health():
    result = HealthService.check()
    return HealthResponse(**result)
