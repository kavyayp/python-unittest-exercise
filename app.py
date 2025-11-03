# app.py
from flask import Flask, jsonify
from flask_migrate import Migrate
from models import db
import os

def create_app(config_object=None):
    app = Flask(__name__)
    app.config.from_object(config_object or "config.DevelopmentConfig")

    db.init_app(app)
    Migrate(app, db)

    # ✅ Import controllers INSIDE create_app to prevent early boto3 calls
    from controllers.customer_controller import customer_bp
    from controllers.product_controller import product_bp
    from controllers.order_controller import order_bp

    app.register_blueprint(customer_bp, url_prefix="/customers")
    app.register_blueprint(product_bp, url_prefix="/products")
    app.register_blueprint(order_bp, url_prefix="/orders")

    @app.get("/")
    def index():
        return jsonify({"message": "Northwind API running"})

    return app

# for local run
if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=int(os.environ.get("PORT", 5000)))
