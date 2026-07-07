import sqlite3

conn = sqlite3.connect("hospital.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS doctors")

cursor.execute("""
CREATE TABLE doctors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    department TEXT,
    specialization TEXT,
    room INTEGER
)
""")

conn.commit()
conn.close()

print("Doctors table reset done")