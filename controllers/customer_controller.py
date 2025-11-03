# controllers/customer_controller.py
from flask import Blueprint, request, jsonify

customer_bp = Blueprint("customers", __name__, url_prefix="")  # app registers prefix

# Simple in-memory store used by unit tests
customers = {}

@customer_bp.route("", methods=["POST"])
def create_customer():
    data = request.get_json() or {}
    customer_id = data.get("customer_id")
    if not customer_id:
        return jsonify({"error": "customer_id required"}), 400

    # If duplicate
    if customer_id in customers:
        return jsonify({"error": "customer_id already exists"}), 409

    # Normalize stored shape so tests that expect keys like "customer_id" succeed
    customers[customer_id] = {
        "customer_id": customer_id,
        "name": data.get("name"),
        "contact_email": data.get("contact_email")
    }
    return jsonify(customers[customer_id]), 201

@customer_bp.route("/<customer_id>", methods=["GET"])
def get_customer(customer_id):
    if customer_id not in customers:
        return jsonify({"error": "Not found"}), 404
    return jsonify(customers[customer_id]), 200

@customer_bp.route("/<customer_id>", methods=["PUT"])
def update_customer(customer_id):
    if customer_id not in customers:
        return jsonify({"error": "Not found"}), 404
    data = request.get_json() or {}
    # update allowed fields
    if "name" in data:
        customers[customer_id]["name"] = data["name"]
    if "contact_email" in data:
        customers[customer_id]["contact_email"] = data["contact_email"]
    return jsonify(customers[customer_id]), 200
