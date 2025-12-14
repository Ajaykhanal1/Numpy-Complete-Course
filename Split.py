# Split -- Helps to divide the array

import numpy as np
arr = np.array([1,2,3,4])
print(np.split(arr,2))

# hsplit
print(np.hsplit(arr,2))
print("\n")

# vsplit

arr = np.array([
    [1, 2],
    [3, 4],
    [5, 6],
    [7, 8]
])

result = np.vsplit(arr, 2)
print(result)
