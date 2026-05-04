# Linear Search

def linear_search(lst, key):
    for i in range(len(lst)):
        if lst[i] == key:
            return i + 1  # position (1-based index)
    return -1


lst = [10, 20, 30, 40, 50]
print("List:", lst)

key = int(input("Enter element to search: "))

result = linear_search(lst, key)

if result != -1:
    print("Element found at position", result)
else:
    print("Element not found")