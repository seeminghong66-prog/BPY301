
"""Assignment 2: Flask Insight App."""

import sqlite3
from pathlib import Path
import io
import base64

import pandas as pd
from flask import Flask, render_template, request, jsonify
from matplotlib.figure import Figure

app = Flask(__name__)

CSV = "data/a1_analysis_ready.csv"
DB = "data/a2.db"

df = pd.read_csv(CSV)

with sqlite3.connect(DB) as con:
    df.to_sql("births", con, index=False, if_exists="replace")

STATES = sorted(df["state"].unique())


def query(sql, params=()):
    """Run a SELECT query and return a DataFrame."""
    with sqlite3.connect(DB) as con:
        return pd.read_sql(sql, con, params=params)


def get_summary():
    """Calculate the birth changes between 2019 and 2025."""

    data = query("""
        SELECT state, year, births
        FROM births
        WHERE year IN (2019, 2025)
    """)

    
    table = data.pivot(
        index="state",
        columns="year",
        values="births"
    ).reset_index()

    table = table.rename(columns={
        2019: "births_2019",
        2025: "births_2025"
    })

    table["change"] = (
        table["births_2025"] - table["births_2019"]
    )

    table["fewer_births"] = (
        table["births_2019"] - table["births_2025"]
    )

    table["pct_change"] = (
        table["change"] / table["births_2019"] * 100
    ).round(1)

    
    table = table.sort_values(
        "fewer_births",
        ascending=False
    )

    return table


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/summary")
def summary():

    table = get_summary()

   
    records = table.to_dict(orient="records")

    
    biggest = table.iloc[0]

    insight = (
        f"{biggest['state']} has the largest reduction, "
        f"with {int(biggest['fewer_births']):,} fewer births "
        f"between 2019 and 2025 "
        f"({biggest['pct_change']:.1f}%)."
    )

    return render_template(
        "summary.html",
        records=records,
        insight=insight
    )


@app.route("/state")
def state():

    
    selected_state = request.args.get("name", STATES[0])

    
    data = query(
        """
        SELECT year, births
        FROM births
        WHERE state = ?
        ORDER BY year
        """,
        (selected_state,)
    )

    
    if data.empty:
        return render_template(
            "state.html",
            states=STATES,
            selected_state=selected_state,
            error=f"No state called {selected_state}",
            chart=None,
            insight=None
        ), 404

    
    fig = Figure(figsize=(10, 5))
    ax = fig.subplots()

    ax.plot(
        data["year"],
        data["births"],
        marker="o",
        color="#2563eb",
        linewidth=2
    )

    ax.set_title(
        f"Births in {selected_state} (2000–2025)"
    )

    ax.set_xlabel("Year (2000–2025)")
    ax.set_ylabel("Number of births (children)")
    ax.set_ylim(bottom=0)
    ax.grid(True, alpha=0.3)

    fig.tight_layout()

    #AI
    image = io.BytesIO()
    fig.savefig(image, format="png", dpi=100)
    image.seek(0)

    #AI
    chart = base64.b64encode(
        image.getvalue()
    ).decode("utf-8")

    
    births_2019 = int(
        data.loc[data["year"] == 2019, "births"].iloc[0]
    )

    births_2025 = int(
        data.loc[data["year"] == 2025, "births"].iloc[0]
    )

    difference = births_2019 - births_2025
    # AI
    insight = (
        f"{selected_state} recorded {births_2019:,} births "
        f"in 2019 and {births_2025:,} births in 2025. "
        f"This is {abs(difference):,} fewer births."
        if difference >= 0
        else
        f"{selected_state} recorded {births_2019:,} births "
        f"in 2019 and {births_2025:,} births in 2025. "
        f"This is {abs(difference):,} more births."
    )

    return render_template(
        "state.html",
        states=STATES,
        selected_state=selected_state,
        chart=chart,
        insight=insight,
        error=None
    )


@app.route("/api/summary")
def api_summary():

    table = get_summary()

    records = []

    #AI
    for _, row in table.iterrows():
        records.append({
            "state": row["state"],
            "births_2019": int(row["births_2019"]),
            "births_2025": int(row["births_2025"]),
            "change": int(row["change"]),
            "fewer_births": int(row["fewer_births"]),
            "pct_change": float(row["pct_change"])
        })

    return jsonify(records)


@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404
