from typer import prompt

from app.memory import memory_service
from app.llm.llm_service import LLMService
from app.prompts.prompt_builder import PromptBuilder
from app.services.retrieval_service import RetrievalService
from app.retrieval.query_rewriter import  QueryRewriter

class ChatService:

    def __init__(self):

        self.retriever = RetrievalService()
        self.llm = LLMService()
        self.rewriter = QueryRewriter()

    def chat(self, session_id: str, question: str):

        history = memory_service.get_history(session_id)
        search_query = self.rewriter.rewrite(question, history) 
        print(f"\nSearch query: {search_query}\n")
        result = self.retriever.retrieve(search_query)

        context = result["context"]
        sources = result["sources"]
        confidence = result["best_score"]

        prompt = PromptBuilder.build(
            question=question,
            context=context,
            history=history
        )

        answer = self.llm.generate(prompt)

        memory_service.add_message(
            session_id,
            "user",
            question
        )

        memory_service.add_message(
            session_id,
            "assistant",
            answer
        )

        return {
            "answer": answer,
            "confidence": confidence,
            "sources": sources
        }
    def stream_chat(self, session_id: str, question: str):

        history = memory_service.get_history(session_id)

        search_query = self.rewriter.rewrite(
            question,
            history
        )

        result = self.retriever.retrieve(search_query)

        context = result["context"]

        prompt = PromptBuilder.build(
        question=question,
        context=context,
        history=history
    )

        complete_answer = ""

        for chunk in self.llm.stream(prompt):

            complete_answer += chunk

            yield chunk

    # Save conversation after streaming finishes
        memory_service.add_message(
            session_id,
            "user",
            question
        )

        memory_service.add_message(
            session_id,
            "assistant",
            complete_answer
        )