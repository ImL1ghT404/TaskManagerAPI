from fastapi import HTTPException, Request
from app.services.token.token import TokenService, TokenType

def get_user_id_by_cookie(request: Request) -> int:
    token_service = TokenService()

    access_token = request.cookies.get("access_token")

    if not access_token:
        raise HTTPException(
            status_code=401,
            detail="Access token not found"
        )

    payload = token_service.check_token(
        access_token,
        TokenType.access
    )

    return payload["user_id"]