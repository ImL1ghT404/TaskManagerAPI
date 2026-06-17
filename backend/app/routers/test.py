from fastapi import APIRouter, Request, HTTPException
from app.services.token import TokenService, TokenType

router=APIRouter()

@router.get("/me")
def me(requests: Request):
    token_service=TokenService()

    access_token=requests.cookies.get("access_token")
    if not access_token:
        raise HTTPException(
            status_code=401
        )
    else:
        payload=token_service.check_token(access_token, TokenType.access)
        return {'user id': payload['user_id']}