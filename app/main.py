"""Главный файл FastAPI приложения"""
from fastapi import FastAPI
from app.routers import products, users, user_management
from app.error_handlers import custom_exception_a_handler, custom_exception_b_handler
from app.exceptions import CustomExceptionA, CustomExceptionB

app = FastAPI(
    title="FastAPI Control Work",
    description="Приложение с миграциями, обработкой ошибок и валидацией",
    version="1.0.0"
)

# Регистрация роутеров
app.include_router(products.router)
app.include_router(users.router)
app.include_router(user_management.router)

# Регистрация обработчиков ошибок
app.add_exception_handler(CustomExceptionA, custom_exception_a_handler)
app.add_exception_handler(CustomExceptionB, custom_exception_b_handler)

@app.get("/")
def root():
    """Корневой endpoint"""
    return {
        "message": "Welcome to FastAPI Control Work",
        "endpoints": {
            "products": "/products",
            "user_validation": "/users/register",
            "user_management": "/api/users"
        }
    }