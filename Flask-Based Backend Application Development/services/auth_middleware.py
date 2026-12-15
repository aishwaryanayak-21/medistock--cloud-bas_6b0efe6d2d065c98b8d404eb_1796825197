from functools import wraps
from flask import session, jsonify


# Check whether user is logged in
def login_required(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        if "user_email" not in session:
            return jsonify({
                "message": "Please login first"
            }), 401

        return func(*args, **kwargs)

    return wrapper


# Check whether user is an Admin
def admin_required(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        if "user_email" not in session:
            return jsonify({
                "message": "Please login first"
            }), 401

        if session.get("user_role") != "admin":
            return jsonify({
                "message": "Access denied. Admin permission required."
            }), 403

        return func(*args, **kwargs)

    return wrapper