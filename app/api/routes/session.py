from fastapi import APIRouter

from app.services.session_service import SessionService

router = APIRouter(
    prefix="/sessions",
    tags=["Sessions"]
)

session_service = SessionService()


@router.get("/")
def get_sessions():

    return session_service.get_sessions()


@router.get("/{session_id}")
def get_messages(session_id: str):

    return {
        "session_id": session_id,
        "messages": session_service.get_messages(session_id)
    }


@router.delete("/{session_id}")
def delete_session(session_id: str):

    return session_service.delete_session(session_id)