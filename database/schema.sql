PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT NOT NULL UNIQUE COLLATE NOCASE,
    email         TEXT NOT NULL UNIQUE COLLATE NOCASE,
    password_hash TEXT NOT NULL,
    avatar        TEXT NOT NULL DEFAULT '🦊',
    theme         TEXT NOT NULL DEFAULT 'neon-night',
    xp            INTEGER NOT NULL DEFAULT 0,
    created_at    TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS games (
    slug        TEXT PRIMARY KEY,
    title       TEXT NOT NULL,
    description TEXT NOT NULL,
    emoji       TEXT NOT NULL,
    multiplayer INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS scores (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    game       TEXT NOT NULL REFERENCES games(slug),
    score      INTEGER NOT NULL,
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX IF NOT EXISTS idx_scores_game_score ON scores(game, score DESC);
CREATE INDEX IF NOT EXISTS idx_scores_user ON scores(user_id);

CREATE TABLE IF NOT EXISTS achievements (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    code        TEXT NOT NULL UNIQUE,
    title       TEXT NOT NULL,
    description TEXT NOT NULL,
    emoji       TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS user_achievements (
    user_id        INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    achievement_id INTEGER NOT NULL REFERENCES achievements(id) ON DELETE CASCADE,
    unlocked_at    TEXT NOT NULL DEFAULT (datetime('now')),
    PRIMARY KEY (user_id, achievement_id)
);

INSERT OR IGNORE INTO games (slug, title, description, emoji, multiplayer) VALUES
 ('crazy-race',       'Crazy Race',       'Dodge crates and cones, grab coins, race your friends in live rooms.', '🏎️', 1),
 ('dance-madness',    'Dance Madness',    'Watch the move sequence, then copy it before the beat drops.',        '🕺', 0),
 ('crazy-challenges', 'Crazy Challenges', 'Sixty seconds of quick-fire puzzles. Three mistakes and you are out.', '🤪', 0),
 ('battle-arena',     'Battle Arena',     'Attack, defend and charge up a special move to beat the arena bot.',   '⚔️', 0);

INSERT OR IGNORE INTO achievements (code, title, description, emoji) VALUES
 ('first_game', 'First Steps',  'Finish your first game.',                    '🎮'),
 ('score_500',  'High Roller',  'Score 500 or more in a single game.',        '💰'),
 ('score_2000', 'Legend',       'Score 2000 or more in a single game.',       '👑'),
 ('all_games',  'Explorer',     'Play all four games at least once.',         '🧭'),
 ('ten_games',  'Regular',      'Finish ten games.',                          '🔥');
