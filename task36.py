##Write a data validation pipeline: read CSV → check types, ranges, nulls, duplicates → generate report of issues
import pandas as pd
import io
sample_data = pd.DataFrame({
    'age':    [25, 30, -5, 200, 25, None],
    'email':  ['a@b.com', 'c@d.com', 'e@f.com', 'g@h.com', 'a@b.com', 'i@j.com'],
    'salary': [50000.0, 60000.0, -1000.0, 75000.0, 50000.0, 80000.0]
})

sample_data.to_csv('data.csv', index=False)
def validate_csv(file_path, schema, required_columns):
    report = []
    issues_found = False
    
    #Read CSV
    try:
        df = pd.read_csv(file_path)
        report.append(f"Successfully read {len(df)} rows.")
    except Exception as e:
        return f"Error reading CSV: {e}", True

    #Check for Missing Columns
    missing_cols = set(required_columns) - set(df.columns)
    if missing_cols:
        report.append(f"CRITICAL: Missing columns: {missing_cols}")
        return "\n".join(report), True

    #Check for Nulls#
    null_counts = df.isnull().sum()
    if null_counts.sum() > 0:
        issues_found = True
        report.append("Null Values Found")
        report.append(null_counts[null_counts > 0].to_string())

    #Check for Duplicates
    duplicates = df.duplicated().sum()
    if duplicates > 0:
        issues_found = True
        report.append(f"Duplicates Found: {duplicates} rows")

    #Check Types and Ranges
    report.append("Type/Range Issues")
    for column, rules in schema.items():
        if column in df.columns:
            # Type check
            if not pd.api.types.is_dtype_equal(df[column].dtype, rules['type']):
                report.append(f"Column '{column}' expected {rules['type']}, got {df[column].dtype}")
                issues_found = True
            
            # Range check (numeric)
        col_data = df[column].dropna()
        if 'min' in rules:
            below_min = col_data[col_data < rules['min']]
            if not below_min.empty:
                report.append(f"Column '{column}' has {len(below_min)} values below minimum {rules['min']}")
                issues_found = True
        if 'max' in rules:
            above_max = col_data[col_data > rules['max']]
            if not above_max.empty:
                report.append(f"Column '{column}' has {len(above_max)} values above maximum {rules['max']}")
                issues_found = True
        else:
            report.append(f"Column '{column}' missing.")
            issues_found = True

    return "\n".join(report), issues_found

# Define expected schema
data_schema = {
    'age': {'type': 'int64', 'min': 0, 'max': 120},
    'email': {'type': 'object'},
    'salary': {'type': 'float64', 'min': 0}
}
required = ['age', 'email']

# Run pipeline
report, has_issues = validate_csv('data.csv', data_schema, required)
print(report)
