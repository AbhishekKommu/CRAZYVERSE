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


def test_scores_require_login(client):
    res = client.post("/api/scores", json={"game": "crazy-race", "score": 100})
    assert res.status_code == 401


def test_submit_and_achievements(client):
    signup(client)
    res = client.post("/api/scores", json={"game": "crazy-race", "score": 600})
    data = res.get_json()
    assert res.status_code == 201
    assert data["new_best"] is True
    codes = {a["code"] for a in data["achievements"]}
    assert {"first_game", "score_500"} <= codes


def test_invalid_scores_rejected(client):
    signup(client)
    assert client.post("/api/scores", json={"game": "nope", "score": 5}).status_code == 400
    assert client.post("/api/scores", json={"game": "crazy-race", "score": -5}).status_code == 400
    assert client.post("/api/scores", json={"game": "battle-arena", "score": 10**9}).status_code == 400


def test_leaderboard_orders_players(client):
    signup(client, "alice")
    client.post("/api/scores", json={"game": "dance-madness", "score": 300})
    client.post("/api/auth/logout")
    signup(client, "bob")
    client.post("/api/scores", json={"game": "dance-madness", "score": 900})
    board = client.get("/api/leaderboard?game=dance-madness").get_json()["players"]
    assert [p["username"] for p in board] == ["bob", "alice"]
    overall = client.get("/api/leaderboard").get_json()["players"]
    assert overall[0]["username"] == "bob"


def test_profile_update(client):
    signup(client)
    ok = client.put("/api/profile/me", json={"avatar": "🐼", "theme": "ocean-rush"})
    assert ok.get_json()["user"]["theme"] == "ocean-rush"
    assert client.put("/api/profile/me", json={"theme": "nope"}).status_code == 400
    prof = client.get("/api/profile/me").get_json()
    assert len(prof["achievements"]) == 5
