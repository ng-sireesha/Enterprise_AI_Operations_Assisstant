from fastapi import APIRouter

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import ChatService
from fastapi.responses import StreamingResponse

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

chat_service = ChatService()


@router.post(
    "/",
    response_model=ChatResponse
)
def chat(request: ChatRequest):

    response = chat_service.chat(
        session_id=request.session_id,
        question=request.question
    )

    return ChatResponse(**response)

@router.post("/stream")
def stream_chat(request: ChatRequest):

    generator = chat_service.stream_chat(
        session_id=request.session_id,
        question=request.question
    )

    return StreamingResponse(
        generator,
        media_type="text/plain"
    )