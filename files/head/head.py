def head(file_path: str, n: int = 10) -> None:
    with open(file_path, "r") as file:
        for i in range(n):
            line = file.readline()
            if not line:
                break
            print(line.rstrip("\r\n"))


if __name__ == "__main__":
    # Test with sample files
    head("files/samples/poem.txt", 3)
