import sqlite3

conn = sqlite3.connect("hospital.db")
cursor = conn.cursor()

# List all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

print("Tables in Database:")
for table in tables:
    print(table[0])

print("\n-----------------------------")

# Check Patients table
print("PATIENTS TABLE")
cursor.execute("PRAGMA table_info(patients)")
for column in cursor.fetchall():
    print(column)

print("\n-----------------------------")

# Check Doctors table
print("DOCTORS TABLE")
cursor.execute("PRAGMA table_info(doctors)")
for column in cursor.fetchall():
    print(column)

print("\n-----------------------------")

# Check Appointments table
print("APPOINTMENTS TABLE")
cursor.execute("PRAGMA table_info(appointments)")
for column in cursor.fetchall():
    print(column)

print("\n-----------------------------")

# Check Users table
print("USERS TABLE")
cursor.execute("PRAGMA table_info(users)")
for column in cursor.fetchall():
    print(column)

conn.close()