DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def to_base(n: int, base: int) -> str:
    if not (2 <= base <= 36):
        raise ValueError("Base must be between 2 and 36.")
    if n == 0:
        return "0"

    sign = "-" if n < 0 else ""
    num = abs(n)
    chars = []

    while num > 0:
        num, remainder = divmod(num, base)
        chars.append(DIGITS[remainder])

    return sign + "".join(reversed(chars))