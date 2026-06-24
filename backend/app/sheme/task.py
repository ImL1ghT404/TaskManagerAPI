from app.sheme.base import Base
from typing import Optional
from pydantic import Field

class TaskCreate(Base):
    header: str = Field(
        min_length=3,
        max_length=256
    )
    content: str = Field(
        min_length=3,
        max_length=1000
    )
    project_id: None | int = None


class TaskUpdate(Base):
    header: Optional[str] = Field(
        default=None, 
        min_length=3,
        max_length=256
    )
    content: Optional[str] = Field(
        default=None, 
        min_length=3,
        max_length=1000
    )
    project_id: Optional[int] | None = None

class TaskResponse(Base):
    id: int
    header: str
    content: str
    project_id: int | None

class TasksResponse(Base):
    tasks: list[TaskResponse]

