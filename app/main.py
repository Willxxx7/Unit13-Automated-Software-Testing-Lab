import sqlite3
from decimal import Decimal, ROUND_HALF_UP

from flask import Flask, jsonify, render_template, request, session
from werkzeug.security import check_password_hash, generate_password_hash

from .database import DEFAULT_DB, init_db, get_connection


def create_app(test_config=None):
    app = Flask(__name__, template_folder="../templates")
    app.config.update(
        SECRET_KEY="local-development-only",
        DATABASE=DEFAULT_DB,
        JSON_SORT_KEYS=False,
    )
    if test_config:
        app.config.update(test_config)

    init_db(app.config["DATABASE"])

    def db():
        return get_connection(app.config["DATABASE"])

    @app.get("/")
    def index():
        connection = db()
        products = [dict(row) for row in connection.execute("SELECT * FROM products ORDER BY id")]
        connection.close()
        return render_template("index.html", products=products)

    @app.get("/api/products")
    def products():
        connection = db()
        rows = [dict(row) for row in connection.execute("SELECT id, name, price_pence, stock FROM products ORDER BY id")]
        connection.close()
        return jsonify(rows)

    @app.post("/api/register")
    def register():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify(error="JSON body required"), 400
        email = (data.get("email") or "").strip().lower()
        password = data.get("password") or ""
        display_name = (data.get("display_name") or "").strip()
        if "@" not in email or "." not in email:
            return jsonify(error="A valid email address is required"), 400
        if len(password) < 8:
            return jsonify(error="Password must contain at least 8 characters"), 400
        if not display_name:
            return jsonify(error="Display name is required"), 400

        connection = db()
        try:
            cursor = connection.execute(
                "INSERT INTO users (email, password_hash, display_name) VALUES (?, ?, ?)",
                (email, generate_password_hash(password), display_name),
            )
            connection.commit()
            user_id = cursor.lastrowid
        except sqlite3.IntegrityError:
            connection.close()
            return jsonify(error="Email address is already registered"), 409
        finally:
            connection.close()

        session["user_id"] = user_id
        session["email"] = email
        return jsonify(id=user_id, email=email, display_name=display_name), 201

    @app.post("/api/login")
    def login():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify(error="JSON body required"), 400
        email = (data.get("email") or "").strip().lower()
        password = data.get("password") or ""
        connection = db()
        user = connection.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        connection.close()
        if user is None or not check_password_hash(user["password_hash"], password):
            return jsonify(error="Invalid email or password"), 401
        session["user_id"] = user["id"]
        session["email"] = user["email"]
        return jsonify(id=user["id"], email=user["email"], display_name=user["display_name"])

    @app.post("/api/logout")
    def logout():
        session.clear()
        return jsonify(message="Logged out")

    @app.get("/api/basket")
    def get_basket():
        basket = session.get("basket", {})
        connection = db()
        items = []
        subtotal = 0
        for product_id, quantity in basket.items():
            product = connection.execute("SELECT * FROM products WHERE id = ?", (int(product_id),)).fetchone()
            if product:
                line_total = product["price_pence"] * quantity
                subtotal += line_total
                items.append({
                    "product_id": product["id"],
                    "name": product["name"],
                    "quantity": quantity,
                    "price_pence": product["price_pence"],
                    "line_total_pence": line_total,
                })
        connection.close()
        discount = calculate_discount(subtotal)
        return jsonify(items=items, subtotal_pence=subtotal, discount_pence=discount, total_pence=subtotal - discount)

    @app.post("/api/basket")
    def update_basket():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify(error="JSON body required"), 400
        try:
            product_id = int(data["product_id"])
            quantity = int(data["quantity"])
        except (KeyError, TypeError, ValueError):
            return jsonify(error="product_id and quantity are required integers"), 400
        if quantity < 0:
            return jsonify(error="Quantity cannot be negative"), 400

        connection = db()
        product = connection.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
        connection.close()
        if product is None:
            return jsonify(error="Product not found"), 404
        if quantity > product["stock"]:
            return jsonify(error="Requested quantity exceeds available stock"), 400

        basket = session.get("basket", {})
        if quantity == 0:
            basket.pop(str(product_id), None)
        else:
            basket[str(product_id)] = quantity
        session["basket"] = basket
        return get_basket()

    @app.post("/api/checkout")
    def checkout():
        if "user_id" not in session:
            return jsonify(error="Login required"), 401
        basket = session.get("basket", {})
        if not basket:
            return jsonify(error="Basket is empty"), 400

        connection = db()
        try:
            connection.execute("BEGIN")
            subtotal = 0
            calculated_items = []
            for product_id, quantity in basket.items():
                product = connection.execute("SELECT * FROM products WHERE id = ?", (int(product_id),)).fetchone()
                if product is None:
                    raise ValueError("Product not found")
                if quantity < 1:
                    raise ValueError("Quantity must be at least 1")
                if quantity > product["stock"]:
                    raise ValueError("Requested quantity exceeds available stock")
                subtotal += product["price_pence"] * quantity
                calculated_items.append((product, quantity))

            discount = calculate_discount(subtotal)
            total = subtotal - discount
            cursor = connection.execute(
                "INSERT INTO orders (user_id, subtotal_pence, discount_pence, total_pence, status) VALUES (?, ?, ?, ?, ?)",
                (session["user_id"], subtotal, discount, total, "confirmed"),
            )
            order_id = cursor.lastrowid
            for product, quantity in calculated_items:
                line_total = product["price_pence"] * quantity
                connection.execute(
                    "INSERT INTO order_items (order_id, product_id, quantity, line_total_pence) VALUES (?, ?, ?, ?)",
                    (order_id, product["id"], quantity, line_total),
                )
                connection.execute("UPDATE products SET stock = stock - ? WHERE id = ?", (quantity, product["id"]))
            connection.commit()
        except ValueError as error:
            connection.rollback()
            connection.close()
            return jsonify(error=str(error)), 400
        connection.close()
        session.pop("basket", None)
        return jsonify(order_id=order_id, subtotal_pence=subtotal, discount_pence=discount, total_pence=total, status="confirmed"), 201

    @app.errorhandler(404)
    def not_found(error):
        return jsonify(error="Resource not found"), 404

    @app.errorhandler(500)
    def internal_error(error):
        return jsonify(error="Internal server error"), 500

    return app


def calculate_discount(subtotal_pence):
    """Apply the stable V1 discount rules: 10% from 10000p and 20% from 25000p."""
    if subtotal_pence < 0:
        raise ValueError("Subtotal cannot be negative")
    if subtotal_pence >= 25000:
        percentage = Decimal("0.20")
    elif subtotal_pence >= 10000:
        percentage = Decimal("0.10")
    else:
        return 0
    discount = (Decimal(subtotal_pence) * percentage).quantize(Decimal("1"), rounding=ROUND_HALF_UP)
    return int(discount)


app = create_app()
