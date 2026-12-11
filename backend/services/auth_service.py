import re
from functools import wraps

from flask import jsonify, session
from werkzeug.security import check_password_hash, generate_password_hash

from backend.models.user import User

USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{3,20}$")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def register_user(username, email, password):
    username = (username or "").strip()
    email = (email or "").strip().lower()
    password = password or ""
    if not USERNAME_RE.match(username):
        return None, "Username must be 3-20 letters, numbers or underscores."
    if not EMAIL_RE.match(email):
        return None, "Enter a valid email address."
    if len(password) < 6:
        return None, "Password must be at least 6 characters."
    if User.by_username(username):
        return None, "That username is taken."
    if User.by_email(email):
        return None, "That email is already registered."
    user_id = User.create(username, email, generate_password_hash(password))
    return User.by_id(user_id), None


def authenticate(identifier, password):
    identifier = (identifier or "").strip()
    row = User.by_username(identifier) or User.by_email(identifier.lower())
    if row and check_password_hash(row["password_hash"], password or ""):
        return row
    return None


def current_user():
    user_id = session.get("user_id")
    return User.by_id(user_id) if user_id else None


def login_required(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        user = current_user()
        if user is None:
            return jsonify(error="Please log in first."), 401
        return view(user, *args, **kwargs)

    return wrapper
