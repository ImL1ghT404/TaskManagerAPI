import jwt
from enum import Enum
from datetime import (
    datetime, 
    timezone, 
    timedelta
)
from config import (
    ACCESS_EXP_TIME,
    REFRESH_EXP_TIME,
    ACCESS_SECRET_KEY,
    REFRESH_SECRET_KEY
)

class TokenType(str, Enum):
    access = "access"
    refresh = "refresh"

class TokenService:
    def create_token(
            self, 
            user_id: int, 
            token_type: TokenType
        ) -> str:
        if token_type == TokenType.access:
            secret_key_type = ACCESS_SECRET_KEY
            exp_time = ACCESS_EXP_TIME
        else:
            secret_key_type = REFRESH_SECRET_KEY
            exp_time = REFRESH_EXP_TIME

        payload = {
            "user_id": user_id,
            "type": token_type.value,
            "exp": datetime.now(tz=timezone.utc) + timedelta(seconds=exp_time)
        }

        return jwt.encode(payload, secret_key_type, algorithm="HS256")

    def check_token(
            self, 
            token: str, 
            token_type: TokenType
        ) -> dict:
        if token_type == TokenType.access:
            secret_key_type = ACCESS_SECRET_KEY
        else:
            secret_key_type = REFRESH_SECRET_KEY

        return jwt.decode(token, secret_key_type, algorithms=["HS256"])
