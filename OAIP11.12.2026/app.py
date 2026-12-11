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

    applications.append({
        "name": name,
        "age": age,
        "direction": direction,
        "goal": goal
    })

    return render_template(
        "result.html",
        name=name,
        age=age,
        direction=direction,
        goal=goal
    )

@app.route("/applications")
def show_applications():
    return render_template("applications.html",
                           applications=applications)

if __name__ == "__main__":
    app.run(debug=True)


