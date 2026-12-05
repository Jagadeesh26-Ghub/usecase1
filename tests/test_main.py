from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["version"] == "1.0.0"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_order():
    response = client.post(
        "/orders", json={"product_name": "Laptop", "quantity": 2, "unit_price": 50000}
    )

    assert response.status_code == 201
    assert response.json()["total_price"] == 100000


def test_invalid_order():
    response = client.post(
        "/orders", json={"product_name": "Laptop", "quantity": -2, "unit_price": 50000}
    )

    assert response.status_code == 422


def test_order_not_found():
    response = client.get("/orders/99999")
    assert response.status_code == 404
