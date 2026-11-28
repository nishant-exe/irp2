"""Problem 3: Sum of digits using recursion only (no loops)."""


def digit_sum(n):
    n = abs(n)
    if n < 10:
        return n
    return n % 10 + digit_sum(n // 10)


def main():
    print(digit_sum(int(input())))


if __name__ == "__main__":
    main()
