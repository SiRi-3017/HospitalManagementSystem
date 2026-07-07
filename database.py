import sqlite3

conn = sqlite3.connect("hospital.db")
cursor = conn.cursor()

# ---------------- USERS ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)
""")

# ---------------- PATIENTS ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS patients(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    gender TEXT,
    blood_group TEXT,
    allergies TEXT,
    medications TEXT,
    emergency_contact TEXT,
    history TEXT
)
""")

# ---------------- DOCTORS ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS doctors(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department TEXT,
    specialization TEXT,
    room TEXT
)
""")

# ---------------- APPOINTMENTS ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS appointments(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient TEXT,
    doctor TEXT,
    department TEXT,
    date TEXT,
    time TEXT,
    status TEXT DEFAULT 'Pending'
)
""")

# ---------------- PRESCRIPTIONS ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS prescriptions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient TEXT,
    doctor TEXT,
    diagnosis TEXT,
    medicine TEXT,
    notes TEXT,
    date TEXT
)
""")

conn.commit()
conn.close()

print("✅ Database Created Successfully")