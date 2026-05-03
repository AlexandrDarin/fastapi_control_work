"""Роутер для валидации пользователей (задание 10.2)"""
from fastapi import APIRouter, HTTPException
from app.schemas import User, UserResponse

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/register", response_model=UserResponse)
def register_user(user: User):
    """Регистрация пользователя с валидацией"""
    # Если дошли сюда - валидация Pydantic прошла успешно
    return UserResponse(
        username=user.username,
        age=user.age,
        email=user.email,
        phone=user.phone if user.phone else 'Unknown'
    )