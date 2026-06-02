## numpy deep dive: array creation, broadcasting, vectorised operations. 
# Benchmark numpy vs pure Python loops
import numpy as np
import time
#1. Array creation
zeros = np.zeros((2, 3))
lin_space = np.linspace(0, 10, 5)
print(lin_space)

#2. Broadcasting
matrix = np.array([[10, 20, 30],
                  [40, 50, 60]])
row_vec = np.array([1, 2, 3])
broadcast_result = matrix + row_vec
print(broadcast_result)

#3. Benchmark: Numpy vs python
size = 1_000_000
list_a, list_b = list(range(size)), list(range(size))
arr_a, arr_b = np.arange(size), np.arange(size)
print(arr_a, arr_b)

# Pure Python Loop
start_py = time.time()
result_list = [a + b for a, b in zip(list_a, list_b)]
py_time = time.time() - start_py
print(py_time)

# NumPy Vectorized
start_np = time.time()
result_arr = arr_a + arr_b
np_time = time.time() - start_np
print(np_time)