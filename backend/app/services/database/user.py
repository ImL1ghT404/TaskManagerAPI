from app.models.user import User
from enum import Enum
from sqlalchemy import select
from app.sheme.user import UserUpdate
from app.services.hash import HashService

class UserInfoType(str, Enum):
    id = "id"
    username = "username"
    email = "email"

class UserService:
    def __init__(self, db):
        self.hash_service=HashService()
        self.db=db

    def create_user(
            self,
            username: str,
            email: str,
            password: str
    ) -> User:
        user=User(
            username=username,
            email=email,
            password=password
        )
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user
    
    def get_user_by_id(
            self, 
            user_id: int
        ) -> User:
        return self.db.execute(
            select(User).where(User.id == user_id)
        ).scalar_one_or_none()


    def get_user_by_username(
            self, 
            username: str
        ) -> User:
        return self.db.execute(
            select(User).where(User.username == username)
        ).scalar_one_or_none()


    def get_user_by_email(
            self, 
            email: str
        ) -> User:
        return self.db.execute(
            select(User).where(User.email == email)
        ).scalar_one_or_none()
    
    def get_users_by_names(
            self, 
            members_name: list[str]
    ) -> list[User]:
        return self.db.execute(
            select(User).where(
                User.username.in_(members_name)
            )
        ).scalars().all()

    def delete_user(
            self,
            username: str
    ) -> bool:
        user=self.get_user_by_username(username)
        if not user:
            return False
        else:
            self.db.delete(user)
            self.db.commit()
            return True
      
    def update_user(
            self, 
            user_id: int, 
            user_data: UserUpdate
    ) -> User:
        user=self.get_user_by_id(user_id)
        if not user:
            return None
        
        if user_data.username is not None:
            user.username=user_data.username

        if user_data.email is not None:
            user.email=user_data.email

        if user_data.password is not None:
            user.password=self.hash_service.hash_password(user_data.password)

        self.db.commit()
        self.db.refresh(user)
        return user