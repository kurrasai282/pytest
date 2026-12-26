from fastapi.testclient import TestClient
from app.main import app
from app import repository

def test_get_user_by_id():
    repository.clear()
    with TestClient(app) as client:
        user = client.post("/users", json={"name": "Asha", "email": "a@example.com"}).json()
        assert client.get(f"/users/{user['id']}").json() == user
        missing = client.get("/users/999")
        assert missing.status_code == 404
        assert missing.json() == {"detail": "User not found"}
