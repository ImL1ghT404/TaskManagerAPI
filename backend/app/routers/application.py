from fastapi import FastAPI

from app.routers.auth.login import router as login_router
from app.routers.auth.registration import router as register_router
from app.routers.task.task_create import router as create_task_router

app=FastAPI()

app.include_router(login_router)
app.include_router(register_router)
app.include_router(create_task_router)