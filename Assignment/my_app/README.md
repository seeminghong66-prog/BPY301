# Assignment 2 starter: my_app

1. Unzip this into your **bpy301** folder. You get `bpy301\my_app`.
2. Copy your own `a1_analysis_ready.csv` from Assignment 1 into `my_app\data`.
3. In the VS Code terminal:

```
cd my_app
uv run flask --app app run --debug
```

4. Open http://127.0.0.1:5000. You see **TODO: the home page**. That means it works.

## What is already done

| File | What it does |
|---|---|
| `app.py` | Loads your CSV into SQLite (table `births`) when the app starts. Has a `query()` helper and an empty route for every page, each marked TODO. |
| `templates/base.html` | The menu (Home, Summary, State, About) and the link to `style.css`. |
| `static/style.css` | The look. Change the colours if you like. |

## What you do

Replace each TODO with your own code, and make the other templates
(`home.html`, `about.html`, `summary.html`, `state.html`, `404.html`), each extending `base.html`.
The full list is in the Assignment 2 brief.

Before you submit, copy `pyproject.toml` and `uv.lock` from your bpy301 folder into `my_app`.
