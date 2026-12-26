from backend_toolkit import normalize_name
from . import repository
from .schemas import UserCreate

def create_user(payload: UserCreate) -> dict:
    user = {"id": len(repository.list_all()) + 1, "name": normalize_name(payload.name), "email": payload.email.strip().lower()}
    return repository.add(user)

def list_users() -> list[dict]:
    return repository.list_all()
