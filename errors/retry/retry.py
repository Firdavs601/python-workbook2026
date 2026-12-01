def retry(func, attempts: int):
    if attempts < 1:
        raise ValueError("attempts must be at least 1")

    for i in range(attempts):
        try:
            return func()
        except Exception:
            if i == attempts - 1:
                raise