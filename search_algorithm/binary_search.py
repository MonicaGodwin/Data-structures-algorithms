numbers = [1, 2, 3, 4, 5, 6]
def binary_search(numbers, target):
    low = 0
    high = len(numbers)-1
    while low <= high:
        mid = (low + high) // 2
        if numbers[mid] == target:
            return mid
        elif numbers[mid] > target:
            high = mid - 1
        elif numbers[mid] < target:
            low = mid + 1
    return -1

print(binary_search(numbers, 2))