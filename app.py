from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "astronet_secret"

def get_db():
    return sqlite3.connect("instance/astronet_users.db")

# ---------------- LOGIN ----------------
@app.route("/", methods=["GET", "POST"])
def login():
    error = None   # ✅ no error when page loads

    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id, role FROM users WHERE email=? AND password=?",
            (email, password)
        )

        user = cursor.fetchone()
        conn.close()

        if user:
            session["user_id"] = user[0]
            session["role"] = user[1]

            if user[1] == "admin":
                return redirect("/admin")
            else:
                return redirect("/member")
        else:
            error = "Invalid email or password"  # ✅ only set on wrong login

    return render_template("index.html", error=error)


# ---------------- MEMBER DASHBOARD ----------------
@app.route("/member")
def member():
    if "user_id" not in session:
        return redirect("/")
    return render_template("member.html")

# ---------------- ADMIN DASHBOARD ----------------
@app.route("/admin")
def admin():
    if "user_id" not in session:
        return redirect("/")
    return render_template("admin.html")

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
