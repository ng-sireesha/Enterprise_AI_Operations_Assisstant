from collections import defaultdict


class MemoryService:

    def __init__(self):
        self.chat_history = defaultdict(list)

    def add_message(self, session_id: str, role: str, message: str):

        self.chat_history[session_id].append(
            {
                "role": role,
                "message": message
            }
        )

        print("\n===== MEMORY AFTER ADD =====")
        print(self.chat_history)
        print("============================\n")

    def get_history(self, session_id: str):

        print("\n===== MEMORY FETCH =====")
        print(self.chat_history)
        print("========================\n")

        return self.chat_history.get(session_id, [])

    def clear_history(self, session_id: str):

        if session_id in self.chat_history:
            del self.chat_history[session_id]