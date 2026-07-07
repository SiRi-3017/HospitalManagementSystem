import sqlite3

conn = sqlite3.connect("hospital.db")
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(doctors)")
columns = cursor.fetchall()

print("\n📌 DOCTORS TABLE STRUCTURE:\n")
for col in columns:
    print(col)

conn.close()