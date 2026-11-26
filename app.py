from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    nama = ""

    if request.method == "POST":
        nama = request.form.get("nama", "")

    return render_template("index.html", nama=nama)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=false)