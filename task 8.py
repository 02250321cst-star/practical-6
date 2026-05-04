from collections import deque

queue = deque()

# Insert elements
queue.append(10)
queue.append(20)
queue.append(30)
queue.append(40)

print("Queue:", list(queue))

# Linear search
def linear_search(q, key):
    for i in range(len(q)):
        if q[i] == key:
            return i + 1
    return -1


key = int(input("Enter element to search: "))

result = linear_search(queue, key)

if result != -1:
    print("Element found at position", result)
else:
    print("Element not found")
