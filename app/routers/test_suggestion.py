from fastapi import APIRouter

from app.schemas.test_suggestion import (
    TestSuggestionRequest,
    TestSuggestionResponse,
)
from app.services.test_service import generate_test_suggestions

router = APIRouter()


@router.post("/generate", response_model=TestSuggestionResponse)
def generate_test_suggestion(request: TestSuggestionRequest):
    return generate_test_suggestions(request.repo_id, request.target)