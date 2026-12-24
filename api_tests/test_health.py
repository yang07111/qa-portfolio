import pytest
import requests

pytestmark = pytest.mark.api


def test_health():
    response = requests.get(
        "http://127.0.0.1:8000/health",
        timeout=5,
    )
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_auth_success():
    response = requests.post(
        "http://127.0.0.1:8000/auth",
        json={"username": "admin", "password": "password123"},
        timeout=5,
    )
    assert response.status_code == 200
    assert response.json()["token"] == "test-token-123"


def test_auth_failure():
    response = requests.post(
        "http://127.0.0.1:8000/auth",
        json={"username": "admin", "password": "wrong"},
        timeout=5,
    )
    assert response.status_code == 401