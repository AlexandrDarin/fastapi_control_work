"""Пользовательские обработчики ошибок для задания 10.1"""
from fastapi import Request
from fastapi.responses import JSONResponse
from app.exceptions import CustomExceptionA, CustomExceptionB
from pydantic import BaseModel

class ErrorResponse(BaseModel):
    """Модель ответа об ошибке"""
    error_code: int
    error_message: str
    details: str | None = None

async def custom_exception_a_handler(request: Request, exc: CustomExceptionA):
    """Обработчик для CustomExceptionA"""
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(
            error_code=exc.status_code,
            error_message="Validation Error",
            details=exc.detail
        ).dict()
    )

async def custom_exception_b_handler(request: Request, exc: CustomExceptionB):
    """Обработчик для CustomExceptionB"""
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(
            error_code=exc.status_code,
            error_message="Not Found Error",
            details=exc.detail
        ).dict()
    )