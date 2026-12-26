from fastapi.testclient import TestClient
from app.main import app
from app import repository

def test_create_product():
    repository.clear()
    with TestClient(app) as client:
        response = client.post("/products", json={"name": "  Keyboard ", "price": 10})
        assert response.status_code == 201
        assert response.json() == {"id": 1, "name": "Keyboard", "price": 10}
        assert len(client.get("/products").json()) == 1
