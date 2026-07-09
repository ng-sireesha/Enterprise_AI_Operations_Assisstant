class PromptBuilder:

    @staticmethod
    def build(question: str, context: str, history: list):

        conversation = ""

        for message in history:
            conversation += (
                f"{message['role'].capitalize()}: "
                f"{message['message']}\n"
            )

        return f"""
You are an Enterprise AI Assistant.

Use ONLY the provided context.

If the answer is not present,
reply exactly:

"I couldn't find that information in the uploaded documents."

Conversation History:
{conversation}

Context:
{context}

Current Question:
{question}

Answer:
"""