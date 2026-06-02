##Write a data profiling script: for any CSV, output column types, null counts, unique counts, distributions, correlations
import pandas as pd
import numpy as np

def profile_csv(file_path):
    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        print(f"[Error] File '{file_path}' not found")   
        return None, None, None
    except pd.errors.EmptyDataError:
        print(f"[Error] File '{file_path}' is empty")
        return None, None, None
    except pd.errors.ParserError:
        print(f"[Error] File '{file_path}' is not a valid CSV")
        return None, None, None

    print(f"Profiling: {file_path}  ({df.shape[0]} rows * {df.shape[1]} columns)")

    profile = pd.DataFrame({
        'Data Type':    df.dtypes,
        'Null Count':   df.isnull().sum(),
        'Null %':      (df.isnull().sum() / len(df) * 100).round(2),
        'Unique Count': df.nunique(),
        'Unique %':    (df.nunique() / len(df) * 100).round(2)
    })

    distributions = df.describe(include='all').T
    correlations = df.corr(numeric_only=True).round(3)
    samples = pd.Series({
        col: df[col].dropna().unique()[:3].tolist()
        for col in df.columns
    }, name='Sample Values')

    profile = profile.join(samples)
    return profile, distributions, correlations

def print_profile(file_path):
    profile, distributions, correlations = profile_csv(file_path)

    if profile is None:
        return
    print("  COLUMN OVERVIEW")                                  
    print(profile.to_string())
    print("  DISTRIBUTIONS")
    print(distributions.to_string())
    print("  CORRELATIONS")
    print(correlations.to_string())

if __name__ == "__main__":
    sample = pd.DataFrame({
        'name':       ['Alice', 'Bob', 'Carol', 'Dave', 'Eve',  None],
        'age':        [25, 30, 22, 45, 28, 33],
        'salary':     [50000.0, 60000.0, 45000.0, 80000.0, 52000.0, 61000.0],
        'department': ['Eng', 'Sales', 'Eng', 'HR', 'Sales', 'Eng'],
        'score':      [88, 92, 79, 95, None, 85]
    })
    sample.to_csv('sample_data.csv', index=False)
    print_profile('sample_data.csv') 

