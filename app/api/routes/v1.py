from fastapi import APIRouter
from app.api.routes.health import router as health_router
from app.api.routes.upload import router as upload_router
from app.api.routes.search import router as search_router
from app.api.routes.chat import router as chat_router
from app.api.routes.session import router as session_router
from app.api.routes.complete_upload import router as complete_upload_router
router = APIRouter(prefix="/api/v1")
router.include_router(health_router)
router.include_router(upload_router)
router.include_router(search_router)
router.include_router(chat_router)
router.include_router(session_router)
router.include_router(complete_upload_router)