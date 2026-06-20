from fastapi import (
    APIRouter, 
    Depends
)
from fastapi.requests import Request
from app.services.database.project import ProjectService
from app.services.token.functions.get_id_by_cookie import get_user_id_by_cookie
from app.sheme.project import ProjectResponse
from app.models.base import get_db

router=APIRouter()

@router.post(
    "/projects", 
    response_model=ProjectResponse,
    tags=["Projects"]
)
def create_project(
    name: str, 
    request: Request,
    db=Depends(get_db)
):
    # Create services
    project_service=ProjectService(db)

    # Get user_id
    user_id=get_user_id_by_cookie(request)

    # Create project
    project=project_service.create_project(
        name, 
        user_id
    )

    # Send response
    return project