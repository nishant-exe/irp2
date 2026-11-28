"""Problem 1: Reverse the order of words in a line read from standard input."""


def reverse_words(line):
    return " ".join(reversed(line.split()))


def main():
    print(reverse_words(input()))


if __name__ == "__main__":
    main()
