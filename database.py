import sqlite3

#Connect to db
conn = sqlite3.connect('fees.db')

#Create the cursor
cursor = conn.cursor()

#Create student table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(student_id INTEGER
               PRIMARY KEY AUTOINCREMENT,
               Name TEXT,
               Course TEXT,
               Year TEXT,
               Total_Fee REAL
)
""")

#Create Payment Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS payments(
               Payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
               Student_id INTEGER,
               Amount_Paid REAL
)
""")
conn.commit()
conn.close()

print('DATABASE CREATED SUCCESSFULLY!')