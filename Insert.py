
# Insert elements into an array.
import numpy as np
# creating a sample array
arr = np.array([1,2,3,4,5])
new_arr = np.insert(arr,2,20,axis=None)
print(new_arr)



# Inserting In 2D array
arr = np.array([[1,2],[4,5]])
new_arr = np.insert(arr, 1, [1,1], axis=0)
print(new_arr)

