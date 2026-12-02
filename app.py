
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


# DATABASE INITIALIZATION
def init_db():

    conn = sqlite3.connect("job_tracker.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT,
            role TEXT,
            status TEXT
        )
    """)

    conn.commit()
    conn.close()


init_db()


# HOME ROUTE - ADD, DISPLAY, SEARCH AND FILTER
@app.route("/", methods=["GET", "POST"])
def home():

    # ADD APPLICATION
    if request.method == "POST":

        company = request.form.get("company")
        role = request.form.get("role")
        status = request.form.get("status")

        conn = sqlite3.connect("job_tracker.db")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO applications (company, role, status)
            VALUES (?, ?, ?)
        """, (company, role, status))

        conn.commit()
        conn.close()

        return redirect("/")

    # SEARCH AND FILTER
    conn = sqlite3.connect("job_tracker.db")
    cursor = conn.cursor()

    search = request.args.get("search", "").strip()
    status = request.args.get("status", "")

    pattern = f"%{search}%"

    if search and status:

        cursor.execute("""
            SELECT * FROM applications
            WHERE status = ?
            AND (company LIKE ? OR role LIKE ?)
        """, (status, pattern, pattern))

        applications = cursor.fetchall()

    elif search:

        cursor.execute("""
            SELECT * FROM applications
            WHERE company LIKE ? OR role LIKE ?
        """, (pattern, pattern))

        applications = cursor.fetchall()

    elif status:

        cursor.execute("""
            SELECT * FROM applications
            WHERE status = ?
        """, (status,))

        applications = cursor.fetchall()

    else:

        cursor.execute("SELECT * FROM applications")
        applications = cursor.fetchall()

    conn.close()

    return render_template(
        "index.html",
        applications=applications,
        edit_mode=False,
        search=search,
        status=status
    )


# EDIT ROUTE
@app.route("/edit/<int:id>")
def edit(id):

    conn = sqlite3.connect("job_tracker.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM applications WHERE id = ?",
        (id,)
    )

    application = cursor.fetchone()

    cursor.execute("SELECT * FROM applications")
    applications = cursor.fetchall()

    conn.close()

    if application is None:
        return redirect("/")

    return render_template(
        "index.html",
        application=application,
        applications=applications,
        edit_mode=True,
        search="",
        status=""
    )


# UPDATE ROUTE
@app.route("/update/<int:id>", methods=["POST"])
def update(id):

    company = request.form.get("company")
    role = request.form.get("role")
    status = request.form.get("status")

    conn = sqlite3.connect("job_tracker.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE applications
        SET company = ?, role = ?, status = ?
        WHERE id = ?
    """, (company, role, status, id))

    conn.commit()
    conn.close()

    return redirect("/")


# DELETE ROUTE
@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):

    conn = sqlite3.connect("job_tracker.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM applications WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# DASHBOARD ROUTE
@app.route("/dashboard")
def dashboard():

    conn = sqlite3.connect("job_tracker.db")
    cursor = conn.cursor()

    # STATUS-WISE APPLICATION COUNT
    cursor.execute("""
        SELECT status, COUNT(*)
        FROM applications
        GROUP BY status
    """)

    application = cursor.fetchall()

    # TOTAL APPLICATIONS
    cursor.execute("""
        SELECT COUNT(*)
        FROM applications
    """)

    total = cursor.fetchone()[0]

    # ALL APPLICATIONS
    cursor.execute("SELECT * FROM applications")

    applications = cursor.fetchall()

    conn.close()

    return render_template(
        "index.html",
        applications=applications,
        application=application,
        total=total,
        search="",
        status="",
        edit_mode=False
    )


if __name__ == "__main__":
    app.run(debug=True)
