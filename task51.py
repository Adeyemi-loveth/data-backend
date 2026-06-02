# pandas: handle missing data — dropna, fillna (forward fill, mean, median). Detect and remove outliers using IQR
import pandas as pd
import numpy as np

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank', 'Grace', 'Hank'],
    'Score': [85, 90, np.nan, 88, 92, 10, 95, 250]
}
df = pd.DataFrame(data)

median_val = df['Score'].median() 
df['Score'] = df['Score'].fillna(median_val)

Q1 = df['Score'].quantile(0.25)
Q3 = df['Score'].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

df_clean = df[(df['Score'] >= lower_bound) & (df['Score'] <= upper_bound)]

print(f"Median fill value: {median_val}")
print(f"Accepted range: {lower_bound} to {upper_bound}")
print("Cleaned Data:")
print(df_clean)
