arr = [64, 25, 12, 22, 11]

for i in range(len(arr)):
    min_index = i
    for j in range(i + 1, len(arr)):
        if arr[j] < arr[min_index]:
            min_index = j

    arr[i], arr[min_index] = arr[min_index], arr[i]

print("Sorted Array:", arr)



































# Definition

# Selection Sort is a simple sorting algorithm based on the greedy approach, where the smallest element is selected from the unsorted portion and placed at its correct position.

# Working
# Divide array into sorted and unsorted parts.
# Find minimum element from unsorted part.
# Swap it with first unsorted element.
# Repeat until array is completely sorted.
# Example

# Array:

# 64 25 12 22 11

# Pass 1:

# 11 25 12 22 64

# Pass 2:

# 11 12 25 22 64

# Final:

# 11 12 22 25 64