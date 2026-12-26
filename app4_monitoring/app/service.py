from backend_toolkit import normalize_name
from .schemas import CheckRequest

_CHECKS: list[dict] = []

def record_check(payload: CheckRequest) -> dict:
    check = {"name": normalize_name(payload.name), "online": payload.online}
    _CHECKS.append(check)
    return check

def list_checks() -> list[dict]:
    return list(_CHECKS)

def clear() -> None:
    _CHECKS.clear()
