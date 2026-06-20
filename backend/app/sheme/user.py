from app.sheme.base import Base
from typing import Optional

class UserUpdate(Base):
    username: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None

class UserDataProject(Base):
    id: int
    username: str