import uvicorn
from app.models.user import User
from app.models.project import Project 
from app.models.task import Task
from app.models.project_members import project_members  
from app.routers.application import app

if __name__ == "__main__":
    uvicorn.run("main:app")