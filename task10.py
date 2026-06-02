##Write a script that reads a CSV, cleans whitespace from all string 
# columns, and writes a clean CSV
import pandas as pd
import sys

def clean_csv_whitespace(input_file, output_file):
    try:
        df = pd.read_csv(input_file)
        for col in df.columns:
            if df[col].dtype == 'object':
                df[col] = df[col].str.strip()
        
        df.to_csv(output_file, index=False)

        print(f"Successfully cleaned '{input_file}' and saved to '{output_file}' . ")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' was not found")
        sys.exit(1)

    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    input_csv = "unclean_data.csv"
    output_csv = "clean_data.csv"

    clean_csv_whitespace(input_csv, output_csv)
        