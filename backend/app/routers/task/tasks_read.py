from fastapi import (
    APIRouter, 
    Depends
)
from fastapi.requests import Request
from app.models.base import get_db
from app.services.database.task import TaskService
from app.services.token.functions.get_id_by_cookie import get_user_id_by_cookie
from app.sheme.task import TasksResponse

router=APIRouter()

@router.get(
    "/tasks", 
    response_model=TasksResponse, 
    tags=["Tasks"]
)
def get_tasks(
    requests: Request, 
    db=Depends(get_db)
):
    # Get user_id 
    user_id=get_user_id_by_cookie(requests)

    # Create services
    task_service=TaskService(db)

    # Get tasks
    tasks=task_service.get_tasks_by_owner_id(user_id)

    return {
        "tasks": tasks
    }
