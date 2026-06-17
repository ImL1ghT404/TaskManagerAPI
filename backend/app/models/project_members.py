# app/models/project_members.py
from sqlalchemy import Table, Column, Integer, ForeignKey
from app.models.base import Base

# проміжна таблиця для зв'язку "багато-до-багатьох" User <-> Project
project_members = Table(
    "project_members",
    Base.metadata,
    Column("user_id", Integer, ForeignKey("users.id"), primary_key=True),
    Column("project_id", Integer, ForeignKey("projects.id"), primary_key=True),
)