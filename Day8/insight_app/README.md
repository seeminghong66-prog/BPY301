# BPY301 · Day 8 — Flask Foundations

**Your analysis on the web.** Today you put your Python results in a web page that anyone can open in a browser.

**AI level today: 1** (AI may explain an error message only).

How this workbook works:

- **Worked examples:** type them in yourself. Typing teaches more than copying.
- **Drills:** you write the code. Then run the check script to see if it is correct.
- Read one step, do it, check it in the browser. Then move on.

---

## 0. Before you start

1. Unzip **m9_starter.zip** into your **bpy301** folder. You now have a folder called **insight_app**.
2. Open your **bpy301** folder in VS Code.
3. Open a terminal in VS Code (**Terminal → New Terminal**) and go into the app folder:

```
cd insight_app
```

What is inside:

| File or folder | What it is |
|---|---|
| `app.py` | your Flask app (3 lines of Flask to start) |
| `cleaning.py` | `clean_data()`: the Day 5 cleaning steps, as one function |
| `data/hies_messy.csv` | the messy HIES file from Day 5 |
| `static/style.css` | the look of your pages |
| `templates/` | empty for now: your HTML pages go here |
| `check_m9.py` | checks your drills |

---

## 1. Run your first app

Open `app.py`. It already has this:

```python
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Hello from Flask!</h1>"
```

Start it:

```
uv run flask --app app run --debug
```

Open **http://127.0.0.1:5000** in your browser. You should see **Hello from Flask!**

- Change the message in `app.py`, save, and refresh the browser. The page changes: debug mode reloads your code for you.
- To stop the app: click the terminal and press **Ctrl + C**.
- Leave the app running while you work. Open a **second terminal** (the **+** button) for other commands.

**Address already in use?** Another app is using port 5000. Use another port:

```
uv run flask --app app run --debug --port 5001
```

---

## 2. Routes

A **route** links a web address to a Python function. The function returns what the browser shows.

**Worked example.** Add these two routes under `home()` in `app.py`:

```python
@app.route("/about")
def about():
    return "<h1>About</h1><p>Household income in Malaysia, 2024.</p>"


@app.route("/hello/<name>")
def hello(name):
    return f"<h1>Hello, {name}!</h1>"
```

Try **/about** and **/hello/Aina** (then your own name) in the browser.

`<name>` is a **variable part**: whatever is typed there arrives in the function as `name`.
`<int:n>` only accepts whole numbers and gives you an `int`, ready for maths.

### Drill 1 · /square/<int:n>

Add a route so that **/square/7** shows **7 squared is 49**.
**/square/abc** should give *Not Found*.

### Drill 2 · /add/<int:a>/<int:b>

Add a route with **two** variable parts so that **/add/3/4** shows **3 + 4 = 7**.

### Check

In your second terminal (inside `insight_app`):

```
uv run python check_m9.py
```

Drills 1 and 2 should say **correct!** The others say *not yet*: you build them next.

---

## 3. Templates

Writing HTML inside Python strings gets messy fast. A **template** is an HTML file in the `templates/` folder.
`render_template()` fills it in and sends it to the browser.

Templates also keep you safe: anything a user types is shown as **text**, never run as HTML.

### Worked example · base.html

Every page shares one layout: the menu and the CSS. Make **templates/base.html**:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>{% block title %}Household Income{% endblock %}</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
    <nav>
        <a href="{{ url_for('home') }}">Home</a>
        <a href="{{ url_for('about') }}">About</a>
    </nav>
    <main>
        {% block content %}{% endblock %}
    </main>
</body>
</html>
```

- `{% block content %}{% endblock %}` is a **gap**. Each page fills it with its own content.
- `url_for('home')` builds the link to the `home()` function, so links never break.
- `url_for('static', filename='style.css')` links the CSS in `static/`.

### Worked example · a child page

Make **templates/index.html**:

```html
{% extends "base.html" %}

{% block content %}
<h1>Household Income in Malaysia</h1>
<p>What families earn, spend and have left, by state.</p>
{% endblock %}
```

Then change `home()` in `app.py` to use it. Add `render_template` to the first line:

```python
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")
```

Refresh the browser: red menu, new heading.

### Drill 3 · About page

1. Make **templates/about.html** that extends `base.html`, with a heading, the data source and your name.
2. Change `about()` so it uses `render_template("about.html")`.
3. Optional: make **templates/hello.html** too, and pass the name in: `render_template("hello.html", name=name)`. In the template, write `{{ name }}`.
4. Click between **Home** and **About** in the menu. Then run the check script.

### If you see TemplateNotFound

Check, in this order:

1. The folder is called **templates** (with an **s**), inside `insight_app`, next to `app.py`.
2. The file name in `render_template("...")` matches the file exactly, including `.html`.
3. You started the app from inside `insight_app`.

---

## 4. Data in pages

The app loads the data **once**, when it starts. Change the top of `app.py` to this:

```python
from flask import Flask, render_template
from cleaning import clean_data

app = Flask(__name__)

df = clean_data("data/hies_messy.csv")   # runs once, when the app starts
```

### Worked example · a summary table

This function builds the table: 2024 only, mean income, mean spending and what is left, by state.

```python
def summary_table():
    """2024 only: mean income, mean spending and what is left, by state."""
    latest = df[df["date"].dt.year == 2024].copy()
    latest["left_over"] = latest["income_mean"] - latest["expenditure_mean"]
    cols = ["state", "income_mean", "expenditure_mean", "left_over"]
    return latest[cols].sort_values("left_over", ascending=False)
```

The quick way: pandas makes the HTML for you with `to_html()`.

```python
@app.route("/summary")
def summary():
    table = summary_table()
    html_table = table.to_html(index=False)
    return render_template("summary.html", table=html_table)
```

**templates/summary.html**:

```html
{% extends "base.html" %}

{% block title %}Summary{% endblock %}

{% block content %}
<h1>2024: money left each month</h1>
{{ table | safe }}
{% endblock %}
```

`| safe` tells Jinja: this is HTML I made myself, show it as HTML.

### Drill 4 · A nicer table with a loop

Change the summary page so it uses a Jinja `{% for %}` loop instead of `to_html()`.

1. In `summary()`, turn the table into a list of rows: `rows = summary_table().to_dict("records")`, and pass `rows=rows` to the template.
2. In `summary.html`, build a `<table>` with a header row, then `{% for row in rows %}` ... `{% endfor %}` with one `<tr>` per state.
3. Format money with commas: `{{ "{:,.0f}".format(row.left_over) }}`.
4. Add a **Summary** link to the menu in `base.html`: `url_for('summary')`.

### Worked example · one page per state

One route, many pages: `/state/Selangor`, `/state/Johor` and so on. `{% if %}` in the template shows one part or the other.

```python
@app.route("/state/<name>")
def state(name):
    table = summary_table()
    rows = table[table["state"] == name]   # keep one state
    if len(rows) == 0:                     # no match
        return render_template("state.html", name=name, found=False)
    row = rows.iloc[0]                     # the one matching row
    return render_template("state.html", name=name, found=True,
                           left=row["left_over"])
```

**templates/state.html**:

```html
{% extends "base.html" %}

{% block content %}
{% if found %}
<h1>{{ name }}</h1>
<p>Money left each month: RM {{ "{:,.0f}".format(left) }}</p>
{% else %}
<h1>No state called {{ name }}</h1>
{% endif %}
{% endblock %}
```

Try **/state/Selangor**, then **/state/Ipoh** and **/state/selangor** (small s). The match is exact.

### Your turn · your own table

Copy your Assignment 1 `clean_data()` and data into the app. Add a route **/my-table** that shows one of your Assignment 1 summary tables.

---

## 5. JSON for other programs

A web page is for people. **JSON** is for programs: another app or a dashboard reads it, the way your code read the data.gov.my API on Day 4.

Add `jsonify` to the first line of `app.py`:

```python
from flask import Flask, render_template, jsonify
```

### Drill 5 · /api/summary

Add a route **/api/summary** that returns the summary table as JSON.

- Turn the table into a list of rows with `.to_dict("records")`.
- Return it with `jsonify(...)`.
- Open **http://127.0.0.1:5000/api/summary** in your browser.

Run the check script: all five drills should say **correct!**

---

## 6. Assignment 2 · start your skeleton

Make a new folder for your Assignment 2 app, next to `insight_app`, with the same layout:

```
my_app/
    app.py
    cleaning.py        your clean_data() from Assignment 1
    data/              your Assignment 1 data
    static/style.css
    templates/base.html
    templates/index.html
    templates/summary.html
```

Milestone for today: **base template, a summary page with your own data, and /api/summary**.

---

## Before Day 9 (Fri 18 Dec, 2:30 pm)

- Finish and submit **Lab Exercise 9** (the kopitiam web app).
- Get your Assignment 2 skeleton running.
- Optional reading: *The Flask Mega-Tutorial*, chapters 1 and 2.
