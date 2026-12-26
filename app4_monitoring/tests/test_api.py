from fastapi.testclient import TestClient
from app.main import app
from app import service

def test_record_check():
    service.clear()
    with TestClient(app) as client:
        response = client.post("/check", json={"name": " demo ", "online": True})
        assert response.status_code == 201
        assert response.json() == {"name": "demo", "online": True}
        assert len(client.get("/checks").json()) == 1
