from services.sns_service import send_low_stock_alert
from flask import Blueprint, request, jsonify
from models.medicine_model import MedicineModel
from services.auth_middleware import login_required
from datetime import date

medicine = Blueprint("medicine", __name__)

def trigger_low_stock_notification(medicine_data):

    try:
        response = send_low_stock_alert(medicine_data)

        if response is None:
            return "not_required"

        return "sent"

    except Exception:
        return "failed"


@medicine.route("/medicines", methods=["POST"])
@login_required
def add_medicine():

    data = request.get_json()

    if not data:
        return jsonify({"message": "Invalid request"}), 400

    required_fields = [
        "medicine_name",
        "quantity",
        "price",
        "expiry_date",
        "batch_number",
        "threshold",
        "category",
        "unit"
    ]

    if any(data.get(field) is None or data.get(field) == ""
           for field in required_fields):
        return jsonify({"message": "All fields are required"}), 400

    try:
        quantity = int(data["quantity"])
        threshold = int(data["threshold"])
        price = float(data["price"])
        date.fromisoformat(data["expiry_date"])

        if quantity < 0 or threshold < 0 or price < 0:
            return jsonify({"message": "Values cannot be negative"}), 400

    except (ValueError, TypeError):
        return jsonify({"message": "Invalid medicine details"}), 400

    success, result = MedicineModel.add_medicine(
        data["medicine_name"],
        quantity,
        price,
        data["expiry_date"],
        data["batch_number"],
        threshold,
        data["category"],
        data["unit"]
    )

    if not success:
        return jsonify({"message": result}), 500
    notification_status = trigger_low_stock_notification(result)

    return jsonify({
    "message": "Medicine added successfully!",
    "medicine_id": result["medicine_id"],
    "notification_status": notification_status
}), 201

# Retrieve all medicines
@medicine.route("/medicines", methods=["GET"])
@login_required
def get_all_medicines():

    success, result = MedicineModel.get_all_medicines()

    if not success:
        return jsonify({"message": result}), 500

    return jsonify({
        "medicines": result
    }), 200

# Retrieve medicine by ID
@medicine.route("/medicines/<medicine_id>", methods=["GET"])
@login_required
def get_medicine_by_id(medicine_id):

    success, result = MedicineModel.get_medicine_by_id(medicine_id)

    if not success:
        return jsonify({"message": result}), 404

    return jsonify({
        "medicine": result
    }), 200

# Update medicine information
@medicine.route("/medicines/<medicine_id>", methods=["PUT"])
@login_required
def update_medicine(medicine_id):

    data = request.get_json()

    if not data:
        return jsonify({"message": "Invalid request"}), 400

    required_fields = [
        "medicine_name",
        "quantity",
        "price",
        "expiry_date",
        "batch_number",
        "threshold",
        "category",
        "unit"
    ]

    if any(data.get(field) is None or data.get(field) == ""
           for field in required_fields):
        return jsonify({"message": "All fields are required"}), 400

    try:
        quantity = int(data["quantity"])
        threshold = int(data["threshold"])
        price = float(data["price"])
        date.fromisoformat(data["expiry_date"])

        if quantity < 0 or threshold < 0 or price < 0:
            return jsonify({"message": "Values cannot be negative"}), 400

    except (ValueError, TypeError):
        return jsonify({"message": "Invalid medicine details"}), 400

    success, result = MedicineModel.update_medicine(
        medicine_id, data
    )

    if not success:
        return jsonify({"message": result}), 404
    notification_status = trigger_low_stock_notification(result)

    return jsonify({
    "message": "Medicine updated successfully!",
    "medicine": result,
    "notification_status": notification_status
}), 200

# Reduce medicine stock
@medicine.route("/medicines/<medicine_id>/reduce-stock", methods=["POST"])
@login_required
def reduce_stock(medicine_id):

    data = request.get_json()

    if not data or data.get("quantity") is None:
        return jsonify({"message": "Quantity is required"}), 400

    try:
        quantity = int(data["quantity"])

        if quantity <= 0:
            return jsonify({
                "message": "Reduction quantity must be greater than zero."
            }), 400

    except (ValueError, TypeError):
        return jsonify({"message": "Invalid quantity"}), 400

    success, result = MedicineModel.reduce_stock(
        medicine_id, quantity
    )

    if not success:
        return jsonify({"message": result}), 400
    notification_status = trigger_low_stock_notification(result)

    return jsonify({
    "message": "Stock reduced successfully!",
    "medicine": result,
    "notification_status": notification_status
}), 200

# Delete medicine
@medicine.route("/medicines/<medicine_id>", methods=["DELETE"])
@login_required
def delete_medicine(medicine_id):

    success, result = MedicineModel.delete_medicine(medicine_id)

    if not success:
        return jsonify({"message": result}), 404

    return jsonify({
        "message": "Medicine deleted successfully!",
        "medicine": result
    }), 200


# Get low-stock medicines
@medicine.route("/medicines/low-stock", methods=["GET"])
@login_required
def get_low_stock_medicines():

    success, result = MedicineModel.get_low_stock_medicines()

    if not success:
        return jsonify({"message": result}), 500

    return jsonify({
        "message": "Low-stock medicines retrieved successfully!",
        "count": len(result),
        "medicines": result
    }), 200
