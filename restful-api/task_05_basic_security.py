#!/usr/bin/python3
"""A Flask API with Basic and JWT authentication."""
import secrets
from flask import Flask, jsonify, request
from flask_httpauth import HTTPBasicAuth
from flask_jwt_extended import (JWTManager, create_access_token, get_jwt,
                                jwt_required)
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = secrets.token_hex(32)
auth = HTTPBasicAuth()
jwt = JWTManager(app)

users = {
    "user1": {"username": "user1",
            "password": generate_password_hash("password"),
            "role": "user"},
    "admin1": {"username": "admin1",
            "password": generate_password_hash("password"),
            "role": "admin"}
}


def valid_user(username, password):
    """Return the user if the credentials are correct, else None."""
    if not isinstance(username, str) or not isinstance(password, str):
        return None
    user = users.get(username)
    if user and check_password_hash(user["password"], password):
        return user
    return None


@auth.verify_password
def verify_password(username, password):
    """Check the Basic Auth credentials."""
    return valid_user(username, password)


@app.route("/basic-protected")
@auth.login_required
def basic_protected():
    """Route protected by Basic Auth."""
    return "Basic Auth: Access Granted"


@app.route("/login", methods=["POST"])
def login():
    """Return a JWT for valid credentials."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    user = valid_user(data.get("username"), data.get("password"))
    if not user:
        return jsonify({"error": "Invalid credentials"}), 401

    token = create_access_token(identity=user["username"],
                                additional_claims={"role": user["role"]})
    return jsonify({"access_token": token})


@app.route("/jwt-protected")
@jwt_required()
def jwt_protected():
    """Route protected by a JWT."""
    return "JWT Auth: Access Granted"


@app.route("/admin-only")
@jwt_required()
def admin_only():
    """Route only for admins."""
    if get_jwt().get("role") != "admin":
        return jsonify({"error": "Admin access required"}), 403
    return "Admin Access: Granted"


@jwt.unauthorized_loader
def handle_unauthorized_error(err):
    """Handle a missing token."""
    return jsonify({"error": "Missing or invalid token"}), 401


@jwt.invalid_token_loader
def handle_invalid_token_error(err):
    """Handle an invalid token."""
    return jsonify({"error": "Invalid token"}), 401


@jwt.expired_token_loader
def handle_expired_token_error(header, payload):
    """Handle an expired token."""
    return jsonify({"error": "Token has expired"}), 401


@jwt.revoked_token_loader
def handle_revoked_token_error(header, payload):
    """Handle a revoked token."""
    return jsonify({"error": "Token has been revoked"}), 401


@jwt.needs_fresh_token_loader
def handle_needs_fresh_token_error(header, payload):
    """Handle a non-fresh token."""
    return jsonify({"error": "Fresh token required"}), 401


if __name__ == "__main__":
    app.run()
