r"""A small local booking API for learning API testing.

Run:
    D:\qa-portfolio\.venv\Scripts\python.exe D:\qa-portfolio\mock_api\server.py

"""

from __future__ import annotations

import json
import re
import base64
from copy import deepcopy
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse


HOST = "127.0.0.1"
PORT = 8000
TOKEN = "test-token-123"

BOOKINGS = [
    {
        "id": 1,
        "firstname": "John",
        "lastname": "Doe",
        "totalprice": 100,
        "depositpaid": True,
        "bookingdates": {"checkin": "2026-01-01", "checkout": "2026-01-02"},
        "additionalneeds": "Breakfast",
    },
    {
        "id": 2,
        "firstname": "Jane",
        "lastname": "Smith",
        "totalprice": 200,
        "depositpaid": False,
        "bookingdates": {"checkin": "2026-02-01", "checkout": "2026-02-03"},
        "additionalneeds": "Late checkout",
    },
]
NEXT_ID = 3


class ApiHandler(BaseHTTPRequestHandler):
    server_version = "QaMockApi/1.0"

    def _send_json(self, status: int, payload) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)
        print(f"{self.command} {self.path} -> {status}", flush=True)

    def _send_empty(self, status: int) -> None:
        self.send_response(status)
        self.send_header("Content-Length", "0")
        self.end_headers()
        print(f"{self.command} {self.path} -> {status}", flush=True)

    def _read_json(self):
        try:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length) if length else b"{}"
            return json.loads(raw.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            return None

    def _authorized(self) -> bool:
        auth = self.headers.get("Authorization", "")
        cookie = self.headers.get("Cookie", "")
        return auth == f"Bearer {TOKEN}" or f"token={TOKEN}" in cookie

    @staticmethod
    def _valid_booking(data) -> bool:
        if not isinstance(data, dict):
            return False
        required = ("firstname", "lastname", "totalprice", "depositpaid", "bookingdates")
        if any(key not in data for key in required):
            return False
        dates = data.get("bookingdates")
        return isinstance(dates, dict) and "checkin" in dates and "checkout" in dates

    def _find_booking(self, booking_id: int):
        return next((item for item in BOOKINGS if item["id"] == booking_id), None)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/health":
            self._send_json(200, {"status": "ok"})
            return

        if path == "/basic-auth":
            auth = self.headers.get("Authorization", "")
            expected = "Basic " + base64.b64encode(b"postman:password").decode("ascii")
            if auth == expected:
                self._send_json(200, {"authenticated": True})
            else:
                self._send_json(401, {"authenticated": False})
            return

        if path == "/bookings":
            query = parse_qs(parsed.query)
            result = deepcopy(BOOKINGS)
            if "firstname" in query:
                result = [b for b in result if b["firstname"] == query["firstname"][0]]
            if "lastname" in query:
                result = [b for b in result if b["lastname"] == query["lastname"][0]]
            self._send_json(200, result)
            return

        match = re.fullmatch(r"/bookings/(\d+)", path)
        if match:
            booking = self._find_booking(int(match.group(1)))
            if booking is None:
                self._send_json(404, {"error": "Booking not found"})
            else:
                self._send_json(200, deepcopy(booking))
            return

        self._send_json(404, {"error": "Route not found"})

    def do_POST(self) -> None:
        global NEXT_ID
        path = urlparse(self.path).path
        data = self._read_json()
        if data is None:
            self._send_json(400, {"error": "Invalid JSON"})
            return

        if path == "/auth":
            if (
                isinstance(data, dict)
                and data.get("username") == "admin"
                and data.get("password") == "password123"
            ):
                self._send_json(200, {"token": TOKEN})
            else:
                self._send_json(401, {"error": "Bad credentials"})
            return

        if path == "/bookings":
            if not self._authorized():
                self._send_json(401, {"error": "Unauthorized"})
                return
            if not self._valid_booking(data):
                self._send_json(400, {"error": "Invalid booking data"})
                return
            booking = deepcopy(data)
            booking["id"] = NEXT_ID
            NEXT_ID += 1
            BOOKINGS.append(booking)
            self._send_json(201, {"bookingid": booking["id"], "booking": booking})
            return

        if path == "/reset":
            if not self._authorized():
                self._send_json(401, {"error": "Unauthorized"})
                return
            BOOKINGS[:] = deepcopy(INITIAL_BOOKINGS)
            NEXT_ID = 3
            self._send_json(200, {"status": "reset"})
            return

        self._send_json(404, {"error": "Route not found"})

    def do_PUT(self) -> None:
        path = urlparse(self.path).path
        match = re.fullmatch(r"/bookings/(\d+)", path)
        if not match:
            self._send_json(404, {"error": "Route not found"})
            return
        if not self._authorized():
            self._send_json(401, {"error": "Unauthorized"})
            return
        booking = self._find_booking(int(match.group(1)))
        if booking is None:
            self._send_json(404, {"error": "Booking not found"})
            return
        data = self._read_json()
        if not self._valid_booking(data):
            self._send_json(400, {"error": "Invalid booking data"})
            return
        updated = deepcopy(data)
        updated["id"] = booking["id"]
        BOOKINGS[BOOKINGS.index(booking)] = updated
        self._send_json(200, deepcopy(updated))

    def do_PATCH(self) -> None:
        path = urlparse(self.path).path
        match = re.fullmatch(r"/bookings/(\d+)", path)
        if not match:
            self._send_json(404, {"error": "Route not found"})
            return
        if not self._authorized():
            self._send_json(401, {"error": "Unauthorized"})
            return
        booking = self._find_booking(int(match.group(1)))
        if booking is None:
            self._send_json(404, {"error": "Booking not found"})
            return
        data = self._read_json()
        if not isinstance(data, dict):
            self._send_json(400, {"error": "Invalid JSON"})
            return
        booking.update(deepcopy(data))
        booking["id"] = int(match.group(1))
        self._send_json(200, deepcopy(booking))

    def do_DELETE(self) -> None:
        path = urlparse(self.path).path
        match = re.fullmatch(r"/bookings/(\d+)", path)
        if not match:
            self._send_json(404, {"error": "Route not found"})
            return
        if not self._authorized():
            self._send_json(401, {"error": "Unauthorized"})
            return
        booking = self._find_booking(int(match.group(1)))
        if booking is None:
            self._send_json(404, {"error": "Booking not found"})
            return
        BOOKINGS.remove(booking)
        self._send_empty(204)

    def log_message(self, format, *args) -> None:
        return


INITIAL_BOOKINGS = deepcopy(BOOKINGS)


if __name__ == "__main__":
    print(f"Mock API: http://{HOST}:{PORT}", flush=True)
    print("GET  /health", flush=True)
    print("POST /auth  (admin/password123)", flush=True)
    print("GET  /bookings", flush=True)
    print("GET  /bookings/1", flush=True)
    print("POST/PUT/PATCH/DELETE need Authorization: Bearer test-token-123", flush=True)
    ThreadingHTTPServer((HOST, PORT), ApiHandler).serve_forever()
