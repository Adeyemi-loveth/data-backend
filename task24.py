##Task: Write a context manager using __enter__/__exit__. Manage a DB connection with it. Then rewrite with @contextmanager
import sqlite3
class DatabaseConnection:
    def __init__(self, db_name):
        self.db_name = db_name
        self.connection = None

    def __enter__(self):
        print(f"Connecting to {self.db_name}....")
        self.connection = sqlite3.connect(self.db_name)
        return self.connection
    
    def __exit__(self, exc_type, exc_value, traceback):
        if self.connection:
            if exc_type is None:
                self.connection.commit()
                print("changes committed")
            else:
                self.connection.rollback()
                print(f"Error occurred: {exc_value}. Rolling back")

            self.connection.close()
            print("Database connection closed")

with DatabaseConnection("test_db.sqlite") as db:
    cursor = db.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER, name TEXT)")
    cursor.execute("INSERT INTO users VALUES (1, 'Alice')")
    print(" Task completed within context")  


import sqlite3
from contextlib import contextmanager

@contextmanager
def  db_connection(db_name):
    print(f"Connecting to {db_name}...")
    conn = sqlite3.connect(db_name)

    try:
        yield conn 
        conn.commit()
        print("Changes committed")
    except Exception as e:
        conn.rollback()
        print(f" Error: {e}. Rolling back")
        raise
    finally:
        conn.close()
        print("Database connection closed.")

with db_connection("test_db.sqlite") as db:
    cursor = db.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER, name TEXT)")
    cursor.execute("INSERT INTO users VALUES (2, 'Bob')")
    db.commit()
    print("Task completed within context")

