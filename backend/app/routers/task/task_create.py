from fastapi import (
    APIRouter, 
    Depends
)
from fastapi.requests import Request
from app.services.database.task import TaskService
from app.models.base import get_db
from app.services.token.functions.get_id_by_cookie import get_user_id_by_cookie
from app.sheme.task import TaskResponse

router=APIRouter()

@router.post(
    "/tasks", 
    response_model=TaskResponse, 
    tags=["Tasks"]
)
def create_task(
    header: str,
    content: str,
    requests: Request,
    db=Depends(get_db),
):
    # Create service
    task_service=TaskService(db)

    # Get user_Id
    user_id=get_user_id_by_cookie(requests)

    # Create task
    task=task_service.create_task(
        user_id,
        header,
        content
    )

    # Send task
    return task