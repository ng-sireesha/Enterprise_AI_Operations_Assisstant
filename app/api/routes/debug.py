from fastapi import APIRouter

from app.database.database import SessionLocal
from app.database.models import PendingUpload

router = APIRouter(prefix="/debug", tags=["Debug"])


@router.get("/pending")
def pending_uploads():

    db = SessionLocal()

    try:

        uploads = db.query(PendingUpload).all()

        return {
            "count": len(uploads),
            "uploads": [
                {
                    "id": u.id,
                    "filename": u.filename,
                }
                for u in uploads
            ]
        }

    finally:
        db.close()