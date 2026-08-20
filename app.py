from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

DATA_DIR = "data"
PLAYERS_FILE = os.path.join(DATA_DIR, "players.json")

os.makedirs(DATA_DIR, exist_ok=True)


def read_players():
    """Read players safely even if file is empty."""
    if not os.path.exists(PLAYERS_FILE):
        return []

    try:
        with open(PLAYERS_FILE, "r", encoding="utf-8") as f:
            content = f.read().strip()
            return json.loads(content) if content else []
    except json.JSONDecodeError:
        return []


def write_players(players):
    with open(PLAYERS_FILE, "w", encoding="utf-8") as f:
        json.dump(players, f, indent=2)


@app.route("/")
def home():
    return render_template("registration.html")


@app.route("/register-player", methods=["POST"])
def register_player():

    player = request.json
    players = read_players()

    # Duplicate Jersey Number
    for p in players:
        if p.get("jersey_number") == player["jersey_number"]:
            return jsonify({
                "success": False,
                "message": f"Jersey #{player['jersey_number']} is already taken."
            })

    player["id"] = len(players) + 1
    player["jersey_name"] = player["jersey_name"].upper()
    player["payment_verified"] = bool(player.get("upi_txn"))

    players.append(player)
    write_players(players)

    return jsonify({
        "success": True,
        "message": "Registration Successful!"
    })


if __name__ == "__main__":
    app.run(debug=True)