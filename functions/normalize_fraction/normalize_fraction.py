import math


def normalize_fraction(numerator: int, denominator: int) -> tuple[int, int]:
    if denominator == 0:
        raise ValueError("Denominator cannot be zero.")

    if numerator == 0:
        return (0, 1)

    divisor = math.gcd(numerator, denominator)
    simplified_num = numerator // divisor
    simplified_den = denominator // divisor

    if simplified_den < 0:
        simplified_num = -simplified_num
        simplified_den = -simplified_den

    return (simplified_num, simplified_den)