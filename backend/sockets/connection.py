from flask import request, session
from flask_socketio import emit, leave_room

from backend import socketio
from backend.sockets.game_rooms import manager


def display_name(fallback=None):
    name = session.get("username") or (fallback or "").strip()[:20]
    return name or f"Guest-{request.sid[:4]}"


@socketio.on("connect")
def on_connect():
    emit("connected", {"sid": request.sid})


@socketio.on("disconnect")
def on_disconnect():
    room = manager.room_of(request.sid)
    code = room["code"] if room else None
    remaining = manager.leave(request.sid)
    if code:
        leave_room(code)
        if remaining:
            socketio.emit("room_update", manager.snapshot(remaining), to=remaining)
