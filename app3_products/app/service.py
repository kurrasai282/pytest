from backend_toolkit import normalize_name
from . import repository
from .schemas import ProductCreate

def create_product(payload: ProductCreate) -> dict:
    product = {"id": len(repository.list_all()) + 1, "name": normalize_name(payload.name), "price": payload.price}
    return repository.add(product)

def list_products() -> list[dict]:
    return repository.list_all()
