from fastapi import FastAPI

from app.routers.login import router as login_router
from app.routers.registration import router as register_router
from app.routers.test import router as test_router

app=FastAPI()

app.include_router(login_router)
app.include_router(register_router)
app.include_router(test_router)