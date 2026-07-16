from pydantic import BaseModel
from typing import List


class RepoUploadResponse(BaseModel):
    repo_id: str
    filename: str
    zip_path: str


class RepoParseRequest(BaseModel):
    repo_id: str
    zip_path: str


class RepoFileItem(BaseModel):
    path: str
    suffix: str
    content: str


class RepoParseResponse(BaseModel):
    repo_id: str
    repo_path: str
    file_count: int
    preview: List[str]
    message: str


class RepoIndexRequest(BaseModel):
    repo_id: str
    repo_path: str


class RepoIndexResponse(BaseModel):
    repo_id: str
    index_path: str
    chunk_count: int
    message: str