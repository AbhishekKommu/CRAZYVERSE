from flask import Blueprint, jsonify, request, session

from backend.models.user import User
from backend.services.auth_service import authenticate, current_user, register_user

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


@auth_bp.post("/register")
def register():
    data = request.get_json(silent=True) or {}
    user, error = register_user(data.get("username"), data.get("email"), data.get("password"))
    if error:
        return jsonify(error=error), 400
    session.clear()
    session["user_id"] = user["id"]
    session["username"] = user["username"]
    return jsonify(user=User.public(user)), 201


@auth_bp.post("/login")
def login():
    data = request.get_json(silent=True) or {}
    user = authenticate(data.get("identifier") or data.get("username"), data.get("password"))
    if user is None:
        return jsonify(error="Wrong username or password."), 401
    session.clear()
    session["user_id"] = user["id"]
    session["username"] = user["username"]
    return jsonify(user=User.public(user))


@auth_bp.post("/logout")
def logout():
    session.clear()
    return jsonify(ok=True)


@auth_bp.get("/me")
def me():
    return jsonify(user=User.public(current_user()))
