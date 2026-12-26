from fastapi.testclient import TestClient
from app.main import app

def test_add():
    with TestClient(app) as client:
        response = client.post("/calculate", json={"operation": "add", "x": 4, "y": 3})
        assert response.status_code == 200
        assert response.json() == {"operation": "add", "result": 7}
