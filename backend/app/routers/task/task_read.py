from fastapi import (
    APIRouter, 
    Depends,
    HTTPException
)
from fastapi.requests import Request
from app.models.base import get_db
from app.services.database.task import TaskService
from app.services.token.functions.get_id_by_cookie import get_user_id_by_cookie
from app.sheme.task import TaskResponse

router=APIRouter()

@router.get(
    "/tasks/{task_id}", 
    response_model=TaskResponse, 
    tags=["Tasks"]
)
def get_tasks(
    task_id: int, 
    requests: Request, 
    db=Depends(get_db)
) -> dict:
    if task_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Invalid project id"
        )

    user_id=get_user_id_by_cookie(requests)

    task_service=TaskService(db)

    task=task_service.get_task_by_id_and_owner_id(
        task_id, 
        user_id
    )

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task has not found!"
        )

    return task
