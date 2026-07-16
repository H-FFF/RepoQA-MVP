from pydantic import BaseModel
from typing import List


class QAAskRequest(BaseModel):
    repo_id: str
    question: str
    mode: str = "qa"


class QAAskResponse(BaseModel):
    repo_id: str
    question: str
    answer: str
    references: List[str]
    matched_chunks: int