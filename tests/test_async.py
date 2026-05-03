"""Асинхронные тесты с Faker (задание 11.2)"""
import pytest
from httpx import AsyncClient, ASGITransport
from faker import Faker
from app.main import app
from app.routers import user_management

fake = Faker()

@pytest.fixture(autouse=True)
def clear_db():
    """Очистка БД перед каждым тестом"""
    user_management.clear_db()
    yield

@pytest.mark.asyncio
async def test_async_create_user():
    """Асинхронный тест создания пользователя"""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        username = fake.user_name()
        age = fake.random_int(min=18, max=100)
        
        response = await ac.post("/api/users/", json={
            "username": username,
            "age": age
        })
        
        assert response.status_code == 201
        data = response.json()
        assert data["username"] == username
        assert data["age"] == age
        assert "id" in data

@pytest.mark.asyncio
async def test_async_get_user():
    """Асинхронный тест получения пользователя"""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        # Создаем пользователя через Faker
        username = fake.user_name()
        age = fake.random_int(min=18, max=100)
        
        create_response = await ac.post("/api/users/", json={
            "username": username,
            "age": age
        })
        user_id = create_response.json()["id"]
        
        # Получаем пользователя
        get_response = await ac.get(f"/api/users/{user_id}")
        assert get_response.status_code == 200
        data = get_response.json()
        assert data["username"] == username
        assert data["age"] == age

@pytest.mark.asyncio
async def test_async_get_user_not_found():
    """Асинхронный тест получения несуществующего пользователя"""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/api/users/99999")
        assert response.status_code == 404
        assert response.json()["detail"] == "User not found"

@pytest.mark.asyncio
async def test_async_delete_user():
    """Асинхронный тест удаления пользователя"""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        # Создаем пользователя
        username = fake.user_name()
        age = fake.random_int(min=18, max=100)
        
        create_response = await ac.post("/api/users/", json={
            "username": username,
            "age": age
        })
        user_id = create_response.json()["id"]
        
        # Удаляем пользователя
        delete_response = await ac.delete(f"/api/users/{user_id}")
        assert delete_response.status_code == 204
        
        # Проверяем, что пользователь удален
        get_response = await ac.get(f"/api/users/{user_id}")
        assert get_response.status_code == 404

@pytest.mark.asyncio
async def test_async_delete_user_twice():
    """Асинхронный тест повторного удаления"""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        # Создаем пользователя
        username = fake.user_name()
        age = fake.random_int(min=18, max=100)
        
        create_response = await ac.post("/api/users/", json={
            "username": username,
            "age": age
        })
        user_id = create_response.json()["id"]
        
        # Удаляем один раз
        await ac.delete(f"/api/users/{user_id}")
        
        # Пытаемся удалить снова
        response = await ac.delete(f"/api/users/{user_id}")
        assert response.status_code == 404

@pytest.mark.asyncio
async def test_async_create_multiple_users():
    """Асинхронный тест создания нескольких пользователей"""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        users_data = []
        for _ in range(5):
            user_data = {
                "username": fake.user_name(),
                "age": fake.random_int(min=18, max=100)
            }
            users_data.append(user_data)
            
            response = await ac.post("/api/users/", json=user_data)
            assert response.status_code == 201
            
            data = response.json()
            assert data["username"] == user_data["username"]
            assert data["age"] == user_data["age"]