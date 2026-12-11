"""CRAZYVERSE backend package."""
from flask_socketio import SocketIO

socketio = SocketIO()


def register_blueprints(app):
    from backend.routes.auth_routes import auth_bp
    from backend.routes.game_routes import game_bp
    from backend.routes.score_routes import score_bp
    from backend.routes.profile_routes import profile_bp
    from backend.routes.leaderboard_routes import leaderboard_bp

    for bp in (auth_bp, game_bp, score_bp, profile_bp, leaderboard_bp):
        app.register_blueprint(bp)


def register_sockets():
    # Importing the modules registers their @socketio.on handlers.
    from backend.sockets import connection, multiplayer, game_events  # noqa: F401
