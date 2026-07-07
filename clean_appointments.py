import sqlite3

conn = sqlite3.connect("hospital.db")
cursor = conn.cursor()

cursor.execute("DELETE FROM appointments")
conn.commit()
conn.close()

print("Appointments cleaned")