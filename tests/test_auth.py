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


def test_register_and_me(client):
    res = signup(client)
    assert res.status_code == 201
    assert client.get("/api/auth/me").get_json()["user"]["username"] == "tester"


def test_duplicate_username_rejected(client):
    signup(client)
    assert signup(client).status_code == 400


def test_login_logout(client):
    signup(client)
    client.post("/api/auth/logout")
    assert client.get("/api/auth/me").get_json()["user"] is None
    bad = client.post("/api/auth/login", json={"identifier": "tester", "password": "nope"})
    assert bad.status_code == 401
    ok = client.post("/api/auth/login", json={"identifier": "tester", "password": "secret123"})
    assert ok.status_code == 200


def test_weak_password_rejected(client):
    res = client.post("/api/auth/register", json={
        "username": "abc", "email": "a@b.co", "password": "123"})
    assert res.status_code == 400
