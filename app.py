
import os
import sqlite3
import random

from flask import Flask, request, render_template_string

app = Flask(__name__)

# Database location: configurable for local development and Docker
DATABASE = os.environ.get(
    "DATABASE_PATH",
    "data/love_calculator.db"
)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Love Calculator</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #fff0f5;
            text-align: center;
            padding: 50px;
        }

        .container {
            background: white;
            padding: 30px;
            border-radius: 15px;
            max-width: 450px;
            margin: auto;
        }

        input, button {
            padding: 12px;
            margin: 10px;
            width: 80%;
            border-radius: 8px;
            border: 1px solid #ddd;
        }

        button {
            background: #e75480;
            color: white;
            cursor: pointer;
        }

        h1 {
            color: #e75480;
        }
    </style>
</head>

<body>
    <div class="container">
        <h1>❤️ Love Calculator ❤️</h1>
        <p>Discover your love compatibility!</p>

        <form method="POST">
            <input type="text" name="name1"
                   placeholder="First person's name" required>

            <input type="text" name="name2"
                   placeholder="Second person's name" required>

            <button type="submit">Calculate Love</button>
        </form>

        {% if result is not none %}
            <h2>{{ name1 }} ❤️ {{ name2 }}</h2>
            <h1>{{ result }}%</h1>
            <p>Your love compatibility score!</p>
        {% endif %}
    </div>
</body>
</html>
"""


def init_db():
    # Create the database directory if it does not exist
    db_directory = os.path.dirname(DATABASE)

    if db_directory:
        os.makedirs(db_directory, exist_ok=True)

    # Connect to SQLite database
    conn = sqlite3.connect(DATABASE)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS calculations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name1 TEXT NOT NULL,
            name2 TEXT NOT NULL,
            score INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    name1 = ""
    name2 = ""

    if request.method == "POST":
        name1 = request.form["name1"].strip()
        name2 = request.form["name2"].strip()

        if name1 and name2:
            result = random.randint(40, 100)

            conn = sqlite3.connect(DATABASE)

            conn.execute(
                """
                INSERT INTO calculations (name1, name2, score)
                VALUES (?, ?, ?)
                """,
                (name1, name2, result)
            )

            conn.commit()
            conn.close()

    return render_template_string(
        HTML,
        result=result,
        name1=name1,
        name2=name2
    )


@app.route("/health")
def health():
    return {"status": "healthy"}, 200


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5001)
