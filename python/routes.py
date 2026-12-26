
from sqlalchemy.exc import IntegrityError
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

@routes.get("/categories")
def get_categories():
    categories = Category.query.all()

    return jsonify([
        category.to_dict() for category in categories
    ]), 200

@routes.get("/categories/<int:category_id>")
def get_category_by_id(category_id):
    category = db.session.get(Category, category_id)

    if category is None:
        return jsonify({"error": "Category not found"}), 404

    return jsonify(category.to_dict(include_products=True)), 200


@routes.post("/categories")
def create_category():
    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Request body must contain JSON data"
        }), 400

    category_name = data.get("category_name")
    description = data.get("description")

    if not isinstance(category_name, str) or not category_name.strip():
        return jsonify({
            "error": "category_name is required and must not be empty"
        }), 400

    if description is not None and not isinstance(description, str):
        return jsonify({
            "error": "description must be a string or null"
        }), 400

    new_category = Category(
        category_name=category_name.strip(),
        description=description
    )

    db.session.add(new_category)

    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({
            "error": "Category name already exists"
        }), 409

    return jsonify({
        "message": "Category created successfully",
        "category": new_category.to_dict()
    }), 201


@routes.put("/categories/<int:category_id>")
def update_category(category_id):
    category = db.session.get(Category, category_id)

    if category is None:
        return jsonify({
            "error": "Category not found"
        }), 404

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Request body must contain JSON data"
        }), 400

    allowed_fields = ["category_name", "description"]

    invalid_fields = [
        field for field in data
        if field not in allowed_fields
    ]

    if invalid_fields:
        return jsonify({
            "error": "Invalid fields",
            "fields": invalid_fields
        }), 400

    if "category_name" in data:
        if not isinstance(data["category_name"], str) or not data["category_name"].strip():
            return jsonify({
                "error": "category_name must not be empty"
            }), 400

    if "description" in data:
        if data["description"] is not None and not isinstance(data["description"], str):
            return jsonify({
                "error": "description must be a string or null"
            }), 400

    if "category_name" in data:
        category.category_name = data["category_name"].strip()

    if "description" in data:
        category.description = data["description"]

    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({
            "error": "Category name already exists"
        }), 409

    return jsonify({
        "message": "Category updated successfully",
        "category": category.to_dict()
    }), 200

@routes.delete("/categories/<int:category_id>")
def delete_category(category_id):
    category = db.session.get(Category, category_id)

    if category is None:
        return jsonify({
            "error": "Category not found"
        }), 404

    try:
        db.session.delete(category)
        db.session.commit()

    except IntegrityError:
        db.session.rollback()

        return jsonify({
            "error": "Cannot delete category because it is used by products"
        }), 409

    return jsonify({
        "message": "Category deleted successfully"
    }), 200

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


@routes.put("/products/<int:product_id>")
def update_product(product_id):
    product = db.session.get(Product, product_id)

    if product is None:
        return jsonify({"error": "Product not found"}), 404

    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body must contain JSON data"}), 400

    allowed_fields = [
        "category_id",
        "product_name",
        "description",
        "price",
        "stock_quantity"
    ]

    invalid_fields = [
        field for field in data
        if field not in allowed_fields
    ]

    if invalid_fields:
        return jsonify({
            "error": "Invalid fields",
            "fields": invalid_fields
        }), 400

    if "category_id" in data:
        if not isinstance(data["category_id"], int) or isinstance(data["category_id"], bool):
            return jsonify({"error": "category_id must be an integer"}), 400

        category = db.session.get(Category, data["category_id"])

        if category is None:
            return jsonify({"error": "Category not found"}), 404

    if "product_name" in data:
        if not isinstance(data["product_name"], str) or not data["product_name"].strip():
            return jsonify({"error": "product_name must not be empty"}), 400

        product.product_name = data["product_name"].strip()

    if "description" in data:
        if data["description"] is not None and not isinstance(data["description"], str):
            return jsonify({"error": "description must be a string or null"}), 400

        product.description = data["description"]

    if "price" in data:
        if not isinstance(data["price"], int) or isinstance(data["price"], bool) or data["price"] < 0:
            return jsonify({"error": "price must be a non-negative integer"}), 400

        product.price = data["price"]

    if "stock_quantity" in data:
        if not isinstance(data["stock_quantity"], int) or isinstance(data["stock_quantity"], bool) or data["stock_quantity"] < 0:
            return jsonify({"error": "stock_quantity must be a non-negative integer"}), 400

        product.stock_quantity = data["stock_quantity"]

    if "category_id" in data:
        product.category_id = data["category_id"]

    db.session.commit()

    return jsonify({
        "message": "Product updated successfully",
        "product": product.to_dict()
    }), 200

@routes.delete("/products/<int:product_id>")
def delete_product(product_id):
    product = db.session.get(Product, product_id)

    if product is None:
        return jsonify({"error": "Product not found"}), 404

    try:
        db.session.delete(product)
        db.session.commit()

    except IntegrityError:
        db.session.rollback()

        return jsonify({
            "error": "Cannot delete product because it is used in an order"
        }), 409

    return jsonify({
        "message": "Product deleted successfully"
    }), 200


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
