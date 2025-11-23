from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# 🔹 Change these values to your MySQL details
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "Beerappa@6362612931",
    "database": "portfolio_db",
}


def get_db_connection():
    return mysql.connector.connect(**db_config)


@app.route("/", methods=["GET"])
def index():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Get latest user info (last row)
    cursor.execute("SELECT * FROM user_info ORDER BY id DESC LIMIT 1")
    user = cursor.fetchone()

    # Get all projects
    cursor.execute("SELECT * FROM projects ORDER BY id DESC")
    projects = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("index.html", user=user, projects=projects)


@app.route("/save-profile", methods=["POST"])
def save_profile():
    name = request.form["name"]
    email = request.form["email"]
    phone = request.form["phone"]
    resume_link = request.form["resume_link"]

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO user_info (name, email, phone, resume_link)
        VALUES (%s, %s, %s, %s)
        """,
        (name, email, phone, resume_link),
    )
    conn.commit()
    cursor.close()
    conn.close()

    return redirect("/")


@app.route("/add-project", methods=["POST"])
def add_project():
    title = request.form["title"]
    description = request.form["description"]
    tech_stack = request.form["tech_stack"]

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO projects (title, description, tech_stack)
        VALUES (%s, %s, %s)
        """,
        (title, description, tech_stack),
    )
    conn.commit()
    cursor.close()
    conn.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
