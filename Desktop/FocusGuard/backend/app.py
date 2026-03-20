from flask import Flask, render_template, request, redirect, session, jsonify
import sqlite3
from face_detector import detect_face   # 🔥 important

app = Flask(__name__)
app.secret_key = "secret123"

# 🔹 TIME VARIABLES
focus_time = 0
distraction_time = 0

# 🔹 DB INIT
def init_db():
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    # users table
    cur.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")

    # 🔥 history table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        status TEXT,
        score INTEGER,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

init_db()

# 🔐 LOGIN
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cur.fetchone()
        conn.close()

        if user:
            session["user"] = username
            return redirect("/dashboard")
        else:
            return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")


# 🆕 REGISTER
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        cur = conn.cursor()

        cur.execute("SELECT * FROM users WHERE username=?", (username,))
        if cur.fetchone():
            conn.close()
            return render_template("register.html", error="User already exists")

        cur.execute("INSERT INTO users VALUES (?, ?)", (username, password))
        conn.commit()
        conn.close()

        session["user"] = username
        return redirect("/dashboard")

    return render_template("register.html")


# 📊 DASHBOARD
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")
    return render_template("index.html")


# 🚪 LOGOUT
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")


# 🔥 STATUS API (REAL + TIME TRACKING)
@app.route("/status")
def status():
    global focus_time, distraction_time

    face_detected = detect_face()   # 🔥 real camera detection

    if face_detected:
        status_val = "Focused"
        score = 90
        focus_time += 2
    else:
        status_val = "Distracted"
        score = 50
        distraction_time += 2

    # 💾 SAVE HISTORY
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO history (status, score) VALUES (?, ?)", (status_val, score))
    conn.commit()
    conn.close()

    return jsonify({
        "status": status_val,
        "score": score,
        "face_detected": face_detected,
        "focus_time": focus_time,
        "distraction_time": distraction_time
    })


if __name__ == "__main__":
    app.run(debug=True)