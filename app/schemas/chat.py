from pydantic import BaseModel


class Source(BaseModel):
    document: str
    page: int | str


class ChatRequest(BaseModel):
    session_id: str
    question: str


class ChatResponse(BaseModel):
    answer: str
    confidence: float
    sources: list[Source]