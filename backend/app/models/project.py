# app/models/project.py
from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from app.models.base import Base
from app.models.project_members import project_members

class Project(Base):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    founder_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, server_default=func.now())

    founder = relationship("User", back_populates="owned_projects")

    members = relationship(
        "User",
        secondary=project_members,
        back_populates="projects"
    )

    tasks = relationship("Task", back_populates="project")