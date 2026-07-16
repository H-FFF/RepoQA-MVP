from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Demo Todo API")

TODOS = []

class TodoCreate(BaseModel):
    title: str
    done: bool = False

@app.get("/ping")
def ping():
    return {"message": "ok"}

@app.get("/todos")
def list_todos():
    return {"items": TODOS}

@app.post("/todos")
def create_todo(todo: TodoCreate):
    item = {"id": len(TODOS) + 1, "title": todo.title, "done": todo.done}
    TODOS.append(item)
    return item
