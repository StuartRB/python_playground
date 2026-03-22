from datetime import datetime

def print_date_time() -> None:
    print("it is now", datetime.now())

def greet(name: str) -> None:
    print(f"Hello {name}")

def add(a: float, b: float) -> float:
    return a + b