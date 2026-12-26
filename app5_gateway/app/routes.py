import requests
from fastapi import APIRouter, HTTPException
from . import service

router = APIRouter()

@router.get("/users-count")
def users_count():
    try:
        return service.users_count()
    except requests.RequestException as exc:
        raise HTTPException(status_code=502, detail="Users service unavailable") from exc
