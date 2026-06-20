from sqlalchemy import select
from app.models.project import Project

class ProjectService:
    def __init__(self, db):
        self.db=db

    def get_project_by_id_and_owner_id(
            self, 
            project_id: int, 
            owner_id: int
        ):
        return self.db.execute(
            select(Project).where(
                Project.id == project_id,
                Project.founder_id == owner_id
            )
        ).scalar_one_or_none()
