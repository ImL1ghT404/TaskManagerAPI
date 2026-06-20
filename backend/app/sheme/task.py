from app.sheme.base import Base
from typing import Optional

class TaskCreate(Base):
    owner_id: int
    project_id: int | None = None
    header: str
    content: str

class TaskUpdate(Base):
    header: Optional[str] = None
    content: Optional[str] = None
    project_id: Optional[int] | None = None

class TaskResponse(Base):
    id: int
    header: str
    content: str

class TasksResponse(Base):
    tasks: list[TaskResponse]