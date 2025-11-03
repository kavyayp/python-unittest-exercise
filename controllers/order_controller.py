# controllers/order_controller.py
from flask import Blueprint, request, jsonify
from models import db, Order, Customer, Product

order_bp = Blueprint("orders", __name__)

@order_bp.route("", methods=["POST"])
def create_order():
    data = request.get_json() or {}

    # validations
    if not all(k in data for k in ["order_id", "customer_id", "product_id", "quantity"]):
        return jsonify({"error": "order_id, customer_id, product_id, and quantity are required"}), 400

    existing = Order.query.filter_by(order_id=data["order_id"]).first()
    if existing:
        return jsonify({"error": "order_id already exists"}), 409

    customer = Customer.query.filter_by(id=data["customer_id"]).first()
    product = Product.query.filter_by(id=data["product_id"]).first()

    if not customer or not product:
        return jsonify({"error": "Invalid customer_id or product_id"}), 400

    quantity = int(data["quantity"])
    total_price = product.unit_price * quantity

    order = Order(
        order_id=data["order_id"],
        customer_id=customer.id,
        product_id=product.id,
        quantity=quantity,
        total_price=total_price,
    )

    db.session.add(order)
    db.session.commit()
    return jsonify(order.to_dict()), 201


@order_bp.route("/<string:order_id>", methods=["GET"])
def get_order(order_id):
    order = Order.query.filter_by(order_id=order_id).first()
    if not order:
        return jsonify({"error": "Not found"}), 404
    return jsonify(order.to_dict())


@order_bp.route("/customer/<int:cust_id>", methods=["GET"])
def get_orders_by_customer(cust_id):
    orders = Order.query.filter_by(customer_id=cust_id).all()
    return jsonify([o.to_dict() for o in orders])
