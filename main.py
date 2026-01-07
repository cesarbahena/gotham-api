from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)

# Gotham's crime database
crimes = [
    {
        "id": 1,
        "villain": "Joker",
        "location": "Arkham Asylum",
        "status": "contained",
        "threat_level": "extreme",
    },
    {
        "id": 2,
        "villain": "Penguin",
        "location": "Iceberg Lounge",
        "status": "active",
        "threat_level": "high",
    },
    {
        "id": 3,
        "villain": "Riddler",
        "location": "Unknown",
        "status": "at_large",
        "threat_level": "high",
    },
]

# Bat-family members
batfamily = [
    {"id": 1, "name": "Batman", "status": "active", "location": "Batcave"},
    {"id": 2, "name": "Robin", "status": "active", "location": "Patrol"},
    {"id": 3, "name": "Nightwing", "status": "active", "location": "Bludhaven"},
    {"id": 4, "name": "Alfred", "status": "support", "location": "Wayne Manor"},
]


@app.route("/")
def index():
    return jsonify(
        {
            "message": "I am vengeance. I am the night. I am the Gotham API!",
            "version": "1.0",
            "timestamp": datetime.utcnow().isoformat(),
        }
    )


@app.route("/crimes", methods=["GET"])
def get_crimes():
    """Get all crimes in Gotham"""
    return jsonify({"crimes": crimes, "total": len(crimes)})


@app.route("/crimes/<int:crime_id>", methods=["GET"])
def get_crime(crime_id):
    """Get a specific crime by ID"""
    crime = next((c for c in crimes if c["id"] == crime_id), None)
    if crime:
        return jsonify(crime)
    return jsonify({"error": "Crime not found"}), 404


@app.route("/batfamily", methods=["GET"])
def get_batfamily():
    """Get all Bat-family members"""
    return jsonify({"members": batfamily, "total": len(batfamily)})


@app.route("/batfamily/<int:member_id>", methods=["GET"])
def get_member(member_id):
    """Get a specific Bat-family member"""
    member = next((m for m in batfamily if m["id"] == member_id), None)
    if member:
        return jsonify(member)
    return jsonify({"error": "Member not found"}), 404


@app.route("/status", methods=["GET"])
def gotham_status():
    """Get Gotham's current status"""
    active_crimes = len(
        [c for c in crimes if c["status"] == "active" or c["status"] == "at_large"]
    )
    return jsonify(
        {
            "city": "Gotham",
            "status": "defended",
            "active_threats": active_crimes,
            "bat_signal": active_crimes > 0,
            "timestamp": datetime.utcnow().isoformat(),
        }
    )


def main():
    app.run(debug=True, host="0.0.0.0", port=5000)


if __name__ == "__main__":
    main()
