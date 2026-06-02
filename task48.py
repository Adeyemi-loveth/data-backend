##Learn error handling: try/except/else/finally, custom exceptions, exception hierarchy. Write a robust data loader
import os
import pandas as pd

#Custom exceptions
class DataLoaderError(Exception):
    pass
class FileFormatError(DataLoaderError):
    def __init__(self, filename, expected_format):
        self.filename        = filename
        self.expected_format = expected_format
        super().__init__(
            f"File '{filename}' is not a valid {expected_format} file"
        )

class EmptyFileError(DataLoaderError):
    def __init__(self, filename):
        self.filename = filename
        super().__init__(f"File '{filename}' is empty/ no data found")

class MissingColumnError(DataLoaderError):
    def __init__(self, filename, missing_cols):
        self.filename     = filename
        self.missing_cols = missing_cols
        super().__init__(
            f"File '{filename}' is missing required columns: {missing_cols}"
        )

class DataRangeError(DataLoaderError):
    def __init__(self, column, min_val, max_val, out_of_range_count):
        super().__init__(
            f"Column '{column}' has {out_of_range_count} values "
            f"outside allowed range [{min_val}, {max_val}]"
        )

#Data loader
def load_data(filepath, required_columns=None, schema=None):
    df = None

    try:
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"File not found: '{filepath}'")
        if not filepath.endswith('.csv'):
            raise FileFormatError(filepath, 'CSV')
        df = pd.read_csv(filepath)
        if df.empty:
            raise EmptyFileError(filepath)

        if required_columns:
            missing = set(required_columns) - set(df.columns)
            if missing:
                raise MissingColumnError(filepath, missing)

        if schema:
            for column, rules in schema.items():
                if column not in df.columns:
                    continue
                col_data = df[column].dropna()
                if 'min' in rules:
                    below = col_data[col_data < rules['min']]
                    if not below.empty:
                        raise DataRangeError(
                            column, rules['min'],
                            rules.get('max', '∞'), len(below)
                        )
                if 'max' in rules:
                    above = col_data[col_data > rules['max']]
                    if not above.empty:
                        raise DataRangeError(
                            column, rules.get('min', '-∞'),
                            rules['max'], len(above)
                        )

    except FileNotFoundError as e:
        print(f"[FileNotFoundError] {e}")
        return None

    except FileFormatError as e:
        print(f"[FileFormatError] {e}")
        return None

    except EmptyFileError as e:
        print(f"[EmptyFileError] {e}")
        return None

    except MissingColumnError as e:
        print(f"[MissingColumnError] {e}")
        print(f"  Missing: {e.missing_cols}")
        return None

    except DataRangeError as e:
        print(f"[DataRangeError] {e}")
        return None

    except pd.errors.ParserError as e:
        print(f"[ParserError] File is corrupted or not valid CSV: {e}")
        return None

    except Exception as e:
        print(f"[UnexpectedError] {type(e).__name__}: {e}")
        return None

    else:
        print(f"Successfully loaded {len(df)} rows and {len(df.columns)} columns")
        return df

    finally:
        print(f"load_data() finished for: {filepath}")

def create_test_files():
    pd.DataFrame({                                     
        'name':   ['Alice', 'Bob', 'Carol'],
        'age':    [25, 30, 22],
        'salary': [50000.0, 60000.0, 45000.0]
    }).to_csv('valid.csv', index=False)

    pd.DataFrame().to_csv('empty.csv', index=False)  

    pd.DataFrame({                                  
        'name':   ['Alice', 'Bob', 'Carol'],
        'age':    [25, 200, -5],
        'salary': [50000.0, 60000.0, 45000.0]
    }).to_csv('bad_ranges.csv', index=False)

if __name__ == "__main__":
    create_test_files()

    schema   = {'age': {'min': 0, 'max': 120}, 'salary': {'min': 0}}
    required = ['name', 'age', 'salary']

    print("1: Valid file ")
    df = load_data('valid.csv', required_columns=required, schema=schema)
    if df is not None:
        print(df)

    print(" 2: File not found")
    load_data('missing.csv')

    print(" 3: Wrong format")
    load_data('data.txt')

    print(" 4: Empty file")
    load_data('empty.csv')

    print("5: Missing columns")
    load_data('valid.csv', required_columns=['name', 'age', 'salary', 'email'])

    print(" 6: Out of range values")
    load_data('bad_ranges.csv', required_columns=required, schema=schema)
