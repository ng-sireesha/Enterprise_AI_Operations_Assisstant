from app.llm.llm_service import LLMService

llm = LLMService()

prompt = "Explain what Retrieval Augmented Generation is in 5 lines."

for chunk in llm.stream(prompt):
    print(chunk, end="", flush=True)