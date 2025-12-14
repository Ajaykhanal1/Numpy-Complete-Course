#   Creating Arrays
import numpy as np
arr =np.array([1,2,3,4,5])
print(arr)

print(f'Types of array: {type(arr)}')


#Used tuples 
arr = np.array((1,2,3,4))
print(arr)

#Dimensions Arrays

#   0-Dimensions
arr=np.array(11)
print(f'This is 0 Dimensions Arrays.{arr}')

#   1-Dimensions
arr = np.array([11,22,33])
print(f'This is one Dimentionals arrays {arr}')

#   2-Dimensions
arr = np.array([[1,2],[3,4]])
print(f'This is three Dimentionals Arrays{arr}')

#   3-Dimentions

arr = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])

print(arr)