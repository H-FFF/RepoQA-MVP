from fastapi import APIRouter

from app.schemas.qa import QAAskRequest
from app.services.qa_service import ask_repo


router = APIRouter()


@router.post("/qa")
def qa(request: QAAskRequest):

    return ask_repo(
        request.repo_id,
        request.question,
        request.mode
    )