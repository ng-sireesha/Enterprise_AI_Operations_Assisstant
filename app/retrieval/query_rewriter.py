from app.llm.llm_service import LLMService


class QueryRewriter:

    def __init__(self):
        self.llm = LLMService()

    def rewrite(self, question: str, history: list) -> str:

        if not history:
            return question

        conversation = ""

        for message in history:
            conversation += (
                f"{message['role'].capitalize()}: "
                f"{message['message']}\n"
            )

        prompt = f"""
You are an AI assistant whose only job is to rewrite the user's latest
question into a complete standalone search query.

Conversation History:
{conversation}

Latest Question:
{question}

Rewrite the latest question so it can be understood without the conversation.

Return ONLY the rewritten question.
"""

        rewritten_question = self.llm.generate(prompt)

        print("\n" + "=" * 60)
        print("REWRITTEN QUERY")
        print("=" * 60)
        print(rewritten_question)
        print("=" * 60)

        return rewritten_question.strip()