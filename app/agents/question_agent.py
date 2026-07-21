import json
import re

from app.llm.llm_service import LLMService


class QuestionAgent:

    def __init__(self):
        self.llm = LLMService()

    def generate_questions(self, text, metadata):

        prompt = f"""
You are an Enterprise Knowledge Validation Agent.

The following metadata has already been extracted.

{metadata.model_dump_json(indent=2)}

The following fields are missing:

{metadata.missing_fields}

Generate ONE clarification question for each missing field.

Return ONLY a JSON array.

Example:

[
    {{
        "field": "client",
        "question": "Who is the client?"
    }},
    {{
        "field": "completion_year",
        "question": "What year was this project completed?"
    }},
    {{
        "field": "document_owner",
        "question": "Who owns this document?"
    }}
]

Rules:
- Return ONLY JSON.
- Do NOT return markdown.
- Do NOT use ```json.
- Do NOT write explanations.
"""

        response = self.llm.generate(prompt)

        print("\n========== RAW QUESTION RESPONSE ==========")
        print(response)
        print("===========================================")

        # Remove markdown if the LLM adds it
        response = response.replace("```json", "")
        response = response.replace("```", "")
        response = response.strip()

        # Extract only the JSON array
        match = re.search(r"\[[\s\S]*\]", response)

        if match:
            response = match.group(0)

        try:
            questions = json.loads(response)
            return questions

        except Exception as e:

            print("Question JSON parsing failed")
            print(e)

            return []