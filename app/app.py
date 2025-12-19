from datetime import datetime
from typing import List
from uuid import uuid4

from fastapi import FastAPI, HTTPException

from app.typings import TodoCreate, TodoResponse, TodoUpdate

app = FastAPI(title="TODO List API")

todos_db = {}


def get_timestamp():
    return datetime.now()


@app.post("/todos", response_model=TodoResponse, status_code=201)
async def create_todo(todo: TodoCreate):
    """Create a new TODO item"""
    todo_id = str(uuid4())
    timestamp = get_timestamp()

    todo_data = {
        "id": todo_id,
        "title": todo.title,
        "description": todo.description,
        "completed": todo.completed,
        "created_at": timestamp,
        "updated_at": timestamp,
    }

    todos_db[todo_id] = todo_data
    return todo_data


@app.get("/todos", response_model=List[TodoResponse])
async def get_all_todos():
    """Get all TODO items"""
    return list(todos_db.values())


@app.get("/todos/{todo_id}", response_model=TodoResponse)
async def get_todo(todo_id: str):
    """Get a specific TODO item by ID"""
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="TODO not found")
    return todos_db[todo_id]


@app.put("/todos/{todo_id}", response_model=TodoResponse)
async def update_todo(todo_id: str, todo: TodoUpdate):
    """Update a TODO item"""
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="TODO not found")

    existing_todo = todos_db[todo_id]

    update_data = todo.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        existing_todo[field] = value

    existing_todo["updated_at"] = get_timestamp()

    todos_db[todo_id] = existing_todo
    return existing_todo


@app.delete("/todos/{todo_id}", status_code=204)
async def delete_todo(todo_id: str):
    """Delete a TODO item"""
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="TODO not found")

    del todos_db[todo_id]
    return None


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to TODO List API",
        "docs": "/docs",
        "total_todos": len(todos_db),
    }
