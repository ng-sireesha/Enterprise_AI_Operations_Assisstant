import re

from app.llm.llm_service import LLMService


class QueryRewriter:

    def __init__(self):
        self.llm = LLMService()

    def rewrite(self, question: str, history: list) -> str:

        # No history -> no rewrite needed
        if not history:
            return question.strip()

        conversation = ""

        for message in history:
            conversation += (
                f"{message['role'].capitalize()}: "
                f"{message['message']}\n"
            )

        prompt = f"""
You are an Enterprise Search Query Rewriter.

Your ONLY job is to rewrite the user's latest question into a complete standalone search query.

Rules:
- Return ONLY the rewritten query.
- Do NOT explain anything.
- Do NOT use markdown.
- Do NOT say "Here is the rewritten question".
- Do NOT add quotes.
- Do NOT number the answer.
- Preserve the original meaning.
- Keep it concise.

Conversation History:
{conversation}

Latest Question:
{question}

Rewritten Query:
"""

        rewritten_question = self.llm.generate(prompt)

        # -----------------------------
        # Clean LLM response
        # -----------------------------
        rewritten_question = rewritten_question.strip()

        rewritten_question = re.sub(
            r"(?i)^here\s+is\s+the\s+rewritten\s+question\s*:?\s*",
            "",
            rewritten_question,
        )

        rewritten_question = re.sub(
            r"(?i)^rewritten\s+(question|query)\s*:?\s*",
            "",
            rewritten_question,
        )

        rewritten_question = rewritten_question.strip().strip('"').strip("'")

        print("\n" + "=" * 60)
        print("REWRITTEN QUERY")
        print("=" * 60)
        print(rewritten_question)
        print("=" * 60)

        return rewritten_question