from fastapi import APIRouter
from app.sheme.login import Login

router=APIRouter()

@router.post("/login")
def login(data: Login):
    # check password

    return {
        "username": data.username,
        "password": data.password
    }