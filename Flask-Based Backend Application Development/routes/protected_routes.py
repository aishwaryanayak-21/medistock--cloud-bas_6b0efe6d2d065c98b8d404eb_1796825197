from flask import Blueprint, jsonify
from services.auth_middleware import login_required, admin_required

protected = Blueprint("protected", __name__)


# Staff and Admin can access
@protected.route("/staff-area", methods=["GET"])
@login_required
def staff_area():
    return jsonify({
        "message": "Welcome! You are logged in.",
        "access": "Authenticated users"
    })


# Only Admin can access
@protected.route("/admin-area", methods=["GET"])
@admin_required
def admin_area():
    return jsonify({
        "message": "Welcome Admin!",
        "access": "Admin only"
    })