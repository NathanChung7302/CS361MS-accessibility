# Damage Calculator Microservice

## 1. Description

The Damage Calculator Microservice is a small Python Flask service for a CS361 color battle game. It receives an attacker color, defender color, base damage, and defender health, then returns the calculated battle damage and remaining defender health.

This service has no frontend, database, Docker setup, login, authentication, or extra services. It is intentionally small and easy to demo.

## 2. How Teammates Request Data

Teammates request data by sending HTTP requests to the Flask server.

- Base URL: `http://127.0.0.1:5000`
- Health endpoint: `GET /health`
- Damage endpoint: `POST /calculate-damage`
- Request format: JSON
- Response format: JSON

The `POST /calculate-damage` request body must include:

```json
{
  "attackerColor": "red",
  "defenderColor": "green",
  "baseDamage": 20,
  "defenderHealth": 100
}
```

Accepted colors are:

```text
red, green, blue, yellow, purple, orange
```

## 3. Example Request

```python
import requests

payload = {
    "attackerColor": "red",
    "defenderColor": "green",
    "baseDamage": 20,
    "defenderHealth": 100
}

response = requests.post(
    "http://127.0.0.1:5000/calculate-damage",
    json=payload
)

print(response.json())
```

## 4. How Teammates Receive Data

The requesting program receives a JSON response. For valid damage requests, the response includes:

- attacker color
- defender color
- relationship: `strong`, `normal`, or `weak`
- multiplier
- calculated damage
- remaining defender health
- message

Damage rules:

- Same color: weak attack, `0.5` multiplier
- Attacker color beats defender color: strong attack, `2.0` multiplier
- All other valid matchups: normal attack, `1.0` multiplier

Strong matchups:

```text
red beats green
green beats blue
blue beats red
yellow beats purple
purple beats orange
orange beats yellow
```

Damage calculation:

```text
damage = round(baseDamage * multiplier)
remainingHealth = max(defenderHealth - damage, 0)
```

## 5. Example Response

```json
{
  "attackerColor": "red",
  "defenderColor": "green",
  "relationship": "strong",
  "multiplier": 2.0,
  "damage": 40,
  "remainingHealth": 60,
  "message": "Strong attack!"
}
```

Health check response:

```json
{
  "status": "running",
  "service": "Damage Calculator Microservice"
}
```

## 6. Error Response Example

Invalid request:

```json
{
  "attackerColor": "pink",
  "defenderColor": "green",
  "baseDamage": 20,
  "defenderHealth": 100
}
```

Example error response:

```json
{
  "error": "attackerColor must be one of: red, green, blue, yellow, purple, orange"
}
```

Invalid requests return HTTP status code `400`.

## 7. Setup and Run Instructions

From the `DamageCalc` folder, install dependencies:

```bash
pip install -r requirements.txt
```

Run the microservice:

```bash
python server.py
```

In another terminal, from the `DamageCalc` folder, run the test client:

```bash
python test_client.py
```

The test client calls:

- `GET /health`
- `POST /calculate-damage` with one strong attack
- `POST /calculate-damage` with one weak attack
- `POST /calculate-damage` with one invalid request

## 8. UML Sequence Diagram

```mermaid
sequenceDiagram
    participant RP as Requesting Program
    participant DC as Damage Calculator Microservice

    RP->>DC: POST /calculate-damage with JSON request
    DC->>DC: Validate colors, baseDamage, and defenderHealth
    DC->>DC: Determine relationship and multiplier
    DC->>DC: Calculate damage and remainingHealth
    DC-->>RP: Return JSON response
```
