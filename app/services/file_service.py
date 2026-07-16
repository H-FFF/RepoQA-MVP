from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile


UPLOAD_DIR = Path("data/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


def save_upload_file(file: UploadFile) -> dict:
    repo_id = uuid4().hex
    filename = file.filename or "repo.zip"
    save_path = UPLOAD_DIR / f"{repo_id}_{filename}"

    with open(save_path, "wb") as f:
        f.write(file.file.read())

    return {
        "repo_id": repo_id,
        "filename": filename,
        "zip_path": str(save_path).replace("\\", "/"),
    }