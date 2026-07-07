import sqlite3

conn = sqlite3.connect("hospital.db")
cursor = conn.cursor()

# Add gender column to patients table
try:
    cursor.execute("ALTER TABLE patients ADD COLUMN gender TEXT")
    print("✅ Added 'gender' column to patients")
except sqlite3.OperationalError:
    print("⚠️ 'gender' column already exists")

# Add specialization column to doctors table
try:
    cursor.execute("ALTER TABLE doctors ADD COLUMN specialization TEXT")
    print("✅ Added 'specialization' column to doctors")
except sqlite3.OperationalError:
    print("⚠️ 'specialization' column already exists")

# Add time column to appointments table
try:
    cursor.execute("ALTER TABLE appointments ADD COLUMN time TEXT")
    print("✅ Added 'time' column to appointments")
except sqlite3.OperationalError:
    print("⚠️ 'time' column already exists")

# Add status column to appointments table
try:
    cursor.execute("ALTER TABLE appointments ADD COLUMN status TEXT")
    print("✅ Added 'status' column to appointments")
except sqlite3.OperationalError:
    print("⚠️ 'status' column already exists")

conn.commit()
conn.close()

print("\n🎉 Database updated successfully!")