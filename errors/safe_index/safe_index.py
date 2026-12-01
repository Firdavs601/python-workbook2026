def safe_index(items: list, index: int, default=None):
    try:
        return items[index]
    except IndexError:
        return default
