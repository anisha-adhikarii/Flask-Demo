from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def multiplication_table():
    number = None
    table = []
    if request.method == "POST":
        try:
            number = int(request.form["number"])
            table = [(i, number * i) for i in range(1, 11)]
        except ValueError:
            number = None

    return render_template("table.html", number=number, table=table)

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
