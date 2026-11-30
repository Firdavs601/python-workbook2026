def most_frequent_char(text: str) -> str:
    if not text:
        raise ValueError("Input string cannot be empty")

    counts = {}
    for char in text:
        counts[char] = counts.get(char, 0) + 1
        
    max_char = ""
    max_count = 0

    for char, count in counts.items():
        if count > max_count:
            max_count = count
            max_char = char

    return max_char


if __name__ == "__main__":
    print(most_frequent_char("hello"))  # 'l'
    print(most_frequent_char("aabbcc"))  # 'a' (or 'b' or 'c' - all tied)
    print(most_frequent_char("a"))  # 'a'
    print(most_frequent_char("AaA"))  # 'A'
    print(most_frequent_char("hello world"))  # 'l'
