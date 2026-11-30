def invert(d):
    d = {v: k for k, v in d.items()}
    return d
def keys_for(d, value):
    return sorted(k for k, v in d.items() if v == value)
