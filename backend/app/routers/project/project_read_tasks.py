from fastapi import (
    APIRouter, 
    Depends,
    HTTPException
)
from fastapi.requests import Request
from app.services.database.task import TaskService
from app.models.base import get_db
from app.services.token.functions.get_id_by_cookie import get_user_id_by_cookie
from app.sheme.project import ProjectsResponse
from app.sheme.task import TasksResponse

router=APIRouter()

@router.get(
    "/projects/{project_id}/tasks", 
    tags=["Projects"], 
    response_model=TasksResponse
)
def read_task_project(
    project_id: int,
    request: Request,
    db=Depends(get_db)
) -> dict:
    if project_id <= 0:
        raise HTTPException(
            status_code=400, 
            detail="Project id must be greater than 0"
        )
    
    task_service=TaskService(db)

    user_id=get_user_id_by_cookie(request)

    tasks=task_service.get_tasks_by_project_id_and_founder_id(
        user_id,
        project_id
    )

    if tasks is None:
        raise HTTPException(status_code=404, detail="Project not found")
    
    return {
        "tasks": tasks
    }
