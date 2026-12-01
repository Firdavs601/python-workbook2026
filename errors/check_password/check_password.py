def check_password(password: str) -> bool:
    if len(password) < 8:
        raise ValueError("password is too short")
    if " " in password:
        raise ValueError("password must not contain spaces")
    if not any(ch.isdigit() for ch in password):
        raise ValueError("password needs a digit")
    if not any(ch.isupper() for ch in password):
        raise ValueError("password needs an uppercase letter")
    return True

if __name__ == "__main__":
    print(check_password("Secret123"))  # True
    for pw in ["abc", "my pass 12", "Password", "password1"]:
        try:
            check_password(pw)
        except ValueError as e:
            print(pw, "->", e)
