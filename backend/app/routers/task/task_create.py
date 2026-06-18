from fastapi import APIRouter, Depends
from fastapi.requests import Request
from app.services.database.task import TaskService
from app.models.base import get_db
from app.services.token.functions.get_id_by_cookie import get_user_id_by_cookie

router=APIRouter()

@router.post("/tasks")
def create_task(
    header: str,
    content: str,
    requests: Request,
    db=Depends(get_db),
):
    # Create service
    task_service=TaskService(db)

    # Get user_Id
    owner_id=get_user_id_by_cookie(requests)

    # Create task
    task=task_service.create_task(
        owner_id,
        header,
        content
    )

    return {
        "header":header,
        "content":content
    }