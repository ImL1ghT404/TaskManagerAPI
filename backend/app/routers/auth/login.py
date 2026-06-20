from fastapi import (
    APIRouter, 
    HTTPException, 
    Depends
)
from fastapi.responses import JSONResponse
from app.models.base import get_db
from app.sheme.login import Login
from app.services.hash import HashService
from app.services.token.token import (
    TokenService, 
    TokenType
)
from app.services.database.user import UserService
from config import (
    ACCESS_EXP_TIME,
    REFRESH_EXP_TIME
)

router=APIRouter()

@router.post(
    "/login", 
    tags=["Auth"]
)
def login(
    data: Login, 
    db=Depends(get_db)
):
    # Create service
    hash_service=HashService()
    user_service=UserService(db)
    token_service=TokenService()

    # Get user
    user=user_service.get_user_by_username(data.username)
    if not user:
        raise HTTPException(
            status_code=404
        )
    
    # Check password
    check_password=hash_service.check_password(
        data.password, 
        user.password
    )
    if check_password is False:
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )
    
    # Create response
    response=JSONResponse(
        status_code=200,
        content={
            'message':"You are login in!"
        }
    )

    # Create tokens
    access_token=token_service.create_token(
        user.id, 
        TokenType.access
    )
    refresh_token=token_service.create_token(
        user.id, 
        TokenType.refresh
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