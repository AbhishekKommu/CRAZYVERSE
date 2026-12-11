from database import execute, query

XP_PER_LEVEL = 100


class User:
    @staticmethod
    def create(username, email, password_hash):
        return execute(
            "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
            (username, email, password_hash),
        )

    @staticmethod
    def by_id(user_id):
        return query("SELECT * FROM users WHERE id = ?", (user_id,), one=True)

    @staticmethod
    def by_username(username):
        return query("SELECT * FROM users WHERE username = ?", (username,), one=True)

    @staticmethod
    def by_email(email):
        return query("SELECT * FROM users WHERE email = ?", (email,), one=True)

    @staticmethod
    def add_xp(user_id, amount):
        execute("UPDATE users SET xp = xp + ? WHERE id = ?", (amount, user_id))

    @staticmethod
    def update_profile(user_id, avatar=None, theme=None):
        if avatar is not None:
            execute("UPDATE users SET avatar = ? WHERE id = ?", (avatar, user_id))
        if theme is not None:
            execute("UPDATE users SET theme = ? WHERE id = ?", (theme, user_id))

    @staticmethod
    def public(row):
        if row is None:
            return None
        xp = row["xp"]
        return {
            "id": row["id"],
            "username": row["username"],
            "email": row["email"],
            "avatar": row["avatar"],
            "theme": row["theme"],
            "xp": xp,
            "level": 1 + xp // XP_PER_LEVEL,
            "xp_into_level": xp % XP_PER_LEVEL,
            "xp_per_level": XP_PER_LEVEL,
            "created_at": row["created_at"],
        }
