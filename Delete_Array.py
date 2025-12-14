#       Delete Array

import numpy as np
a = np.array([1,2,3,4,5])
print(np.delete(a,0))


a = np.array([[1,2,3,4,5],[1,2,1,1,1]])
print(np.delete(a,0,axis=0))