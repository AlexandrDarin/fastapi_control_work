"""Тесты для товаров (задание 9.1)"""
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import SessionLocal, engine
from app.models import Base

client = TestClient(app)

@pytest.fixture
def db():
    """Фикстура для БД"""
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

def test_create_product():
    """Тест создания товара"""
    response = client.post("/products/", json={
        "title": "Test Product",
        "price": 100.50,
        "count": 5
    })
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Product"
    assert data["price"] == 100.50
    assert data["count"] == 5
    assert "id" in data

def test_create_product_invalid_price():
    """Тест создания товара с невалидной ценой"""
    response = client.post("/products/", json={
        "title": "Invalid Product",
        "price": -10,
        "count": 5
    })
    assert response.status_code == 400
    assert "Invalid product price" in response.json()["details"]

def test_get_products():
    """Тест получения списка товаров"""
    client.post("/products/", json={"title": "Product 1", "price": 10, "count": 1})
    client.post("/products/", json={"title": "Product 2", "price": 20, "count": 2})
    
    response = client.get("/products/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 2

def test_get_product_not_found():
    """Тест получения несуществующего товара"""
    response = client.get("/products/99999")
    assert response.status_code == 404
    assert "not found" in response.json()["details"].lower()