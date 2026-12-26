from typing import Literal
from pydantic import BaseModel

class CalculationRequest(BaseModel):
    operation: Literal["add", "subtract"]
    x: float
    y: float
