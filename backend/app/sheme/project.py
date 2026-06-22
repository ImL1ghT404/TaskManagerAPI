from app.sheme.base import Base
from typing import Optional
from app.sheme.user import UserDataProject

class ProjectUpdate(Base):
    name: Optional[str] = None
    # Add members by user_id
    members: Optional[list[str]] = None

class ProjectResponse(Base):
    id: int
    name: str
    members: list[UserDataProject]

class ProjectsResponse(Base):
    projects: list[ProjectResponse]


class ProjectCreate(Base):
    name: str
