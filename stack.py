import numpy as np

a = np.array([1, 2])
b = np.array([3, 4])

result = np.stack((a, b))
print(result)


"""2. np.vstack() (vertical stack)"""
a = np.array([1, 2])
b = np.array([3, 4])

result = np.vstack((a, b))
print(result)


"""3. np.hstack() (horizontal stack)
"""

a = np.array([1, 2])
b = np.array([3, 4])

result = np.hstack((a, b))
print(result)

