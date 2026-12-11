# Installation

## Run locally
```bash
cd CRAZYVERSE
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open http://localhost:5000.

The SQLite database is created from `database/schema.sql` the first time the app starts.

## Run the tests
```bash
python -m pytest tests
```

## Environment variables
| Name | Default | Purpose |
|------|---------|---------|
| `SECRET_KEY` | `dev-secret-change-me` | Signs sessions and challenge tokens. Set a long random value in production. |
| `DATABASE_PATH` | `database/crazyverse.db` | Where the SQLite file lives. |
| `PORT` | `5000` | Server port. |
| `FLASK_DEBUG` | `0` | Set to `1` for debug mode. |

## Deploy to Render
1. Push the project to GitHub.
2. In Render choose New > Blueprint and select the repo. `render.yaml` sets the build and start commands.
3. Render's free disk is temporary, so accounts reset on each deploy. Attach a disk and set `DATABASE_PATH` to it, or move to a hosted database, to keep data.
