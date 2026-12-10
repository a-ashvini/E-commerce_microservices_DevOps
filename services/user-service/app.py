
from flask import Flask, jsonify, request

app = Flask(__name__)

# Temporary in-memory user data
users = [
    {
        "id": 1,
        "name": "Rahul",
        "email": "rahul@example.com"
    },
    {
        "id": 2,
        "name": "Priya",
        "email": "priya@example.com"
    }
]


# Health check API
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "user-service"
    }), 200


# Get all users
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users), 200


# Get user by ID
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = next(
        (u for u in users if u["id"] == user_id),
        None
    )

    if user is None:
        return jsonify({"error": "User not found"}), 404

    return jsonify(user), 200


# Create a new user
@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json(silent=True)

    if not data or not data.get("name") or not data.get("email"):
        return jsonify({
            "error": "Name and email are required"
        }), 400

    new_user = {
        "id": max((u["id"] for u in users), default=0) + 1,
        "name": data["name"],
        "email": data["email"]
    }

    users.append(new_user)

    return jsonify(new_user), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

from flask import Flask, jsonify, request

app = Flask(__name__)

# Temporary in-memory user data
users = [
    {
        "id": 1,
        "name": "Rahul",
        "email": "rahul@example.com"
    },
    {
        "id": 2,
        "name": "Priya",
        "email": "priya@example.com"
    }
]


# Health check API
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "user-service"
    }), 200


# Get all users
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users), 200


# Get user by ID
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = next(
        (u for u in users if u["id"] == user_id),
        None
    )

    if user is None:
        return jsonify({"error": "User not found"}), 404

    return jsonify(user), 200


# Create a new user
@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json(silent=True)

    if not data or not data.get("name") or not data.get("email"):
        return jsonify({
            "error": "Name and email are required"
        }), 400

    new_user = {
        "id": max((u["id"] for u in users), default=0) + 1,
        "name": data["name"],
        "email": data["email"]
    }

    users.append(new_user)

    return jsonify(new_user), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

