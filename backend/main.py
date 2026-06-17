import uvicorn 
from app.routers.application import app

if __name__=="__main__":
    uvicorn.run(
        "main:app"
    )