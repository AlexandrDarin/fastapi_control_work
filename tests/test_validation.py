"""Тесты валидации данных (задание 10.2)"""
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_valid_user_registration():
    """Тест успешной регистрации с валидными данными"""
    response = client.post("/users/register", json={
        "username": "john_doe",
        "age": 25,
        "email": "john@example.com",
        "password": "securepass123",
        "phone": "+1234567890"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "john_doe"
    assert data["age"] == 25
    assert data["email"] == "john@example.com"

def test_invalid_age_too_young():
    """Тест с возрастом меньше 18"""
    response = client.post("/users/register", json={
        "username": "young_user",
        "age": 16,
        "email": "young@example.com",
        "password": "password123"
    })
    assert response.status_code == 422
    assert "ensure this value is greater than 18" in str(response.json())

def test_invalid_email():
    """Тест с невалидным email"""
    response = client.post("/users/register", json={
        "username": "testuser",
        "age": 20,
        "email": "not-an-email",
        "password": "password123"
    })
    assert response.status_code == 422

def test_short_password():
    """Тест с коротким паролем"""
    response = client.post("/users/register", json={
        "username": "testuser",
        "age": 20,
        "email": "test@example.com",
        "password": "short"
    })
    assert response.status_code == 422

def test_missing_required_fields():
    """Тест с отсутствующими обязательными полями"""
    response = client.post("/users/register", json={
        "username": "testuser",
        "age": 20
    })
    assert response.status_code == 422