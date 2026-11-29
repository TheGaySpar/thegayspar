from flask import Flask, render_template

app = Flask(__name__)

TITLE = "wolf is wolf"


@app.route("/")
def index():
    return render_template("index.html", title=TITLE)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=1337, debug=True)
