import json
from pathlib import Path

from app.services.parse_service import scan_repo


INDEX_DIR = Path("data/indexes")
INDEX_DIR.mkdir(
    parents=True,
    exist_ok=True
)


def build_index(repo_id: str, repo_path: str) -> dict:

    result = scan_repo(repo_path)

    chunks = []


    for file_item in result["files"]:

        content = file_item["content"]

        chunk_size = 500


        for i in range(
            0,
            len(content),
            chunk_size
        ):

            chunk_text = content[
                i:i + chunk_size
            ].strip()


            if not chunk_text:
                continue


            chunks.append(
                {
                    "repo_id": repo_id,

                    "path": file_item["path"],

                    "suffix": file_item["suffix"],

                    "chunk_id": len(chunks) + 1,

                    "content": chunk_text
                }
            )


    index_path = INDEX_DIR / f"{repo_id}.json"


    with open(
        index_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            chunks,
            f,
            ensure_ascii=False,
            indent=2
        )


    return {
        "repo_id": repo_id,

        "index_path": str(
            index_path
        ).replace("\\", "/"),

        "chunk_count": len(chunks)
    }