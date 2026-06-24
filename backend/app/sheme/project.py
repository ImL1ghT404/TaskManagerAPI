from app.sheme.base import Base
from typing import Optional
from app.sheme.user import UserDataProject
from pydantic import Field

class ProjectUpdate(Base):
    name: Optional[str] = Field(
        default=None, 
        min_length=5, 
        max_length=60, 
        pattern=r'^[\w\s\-]+$'
    )
    
    members: Optional[list[str]] = None

class ProjectResponse(Base):
    id: int
    name: str
    members: list[UserDataProject]

class ProjectsResponse(Base):
    projects: list[ProjectResponse]


from pydantic import Field

class ProjectCreate(Base):
    name: str = Field(
        min_length=5, 
        max_length=60, 
        pattern=r'^[\w\s\-]+$'
        )
    