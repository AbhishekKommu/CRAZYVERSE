from database import query


def top_players(game=None, limit=20):
    """Best score per player for one game, or total of best scores across games."""
    limit = max(1, min(int(limit), 100))
    if game:
        rows = query(
            "SELECT u.username, u.avatar, MAX(s.score) AS score "
            "FROM scores s JOIN users u ON u.id = s.user_id "
            "WHERE s.game = ? GROUP BY u.id ORDER BY score DESC, u.username LIMIT ?",
            (game, limit),
        )
    else:
        rows = query(
            "SELECT u.username, u.avatar, SUM(b.best) AS score FROM "
            "(SELECT user_id, game, MAX(score) AS best FROM scores GROUP BY user_id, game) b "
            "JOIN users u ON u.id = b.user_id GROUP BY u.id "
            "ORDER BY score DESC, u.username LIMIT ?",
            (limit,),
        )
    return [
        {"rank": i + 1, "username": r["username"], "avatar": r["avatar"], "score": r["score"]}
        for i, r in enumerate(rows)
    ]
