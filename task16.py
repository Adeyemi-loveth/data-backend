##Task: Write 10 SQL queries on your students table: WHERE, ORDER BY, LIMIT, LIKE, BETWEEN, IN, COUNT, AVG
import sqlite3
conn = sqlite3.connect('school.db')
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE students (
    id INT PRIMARY KEY NOT NULL,
    firstname VARCHAR NOT NULL,
    lastname VARCHAR NOT NULL,
    age INT NOT NULL,
    enrollmentdate DATE,
    gpa DECIMAL,
    grade INT,
    major VARCHAR
)
""")
cursor.execute("SELECT * FROM students WHERE grade = 10")
cursor.execute("SELECT * FROM students ORDER BY age ASC")
cursor.execute("""
    SELECT firstname, lastname, gpa FROM students
    ORDER BY gpa DESC
    LIMIT 5
""")
cursor.execute("SELECT * FROM students WHERE firstname LIKE 'J%'")
cursor.execute("SELECT * FROM students WHERE age BETWEEN 18 AND 22")
cursor.execute("SELECT * FROM students WHERE grade IN (9, 11, 12)")
cursor.execute("SELECT COUNT(*) AS total_students FROM students")
cursor.execute("SELECT AVG(gpa) AS average_gpa FROM students")
cursor.execute("""
    SELECT * FROM students
    WHERE grade = 12 AND gpa > 3.5
    ORDER BY firstname
""")
cursor.execute("""
    SELECT grade, COUNT(*) AS student_count
    FROM students
    GROUP BY grade
""")
conn.commit()
conn.close()


