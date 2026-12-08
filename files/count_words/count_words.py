def count_words(file_path: str) -> int:
    with open(file_path, "r") as file:
        text = file.read()
    words = text.split()
    return len(words)


if __name__ == "__main__":
    # Create a test file
    with open("text.txt", "w") as f:
        f.write("Hello world\n")
        f.write("This is a test file\n")

    # Test your function
    print(count_words("text.txt"))  # 7

