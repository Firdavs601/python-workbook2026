def remove_blank_lines(input_path: str, output_path: str) -> int:
    removed_count = 0
    with open(input_path, "r") as infile:
        lines = infile.readlines()
    with open(output_path, "w") as outfile:
        for line in lines:
            if line.strip() == "":
                removed_count += 1
            else:
                outfile.write(line)
    return removed_count
if __name__ == "__main__":
    with open("input.txt", "w") as f:
        f.write("Line 1\n")
        f.write("\n")
        f.write("Line 2\n")
        f.write("   \n")
        f.write("Line 3\n")

    removed = remove_blank_lines("input.txt", "output.txt")
    print(f"Removed {removed} blank lines")

    with open("output.txt", "r") as f:
        print(f.read())
