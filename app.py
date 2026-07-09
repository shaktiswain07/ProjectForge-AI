from flask import Flask, render_template, request
from services.ai_service import generate_project

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generator")
def generator():
    return render_template("generator.html")


@app.route("/generate", methods=["POST"])
def generate():

    languages = request.form.getlist("language")
    interest = request.form.get("interest")
    difficulty = request.form.get("difficulty")
    time = request.form.get("time")

    if not languages or not interest:
        return render_template(
            "generator.html",
            error="Please select at least one language and an interest.",
        )

    project = generate_project(
        languages,
        interest,
        difficulty,
        time
    )

    if "error" in project:
        return render_template(
            "generator.html",
            error=project["error"],
        )

    return render_template(
        "result.html",
        project=project
    )


if __name__ == "__main__":
    app.run(debug=True)