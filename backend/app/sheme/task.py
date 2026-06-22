from app.sheme.base import Base
from typing import Optional

class TaskCreate(Base):
    header: str
    content: str
    project_id: None | int = None

class TaskUpdate(Base):
    header: Optional[str] = None
    content: Optional[str] = None
    project_id: Optional[int] | None = None

class TaskResponse(Base):
    id: int
    header: str
    content: str
    project_id: int | None

class TasksResponse(Base):
    tasks: list[TaskResponse]

