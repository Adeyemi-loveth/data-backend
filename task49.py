## Linear algebra basics for data science: vectors, dot product, matrix multiplication. Implement with numpy
import numpy as np
v = np.array([1, 2, 3])
w = np.array([4, 5, 6])
print(v+w)
print(v*2)

dot_product = np.dot(v, w)
dot_product_alt = v @ w
print(dot_product) 

A = np.array([[1, 2, 3], [4, 5, 6]])
B = np.array([[7, 8], [9, 10], [11, 12]])
C = np.matmul(A, B)
C = A @ B
print(C)
