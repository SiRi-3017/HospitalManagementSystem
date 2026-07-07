import sqlite3

conn = sqlite3.connect("hospital.db")
cursor = conn.cursor()

# Sample Doctors
cursor.execute("""
INSERT INTO doctors(name, department, specialization, room)
VALUES
('Dr. Meena Sharma', 'Cardiology', 'Heart Specialist', '203'),
('Dr. Arjun Rao', 'Ophthalmology', 'Eye Specialist', '110'),
('Dr. Priya Nair', 'Dermatology', 'Skin Specialist', '305'),
('Dr. Rahul Verma', 'General Medicine', 'Physician', '101')
""")

# Sample Patients
cursor.execute("""
INSERT INTO patients(
name, age, gender, blood_group,
allergies, medications,
emergency_contact, history)

VALUES

('Rahul',21,'Male','O+',
'None','Paracetamol',
'9876543210','Viral Fever'),

('Anita',25,'Female','A+',
'Dust','None',
'9123456780','Migraine')
""")

conn.commit()
conn.close()

print("✅ Sample Data Inserted")