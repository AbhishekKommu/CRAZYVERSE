from database import query


class Game:
    @staticmethod
    def all():
        return [dict(r) for r in query("SELECT * FROM games ORDER BY rowid")]

    @staticmethod
    def get(slug):
        row = query("SELECT * FROM games WHERE slug = ?", (slug,), one=True)
        return dict(row) if row else None

    @staticmethod
    def slugs():
        return [r["slug"] for r in query("SELECT slug FROM games")]
