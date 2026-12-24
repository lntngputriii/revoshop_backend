
from flask import Blueprint, jsonify, request
from werkzeug.security import generate_password_hash

from python.models import User, Product, Category, db


routes = Blueprint("routes", __name__)


@routes.get("/products")
def get_products():
    products = Product.query.all()

    return jsonify([
        product.to_dict() for product in products
    ]), 200


@routes.get("/products/<int:product_id>")
def get_product_by_id(product_id):
    product = db.session.get(Product, product_id)

    if product is None:
        return jsonify({"error": "Product not found"}), 404

    return jsonify(product.to_dict()), 200

@routes.post("/products")
def create_product():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body must contain JSON data"}), 400

    required_fields = [
        "category_id",
        "product_name",
        "price",
        "stock_quantity"
    ]

    missing_fields = [
        field for field in required_fields
        if field not in data or data[field] is None or data[field] == ""
    ]

    if missing_fields:
        return jsonify({
            "error": "Missing required fields",
            "fields": missing_fields
        }), 400

    if not isinstance(data["category_id"], int) or isinstance(data["category_id"], bool):
        return jsonify({"error": "category_id must be an integer"}), 400

    if not isinstance(data["product_name"], str) or not data["product_name"].strip():
        return jsonify({"error": "product_name must not be empty"}), 400

    if not isinstance(data["price"], int) or isinstance(data["price"], bool) or data["price"] < 0:
        return jsonify({"error": "price must be a non-negative integer"}), 400

    if not isinstance(data["stock_quantity"], int) or isinstance(data["stock_quantity"], bool) or data["stock_quantity"] < 0:
        return jsonify({"error": "stock_quantity must be a non-negative integer"}), 400

    category = db.session.get(Category, data["category_id"])

    if category is None:
        return jsonify({"error": "Category not found"}), 404

    new_product = Product(
        category_id=data["category_id"],
        product_name=data["product_name"].strip(),
        description=data.get("description"),
        price=data["price"],
        stock_quantity=data["stock_quantity"]
    )

    db.session.add(new_product)
    db.session.commit()

    return jsonify({
        "message": "Product created successfully",
        "product": new_product.to_dict()
    }), 201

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
