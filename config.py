"""Central configuration for CRAZYVERSE."""
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-change-me")
    DATABASE_PATH = os.environ.get(
        "DATABASE_PATH", os.path.join(BASE_DIR, "database", "crazyverse.db")
    )
    SCHEMA_PATH = os.path.join(BASE_DIR, "database", "schema.sql")
    FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_HTTPONLY = True
    DEBUG = os.environ.get("FLASK_DEBUG", "0") == "1"
    PORT = int(os.environ.get("PORT", 5000))
    THEMES = [
        "neon-night", "candy-sunset", "jungle-pop", "ocean-rush", "galaxy-dream",
        "lava-rush", "arctic-frost", "cyber-matrix", "cherry-blossom",
        "desert-mirage", "retro-arcade", "storm-night",
    ]

class TestConfig(Config):
    TESTING = True
    SECRET_KEY = "test-secret"
