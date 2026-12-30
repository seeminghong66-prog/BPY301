"""Lab Exercise 9 · The kopitiam web app.

Run it from inside the kopitiam_app folder:
    uv run flask --app app run --debug

Fill in every TODO. Check your work with:
    uv run python check_lab9.py
"""
import sqlite3
import io
import base64
from flask import Flask, render_template, request, jsonify, abort
import pandas as pd
from matplotlib.figure import Figure

app = Flask(__name__)

df = pd.read_csv("data/kopitiam_clean.csv")   # the Lab 8 data, already cleaned
OUTLETS = ["SS2", "Bangsar", "Cheras"]

def query(sql, params=()):
    """Run a SELECT query and return a DataFrame."""
    with sqlite3.connect(":memory:") as conn:
        df.to_sql("kopitiam", conn, index=False, if_exists="replace")
        result = pd.read_sql_query(sql, conn, params=params)

    return result
   
def outlet_summary():
    summary = df.groupby("outlet").agg(
        days=("cups", "count"),
        total_cups=("cups", "sum"),
        median_cups=("cups", "median"),
        max_cups=("cups", "max")
    ).reset_index()

    summary = summary.sort_values(
        "total_cups",
        ascending=False
    )

    return summary
    
    


@app.route("/")
def home():
    return render_template("home.html")
    
@app.route("/about")
def about():
    return render_template("about.html")




@app.route("/outlet")
def outlet():
    selected_outlet = request.args.get("name", OUTLETS[0])

    if selected_outlet not in OUTLETS:
        abort(404)

    data = query(
        """
        SELECT date, temp_c, promo, cups
        FROM kopitiam
        WHERE outlet = ?
        ORDER BY date
        """,
        (selected_outlet,)
    )

    # No rows found
    if data.empty:
        abort(404)

    fig = Figure(figsize=(10, 5))
    ax = fig.subplots()

    ax.plot(
        data["date"],
        data["cups"],
        marker="o",
        color="#2563eb",
        linewidth=2
    )

    ax.set_title(f"Daily Cups Sold at {selected_outlet}")
    ax.set_xlabel("Date")
    ax.set_ylabel("Number of Cups Sold")
    ax.set_ylim(bottom=0)
    ax.grid(True, alpha=0.3)

    fig.tight_layout()

    image = io.BytesIO()
    fig.savefig(image, format="png", dpi=100)
    image.seek(0)

    chart = base64.b64encode(
        image.getvalue()
    ).decode("utf-8")

    return render_template(
        "outlet.html",
        outlets=OUTLETS,
        selected_outlet=selected_outlet,
        data=data.to_dict(orient="records"),
        chart=chart,
        error=False
    )




@app.route("/summary")
def summary():
    return render_template("summary.html",
        outlets=outlet_summary().to_dict(orient="records"))



@app.route("/api/summary")
def api_summary():
    return jsonify(outlet_summary().to_dict(orient="records"))

@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404
