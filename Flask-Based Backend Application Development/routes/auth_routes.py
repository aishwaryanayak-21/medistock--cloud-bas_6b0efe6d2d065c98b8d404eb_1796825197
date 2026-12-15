from flask import Blueprint, request, jsonify, session
from models.user_model import UserModel

auth = Blueprint("auth", __name__)


# User Registration
@auth.route("/register", methods=["POST"])
def register():

    data = request.get_json()

    if not data:
        return jsonify({"message": "Invalid request"}), 400

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    if not name or not email or not password:
        return jsonify({"message": "All fields are required"}), 400

    if len(password) < 8:
        return jsonify({"message": "Password must be at least 8 characters"}), 400

    success, message = UserModel.register_user(
        name, email, password
    )

    if not success:
        return jsonify({"message": message}), 409

    return jsonify({"message": message}), 201


# User Login
@auth.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    if not data:
        return jsonify({"message": "Invalid request"}), 400

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"message": "Email and password are required"}), 400

    user = UserModel.get_user_by_email(email)

    if not user or not UserModel.verify_password(
        user["password"], password
    ):
        return jsonify({"message": "Invalid email or password"}), 401

    session["user_email"] = user["email"]
    session["user_role"] = user["role"]

    return jsonify({
        "message": "Login successful!",
        "user": {
            "name": user["name"],
            "email": user["email"],
            "role": user["role"]
        }
    }), 200


# User Logout
@auth.route("/logout", methods=["POST"])
def logout():

    session.clear()

    return jsonify({"message": "Logged out successfully"}), 200