from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello Flask!"

@app.route("/about")
def about():
    return "About Page"

@app.route("/index")
def index():
    return render_template("index.html")

@app.route("/index2")
def index2():
    return render_template("main_index.html", 
                           title="Index 2 Page", 
                           username="Abin Roy", 
                           role="Student", 
                           course="Flask Basics", 
                           day="Monday")

@app.route("/form", methods=["GET", "POST"])
def form():
    name = None
    if request.method == "POST":
        name = request.form["username"]
    return render_template("form.html", name=name)


@app.route("/user/<username>")
def user(username):
    return f"Hello {username}"

if __name__ == "__main__":
    app.run(debug=True)