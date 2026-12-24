from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Integer, String, Text, func

db = SQLAlchemy()


order_items = db.Table(
    "order_items",
    db.metadata,
    db.Column("order_item_id", Integer, primary_key=True),
    db.Column(
        "order_id",
        Integer,
        ForeignKey("orders.order_id", ondelete="CASCADE"),
        nullable=False,
    ),
    db.Column(
        "product_id",
        Integer,
        ForeignKey("products.product_id", ondelete="RESTRICT"),
        nullable=False,
    ),
    db.Column("quantity", Integer, nullable=False),
    db.Column("unit_price", Integer, nullable=False),
    CheckConstraint(
        "quantity > 0",
        name="ck_order_items_quantity_positive",
    ),
    CheckConstraint(
        "unit_price >= 0",
        name="ck_order_items_unit_price_non_negative",
    ),
)


class User(db.Model):
    __tablename__ = "users"

    user_id = db.Column(Integer, primary_key=True)
    username = db.Column(String(50), nullable=False, unique=True)
    email = db.Column(String(100), nullable=False, unique=True)
    password_hash = db.Column(String(255), nullable=False)
    first_name = db.Column(String(50), nullable=False)
    last_name = db.Column(String(50), nullable=False)
    role = db.Column(String(20), nullable=False, server_default="customer")
    created_at = db.Column(DateTime(timezone=True), server_default=func.now())

    orders = db.relationship("Order", backref="user", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "username": self.username,
            "email": self.email,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "role": self.role,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }


class Category(db.Model):
    __tablename__ = "categories"

    category_id = db.Column(Integer, primary_key=True)
    category_name = db.Column(String(100), nullable=False, unique=True)
    description = db.Column(Text, nullable=True)

    products = db.relationship("Product", backref="category", passive_deletes=True)

    def to_dict(self, include_products=False):
        category_data = {
            "category_id": self.category_id,
            "category_name": self.category_name,
            "description": self.description,
        }

        if include_products:
            category_data["products"] = [product.to_dict() for product in self.products]

        return category_data


class Product(db.Model):
    __tablename__ = "products"
    __table_args__ = (
        CheckConstraint("price >= 0", name="ck_products_price_non_negative"),
        CheckConstraint("stock_quantity >= 0", name="ck_products_stock_non_negative"),
    )

    product_id = db.Column(Integer, primary_key=True)
    category_id = db.Column(
        Integer,
        ForeignKey("categories.category_id", ondelete="RESTRICT"),
        nullable=False,
    )
    product_name = db.Column(String(150), nullable=False)
    description = db.Column(Text, nullable=True)
    price = db.Column(Integer, nullable=False)
    stock_quantity = db.Column(Integer, nullable=False)
    created_at = db.Column(DateTime(timezone=True), server_default=func.now())

    order_items = db.relationship("OrderItem", backref="product", passive_deletes=True)

    def to_dict(self):
        return {
            "product_id": self.product_id,
            "category_id": self.category_id,
            "category_name": self.category.category_name if self.category else None,
            "product_name": self.product_name,
            "description": self.description,
            "price": self.price,
            "stock_quantity": self.stock_quantity,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }


class Order(db.Model):
    __tablename__ = "orders"
    __table_args__ = (
        CheckConstraint("total_amount >= 0", name="ck_orders_total_non_negative"),
    )

    order_id = db.Column(Integer, primary_key=True)
    user_id = db.Column(
        Integer,
        ForeignKey("users.user_id", ondelete="CASCADE"),
        nullable=False,
    )
    total_amount = db.Column(Integer, nullable=False)
    order_status = db.Column(String(50), nullable=False)
    created_at = db.Column(DateTime(timezone=True), server_default=func.now())

    items = db.relationship("OrderItem", backref="order", cascade="all, delete-orphan")
    products = db.relationship("Product", secondary=order_items, viewonly=True, backref="orders")

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "user_id": self.user_id,
            "total_amount": self.total_amount,
            "order_status": self.order_status,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }



class OrderItem(db.Model):
    __table__ = order_items

    def to_dict(self):
        return {
            "order_item_id": self.order_item_id,
            "order_id": self.order_id,
            "product_id": self.product_id,
            "quantity": self.quantity,
            "unit_price": self.unit_price,
        }
