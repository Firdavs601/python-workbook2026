def sum_to_n(n: int) -> int:
    return n * (n + 1) // 2

if __name__ == "__main__":
    print(sum_to_n(1))   # 1
    print(sum_to_n(5))   # 15
    print(sum_to_n(10))  # 55
    print(sum_to_n(100)) # 5050
