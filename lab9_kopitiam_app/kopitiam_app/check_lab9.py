"""Lab 9 self-check. Run it from inside the kopitiam_app folder:

    uv run python check_lab9.py

It checks that each part runs and has the right shape. Your trainer
also checks the numbers and reads your insight and answers.
"""
from pathlib import Path


def part_a(client):
    if not Path("templates/base.html").exists():
        return "Make templates/base.html"
    for name, url in [("home.html", "/"), ("about.html", "/about")]:
        p = Path("templates") / name
        if not p.exists():
            return f"Make templates/{name}"
        if "extends" not in p.read_text(encoding="utf-8"):
            return f"templates/{name} should start with {{% extends \"base.html\" %}}"
        r = client.get(url)
        if r.status_code != 200:
            return f"{url} gives {r.status_code}: add its route"
        page = r.get_data(as_text=True)
        if "<nav" not in page or "/static/style.css" not in page:
            return f"{url} needs the menu and the CSS from base.html"


def part_b(client):
    r = client.get("/outlet/SS2")
    if r.status_code != 200:
        return f"/outlet/SS2 gives {r.status_code}: add the route /outlet/<name>"
    if "SS2" not in r.get_data(as_text=True):
        return "/outlet/SS2 should show the outlet name"
    r = client.get("/outlet/Ipoh")
    if "No outlet called Ipoh" not in r.get_data(as_text=True):
        return "/outlet/Ipoh should say: No outlet called Ipoh"


def part_c(client):
    import app as mod
    s = mod.outlet_summary()
    if s is None:
        return "outlet_summary() returns nothing yet"
    want = ["outlet", "days", "total_cups", "median_cups", "max_cups"]
    if list(s.columns) != want:
        return f"outlet_summary() columns should be {want}; yours are {list(s.columns)}"
    if len(s) != 3:
        return "outlet_summary() should have 3 rows, one per outlet"
    r = client.get("/summary")
    if r.status_code != 200:
        return f"/summary gives {r.status_code}"
    page = r.get_data(as_text=True)
    if "<table" not in page or not all(o in page for o in ["SS2", "Bangsar", "Cheras"]):
        return "/summary should show a table with all three outlets"
    if 'href="/summary"' not in page:
        return "Add the Summary link to the menu in base.html"


def part_d(client):
    r = client.get("/api/summary")
    if r.status_code != 200:
        return f"/api/summary gives {r.status_code}"
    if not r.is_json:
        return "/api/summary should return JSON"
    data = r.get_json()
    if not isinstance(data, list) or len(data) != 3:
        return "/api/summary should be a list with 3 items, one per outlet"
    if set(data[0]) != {"outlet", "days", "total_cups", "median_cups", "max_cups"}:
        return "Each item needs the five column names from Part C"


def part_e(client):
    text = Path("answers.md").read_text(encoding="utf-8") if Path("answers.md").exists() else ""
    filled = [l for l in text.splitlines() if l.strip().startswith("-") and len(l.strip()) > 3]
    if len(filled) < 2:
        return "Fill in both answers in answers.md"


PARTS = [("Part A · base layout and two pages", part_a), ("Part B · /outlet/<name>", part_b),
         ("Part C · summary table", part_c), ("Part D · /api/summary", part_d), ("Part E · answers.md", part_e)]


def main():
    try:
        from app import app
    except Exception as e:
        print("app.py has a problem, so nothing can be checked yet:")
        print(f"   {type(e).__name__}: {e}")
        return
    app.testing = True
    client = app.test_client()
    for title, check in PARTS:
        try:
            problem = check(client)
        except Exception as e:
            problem = f"{type(e).__name__}: {e}"
        print(f"[ ] {title}: {problem}" if problem else f"[x] {title}: runs")


if __name__ == "__main__":
    main()
