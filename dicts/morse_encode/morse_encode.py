MORSE_CODE = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
    'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
    'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
    'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--', '4': '....-',
    '5': '.....', '6': '-....', '7': '--...', '8': '---..', '9': '----.',
    ' ': '/'
}


def morse_encode(text: str) -> str:
    result = ""
    for char in text.upper():
        if char in MORSE_CODE:
            if result:
                result += " "
            result += MORSE_CODE[char]
    return result
 
 
 
if __name__ == "__main__":
    print(morse_encode("SOS"))  # "... --- ..."
    print(morse_encode("HI THERE"))  # ".... .. / - .... . .-. ."
    print(morse_encode("123"))  # ".---- ..--- ...--"
    print(morse_encode("Hello"))  # ".... . .-.. .-.. ---"
    print(morse_encode(""))  # ""
    print(morse_encode("A"))  # ".-"
