#Learn A/B testing concepts: sample size, p-value, confidence interval. Write a simulation of an A/B test
import numpy as np
from scipy import stats
from statsmodels.stats.proportion import proportions_ztest
np.random.seed(42)
n_a = 1000
n_b = 1000
p_a = 0.10
p_b = 0.12

conversions_a = np.random.binomial(1, p_a, n_a)
conversions_b = np.random.binomial(1, p_b, n_b)

rate_a = conversions_a.mean()
rate_b = conversions_b.mean()

# Two-proportion z-test
count = np.array([conversions_a.sum(), conversions_b.sum()])
nobs = np.array([n_a, n_b])
stat, p_value = proportions_ztest(count, nobs)

# Confidence interval for difference
diff = rate_b - rate_a
se = np.sqrt(rate_a*(1-rate_a)/n_a + rate_b*(1-rate_b)/n_b)
ci_low, ci_high = diff - 1.96*se, diff + 1.96*se

# Output results
print(f"Rate A: {rate_a:.3f}, Rate B: {rate_b:.3f}")
print(f"Difference: {diff:.3%}")
print(f"P-value: {p_value:.4f}")
print(f"95% CI: [{ci_low:.3%}, {ci_high:.3%}]")

#How it works: Simulates two groups with different conversion probabilities, 
# Performs a two-proportion z-test to get the p-value,Calculates a 95% confidence interval for the difference 