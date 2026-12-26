import requests
from fastapi.testclient import TestClient
from app.main import app
from app import client

def test_products_count(monkeypatch):
    def fake_get(url):
        assert url == "http://127.0.0.1:8003/products"
        return [{"id": 1}, {"id": 2}, {"id": 3}]
    monkeypatch.setattr(client, "get_list", fake_get)
    with TestClient(app) as api:
        response = api.get("/products-count")
        assert response.status_code == 200
        assert response.json() == {"count": 3}

def test_products_count_failure(monkeypatch):
    def fail(url):
        raise requests.ConnectionError("offline")
    monkeypatch.setattr(client, "get_list", fail)
    with TestClient(app) as api:
        assert api.get("/products-count").status_code == 502
