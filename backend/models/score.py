from database import execute, query


class Score:
    @staticmethod
    def add(user_id, game, score):
        return execute(
            "INSERT INTO scores (user_id, game, score) VALUES (?, ?, ?)",
            (user_id, game, score),
        )

    @staticmethod
    def best(user_id, game):
        row = query(
            "SELECT MAX(score) AS best FROM scores WHERE user_id = ? AND game = ?",
            (user_id, game),
            one=True,
        )
        return row["best"] or 0

    @staticmethod
    def count(user_id):
        return query("SELECT COUNT(*) AS n FROM scores WHERE user_id = ?", (user_id,), one=True)["n"]

    @staticmethod
    def games_played(user_id):
        rows = query("SELECT DISTINCT game FROM scores WHERE user_id = ?", (user_id,))
        return {r["game"] for r in rows}

    @staticmethod
    def recent(user_id, limit=10):
        rows = query(
            "SELECT game, score, created_at FROM scores WHERE user_id = ? "
            "ORDER BY id DESC LIMIT ?",
            (user_id, limit),
        )
        return [dict(r) for r in rows]

    @staticmethod
    def bests(user_id):
        rows = query(
            "SELECT game, MAX(score) AS best, COUNT(*) AS plays FROM scores "
            "WHERE user_id = ? GROUP BY game",
            (user_id,),
        )
        return {r["game"]: {"best": r["best"], "plays": r["plays"]} for r in rows}
