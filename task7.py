#Create a 'students' table. INSERT 10 rows, SELECT all
import psycopg2

conn = psycopg2.connect(
    database= "postgres",
    user="postgres",
    password="your_password",
    host="localhost",
    port="5432"
)
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
               id SERIAL PRIMARY KEY,
               name VARCHAR(100),
               age INTEGER
               )
''')

students_data = [('Student '+str(i), 20+i) for i in range(1, 11)]
cursor.executemany('INSERT INTO students (name, age) VALUES (%s, %s)',students_data )

cursor.execute('SELECT * FROM students')
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.commit()
cursor.close()
conn.close()