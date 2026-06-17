# app/models/user.py
from sqlalchemy import Column, String, Integer, DateTime, func
from sqlalchemy.orm import relationship
from app.models.base import Base
from app.models.project_members import project_members

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    date_registration = Column(DateTime, server_default=func.now())

    # особисті задачі (project_id = null)
    tasks = relationship("Task", back_populates="owner")

    # проекти, які цей юзер заснував
    owned_projects = relationship("Project", back_populates="founder")

    # проекти, в яких юзер є учасником (включно з тими, що сам заснував, якщо додати себе в members)
    projects = relationship(
        "Project",
        secondary=project_members,
        back_populates="members"
    )