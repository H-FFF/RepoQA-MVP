from fastapi import FastAPI
from app.routers import repo, qa, test_suggestion

app = FastAPI(title="RepoQA MVP")

app.include_router(repo.router, prefix="/repo", tags=["repo"])
app.include_router(qa.router, prefix="/qa", tags=["qa"])
app.include_router(test_suggestion.router, prefix="/test-suggestion", tags=["test-suggestion"])


@app.get("/ping")
def ping():
    return {"message": "ok"}