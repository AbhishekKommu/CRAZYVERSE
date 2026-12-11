"""In-memory player used inside multiplayer rooms (not stored in the database)."""
from dataclasses import dataclass


@dataclass
class Player:
    sid: str
    name: str
    avatar: str = "🦊"
    score: int = 0
    finished: bool = False

    def to_dict(self, host_sid=None):
        return {
            "sid": self.sid,
            "name": self.name,
            "avatar": self.avatar,
            "score": self.score,
            "finished": self.finished,
            "host": self.sid == host_sid,
        }
