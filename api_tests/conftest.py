import pytest
import requests


BASE_URL = "http://127.0.0.1:8000"


@pytest.fixture
def auth_headers():
    response = requests.post(
        f"{BASE_URL}/auth",
        json={"username": "admin", "password": "password123"},
        timeout=5,
    )
    token = response.json()["token"]
    return {"Authorization": f"Bearer {token}"}

@pytest.fixture
def booking_payload():
    return {
        "firstname": "Alice",
        "lastname": "Zhang",
        "totalprice": 300,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-03-01",
            "checkout": "2026-03-03",
        },
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def created_booking(auth_headers, booking_payload):
    response = requests.post(
        f"{BASE_URL}/bookings",
        json=booking_payload,
        headers=auth_headers,
        timeout=5,
    )
    booking_id = response.json()["bookingid"]

    yield booking_id

    requests.delete(
        f"{BASE_URL}/bookings/{booking_id}",
        headers=auth_headers,
        timeout=5,
    )