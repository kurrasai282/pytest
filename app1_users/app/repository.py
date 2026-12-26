_USERS: list[dict] = []

def add(user: dict) -> dict:
    _USERS.append(user)
    return user

def list_all() -> list[dict]:
    return list(_USERS)

def clear() -> None:
    _USERS.clear()
