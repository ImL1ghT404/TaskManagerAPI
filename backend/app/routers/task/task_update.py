from fastapi import (
    APIRouter, 
    Depends, 
    HTTPException
)
from fastapi.requests import Request
from app.models.base import get_db
from app.services.database.task import TaskService
from app.services.token.functions.get_id_by_cookie import get_user_id_by_cookie
from app.sheme.task import TaskUpdate
from app.sheme.task import TaskResponse
from app.services.database.project import ProjectService

router=APIRouter()

@router.patch(
    "/tasks/{task_id}", 
    response_model=TaskResponse, 
    tags=["Tasks"]
)
def update_task(
    task_id: int, 
    task_data: TaskUpdate, 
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
    project_service=ProjectService(db)

    if task_data.project_id is not None:
        if task_data.project_id <= 0:
            raise HTTPException(
                status_code=400, 
                detail="Invalid project_id"
            )
    
        project=project_service.get_project_by_id_and_owner_id(
            task_data.project_id, user_id
        )

        if not project:
            raise HTTPException(
                status_code=404,
                detail="Project not found"
            )

    task=task_service.update_task(
        task_id, user_id, 
        task_data
    )

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task is not found!"
        )
    
    return task
