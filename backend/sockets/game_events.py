from flask import request
from flask_socketio import emit

from backend import socketio
from backend.sockets.game_rooms import manager


@socketio.on("score_update")
def score_update(data):
    code = manager.set_score(request.sid, (data or {}).get("score", 0))
    if code:
        socketio.emit("room_update", manager.snapshot(code), to=code)


@socketio.on("player_finish")
def player_finish(data):
    code = manager.set_score(request.sid, (data or {}).get("score", 0), finished=True)
    if code:
        socketio.emit("room_update", manager.snapshot(code), to=code)


@socketio.on("emote")
def emote(data):
    room = manager.room_of(request.sid)
    if room is None:
        return
    emoji = str((data or {}).get("emoji", "🎉"))[:4]
    player = room["players"][request.sid]
    socketio.emit("emote", {"name": player.name, "emoji": emoji}, to=room["code"])
