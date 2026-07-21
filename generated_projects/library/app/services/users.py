from typing import List, Optional

from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.config import get_db
from app.db.models.users import User
from app.schemas.users import UserCreate, UserUpdate, User as UserSchema


class UserService:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def get_all_users(self) -> List[UserSchema]:
        users = self.db.query(User).all()
        return [UserSchema.from_orm(user) for user in users]

    def get_user_by_id(self, user_id: int) -> Optional[UserSchema]:
        user = self.db.query(User).filter(User.id == user_id).first()
        if user:
            return UserSchema.from_orm(user)
        return None

    def get_user_by_email(self, email: str) -> Optional[UserSchema]:
        user = self.db.query(User).filter(User.email == email).first()
        if user:
            return UserSchema.from_orm(user)
        return None

    def create_user(self, user_data: UserCreate) -> UserSchema:
        user = User(**user_data.dict())
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return UserSchema.from_orm(user)

    def update_user(self, user_id: int, user_data: UserUpdate) -> Optional[UserSchema]:
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            return None

        for field, value in user_data.dict(exclude_unset=True).items():
            setattr(user, field, value)

        self.db.commit()
        self.db.refresh(user)
        return UserSchema.from_orm(user)

    def delete_user(self, user_id: int) -> bool:
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            return False

        self.db.delete(user)
        self.db.commit()
        return True