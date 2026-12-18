"""Assignment 2: Flask Insight App.

Run it from inside the my_app folder:
    uv run flask --app app run --debug

Every route below is empty: each one says TODO and which Part of the brief it is for.
Replace the TODO line with your own code.
"""
import sqlite3
from pathlib import Path

import pandas as pd
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

CSV = "data/a1_analysis_ready.csv"   # your own Assignment 1 table
DB = "data/a2.db"                    # made by the app every time it starts

if not Path(CSV).exists():
    raise SystemExit("Put your a1_analysis_ready.csv in the data folder, "
                     "and start the app from inside the my_app folder.")

# Runs once, when the app starts: save the CSV as the table "births" in SQLite.
df = pd.read_csv(CSV)
with sqlite3.connect(DB) as con:
    df.to_sql("births", con, index=False, if_exists="replace")

# All the state names, sorted. Use it for the dropdown on /state.
STATES = sorted(df["state"].unique())


def query(sql, params=()):
    """Run one SELECT on the database and return a DataFrame.

    Example:  query("SELECT * FROM births WHERE state = ?", ("Johor",))
    """
    with sqlite3.connect(DB) as con:
        return pd.read_sql(sql, con, params=params)


@app.route("/")
def home():
    # TODO Part 2: show templates/home.html
    return render_template("home.html")


@app.route("/about")
def about():
    # TODO Part 2: show templates/about.html
    return render_template("about.html")


@app.route("/summary")
def summary():
    # TODO Part 3: query the database, work out the change, show templates/summary.html
    
    return "TODO: the summary page"


@app.route("/state/<name>")
def state():
    # TODO Part 4: read the chosen state with request.args.get("name"),
    #              query its rows with a ? parameter, show templates/state.html
    return "TODO: the state page"


@app.route("/api/summary")
def api_summary():
    # TODO Part 5: return the summary rows as JSON with jsonify
    return render_template("summary.html")


@app.errorhandler(404)
def not_found(error):
    # TODO Part 6: show your own templates/404.html, with status 404
    return render_template("404.html"), 404
