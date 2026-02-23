import os
import sys
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from app import app


@pytest.fixture
def client():
    app.config.update(TESTING=True)
    with app.test_client() as c:
        yield c


def login(client, username="admin", password="admin"):
    return client.post("/login", data={"username": username, "password": password}, follow_redirects=True)


def test_login_page_loads(client):
    r = client.get("/")
    assert r.status_code == 200
    assert b"Welcome Back" in r.data


def test_rejects_bad_credentials(client):
    r = login(client, "bad", "bad")
    assert r.status_code == 200
    assert b"Invalid username or password" in r.data


def test_successful_login_shows_dashboard(client):
    r = login(client)
    assert r.status_code == 200
    assert b"Choose an option" in r.data
    assert b"Great" in r.data
    assert b"Retry" in r.data


def test_great_requires_login(client):
    r = client.get("/great", follow_redirects=False)
    assert r.status_code in (301, 302)


def test_great_after_login_shows_monkey(client):
    login(client)
    r = client.get("/great")
    assert r.status_code == 200
    assert b"Dancing monkey" in r.data


def test_retry_logs_out(client):
    login(client)
    r = client.get("/retry", follow_redirects=True)
    assert r.status_code == 200
    assert b"Welcome Back" in r.data
