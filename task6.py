##CALCULATING VARIANCE AND STANDARD DEVIATION

import math
import statistics

data = [10,12,13,23,12,16,23,21,16,18]
n = len(data)

mean = sum(data) / n 

squared_deviations = [(x - mean) ** 2 for x in data]
variance = sum(squared_deviations) / (n - 1)

std_dev = math.sqrt(variance)

print(f"Dataset: {data}")
print(f"Mean: {mean}")
print(f"Variance: {variance:.4f}")
print(f"Standard Deviation: {std_dev:.4f}")


stat_variance = statistics.variance(data)
stat_std_dev = statistics.stdev(data)
print(f"Variance: {stat_variance:.4f}")
print(f"Standard Deviation: {stat_std_dev:.4f}")


