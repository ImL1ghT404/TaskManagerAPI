from fastapi import (
    APIRouter, 
    Depends
)
from fastapi.requests import Request
from app.services.database.project import ProjectService
from app.services.token.functions.get_id_by_cookie import get_user_id_by_cookie
from app.sheme.project import ProjectResponse
from app.models.base import get_db
from app.sheme.project import ProjectCreate

router=APIRouter()

@router.post(
    "/projects", 
    response_model=ProjectResponse,
    tags=["Projects"]
)
def create_project(
    data: ProjectCreate, 
    request: Request,
    db=Depends(get_db)
) -> dict:
    project_service=ProjectService(db)

    user_id=get_user_id_by_cookie(request)

    project=project_service.create_project(
        data.name, 
        user_id
    )

    return project