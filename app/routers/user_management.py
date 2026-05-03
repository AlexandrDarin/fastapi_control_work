"""Роутер для управления пользователями (задание 11.1 и 11.2)"""
from fastapi import APIRouter, HTTPException, Response
from app.schemas import UserIn, UserOut
from itertools import count
from threading import Lock

router = APIRouter(prefix="/api/users", tags=["user_management"])

# In-memory хранилище
db: dict[int, dict] = {}
_id_seq = count(start=1)
_id_lock = Lock()

def next_user_id() -> int:
    with _id_lock:
        return next(_id_seq)

@router.post("/", response_model=UserOut, status_code=201)
def create_user(user: UserIn):
    """Создание пользователя"""
    user_id = next_user_id()
    db[user_id] = user.model_dump()
    return {"id": user_id, **db[user_id]}

@router.get("/{user_id}", response_model=UserOut)
def get_user(user_id: int):
    """Получение пользователя по ID"""
    if user_id not in db:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user_id, **db[user_id]}

@router.delete("/{user_id}", status_code=204)
def delete_user(user_id: int):
    """Удаление пользователя по ID"""
    if db.pop(user_id, None) is None:
        raise HTTPException(status_code=404, detail="User not found")
    return Response(status_code=204)

# Функция для очистки БД в тестах
def clear_db():
    """Очистка хранилища"""
    global db, _id_seq, _id_lock
    db.clear()
    with _id_lock:
        _id_seq = count(start=1)