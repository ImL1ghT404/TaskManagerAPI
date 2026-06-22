from sqlalchemy import select
from app.models.project import Project
from app.sheme.project import ProjectUpdate
from app.services.database.user import UserService

class ProjectService:
    def __init__(self, db):
        self.db=db
        self.user_service=UserService(self.db)

    def create_project(
        self,
        name: str,
        founder_id: int    
    ) -> Project:
      founder=self.user_service.get_user_by_id(founder_id)
      if not founder:
        return None
      
      project=Project(
        name=name,
        founder_id=founder_id,
        members=[founder]
      )  
      self.db.add(project)
      self.db.commit()
      self.db.refresh(project)
      return project
    
    def get_project_by_id(
            self,
            project_id: int
    ) -> Project:
        return self.db.execute(
            select(Project).where(
                Project.id==project_id
            )
        ).scalar_one_or_none()
    
    def get_projects_by_founder_id(
            self,
            founder_id: int
    ) -> Project:
        return self.db.execute(
            select(Project).where(
                Project.founder_id == founder_id
            )
        ).scalars().all()
    
    def get_project_by_founder_id(
            self,
            founder_id: int
    ) -> Project:
        return self.db.execute(
            select(Project).where(
                Project.founder_id == founder_id
            )
        ).scalar_one_or_none()
    
    def get_project_by_id_and_founder_id(
            self, 
            founder_id: int,
            project_id: int
    ) -> Project:
        return self.db.execute(
            select(Project).where(
                Project.id==project_id,
                Project.founder_id==founder_id
            )
        ).scalar_one_or_none()
    
    def update_project(
            self,
            project_id: int,
            founder_id: int,
            project_data: ProjectUpdate
    ) -> Project:
        project=self.get_project_by_id_and_founder_id(
            founder_id,
            project_id
        )
        if not project:
            return None
        
        if project_data.name is not None:
            project.name=project_data.name

        if project_data.members is not None:
            members = self.user_service.get_users_by_names(project_data.members)
            existing_names = {m.username for m in project.members}
            new_members = [m for m in members if m.username not in existing_names]
            project.members.extend(new_members)

        self.db.commit()
        self.db.refresh(project)

        return project
    
    def delete_project(
            self,
            founder_id: int,
            project_id: int
    ) -> bool:
        project=self.get_project_by_id_and_founder_id(
            founder_id, 
            project_id
        )
        
        if not project:
            return None
        
        self.db.delete(project)
        self.db.commit()

        return True

    
