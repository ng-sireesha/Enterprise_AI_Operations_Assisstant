from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.database.models import Document


class DocumentCRUD:

    @staticmethod
    def get_by_hash(file_hash: str):

        db: Session = SessionLocal()

        try:
            return (
                db.query(Document)
                .filter(Document.file_hash == file_hash)
                .first()
            )

        finally:
            db.close()

    @staticmethod
    def create(document):

        db: Session = SessionLocal()

        try:
            db.add(document)
            db.commit()
            db.refresh(document)

        finally:
            db.close()