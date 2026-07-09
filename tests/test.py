from app.llm.llm_service import LLMService

response = LLMService().generate(
    "What is Artificial Intelligence?"
)

print(response)