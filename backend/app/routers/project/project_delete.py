from fastapi import (
    APIRouter, 
    Depends, 
    HTTPException
)
from fastapi.requests import Request
from app.services.database.project import ProjectService
from app.models.base import get_db
from app.services.token.functions.get_id_by_cookie import get_user_id_by_cookie

router=APIRouter()

@router.delete(
    "/projects", 
    tags=["Projects"]
)
def delete_project(
    request: Request, 
    project_id: int,
    db=Depends(get_db)
):
    # Create service
    project_service=ProjectService(db)

    # Get user_id
    user_id=get_user_id_by_cookie(request)

    # Delete project
    is_deleted=project_service.delete_project(
        user_id, 
        project_id
    )
    if is_deleted is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found!"
        )

    # Send response
    return {
        "message": "Project has deleted!"
    }