from warnings import filters

from app.memory import memory_service
from app.llm.llm_service import LLMService
from app.prompts.prompt_builder import PromptBuilder
from app.services.retrieval_service import RetrievalService
from app.retrieval.query_rewriter import QueryRewriter
from app.agents.metadata_agent import MetadataAgent
from app.utils.metadata_normalizer import normalize_domain


class ChatService:

    def __init__(self):

        self.retriever = RetrievalService()
        self.llm = LLMService()
        self.rewriter = QueryRewriter()
        self.metadata_agent = MetadataAgent()

    # ---------------------------------------------------
    # Normal Chat
    # ---------------------------------------------------

    def chat(self, session_id: str, question: str):

        print("\n" + "=" * 80)
        print("NEW CHAT REQUEST")
        print("=" * 80)

        # -----------------------------
        # Chat History
        # -----------------------------

        history = memory_service.get_history(session_id)

        # -----------------------------
        # Rewrite Query
        # -----------------------------

        search_query = self.rewriter.rewrite(
            question,
            history,
        )

        print(f"\nSearch Query : {search_query}")

        # -----------------------------
        # Metadata Filters
        # -----------------------------

        filters = self.metadata_agent.extract_filters(search_query)
        if filters.get("domain"):
            filters["domain"] = normalize_domain(
                filters["domain"]
    )

        print("\nMetadata Filters")
        print(filters)

        # -----------------------------
        # Retrieval
        # -----------------------------

        result = self.retriever.retrieve(
            question=search_query,
            filters=filters,
        )

        context = result["context"]
        sources = result["sources"]
        confidence = result["best_score"]

        print(f"\nRetrieved Sources : {len(sources)}")
        print(f"Confidence : {confidence}")

        # -----------------------------
        # No Results
        # -----------------------------

        if not context.strip():

            return {
                "answer": (
                    "I couldn't find any relevant information "
                    "matching your request."
                ),
                "confidence": 0,
                "sources": [],
                "documents_used": 0,
            }

        # -----------------------------
        # Prompt
        # -----------------------------

        prompt = PromptBuilder.build(
            question=question,
            context=context,
            history=history,
        )

        # -----------------------------
        # Generate Answer
        # -----------------------------

        answer = self.llm.generate(prompt)

        # -----------------------------
        # Save Chat
        # -----------------------------

        memory_service.add_message(
            session_id,
            "user",
            question,
        )

        memory_service.add_message(
            session_id,
            "assistant",
            answer,
        )

        print("=" * 80)
        print("CHAT COMPLETE")
        print("=" * 80)

        return {

            "answer": answer,

            "confidence": confidence,

            "sources": sources,

            "documents_used": len(sources),
        }

    # ---------------------------------------------------
    # Streaming Chat
    # ---------------------------------------------------

    def stream_chat(self, session_id: str, question: str):

        history = memory_service.get_history(session_id)

        search_query = self.rewriter.rewrite(
            question,
            history,
        )

        filters = self.metadata_agent.extract_filters(search_query)
        if filters.get("domain"):
            filters["domain"] = normalize_domain(
                filters["domain"]
            )

        result = self.retriever.retrieve(
            question=search_query,
            filters=filters,
        )

        context = result["context"]

        if not context.strip():

            yield "I couldn't find any relevant information in the uploaded knowledge base."

            return

        prompt = PromptBuilder.build(
            question=question,
            context=context,
            history=history,
        )

        complete_answer = ""

        for chunk in self.llm.stream(prompt):

            complete_answer += chunk

            yield chunk

        memory_service.add_message(
            session_id,
            "user",
            question,
        )

        memory_service.add_message(
            session_id,
            "assistant",
            complete_answer,
        )