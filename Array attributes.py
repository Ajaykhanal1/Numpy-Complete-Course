# Attributes

#   Indexing
import numpy as np
arr = np.array([1, 2, 3, 4, 5, 6, 7])
print(f'Indexing starts from 0: {arr[0]}')  
print(f'Indexing at index 4: {arr[4]}') 
print(f'Indexing at index -1 (last element): {arr[-1]}')
print(f'Indexing at index -3 (third last element): {arr[-3]}')


#   Slicing
arr = np.array([1, 2, 3, 4, 5, 6, 7])
print(f'Slicing starting from index 1 to 5: {arr[1:5]}')
print(f'Slicing from start 0 to index 4: {arr[:4]}')
print(f'Slicing from index 3 to end: {arr[3:]}')    
print(f'Slicing with negative indices -5 to -2: {arr[-5:-2]}')

# it print Element start to end-1

# slicing with step
print(f'Slicing with step 2 from index 1 to 5: {arr[1:5:2]}')
print(f'Slicing with step 3 from start to end: {arr[::3]}')         
print(f'Slicing with default step from index 0 to end: {arr[0::1]}')    

#   Array Attributes
arr = np.array([[1, 2, 3], [9.0, 5, 6]])
print(arr)
print(f'Number of dimensions: {arr.ndim}')          # Number of dimensions  
print(f'Shape of the array: {arr.shape}')           # Rows and Columns 
print(f'Total number of elements: {arr.size}')       # Total number of elements
print(f'Data type of elements: {arr.dtype}')         # Data type of elements

#   Changing Data Type
arr = np.array([1, 2, 3, 4], dtype='S') # Changing data type to string
print(arr)
print(f'Data type after change: {arr.dtype}')


arr = np.array([1, 2, 3, 4], dtype='i') # Changing data type to int32
print(arr)  
print(f'Data type after change: {arr.dtype}')


#                       Item Size


arr = np.array([1, 2, 3, 4])    
print(f'Item size in bytes: {arr.itemsize}')  # Size of each element in bytes


arr = np.array([1.0, 2.0, 3.0, 4.0])    
print(f'Item size in bytes for float array: {arr.itemsize}')  
# Size of each element in bytes

#                      Total Size
arr = np.array([1, 2, 3, 4])    
print(f'Total size in bytes: {arr.nbytes}')    # Total size in bytes



# Changing Data Type Using astype()
arr = np.array([1.5, 2.5, 3.5, 4.5])
new_arr = arr.astype('I')  # Convert to integer 
print(new_arr)

# To change in string
arr = np.array([1, 2, 3, 4])    
new_arr = arr.astype('S')  # Convert to string
print(new_arr)

# To change in float
arr = np.array([1, 2, 3, 4])    
new_arr = arr.astype('f')  # Convert to float
print(new_arr)



