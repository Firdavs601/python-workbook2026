ROMAN = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}


def roman_to_int(roman: str) -> int:
    result = 0
    prev = 0
    for i in roman[::-1]:
       item = ROMAN[i]
       if item >= prev:
           result += item
       else:
           result -= item
       prev = item
    return result
