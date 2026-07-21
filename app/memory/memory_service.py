from app.database.crud import ChatCRUD


class MemoryService:

    def add_message(
        self,
        session_id: str,
        role: str,
        message: str
    ):

        ChatCRUD.add_message(
            session_id=session_id,
            role=role,
            message=message
        )

    def get_history(
        self,
        session_id: str
    ):

        history = ChatCRUD.get_history(session_id)

        return [
            {
                "role": chat.role,
                "message": chat.message
            }
            for chat in history
        ]

    def clear_history(
        self,
        session_id: str
    ):

        ChatCRUD.clear_history(session_id)


memory_service = MemoryService()