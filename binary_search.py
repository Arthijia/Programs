# Binary search: find a number in a sorted list by halving the range

def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

nums = [2, 5, 8, 12, 16, 23, 38, 56]
print(binary_search(nums, 23))  # expect 5
print(binary_search(nums, 10))  # expect -1