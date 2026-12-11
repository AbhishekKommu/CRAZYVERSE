from flask import Blueprint, jsonify, request

from backend.models.score import Score
from backend.services.auth_service import login_required
from backend.services.score_service import submit_score

score_bp = Blueprint("scores", __name__, url_prefix="/api/scores")


@score_bp.post("")
@login_required
def post_score(user):
    data = request.get_json(silent=True) or {}
    result, error = submit_score(user, data.get("game"), data.get("score"))
    if error:
        return jsonify(error=error), 400
    return jsonify(result), 201


@score_bp.get("/me")
@login_required
def my_scores(user):
    return jsonify(recent=Score.recent(user["id"], 20), bests=Score.bests(user["id"]))
