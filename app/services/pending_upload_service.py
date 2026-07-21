from app.database.crud import PendingUploadCRUD
from app.database.database import SessionLocal
from app.database.models import PendingUpload


class PendingUploadService:

    @staticmethod
    def create(
        filename: str,
        filepath: str,
        text: str,
        metadata: dict,
        questions: list,
    ):

        db = SessionLocal()

        try:
            return PendingUploadCRUD.create(
                db=db,
                filename=filename,
                filepath=filepath,
                extracted_text=text,
                metadata=metadata,
                questions=questions,
            )

        finally:
            db.close()

    @staticmethod
    def get(upload_id: int):

        db = SessionLocal()

        try:
            return PendingUploadCRUD.get(
                db=db,
                upload_id=upload_id,
            )

        finally:
            db.close()

    @staticmethod
    def delete(upload_id: int):

        db = SessionLocal()

        try:
            print(f"Trying to delete upload_id = {upload_id}")

            rows_deleted = (
                db.query(PendingUpload)
                .filter(PendingUpload.id == upload_id)
                .delete(synchronize_session=False)
            )

            db.commit()

            print(f"Rows Deleted = {rows_deleted}")

        finally:
            db.close()