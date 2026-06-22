from fastapi import FastAPI

from app.routers.auth.login import router as login_router
from app.routers.auth.registration import router as register_router
from app.routers.task.task_create import router as create_task_router
from app.routers.task.task_read import router as read_task_router
from app.routers.task.task_delete import router as delete_task_router
from app.routers.task.tasks_read import router as read_tasks_router
from app.routers.task.task_update import router as update_task_router
from app.routers.project.project_create import router as create_project_router
from app.routers.project.project_delete import router as delete_project_router
from app.routers.project.projects_read import router as read_projects_router
from app.routers.project.project_read import router as read_project_router
from app.routers.project.project_update import router as update_project_router
from app.routers.project.project_read_task import router as read_task_project_router
from app.routers.project.project_read_tasks import router as read_tasks_project_router

app=FastAPI(title="Task-Manager-API",)

# Auth
app.include_router(login_router)
app.include_router(register_router)

# Task
app.include_router(create_task_router)
app.include_router(read_tasks_router)
app.include_router(read_task_router)
app.include_router(delete_task_router)
app.include_router(update_task_router)

# Project
app.include_router(create_project_router)
app.include_router(delete_project_router)
app.include_router(read_projects_router)
app.include_router(read_project_router)
app.include_router(update_project_router)

# Project task
app.include_router(read_task_project_router)
app.include_router(read_tasks_project_router)