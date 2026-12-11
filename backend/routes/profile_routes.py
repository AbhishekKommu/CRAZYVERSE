from flask import Blueprint, current_app, jsonify, request

from backend.models.achievement import Achievement
from backend.models.score import Score
from backend.models.user import User
from backend.services.auth_service import login_required

profile_bp = Blueprint("profile", __name__, url_prefix="/api/profile")

AVATARS = ["🦊", "🐼", "🐸", "🦄", "🐙", "🐯", "🦖", "🤖", "👽", "🐧", "🦉", "🐲"]


@profile_bp.get("/me")
@login_required
def get_profile(user):
    return jsonify(
        user=User.public(user),
        bests=Score.bests(user["id"]),
        recent=Score.recent(user["id"], 8),
        games_played=Score.count(user["id"]),
        achievements=Achievement.for_user(user["id"]),
        avatars=AVATARS,
    )


@profile_bp.put("/me")
@login_required
def update_profile(user):
    data = request.get_json(silent=True) or {}
    avatar, theme = data.get("avatar"), data.get("theme")
    if avatar is not None and avatar not in AVATARS:
        return jsonify(error="Pick one of the available avatars."), 400
    if theme is not None and theme not in current_app.config["THEMES"]:
        return jsonify(error="Unknown theme."), 400
    User.update_profile(user["id"], avatar=avatar, theme=theme)
    return jsonify(user=User.public(User.by_id(user["id"])))
