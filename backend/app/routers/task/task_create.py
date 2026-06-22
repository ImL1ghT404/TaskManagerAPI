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
from app.sheme.task import TaskCreate
from app.services.database.project import ProjectService

router=APIRouter()

@router.post(
    "/tasks",
    response_model=TaskResponse,
    tags=["Tasks"]
)
def create_task(
    task_data: TaskCreate,
    request: Request,
    db=Depends(get_db),
) -> dict:
    task_service = TaskService(db)
    project_service = ProjectService(db)

    user_id = get_user_id_by_cookie(request)

    if task_data.project_id is not None:
        if task_data.project_id <= 0:
            raise HTTPException(
                status_code=400,
                detail="Invalid project id"
            )

        project = project_service.get_project_by_id_and_founder_id(
            user_id,
            task_data.project_id
        )

        if not project:
            raise HTTPException(
                status_code=404,
                detail="Project not found"
            )

    task = task_service.create_task(
        user_id,
        task_data.header,
        task_data.content,
        task_data.project_id
    )

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task creation failed"
        )

    if task is False:
        raise HTTPException(
            status_code=403,
            detail="Incorrect project id"
        )

    return task