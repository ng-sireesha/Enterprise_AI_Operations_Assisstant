from sqlalchemy.orm import Session

from app.database.models import ChatMessage


class ChatCRUD:

    @staticmethod
    def add_message(
        db: Session,
        session_id: str,
        role: str,
        message: str
    ):

        chat = ChatMessage(
            session_id=session_id,
            role=role,
            message=message
        )

        db.add(chat)
        db.commit()

    @staticmethod
    def get_history(
        db: Session,
        session_id: str
    ):

        return (
            db.query(ChatMessage)
            .filter(
                ChatMessage.session_id == session_id
            )
            .order_by(ChatMessage.id)
            .all()
        )

    @staticmethod
    def clear_history(
        db: Session,
        session_id: str
    ):

        (
            db.query(ChatMessage)
            .filter(
                ChatMessage.session_id == session_id
            )
            .delete()
        )

        db.commit()

def get_sessions(self):

    return (
        self.db.query(ChatMessage.session_id)
        .distinct()
        .all()
    )
def get_messages(self, session_id: str):

    return (
        self.db.query(ChatMessage)
        .filter(ChatMessage.session_id == session_id)
        .order_by(ChatMessage.id)
        .all()
    )
def delete_session(self, session_id: str):

    (
        self.db.query(ChatMessage)
        .filter(ChatMessage.session_id == session_id)
        .delete()
    )

    self.db.commit()