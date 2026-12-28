
def binary_search(numbers, target):
    low = 0
    high = len(numbers)-1
    while low <= high:
        mid = (low + high) / 2
        if numbers[mid] == target:
            return mid
        elif numbers[mid] > target:
            