import requests


BASE_URL = "http://127.0.0.1:5000"


def print_response(title, response):
    print(f"\n{title}")
    print("-" * len(title))
    print(f"Status Code: {response.status_code}")
    print(response.json())


def main():
    health_response = requests.get(f"{BASE_URL}/health", timeout=5)
    print_response("GET /health", health_response)

    strong_payload = {
        "attackerColor": "red",
        "defenderColor": "green",
        "baseDamage": 20,
        "defenderHealth": 100,
    }
    strong_response = requests.post(
        f"{BASE_URL}/calculate-damage",
        json=strong_payload,
        timeout=5,
    )
    print_response("POST /calculate-damage - strong attack", strong_response)

    weak_payload = {
        "attackerColor": "blue",
        "defenderColor": "blue",
        "baseDamage": 20,
        "defenderHealth": 100,
    }
    weak_response = requests.post(
        f"{BASE_URL}/calculate-damage",
        json=weak_payload,
        timeout=5,
    )
    print_response("POST /calculate-damage - weak attack", weak_response)

    invalid_payload = {
        "attackerColor": "pink",
        "defenderColor": "green",
        "baseDamage": -5,
        "defenderHealth": 100,
    }
    invalid_response = requests.post(
        f"{BASE_URL}/calculate-damage",
        json=invalid_payload,
        timeout=5,
    )
    print_response("POST /calculate-damage - invalid request", invalid_response)


if __name__ == "__main__":
    main()
