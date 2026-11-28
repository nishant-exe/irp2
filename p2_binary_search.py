"""Problem 2: Binary search (no built-in search).

Input:  line 1 = n, line 2 = n sorted integers, line 3 = target
Output: 0-based index of target, or -1 if not present
"""


def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def main():
    n = int(input())
    arr = list(map(int, input().split()))[:n]
    target = int(input())
    print(binary_search(arr, target))


if __name__ == "__main__":
    main()
