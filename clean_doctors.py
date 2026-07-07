import sqlite3

conn = sqlite3.connect("hospital.db")
cursor = conn.cursor()

cursor.execute("DELETE FROM doctors")

conn.commit()
conn.close()

print("Doctors table cleaned")