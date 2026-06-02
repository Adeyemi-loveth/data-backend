###Hypothesis testing intro: implement a t-test from scratch. Then verify with scipy.stats.ttest_ind
import numpy as np
from scipy import stats

def manual_ttest(group1, group2):
    m1, m2 = np.mean(group1), np.mean(group2)
    v1, v2 = np.var(group1, ddof=1), np.var(group2, ddof=1)
    n1, n2 = len(group1), len(group2)
    se = np.sqrt(v1/n1 + v2/n2) #standard error
    t_stat = (m1 - m2) / se
    df = n1 + n2 - 2
    p_val = stats.t.sf(np.abs(t_stat), df) * 2
    return t_stat, p_val

group_1 = [12, 15, 14, 10, 18, 20]
group_2 = [10, 12, 11, 9, 13, 11]

t_manual, p_manual = manual_ttest(group_1, group_2)
print(f"Manual T-stat: {t_manual: .4f}, P-value: {p_manual: .4f}")

t_scipy, p_scipy = stats.ttest_ind(group_1, group_2)
print(f"SciPy T-stat: {t_scipy: .4f}, P-value: {p_scipy: .4f}")