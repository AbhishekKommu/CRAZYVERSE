from flask import request
from flask_socketio import emit, join_room, leave_room

from backend import socketio
from backend.sockets.connection import display_name
from backend.sockets.game_rooms import RoomError, manager


def _broadcast(code):
    snap = manager.snapshot(code)
    if snap:
        socketio.emit("room_update", snap, to=code)


@socketio.on("room_create")
def room_create(data):
    data = data or {}
    code = manager.create(request.sid, data.get("game", "crazy-race"),
                          display_name(data.get("name")), data.get("avatar", "🦊"))
    join_room(code)
    _broadcast(code)


@socketio.on("room_join")
def room_join(data):
    data = data or {}
    try:
        code = manager.join(request.sid, data.get("code"),
                            display_name(data.get("name")), data.get("avatar", "🦊"))
    except RoomError as err:
        emit("room_error", {"message": str(err)})
        return
    join_room(code)
    _broadcast(code)


@socketio.on("room_leave")
def room_leave():
    room = manager.room_of(request.sid)
    if room is None:
        return
    code = room["code"]
    leave_room(code)
    remaining = manager.leave(request.sid)
    emit("room_left", {})
    if remaining:
        _broadcast(remaining)


@socketio.on("room_start")
def room_start():
    try:
        code = manager.start(request.sid)
    except RoomError as err:
        emit("room_error", {"message": str(err)})
        return
    socketio.emit("game_start", {"code": code}, to=code)
    _broadcast(code)
