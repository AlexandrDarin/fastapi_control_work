"""Pydantic схемы для валидации данных"""
from pydantic import BaseModel, conint, EmailStr, constr, Field, validator
from typing import Optional

# Схемы для задания 9.1 (Product)
class ProductBase(BaseModel):
    title: str
    price: float
    count: int

class ProductCreate(ProductBase):
    pass

class ProductResponse(ProductBase):
    id: int
    description: str

    class Config:
        from_attributes = True

# Схемы для задания 10.2 (User валидация)
class User(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    age: conint(gt=18, lt=150)  # больше 18, меньше 150
    email: EmailStr
    password: constr(min_length=8, max_length=16)
    phone: Optional[str] = 'Unknown'

    @validator('username')
    def username_alphanumeric(cls, v):
        if not v.isalnum():
            raise ValueError('Username must be alphanumeric')
        return v

class UserResponse(BaseModel):
    username: str
    age: int
    email: EmailStr
    phone: str

# Схемы для задания 11.1 и 11.2
class UserIn(BaseModel):
    username: str
    age: int

class UserOut(BaseModel):
    id: int
    username: str
    age: int