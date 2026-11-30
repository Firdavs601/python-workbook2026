ONES = {
    0: 'ZERO', 1: 'ONE', 2: 'TWO', 3: 'THREE', 4: 'FOUR',
    5: 'FIVE', 6: 'SIX', 7: 'SEVEN', 8: 'EIGHT', 9: 'NINE'
}

TEENS = {
    10: 'TEN', 11: 'ELEVEN', 12: 'TWELVE', 13: 'THIRTEEN', 14: 'FOURTEEN',
    15: 'FIFTEEN', 16: 'SIXTEEN', 17: 'SEVENTEEN', 18: 'EIGHTEEN', 19: 'NINETEEN'
}

TENS = {
    20: 'TWENTY', 30: 'THIRTY', 40: 'FORTY', 50: 'FIFTY',
    60: 'SIXTY', 70: 'SEVENTY', 80: 'EIGHTY', 90: 'NINETY'
}


def read_aloud(number: str) -> str:
    number = int(number)
    parts = '' 
    if number == 0:
        return ONES[0]   
    if number >= 100:
        n = number // 100
        print(n)
        parts += ONES[n] + " HUNDRED " 
        number %= 100
    if 19 >= number >= 10:
        n = number % 100
        parts += TEENS[number] + ' '
        number %= 10
    elif number >= 20:
        n = number //  10 * 10
        parts += TENS[n] + ' '
        number %= 10
    if number > 0:
        n = number % 10
        parts += ONES[n]
    return parts
        
    

print(read_aloud('42'))