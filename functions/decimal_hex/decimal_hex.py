def decimal_hex(n: int) -> str:
    if n == 0:
        return "0"

    hex_chars = "0123456789ABCDEF"
    negative = n < 0
    num = abs(n)
    digits = []

    while num > 0:
        remainder = num % 16
        digits.append(hex_chars[remainder])
        num //= 16

    if negative:
        digits.append("-")

    return "".join(reversed(digits))