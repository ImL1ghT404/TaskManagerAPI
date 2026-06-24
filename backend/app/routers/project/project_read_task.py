from fastapi import (
    APIRouter, 
    Depends,
    HTTPException
)
from fastapi.requests import Request
from app.services.database.task import TaskService
from app.models.base import get_db
from app.services.token.functions.get_id_by_cookie import get_user_id_by_cookie
from app.sheme.task import TaskResponse

router=APIRouter()

@router.get(
    "/projects/{project_id}/tasks/{task_id}", 
    tags=["Projects"], 
    response_model=TaskResponse
)
def read_task_project(
    project_id: int,
    task_id: int,
    request: Request,
    db=Depends(get_db)
) -> dict:
    if project_id <= 0 or task_id <= 0: 
        raise HTTPException(
            status_code=422, 
            detail="Id must be greater than 0"
        )

    task_service=TaskService(db)

    user_id=get_user_id_by_cookie(request)

    task=task_service.get_task_by_id_and_owner_id_and_project_id( 
        user_id,
        project_id,
        task_id
    )

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task has not found!"
        )

    return task
