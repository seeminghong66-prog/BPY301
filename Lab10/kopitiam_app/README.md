# Lab Exercise 9 · The kopitiam web app

**BPY301 · Day 8 · Due Fri 18 Dec, 2:30 pm on Teams · Marked out of 10 · AI level 1**

The full instructions are in **BPY301_Lab_Exercise_9.pdf** on Teams. This is a short copy.

Your manager wants to see the Lab 8 kopitiam results in a browser, not in a notebook.
Build a small Flask app with four kinds of page and one JSON endpoint.

The data is `data/kopitiam_clean.csv`: the Lab 8 file **after** cleaning.
Each row is one day at one outlet: `date`, `outlet`, `temp_c`, `promo`, `cups`.

## Start

```
cd kopitiam_app
uv run flask --app app run --debug
```

Open http://127.0.0.1:5000. **Not Found** at first is normal: there are no routes yet.

## Part A · Base layout and two pages (2 marks)

- `templates/base.html` with a menu (`<nav>`) linking **Home**, **Summary** and **About**, and `style.css` linked.
- `templates/home.html` and `templates/about.html`, both extending `base.html`.
- Routes for `/` and `/about`. The About page says where the data comes from and who made the app.

## Part B · One page per outlet (2 marks)

A route for `/outlet/<name>` that shows `templates/outlet.html`.

- For **SS2**, **Bangsar** or **Cheras**: the outlet's name, its **median** cups per day, and its **best day** (the date with the most cups, and how many).
- For any other name, for example `/outlet/Ipoh`: the page says **No outlet called Ipoh**.

## Part C · Summary table (3 marks)

1. Finish `outlet_summary()` in `app.py`. It returns a DataFrame with exactly these columns, one row per outlet, sorted by `total_cups`, biggest first:

| Column | Meaning |
|---|---|
| `outlet` | the outlet name |
| `days` | how many days have a cups value |
| `total_cups` | all cups sold |
| `median_cups` | cups on a typical day |
| `max_cups` | cups on the best day |

2. A route for `/summary` that shows the table in `templates/summary.html`, built with a Jinja `{% for %}` loop, numbers with commas.
3. Under the table, write **one insight sentence**.

## Part D · JSON endpoint (2 marks)

A route for `/api/summary` that returns `outlet_summary()` as JSON: a list with one item per outlet, using the five column names from Part C.

## Part E · Answers (1 mark)

Fill in `answers.md`: your AI-use record, and one decision your manager could make from `/summary`.

## Before you submit

1. In a second terminal, inside `kopitiam_app`: `uv run python check_lab9.py`. Fix anything it reports.
2. Stop the app (Ctrl + C), start it again and click every link once.
3. Zip the whole **kopitiam_app** folder and submit it on Teams before Friday 2:30 pm.

**AI level 1:** AI may explain an error message only. It may not write your code. Record each use in `answers.md`.
