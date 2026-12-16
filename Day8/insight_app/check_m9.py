"""Check your Day 8 app.

Run it in VS Code's terminal, from inside the insight_app folder:

    uv run python check_m9.py

It does not need the app to be running. It asks your app for each page and
tells you which drills are correct.
"""
from pathlib import Path


def drill_1(client):
    r = client.get("/square/7")
    if r.status_code == 404:
        return "No page at /square/7 yet. Add a route: @app.route(\"/square/<int:n>\")"
    if "49" not in r.get_data(as_text=True):
        return "/square/7 should show 7 squared is 49"
    if client.get("/square/abc").status_code != 404:
        return "/square/abc should give 404: use <int:n>, not <n>"


def drill_2(client):
    r = client.get("/add/3/4")
    if r.status_code == 404:
        return "No page at /add/3/4 yet. You need two parts: /add/<int:a>/<int:b>"
    if "7" not in r.get_data(as_text=True):
        return "/add/3/4 should show 3 + 4 = 7"


def drill_3(client):
    if not Path("templates/base.html").exists():
        return "Make templates/base.html first (check the folder is called templates, with an s)"
    for name in ["index.html", "about.html"]:
        p = Path("templates") / name
        if not p.exists():
            return f"Make templates/{name}"
        if "extends" not in p.read_text(encoding="utf-8"):
            return f"templates/{name} should start with {{% extends \"base.html\" %}}"
    for url in ["/", "/about"]:
        page = client.get(url).get_data(as_text=True)
        if "<nav" not in page:
            return f"The page at {url} has no <nav>: does base.html have the menu?"
        if "/static/style.css" not in page:
            return f"The page at {url} does not link style.css: use url_for('static', filename='style.css')"
        if 'href="/about"' not in page:
            return f"The menu on {url} needs a link to About: url_for('about')"


def drill_4(client):
    r = client.get("/summary")
    if r.status_code == 404:
        return "No page at /summary yet"
    page = r.get_data(as_text=True)
    if "<table" not in page:
        return "/summary should show a <table>"
    if "Selangor" not in page or "Kelantan" not in page:
        return "The table should have one row per state (16 states)"
    if '{% extends' in page or "<nav" not in page:
        return "summary.html should extend base.html so the menu shows"


def drill_5(client):
    r = client.get("/api/summary")
    if r.status_code == 404:
        return "No page at /api/summary yet"
    if not r.is_json:
        return "Return the data with jsonify(...), not as a page"
    data = r.get_json()
    if not isinstance(data, list) or len(data) != 16:
        return "Return a list with one item per state: summary_table().to_dict(\"records\")"
    if "state" not in data[0]:
        return "Each item should have a \"state\" key"


DRILLS = [("Drill 1 · /square/<int:n>", drill_1), ("Drill 2 · /add/<int:a>/<int:b>", drill_2),
          ("Drill 3 · base.html and two pages", drill_3), ("Drill 4 · /summary table", drill_4),
          ("Drill 5 · /api/summary JSON", drill_5)]


def main():
    try:
        from app import app
    except Exception as e:  # a typo in app.py stops everything, so say so plainly
        print("app.py has a problem, so nothing can be checked yet:")
        print(f"   {type(e).__name__}: {e}")
        return
    app.testing = True
    client = app.test_client()
    done = 0
    for title, check in DRILLS:
        try:
            problem = check(client)
        except Exception as e:
            problem = f"{type(e).__name__}: {e}"
        if problem:
            print(f"[ ] {title}: not yet. {problem}")
        else:
            print(f"[x] {title}: correct!")
            done += 1
    print(f"\n{done} of {len(DRILLS)} drills correct.")


if __name__ == "__main__":
    main()
