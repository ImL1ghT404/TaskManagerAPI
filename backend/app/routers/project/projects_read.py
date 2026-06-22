from fastapi import (
    APIRouter, 
    Depends
)
from fastapi.requests import Request
from app.services.database.project import ProjectService
from app.models.base import get_db
from app.services.token.functions.get_id_by_cookie import get_user_id_by_cookie
from app.sheme.project import ProjectsResponse

router=APIRouter()

@router.get(
    "/projects", 
    tags=["Projects"], 
    response_model=ProjectsResponse
)
def read_projects(
    request: Request,
    db=Depends(get_db)
) -> dict:
    project_service=ProjectService(db)

    user_id=get_user_id_by_cookie(request)

    projects=project_service.get_projects_by_founder_id(user_id)

    return {
        "projects": projects
    }