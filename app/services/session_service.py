from app.database.database import SessionLocal
from app.database.crud import ChatCRUD


class SessionService:

    def get_sessions(self):

        db = SessionLocal()

        try:
            crud = ChatCRUD(db)

            sessions = crud.get_sessions()

            return [
                {
                    "session_id": session.session_id
                }
                for session in sessions
            ]

        finally:
            db.close()

    def get_messages(self, session_id):

        db = SessionLocal()

        try:
            crud = ChatCRUD(db)

            messages = crud.get_messages(session_id)

            return [
                {
                    "role": message.role,
                    "message": message.message
                }
                for message in messages
            ]

        finally:
            db.close()

    def delete_session(self, session_id):

        db = SessionLocal()

        try:
            crud = ChatCRUD(db)

            crud.delete_session(session_id)

            return {
                "message": "Session deleted successfully"
            }

        finally:
            db.close()