"""Lab Exercise 9 · The kopitiam web app.

Run it from inside the kopitiam_app folder:
    uv run flask --app app run --debug

Fill in every TODO. Check your work with:
    uv run python check_lab9.py
"""
from flask import Flask, render_template, jsonify
import pandas as pd

app = Flask(__name__)

df = pd.read_csv("data/kopitiam_clean.csv")   # the Lab 8 data, already cleaned
OUTLETS = ["SS2", "Bangsar", "Cheras"]

def query(sql, params=()):
    """Run a SELECT query and return a DataFrame."""
   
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

@app.route("/outlet/<name>")
def outlet(name):

    if name not in OUTLETS:
        return render_template(
            "outlet.html",
            name=name,
            error=True
        )

    outlet_df = df[df["outlet"] == name].dropna(
        subset=["cups"]
    )

    median = outlet_df["cups"].median()

    best_day = outlet_df.loc[
        outlet_df["cups"].idxmax()
    ]

    return render_template(
        "outlet.html",
        name=name,
        median=median,
        best_date=best_day["date"],
        best_cups=best_day["cups"],
        error=False
    )


@app.route("/summary")
def summary():
    return render_template("summary.html",
        outlets=outlet_summary().to_dict(orient="records"))



@app.route("/api/summary")
def api_summary():
    return jsonify(outlet_summary().to_dict(orient="records"))