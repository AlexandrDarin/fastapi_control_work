"""Тесты управления пользователями (задание 11.1)"""
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.routers import user_management

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_db():
    """Очистка БД перед каждым тестом"""
    user_management.clear_db()
    yield

def test_create_user():
    """Тест создания пользователя"""
    response = client.post("/api/users/", json={
        "username": "testuser",
        "age": 25
    })
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "testuser"
    assert data["age"] == 25
    assert "id" in data

def test_get_existing_user():
    """Тест получения существующего пользователя"""
    # Сначала создаем пользователя
    create_response = client.post("/api/users/", json={
        "username": "gettest",
        "age": 30
    })
    user_id = create_response.json()["id"]
    
    # Получаем его
    get_response = client.get(f"/api/users/{user_id}")
    assert get_response.status_code == 200
    data = get_response.json()
    assert data["username"] == "gettest"
    assert data["age"] == 30

def test_get_nonexistent_user():
    """Тест получения несуществующего пользователя"""
    response = client.get("/api/users/99999")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"

def test_delete_existing_user():
    """Тест удаления существующего пользователя"""
    # Создаем пользователя
    create_response = client.post("/api/users/", json={
        "username": "deleteme",
        "age": 40
    })
    user_id = create_response.json()["id"]
    
    # Удаляем его
    delete_response = client.delete(f"/api/users/{user_id}")
    assert delete_response.status_code == 204
    
    # Проверяем, что его больше нет
    get_response = client.get(f"/api/users/{user_id}")
    assert get_response.status_code == 404

def test_delete_nonexistent_user():
    """Тест повторного удаления несуществующего пользователя"""
    response = client.delete("/api/users/99999")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"