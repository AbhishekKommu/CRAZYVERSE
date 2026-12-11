from flask import Blueprint, jsonify, request

from backend.games import battle_arena, crazy_challenges, crazy_race, dance_madness
from backend.models.game import Game

game_bp = Blueprint("games", __name__, url_prefix="/api/games")


@game_bp.get("")
def list_games():
    return jsonify(games=Game.all())


@game_bp.get("/crazy-race/config")
def race_config():
    return jsonify(crazy_race.config())


@game_bp.get("/dance-madness/sequence")
def dance_sequence():
    level = request.args.get("level", 1, type=int)
    return jsonify(sequence=dance_madness.sequence(level), level=level)


@game_bp.get("/crazy-challenges/challenge")
def challenge():
    return jsonify(crazy_challenges.make_challenge())


@game_bp.post("/crazy-challenges/answer")
def answer():
    data = request.get_json(silent=True) or {}
    ok = crazy_challenges.check_answer(data.get("token", ""), data.get("answer", ""))
    return jsonify(correct=ok)


@game_bp.post("/battle-arena/turn")
def battle_turn():
    data = request.get_json(silent=True) or {}
    state = data.get("state") or battle_arena.new_state()
    try:
        result = battle_arena.resolve_turn(state, data.get("move"))
    except (ValueError, KeyError, TypeError):
        return jsonify(error="Invalid move or state."), 400
    return jsonify(result)


@game_bp.get("/battle-arena/new")
def battle_new():
    return jsonify(state=battle_arena.new_state(), max_hp=battle_arena.MAX_HP,
                   special_cost=battle_arena.SPECIAL_COST)
