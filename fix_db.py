import sqlite3

conn = sqlite3.connect("hospital.db")
cursor = conn.cursor()

cursor.execute("ALTER TABLE appointments ADD COLUMN department TEXT")

conn.commit()
conn.close()

print("Department column added successfully")