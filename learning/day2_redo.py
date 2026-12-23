import requests

response = requests.get(
    "http://127.0.0.1:8000/health",
    timeout=5,
)

print(response.status_code)
print(response.json())

auth_response = requests.post(
    "http://127.0.0.1:8000/auth",
    json={"username": "admin", "password": "password123"},
    timeout=5,
)

print(auth_response.status_code)
print(auth_response.json())