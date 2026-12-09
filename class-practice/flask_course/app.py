
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/student")
def student():

    students = ["Kshitiz", "Ram", "Asha"]

    return render_template(
        "student.html",
        students=students
    )

@app.route("/profile")
def profile():
    return render_template(
        "profile.html",
        name="Kshitiz",
        age=20,
        course="Computing"
    )

@app.route("/form", methods=["GET", "POST"])
def form():

    if request.method == "POST":
        name = request.form.get("name", "").strip()

        if not name:
            return "Error: Name cannot be empty!", 400

        return f"Hello, {name}! Form submitted successfully."

    return render_template("form.html")

@app.route("/search")
def search():
    keyword = request.args.get("keyword")

    return f"You searched for: {keyword}"

@app.route("/old-home")
def old_home():
    return redirect(url_for("home"))


@app.route("/welcome")
def welcome():
    return "Welcome to the new page!"

@app.errorhandler(404)
def page_not_found(error):
    return "<h1>404 - Page Not Found</h1><p>The page does not exist.</p>", 404

@app.route("/about")
def about():
    return render_template("about.html")

student_list = ["Ram", "Asha", "Hari", "Sita"]


@app.route("/students", methods=["GET", "POST"])
def students():

    if request.method == "POST":
        name = request.form.get("name", "").strip()

        if name:
            student_list.append(name)

    return render_template(
        "students.html",
        students=student_list
    )

if __name__ == "__main__":
    app.run(debug=True)
