# API Documentation

All endpoints return JSON. Sessions use a cookie set by login or register.

## Auth
| Method | Path | Body | Notes |
|--------|------|------|-------|
| POST | `/api/auth/register` | `username, email, password` | 201 and logs you in |
| POST | `/api/auth/login` | `identifier, password` | identifier is username or email |
| POST | `/api/auth/logout` | none | |
| GET | `/api/auth/me` | none | `{user: null}` when logged out |

## Games
| Method | Path | Notes |
|--------|------|-------|
| GET | `/api/games` | List of games |
| GET | `/api/games/crazy-race/config` | Seed and speed tuning |
| GET | `/api/games/dance-madness/sequence?level=N` | Arrow sequence, longer each level |
| GET | `/api/games/crazy-challenges/challenge` | `prompt, options, token` |
| POST | `/api/games/crazy-challenges/answer` | `{token, answer}` returns `{correct}` (token valid 30 s) |
| GET | `/api/games/battle-arena/new` | Fresh battle state |
| POST | `/api/games/battle-arena/turn` | `{state, move}` where move is attack, defend, charge or special |

## Scores, profile, leaderboard
| Method | Path | Notes |
|--------|------|-------|
| POST | `/api/scores` | Login required. `{game, score}` returns best, XP, level and new achievements |
| GET | `/api/scores/me` | Login required. Recent scores and bests |
| GET | `/api/profile/me` | Login required. Stats, achievements, avatars |
| PUT | `/api/profile/me` | Login required. `{avatar?, theme?}` |
| GET | `/api/leaderboard?game=slug&limit=20` | Omit `game` for the overall board |

## Socket.IO events (Crazy Race rooms)
Client to server: `room_create {game, name, avatar}`, `room_join {code, name, avatar}`, `room_leave`, `room_start`, `score_update {score}`, `player_finish {score}`, `emote {emoji}`.

Server to client: `room_update` (full room snapshot), `room_left`, `room_error {message}`, `game_start`, `emote {name, emoji}`.
