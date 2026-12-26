from fastapi.testclient import TestClient
from app.main import app
from app import client

def test_users_count(monkeypatch):
    monkeypatch.setattr(client, "get_list", lambda url: [{"id": 1}, {"id": 2}])
    with TestClient(app) as api:
        assert api.get("/users-count").json() == {"count": 2}
