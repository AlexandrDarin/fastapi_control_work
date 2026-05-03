"""Тесты пользовательской обработки ошибок (задание 10.1)"""
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_custom_exception_a():
    """Тест CustomExceptionA (невалидная цена)"""
    response = client.post("/products/", json={
        "title": "Bad Product",
        "price": -5,
        "count": 1
    })
    assert response.status_code == 400
    assert "error_code" in response.json()
    assert response.json()["error_code"] == 400
    assert "Validation Error" in response.json()["error_message"]

def test_custom_exception_b():
    """Тест CustomExceptionB (товар не найден)"""
    response = client.get("/products/99999")
    assert response.status_code == 404
    assert response.json()["error_code"] == 404
    assert "Not Found Error" in response.json()["error_message"]