import json
import re

from app.llm.llm_service import LLMService
from app.schemas.document_metadata import DocumentMetadata
from app.utils.metadata_normalizer import normalize_domain


class MetadataAgent:

    def __init__(self):
        self.llm = LLMService()

    # ---------------------------------------------------
    # Extract metadata during document upload
    # ---------------------------------------------------
    def extract(self, text: str) -> DocumentMetadata:

        prompt = f"""
You are an Enterprise Knowledge Extraction Agent.

Analyze the following enterprise project document.

Extract the metadata.

Return ONLY valid JSON.

Do NOT explain anything.
Do NOT use markdown.
Do NOT wrap the JSON inside ```json.

If some information is missing, return null.

Return exactly this JSON:

{{
    "project_name": "",
    "client": "",
    "domain": "",
    "technologies": [],
    "business_problem": "",
    "solution": "",
    "business_impact": "",
    "completion_year": "",
    "document_owner": "",
    "confidence": 0.95,
    "missing_fields": []
}}

Document:

{text[:6000]}
"""

        response = self.llm.generate(prompt)

        print("\n========== RAW LLM RESPONSE ==========")
        print(response)
        print("======================================\n")

        response = response.strip()

        if response.startswith("```json"):
            response = response.replace("```json", "")

        response = response.replace("```", "").strip()

        try:
            metadata = json.loads(response)
            metadata["domain"] = normalize_domain(
            metadata.get("domain")
            )

        except Exception as e:

            print("JSON Parsing Failed")
            print(e)

            metadata = {
                "project_name": "",
                "client": "",
                "domain": "",
                "technologies": [],
                "business_problem": "",
                "solution": "",
                "business_impact": "",
                "completion_year": "",
                "document_owner": "",
                "confidence": 0.0,
                "missing_fields": []
            }

        return DocumentMetadata(**metadata)

    # ---------------------------------------------------
    # Extract metadata filters from user query
    # ---------------------------------------------------
    def extract_filters(self, question: str) -> dict:

        prompt = f"""
You are an Enterprise Search Metadata Agent.

Extract ONLY the metadata filters explicitly mentioned in the user's question.

Possible fields:

- project_name
- client
- domain
- completion_year
- document_owner

Return ONLY valid JSON.

Do NOT explain anything.
Do NOT use markdown.
Do NOT add any text before or after the JSON.

If a field is not mentioned, return null.

Example:

Question:
Show me marketing projects completed in 2024.

Output:

{{
    "project_name": null,
    "client": null,
    "domain": "MARKETING",
    "completion_year": "2024",
    "document_owner": null
}}

Question:
{question}
"""

        response = self.llm.generate(prompt)

        print("\n========== FILTER RESPONSE ==========")
        print(response)
        print("=====================================\n")

        response = response.strip()

        # Remove markdown fences
        response = response.replace("```json", "")
        response = response.replace("```", "").strip()

        # Extract JSON even if the LLM adds extra text
        match = re.search(r"\{.*\}", response, re.DOTALL)

        if match:
            response = match.group(0)

        try:
            filters = json.loads(response)

            print("\nParsed Filters:")
            print(filters)

            return filters

        except Exception as e:

            print("\nFilter Parsing Failed")
            print(e)

            return {
                "project_name": None,
                "client": None,
                "domain": None,
                "completion_year": None,
                "document_owner": None,
            }