from sqlalchemy import select
from app.models.task import Task
from app.sheme.task import TaskUpdate
from app.services.database.project import ProjectService

class TaskService:
    def __init__(self, db):
        self.db = db
        self.project_service=ProjectService(self.db)

    def create_task(
        self,
        owner_id: int,
        header: str,
        content: str,
        project_id: int | None = None
    ) -> Task | None:
        if project_id is not None:
            if project_id <= 0:
                return False
            else:
                project=self.project_service.get_project_by_id_and_founder_id(
                    owner_id, project_id 
                )

                if not project:
                    project_id=None
       
        task = Task(
            owner_id=owner_id,
            header=header,
            content=content,
            project_id=project_id
        )

        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)

        return task

    def get_tasks_by_owner_id(
            self, 
            owner_id: int
        ) -> list[Task]:
        return self.db.execute(
            select(Task).where(Task.owner_id == owner_id)
        ).scalars().all()

    def get_tasks_by_header(
            self, 
            header: str
        ) -> list[Task]:
        return self.db.execute(
            select(Task).where(Task.header == header)
        ).scalars().all()

    def get_tasks_by_project_id_and_founder_id(
            self, 
            founder_id: int,
            project_id: int
        ) -> list[Task] | None:
        project=self.project_service.get_project_by_id_and_founder_id(
            founder_id,
            project_id
        )

        if not project:
            return None
        
        return project.tasks
    
    def get_task_by_id_and_owner_id_and_project_id(
            self,
            owner_id: int,
            project_id: int,
            task_id: int
    ) -> Task:
        return self.db.execute(
            select(Task).where(
                Task.id==task_id,
                Task.owner_id==owner_id,
                Task.project_id==project_id
            )
        ).scalar_one_or_none()

    def get_task_by_id_and_owner_id(
            self, 
            task_id: int, 
            owner_id: int
        ) -> Task:
        return self.db.execute(
            select(Task).where(
                Task.id == task_id,
                Task.owner_id == owner_id
            )
        ).scalar_one_or_none()

    def update_task(
            self, 
            task_id: int, 
            owner_id: int, 
            task_data: TaskUpdate
        ) -> Task | None:
        task = self.get_task_by_id_and_owner_id(task_id, owner_id)

        if not task:
            return None

        if task_data.header is not None:
            task.header = task_data.header

        if task_data.content is not None:
            task.content = task_data.content

        if task_data.project_id is not None and task_data.project_id>0:
            task.project_id = task_data.project_id

        self.db.commit()
        self.db.refresh(task)

        return task

    def delete_task(
            self, 
            task_id: int,
            owner_id: int
        ) -> bool:
        task = self.get_task_by_id_and_owner_id(
            task_id, 
            owner_id
        )

        if not task:
            return False

        self.db.delete(task)
        self.db.commit()

        return True
    
    