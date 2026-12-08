def letter_frequency(file_path: str) -> dict[str, int]:
    with open(file_path, "r") as file:
        text = file.read().lower()
    counts = {}
    for char in text:
        if char.isalpha():
            if char in counts:
                counts[char] += 1
            else:
                counts[char] = 1
    return counts
if __name__ == "__main__":
    with open("sample.txt", "w") as f:
        f.write("Hello World!\n")
        f.write("Python is great.\n")

    freq = letter_frequency("sample.txt")
    for letter, count in sorted(freq.items()):
        print(f"{letter}: {count}")
