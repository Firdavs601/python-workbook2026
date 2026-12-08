def tail(file_path: str, n: int = 10) -> None:
    with open(file_path, "r") as file:
        lines = file.readlines()
    last_lines = lines[-n:]
    for line in last_lines:
        print(line.strip())


if __name__ == "__main__":
    tail("files/samples/poem.txt", 2)

