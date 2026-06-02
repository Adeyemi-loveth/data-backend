##Task: Build an ETL pipeline: read JSON API response → transform with pandas → load into PostgreSQL table
import os
import pandas as pd
import requests
from io import StringIO
from sqlalchemy import create_engine
def extract():
    url = "https://people.sc.fsu.edu/~jburkardt/data/csv/grades.csv"
    response = requests.get(url)
    response.raise_for_status()
    if not response.text.strip():
        raise ValueError("Response is empty — aborting ETL")
    df = pd.read_csv(StringIO(response.text))
    return df

def transform(df):
    df.columns = df.columns.str.replace(' ', '', regex=False)
    required_columns = {"Test1", "Test2", "Test3", "Test4"}
    missing = required_columns - set(df.columns)
    if missing:
        raise ValueError(f"Missing expected columns: {missing}")
    df['total_score'] = df['Test1'] + df['Test2'] + df['Test3'] + df['Test4']
    df['avg_score'] = (df['total_score'] / 4).round(2)
    return df

def load(df):
    db_url = (
        f"postgresql://{os.environ['DB_USER']}:{os.environ['DB_PASS']}"
        f"@localhost:5432/school")
    engine = create_engine(db_url)
    df.to_sql('student_grades', engine, if_exists='replace', index=False)
    print(f"Data loaded successfully — {len(df)} rows written to student_grades")

if __name__ == "__main__":
    try:
        raw_df = extract()
        cleaned_df = transform(raw_df)
        load(cleaned_df)
    except Exception as e:
        print(f"ETL pipeline failed: {e}")