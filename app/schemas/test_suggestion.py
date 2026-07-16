from pydantic import BaseModel
from typing import List


class TestSuggestionRequest(BaseModel):
    repo_id: str
    target: str


class TestSuggestionResponse(BaseModel):
    repo_id: str
    target: str
    suggestions: List[str]
    references: List[str]