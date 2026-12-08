
from flask import Flask, render_template, request
from monitor import check_api
import sqlite3
from datetime import datetime

app = Flask(__name__)

DATABASE = "history.db"


def create_table():
    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS api_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT,
            status_code TEXT,
            response_time REAL,
            status TEXT,
            checked_at TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_history(result):
    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        INSERT INTO api_history
        (url, status_code, response_time, status, checked_at)
        VALUES (?, ?, ?, ?, ?)
    """, (
        result["url"],
        str(result["status_code"]),
        result["response_time"],
        result["status"],
        datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
    ))

    connection.commit()
    connection.close()


def get_history():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    history = connection.execute("""
        SELECT * FROM api_history
        ORDER BY id DESC
        LIMIT 10
    """).fetchall()

    connection.close()
    return history


@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        url = request.form.get("url", "").strip()

        if url.startswith(("http://", "https://")):
            result = check_api(url)
        else:
            result = {
                "url": url,
                "status": "Failed",
                "status_code": "Invalid URL",
                "response_time": None,
                "error": "Please enter a valid HTTP or HTTPS URL."
            }

        save_history(result)

    history = get_history()

    return render_template(
        "index.html",
        result=result,
        history=history
    )


if __name__ == "__main__":
    create_table()
    app.run(debug=False)
