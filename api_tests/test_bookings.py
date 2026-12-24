import pytest
import requests

pytestmark = pytest.mark.api


def test_get_bookings():
    response = requests.get(
        "http://127.0.0.1:8000/bookings",
        timeout=5,
    )
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 1


def test_create_booking(auth_headers, booking_payload):
    response = requests.post(
        "http://127.0.0.1:8000/bookings",
        json=booking_payload,
        headers=auth_headers,
        timeout=5,
    )
    assert response.status_code == 201

    data = response.json()
    assert isinstance(data["bookingid"], int)
    assert data["booking"]["firstname"] == "Alice"

    delete_response = requests.delete(
        f"http://127.0.0.1:8000/bookings/{data['bookingid']}",
        headers=auth_headers,
        timeout=5,
    )
    assert delete_response.status_code == 204


def test_get_booking_by_id(created_booking):
    response = requests.get(
        f"http://127.0.0.1:8000/bookings/{created_booking}",
        timeout=5,
    )
    assert response.status_code == 200
    assert response.json()["firstname"] == "Alice"

def test_update_booking(created_booking, auth_headers, booking_payload):
    updated = {
        **booking_payload,
        "lastname": "Updated",
        "totalprice": 350,
    }
    response = requests.put(
        f"http://127.0.0.1:8000/bookings/{created_booking}",
        json=updated,
        headers=auth_headers,
        timeout=5,
    )
    assert response.status_code == 200
    assert response.json()["lastname"] == "Updated"
    assert response.json()["totalprice"] == 350


def test_patch_booking(created_booking, auth_headers):
    response = requests.patch(
        f"http://127.0.0.1:8000/bookings/{created_booking}",
        json={"firstname": "Patched"},
        headers=auth_headers,
        timeout=5,
    )
    assert response.status_code == 200
    assert response.json()["firstname"] == "Patched"


def test_delete_booking(created_booking, auth_headers):
    response = requests.delete(
        f"http://127.0.0.1:8000/bookings/{created_booking}",
        headers=auth_headers,
        timeout=5,
    )
    assert response.status_code == 204

    check_response = requests.get(
        f"http://127.0.0.1:8000/bookings/{created_booking}",
        timeout=5,
    )
    assert check_response.status_code == 404


def test_get_missing_booking():
    response = requests.get(
        "http://127.0.0.1:8000/bookings/999999",
        timeout=5,
    )
    assert response.status_code == 404
    assert response.json()["error"] == "Booking not found"