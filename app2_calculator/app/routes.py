from fastapi import APIRouter
from .schemas import CalculationRequest
from .service import calculate

router = APIRouter()

@router.post("/calculate")
def calculate_route(payload: CalculationRequest):
    return {"operation": payload.operation, "result": calculate(payload.operation, payload.x, payload.y)}
