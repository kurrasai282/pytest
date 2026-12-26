from fastapi import APIRouter
from .schemas import ProductCreate
from . import service

router = APIRouter()

@router.post("/products", status_code=201)
def create_product(payload: ProductCreate):
    return service.create_product(payload)

@router.get("/products")
def list_products():
    return service.list_products()
