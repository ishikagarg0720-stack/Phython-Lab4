import numpy as np

# Read the number of elements
n = int(input().strip())

# Read the space-separated integers and create a NumPy array
elements = list(map(int, input().split()))
arr = np.array(elements)

# Calculate maximum, minimum, and mean
max_val = np.max(arr)
min_val = np.min(arr)
mean_val = np.mean(arr)

# Display maximum, minimum, and mean (with two decimal places)
print(f"Maximum: {max_val}")
print(f"Minimum: {min_val}")
print(f"Mean: {mean_val:.2f}")

# Display elements at odd indices (1, 3, 5, ...) using slicing
odd_index_elements = arr[1::2]
print("Elements at indices 1, 3, 5, ...:", odd_index_elements)

# Add 5 to every element using a vectorized operation
added_arr = arr + 5
print("Array after adding 5:", added_arr)
