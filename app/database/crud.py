from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.database.models import ChatHistory, Document,PendingUpload
import json 


class ChatCRUD:

    @staticmethod
    def add_message(
        session_id: str,
        role: str,
        message: str
    ):
        db: Session = SessionLocal()

        try:
            chat = ChatHistory(
                session_id=session_id,
                role=role,
                message=message
            )

            db.add(chat)
            db.commit()

        finally:
            db.close()

    @staticmethod
    def get_history(session_id: str):

        db: Session = SessionLocal()

        try:
            return (
                db.query(ChatHistory)
                .filter(ChatHistory.session_id == session_id)
                .order_by(ChatHistory.id)
                .all()
            )

        finally:
            db.close()

    @staticmethod
    def clear_history(session_id: str):

        db: Session = SessionLocal()

        try:
            (
                db.query(ChatHistory)
                .filter(ChatHistory.session_id == session_id)
                .delete()
            )

            db.commit()

        finally:
            db.close()

    @staticmethod
    def get_sessions():

        db: Session = SessionLocal()

        try:
            return (
                db.query(ChatHistory.session_id)
                .distinct()
                .all()
            )

        finally:
            db.close()

    @staticmethod
    def get_messages(session_id: str):

        db: Session = SessionLocal()

        try:
            return (
                db.query(ChatHistory)
                .filter(ChatHistory.session_id == session_id)
                .order_by(ChatHistory.id)
                .all()
            )

        finally:
            db.close()

    @staticmethod
    def delete_session(session_id: str):

        db: Session = SessionLocal()

        try:
            (
                db.query(ChatHistory)
                .filter(ChatHistory.session_id == session_id)
                .delete()
            )

            db.commit()

        finally:
            db.close()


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
    def create(document: Document):

        db: Session = SessionLocal()

        try:
            db.add(document)
            db.commit()
            db.refresh(document)

            return document

        finally:
            db.close()

    @staticmethod
    def get_all():

        db: Session = SessionLocal()

        try:
            return (
                db.query(Document)
                .order_by(Document.id.desc())
                .all()
            )

        finally:
            db.close()

    @staticmethod
    def get_by_document_id(document_id: str):

        db: Session = SessionLocal()

        try:
            return (
                db.query(Document)
                .filter(Document.document_id == document_id)
                .first()
            )

        finally:
            db.close()

    @staticmethod
    def delete(document_id: str):

        db: Session = SessionLocal()

        try:
            (
                db.query(Document)
                .filter(Document.document_id == document_id)
                .delete()
            )

            db.commit()

        finally:
            db.close()

class PendingUploadCRUD:

    @staticmethod
    def create(
        db,
        filename,
        filepath,
        extracted_text,
        metadata,
        questions,
    ):

        upload = PendingUpload(
            filename=filename,
            filepath=filepath,
            extracted_text=extracted_text,
            metadata_json=json.dumps(metadata),
            questions_json=json.dumps(questions),
        )

        db.add(upload)
        db.commit()
        db.refresh(upload)

        return upload

    @staticmethod
    def get(
        db,
        upload_id,
    ):

        return (
            db.query(PendingUpload)
            .filter(PendingUpload.id == upload_id)
            .first()
        )

    @staticmethod
    def delete(
        db,
        upload_id,
    ):

        (
            db.query(PendingUpload)
            .filter(PendingUpload.id == upload_id)
            .delete()
        )

        db.commit()