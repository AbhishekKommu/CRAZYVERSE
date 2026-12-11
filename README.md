# CRAZYVERSE 🎮

A game hub with four games, accounts, XP, achievements, a leaderboard, live multiplayer race rooms and five animated themes.

**Games:** Crazy Race · Dance Madness · Crazy Challenges · Battle Arena
**Themes:** Neon Night · Candy Sunset · Jungle Pop · Ocean Rush · Galaxy Dream

## Tech stack
- Frontend: HTML, CSS, vanilla JavaScript, Canvas
- Backend: Python, Flask, Flask-SocketIO
- Database: SQLite
- Tests: pytest

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open http://localhost:5000, create an account and play.

## Tests
```bash
python -m pytest tests
```

## Project structure
```
CRAZYVERSE/
├── app.py  config.py  database.py  render.yaml  requirements.txt
├── frontend/   pages, css/, js/ (multiplayer/, racing/), games/, assets/
├── backend/    routes/, models/, games/, sockets/, services/
├── database/   schema.sql, crazyverse.db
├── tests/      test_auth.py, test_games.py, test_scores.py
└── docs/       project_overview.md, installation.md, api_documentation.md
```

## Deploy
Push to GitHub and create a Render Blueprint from this repo (`render.yaml` is included). See `docs/installation.md`.

## Docs
- [Project overview](docs/project_overview.md)
- [Installation](docs/installation.md)
- [API documentation](docs/api_documentation.md)

## Assets
Drop your own images, sounds, music and 3D models into `frontend/assets/`. The current look uses CSS and canvas only, so the game runs without any asset files.
