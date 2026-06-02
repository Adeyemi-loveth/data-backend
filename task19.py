##Task: Write an ETL script: Extract from CSV → Transform (clean, add columns) → Load into PostgreSQL
import pandas as pd
from sqlalchemy import create_engine
import os

csv_file_path = 'customers.csv'
db_user = 'postgres'
db_password = 'password'
db_host = 'localhost'
db_port = '5432'
db_name = 'my_db'
table_name = 'data_table'

if not os.path.exists(csv_file_path):
    print(f"Error: {csv_file_path} not found. creating a sample one")
    sample_data = {
        'first_name': ['john', 'peter', 'jane'],
        'last_name': ['Doe', 'jude', 'smith'],
        'age': [30, 25, 45],
        'department': ['Engineering', 'Sales', 'Engineering' ]
    }
    sample_df = pd.DataFrame(sample_data)
    sample_df.to_csv(csv_file_path, index= False)
    print("Sample 'source_data.csv' created")

def extract(file_path):
    try:
        df = pd.read_csv(file_path)
        return df
    except Exception as e:
        print(f"Error during extraction: {e}")
        return None
    
def transform(df):
    if df is None:
        return None
    df = df.dropna(subset=['age'])
    df['full_name'] = df['first_name'] + ' ' + df['last_name']
    df['department'] = df['department'].str.upper()
    print(f"Data transformed successfully. Remaining rows: {len(df)}")
    return df

def load(df, table_name, db_user, db_password, db_host, db_port, db_name):
    if df is None:
        return
    try:
        engine_string = f"postgresql+psycopg2://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
        engine = create_engine(engine_string)
        df.to_sql(table_name, engine, if_exists= 'replace', index= False)
        print(f"Data loaded into PostgreSQL table '{table_name}' successfully")
    except Exception as e:
        print(f"Error during loading: {e}")

if __name__ == "__main__":
    print("Starting ETL process......")

    raw_data_df = extract(csv_file_path)
    if raw_data_df is not None:
        transformed_data_df = transform(raw_data_df)
        if transformed_data_df is not None:
            load(transformed_data_df, table_name, db_user, db_password, db_host, db_port, db_name)
    print("ETL process finished")

   



