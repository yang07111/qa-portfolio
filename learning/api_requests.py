"""Day 2: minimal requests examples against Postman Echo."""

import requests


BASE_URL = "https://postman-echo.com"


def show(label: str, response: requests.Response) -> None:
    print(f"\n{label} -> HTTP {response.status_code}")
    print(response.json())


def main() -> None:
    get_response = requests.get(
        f"{BASE_URL}/get",
        params={"foo": "1"},
        timeout=15,
    )
    show("GET /get", get_response)

    post_response = requests.post(
        f"{BASE_URL}/post",
        json={"name": "test", "role": "tester"},
        timeout=15,
    )
    show("POST /post", post_response)


if __name__ == "__main__":
    main()
