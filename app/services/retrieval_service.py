from app.vector_store.qdrant_service import QdrantService


class RetrievalService:

    def __init__(self):
        self.vector_store = QdrantService()

    def retrieve(self, question: str):

        results = self.vector_store.similarity_search_with_score(question)

        context = []
        scores = []
        sources = []
        seen_sources = set()

        print("\n" + "=" * 70)
        print(f"Question: {question}")
        print(f"Retrieved Documents: {len(results)}")
        print("=" * 70)

        for index, (doc, score) in enumerate(results, start=1):

            print(f"\nDocument {index}")
            print("-" * 70)
            print(f"Score: {score}")
            print(f"Content:\n{doc.page_content}")
            print(f"Metadata: {doc.metadata}")
            print("-" * 70)

            context.append(doc.page_content)
            scores.append(score)

            source = (
                doc.metadata.get("source", "Unknown"),
                doc.metadata.get("page", 0)
            )

            if source not in seen_sources:
                seen_sources.add(source)

                sources.append(
                    {
                        "document": source[0],
                        "page": source[1] + 1   # Convert to 1-based page numbering
                    }
                )

        final_context = "\n\n".join(context)

        print("\nFinal Context")
        print("=" * 70)
        print(final_context)
        print("=" * 70)

        best_score = max(scores) if scores else 0.0

        return {
            "context": final_context,
            "sources": sources,
            "scores": scores,
            "best_score": best_score
        }