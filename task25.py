##Task: Learn correlation: write a function to compute Pearson correlation from scratch. Verify with numpy.corrcoef
import math
import numpy as np

def pearson_correlation(x, y):
    n = len(x)
    if n != len(y):
        raise ValueError("Arrays must have the same length")
    
    mean_x = sum(x) / n
    mean_y = sum(y) / n

    numerator = 0
    sum_sq_diff_x = 0
    sum_sq_diff_y = 0

    for i in range(n):
        diff_x = x[i] - mean_x
        diff_y = y[i] - mean_y
        numerator += diff_x * diff_y
        sum_sq_diff_x += diff_x ** 2
        sum_sq_diff_y += diff_y ** 2

    denominator = math.sqrt(sum_sq_diff_x * sum_sq_diff_y)
    if denominator == 0:
        return 0
    return numerator / denominator

data_x = [10,20,30,40,50]
data_y = [12,24,33,39,55]

custom_r = pearson_correlation(data_x, data_y)
print(f"Custom Implementation: {custom_r}")

numpy_matrix = np.corrcoef(data_x, data_y)
numpy_r = numpy_matrix[0, 1]
print(f"NumPy corrcoef:        {numpy_r}")
print(f"Match: {round(custom_r, 10) == round(numpy_r, 10)}")
