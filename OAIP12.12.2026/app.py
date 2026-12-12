import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)

applications = []

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/result", methods=["POST"])
def result():
    name = request.form["username"]
    age_text = request.form.get("age", "")
    direction = request.form.get("direction", "")
    goal = request.form.get("goal", "")


    if not name:
        return render_template("index.html", error="мне не нравится это имя")

    try:
        age = int(age_text)
    except ValueError:
        return render_template("index.html", error="мне не нравится этот возраст")

    if age < 14 or age > 100:
        return render_template("index.html", error="мне не нравится этот возраст")

    if len(goal) < 5:
        return render_template("index.html", error="мне не нравится твоя цель")

    conn = sqlite3.connect("meow.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO meow (name, age, direction, goal) VALUES (?, ?, ?, ?)",
        (name, age, direction, goal)
    )
    conn.commit()
    conn.close()

    # applications.append({
    #     "name": name,
    #     "age": age,
    #     "direction": direction,
    #     "goal": goal
    # })

    return render_template(
        "result.html",
        name=name,
        age=age,
        direction=direction,
        goal=goal
    )

@app.route("/applications")
def show_applications():
    conn = sqlite3.connect("meow.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM meow ORDER BY id DESC")
    meow = cursor.fetchall()
    conn.close()
    return render_template("applications.html",
                           meow=meow)

def init_db():
    conn = sqlite3.connect("meow.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS meow (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            direction TEXT NOT NULL,
            goal TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    app.run(debug=True)


