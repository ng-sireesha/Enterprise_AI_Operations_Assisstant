from fastapi import APIRouter

from app.services.retrieval_service import RetrievalService

router = APIRouter(
    prefix="/search",
    tags=["Search"]
)


@router.get("/")
def search(query: str):

    docs = RetrievalService().retrieve(query)

    return {
        "results": [
            doc.page_content
            for doc in docs
        ]
    }