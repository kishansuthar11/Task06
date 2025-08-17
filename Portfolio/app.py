from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "your_secret_key"  # required for flash messages


# ---------------- Home Page ----------------
@app.route("/")
def home():
    return render_template("index.html")


# ---------------- Contact Page ----------------
@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]

        # Here you could save to DB or send an email
        flash(f"Thank you {name}, your message has been received!", "success")
        return redirect(url_for("contact"))

    return render_template("contact.html")


# ---------------- Resume Page ----------------
@app.route("/resume")
def resume():
    return render_template("resume.html")


# ---------------- Run App ----------------
if __name__ == "__main__":
    app.run(debug=True)
