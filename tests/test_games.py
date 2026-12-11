import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pytest
from app import create_app
from config import TestConfig


@pytest.fixture()
def client():
    fd, path = tempfile.mkstemp(suffix=".db")
    os.close(fd)

    class Cfg(TestConfig):
        DATABASE_PATH = path

    app = create_app(Cfg)
    with app.test_client() as c:
        yield c
    os.remove(path)


def signup(client, name="tester"):
    return client.post("/api/auth/register", json={
        "username": name, "email": f"{name}@example.com", "password": "secret123"})


from backend.games import battle_arena


def test_game_list(client):
    games = client.get("/api/games").get_json()["games"]
    assert {g["slug"] for g in games} == {
        "crazy-race", "dance-madness", "crazy-challenges", "battle-arena"}


def test_dance_sequence_grows(client):
    short = client.get("/api/games/dance-madness/sequence?level=1").get_json()["sequence"]
    longer = client.get("/api/games/dance-madness/sequence?level=5").get_json()["sequence"]
    assert len(longer) > len(short)


def test_challenge_signed_answer(client):
    ch = client.get("/api/games/crazy-challenges/challenge").get_json()
    assert len(ch["options"]) >= 2
    results = [client.post("/api/games/crazy-challenges/answer",
                           json={"token": ch["token"], "answer": o}).get_json()["correct"]
               for o in ch["options"]]
    assert results.count(True) == 1


def test_battle_turn(client):
    res = client.post("/api/games/battle-arena/turn", json={
        "state": battle_arena.new_state(), "move": "attack"}).get_json()
    assert res["state"]["bot_hp"] < 100 or res["bot_move"] in ("defend", "charge")
    bad = client.post("/api/games/battle-arena/turn", json={"move": "dance"})
    assert bad.status_code == 400


def test_special_needs_energy():
    res = battle_arena.resolve_turn(battle_arena.new_state(), "special", bot_choice="defend")
    assert res["player_move"] == "charge"
