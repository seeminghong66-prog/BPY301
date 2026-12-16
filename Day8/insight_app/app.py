from flask import Flask, render_template, jsonify
from cleaning import clean_data

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return "<h1>I Am About</h1>"

@app.route("/hello/<name>")
def hello(name):
    return f"<h1>Name: {name}</h1>"

@app.route("/double/<int:n>")
def double (n):
    return f"<p>{n} doubled is {n*2}</p>"

@app.route("/square/<int:n>")
def square(n):
    return f"<p>{n} squared is {n * n}</p>"

@app.route("/add/<int:a>/<int:b>")
def add(a,b):
    c = a + b
    return f"<p>{a} + {b} = {c}</p>"

@app.route("/what/<name>")
def what(name):
    return render_template("hello.html", name = name)

df = clean_data("data/hies_messy.csv")

def summary_table():
    """2024 only: mean income, mean spending and what is left, by state."""
    latest = df[df["date"].dt.year == 2024].copy()
    latest["left_over"] = latest["income_mean"] - latest["expenditure_mean"]
    cols = ["state", "income_mean", "expenditure_mean", "left_over"]
    return latest[cols].sort_values("left_over", ascending=False)

@app.route("/summary")
def summary():
    table = summary_table()
    html_table = table.to_html(index=False)
    return render_template("summary.html", table=html_table)
@app.route("/summary2")
def summary2():
    rows = summary_table().to_dict("records")
    return render_template("summary2.html", rows=rows)
@app.route("/state/<name>")
def state(name):
    table = summary_table()
    rows = table[table["state"] == name]
    if len(rows) == 0:
        return render_template("state.html", name=name, found=False)
    row = rows.iloc[0]
    return render_template("state.html", name=name, found=True,
                           left=row["left_over"])
@app.route("/api/summary")
def ap_summary():
    rows = summary_table().to_dict("records")
    return jsonify(rows)