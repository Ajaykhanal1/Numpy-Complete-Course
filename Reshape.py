
# Reshape an array without changing its data.

import numpy as np  
# Creating a 1D array with 12 elements
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
print(f'Original Array: {arr}') 

# Reshaping to 2D array (3 rows, 4 columns)
reshaped_2d = arr.reshape(3, 4) 
print(f'Reshaped to 2D (3x4):\n{reshaped_2d}')

# Reshaping From 1D to 3D array
reshaped_3d = arr.reshape(2, 2, 3) 
# 2 Arrays, each with 2 rows and 3 columns 
print(f'Reshaped to 3D (2x2x3):\n{reshaped_3d}')




# Flattening the 2D array back to 1D
# It helps to convert multi-dimensional arrays 
# back to a single dimension

flattened = reshaped_2d.flatten()
print(f'Flattened back to 1D: {flattened}')

