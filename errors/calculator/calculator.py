def calculator(expression: str) -> float | str:
    parts = expression.split(" ")
    if len(parts) != 3:
        return "Error: bad expression"

    left_str, op, right_str = parts

    try:
        left = float(left_str)
        right = float(right_str)
    except (ValueError, TypeError):
        return "Error: not a number"

    if op not in ("+", "-", "*", "/"):
        return "Error: unknown operator"

    if op == "+":
        return left + right
    if op == "-":
        return left - right
    if op == "*":
        return left * right

    try:
        return left / right
    except ZeroDivisionError:
        return "Error: division by zero"


if __name__ == "__main__":
    print(calculator("3 + 4"))  # 7.0
    print(calculator("7 / 2"))  # 3.5
    print(calculator("2.5 * 4"))  # 10.0
    print(calculator("3 +"))  # Error: bad expression
    print(calculator("three + 4"))  # Error: not a number
    print(calculator("3 % 4"))  # Error: unknown operator
    print(calculator("1 / 0"))  # Error: division by zero