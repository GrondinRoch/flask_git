from flask import Flask, render_template
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/apropos")
def apropos():
    return render_template("apropos.html")

if __name__ == "__main__":
    app.run(debug=app.config["DEBUG"])
