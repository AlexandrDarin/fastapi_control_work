"""Пользовательские исключения для задания 10.1"""
from fastapi import HTTPException

class CustomExceptionA(HTTPException):
    """Исключение для ошибок валидации товара"""
    def __init__(self, detail: str = "Invalid product data"):
        super().__init__(status_code=400, detail=detail)

class CustomExceptionB(HTTPException):
    """Исключение для ошибок поиска ресурса"""
    def __init__(self, detail: str = "Resource not found"):
        super().__init__(status_code=404, detail=detail)

class ProductNotFoundError(CustomExceptionB):
    """Товар не найден"""
    def __init__(self, product_id: int):
        super().__init__(detail=f"Product with id {product_id} not found")

class InvalidProductPriceError(CustomExceptionA):
    """Некорректная цена товара"""
    def __init__(self, price: float):
        super().__init__(detail=f"Invalid product price: {price}. Price must be greater than 0")