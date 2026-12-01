def safe_divide(a: float, b: float) -> float | None:
    try:
        return a / b
    except ZeroDivisionError:
        return None


print(safe_divide(10, 2))
print(safe_divide(1, 4))
print(safe_divide(-9, 3))
print(safe_divide(7, 0))
print(safe_divide(0, 5))
print(safe_divide(0, 5))