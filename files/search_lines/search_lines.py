def search_lines(file_path: str, term: str) -> list[list[int | str]]:
    results = []

    with open(file_path, "r") as file:
        line_number = 1
        for line in file:
            clean_line = line.rstrip("\r\n")
            if term in clean_line:
                results.append([line_number, clean_line])
            line_number += 1
    return results
if __name__ == "__main__":
    with open("code.txt", "w") as f:
        f.write("def hello():\n")
        f.write("    print('Hello')\n")
        f.write("def goodbye():\n")
        f.write("    print('Goodbye')\n")

    print(search_lines("code.txt", "def"))
