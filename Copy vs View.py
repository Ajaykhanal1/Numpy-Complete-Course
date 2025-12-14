#                           Copy vs View in NumPy

import numpy as np  
# Creating an original array
original_array = np.array([1, 2, 3, 4, 5])
print(f'Original Array: {original_array}')


# Creating a copy of the original array
copy_array = original_array.copy()
print(f'Copy of Original Array: {copy_array}')

# Modifying the copy
copy_array[0] = 99
print(f'Modified Copy Array: {copy_array}')
print(f'Original Array after modifying Copy: {original_array}')

# Creating a view of the original array
view_array = original_array.view()  
print(f'View of Original Array: {view_array}')

# Modifying the view
view_array[1] = 88
print(f'Modified View Array: {view_array}')
print(f'Original Array after modifying View: {original_array}')

# Summary
print("\nSummary:")
print("A copy creates a new array and changes to it do not affect the original array.")
print("A view creates a new array that shares data with the original array; changes to it affect the original array.")  
