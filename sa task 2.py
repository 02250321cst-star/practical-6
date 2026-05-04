import math

def block_search(arr, key):
    n = len(arr)
    block_size = int(math.sqrt(n))

    start = 0
    while start < n and arr[min(n-1, start + block_size - 1)] < key:
        start += block_size

    for i in range(start, min(start + block_size, n)):
        if arr[i] == key:
            return True
    return False


arr = [5, 10, 15, 20, 25, 30]
print("List:", arr)

key = int(input("Enter element: "))

if block_search(arr, key):
    print("Element found")
else:
    print("Element not found")