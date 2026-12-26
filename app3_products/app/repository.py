_PRODUCTS: list[dict] = []

def add(product: dict) -> dict:
    _PRODUCTS.append(product)
    return product

def list_all() -> list[dict]:
    return list(_PRODUCTS)

def clear() -> None:
    _PRODUCTS.clear()
