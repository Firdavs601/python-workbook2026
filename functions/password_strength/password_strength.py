SPECIAL_CHARS = set("!@#$%^&*()_+-=[]{}|;:,.<>?")


def password_strength(pwd: str) -> str:
    has_lower = any(ch.islower() for ch in pwd)
    has_upper = any(ch.isupper() for ch in pwd)
    has_digit = any(ch.isdigit() for ch in pwd)
    has_special = any(ch in SPECIAL_CHARS for ch in pwd)

    type_count = sum([has_lower, has_upper, has_digit, has_special])
    length = len(pwd)

    if length >= 12 and type_count >= 3:
        return "strong"
    if length >= 8 and type_count >= 2:
        return "medium"
    return "weak"