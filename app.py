from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

DATABASE = "blood.db"


# ---------- DATABASE CONNECTION ----------
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# ---------- INITIALIZE TABLES ----------
def init_db():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS donors(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        blood_group TEXT)
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS recipients(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        blood_group TEXT)
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS doctors(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        hospital TEXT)
    """)

    conn.commit()
    conn.close()


init_db()


# ---------- HOME PAGE ----------
@app.route("/")
def home():
    return render_template("index.html")


# ---------- DONORS PAGE ----------
@app.route("/donors")
def donors():
    conn = get_db()
    donors = conn.execute("SELECT * FROM donors").fetchall()
    conn.close()
    return render_template("donors.html", donors=donors)


# ---------- ADD DONOR ----------
@app.route("/add_donor", methods=["POST"])
def add_donor():
    name = request.form["name"]
    blood_group = request.form["blood_group"]

    conn = get_db()
    conn.execute(
        "INSERT INTO donors (name, blood_group) VALUES (?, ?)",
        (name, blood_group)
    )
    conn.commit()
    conn.close()

    return redirect("/donors")


# ---------- RECIPIENT PAGE ----------
@app.route("/recipients")
def recipients():
    conn = get_db()
    recipients = conn.execute("SELECT * FROM recipients").fetchall()
    conn.close()
    return render_template("recipients.html", recipients=recipients)


# ---------- ADD RECIPIENT ----------
@app.route("/add_recipient", methods=["POST"])
def add_recipient():
    name = request.form["name"]
    blood_group = request.form["blood_group"]

    conn = get_db()
    conn.execute(
        "INSERT INTO recipients (name, blood_group) VALUES (?, ?)",
        (name, blood_group)
    )
    conn.commit()
    conn.close()

    return redirect("/recipients")


# ---------- DOCTORS PAGE ----------
@app.route("/doctors")
def doctors():
    conn = get_db()
    doctors = conn.execute("SELECT * FROM doctors").fetchall()
    conn.close()
    return render_template("doctors.html", doctors=doctors)


# ---------- ADD DOCTOR ----------
@app.route("/add_doctor", methods=["POST"])
def add_doctor():
    name = request.form["name"]
    hospital = request.form["hospital"]

    conn = get_db()
    conn.execute(
        "INSERT INTO doctors (name, hospital) VALUES (?, ?)",
        (name, hospital)
    )
    conn.commit()
    conn.close()

    return redirect("/doctors")


# ---------- RUN APP ----------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
