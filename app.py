import os
from dotenv import load_dotenv

load_dotenv()
from flask import Flask, render_template, jsonify, request, redirect, url_for, session
import random
import datetime

# ✅ Create Flask app FIRST
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

# ---------------- LOGIN ---------------- #

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if (request.form["username"] == os.getenv("ADMIN_USERNAME")
    and request.form["password"] == os.getenv("ADMIN_PASSWORD")):
            session["user"] = "admin"
            return redirect("/dashboard")
        else:
            return render_template("login.html", error="Invalid credentials")
    return render_template("login.html")

# ---------------- DASHBOARD ---------------- #

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")
    return render_template("dashboard.html")

# ---------------- DATA API ---------------- #

@app.route("/data")
def get_data():
    bins = []

    for i in range(1, 6):
        level = random.randint(20, 100)

        if level >= 80:
            status = "FULL"
        elif level >= 50:
            status = "HALF"
        else:
            status = "EMPTY"

        bins.append({
            "bin_id": i,
            "level": level,
            "status": status,
            "time": datetime.datetime.now().strftime("%H:%M:%S")
        })

    return jsonify(bins)

# ---------------- LOGOUT ---------------- #

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")

# ---------------- RUN ---------------- #

if __name__ == "__main__":
    app.run(debug=True)
