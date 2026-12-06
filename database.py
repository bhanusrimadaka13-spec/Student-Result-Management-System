import sqlite3

def connect():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            roll_no TEXT PRIMARY KEY,
            name TEXT,
            maths INTEGER,
            science INTEGER,
            english INTEGER
        )
    """)
    conn.commit()
    return conn

def add_student(roll_no, name, maths, science, english):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students VALUES (?, ?, ?, ?, ?)",
                   (roll_no, name, maths, science, english))
    conn.commit()
    conn.close()
    print("Student Added Successfully!")

def view_all():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    conn.close()
    return rows

def search_student(roll_no):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE roll_no = ?", (roll_no,))
    row = cursor.fetchone()
    conn.close()
    return row
