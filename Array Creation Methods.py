# Array Creation Methods
import numpy as np  

#   From a Python List
arr_from_list = np.array([1, 2, 3, 4, 5])
print(f'Array from list: {arr_from_list}')



#   np.zeros()
arr_zeros = np.zeros((2, 3))    
# Creates a 2x3 array filled with zeros
print(f'Array of zeros:\n{arr_zeros}')



#   np.ones()
arr_ones = np.ones((3, 2))      
# Creates a 3x2 array filled with ones
print(f'Array of ones:\n{arr_ones}')



#   np.full()
arr_full = np.full((2, 2), 5)   
# Creates a 2x2 array filled with the value 5
print(f'Array full of 5s:\n{arr_full}')


#   np.arange()
arr_arange = np.arange(0, 10, 2) 
# Creates an array with values from 0 to 10 with a step of 2
print(f'Array using arange:\n{arr_arange}')



#   np.linspace()
arr_linspace = np.linspace(0, 1, 5) 
# Creates an array with 5 evenly spaced values between 0 and 1
print(f'Array using linspace:\n{arr_linspace}')


#   np.eye()
arr_eye = np.eye(3)              # Creates a 3x3 identity matrix   
print(f'Identity matrix:\n{arr_eye}') 


#   np.random.rand()
arr_random = np.random.rand(2, 3) 
# Creates a 2x3 array with random values between 0 and 1
print(f'Array with random values:\n{arr_random}')   


#   np.empty()
arr_empty = np.empty((2, 2))    
# Creates a 2x2 array without initializing entries (values will be random)
print(f'Empty array (uninitialized values):\n{arr_empty}')


#  np.random.randint()
arr_randint = np.random.randint(0,10,(2, 2)) 
# Creates a 2x2 array with random integers
print(f'Array with random integers:\n{arr_randint}')

