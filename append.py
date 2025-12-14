#               Append
# It helps to insert element at the end of array 

import numpy as np

arr = np.array([1,2,3])
new_arr = np.append(arr,4)
print(new_arr)


# Appends Multiples Values
arr = np.array([1,2,3])
new_arr = np.append(arr,[4,5,6])
print(new_arr)

# Appends In 2D Array
arr = np.array([[1,2],[2,3]])
new_arr = np.append(arr,[5,6])
print(new_arr)

# Appends ROWs in 2D
arr = np.array([[1,2],[2,3]])
new_arr = np.array([5,6])
print(np.append(arr,[new_arr],axis=0))


