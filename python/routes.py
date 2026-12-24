
from flask import Blueprint, jsonify, request
from werkzeug.security import generate_password_hash

from python.models import User, db


routes = Blueprint("routes", __name__)


# Hardcoded product data
products = [
    {"id": 1, "name": "Laptop", "price": 7500000},
    {"id": 2, "name": "Keyboard", "price": 350000},
    {"id": 3, "name": "Mouse", "price": 150000}
]


@routes.get("/products")
def get_products():
    return jsonify(products), 200


@routes.get("/products/<int:product_id>")
def get_product_by_id(product_id):
    product = next(
        (p for p in products if p["id"] == product_id),
        None
    )

    if product is None:
        return jsonify({"error": "Product not found"}), 404

    return jsonify(product), 200


@routes.post("/register")
def register_user():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body must contain JSON data"}), 400

    required_fields = [
        "username",
        "email",
        "password",
        "first_name",
        "last_name"
    ]

    missing_fields = [
        field for field in required_fields
        if not data.get(field)
    ]

    if missing_fields:
        return jsonify({
            "error": "Missing required fields",
            "fields": missing_fields
        }), 400

    new_user = User(
        username=data["username"],
        email=data["email"],
        password_hash=generate_password_hash(data["password"]),
        first_name=data["first_name"],
        last_name=data["last_name"]
    )

    db.session.add(new_user)
    db.session.commit()
    db.session.refresh(new_user)

    return jsonify({
        "message": "User registered successfully",
        "user": new_user.to_dict()
    }), 201


@routes.get("/users/<int:user_id>")
def get_user_by_id(user_id):
    user = db.session.get(User, user_id)

    if user is None:
        return jsonify({"error": "User not found"}), 404

    return jsonify(user.to_dict()), 200
