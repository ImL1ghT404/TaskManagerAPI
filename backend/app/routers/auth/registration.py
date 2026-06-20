from fastapi import (
    APIRouter, 
    Depends, 
    HTTPException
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
    db=Depends(get_db)
):
    # Create services
    hash_service=HashService()
    db_service=UserService(db)
    token_service=TokenService()

    # Check unique username
    unique_username = db_service.get_user_by_username(data.username)

    if unique_username:
        raise HTTPException(
            status_code=409,
            detail="Username already taken"
        )
    
    # Check unique email
    unique_email = db_service.get_user_by_email(data.email)

    if unique_email:
        raise HTTPException(
            status_code=409,
            detail="Email already taken"
        )

    # Hash password
    hased_password=hash_service.hash_password(data.password)
    
    # Add user to db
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

    # Gen tokens
    access_token=token_service.create_token(
        user.id, 
        TokenType.access
    )
    refresh_token=token_service.create_token(
        user.id, 
        TokenType.refresh
    )

    # Create response
    response=JSONResponse(
        status_code=200,
        content={'message':"You have successfully registered!"}
    )

    # Put access token
    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=ACCESS_EXP_TIME
    )

    # Put refresh token
    response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=REFRESH_EXP_TIME
    )

    # Send response
    return response