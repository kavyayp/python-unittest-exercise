# controllers/product_controller.py
from flask import Blueprint, request, jsonify
from models import db, Product

product_bp = Blueprint("products", __name__)

@product_bp.route("", methods=["POST"])
def create_product():
    data = request.get_json() or {}
    if not data.get("product_id") or not data.get("name") or not data.get("unit_price"):
        return jsonify({"error": "product_id, name, and unit_price are required"}), 400

    existing = Product.query.filter_by(product_id=data["product_id"]).first()
    if existing:
        return jsonify({"error": "product_id already exists"}), 409

    product = Product(
        product_id=data["product_id"],
        name=data["name"],
        unit_price=float(data["unit_price"]),
        units_in_stock=int(data.get("units_in_stock", 0))
    )
    db.session.add(product)
    db.session.commit()
    return jsonify(product.to_dict()), 201


@product_bp.route("/<string:prod_id>", methods=["GET"])
def get_product(prod_id):
    product = Product.query.filter_by(product_id=prod_id).first()
    if not product:
        return jsonify({"error": "Not found"}), 404
    return jsonify(product.to_dict())


@product_bp.route("/<string:prod_id>", methods=["PUT"])
def update_product(prod_id):
    data = request.get_json() or {}
    product = Product.query.filter_by(product_id=prod_id).first()
    if not product:
        return jsonify({"error": "Not found"}), 404

    if "name" in data:
        product.name = data["name"]
    if "unit_price" in data:
        product.unit_price = float(data["unit_price"])
    if "units_in_stock" in data:
        product.units_in_stock = int(data["units_in_stock"])

    db.session.commit()
    return jsonify(product.to_dict())
