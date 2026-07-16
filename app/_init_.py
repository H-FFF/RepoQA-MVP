from pathlib import Path
from zipfile import ZipFile

REPO_DIR = Path("data/repos")
REPO_DIR.mkdir(parents=True, exist_ok=True)


def unzip_repo(zip_path: str, repo_id: str) -> str:
    target_dir = REPO_DIR / repo_id
    target_dir.mkdir(parents=True, exist_ok=True)

    with ZipFile(zip_path, "r") as zip_file:
        zip_file.extractall(target_dir)

    return str(target_dir).replace("\\", "/")