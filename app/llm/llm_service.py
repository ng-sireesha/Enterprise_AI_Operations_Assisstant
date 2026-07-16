from langchain_ollama import ChatOllama


class LLMService:

    def __init__(self):

        self.llm = ChatOllama(
            model="llama3",
            temperature=0,
        )

    def generate(self, prompt: str) -> str:

        response = self.llm.invoke(prompt)

        return response.content

    def stream(self, prompt: str):

        for chunk in self.llm.stream(prompt):

            yield chunk.content