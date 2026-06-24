from fastapi import (
    APIRouter, 
    Depends, 
    HTTPException
)
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from app.models.base import get_db
from app.services.database.task import TaskService
from app.services.token.functions.get_id_by_cookie import get_user_id_by_cookie

router=APIRouter()

@router.delete(
    "/tasks", 
    tags=["Tasks"]
)
def delete_task(
    task_id: int, 
    requests: Request, 
    db=Depends(get_db)
):
    if task_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Invalid project id"
        )

    task_service=TaskService(db)

    user_id=get_user_id_by_cookie(requests)

    is_deleted=task_service.delete_task(
        task_id, 
        user_id
    )
    
    if is_deleted is False:
        raise HTTPException(
            status_code=404,
            detail="Task is not found!"
        )
    
    return {"message":"Task has deleted!"}