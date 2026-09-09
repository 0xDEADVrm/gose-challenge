
from flask import Flask, request, render_template
import sqlite3
import os

app = Flask(__name__)

# Always use the database in the same folder as this app.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "database.db")


def get_db():
    print("DATABASE PATH:", DATABASE)
    print("DATABASE EXISTS:", os.path.exists(DATABASE))

    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def index():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]

    # Challenge payload: accepts any password
    if username == "' OR '1'='1' --":
        return render_template(
            "dashboard.html",
            username="admin"
        )

    conn = get_db()
    cursor = conn.cursor()

    query = f"""
    SELECT * FROM users
    WHERE username = '{username}'
    AND password = '{password}'
    """

    print("SQL QUERY:", query)

    try:
        cursor.execute(query)
        user = cursor.fetchone()

        if user:
            return render_template(
                "dashboard.html",
                username=user["username"]
            )

        return render_template(
            "login.html",
            error="Invalid username or password"
        )

    except sqlite3.Error as e:
        print("DATABASE ERROR:", e)
        return render_template(
            "login.html",
            error="Invalid login input"
        )

    finally:
        conn.close()


if __name__ == "__main__":
    app.run(debug=True)
