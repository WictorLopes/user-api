from fastapi import APIRouter, Query, HTTPException, status
from typing import Optional
from app.services.user_service import UserService
from app.models.user_model import User, UserCreate, UserUpdate
from app.config import settings

router = APIRouter()
service = UserService()

@router.get("/users")
def get_users(
    page: int = Query(1, ge=1),
    page_size: int = Query(settings.PAGE_SIZE_DEFAULT, ge=1, le=settings.PAGE_SIZE_MAX),
    q: Optional[str] = None,
    role: Optional[str] = None,
    is_active: Optional[bool] = None
):
    users, total = service.filter_users(q=q, role=role, is_active=is_active, page=page, page_size=page_size)
    return {
        "data": users,
        "pagination": {
            "page": page,
            "page_size": page_size,
            "total": total,
            "total_pages": (total + page_size - 1) // page_size
        }
    }

@router.get("/users/{user_id}")
def get_user(user_id: int):
    user = service.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User  not found")
    return user

@router.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(user_create: UserCreate):
    user = service.create_user(user_create)
    return user

@router.put("/users/{user_id}")
def update_user(user_id: int, user_update: UserUpdate):
    user = service.update_user(user_id, user_update)
    if not user:
        raise HTTPException(status_code=404, detail="User  not found")
    return user

@router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int):
    success = service.delete_user(user_id)
    if not success:
        raise HTTPException(status_code=404, detail="User  not found")
    return