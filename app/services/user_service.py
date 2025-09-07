from typing import List, Optional, Tuple
from app.repositories.user_repository import UserRepository
from app.models.user_model import User, UserCreate, UserUpdate

class UserService:
    def __init__(self):
        self.repo = UserRepository()

    def filter_users(
        self,
        q: Optional[str] = None,
        role: Optional[str] = None,
        is_active: Optional[bool] = None,
        page: int = 1,
        page_size: int = 10
    ) -> Tuple[List[User ], int]:
        users = self.repo.get_all()

        if q:
            q_lower = q.lower()
            users = [u for u in users if q_lower in u.name.lower() or q_lower in u.email.lower()]
        if role:
            users = [u for u in users if u.role == role]
        if is_active is not None:
            users = [u for u in users if u.is_active == is_active]

        total = len(users)

        start = (page - 1) * page_size
        end = start + page_size
        users_page = users[start:end]

        return users_page, total

    def get_user(self, user_id: int) -> Optional[User ]:
        return self.repo.get_by_id(user_id)

    def create_user(self, user_create: UserCreate) -> User:
        return self.repo.create(user_create)

    def update_user(self, user_id: int, user_update: UserUpdate) -> Optional[User ]:
        return self.repo.update(user_id, user_update)

    def delete_user(self, user_id: int) -> bool:
        return self.repo.delete(user_id)