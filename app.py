from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "dev-secret-change-me"

USERNAME = "admin"
PASSWORD = "admin"


def is_logged_in() -> bool:
    return session.get("logged_in", False)


@app.route("/", methods=["GET"])
def index():
    if is_logged_in():
        return redirect(url_for("dashboard"))
    return render_template("login.html", error=None)


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    if username == USERNAME and password == PASSWORD:
        session["logged_in"] = True
        return redirect(url_for("dashboard"))

    return render_template("login.html", error="Invalid username or password")


@app.route("/dashboard", methods=["GET"])
def dashboard():
    if not is_logged_in():
        return redirect(url_for("index"))
    return render_template("dashboard.html")


@app.route("/great", methods=["GET"])
def great():
    if not is_logged_in():
        return redirect(url_for("index"))
    return render_template("great.html")


@app.route("/retry", methods=["GET"])
def retry():
    session.clear()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=101010)
