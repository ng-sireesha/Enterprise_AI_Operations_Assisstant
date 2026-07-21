from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text

from app.database.database import Base


class ChatHistory(Base):

    __tablename__ = "chat_history"

    id = Column(Integer, primary_key=True, index=True)

    session_id = Column(String, index=True)

    role = Column(String)

    message = Column(Text)


class Document(Base):

    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)

    document_id = Column(String, unique=True, nullable=False)

    filename = Column(String, nullable=False)

    file_hash = Column(String, unique=True, nullable=False)

    uploaded_at = Column(String, nullable=False)

class PendingUpload(Base):

    __tablename__ = "pending_uploads"

    id = Column(Integer, primary_key=True, index=True)

    filename = Column(Text)

    filepath = Column(Text)

    extracted_text = Column(Text)

    metadata_json = Column(Text)

    questions_json = Column(Text)