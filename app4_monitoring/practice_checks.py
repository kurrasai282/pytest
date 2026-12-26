from fastapi.testclient import TestClient
from app.main import app
from app import service

def test_monitoring_summary():
    service.clear()
    with TestClient(app) as client:
        assert client.get("/summary").json() == {"total": 0, "online": 0, "offline": 0}
        client.post("/check", json={"name": "a", "online": True})
        client.post("/check", json={"name": "a", "online": False})
        assert client.get("/summary").json() == {"total": 2, "online": 1, "offline": 1}
