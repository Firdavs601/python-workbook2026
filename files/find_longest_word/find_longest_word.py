def find_longest_word(file_path: str) -> str:
    with open(file_path, "r") as file:
        text = file.read()
    words = text.split()
    longest_word = words[0]
    for word in words:
        if len(word) > len(longest_word):
            longest_word = word
    return longest_word


if __name__ == "__main__":
    with open("text.txt", "w") as f:
        f.write("The quick brown fox jumps over the lazy dog\n")
        f.write("Python programming is wonderful\n")

    print(find_longest_word("text.txt"))
