##Task: Learn normal distribution. Write a function that checks if data is roughly normal (mean ≈ median, skewness near 0)
import numpy as np
from scipy.stats import skew

def roughly_normal(data, skew_threshold=0.5, mean_median_ratio=0.15):
    data = np.array(data)
    data_mean = np.mean(data)
    data_median = np.median(data)
    data_skew = skew(data)

    skew_ok = abs(data_skew) < skew_threshold

    if data_mean != 0:
        mean_med_diff = abs(data_mean - data_median) / abs(data_mean)
        mean_med_ok = mean_med_diff < mean_median_ratio
    else:
        mean_med_ok = abs(data_mean - data_median) < 0.1 

    return {
        "is_normal": bool(skew_ok and mean_med_ok),
        "skewness": round(float(data_skew)),
        "mean": round(float(data_mean), 4),
        "median": round(float(data_median))
    }

data = np.random.normal(0, 1, 1000)
print(roughly_normal(data))

