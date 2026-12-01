from fastapi import APIRouter, HTTPException
from models.task import Task, TaskOut

router = APIRouter(prefix="/tasks", tags=["tasks"])

fake_db = [
    {
        "id": 1,
        "title": "make a log",
        "description": "quartal log",
        "is_completed": False,
        "category": {"name": "work", "color": "blue"},
        "internal_note": "must be ready before friday"
    }
]


@router.get("/", response_model=list[TaskOut])
def get_tasks():
    return fake_db


@router.post("/", response_model=TaskOut)
def create_task(task: Task):
    new_task = task.model_dump()
    new_task["id"] = len(fake_db) + 1
    fake_db.append(new_task)
    return new_task


@router.get("/{task_id}", response_model=TaskOut)
def get_task(task_id: int):
    for task in fake_db:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")