from database import execute, query


class Achievement:
    @staticmethod
    def unlock(user_id, code):
        """Unlock an achievement. Returns its details if newly unlocked, else None."""
        ach = query("SELECT * FROM achievements WHERE code = ?", (code,), one=True)
        if ach is None:
            return None
        have = query(
            "SELECT 1 FROM user_achievements WHERE user_id = ? AND achievement_id = ?",
            (user_id, ach["id"]),
            one=True,
        )
        if have:
            return None
        execute(
            "INSERT INTO user_achievements (user_id, achievement_id) VALUES (?, ?)",
            (user_id, ach["id"]),
        )
        return {k: ach[k] for k in ("code", "title", "description", "emoji")}

    @staticmethod
    def for_user(user_id):
        rows = query(
            "SELECT a.code, a.title, a.description, a.emoji, "
            "       ua.unlocked_at AS unlocked_at "
            "FROM achievements a "
            "LEFT JOIN user_achievements ua "
            "  ON ua.achievement_id = a.id AND ua.user_id = ? "
            "ORDER BY a.id",
            (user_id,),
        )
        return [dict(r) for r in rows]
