
from sqlalchemy.exc import IntegrityError
from flask import Blueprint, jsonify, request
from werkzeug.security import generate_password_hash, check_password_hash

from python.models import User, Product, Category, Order, OrderItem, db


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


@routes.post("/users")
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

    try:
        db.session.add(new_user)
        db.session.commit()
        db.session.refresh(new_user)

    except IntegrityError:
        db.session.rollback()
        return jsonify({
            "error": "Username or email already exists"
        }), 409
    
    return jsonify({
        "message": "User registered successfully",
        "user": new_user.to_dict()
    }), 201

# POST /auth/login
@routes.post("/auth/login")
def login_user():
    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Request body must contain JSON data"
        }), 400

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({
            "error": "Username and password are required"
        }), 400

    user = User.query.filter_by(username=username).first()

    if not user or not check_password_hash(user.password_hash, password):
        return jsonify({
            "error": "Invalid username or password"
        }), 401

    return jsonify({
        "message": "Login successful",
        "user": user.to_dict()
    }), 200

@routes.get("/users/<int:user_id>")
def get_user_by_id(user_id):
    user = db.session.get(User, user_id)

    if user is None:
        return jsonify({"error": "User not found"}), 404

    return jsonify(user.to_dict()), 200


@routes.post("/orders")
def create_order():
    data = request.get_json()

    # Check whether request contains JSON data
    if not data:
        return jsonify({
            "error": "Request body must contain JSON data"
        }), 400

    # Check required fields
    user_id = data.get("user_id")
    items = data.get("items")

    if user_id is None or items is None:
        return jsonify({
            "error": "user_id and items are required"
        }), 400

    # Validate user_id
    if not isinstance(user_id, int) or isinstance(user_id, bool):
        return jsonify({
            "error": "user_id must be an integer"
        }), 400

    # Check whether user exists
    user = db.session.get(User, user_id)

    if user is None:
        return jsonify({
            "error": "User not found"
        }), 404

    # Validate items
    if not isinstance(items, list) or len(items) == 0:
        return jsonify({
            "error": "items must be a non-empty list"
        }), 400

    # Prepare order items and calculate total amount
    order_items_data = []
    total_amount = 0

    for item in items:

        # Check whether each item is a dictionary
        if not isinstance(item, dict):
            return jsonify({
                "error": "Each item must be an object"
            }), 400

        product_id = item.get("product_id")
        quantity = item.get("quantity")

        # Validate required item fields
        if product_id is None or quantity is None:
            return jsonify({
                "error": "product_id and quantity are required for each item"
            }), 400

        # Validate product_id
        if not isinstance(product_id, int) or isinstance(product_id, bool):
            return jsonify({
                "error": "product_id must be an integer"
            }), 400

        # Validate quantity
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            return jsonify({
                "error": "quantity must be a positive integer"
            }), 400

        # Check whether product exists
        product = db.session.get(Product, product_id)

        if product is None:
            return jsonify({
                "error": f"Product with ID {product_id} not found"
            }), 404

        # Check available stock
        if product.stock_quantity < quantity:
            return jsonify({
                "error": f"Insufficient stock for product {product.product_name}"
            }), 400

        # Calculate subtotal using database price
        subtotal = product.price * quantity
        total_amount += subtotal

        order_items_data.append({
            "product": product,
            "quantity": quantity,
            "unit_price": product.price
        })
    # Create a new order
    new_order = Order(
        user_id=user_id,
        total_amount=total_amount,
        order_status="pending"
    )

    db.session.add(new_order)
    db.session.flush()

    # Create order items
    for item_data in order_items_data:
        new_order_item = OrderItem(
            order_id=new_order.order_id,
            product_id=item_data["product"].product_id,
            quantity=item_data["quantity"],
            unit_price=item_data["unit_price"]
        )

        db.session.add(new_order_item)

        # Reduce product stock
        item_data["product"].stock_quantity -= item_data["quantity"]

    # Save all changes to database
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({
            "error": "Failed to create order"
        }), 400

    return jsonify({
        "message": "Order created successfully",
        "order": {
            "order_id": new_order.order_id,
            "user_id": new_order.user_id,
            "total_amount": new_order.total_amount,
            "order_status": new_order.order_status,
            "items": [
                {
                    "product_id": item_data["product"].product_id,
                    "product_name": item_data["product"].product_name,
                    "quantity": item_data["quantity"],
                    "unit_price": item_data["unit_price"],
                    "subtotal": item_data["unit_price"] * item_data["quantity"]
                }
                for item_data in order_items_data
            ]
        }
    }), 201

@routes.get("/orders")
def get_orders():
    orders = Order.query.all()

    return jsonify([
        order.to_dict() for order in orders
    ]), 200

@routes.get("/orders/<int:order_id>")
def get_order_by_id(order_id):
    order = db.session.get(Order, order_id)

    if order is None:
        return jsonify({
            "error": "Order not found"
        }), 404

    return jsonify({
        "order_id": order.order_id,
        "user_id": order.user_id,
        "total_amount": order.total_amount,
        "order_status": order.order_status,
        "created_at": order.created_at.isoformat() if order.created_at else None,
        "items": [
            {
                "product_id": item.product_id,
                "product_name": item.product.product_name,
                "quantity": item.quantity,
                "unit_price": item.unit_price,
                "subtotal": item.quantity * item.unit_price
            }
            for item in order.items
        ]
    }), 200


@routes.put("/orders/<int:order_id>")
def update_order(order_id):
    order = db.session.get(Order, order_id)

    if order is None:
        return jsonify({
            "error": "Order not found"
        }), 404

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Request body must contain JSON data"
        }), 400

    if "items" not in data:
        return jsonify({
            "error": "items is required"
        }), 400

    items = data["items"]

    if not isinstance(items, list) or len(items) == 0:
        return jsonify({
            "error": "items must be a non-empty list"
        }), 400

    total_amount = 0
    updated_items = []

    product_ids = []

    for item in items:
        if isinstance(item, dict):
            product_id = item.get("product_id")

            if product_id in product_ids:
                return jsonify({
                    "error": "Duplicate product_id is not allowed"
                }), 400

            product_ids.append(product_id)

    # Validate new order items
    for item in items:

        if not isinstance(item, dict):
            return jsonify({
                "error": "Each item must be an object"
            }), 400

        product_id = item.get("product_id")
        quantity = item.get("quantity")

        if product_id is None or quantity is None:
            return jsonify({
                "error": "product_id and quantity are required"
            }), 400

        if not isinstance(product_id, int) or isinstance(product_id, bool):
            return jsonify({
                "error": "product_id must be an integer"
            }), 400

        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            return jsonify({
                "error": "quantity must be a positive integer"
            }), 400

        product = db.session.get(Product, product_id)

        if product is None:
            return jsonify({
                "error": f"Product with ID {product_id} not found"
            }), 404

        subtotal = product.price * quantity
        total_amount += subtotal

        updated_items.append({
            "product": product,
            "quantity": quantity,
            "unit_price": product.price
        })

    # Restore stock from previous order items
    for old_item in order.items:
        old_item.product.stock_quantity += old_item.quantity

    # Check available stock for new items
    for item_data in updated_items:
        if item_data["product"].stock_quantity < item_data["quantity"]:
            db.session.rollback()
            return jsonify({
                "error": f"Insufficient stock for product {item_data['product'].product_name}"
            }), 400

    # Replace old order items with new items
    order.items.clear()

    for item_data in updated_items:
        new_order_item = OrderItem(
            product_id=item_data["product"].product_id,
            quantity=item_data["quantity"],
            unit_price=item_data["unit_price"]
        )

        order.items.append(new_order_item)

        # Reduce product stock
        item_data["product"].stock_quantity -= item_data["quantity"]

    # Update total amount
    order.total_amount = total_amount

    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({
            "error": "Failed to update order"
        }), 400

    return jsonify({
        "message": "Order updated successfully",
        "order": {
            "order_id": order.order_id,
            "user_id": order.user_id,
            "total_amount": order.total_amount,
            "order_status": order.order_status,
            "items": [
                {
                    "product_id": item.product_id,
                    "product_name": item.product.product_name,
                    "quantity": item.quantity,
                    "unit_price": item.unit_price,
                    "subtotal": item.quantity * item.unit_price
                }
                for item in order.items
            ]
        }
    }), 200

@routes.delete("/orders/<int:order_id>")
def delete_order(order_id):
    order = db.session.get(Order, order_id)

    if order is None:
        return jsonify({
            "error": "Order not found"
        }), 404

    # Restore product stock
    for item in order.items:
        item.product.stock_quantity += item.quantity

    try:
        db.session.delete(order)
        db.session.commit()

    except IntegrityError:
        db.session.rollback()
        return jsonify({
            "error": "Failed to delete order"
        }), 400

    return jsonify({
        "message": "Order deleted successfully"
    }), 200
