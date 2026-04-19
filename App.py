from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/message", methods=["GET", "POST"])
def message():
    if request.method == "POST":
        text = request.form["text"]

        return render_template("result26.html", text=text)

    return render_template("index26.html")

if __name__ == "__main__":
    app.run(debug=True)
