#Task: Build a scheduled data pipeline: script that fetches data from an API every hour, appends to CSV, deduplicates
import requests
import pandas as pd
import schedule
import time
import os
from datetime import datetime


API_URL = "https://jsonplaceholder.typicode.com/posts"
CSV_FILE = "data_pipeline.csv"
UNIQUE_COLUMN = "id"  

def fetch_and_process():
    print(f"[{datetime.now()}] Starting pipeline run...")
    
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        new_data = response.json()
        if not new_data:
            print("API returned empty response — skipping run")
            return
        if not isinstance(new_data, list):
            new_data = [new_data]
        df_new = pd.DataFrame(new_data)
        
        if not os.path.isfile(CSV_FILE):
            df_new.to_csv(CSV_FILE, index=False)
            print(f"Created new file: {CSV_FILE}")
        else:
            df_new.to_csv(CSV_FILE, mode='a', header=False, index=False)
            print(f"Appended {len(df_new)} rows.")
        deduplicate_csv()

    except Exception as e:
        print(f"Error occurred: {e}")

def deduplicate_csv():
    df = pd.read_csv(CSV_FILE)
    initial_count = len(df)
    df.drop_duplicates(subset=[UNIQUE_COLUMN], keep='last', inplace=True)
    final_count = len(df)
    df.to_csv(CSV_FILE, index=False)
    print(f"Deduplication complete: Removed {initial_count - final_count} duplicates.")

schedule.every().hour.do(fetch_and_process)

fetch_and_process()

print("Pipeline is running... Press Ctrl+C to stop.")
while True:
    schedule.run_pending()
    time.sleep(60) 
