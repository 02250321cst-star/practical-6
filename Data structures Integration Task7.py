stack = []

# Push elements
stack.append(64)
stack.append(25)
stack.append(12)
stack.append(22)
stack.append(11)

print("Stack:", stack)

# Convert to list and sort
def selection_sort(arr):
    for i in range(len(arr)):
        min_index = i
        for j in range(i+1, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr


sorted_stack = selection_sort(stack.copy())
print("Sorted Stack:", sorted_stack)