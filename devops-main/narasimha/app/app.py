from flask import Flask, render_template, request, redirect, url_for
from database import init_db, add_feedback, get_all_feedback

app = Flask(__name__)

init_db()

@app.route("/")
def home():
    feedbacks = get_all_feedback()
    return render_template("index.html", feedbacks=feedbacks)

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name")
    message = request.form.get("message")

    if name and message:
        add_feedback(name, message)

    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)