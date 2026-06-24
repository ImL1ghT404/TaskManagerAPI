from fastapi import (
    APIRouter, 
    Depends, 
    HTTPException,
    Response
)
from fastapi.responses import JSONResponse
from app.sheme.registration import Registration
from app.services.hash import HashService
from app.services.database.user import UserService
from app.models.base import get_db
from app.services.token.token import (
    TokenService, 
    TokenType
)
from config import (
    ACCESS_EXP_TIME,
    REFRESH_EXP_TIME
)

router=APIRouter()

@router.post(
    "/registration", 
    tags=["Auth"]
)
def registration(
    data: Registration, 
    response: Response,
    db=Depends(get_db)
) -> dict:
    hash_service=HashService()
    db_service=UserService(db)
    token_service=TokenService()

    unique_username = db_service.get_user_by_username(data.username)

    if unique_username:
        raise HTTPException(
            status_code=409,
            detail="Username already taken"
        )
    
    unique_email = db_service.get_user_by_email(data.email)

    if unique_email:
        raise HTTPException(
            status_code=409,
            detail="Email already taken"
        )

    hased_password=hash_service.hash_password(data.password)
    
    user=db_service.create_user(
        data.username,
        data.email,
        hased_password
    )

    if not user:
        return JSONResponse(
            status_code=400,
            content={"message": "Registration failed"}
        )

    access_token=token_service.create_token(
        user.id, 
        TokenType.access
    )
    
    refresh_token=token_service.create_token(
        user.id, 
        TokenType.refresh
    )

    json_response=JSONResponse(
        status_code=201,
        content={"message": "You have successfully registered!"}
    )

    json_response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=ACCESS_EXP_TIME
    )

    json_response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=REFRESH_EXP_TIME
    )

    return json_response