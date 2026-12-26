from fastapi.testclient import TestClient
from app.main import app

def test_power():
    import backend_toolkit
    assert backend_toolkit.power(2, 3) == 8
    with TestClient(app) as client:
        response = client.post("/calculate", json={"operation": "power", "x": 2, "y": 3})
        assert response.status_code == 200
        assert response.json() == {"operation": "power", "result": 8}
