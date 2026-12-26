from fastapi.testclient import TestClient
from app.main import app
from app import repository

def test_product_pagination():
    repository.clear()
    with TestClient(app) as client:
        for name in ("A", "B", "C"):
            client.post("/products", json={"name": name, "price": 1})
        response = client.get("/products", params={"skip": 1, "limit": 1})
        assert response.status_code == 200
        assert [p["name"] for p in response.json()] == ["B"]
        assert client.get("/products", params={"skip": -1}).status_code == 422
        assert client.get("/products", params={"limit": 0}).status_code == 422
