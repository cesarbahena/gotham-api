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


@app.route("/crimes", methods=["POST"])
def report_crime():
    """Report a new crime"""
    data = request.get_json()
    if not data or "villain" not in data or "location" not in data:
        return jsonify({"error": "Missing required fields: villain, location"}), 400

    new_crime = {
        "id": max([c["id"] for c in crimes]) + 1 if crimes else 1,
        "villain": data["villain"],
        "location": data["location"],
        "status": data.get("status", "active"),
        "threat_level": data.get("threat_level", "medium"),
    }
    crimes.append(new_crime)
    return jsonify(new_crime), 201


@app.route("/crimes/<int:crime_id>", methods=["PUT"])
def update_crime(crime_id):
    """Update crime status"""
    crime = next((c for c in crimes if c["id"] == crime_id), None)
    if not crime:
        return jsonify({"error": "Crime not found"}), 404

    data = request.get_json()
    if "status" in data:
        crime["status"] = data["status"]
    if "threat_level" in data:
        crime["threat_level"] = data["threat_level"]
    if "location" in data:
        crime["location"] = data["location"]

    return jsonify(crime)


@app.route("/crimes/<int:crime_id>", methods=["DELETE"])
def resolve_crime(crime_id):
    """Resolve and remove a crime"""
    crime = next((c for c in crimes if c["id"] == crime_id), None)
    if not crime:
        return jsonify({"error": "Crime not found"}), 404

    crimes.remove(crime)
    return jsonify({"message": "Crime resolved", "crime": crime})


@app.route("/batfamily", methods=["POST"])
def add_member():
    """Add a new Bat-family member"""
    data = request.get_json()
    if not data or "name" not in data:
        return jsonify({"error": "Missing required field: name"}), 400

    new_member = {
        "id": max([m["id"] for m in batfamily]) + 1 if batfamily else 1,
        "name": data["name"],
        "status": data.get("status", "active"),
        "location": data.get("location", "Gotham"),
    }
    batfamily.append(new_member)
    return jsonify(new_member), 201


@app.route("/batfamily/<int:member_id>", methods=["PUT"])
def update_member(member_id):
    """Update Bat-family member status"""
    member = next((m for m in batfamily if m["id"] == member_id), None)
    if not member:
        return jsonify({"error": "Member not found"}), 404

    data = request.get_json()
    if "status" in data:
        member["status"] = data["status"]
    if "location" in data:
        member["location"] = data["location"]

    return jsonify(member)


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
