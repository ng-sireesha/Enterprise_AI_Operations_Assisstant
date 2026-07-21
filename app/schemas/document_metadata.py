from pydantic import BaseModel, Field
from typing import List, Optional


class DocumentMetadata(BaseModel):

    project_name: Optional[str] = None

    client: Optional[str] = None

    domain: Optional[str] = None

    technologies: List[str] = Field(default_factory=list)

    business_problem: Optional[str] = None

    solution: Optional[str] = None

    business_impact: Optional[str] = None

    completion_year: Optional[str] = None

    document_owner: Optional[str] = None

    confidence: float = 0.0

    missing_fields: List[str] = Field(default_factory=list)