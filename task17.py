#Task: Install pandas. Load your CSV. Replicate manual cleaning with pandas: dtypes,
#  describe(), head(), info()

import pandas as pd

df = pd.read_csv('customers.csv')
print(df.dtypes)
print(df.describe())
print(df.head())
print(df.info())
