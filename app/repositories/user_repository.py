import json
from pathlib import Path
from typing import List, Optional
from app.models.user_model import User, UserCreate, UserUpdate
from datetime import datetime

MOCK_FILE = Path(__file__).parent.parent.parent / "mock-users.json"


class UserRepository:
    def __init__(self):
        with open(MOCK_FILE, "r", encoding="utf-8") as f:
            self.users = [User (**u) for u in json.load(f)]

    def get_all(self) -> List[User ]:
        return self.users

    def get_by_id(self, user_id: int) -> Optional[User ]:
        for user in self.users:
            if user.id == user_id:
                return user
        return None

    def create(self, user_create: UserCreate) -> User:
        new_id = max(u.id for u in self.users) + 1 if self.users else 1
        new_user = User(
            id=new_id,
            name=user_create.name,
            email=user_create.email,
            role=user_create.role,
            is_active=user_create.is_active,
            created_at=datetime.utcnow()
        )
        self.users.append(new_user)
        return new_user

    def update(self, user_id: int, user_update: UserUpdate) -> Optional[User ]:
        user = self.get_by_id(user_id)
        if not user:
            return None
        if user_update.name is not None:
            user.name = user_update.name
        if user_update.email is not None:
            user.email = user_update.email
        if user_update.role is not None:
            user.role = user_update.role
        if user_update.is_active is not None:
            user.is_active = user_update.is_active
        return user

    def delete(self, user_id: int) -> bool:
        user = self.get_by_id(user_id)
        if not user:
            return False
        self.users.remove(user)
        return True