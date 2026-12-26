from fastapi import APIRouter
from .schemas import CheckRequest
from . import service

router = APIRouter()

@router.post("/check", status_code=201)
def create_check(payload: CheckRequest):
    return service.record_check(payload)

@router.get("/checks")
def checks():
    return service.list_checks()
