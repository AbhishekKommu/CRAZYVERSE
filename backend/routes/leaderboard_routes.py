from flask import Blueprint, jsonify, request

from backend.models.game import Game
from backend.services.leaderboard_service import top_players

leaderboard_bp = Blueprint("leaderboard", __name__, url_prefix="/api/leaderboard")


@leaderboard_bp.get("")
def leaderboard():
    game = request.args.get("game") or None
    if game and Game.get(game) is None:
        return jsonify(error="Unknown game."), 404
    limit = request.args.get("limit", 20, type=int)
    return jsonify(game=game, players=top_players(game, limit))
