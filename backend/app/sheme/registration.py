from app.sheme.base import Base
from pydantic import Field, EmailStr

class Registration(Base):
    username: str = Field(
        min_length=3,
        max_length=16,
        pattern=r'^[\w\s\-]+$'
    )

    email: EmailStr

    password: str = Field(
        min_length=8,
        max_length=32
    )