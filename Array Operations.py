
# There are different ways to perform operations on NumPy arrays. 
# Here are some common array operations:

import numpy as np  

# Creating two sample arrays
arr1 = np.array([1, 2, 3, 4])   
arr2 = np.array([5, 6, 7, 8])               

# 1. Element-wise Addition
addition = arr1 + arr2  
print(f'Element-wise Addition: {addition}')

# 2. Element-wise Subtraction
subtraction = arr1 - arr2       
print(f'Element-wise Subtraction: {subtraction}')

# 3. Element-wise Multiplication
multiplication = arr1 * arr2
print(f'Element-wise Multiplication: {multiplication}')

# 4. Element-wise Division
division = arr1 / arr2  
print(f'Element-wise Division: {division}')

# 5. Element-wise Square Root
square_root = np.sqrt(arr1) 
print(f'Element-wise Square Root of arr1: {square_root}')   

# 6. Element-wise Power
power = np.power(arr1, 2)   
print(f'Element-wise Power of arr1 to 2: {power}')


#Comparison Operations

greater_than = arr1 > arr2  
print(f'Element-wise Greater Than Comparison (arr1 > arr2): {greater_than}')  

 
less_than = arr1 < arr2  
print(f'Element-wise Less Than Comparison (arr1 < arr2): {less_than}')  



# Logical Operations

logical_and = np.logical_and(arr1 > 2, arr2 < 8)  
print(f'Element-wise Logical AND (arr1 > 2 AND arr2 < 8): {logical_and}')   
