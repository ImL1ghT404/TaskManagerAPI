from app.sheme.base import Base
from pydantic import Field

class Login(Base):
    username: str = Field(
        min_length=3,
        max_length=16
    )

    password: str = Field(
        min_length=8,
        max_length=32
    )