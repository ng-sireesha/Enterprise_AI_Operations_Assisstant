from app.database.crud import ChatCRUD
from app.database.database import SessionLocal


class MemoryService:

    def add_message(
        self,
        session_id: str,
        role: str,
        message: str
    ):

        db = SessionLocal()

        try:

            ChatCRUD.add_message(
                db,
                session_id,
                role,
                message
            )

        finally:

            db.close()

    def get_history(
        self,
        session_id: str
    ):

        db = SessionLocal()

        try:

            history = ChatCRUD.get_history(
                db,
                session_id
            )

            return [
                {
                    "role": chat.role,
                    "message": chat.message
                }
                for chat in history
            ]

        finally:

            db.close()

    def clear_history(
        self,
        session_id: str
    ):

        db = SessionLocal()

        try:

            ChatCRUD.clear_history(
                db,
                session_id
            )

        finally:

            db.close()


memory_service = MemoryService()