from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/result", methods=["POST"])
def result():
    name = request.form["username"]
    mood = request.form["mood"]
    lang = request.form["lang"]
    age = int(request.form["age"])

    return render_template(
        "result.html",
        name=name,
        mood=mood,
        lang=lang,
        age=age
    )



if __name__ == "__main__":
    app.run(debug=True)


