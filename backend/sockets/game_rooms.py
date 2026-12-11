"""In-memory room manager for multiplayer games."""
import random
import string

from backend.models.player import Player

MAX_PLAYERS = 6


class RoomError(Exception):
    pass


class RoomManager:
    def __init__(self):
        self.rooms = {}
        self.sid_to_room = {}

    def _new_code(self):
        while True:
            code = "".join(random.choices(string.ascii_uppercase, k=4))
            if code not in self.rooms:
                return code

    def create(self, sid, game, name, avatar):
        self.leave(sid)
        code = self._new_code()
        self.rooms[code] = {
            "code": code, "game": game, "host": sid, "started": False,
            "players": {sid: Player(sid, name, avatar)},
        }
        self.sid_to_room[sid] = code
        return code

    def join(self, sid, code, name, avatar):
        room = self.rooms.get((code or "").upper())
        if room is None:
            raise RoomError("Room not found.")
        if room["started"]:
            raise RoomError("That race already started.")
        if len(room["players"]) >= MAX_PLAYERS:
            raise RoomError("Room is full.")
        self.leave(sid)
        room["players"][sid] = Player(sid, name, avatar)
        self.sid_to_room[sid] = room["code"]
        return room["code"]

    def leave(self, sid):
        """Remove a player. Returns the room code if the room still exists."""
        code = self.sid_to_room.pop(sid, None)
        room = self.rooms.get(code)
        if room is None:
            return None
        room["players"].pop(sid, None)
        if not room["players"]:
            del self.rooms[code]
            return None
        if room["host"] == sid:
            room["host"] = next(iter(room["players"]))
        return code

    def room_of(self, sid):
        return self.rooms.get(self.sid_to_room.get(sid))

    def start(self, sid):
        room = self.room_of(sid)
        if room is None or room["host"] != sid:
            raise RoomError("Only the host can start the game.")
        room["started"] = True
        for p in room["players"].values():
            p.score, p.finished = 0, False
        return room["code"]

    def set_score(self, sid, score, finished=False):
        room = self.room_of(sid)
        if room is None:
            return None
        player = room["players"][sid]
        player.score = max(0, int(score))
        player.finished = player.finished or finished
        if room["started"] and all(p.finished for p in room["players"].values()):
            room["started"] = False
        return room["code"]

    def snapshot(self, code):
        room = self.rooms.get(code)
        if room is None:
            return None
        return {
            "code": code, "game": room["game"], "started": room["started"],
            "players": sorted(
                (p.to_dict(room["host"]) for p in room["players"].values()),
                key=lambda p: -p["score"],
            ),
        }


manager = RoomManager()
