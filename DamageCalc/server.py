from flask import Flask, jsonify, request


app = Flask(__name__)

SERVICE_NAME = "Damage Calculator Microservice"
ACCEPTED_COLORS = {"red", "green", "blue", "yellow", "purple", "orange"}

STRONG_MATCHUPS = {
    ("red", "green"),
    ("green", "blue"),
    ("blue", "red"),
    ("yellow", "purple"),
    ("purple", "orange"),
    ("orange", "yellow"),
}

MESSAGES = {
    "strong": "Strong attack!",
    "normal": "Normal attack.",
    "weak": "Weak attack.",
}


def error_response(message):
    return jsonify({"error": message}), 400


def is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def validate_request_data(data):
    attacker_color = data.get("attackerColor")
    defender_color = data.get("defenderColor")
    base_damage = data.get("baseDamage")
    defender_health = data.get("defenderHealth")

    if not isinstance(attacker_color, str):
        return "attackerColor must be a string"

    if not isinstance(defender_color, str):
        return "defenderColor must be a string"

    if attacker_color not in ACCEPTED_COLORS:
        return "attackerColor must be one of: red, green, blue, yellow, purple, orange"

    if defender_color not in ACCEPTED_COLORS:
        return "defenderColor must be one of: red, green, blue, yellow, purple, orange"

    if not is_number(base_damage) or base_damage <= 0:
        return "baseDamage must be a positive number"

    if not is_number(defender_health) or defender_health < 0 or defender_health > 100:
        return "defenderHealth must be a number from 0 to 100"

    return None


def get_relationship(attacker_color, defender_color):
    if attacker_color == defender_color:
        return "weak", 0.5

    if (attacker_color, defender_color) in STRONG_MATCHUPS:
        return "strong", 2.0

    return "normal", 1.0


@app.get("/health")
def health():
    return jsonify({
        "status": "running",
        "service": SERVICE_NAME
    })


@app.post("/calculate-damage")
def calculate_damage():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return error_response("Request body must be valid JSON")

    validation_error = validate_request_data(data)
    if validation_error:
        return error_response(validation_error)

    attacker_color = data["attackerColor"]
    defender_color = data["defenderColor"]
    base_damage = data["baseDamage"]
    defender_health = data["defenderHealth"]

    relationship, multiplier = get_relationship(attacker_color, defender_color)
    damage = round(base_damage * multiplier)
    remaining_health = max(defender_health - damage, 0)

    return jsonify({
        "attackerColor": attacker_color,
        "defenderColor": defender_color,
        "relationship": relationship,
        "multiplier": multiplier,
        "damage": damage,
        "remainingHealth": remaining_health,
        "message": MESSAGES[relationship],
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
