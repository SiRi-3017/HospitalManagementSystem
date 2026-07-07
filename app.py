from flask import Flask, render_template, request, redirect, url_for, flash, session
import sqlite3
import qrcode
import os

app = Flask(__name__)
app.secret_key = "smart_hospital_final"

os.makedirs("static", exist_ok=True)

# =====================================================
# HOME
# =====================================================
@app.route("/")
def home():
    return render_template("index.html")


# =====================================================
# LOGIN
# =====================================================
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("hospital.db")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cursor.fetchone()

        conn.close()

        if user:
            session["user"] = username
            return redirect("/dashboard")
        else:
            error = "Invalid login ❌"

    return render_template("login.html", error=error)


# =====================================================
# REGISTER
# =====================================================
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("hospital.db")
        cursor = conn.cursor()

        try:
            cursor.execute("INSERT INTO users(username,password) VALUES(?,?)", (username, password))
            conn.commit()
        except:
            return "User already exists ❌"

        conn.close()
        return redirect("/login")

    return render_template("register.html")


# =====================================================
# DASHBOARD
# =====================================================
@app.route("/dashboard")
def dashboard():
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM patients")
    patients = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM doctors")
    doctors = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM appointments")
    appointments = cursor.fetchone()[0]

    conn.close()

    return render_template("dashboard.html", counts={
        "patients": patients,
        "doctors": doctors,
        "appointments": appointments
    })


# =====================================================
# SMART NAVIGATOR
# =====================================================
SYMPTOM_MAP = {
    "eye pain": ("Ophthalmology", "Dr. Arjun Rao", "110", "Medium"),
    "chest pain": ("Cardiology", "Dr. Meena Sharma", "203", "High"),
    "fever": ("General Medicine", "Dr. Rahul Verma", "101", "Medium"),
    "skin rash": ("Dermatology", "Dr. Priya Nair", "305", "Low"),
    "tooth pain": ("Dental", "Dr. Vivek Kumar", "210", "Low"),
    "bone pain": ("Orthopedics", "Dr. Ajay Singh", "412", "Medium"),
    "ear pain": ("ENT", "Dr. Neha Sharma", "118", "Low"),
}

@app.route("/navigator", methods=["GET", "POST"])
def navigator():
    result = None

    if request.method == "POST":
        symptom = request.form["symptom"].strip().lower()
        result = SYMPTOM_MAP.get(symptom, ("General Medicine", "Dr. Rahul Verma", "101", "Medium"))

    return render_template("navigator.html", result=result)


# =====================================================
# PATIENTS
# =====================================================
@app.route("/patients", methods=["GET", "POST"])
def patients():
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        gender = request.form["gender"]
        blood = request.form["blood_group"]
        allergies = request.form["allergies"]
        meds = request.form["medications"]
        contact = request.form["emergency_contact"]
        history = request.form["history"]

        cursor.execute("""
            INSERT INTO patients(name, age, gender, blood_group, allergies, medications, emergency_contact, history)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (name, age, gender, blood, allergies, meds, contact, history))

        conn.commit()
        flash("Patient added!", "success")

    cursor.execute("SELECT * FROM patients ORDER BY id DESC")
    patients = cursor.fetchall()

    conn.close()
    return render_template("patients.html", patients=patients)


@app.route("/delete_patient/<int:id>")
def delete_patient(id):
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM patients WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect("/patients")


# =====================================================
# DOCTORS (FIXED - NO DUPLICATES)
# =====================================================
@app.route("/doctors", methods=["GET", "POST"])
def doctors():
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        department = request.form.get("department", "").strip()
        specialization = request.form.get("specialization", "").strip()
        room = request.form.get("room", "").strip()

        doctor_map = {
            "Cardiology": ("Cardiologist", 203),
            "General Medicine": ("Physician", 101),
            "Dermatology": ("Dermatologist", 305),
            "Orthopedics": ("Bone Specialist", 412),
            "ENT": ("ENT Specialist", 118),
            "Dental": ("Dentist", 210),
            "Pediatrics": ("Pediatrician", 220),
            "Gynecology": ("Gynecologist", 330),
            "Ophthalmology": ("Eye Specialist", 110)
        }

        auto_spec, auto_room = doctor_map.get(department, ("General Specialist", 0))

        if not specialization:
            specialization = auto_spec

        if not room.isdigit():
            room = auto_room
        else:
            room = int(room)

        cursor.execute("""
            SELECT id FROM doctors
            WHERE LOWER(name)=? AND LOWER(department)=?
        """, (name.lower(), department.lower()))

        existing = cursor.fetchone()

        if not existing:
            cursor.execute("""
                INSERT INTO doctors(name, department, specialization, room)
                VALUES (?, ?, ?, ?)
            """, (name, department, specialization, room))

            conn.commit()
            flash("Doctor added!", "success")
        else:
            flash("Doctor already exists!", "warning")

        conn.close()
        return redirect("/doctors")

    cursor.execute("SELECT * FROM doctors ORDER BY id DESC")
    doctors = cursor.fetchall()
    conn.close()

    return render_template("doctors.html", doctors=doctors)


@app.route("/delete_doctor/<int:id>")
def delete_doctor(id):
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM doctors WHERE id=?", (id,))
    conn.commit()
    conn.close()

    flash("Doctor deleted!", "success")

    return redirect("/doctors")


# =====================================================
# APPOINTMENTS
# =====================================================
@app.route("/appointments", methods=["GET", "POST"])
def appointments():
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()

    if request.method == "POST":
        patient = request.form["patient"]
        department = request.form["department"]
        date = request.form["date"]
        time = request.form["time"]

        doctor_map = {
            "Cardiology": "Dr. Meena Sharma",
            "General Medicine": "Dr. Rahul Verma",
            "Ophthalmology": "Dr. Arjun Rao",
            "Dermatology": "Dr. Priya Nair",
            "Orthopedics": "Dr. Ajay Singh",
            "ENT": "Dr. Suresh",
            "Dental": "Dr. Vivek Kumar",
            "Pediatrics": "Dr. Sneha",
            "Gynecology": "Dr. Lakshmi"
        }

        doctor = doctor_map.get(department, "General Doctor")

        cursor.execute("""
            INSERT INTO appointments(patient, doctor, department, date, time, status)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (patient, doctor, department, date, time, "Booked"))

        conn.commit()
        flash("Appointment booked!", "success")

    cursor.execute("SELECT * FROM appointments ORDER BY id DESC")
    appointments = cursor.fetchall()

    conn.close()

    return render_template("appointments.html", appointments=appointments)


# =====================================================
# RUN APP
# =====================================================
if __name__ == "__main__":
    app.run(debug=True)