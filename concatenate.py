#np.concatenate() is used to join (combine) two or more NumPy arrays 
# along an axis.

import numpy as np
arr1 = np.array([1,2,3,4])
arr2 = np.array([6,7,8,9])
print(np.concatenate((arr1,arr2)))

# Conatenate 2d array with axis 0 and 1
arr1 = np.array([[1,2],[3,4]])
arr2 = np.array([[6,7],[8,9]])
print(np.concatenate((arr1,arr2), axis=0)) #vertical

print(np.concatenate((arr1,arr2), axis=1)) #Horizontal

