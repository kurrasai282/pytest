from fastapi import APIRouter
from .schemas import UserCreate
from . import service

router = APIRouter()

@router.post("/users", status_code=201)
def create_user(payload: UserCreate):
    return service.create_user(payload)

@router.get("/users")
def list_users():
    return service.list_users()
