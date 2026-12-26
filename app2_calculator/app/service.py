from backend_toolkit import add, subtract

def calculate(operation: str, x: float, y: float) -> float:
    operations = {"add": add, "subtract": subtract}
    return operations[operation](x, y)
