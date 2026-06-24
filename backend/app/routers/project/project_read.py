from fastapi import (
    APIRouter, 
    Depends, 
    HTTPException
)
from fastapi.requests import Request
from app.services.database.project import ProjectService
from app.models.base import get_db
from app.services.token.functions.get_id_by_cookie import get_user_id_by_cookie
from app.sheme.project import ProjectResponse

router=APIRouter()

@router.get(
    "/projects/{project_id}", 
    tags=["Projects"], 
    response_model=ProjectResponse
)
def read_project(
    project_id: int,
    request: Request,
    db=Depends(get_db)
) -> dict:
    if project_id <= 0:
        raise HTTPException(
            status_code=422, 
            detail="Project id must be greater than 0"
        )

    project_service=ProjectService(db)

    user_id=get_user_id_by_cookie(request)

    project=project_service.get_project_by_id_and_founder_id(
        user_id,
        project_id
    )

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project has not found!"
        )

    return project