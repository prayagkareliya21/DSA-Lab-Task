# linear search --> Introduction, types, difference, concept, code

def linear_search(arr, target):

    for i in range(len(arr)):

        if arr[i] == target:
            return i

    return -1


# Example
numbers = [10, 20, 30, 40, 50]

target = 40

result = linear_search(numbers, target)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")

    
# binary search --> Introduction, types, difference, concept, code


def binary_search(arr, target):

    low = 0
    high = len(arr) - 1

    while low <= high:

        mid = (low + high) // 2

        if arr[mid] == target:
            return mid

        elif arr[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1


# Example
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90]

target = 70

result = binary_search(numbers, target)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")
