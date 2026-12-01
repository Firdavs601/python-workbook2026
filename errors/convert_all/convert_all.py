def convert_all(items: list[str]) -> tuple[list[int], list[str]]:
    numbers: list[int] = []
    bad: list[str] = []

    for item in items:
        try:
            item_int = int(item)
            numbers.append(item_int)
        except ValueError:
            bad.append(item)

    return numbers, bad