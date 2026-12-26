from . import client

USERS_URL = "http://127.0.0.1:8001/users"
PRODUCTS_URL = "http://127.0.0.1:8003/products"

def users_count() -> dict:
    return {"count": len(client.get_list(USERS_URL))}
