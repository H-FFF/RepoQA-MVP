from fastapi import APIRouter, File, UploadFile

from app.schemas.repo import (
    RepoUploadResponse,
    RepoParseRequest,
    RepoParseResponse,
    RepoIndexRequest,
    RepoIndexResponse,
)
from app.services.file_service import save_upload_file
from app.services.parse_service import scan_repo
from app.services.index_service import build_index
from app.utils.zip_utils import unzip_repo

router = APIRouter()


@router.post("/upload", response_model=RepoUploadResponse)
def upload_repo(file: UploadFile = File(...)):
    return save_upload_file(file)


@router.post("/parse", response_model=RepoParseResponse)
def parse_repo(request: RepoParseRequest):
    repo_path = unzip_repo(request.zip_path, request.repo_id)
    result = scan_repo(repo_path)

    preview = [item["path"] for item in result["files"][:5]]

    return {
        "repo_id": request.repo_id,
        "repo_path": repo_path,
        "file_count": result["file_count"],
        "preview": preview,
        "message": "repo parsed successfully",
    }


@router.post("/index", response_model=RepoIndexResponse)
def index_repo(request: RepoIndexRequest):
    result = build_index(request.repo_id, request.repo_path)

    return {
        "repo_id": result["repo_id"],
        "index_path": result["index_path"],
        "chunk_count": result["chunk_count"],
        "message": "index built successfully",
    }