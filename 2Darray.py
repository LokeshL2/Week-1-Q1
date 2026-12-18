import numpy as np

a = np.array([[1, 2, 3], [4, 5, 6]])

print("2D Array:\n", a)
print("First row:", a[0])
print("Element:", a[1, 2])
print("First column:", a[:, 0])
print("Transpose:\n", a.T)
print("Array shape:", a.shape)
