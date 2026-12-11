# CRAZYVERSE: Project Overview

CRAZYVERSE is a browser game hub with four games, accounts, XP, achievements, a leaderboard and five animated themes.

## Games
| Game | What you do | Backend role |
|------|-------------|--------------|
| Crazy Race | Dodge cones and crates, grab coins. Multiplayer rooms show live scores. | Serves tuning/seed, validates score, Socket.IO rooms |
| Dance Madness | Watch an arrow sequence and repeat it. | Generates the sequence per level |
| Crazy Challenges | 60 seconds of math, sequence, colour and word puzzles. | Issues signed challenges and checks answers |
| Battle Arena | Turn-based duel against a bot. | Resolves every turn server-side |

## Themes
Neon Night, Candy Sunset, Jungle Pop, Ocean Rush and Galaxy Dream. Each one swaps the colour tokens and the animated background layer (grid floor, striped sun, drifting leaves, waves, twinkling stars). The choice is stored in the browser and in the player's profile.

## Architecture
- `app.py` builds the Flask app, serves `frontend/` as static files and mounts Flask-SocketIO.
- `backend/routes` hold the REST API, `backend/services` the business rules, `backend/models` the SQLite queries, `backend/games` the game rules and `backend/sockets` the multiplayer rooms.
- `database/schema.sql` defines the tables and seeds games and achievements. `database.py` applies it on start-up.
- XP: one XP per 10 points scored. A level is 100 XP.
